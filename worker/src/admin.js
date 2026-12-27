// 부모 관리 API. Cloudflare Access(Google 로그인)가 앞단에서 막고,
// Worker 도 Access JWT 를 직접 검증해 허용 이메일만 통과시킨다(Access 설정 실수 대비 이중 확인).
import * as C from "../../engine/credit.js";
import { CONFIG } from "./generated/content.js";
import { withKid, loadAll } from "./db.js";
import { json } from "./api.js";
import { sendReport, buildReport, sendWeekly, buildWeekly, lastWeek } from "./report.js";
import ADMIN_HTML from "./admin.html";

let jwksCache = { at: 0, keys: null };

function b64urlBytes(s) {
  const bin = atob(s.replace(/-/g, "+").replace(/_/g, "/").padEnd(Math.ceil(s.length / 4) * 4, "="));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}

async function accessKeys(team) {
  if (jwksCache.keys && Date.now() - jwksCache.at < 3600_000) return jwksCache.keys;
  const res = await fetch(`https://${team}/cdn-cgi/access/certs`);
  if (!res.ok) throw new Error("certs " + res.status);
  jwksCache = { at: Date.now(), keys: (await res.json()).keys || [] };
  return jwksCache.keys;
}

// 반환: 로그인한 관리자 이메일 또는 null
export async function adminEmail(request, env) {
  const allowed = String(env.ADMIN_EMAILS || "").split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  // 로컬 개발(wrangler dev)에서만: DEV_ADMIN_EMAIL 로 로그인 흉내
  if (env.ENVIRONMENT === "dev" && env.DEV_ADMIN_EMAIL) return env.DEV_ADMIN_EMAIL;
  const token = request.headers.get("cf-access-jwt-assertion");
  if (!token || !env.ACCESS_TEAM_DOMAIN || !env.ACCESS_AUD) return null;
  try {
    const [h, p, s] = token.split(".");
    const header = JSON.parse(new TextDecoder().decode(b64urlBytes(h)));
    const payload = JSON.parse(new TextDecoder().decode(b64urlBytes(p)));
    const jwk = (await accessKeys(env.ACCESS_TEAM_DOMAIN)).find((k) => k.kid === header.kid);
    if (!jwk || header.alg !== "RS256") return null;
    const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
    const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, b64urlBytes(s), new TextEncoder().encode(`${h}.${p}`));
    const aud = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
    const now = Date.now() / 1000;
    if (!ok || !aud.includes(env.ACCESS_AUD) || !(payload.exp > now) || payload.iss !== `https://${env.ACCESS_TEAM_DOMAIN}`) return null;
    const email = String(payload.email || "").toLowerCase();
    return allowed.includes(email) ? email : null;
  } catch {
    return null;
  }
}

function kidName(v) {
  const k = CONFIG.kids.find((x) => x.name === v || x.slug === v);
  if (!k) throw new Error("아이 이름을 확인해 주세요.");
  return k.name;
}

// 관리 화면용 상세 상태 (점수·오답 포함)
async function state(env) {
  const entries = await loadAll(env.DB);
  const { day } = C.seoulParts();
  return {
    day,
    rounds: CONFIG.rounds.map((r) => ({ slug: r.slug, kid: r.kid, label: r.shortLabel, released: r.released, grammar: C.isGrammar(r) })),
    kids: CONFIG.kids.map((k) => ({
      ...C.kidStatus(entries, CONFIG, k.name, day),
      reward: (CONFIG.boxes && CONFIG.boxes.rewards && CONFIG.boxes.rewards[k.name]) || null,
    })),
    entries: entries.slice(-300).reverse(),
    life: {
      items: CONFIG.life || [],
      // 최근 14일 저장값 (날짜를 골라 고칠 수 있게)
      days: Object.fromEntries(CONFIG.kids.map((k) => [k.name, Object.fromEntries(lastDays(day, 14).map((d) => [d, C.lifeDay(entries, k.name, d)]))])),
    },
    daily: Object.fromEntries(CONFIG.kids.map((k) => [k.name, C.dailySummary(entries, k.name, { days: 60, today: day })])),
  };
}

