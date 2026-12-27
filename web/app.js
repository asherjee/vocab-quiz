// 사이트 공통 모듈: Worker API 호출 · 제출 대기열 · 결과 메일 백업 · 복습 문항 형식.
// 크레딧 규칙 계산은 하지 않는다(서버가 계산해서 돌려준다). 복습 단어 목록만 엔진으로 계산.
import { reviewWords, seoulParts, REWARDS, RULES } from "./credit.js";

const BASE = new URL("../", import.meta.url); // 사이트 루트 (assets/ 의 부모)
let configPromise = null;

export function loadConfig() {
  if (!configPromise) {
    configPromise = fetch(new URL("assets/config.json", BASE), { cache: "no-cache" }).then((r) => r.json());
  }
  return configPromise;
}

// API 주소: ?api=… 로 열면 그 값을 이 탭에서 계속 쓴다(로컬 테스트용), 아니면 설정값, 그것도 없으면 같은 주소.
export async function apiBase() {
  try {
    const q = new URLSearchParams(location.search).get("api");
    if (q) sessionStorage.setItem("vq-api", q.replace(/\/+$/, ""));
    const saved = sessionStorage.getItem("vq-api");
    if (saved) return saved;
  } catch (err) { /* 저장소 막힘: 설정값 사용 */ }
  const cfg = await loadConfig();
  // 비어 있으면 같은 주소(사이트와 API 를 한 Worker 가 같이 서빙)
  return String(cfg.api_url || location.origin).replace(/\/+$/, "");
}

export const today = () => seoulParts().day;
export const nowStamp = () => { const p = seoulParts(); return `${p.day} ${p.time}`; };

// ---------- 생활 관리 (아이가 체크해 보냄 → 부모 확인 후 크레딧) ----------

export async function sendLifeClaim(kidSlug, values) {
  const api = await apiBase();
  const res = await fetch(`${api}/api/life`, {
    method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify({ kid: kidSlug, values }),
  });
  const body = await res.json().catch(() => ({ ok: false, reason: "응답 오류" }));
  if (!res.ok || !body.ok) throw new Error(body.reason || "보내지 못했어요");
  return body;
}

// ---------- 상태 ----------

export async function getStatus(kidSlug) {
  const api = await apiBase();
  if (!api) throw new Error("no api");
  const res = await fetch(`${api}/api/status?kid=${encodeURIComponent(kidSlug)}`, { cache: "no-store" });
  if (!res.ok) throw new Error("HTTP " + res.status);
  const body = await res.json();
  if (!body.ok) throw new Error(body.error || "status");
  return body.status;
}

// 탭으로 돌아올 때와 30초마다 다시 불러 화면을 갱신한다.
export function watchStatus(kidSlug, onStatus, onError) {
  let busy = false;
  const load = async () => {
    if (busy) return;
    busy = true;
    try { onStatus(await getStatus(kidSlug)); } catch (err) { if (onError) onError(err); }
    busy = false;
  };
  document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") load(); });
  window.addEventListener("pageshow", load);
  setInterval(() => { if (document.visibilityState === "visible") load(); }, 30000);
  load();
  return load;
}

// ---------- 제출 (서버) ----------

const QUEUE_KEY = "vq-submit-queue";
const readQueue = () => { try { return JSON.parse(localStorage.getItem(QUEUE_KEY) || "[]"); } catch (err) { return []; } };
const writeQueue = (q) => { try { localStorage.setItem(QUEUE_KEY, JSON.stringify(q.slice(-30))); } catch (err) { /* 무시 */ } };

async function postSubmit(payload) {
  const api = await apiBase();
  if (!api) return { ok: false, retry: false, error: "no api" };
  try {
    // text/plain 이면 CORS 사전요청 없이 바로 간다
    const res = await fetch(`${api}/api/submit`, {
      method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(payload),
    });
    const body = await res.json().catch(() => ({}));
    if (res.ok && body.ok) return body;
    return { ok: false, retry: res.status >= 500, error: body.error || "HTTP " + res.status };
  } catch (err) {
    return { ok: false, retry: true, error: String(err) };
  }
}

// 결과 제출. 네트워크 실패면 대기열에 넣고 나중에 다시 보낸다.
export async function submitResult(payload) {
  const body = await postSubmit(payload);
  if (!body.ok && body.retry) {
    const q = readQueue().filter((p) => !(p.session_id === payload.session_id && p.event === payload.event));
    q.push(payload);
    writeQueue(q);
    body.queued = true;
  }
  return body;
}

