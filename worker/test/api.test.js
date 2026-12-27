// Worker 통합 테스트: 제출 → 즉시 크레딧, 중복, 동시 제출, CORS, 관리 API.
import { describe, it, expect, beforeEach } from "vitest";
import { exports } from "cloudflare:workers";
import { env } from "cloudflare:test";
import { seoulParts } from "../../engine/credit.js";
import { buildWeekly, lastWeek } from "../src/report.js";

const ORIGIN = "http://localhost:8000";

// 테스트마다 빈 장부에서 시작
beforeEach(async () => {
  await env.DB.batch([
    env.DB.prepare("DELETE FROM entries"),
    env.DB.prepare("DELETE FROM submissions"),
    env.DB.prepare("DELETE FROM backups"),
    env.DB.prepare("UPDATE versions SET v = 0"),
  ]);
});
const now = () => { const p = seoulParts(); return `${p.day} ${p.time}`; };
const sid = () => crypto.randomUUID();

function submit(body, origin = ORIGIN) {
  return exports.default.fetch("https://api.test/api/submit", {
    method: "POST",
    headers: { "content-type": "text/plain;charset=utf-8", origin },
    body: JSON.stringify({ event: "first", name: "Joy", round: "DAY 33", first_score: "30", total: "30",
      attempts: 1, date: now(), session_id: sid(), wrong_words_first: "없음", ...body }),
  });
}
const status = (kid) => exports.default.fetch(`https://api.test/api/status?kid=${kid}`, { headers: { origin: ORIGIN } }).then((r) => r.json());
const admin = (path, body) => exports.default.fetch("https://api.test" + path, body
  ? { method: "POST", headers: { "content-type": "application/json", origin: "https://api.test" }, body: JSON.stringify(body) }
  : {}).then((r) => r.json());

describe("제출", () => {
  it("결과에 크레딧이 바로 들어오고 상태에도 반영된다", async () => {
    const res = await submit({});
    expect(res.status).toBe(200);
    expect(res.headers.get("access-control-allow-origin")).toBe(ORIGIN);
    const body = await res.json();
    expect(body.result.totalAwarded).toBe(8);
    expect(body.status.balance).toBe(8);
    const s = await status("joy");
    expect(s.status.balance).toBe(8);
    expect(s.status.rounds["DAY 33"].submittedToday).toBe(true);
  });

  it("같은 세션의 1차/완료는 한 번만 센다", async () => {
    const id = sid();
    await submit({ session_id: id });
    const second = await (await submit({ session_id: id, event: "done", attempts: 2 })).json();
    expect(second.result.duplicate).toBe(true);
    expect((await status("joy")).status.balance).toBe(8);
  });

  it("동시에 세 회차를 내도 하루 보상은 두 개", async () => {
    const rs = await Promise.all(["DAY 33", "DAY 34", "DAY 35"].map((round) => submit({ round })));
    const bodies = await Promise.all(rs.map((r) => r.json()));
    const paid = bodies.filter((b) => b.result.totalAwarded > 0).length;
    expect(paid).toBe(2);
    expect((await status("joy")).status.balance).toBe(16);
  });

  it("문제 수가 다르거나 모르는 단어면 거절", async () => {
    expect((await submit({ total: "29", first_score: "29" })).status).toBe(422);
    expect((await submit({ wrong_words_first: "banana" })).status).toBe(422);
    expect((await submit({ name: "Ian" })).status).toBe(422); // Ian 에게 DAY 33 없음
    expect((await submit({ session_id: "nope" })).status).toBe(422);
  });

  it("허용되지 않은 출처는 CORS 헤더 없음", async () => {
    const res = await submit({}, "https://evil.example");
    expect(res.headers.get("access-control-allow-origin")).toBeNull();
  });

  it("TEST 이름은 기록하지 않음", async () => {
    const b = await (await submit({ name: "TEST" })).json();
    expect(b.ignored).toBe(true);
  });
});