function lastDays(day, n) {
  const t = Date.parse(`${day}T00:00:00Z`);
  return Array.from({ length: n }, (_, i) => new Date(t - i * 86400000).toISOString().slice(0, 10));
}

async function action(body, email, env) {
  const name = kidName(body.name);
  const { day, time } = C.seoulParts();
  const stamp = { name, date: day, time, actor: email };
  return withKid(env.DB, name, async (entries) => {
    switch (body.action) {
      case "adjust": {
        const r = C.adjust(entries, { name, credits: Number(body.credits), note: body.note, day, time, actor: email });
        return r.ok ? r : { ...r, add: [] };
      }
      case "spend": {
        const r = C.spend(entries, { name, day, time, actor: email,
          gameMin: body.gameMin ? Number(body.gameMin) : null, youtubeMin: body.youtubeMin ? Number(body.youtubeMin) : null,
          won: body.won ? Number(body.won) : null, memo: body.note || "" });
        return r.ok ? r : { ...r, add: [] };
      }
      case "save_reset": {
        const r = C.saveReset(entries, { name, day, time, actor: email });
        return r.ok ? r : { ...r, add: [] };
      }
      case "review_extra":
        return { ok: true, reason: "오늘의 복습을 한 번 더 크레딧 받을 수 있게 열었어요 (오늘 한도 +1).",
          add: [C.marker("review_extra", { ...stamp })] };
      case "box_given":
        return { ok: true, reason: "상자 전달을 기록했어요.", add: [C.marker("box_given", { ...stamp, milestone: Number(body.milestone) })] };
      case "studied":
        return { ok: true, reason: "이미 공부함으로 표시했어요.", add: [C.marker("studied", { ...stamp, round: String(body.round) })] };
      case "reopen":
        return { ok: true, reason: "오늘 다시 볼 수 있게 열었어요. 크레딧 규칙은 그대로예요.",
          add: [C.marker("reopen", { ...stamp, round: C.normalizeRound(body.round) })] };
      case "review_override": {
        const parts = Array.isArray(body.parts) ? body.parts.filter((p) => Array.isArray(p) && p.length) : [];
        const slugs = new Set(C.vocabRounds(CONFIG, name).map((r) => r.slug));
        if (!parts.length || parts.some((p) => p.some((s) => !slugs.has(s)))) return { ok: false, reason: "복습 회차를 확인해 주세요.", add: [] };
        return { ok: true, reason: "오늘의 복습을 지정했어요.", add: [C.marker("review_override", { ...stamp, parts })] };
      }
      case "life_set": {
        const days = lastDays(day, 14);
        if (!days.includes(body.day)) return { ok: false, reason: "최근 14일 안의 날짜만 고칠 수 있어요.", add: [] };
        const r = C.setLife(entries, CONFIG, { name, day: body.day, values: body.values || {}, time, actor: email, today: day });
        return r.ok ? r : { ...r, add: [] };
      }
      case "life_reject": {
        if (!lastDays(day, 14).includes(body.day)) return { ok: false, reason: "최근 14일 안의 날짜만 고칠 수 있어요.", add: [] };
        const r = C.lifeReject(entries, name, body.day, { time, actor: email, note: body.note });
        return r.ok ? r : { ...r, add: [] };
      }
      case "life_undo": {
        if (!lastDays(day, 14).includes(body.day)) return { ok: false, reason: "최근 14일 안의 날짜만 고칠 수 있어요.", add: [] };
        return C.lifeUndo(entries, name, body.day);
      }
      case "void": {
        const target = entries.find((e) => e.id === Number(body.id) && !e.voided);
        if (!target) return { ok: false, reason: "취소할 기록이 없어요.", add: [] };
        // 같은 시험 세션의 earn/bonus 는 함께 취소
        const ids = entries.filter((e) => !e.voided && (e.id === target.id ||
          (target.session_id && e.session_id === target.session_id))).map((e) => e.id);
        return { ok: true, reason: `${ids.length}건을 취소했어요.`, add: [], voidIds: ids };
      }
      default:
        return { ok: false, reason: "알 수 없는 작업", add: [] };
    }
  });
}

