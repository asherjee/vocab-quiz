// 하루 요약 메일: 그날 시험·생활·조정·사용 크레딧과 잔액.
// 부모가 관리 화면에서 생활 체크를 승인(저장)할 때 보낸다 (그때가 그날의 최종 결과).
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
    `<div style="color:#6B7785;font-size:12px">관리 페이지에서 승인할 때 자동 발송</div></div>`;
  return { subject, text, html, kids };
}

export async function sendReport(env, day = C.seoulParts().day) {
  if (!env.MAIL_HOOK_URL || !env.MAIL_HOOK_SECRET) return { ok: false, reason: "메일 연결(MAIL_HOOK_URL/SECRET)이 아직 설정되지 않았어요." };
  const r = buildReport(await loadAll(env.DB), day);
  const res = await fetch(env.MAIL_HOOK_URL, {
    method: "POST", headers: { "content-type": "text/plain;charset=utf-8" },
    body: JSON.stringify({ secret: env.MAIL_HOOK_SECRET, subject: r.subject, html: r.html, text: r.text }),
  });
  const body = await res.json().catch(() => null);
  if (!res.ok || !body || !body.ok) return { ok: false, reason: `메일 발송 실패 (${res.status}${body && body.error ? " " + body.error : ""})` };
  return { ok: true, reason: `요약 메일을 보냈어요: ${r.subject}` };
}
