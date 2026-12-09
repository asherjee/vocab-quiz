// 아이 화면용 공개 API: 결과 제출(즉시 크레딧 응답)과 상태 조회(집계만).
import * as C from "../../engine/credit.js";
import { CONFIG, WORDS } from "./generated/content.js";
import { withKid, loadKid, loadAll, logSubmission } from "./db.js";

const DATE_WINDOW_MS = 36 * 3600 * 1000; // 첫 시도 시각은 최근 36시간 안
const FUTURE_GRACE_MS = 10 * 60 * 1000;
const MAX_ATTEMPTS = 20;

export const json = (obj, status = 200, headers = {}) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json; charset=utf-8", ...headers } });

const kidBySlugOrName = (v) => CONFIG.kids.find((k) => k.slug === String(v || "").toLowerCase() || k.name === v);

// 서울 시각 문자열 → epoch ms
function seoulMs(stamp) {
  const m = /^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{1,2}):(\d{2})(?::(\d{2}))?)?$/.exec(String(stamp || "").trim());
  if (!m) return null;
  return Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] || 0), +(m[5] || 0), +(m[6] || 0)) - 9 * 3600 * 1000;
}

export function isSessionId(v) {
  const s = String(v || "").trim();
  return /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(s) ||
    (/^s-[0-9a-f]+-[0-9a-f]+$/i.test(s) && s.length >= 8 && s.length <= 80);
}

// 이전 Apps Script validatePayload 를 옮김. 통과하면 정규화된 값, 아니면 null.
export function validate(body, entries, nowMs = Date.now()) {
  if (!body || typeof body !== "object" || Array.isArray(body)) return null;
  const kid = CONFIG.kids.find((k) => k.name === String(body.name || "").trim());
  if (!kid) return null;
  const round = C.normalizeRound(body.round);
  const dateMs = seoulMs(body.date);
  if (dateMs == null || dateMs < nowMs - DATE_WINDOW_MS || dateMs > nowMs + FUTURE_GRACE_MS) return null;
  const when = C.parseStamp(body.date);

  const total = Number(body.total);
  const scoreText = String(body.first_score ?? "").trim();
  const sm = /^(\d+)(?:\s*\/\s*(\d+))?$/.exec(scoreText);
  if (!sm || !Number.isInteger(total) || total <= 0) return null;
  if (sm[2] != null && Number(sm[2]) !== total) return null;
  const score = Number(sm[1]);
  if (score > total) return null;

  // 회차별 문제 수 / 알고 있는 단어
  const kidRounds = C.kidRounds(CONFIG, kid.name).filter((r) => C.isReleased(CONFIG, r, when.day, when.time));
  let known;
  if (C.isChallengeLabel(round)) {
    // 도전 복습: 그날 정해진 단어 목록과 문제 수가 같아야 한다
    const part = C.challengePart(CONFIG, entries, kid.name, when.day, WORDS);
    if (!part || part.words.length !== total) return null;
    known = part.words.map((w) => w.english);
  } else if (C.isReviewLabel(round)) {
    const part = C.reviewParts(CONFIG, entries, kid.name, when.day).find((p) => p.label === round);
    const slugs = part ? part.rounds : kidRounds.map((r) => r.slug);
    known = slugs.flatMap((s) => (WORDS[s] || []).map((w) => w.english));
    if (total > known.length) return null;
  } else {
    const r = kidRounds.find((x) => x.shortLabel === round);
    if (!r || (WORDS[r.slug] || []).length !== total) return null;
    known = WORDS[r.slug].map((w) => w.english);
  }

  const attempts = body.attempts == null || body.attempts === "" ? 1 : Number(body.attempts);
  if (!Number.isInteger(attempts) || attempts < 1 || attempts > MAX_ATTEMPTS) return null;
  if (!isSessionId(body.session_id)) return null;
  const wrongs = C.parseWrongWords(body.wrong_words_first);
  if (wrongs.length > total || wrongs.some((w) => !known.includes(w))) return null;

  return { name: kid.name, round, firstScore: score, total, attempts, day: when.day, time: when.time,
    sessionId: String(body.session_id).trim(), wrongWords: wrongs };
}