// 이전 장부(JSON) 가져오기: 장부가 비어 있을 때만. entries 의 balance_after 는 무시하고 credits 로 다시 계산한다.
async function importLedger(body, email, env) {
  const existing = await env.DB.prepare("SELECT COUNT(*) AS n FROM entries").first();
  if (existing.n > 0) return { ok: false, reason: "장부가 비어 있을 때만 가져올 수 있어요." };
  const src = Array.isArray(body.entries) ? body.entries : [];
  const names = new Set(CONFIG.kids.map((k) => k.name));
  const stmts = [];
  let n = 0;
  for (const e of src) {
    if (!names.has(e.name) || e.type === "skip") continue;
    const voided = e.type === "void" ? 1 : 0;
    const type = e.type === "void" ? (e.voided_type || "earn") : e.type;
    const clean = { ...e, type, imported: true, credits: voided ? Number(e.voided_credits) || 0 : Number(e.credits) || 0 };
    delete clean.balance_after;
    stmts.push(env.DB.prepare("INSERT INTO entries (name, type, date, credits, session_id, voided, data) VALUES (?, ?, ?, ?, ?, ?, ?)")
      .bind(clean.name, type, clean.date, clean.credits, voided ? null : (clean.session_id || null), voided, JSON.stringify(clean)));
    n++;
  }
  stmts.push(env.DB.prepare("UPDATE versions SET v = v + 1"));
  // 같은 세션의 earn 이 둘 이상이면 UNIQUE 에 걸린다 → 그런 장부는 먼저 정리 필요
  await env.DB.batch(stmts);
  const entries = await loadAll(env.DB);
  const balances = Object.fromEntries(CONFIG.kids.map((k) => [k.name, C.balance(entries, k.name)]));
  return { ok: true, imported: n, balances, by: email };
}

export async function handleAdmin(request, env, url) {
  const email = await adminEmail(request, env);
  if (!email) return new Response("관리자만 볼 수 있어요.", { status: 403 });
  const path = url.pathname.replace(/\/+$/, "");
  if (path === "/admin") {
    return new Response(ADMIN_HTML, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
  }
  if (path === "/admin/api/state" && request.method === "GET") return json({ ok: true, email, ...(await state(env)) });
  if (path === "/admin/api/export" && request.method === "GET") {
    return json({ version: 3, exported_at: new Date().toISOString(), entries: await loadAll(env.DB) }, 200,
      { "content-disposition": `attachment; filename="vocab-ledger-${C.seoulParts().day}.json"` });
  }
  if (request.method !== "POST") return json({ ok: false }, 405);
  // 다른 사이트에서 관리자 브라우저로 보내는 요청(CSRF) 차단
  if (request.headers.get("origin") && request.headers.get("origin") !== url.origin) return json({ ok: false }, 403);
  const body = await request.json().catch(() => ({}));
  try {
    if (path === "/admin/api/action") {
      const r = await action(body, email, env);
      return json({ ok: !!r.ok, reason: r.reason, balance: r.balance }, r.ok ? 200 : 400);
    }
    if (path === "/admin/api/report") {
      const today = C.seoulParts().day;
      if (body.weekly) {
        const week = lastWeek(today);
        return json(body.preview ? { ok: true, ...buildWeekly(await loadAll(env.DB), week) } : await sendWeekly(env, week));
      }
      const day = /^\d{4}-\d{2}-\d{2}$/.test(String(body.day || "")) && body.day <= today ? body.day : today;
      if (body.preview) return json({ ok: true, ...buildReport(await loadAll(env.DB), day) });
      return json(await sendReport(env, day));
    }
    if (path === "/admin/api/import") return json(await importLedger(body, email, env));
  } catch (err) {
    return json({ ok: false, reason: String(err.message || err) }, 400);
  }
  return json({ ok: false }, 404);
}

// 매일 스냅샷 (cron)
export async function backup(env) {
  const entries = await loadAll(env.DB);
  const { day } = C.seoulParts();
  await env.DB.batch([
    env.DB.prepare("INSERT OR REPLACE INTO backups (day, body) VALUES (?, ?)").bind(day, JSON.stringify(entries)),
    env.DB.prepare("DELETE FROM backups WHERE day NOT IN (SELECT day FROM backups ORDER BY day DESC LIMIT 60)"),
  ]);
}
