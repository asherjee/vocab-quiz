// 요약 메일. 주간: 매주 월요일 07:00 KST 에 지난주(월~일)를 자동으로 보낸다 (사용자 결정 2026-12-27, 그 전에는 승인할 때마다).
// 하루: 관리 화면 "일별 기록" 탭에서 직접 누를 때만 보낸다.
// 메일 발송은 부모 구글 계정의 Apps Script 웹앱(tools/mail_relay.gs)이 한다.
// Worker 는 MAIL_HOOK_URL 로 {secret, subject, html, text} 를 POST 할 뿐, 받는 사람은 Apps Script 에 고정.
import * as C from "../../engine/credit.js";
import { CONFIG } from "./generated/content.js";
import { loadAll } from "./db.js";

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const sign = (n) => (n > 0 ? `+${n}` : String(n));
const GROUPS = [["test", "시험"], ["life", "생활"], ["adjust", "보너스·차감"], ["spend", "사용"]];

// 장부 항목 → 한 줄 설명
function line(e) {
  if (e.type === "earn") return `${e.round} ${e.first_score}점`; // first_score 는 "28/30" 형태
  return e.note || e.type;
}

export function buildReport(entries, day) {
  const kids = CONFIG.kids.map((k) => {
    const rows = entries.filter((e) => !e.voided && e.name === k.name && e.date === day && Number(e.credits));
    const groups = {};
    for (const e of rows) {
      const key = e.type === "earn" || e.type === "bonus" ? "test" : e.type === C.LIFE_TYPE ? "life" : e.type === "spend" ? "spend" : "adjust";
      (groups[key] ||= []).push({ text: line(e), credits: Number(e.credits) });
    }
    // 시험 제출했지만 크레딧 없는 것(연습·미통과)도 보여 준다
    const tried = entries.filter((e) => !e.voided && e.name === k.name && e.date === day && e.type === "earn" && !Number(e.credits));
    const life = C.lifeDay(entries, k.name, day);
    return {
      name: k.name, groups, tried: tried.map(line),
      net: rows.reduce((s, e) => s + Number(e.credits), 0),
      balance: C.balance(entries, k.name),
      pending: !!(life.claim && life.claim.pending),
    };
  });
  const md = `${Number(day.slice(5, 7))}/${Number(day.slice(8))}`;
  const subject = `[크레딧] ${md} ` + kids.map((k) => `${k.name} ${sign(k.net)}`).join(" · ");
  const text = kids.map((k) => [
    `■ ${k.name}  오늘 ${sign(k.net)}  (잔액 ${k.balance})`,
    ...GROUPS.filter(([g]) => k.groups[g]).map(([g, label]) =>
      `  [${label}] ` + k.groups[g].map((x) => `${x.text} ${sign(x.credits)}`).join(", ")),
    ...(k.tried.length ? [`  [크레딧 없는 시험] ${k.tried.join(", ")}`] : []),
    ...(k.pending ? ["  ⏳ 아이가 보낸 생활 체크가 확인 대기 중이에요."] : []),
    ...(!k.net && !k.tried.length ? ["  오늘 기록 없음"] : []),
  ].join("\n")).join("\n\n");
  const html = `<div style="font-family:-apple-system,'Apple SD Gothic Neo',sans-serif;max-width:560px">` +
    `<h2 style="color:#1E3A5F;margin:0 0 12px">${esc(md)} 크레딧 요약</h2>` +
    kids.map((k) => `<div style="border:1px solid #DDE3EA;border-radius:12px;padding:12px 16px;margin-bottom:12px">` +
      `<div style="font-size:18px;font-weight:700;color:#1E3A5F">${esc(k.name)} <span style="color:${k.net < 0 ? "#B23B32" : "#2E7D4F"}">${sign(k.net)}</span>` +
      ` <span style="font-size:14px;color:#6B7785;font-weight:400">잔액 ${k.balance}</span></div>` +
      GROUPS.filter(([g]) => k.groups[g]).map(([g, label]) => `<div style="margin-top:8px"><b>${label}</b> ${sign(k.groups[g].reduce((s, x) => s + x.credits, 0))}` +
        `<ul style="margin:4px 0;padding-left:20px">` + k.groups[g].map((x) => `<li>${esc(x.text)} <b>${sign(x.credits)}</b></li>`).join("") + "</ul></div>").join("") +
      (k.tried.length ? `<div style="margin-top:8px;color:#6B7785">크레딧 없는 시험: ${esc(k.tried.join(", "))}</div>` : "") +
      (k.pending ? `<div style="margin-top:8px;background:#FFF8E8;padding:6px 10px;border-radius:8px">⏳ 아이가 보낸 생활 체크가 확인 대기 중이에요.</div>` : "") +
      (!k.net && !k.tried.length ? `<div style="margin-top:8px;color:#6B7785">오늘 기록 없음</div>` : "") +
      "</div>").join("") +
    `<div style="color:#6B7785;font-size:12px">관리 페이지에서 직접 보낸 메일</div></div>`;
  return { subject, text, html, kids };
}