describe("관리", () => {
  it("보너스·차감·사용이 바로 잔액에 반영", async () => {
    await submit({});
    expect((await admin("/admin/api/action", { action: "adjust", name: "Joy", credits: 10, note: "방 정리" })).ok).toBe(true);
    expect((await status("joy")).status.balance).toBe(18);
    expect((await admin("/admin/api/action", { action: "adjust", name: "Joy", credits: -100 })).ok).toBe(false);
    expect((await admin("/admin/api/action", { action: "spend", name: "Joy", gameMin: 20 })).ok).toBe(true);
    expect((await status("joy")).status.balance).toBe(8);
  });

  it("기록 취소는 같은 세션 보너스까지 되돌린다", async () => {
    await submit({});
    const st = await admin("/admin/api/state");
    const earn = st.entries.find((e) => e.type === "earn");
    expect((await admin("/admin/api/action", { action: "void", name: "Joy", id: earn.id })).ok).toBe(true);
    expect((await status("joy")).status.balance).toBe(0);
    // 취소 뒤 같은 회차를 다시 내면 다시 크레딧
    expect((await (await submit({})).json()).result.totalAwarded).toBe(8);
  });

  it("이전 장부 가져오기: void 와 balance_after 를 다시 계산", async () => {
    const r = await admin("/admin/api/import", { entries: [
      { name: "Joy", type: "earn", credits: 5, date: "2026-12-07", round: "DAY 33", session_id: "s-1-1", balance_after: 999 },
      { name: "Joy", type: "void", voided_type: "earn", voided_credits: 5, credits: 0, date: "2026-12-07", round: "DAY 34", session_id: "s-1-2" },
      { name: "Ian", type: "adjust", credits: 3, date: "2026-12-07" },
      { name: "TEST", type: "earn", credits: 5, date: "2026-12-07" },
    ] });
    expect(r.ok).toBe(true);
    expect(r.balances).toEqual({ Joy: 5, Ian: 3 });
    expect((await admin("/admin/api/import", { entries: [] })).ok).toBe(false);
  });

  it("다른 사이트에서 온 POST 는 막는다", async () => {
    const res = await exports.default.fetch("https://api.test/admin/api/action", {
      method: "POST", headers: { origin: "https://evil.example", "content-type": "application/json" },
      body: JSON.stringify({ action: "adjust", name: "Joy", credits: 5 }) });
    expect(res.status).toBe(403);
  });

  it("dev 가 아니면 Access 토큰 없이 403", async () => {
    const { default: worker } = await import("../src/index.js");
    const res = await worker.fetch(new Request("https://api.test/admin"), { ...env, ENVIRONMENT: "production" });
    expect(res.status).toBe(403);
  });

  it("매일 백업 스냅샷", async () => {
    await submit({});
    const { default: worker } = await import("../src/index.js");
    await worker.scheduled({}, env);
    const row = await env.DB.prepare("SELECT body FROM backups").first();
    expect(JSON.parse(row.body).length).toBeGreaterThan(0);
  });
});

describe("생활 크레딧·일별 기록", () => {
  it("날짜별로 저장하고 다시 저장하면 바뀌며, 잔액은 0 아래로 안 내려가고, 일별 요약에 나뉘어 보인다", async () => {
    const { day } = seoulParts();
    let r = await admin("/admin/api/action", { action: "life_set", name: "Joy", day,
      values: { christina: "done", water: true, water_parents: true, lens: true, brace_good: true, laundry: "done" } });
    expect(r.ok).toBe(true);
    expect(r.balance).toBe(8); // 3 + 1×5
    r = await admin("/admin/api/action", { action: "life_set", name: "Joy", day, values: { christina: "missed" } });
    expect(r.balance).toBe(0); // -3 이지만 0 바닥
    await submit({});
    const st = await admin("/admin/api/state");
    expect(st.life.items.length).toBeGreaterThan(0);
    expect(st.life.days.Joy[day].values).toEqual({ christina: "missed" });
    const d = st.daily.Joy.find((x) => x.day === day);
    expect([d.test, d.life, d.net]).toEqual([8, 0, 8]);
    // 생활 크레딧은 아이 화면 "오늘 획득"·상자 누적에 안 들어감
    const s = await status("joy");
    expect([s.status.balance, s.status.today, s.status.box.earned]).toEqual([8, 8, 8]);
  });

  it("아이가 보낸 체크는 크레딧 없이 대기 → 부모가 저장하면 반영·대기 해제", async () => {
    const send = (values, kid = "ian") => exports.default.fetch("https://api.test/api/life", {
      method: "POST", headers: { "content-type": "text/plain;charset=utf-8" }, body: JSON.stringify({ kid, values }) });
    expect((await send({ nope: true })).status).toBe(422);
    const res = await send({ math: 3, lens: true });
    expect(res.status).toBe(200);
    let s = await status("ian");
    expect(s.status.balance).toBe(0);
    expect(s.status.life.claim).toMatchObject({ values: { math: 3, lens: true }, pending: true });
    const { day } = seoulParts();
    let st = await admin("/admin/api/state");
    expect(st.life.days.Ian[day].claim.pending).toBe(true);
    // 부모가 렌즈만 인정하고 저장
    const r = await admin("/admin/api/action", { action: "life_set", name: "Ian", day, values: { lens: true } });
    expect(r.balance).toBe(1);
    s = await status("ian");
    expect(s.status.life.claim.pending).toBe(false);
    expect(s.status.life.values).toEqual({ lens: true });
  });

  it("미래·오래된 날짜와 모르는 항목은 거절", async () => {
    expect((await admin("/admin/api/action", { action: "life_set", name: "Ian", day: "2099-01-01", values: { water: true } })).ok).toBe(false);
    expect((await admin("/admin/api/action", { action: "life_set", name: "Ian", day: "2020-01-01", values: { water: true } })).ok).toBe(false);
    const { day } = seoulParts();
    expect((await admin("/admin/api/action", { action: "life_set", name: "Ian", day, values: { nope: true } })).ok).toBe(false);
  });
});