// 대기열 재전송 (페이지 열릴 때·온라인 복귀 때). 반환: 남은 개수
export async function flushQueue() {
  const q = readQueue();
  if (!q.length) return 0;
  const left = [];
  for (const p of q) {
    const r = await postSubmit(p);
    if (!r.ok && r.retry) left.push(p);
  }
  writeQueue(left);
  return left.length;
}
export const pendingCount = (name) => readQueue().filter((p) => !name || p.name === name).length;
window.addEventListener("online", () => { flushQueue(); });

// ---------- 결과 메일 (Web3Forms 백업) ----------

const MAIL_KEY = "vq-mail-queue";
async function postMail(cfg, body) {
  const res = await fetch(cfg.web3forms, {
    method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error("HTTP " + res.status);
  const data = await res.json().catch(() => ({}));
  if (data && data.success === false) throw new Error(data.message || "mail");
}

// 로컬 실행이나 ?api= 로 다른 서버를 쓰는 테스트 중에는 보호자에게 메일을 보내지 않는다
function testMode() {
  if (/^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname)) return true;
  try { return !!(new URLSearchParams(location.search).get("api") || sessionStorage.getItem("vq-api")); } catch (err) { return false; }
}

export async function sendMail(body) {
  const cfg = await loadConfig();
  if (cfg.exam_mail === false) return null; // 시험 결과 메일 끔 (rounds.json exam_mail)
  if (testMode()) return true;
  if (!cfg.web3forms || !cfg.access_key) return false;
  const full = { access_key: cfg.access_key, from_name: "단어시험", botcheck: "", ...body };
  try { await postMail(cfg, full); return true; } catch (err) {
    try {
      const q = JSON.parse(localStorage.getItem(MAIL_KEY) || "[]");
      q.push(full);
      localStorage.setItem(MAIL_KEY, JSON.stringify(q.slice(-20)));
    } catch (e2) { /* 무시 */ }
    return false;
  }
}

export async function flushMail() {
  if (testMode()) return;
  let q;
  try { q = JSON.parse(localStorage.getItem(MAIL_KEY) || "[]"); } catch (err) { return; }
  if (!q.length) return;
  const cfg = await loadConfig();
  if (cfg.exam_mail === false) { try { localStorage.removeItem(MAIL_KEY); } catch (err) { /* 무시 */ } return; } // 밀린 메일도 보내지 않는다
  const left = [];
  for (const m of q) { try { await postMail(cfg, m); } catch (err) { left.push(m); } }
  try { localStorage.setItem(MAIL_KEY, JSON.stringify(left)); } catch (err) { /* 무시 */ }
}

// ---------- 단어 ----------

// words.json → 시험용 [{english, korean, round}] (시험 뜻 test_korean 우선, 아이콘 없음)
export function quizItems(data, roundLabel) {
  const meaning = {};
  for (const row of data.test_order || []) {
    const eng = String(row.english || "").trim();
    if (eng) meaning[eng] = String(row.test_korean || row.korean || "").trim();
  }
  const seen = new Set();
  const out = [];
  for (const row of data.words || []) {
    const eng = String(row.english || "").trim();
    if (!eng || seen.has(eng)) continue;
    seen.add(eng);
    const item = { english: eng, korean: meaning[eng] || String(row.korean || "").trim(), round: roundLabel };
    if (row.example && row.example.en) item.example = row.example;
    out.push(item);
  }
  return out;
}

export async function loadWords(slugs) {
  const cfg = await loadConfig();
  const out = {};
  await Promise.all(slugs.map(async (slug) => {
    const r = cfg.rounds.find((x) => x.slug === slug);
    const res = await fetch(new URL(`content/words/${slug}.json`, BASE), { cache: "no-cache" });
    const data = await res.json();
    out[slug] = quizItems(data, r ? r.shortLabel : slug);
    const pos = new Map((data.words || []).map((w) => [String(w.english || "").trim(), w["part-of-speech"] || ""]));
    out[slug] = out[slug].map((w) => ({ ...w, slug, pos: pos.get(w.english) || "" }));
    if (r && r.format === "wonders") out[slug] = out[slug].map((w) => ({ ...w, format: "wonders" }));
  }));
  return out;
}

// 오늘의 복습 한 part 의 단어 (엔진 reviewWords 와 같은 규칙)
export async function reviewItems(kidName, part, day) {
  const cfg = await loadConfig();
  const bySlug = await loadWords(part.rounds);
  return reviewWords(cfg, kidName, day, part.rounds, bySlug);
}

// ---------- 복습·재시험 문항 형식 (쓰기 70% + 4지선다 30%) ----------
// 이름·날짜·라벨로 시드를 고정해 하루 동안 같은 형식이 나온다. (이전 credit_js.py 와 같은 알고리즘)

function fnv1a32(text) {
  let h = 0x811c9dc5;
  for (let i = 0; i < text.length; i++) { h ^= text.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  return h >>> 0;
}
function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function shuffleInPlace(arr, rnd) {
  for (let i = arr.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [arr[i], arr[j]] = [arr[j], arr[i]]; }
  return arr;
}
function makeChoices(word, pool, rnd) {
  const correct = String(word.korean || "");
  const self = String(word.english || "").toLowerCase();
  const same = [], other = [];
  for (const w of pool) {
    if (!w || String(w.english || "").toLowerCase() === self || !w.korean || w.korean === correct) continue;
    ((w.round || "") === (word.round || "") ? same : other).push(w);
  }
  shuffleInPlace(same, rnd);
  shuffleInPlace(other, rnd);
  const picked = [], seen = new Set([correct]);
  for (const w of same.concat(other)) {
    if (picked.length >= 3) break;
    if (seen.has(w.korean)) continue;
    seen.add(w.korean);
    picked.push(w.korean);
  }
  return shuffleInPlace([correct].concat(picked), rnd);
}
export function assignMixedFormat(items, pool, name, day, label) {
  const rnd = mulberry32(fnv1a32(`${name}|${day}|${label}|fmt`));
  const nChoice = Math.round(items.length * 0.3);
  const idx = shuffleInPlace(items.map((_, i) => i), rnd);
  const choiceAt = new Set(idx.slice(0, nChoice));
  return items.map((w, i) => {
    const item = { ...w, round: w.round || label };
    if (choiceAt.has(i)) { item.qtype = "choice"; item.choices = makeChoices(item, pool, rnd); } else item.qtype = "type";
    return item;
  });
}

// 원더스 단어 형식 (2026-12-16 사용자 결정, 신규·연습·복습 공통): 예문 빈칸 4지선다 70% + 한글 뜻 고르기 30%.
// 원더스가 아닌 단어는 null 로 두고, 부르는 쪽에서 다른 형식을 정한다. 보기는 같은 회차 전체(pool)에서 뽑는다.
export const isWonders = (w) => !!w && w.format === "wonders" && !!(w.example && w.example.answer);
function wondersFormat(items, pool, seed) {
  const rnd = mulberry32(fnv1a32(`${seed}|wonders`));
  const idx = shuffleInPlace(items.map((_, i) => i).filter((i) => isWonders(items[i])), rnd);
  const meaningAt = new Set(idx.slice(0, Math.round(idx.length * 0.3)));
  return items.map((w, i) => {
    if (!isWonders(w)) return null;
    if (meaningAt.has(i)) return { ...w, qtype: "choice", choices: makeChoices(w, pool, rnd) };
    // 문장 첫 단어(Erosion 등)가 대문자라 티 나지 않게 보기는 모두 소문자로. 오답은 같은 품사를 먼저.
    const right = w.example.answer.toLowerCase();
    const others = shuffleInPlace(pool.filter((o) => isWonders(o) && o.round === w.round), rnd);
    const ranked = [...others.filter((o) => o.pos === w.pos), ...others.filter((o) => o.pos !== w.pos)];
    const words = [...new Set([right, ...ranked.map((o) => o.example.answer.toLowerCase())])];
    return { ...w, qtype: "pick", choices: shuffleInPlace(words.slice(0, 4), rnd) };
  });
}

// 단어마다 맞는 형식을 준다: 원더스는 wondersFormat, 나머지는 assignRest(나머지 단어). 순서는 그대로.
export function assignByRound(items, pool, name, day, label, assignRest) {
  const done = wondersFormat(items, pool, `${name}|${day}|${label}`);
  const rest = items.filter((_, i) => !done[i]);
  const filled = rest.length ? assignRest(rest) : [];
  let k = 0;
  return done.map((w) => w || filled[k++]);
}

// 도전 복습 단어: 서버가 정한 [{slug, english}] 순서대로 시험 항목을 만든다
export async function challengeItems(part) {
  const bySlug = await loadWords([...new Set(part.words.map((w) => w.slug))]);
  return part.words.map((w) => (bySlug[w.slug] || []).find((x) => x.english === w.english)).filter(Boolean);
}

// 빈칸 고르기 보기에서 뺄 단어 {slug: {english: [넣어도 말이 되는 보기]}}. 못 읽으면 null → 고르기 문제를 내지 않는다.
export async function loadAlso() {
  try {
    const res = await fetch(new URL("content/also.json", BASE), { cache: "no-cache" });
    return res.ok ? await res.json() : null;
  } catch (err) { return null; }
}

// 📝 빈칸 고르기 보기 4개: 같은 회차 단어 중 답이 될 수 있는 것(also)을 빼고, 같은 품사 → 비슷한 꼴 순으로. 4개가 안 되면 null
export function pickChoices(word, pool, also, rnd) {
  const ok = also && also[word.slug] && also[word.slug][word.english];
  if (!ok || !word.example || !word.example.answer || !clozeParts(word.example.en, word.example.answer)) return null;
  const right = word.example.answer.toLowerCase();
  const bad = new Set([right, ...ok.map((x) => x.toLowerCase())]);
  const ending = (s) => (/(ing|ed|s)$/.exec(s.toLowerCase()) || [""])[0];
  const kinds = (p) => new Set(String(p || "").split(/[/,]/).map((x) => x.trim()).filter(Boolean));
  const mine = kinds(word.pos);
  const score = (o) => ([...kinds(o.pos)].some((p) => mine.has(p)) ? 2 : 0) +
    (ending(o.example.answer) === ending(right) ? 1 : 0);
  const others = shuffleInPlace(pool.filter((o) => o.slug === word.slug && o.english !== word.english && o.example && o.example.answer), rnd)
    .sort((a, b) => score(b) - score(a));
  const wrong = [...new Set(others.map((o) => o.example.answer.toLowerCase()))].filter((x) => !bad.has(x)).slice(0, 3);
  return wrong.length === 3 ? shuffleInPlace([right, ...wrong], rnd) : null;
}

// 도전 복습 형식 (하루 동안 고정): 25문제 중 7개는 📝 예문 빈칸에 알맞은 단어 고르기(뜻 없음, 보기 4개),
// 나머지 18개는 6개씩 📝 예문 빈칸 쓰기, 🔊 듣고 쓰기, 한→영 쓰기. 예문이 없는 단어는 빈칸 문제가 되지 않는다.
export function assignListenFormat(items, name, day, label, pool = [], also = null) {
  const rnd = mulberry32(fnv1a32(`${name}|${day}|${label}|listen`));
  const all = shuffleInPlace(items.map((_, i) => i), rnd);
  const nPick = Math.round(items.length * RULES.challengePick / RULES.challengeSize);
  const pickAt = new Map();
  for (const i of all) {
    if (pickAt.size >= nPick) break;
    const choices = pickChoices(items[i], pool, also, rnd);
    if (choices) pickAt.set(i, choices);
  }
  const idx = all.filter((i) => !pickAt.has(i));
  const third = Math.round(idx.length / 3);
  const clozeAt = new Set(idx.filter((i) => items[i].example).slice(0, third));
  const listenAt = new Set(idx.filter((i) => !clozeAt.has(i)).slice(0, third));
  return items.map((w, i) => pickAt.has(i) ? { ...w, round: label, qtype: "pick", choices: pickAt.get(i) }
    : ({ ...w, round: label, qtype: clozeAt.has(i) ? "cloze" : listenAt.has(i) ? "listen" : "type" }));
}

// 예문에서 단어 자리를 빈칸으로: [앞, 뒤] (못 찾으면 null)
export function clozeParts(sentence, english) {
  const esc = english.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const m = new RegExp(`(^|[^A-Za-z])(${esc})(?![A-Za-z])`, "i").exec(sentence);
  if (!m) return null;
  const at = m.index + m[1].length;
  return [sentence.slice(0, at), sentence.slice(at + m[2].length)];
}

// 통과 기준 문구. kind: "new" | "review" | "challenge" (true = review, false = new)
export function passLine(n, kind) {
  const k = kind === true ? "review" : kind === false || !kind ? "new" : kind;
  const R = REWARDS[k];
  const need = Math.floor((n * R.pct) / 100);
  return `${n}문제 중 ${need}개 이상 맞히면 크레딧을 받아요. ${n - need}개까지 틀려도 통과예요. 통과 +${R.base}, 하나만 틀리면 +${R.base + R.near}, 다 맞히면 +${R.base + R.perfect}예요.`;
}