// ---------- 주간 요약 ----------
const addDays = (day, n) => new Date(Date.parse(`${day}T00:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
const short = (day) => `${Number(day.slice(5, 7))}/${Number(day.slice(8))}`;
export const lastWeek = (day) => addDays(C.weekStart(day), -7);
const groupOf = (e) => (e.type === "earn" || e.type === "bonus" ? "test" : e.type === C.LIFE_TYPE ? "life" : e.type === "spend" ? "spend" : "adjust");
const REVIEWS = [["review", "오늘의 복습"], ["challenge", "도전 복습"], ["grammar_review", "문법 복습"]];

// week: 그 주 월요일
export function buildWeekly(entries, week) {
  const end = addDays(week, 6);
  const kids = CONFIG.kids.map((k) => {
    const mine = entries.filter((e) => !e.voided && e.name === k.name && e.date >= week && e.date <= end);
    const sums = {};
    for (const e of mine) if (Number(e.credits)) sums[groupOf(e)] = (sums[groupOf(e)] || 0) + Number(e.credits);
    const earns = mine.filter((e) => e.type === "earn");
    const failed = (e) => !Number(e.credits) && /미만\)$/.test(e.note || "");
    const score = (e) => `${short(e.date)} ${e.round}${e.kind === "retake" ? " 두 번째" : ""} ${e.first_score}`;
    // 자주 틀린 단어: 문법 문제 번호는 빼고, 두 번 이상 틀린 것만
    const count = new Map();
    for (const e of earns) if (e.track !== "grammar") for (const w of e.wrong_words || []) if (!/^Q\d/.test(w)) count.set(w, (count.get(w) || 0) + 1);
    const wrong = [...count].filter(([, n]) => n > 1).sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).slice(0, 8);
    const pending = Array.from({ length: 7 }, (_, i) => addDays(week, i)).filter((d) => {
      const life = C.lifeDay(entries, k.name, d);
      return !!(life.claim && life.claim.pending);
    });
    return {
      name: k.name, sums, balance: C.balance(entries, k.name),
      net: Object.values(sums).reduce((s, n) => s + n, 0),
      tests: earns.filter((e) => (e.kind === "new" || e.kind === "retake") && !failed(e)).map(score),
      failed: earns.filter(failed).map(score),
      reviews: REVIEWS.map(([kind, label]) => [label, new Set(earns.filter((e) => e.kind === kind && Number(e.credits) > 0).map((e) => e.date)).size]).filter(([, n]) => n),
      days: C.reviewDays(entries, k.name, week).length,
      bonus: mine.some((e) => e.type === "bonus" && e.kind === "weekly"),
      wrong: wrong.map(([w, n]) => `${w} (${n}번)`), pending: pending.map(short),
    };
  });
  const range = `${short(week)}~${short(end)}`;
  const rows = (k) => [
    ["크레딧", GROUPS.filter(([g]) => k.sums[g]).map(([g, label]) => `${label} ${sign(k.sums[g])}`).join(" · ") || "기록 없음"],
    ["본 시험", k.tests.join(", ") || "없음"],
    ...(k.failed.length ? [["통과 못 한 시험", k.failed.join(", ")]] : []),
    ["복습 통과", k.reviews.map(([label, n]) => `${label} ${n}일`).join(" · ") || "없음"],
    [`주 ${C.RULES.weeklyReviewDays}일 보너스`, k.bonus ? "받음 ✅" : `못 받음 (${k.days}/${C.RULES.weeklyReviewDays}일)`],
    ...(k.wrong.length ? [["자주 틀린 단어", k.wrong.join(", ")]] : []),
    ...(k.pending.length ? [["⏳ 확인 대기", `${k.pending.join(", ")} 생활 체크를 아직 승인하지 않았어요.`]] : []),
  ];
  const subject = `[크레딧] 주간 ${range} ` + kids.map((k) => `${k.name} ${sign(k.net)}`).join(" · ");
  const text = kids.map((k) => [`■ ${k.name}  한 주 ${sign(k.net)}  (지금 잔액 ${k.balance})`,
    ...rows(k).map(([label, v]) => `  [${label}] ${v}`)].join("\n")).join("\n\n");
  const html = `<div style="font-family:-apple-system,'Apple SD Gothic Neo',sans-serif;max-width:560px">` +
    `<h2 style="color:#1E3A5F;margin:0 0 12px">${esc(range)} 주간 요약</h2>` +
    kids.map((k) => `<div style="border:1px solid #DDE3EA;border-radius:12px;padding:12px 16px;margin-bottom:12px">` +
      `<div style="font-size:18px;font-weight:700;color:#1E3A5F">${esc(k.name)} <span style="color:${k.net < 0 ? "#B23B32" : "#2E7D4F"}">${sign(k.net)}</span>` +
      ` <span style="font-size:14px;color:#6B7785;font-weight:400">지금 잔액 ${k.balance}</span></div>` +
      rows(k).map(([label, v]) => `<div style="margin-top:8px"><b>${esc(label)}</b><br>${esc(v)}</div>`).join("") + "</div>").join("") +
    `<div style="color:#6B7785;font-size:12px">매주 월요일 아침 7시에 자동으로 보내요. 하루 기록은 관리 페이지 "일별 기록"에서 볼 수 있어요.</div></div>`;
  return { subject, text, html, kids };
}

export async function sendWeekly(env, week = lastWeek(C.seoulParts().day)) {
  return send(env, async () => buildWeekly(await loadAll(env.DB), week));
}

export async function sendReport(env, day = C.seoulParts().day) {
  return send(env, async () => buildReport(await loadAll(env.DB), day));
}

async function send(env, build) {
  if (!env.MAIL_HOOK_URL || !env.MAIL_HOOK_SECRET) return { ok: false, reason: "메일 연결(MAIL_HOOK_URL/SECRET)이 아직 설정되지 않았어요." };
  const r = await build();
  const res = await fetch(env.MAIL_HOOK_URL, {
    method: "POST", headers: { "content-type": "text/plain;charset=utf-8" },
    body: JSON.stringify({ secret: env.MAIL_HOOK_SECRET, subject: r.subject, html: r.html, text: r.text }),
  });
  const body = await res.json().catch(() => null);
  if (!res.ok || !body || !body.ok) return { ok: false, reason: `메일 발송 실패 (${res.status}${body && body.error ? " " + body.error : ""})` };
  return { ok: true, reason: `요약 메일을 보냈어요: ${r.subject}` };
}