describe("요약 메일", () => {
  it("오늘 시험·생활 크레딧과 잔액을 요약하고, 연결이 없으면 보내지 않는다", async () => {
    await submit({});
    const { day } = seoulParts();
    await admin("/admin/api/action", { action: "life_set", name: "Joy", day, values: { christina: "done", homework_eng: "missed" } });
    const r = await admin("/admin/api/report", { preview: true });
    expect(r.ok).toBe(true);
    expect(r.subject).toContain("Joy +6");
    expect(r.text).toContain("[생활] 크리스티나 수업 함 +3, 숙제 완료 (영어) 미완료 -5");
    expect(r.text).toContain("[시험] DAY 33 30/30점 +5, DAY 33 만점 보너스 +3");
    expect(r.text).toContain("잔액 6");
    const sent = await admin("/admin/api/report", {});
    expect(sent.ok).toBe(false);
  });

  it("주간 요약: 지난주 월~일만, 통과·미통과·복습 일수·자주 틀린 단어, 취소한 기록 제외", () => {
    const e = (date, kind, credits, first_score, extra = {}) => ({ name: "Joy", type: "earn", date, kind, credits, first_score,
      round: { new: "DAY 40", review: "오늘의 복습" }[kind] || kind, wrong_words: [], note: credits ? "" : `x (80% 미만)`, ...extra });
    const list = [
      e("2026-12-20", "new", 5, "30/30"), // 지난주 전날
      e("2026-12-21", "new", 0, "20/30", { wrong_words: ["civil", "deed"] }),
      e("2026-12-22", "review", 4, "28/30", { wrong_words: ["civil"] }),
      e("2026-12-23", "review", 4, "28/30", { voided: true }),
      e("2026-12-27", "retake", 4, "28/30", { round: "DAY 40" }),
      { name: "Joy", type: "spend", date: "2026-12-24", credits: -3, note: "사용" },
      e("2026-12-28", "new", 5, "25/25"), // 이번 주
    ];
    expect(lastWeek("2026-12-28")).toBe("2026-12-21");
    const r = buildWeekly(list, lastWeek("2026-12-28"));
    expect(r.subject).toContain("주간 12/21~12/27 Joy +5");
    expect(r.text).toContain("[크레딧] 시험 +8 · 사용 -3");
    expect(r.text).toContain("[본 시험] 12/27 DAY 40 두 번째 28/30");
    expect(r.text).toContain("[통과 못 한 시험] 12/21 DAY 40 20/30");
    expect(r.text).toContain("못 받음 (1/5일)");
    expect(r.text).toContain("[자주 틀린 단어] civil (2번)");
  });
});

describe("대시보드", () => {
  it("아이별 이번 주 복습 도장·할 일·가족 목표를 주고 잔액은 주지 않는다", async () => {
    await submit({});
    const res = await exports.default.fetch("https://api.test/api/dashboard");
    const { dashboard: d } = await res.json();
    expect(d.weekDays.length).toBe(7);
    expect(d.kids.map((k) => k.name)).toEqual(["Joy", "Ian"]);
    expect(d.kids[0]).toMatchObject({ slug: "joy", life: "none" });
    expect(d.kids[0].slotsLeft).toBe(1);
    expect(JSON.stringify(d)).not.toContain("balance");
    expect(d.family).toEqual({ bonus: 5, done: false });
  });
});