export async function handleSubmit(request, env) {
  const raw = await request.text();
  if (raw.length > 20000) return json({ ok: false, error: "too large" }, 413);
  let body;
  try { body = JSON.parse(raw); } catch { return json({ ok: false, error: "bad json" }, 400); }
  const name = String(body && body.name || "").trim();
  if (C.isTestName(name)) return json({ ok: true, ignored: true, reason: "TEST" });

  let invalid = false;
  const out = await withKid(env.DB, name, async (entries) => {
    const input = validate(body, entries);
    if (!input) { invalid = true; return {}; }
    const { result, add } = C.recordResult(entries, CONFIG, input);
    const all = entries.concat(add);
    const now = C.seoulParts();
    return { add, result, status: C.kidStatus(all, CONFIG, input.name, now.day, now.time) };
  }).catch((err) => ({ error: String(err.message || err) }));

  await logSubmission(env.DB, body && body.session_id, body && body.event, raw,
    invalid ? "invalid" : out.error ? "error" : out.result.duplicate ? "duplicate" : "ok").catch(() => {});
  if (invalid) return json({ ok: false, error: "invalid" }, 422);
  if (out.error) return json({ ok: false, error: out.error }, 503);
  // 복습을 통과했으면 가족 목표(모두 이번 주 복습 5일) 확인
  if (out.result.kind === "review" && out.result.awarded > 0) {
    const got = await giveFamilyBonus(env).catch(() => []);
    const kid = out.status.name;
    if (got.includes(kid)) {
      out.result.familyBonus = C.RULES.familyBonus;
      out.result.reason += ` 🎉 가족 목표 달성! +${C.RULES.familyBonus}`;
      const now = C.seoulParts();
      out.status = C.kidStatus((await loadKid(env.DB, kid)).entries, CONFIG, kid, now.day, now.time);
    }
  }
  return json({ ok: true, result: out.result, status: out.status });
}

// 가족 목표 보너스: 조건이 되면 아직 못 받은 아이마다 한 번씩 (아이별 장부에서 다시 확인해 중복 방지)
async function giveFamilyBonus(env) {
  const { day, time } = C.seoulParts();
  const due = C.familyBonusDue(await loadAll(env.DB), CONFIG, day);
  const given = [];
  for (const name of due) {
    await withKid(env.DB, name, async (entries) =>
      C.hasFamilyBonus(entries, name, C.weekStart(day)) ? { add: [] } : { add: [C.familyBonusEntry(name, day, time)] });
    given.push(name);
  }
  return given;
}

export async function handleDashboard(env) {
  const now = C.seoulParts();
  const d = C.dashboard(await loadAll(env.DB), CONFIG, now.day, now.time);
  return json({ ok: true, dashboard: d }, 200, { "cache-control": "no-store" });
}

export async function handleStatus(url, env) {
  const kid = kidBySlugOrName(url.searchParams.get("kid"));
  if (!kid) return json({ ok: false, error: "unknown kid" }, 404);
  const { entries } = await loadKid(env.DB, kid.name);
  const { day } = C.seoulParts();
  const status = { ...C.kidStatus(entries, CONFIG, kid.name, day, C.seoulParts().time), life: C.lifeStatus(entries, CONFIG, kid.name, day),
    challenge: C.challengeStatus(CONFIG, entries, kid.name, day, WORDS) };
  return json({ ok: true, status }, 200, { "cache-control": "no-store" });
}

// 아이가 오늘 생활 항목을 체크해 보냄 (크레딧 없음, 부모가 관리 화면에서 확인·저장해야 반영)
export async function handleLifeClaim(request, env) {
  const raw = await request.text();
  if (raw.length > 4000) return json({ ok: false, error: "too large" }, 413);
  let body;
  try { body = JSON.parse(raw); } catch { return json({ ok: false, error: "bad json" }, 400); }
  const kid = kidBySlugOrName(body && body.kid);
  if (!kid) return json({ ok: false, error: "unknown kid" }, 404);
  const { day, time } = C.seoulParts();
  const out = await withKid(env.DB, kid.name, async (entries) => {
    const r = C.claimLife(entries, CONFIG, { name: kid.name, day, time, values: body.values });
    if (!r.ok) return { ok: false, reason: r.reason, add: [] };
    return { ...r, life: C.lifeStatus(entries.concat(r.add), CONFIG, kid.name, day) };
  }).catch((err) => ({ ok: false, reason: String(err.message || err) }));
  return json({ ok: !!out.ok, reason: out.reason, life: out.life }, out.ok ? 200 : 422);
}
