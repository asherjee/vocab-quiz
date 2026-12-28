// 크레딧 엔진 테스트 (node --test engine/)
// 이전 test_ledger.py 의 규칙 시나리오를 옮겼다.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import * as C from "./credit.js";

const config = JSON.parse(readFileSync(new URL("../content/rounds.json", import.meta.url), "utf8"));

// 장부에 결과를 하나 기록하고 entries 를 갱신해 돌려준다.
function rec(entries, o) {
  const { result, add } = C.recordResult(entries, config, {
    name: "Joy", round: "DAY 35", firstScore: 30, total: 30, attempts: 1,
    day: "2026-12-10", time: "09:00", sessionId: "s" + Math.random(), ...o,
  });
  return { result, entries: entries.concat(add) };
}

test("80% 기준(내림)과 만점/하나 틀림 보너스", () => {
  let r = rec([], { firstScore: 24, total: 30 });
  assert.equal(r.result.totalAwarded, 5);
  r = rec([], { firstScore: 23, total: 30 });
  assert.equal(r.result.totalAwarded, 0);
  r = rec([], { firstScore: 30, total: 30 });
  assert.equal(r.result.totalAwarded, 8);
  r = rec([], { firstScore: 29, total: 30 });
  assert.equal(r.result.totalAwarded, 7);
  r = rec([], { firstScore: 17, total: 22 }); // floor(17.6)=17
  assert.equal(r.result.awarded, 5);
});

test("오늘의 복습은 90% 기준(내림)", () => {
  // DAY 35 는 12-08 출시 → 12-10 복습은 DAY 34+35
  let r = rec([], { round: "오늘의 복습", firstScore: 54, total: 60 });
  assert.equal(r.result.kind, "review");
  assert.equal(r.result.awarded, 4);
  r = rec([], { round: "오늘의 복습", firstScore: 53, total: 60 });
  assert.equal(r.result.awarded, 0);
});

test("새 시험 두 번째 기회: 다음 날 한 번, 복습과 같은 4/5/6", () => {
  // Joy DAY 36(12-09 공개) — 다음 회차 DAY 37 은 12-14 공개
  const j = (o) => ({ round: "DAY 36", ...o });
  // 같은 날 다시 보면 두 번째 기회가 아니라 반복(0)
  let { entries } = rec([], j({ firstScore: 10 }));
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 36", "2026-12-10", config), null);
  assert.equal(rec(entries, j({ firstScore: 30 })).result.kind, "repeat");
  assert.match(rec([], j({ firstScore: 10 })).result.reason, /내일 한 번 더/);
  // 다음 날: 30/30 이면 6, 하루 한도 1칸 사용
  const d2 = "2026-12-11";
  assert.equal(C.kidStatus(entries, config, "Joy", d2).rounds["DAY 36"].retake, true);
  let r = rec(entries, j({ firstScore: 30, day: d2 }));
  assert.equal(r.result.kind, "retake");
  assert.equal(r.result.totalAwarded, 6);
  assert.equal(C.rewardedRoundsToday(r.entries, "Joy", d2).length, 1);
  // 세 번째는 같은 날 반복
  assert.equal(rec(r.entries, j({ firstScore: 30, day: d2 })).result.kind, "repeat");
  // 그다음 날은 기회 없음 → 연습
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 36", "2026-12-12", config), null);
  assert.equal(rec(entries, j({ firstScore: 30, day: "2026-12-12" })).result.kind, "practice");

  // 1차 24/30(5) → 다음 날은 1차와 상관없이 29/30 → 5, 27/30(90%) → 4, 26/30 → 0
  ({ entries } = rec([], j({ firstScore: 24 })));
  for (const [score, want] of [[29, 5], [27, 4], [26, 0]]) {
    r = rec(entries, j({ firstScore: score, day: d2 }));
    assert.equal(r.result.totalAwarded, want);
    assert.equal(C.balance(r.entries, "Joy"), 5 + want);
    assert.equal(C.rewardedRoundsToday(r.entries, "Joy", d2).length, want ? 1 : 0);
    assert.equal(C.retakeInfo(r.entries, "Joy", "DAY 36", d2, config), null);
  }
  // 같은 날 오늘의 복습도 받을 수 있다 (두 번째 기회 + 복습 = 2칸)
  r = rec(entries, j({ firstScore: 30, day: d2 }));
  const rv = rec(r.entries, { round: "오늘의 복습", firstScore: 30, day: d2 });
  assert.equal(rv.result.totalAwarded, 6);

  // 다음 날 새 회차가 나와 있으면 기회 없이 복습으로: DAY 35(12-10) → 12-11 엔 DAY 36 이 이미 공개
  ({ entries } = rec([], { round: "DAY 35", firstScore: 20 }));
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 35", d2, config), null);
  // 만점이면 기회 없음, 규칙 시작일(12-10) 전에 본 시험도 없음
  ({ entries } = rec([], j({ firstScore: 30 })));
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 36", d2, config), null);
  ({ entries } = rec([], j({ firstScore: 20, day: "2026-12-09" })));
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 36", "2026-12-10", config), null);
});

test("하루 보상은 두 개까지", () => {
  let { entries } = rec([], { round: "DAY 33" });
  ({ entries } = rec(entries, { round: "DAY 34" }));
  const r = rec(entries, { round: "DAY 35" });
  assert.equal(r.result.totalAwarded, 0);
  assert.match(r.result.reason, /2번/);
});

test("이미 본 회차를 다음 날 다시 보면 연습", () => {
  let { entries } = rec([], { round: "DAY 35", day: "2026-12-09" });
  const r = rec(entries, { round: "DAY 35", day: "2026-12-10" });
  assert.equal(r.result.kind, "practice");
  assert.equal(r.result.totalAwarded, 0);
});

test("studied 표시는 그날부터 연습", () => {
  const entries = [C.marker("studied", { name: "Ian", round: "Unit 14", date: "2026-12-10" })];
  const r = rec(entries, { name: "Ian", round: "Unit 14", total: 25, firstScore: 25 });
  assert.equal(r.result.kind, "practice");
});

test("같은 세션은 한 번만", () => {
  let { entries } = rec([], { sessionId: "abc" });
  const r = rec(entries, { sessionId: "abc" });
  assert.equal(r.result.duplicate, true);
  assert.equal(C.balance(r.entries, "Joy"), 8);
});

test("TEST 이름은 무시", () => {
  const r = rec([], { name: "TEST" });
  assert.equal(r.result.ignored, true);
  assert.equal(r.entries.length, 0);
});

test("Joy 와 Ian 은 따로 센다", () => {
  let { entries } = rec([], { round: "DAY 33" });
  ({ entries } = rec(entries, { round: "DAY 34" }));
  const r = rec(entries, { name: "Ian", round: "Unit 15", total: 25, firstScore: 25 });
  assert.equal(r.result.totalAwarded, 8);
});

test("취소(void)된 항목은 잔액·누적·하루 한도에서 빠진다", () => {
  let { entries } = rec([], { round: "DAY 33" });
  entries = entries.map((e) => ({ ...e, voided: true }));
  assert.equal(C.balance(entries, "Joy"), 0);
  assert.equal(C.lifetimeEarned(entries, "Joy"), 0);
  const r = rec(entries, { round: "DAY 33" });
  assert.equal(r.result.totalAwarded, 8);
});

test("사용: 5크레딧 단위, 게임 하루 30분, 잔액 밑으로 불가", () => {
  const base = [C.adjust([], { name: "Joy", credits: 50, day: "2026-12-10", time: "10:00" }).add[0]];
  assert.equal(C.spend(base, { name: "Joy", gameMin: 15, day: "2026-12-10", time: "11:00" }).ok, false);
  let s = C.spend(base, { name: "Joy", gameMin: 20, day: "2026-12-10", time: "11:00" });
  assert.equal(s.ok, true);
  assert.equal(s.balance, 40);
  const after = base.concat(s.add);
  assert.equal(C.spend(after, { name: "Joy", gameMin: 20, day: "2026-12-10", time: "12:00" }).ok, false);
  assert.equal(C.spend(after, { name: "Joy", won: 5000, day: "2026-12-10", time: "12:00" }).ok, false);
  assert.equal(C.spend(after, { name: "Joy", won: 1000, day: "2026-12-10", time: "12:00" }).balance, 30);
});

test("차감은 잔액 범위 안에서만", () => {
  assert.equal(C.adjust([], { name: "Joy", credits: -5, day: "2026-12-10", time: "10:00" }).ok, false);
  assert.equal(C.adjust([], { name: "Joy", credits: 0, day: "2026-12-10", time: "10:00" }).ok, false);
});

test("보석 상자: 300 단위, 전달 기록", () => {
  const entries = [{ name: "Ian", type: "earn", credits: 305, date: "2026-12-01" }];
  let p = C.boxProgress(entries, "Ian");
  assert.deepEqual(p.unclaimed, [300]);
  assert.equal(p.target, 600);
  p = C.boxProgress(entries.concat(C.marker("box_given", { name: "Ian", milestone: 300, date: "2026-12-02" })), "Ian");
  assert.deepEqual(p.unclaimed, []);
});

test("복습 회차: 요일별 계획 (Joy 월수 예전 회차 순환 / Ian 매일 최신)", () => {
  const rr = (n, d) => C.reviewRounds(config, n, d).map((r) => r.slug).join("+");
  // Joy: 목 최신, 금 직전, 토·일 예전 회차, 오늘 공개 회차는 그날 복습에 없음
  assert.equal(rr("Joy", "2026-12-10"), "day36");
  assert.equal(rr("Joy", "2026-12-11"), "day35");
  assert.equal(rr("Joy", "2026-12-12"), "day33");
  assert.equal(rr("Joy", "2026-12-13"), "day34");
  assert.equal(rr("Joy", "2026-12-14"), "day36"); // DAY 37 은 그날 17시 공개 → 아직 아님
  assert.equal(rr("Joy", "2026-12-15"), "day37");
  // Ian: 매일 시험 본 최신 Unit (새 Unit 은 매주 월 17:00, 공개 다음 날부터)
  assert.equal(rr("Ian", "2026-12-10"), "unit16");
  assert.equal(rr("Ian", "2026-12-14"), "unit16");
  // 12/14 Wonders 1 공개, Unit 17 은 12/17(목) 07:00 으로 미룸
  assert.equal(rr("Ian", "2026-12-15"), "wonders1");
  assert.equal(rr("Ian", "2026-12-17"), "wonders1"); // Unit 17 은 그날 공개 → 다음 날부터 복습
  assert.equal(rr("Ian", "2026-12-18"), "unit17");
  // 같은 날은 언제 불러도 같다
  assert.equal(rr("Ian", "2026-12-21"), rr("Ian", "2026-12-21"));
});

test("Ian 복습 단어: 25문제, 날마다 반씩 번갈아 겹치지 않음", () => {
  const load = (s) => JSON.parse(readFileSync(new URL(`../content/words/${s}.json`, import.meta.url), "utf8")).words;
  const bySlug = { unit14: load("unit14"), unit15: load("unit15") };
  const cfg = { ...config, kids: config.kids.map((k) => (k.name === "Ian" ? { ...k, review: { words: "alternate-halves" } } : k)) };
  const a = C.reviewWords(cfg, "Ian", "2026-12-09", ["unit14", "unit15"], bySlug).map((w) => w.english);
  const b = C.reviewWords(cfg, "Ian", "2026-12-10", ["unit14", "unit15"], bySlug).map((w) => w.english);
  assert.equal(a.length, 25);
  assert.equal(b.length, 25);
  assert.equal(a.filter((w) => b.includes(w)).length, 0);
});

test("관리자 복습 분할: A/B 각각 복습으로 인정, 하루 한도는 공유", () => {
  const entries = [C.marker("review_override", { name: "Joy", date: "2026-12-10", parts: [["day34"], ["day35"]] })];
  assert.deepEqual(C.reviewParts(config, entries, "Joy", "2026-12-10").map((p) => p.label), ["오늘의 복습 A", "오늘의 복습 B"]);
  let r = rec(entries, { round: "오늘의 복습 A" });
  assert.equal(r.result.kind, "review");
  r = rec(r.entries, { round: "오늘의복습 B" });
  assert.equal(r.result.totalAwarded, 6); // 복습 만점 4+2
  r = rec(r.entries, { round: "DAY 33" });
  assert.equal(r.result.totalAwarded, 0);
});

test("공개 상태: 오늘 제출·가능 여부·잔액만", () => {
  let { entries } = rec([], { round: "DAY 35" });
  const s = C.kidStatus(entries, config, "Joy", "2026-12-10");
  assert.equal(s.balance, 8);
  assert.equal(s.today, 8);
  assert.equal(s.rounds["DAY 35"].submittedToday, true);
  assert.equal(s.rounds["DAY 33"].canEarn, true);
  assert.equal(s.review[0].canEarn, true);
  assert.equal(JSON.stringify(s).includes("first_score"), false);
});

test("재응시 허용은 화면 잠금만 풀고 크레딧은 그대로", () => {
  let { entries } = rec([], { round: "DAY 35" });
  entries = entries.concat(C.marker("reopen", { name: "Joy", round: "DAY 35", date: "2026-12-10" }));
  assert.equal(C.kidStatus(entries, config, "Joy", "2026-12-10").rounds["DAY 35"].submittedToday, false);
  assert.equal(rec(entries, { round: "DAY 35" }).result.totalAwarded, 0);
});

test("마일스톤 도달 알림", () => {
  const entries = [{ name: "Joy", type: "earn", credits: 295, date: "2026-12-01" }];
  const r = rec(entries, { round: "DAY 35" });
  assert.deepEqual(r.result.milestonesReached, [300]);
});

test("날짜 파싱: 한 자리 시간 허용", () => {
  assert.deepEqual(C.parseStamp("2026-12-08 8:07:50"), { day: "2026-12-08", time: "08:07" });
  assert.equal(C.parseStamp("12/08"), null);
});

// ---------- 생활 크레딧 ----------

// setLife/claimLife 결과를 장부에 반영 (취소 + 추가)
function applyLife(entries, r) {
  let nextId = Math.max(0, ...entries.map((e) => e.id || 0)) + 1;
  const kept = entries.map((e) => (r.voidIds && r.voidIds.includes(e.id) ? { ...e, voided: true } : e));
  return kept.concat(r.add.map((e) => ({ ...e, id: nextId++ })));
}
const DAY = "2026-12-10";
const rich = (n) => Array.from({ length: n }, (_, i) => ({ id: 1000 + i, name: "Joy", type: "earn", credits: 5, date: "2026-12-01", round: "R" + i }));

test("생활 크레딧: 항목별 계산과 수학 쪽당 2, 하루 최대 20(10쪽)", () => {
  const r = C.setLife(rich(4), config, { name: "Ian", day: DAY, today: DAY, values: {
    christina: "done", homework: "done", math: 11, water: true, water_parents: true, laundry: "done", lens: true, brace_good: true } });
  assert.equal(r.ok, true);
  // 3 + 3 + 20(11쪽×2=22지만 최대 20) + 1 + 1 + 1 + 1 + 1
  assert.equal(r.total, 31);
  assert.equal(r.add.filter((e) => e.type === "life").find((e) => e.item === "math").credits, 20);
});

test("생활 크레딧: 하루 차감 한도 8, 잔액 0 바닥", () => {
  // 잔액 20: -3 -5 -1 -3 -3 = -15 → 한도 -8
  let r = C.setLife(rich(4), config, { name: "Joy", day: DAY, today: DAY, values: {
    christina: "missed", homework: "missed", laundry: "missed", brace_school: true, brace_night: true } });
  assert.equal(r.total, -8);
  assert.equal(r.balance, 12);
  assert.equal(r.add.find((e) => e.item === "_limit").credits, 7);
  // 잔액 5 에서 -8 → 0 까지만
  r = C.setLife(rich(1), config, { name: "Joy", day: DAY, today: DAY, values: { homework: "missed", brace_school: true } });
  assert.equal(r.balance, 0);
  assert.equal(r.total, -5);
  // 잔액 0 이어도 플러스는 먼저 상쇄
  r = C.setLife([], config, { name: "Joy", day: DAY, today: DAY, values: { christina: "done", brace_school: true } });
  assert.equal(r.total, 0);
});

test("생활 크레딧: 같은 날 다시 저장하면 이전 기록을 바꾼다", () => {
  let entries = [{ id: 1, name: "Ian", type: "earn", credits: 5, date: DAY, round: "Unit 15" }];
  let r = C.setLife(entries, config, { name: "Ian", day: DAY, today: DAY, values: { christina: "done", water: true } });
  entries = applyLife(entries, r);
  assert.equal(C.balance(entries, "Ian"), 9);
  r = C.setLife(entries, config, { name: "Ian", day: DAY, today: DAY, values: { christina: "missed" } });
  entries = applyLife(entries, r);
  assert.equal(C.balance(entries, "Ian"), 2);
  assert.deepEqual(C.lifeDay(entries, "Ian", DAY).values, { christina: "missed" });
  // 그대로 다시 저장하면 확인 표시만
  r = C.setLife(entries, config, { name: "Ian", day: DAY, today: DAY, values: { christina: "missed" } });
  assert.deepEqual(r.add.map((e) => e.type), ["life_ok"]);
  // 생활 크레딧은 보석 상자 누적·오늘 시험 획득에 안 들어감
  assert.equal(C.lifetimeEarned(entries, "Ian"), 5);
  assert.equal(C.todayEarned(entries, "Ian", DAY), 5);
  // 관리 페이지 보호자 보너스(adjust)도 상자 누적에 안 들어감
  const b = C.adjust(entries, { name: "Ian", credits: 10, note: "보너스", day: DAY, time: "20:00" });
  assert.ok(b.ok);
  assert.equal(C.lifetimeEarned([...entries, ...b.add], "Ian"), 5);
});

test("생활 크레딧: 아이가 보낸 체크는 크레딧 없이 확인 대기, 부모가 저장하면 해제", () => {
  let entries = [];
  let r = C.claimLife(entries, config, { name: "Ian", day: DAY, time: "20:00", values: { math: 3, lens: true, nope: undefined } });
  assert.equal(r.ok, false); // 모르는 항목
  r = C.claimLife(entries, config, { name: "Ian", day: DAY, time: "20:00", values: { math: 3, lens: true, water: false } });
  entries = applyLife(entries, r);
  assert.equal(C.balance(entries, "Ian"), 0);
  let d = C.lifeDay(entries, "Ian", DAY);
  assert.deepEqual([d.claim.values, d.claim.pending], [{ math: 3, lens: true }, true]);
  r = C.setLife(entries, config, { name: "Ian", day: DAY, today: DAY, time: "21:00", values: { math: 3, lens: true } });
  entries = applyLife(entries, r);
  d = C.lifeDay(entries, "Ian", DAY);
  assert.equal(d.claim.pending, false);
  assert.equal(C.balance(entries, "Ian"), 7); // 수학 3쪽×2 + 렌즈 1
  // 다시 보내면 다시 대기
  entries = applyLife(entries, C.claimLife(entries, config, { name: "Ian", day: DAY, time: "21:30", values: { math: 4 } }));
  assert.equal(C.lifeDay(entries, "Ian", DAY).claim.pending, true);
  assert.equal(C.lifeStatus(entries, config, "Ian", DAY).values.math, 3);
});

test("생활 크레딧: 잘못된 값·미래 날짜 거절", () => {
  assert.equal(C.setLife([], config, { name: "Joy", day: "2026-12-11", today: DAY, values: {} }).ok, false);
  assert.equal(C.setLife([], config, { name: "Joy", day: DAY, values: { nope: true } }).ok, false);
  assert.equal(C.setLife([], config, { name: "Joy", day: DAY, values: { christina: "maybe" } }).ok, false);
  // 수학문제집은 Ian 만
  assert.equal(C.setLife([], config, { name: "Joy", day: DAY, values: { math: 2 } }).ok, false);
  assert.equal(C.lifeItems(config, "Joy").some((i) => i.id === "math"), false);
});

test("주간 복습 보너스: 한 주에 복습 통과 5일째에 +5 한 번", () => {
  assert.equal(C.weekStart("2026-12-09"), "2026-12-07"); // 수 → 월
  assert.equal(C.weekStart("2026-12-13"), "2026-12-07"); // 일 → 월
  let entries = [];
  const days = ["2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12"];
  const got = [];
  for (const day of days) {
    const r = rec(entries, { name: "Ian", round: "오늘의 복습", firstScore: 25, total: 25, day });
    entries = r.entries;
    got.push(r.result.weeklyBonus);
  }
  assert.deepEqual(got, [0, 0, 0, 0, 5, 0]);
  // 다음 주는 새로 셈
  const r = rec(entries, { name: "Ian", round: "오늘의 복습", firstScore: 25, total: 25, day: "2026-12-14" });
  assert.equal(r.result.weeklyBonus, 0);
});

test("날짜별 요약: 시험·생활·조정·사용 나눠 합계", () => {
  const entries = [
    { name: "Joy", type: "earn", credits: 5, date: "2026-12-09", note: "DAY 35 1차" },
    { name: "Joy", type: "bonus", credits: 3, date: "2026-12-09", note: "만점" },
    { name: "Joy", type: "life", credits: -10, date: "2026-12-09", note: "전날 숙제 미완료" },
    { name: "Joy", type: "spend", credits: -5, date: "2026-12-10", note: "게임 10분" },
    { name: "Joy", type: "adjust", credits: 2, date: "2026-12-10", note: "보너스" },
    { name: "Joy", type: "earn", credits: 5, date: "2026-12-10", voided: true },
    { name: "Ian", type: "earn", credits: 5, date: "2026-12-10" },
    { name: "Joy", type: "earn", credits: 5, date: "2026-10-01" },
  ];
  const d = C.dailySummary(entries, "Joy", { days: 30, today: "2026-12-10" });
  assert.deepEqual(d.map((x) => [x.day, x.test, x.life, x.adjust, x.spend, x.net]), [
    ["2026-12-10", 0, 0, 2, -5, -3],
    ["2026-12-09", 8, -10, 0, 0, -2],
  ]);
});

test("가족 목표: 둘 다 이번 주 복습 5일이면 각자 +5, 한 번만", () => {
  let entries = [];
  const week = ["2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11"];
  for (const day of week) entries = rec(entries, { name: "Ian", round: "오늘의 복습", firstScore: 25, total: 25, day }).entries;
  for (const day of week.slice(0, 4)) entries = rec(entries, { name: "Joy", round: "오늘의 복습", firstScore: 30, total: 30, day }).entries;
  assert.deepEqual(C.familyBonusDue(entries, config, "2026-12-11"), []); // Joy 는 4일
  entries = rec(entries, { name: "Joy", round: "오늘의 복습", firstScore: 30, total: 30, day: "2026-12-12" }).entries;
  assert.deepEqual(C.familyBonusDue(entries, config, "2026-12-12"), ["Joy", "Ian"]);
  entries = entries.concat(C.familyBonusEntry("Joy", "2026-12-12"), C.familyBonusEntry("Ian", "2026-12-12"));
  assert.deepEqual(C.familyBonusDue(entries, config, "2026-12-13"), []);
  // 대시보드: 잔액 없이 노력만
  const d = C.dashboard(entries, config, "2026-12-12");
  assert.equal(d.weekDays.length, 7);
  assert.equal(d.family.done, true);
  assert.deepEqual(d.kids.map((k) => k.reviewDays.length), [5, 5]);
  assert.equal("balance" in d.kids[0], false);
});

test("크리스티나 질문 2개 이상 +2", () => {
  const r = C.setLife([], config, { name: "Joy", day: DAY, today: DAY, values: { christina: "done", christina_q: true } });
  assert.equal(r.total, 5);
});

test("오늘 +N: 시험·생활·보너스·사용 합계 (사용은 따로 보임)", () => {
  let entries = rec([], { name: "Joy", round: "DAY 35", firstScore: 30, total: 30, day: DAY }).entries; // +8
  entries = applyLife(entries, C.setLife(entries, config, { name: "Joy", day: DAY, today: DAY, values: { christina: "done" } })); // +3
  entries = entries.concat({ id: 900, name: "Joy", type: "adjust", credits: 8, date: DAY }, { id: 901, name: "Joy", type: "spend", credits: -5, date: DAY });
  const st = C.kidStatus(entries, config, "Joy", DAY);
  assert.deepEqual(st.todayParts, { test: 8, life: 3, adjust: 8, spend: -5, total: 14 });
  assert.equal(st.today, 8);
  // 사용 메모가 기록에 남는다
  const sp = C.spend(entries, { name: "Joy", gameMin: 10, day: DAY, time: "20:00", memo: "유투브" });
  assert.equal(sp.add[0].note, "게임 10분 사용 (유투브)");
  // 유투브는 게임과 따로 하루 30분
  let e2 = entries.concat({ ...sp.add[0], id: 950 }, { id: 949, name: "Joy", type: "adjust", credits: 50, date: DAY });
  const yt = C.spend(e2, { name: "Joy", youtubeMin: 30, day: DAY, time: "20:05" });
  assert.equal(yt.ok, true);
  assert.equal(yt.add[0].note, "유투브 30분 사용");
  assert.equal(yt.add[0].credits, -15);
  e2 = e2.concat({ ...yt.add[0], id: 951 });
  assert.deepEqual(C.usedToday(e2, "Joy", DAY), { game: 10, youtube: 30, won: 0 });
  assert.equal(C.spend(e2, { name: "Joy", youtubeMin: 10, day: DAY, time: "20:06" }).ok, false);
  assert.equal(C.spend(e2, { name: "Joy", gameMin: 10, youtubeMin: 10, day: DAY, time: "20:06" }).ok, false);
});

test("공개 시각: Joy 는 공개일 17:00 부터", () => {
  const r37 = config.rounds.find((r) => r.slug === "day37");
  assert.equal(C.releaseAt(config, r37), "2026-12-14 17:00");
  assert.equal(C.isReleased(config, r37, "2026-12-14", "16:59"), false);
  assert.equal(C.isReleased(config, r37, "2026-12-14", "17:00"), true);
  assert.equal("DAY 37" in C.kidStatus([], config, "Joy", "2026-12-14", "08:00").rounds, false);
  assert.equal("DAY 37" in C.kidStatus([], config, "Joy", "2026-12-14", "17:30").rounds, true);
  // 이미 연 DAY 36 은 그날 0시부터
  assert.equal(C.isReleased(config, config.rounds.find((r) => r.slug === "day36"), "2026-12-09", "17:00"), true);
  // Ian 은 시각 설정 없음 → 0시
  assert.equal(C.isReleased(config, config.rounds.find((r) => r.slug === "unit16"), "2026-12-11", "00:00"), true);
});

test("복습: 아직 안 푼 새 회차는 다음 날 복습에 안 나온다", () => {
  const d35 = rec([], { name: "Joy", round: "DAY 35", firstScore: 30, total: 30, day: "2026-12-08" }).entries;
  // DAY 36 을 12/9 에 안 풀었으면 12/10(목, 최신) 복습은 DAY 35
  assert.equal(C.reviewRounds(config, "Joy", "2026-12-10", d35).map((r) => r.slug).join(), "day35");
  assert.deepEqual(C.reviewParts(config, d35, "Joy", "2026-12-10")[0].rounds, ["day35"]);
  // 풀었으면(통과 못 해도) DAY 36
  const done = rec(d35, { name: "Joy", round: "DAY 36", firstScore: 10, total: 30, day: "2026-12-09" }).entries;
  assert.equal(C.reviewRounds(config, "Joy", "2026-12-10", done).map((r) => r.slug).join(), "day36");
});

test("학원 시험: 생활에서 통과 5 / 1개 틀림 8 / 만점 10, 보석 상자에 쌓임", () => {
  const before = C.boxProgress([], "Joy").earned;
  const r = C.setLife([], config, { name: "Joy", day: DAY, today: DAY, values: { academy_test: "perfect", water: true } });
  assert.equal(r.ok, true);
  const entries = applyLife([], r);
  assert.equal(C.balance(entries, "Joy"), 11); // 10 + 물 1
  assert.equal(C.boxProgress(entries, "Joy").earned, before + 10); // 물은 상자에 안 쌓임
  const p = applyLife([], C.setLife([], config, { name: "Ian", day: DAY, today: DAY, values: { academy_test: "pass" } }));
  assert.equal(C.boxProgress(p, "Ian").earned, 5);
  const n = applyLife([], C.setLife([], config, { name: "Ian", day: DAY, today: DAY, values: { academy_test: "near" } }));
  assert.equal(C.balance(n, "Ian"), 8);
  assert.equal(C.boxProgress(n, "Ian").earned, 8);
});

test("용돈 저금: 30% 저금 (현금 7:저금 3) + 아빠 50%, 3만원 목표, 통장 입금 리셋, 누적", () => {
  let entries = [{ id: 1, name: "Joy", type: "adjust", credits: 1000, date: DAY }];
  const r = C.spend(entries, { name: "Joy", won: 1000, day: DAY, time: "10:00" });
  assert.equal(r.ok, true);
  assert.deepEqual([r.add[0].cash, r.add[0].saved, r.add[0].match, r.add[0].credits], [700, 300, 150, -10]);
  entries = entries.concat(r.add.map((e, i) => ({ ...e, id: 10 + i })));
  let s = C.savings(entries, "Joy");
  assert.deepEqual([s.principal, s.match, s.total, s.left, s.reached], [300, 150, 450, 29550, false]);
  // 게임은 저금 없음
  const g = C.spend(entries, { name: "Joy", gameMin: 10, day: DAY, time: "10:01" });
  assert.equal(g.add[0].saved, undefined);
  // 최소 단위 500원도 7:3 (현금 350 · 저금 150 · 아빠 80)
  const small = C.spend(entries, { name: "Joy", won: 500, day: DAY, time: "10:01" });
  assert.deepEqual([small.add[0].cash, small.add[0].saved, small.add[0].match], [350, 150, 80]);
  // 7만원 용돈 → 저금 2만1천 + 아빠 1만500 → 합계 3만1950 → 목표 달성
  const big = C.spend(entries, { name: "Joy", won: 70000, day: DAY, time: "10:02" });
  entries = entries.concat(big.add.map((e) => ({ ...e, id: 20 })));
  s = C.savings(entries, "Joy");
  assert.equal(s.total, 31950);
  assert.equal(s.reached, true);
  // 통장 입금 → 0, 누적은 유지
  const reset = C.saveReset(entries, { name: "Joy", day: DAY, time: "11:00" });
  entries = entries.concat(reset.add.map((e) => ({ ...e, id: 30 })));
  s = C.savings(entries, "Joy");
  assert.deepEqual([s.total, s.lifetime, s.deposited, s.deposits.length], [0, 31950, 31950, 1]);
  assert.equal(C.saveReset(entries, { name: "Joy", day: DAY, time: "11:01" }).ok, false);
  // 용돈 기록을 취소하면 저금도 빠짐
  const v = entries.map((e) => (e.id === 10 ? { ...e, voided: true } : e));
  assert.equal(C.savings(v, "Joy").lifetime, 31500);
});

test("생활 승인 취소: 그날 생활 크레딧과 확인 표시를 취소, 아이 체크는 다시 대기", () => {
  let entries = [{ id: 1, name: "Joy", type: "adjust", credits: 20, date: DAY }];
  entries = entries.concat(C.claimLife(entries, config, { name: "Joy", day: DAY, values: { water: true } }).add.map((e) => ({ ...e, id: 2 })));
  const set = C.setLife(entries, config, { name: "Joy", day: DAY, today: DAY, values: { water: true, brace_night: true } });
  entries = entries.concat(set.add.map((e, i) => ({ ...e, id: 10 + i })));
  assert.equal(C.balance(entries, "Joy"), 18);
  assert.equal(C.lifeDay(entries, "Joy", DAY).claim.pending, false);
  const u = C.lifeUndo(entries, "Joy", DAY);
  assert.equal(u.ok, true);
  const after = entries.map((e) => (u.voidIds.includes(e.id) ? { ...e, voided: true } : e));
  assert.equal(C.balance(after, "Joy"), 20);
  const d = C.lifeDay(after, "Joy", DAY);
  assert.deepEqual([d.total, d.savedAt, d.claim.pending], [0, null, true]);
  assert.equal(C.lifeUndo(after, "Joy", DAY).ok, false);
});

test("오늘 복습 한 번 더: 라벨 '오늘의 복습 2', 한도 +1, 기존 크레딧 유지", () => {
  const d35 = rec([], { name: "Joy", round: "DAY 35", firstScore: 30, total: 30, day: "2026-12-08" }).entries;
  let entries = rec(d35, { name: "Joy", round: "오늘의 복습", firstScore: 30, total: 30, day: "2026-12-09" }).entries;
  const bal = C.balance(entries, "Joy");
  entries = entries.concat({ ...C.marker("review_extra", { name: "Joy", date: "2026-12-09" }), id: 500 });
  const st = C.kidStatus(entries, config, "Joy", "2026-12-09");
  assert.equal(st.review[0].label, "오늘의 복습 2");
  assert.equal(st.review[0].canEarn, true);
  assert.equal(st.slotsLeft, 2);
  entries = rec(entries, { name: "Joy", round: "오늘의 복습 2", firstScore: 30, total: 30, day: "2026-12-09" }).entries;
  assert.equal(C.balance(entries, "Joy"), bal + 6);
  // 새 시험도 아직 받을 수 있음
  assert.equal(C.kidStatus(entries, config, "Joy", "2026-12-09").rounds["DAY 36"].canEarn, true);
});

test("생활 체크 거절: 대기 해제, 거절 표시·이유, 다시 보내면 다시 대기", () => {
  let entries = C.claimLife([], config, { name: "Ian", day: DAY, values: { water: true }, time: "19:00" }).add.map((e) => ({ ...e, id: 1 }));
  const r = C.lifeReject(entries, "Ian", DAY, { time: "19:10", note: "물은 엄마가 떠 줬어" });
  assert.equal(r.ok, true);
  entries = entries.concat(r.add.map((e) => ({ ...e, id: 2 })));
  let c = C.lifeDay(entries, "Ian", DAY).claim;
  assert.deepEqual([c.pending, c.rejected, c.rejectNote], [false, true, "물은 엄마가 떠 줬어"]);
  assert.equal(C.balance(entries, "Ian"), 0);
  assert.equal(C.lifeReject(entries, "Ian", DAY).ok, false);
  entries = entries.concat(C.claimLife(entries, config, { name: "Ian", day: DAY, values: { lens: true }, time: "19:20" }).add.map((e) => ({ ...e, id: 3 })));
  c = C.lifeDay(entries, "Ian", DAY).claim;
  assert.deepEqual([c.pending, c.rejected], [true, false]);
});

test("보상표: 새 시험 5/7/8, 복습 4/5/6, 도전 복습 4/5/6", () => {
  const d35 = rec([], { name: "Joy", round: "DAY 35", firstScore: 30, total: 30, day: "2026-12-08" }).entries;
  const t = (round, score, total) => rec(d35, { name: "Joy", round, firstScore: score, total, day: "2026-12-10" }).result.totalAwarded;
  assert.deepEqual([t("DAY 36", 24, 30), t("DAY 36", 29, 30), t("DAY 36", 30, 30)], [5, 7, 8]);
  assert.deepEqual([t("오늘의 복습", 27, 30), t("오늘의 복습", 29, 30), t("오늘의 복습", 30, 30)], [4, 5, 6]);
});

test("도전 복습: 틀린 단어 먼저, 예전 회차로 25문제, 하루 한도와 따로, 하루 1번", () => {
  const load = (s) => JSON.parse(readFileSync(new URL(`../content/words/${s}.json`, import.meta.url), "utf8")).words;
  const W = Object.fromEntries(["day33", "day34", "day35", "day36"].map((s) => [s, load(s)]));
  let e = rec([], { name: "Joy", round: "DAY 35", firstScore: 28, total: 30, day: "2026-12-08", wrongWords: ["end up", "sacred"] }).entries;
  e = rec(e, { name: "Joy", round: "DAY 36", firstScore: 29, total: 30, day: "2026-12-09", wrongWords: ["sacred"] }).entries;
  const p = C.challengePart(config, e, "Joy", "2026-12-10", W);
  assert.equal(p.words.length, 25);
  assert.equal(p.fromWrong, 2);
  const eng = p.words.map((w) => w.english);
  assert.ok(eng.includes("sacred") && eng.includes("end up"));
  assert.equal(new Set(eng).size, 25);
  // 같은 날은 같은 단어
  assert.deepEqual(C.challengePart(config, e, "Joy", "2026-12-10", W).words, p.words);
  // 오늘 복습 A 회차(목=최신 DAY 36)는 채우기에서 빠짐
  assert.ok(!p.rounds.includes("day36"));
  // 하루 2개 한도를 다 써도 도전 복습은 받음
  e = rec(e, { name: "Joy", round: "오늘의 복습", firstScore: 30, total: 30, day: "2026-12-10" }).entries;
  e = rec(e, { name: "Joy", round: "DAY 33", firstScore: 30, total: 30, day: "2026-12-10" }).entries;
  let r = rec(e, { name: "Joy", round: "도전 복습", firstScore: 25, total: 25, day: "2026-12-10" });
  assert.equal(r.result.kind, "challenge");
  assert.equal(r.result.totalAwarded, 6);
  r = rec(r.entries, { name: "Joy", round: "도전 복습", firstScore: 25, total: 25, day: "2026-12-10" });
  assert.equal(r.result.totalAwarded, 0);
  // 20/25개(80%) 통과 +4, 19개 미달
  assert.equal(rec(e, { name: "Joy", round: "도전 복습", firstScore: 20, total: 25, day: "2026-12-10" }).result.totalAwarded, 4);
  assert.equal(rec(e, { name: "Joy", round: "도전 복습", firstScore: 19, total: 25, day: "2026-12-10" }).result.totalAwarded, 0);
  // 주간 복습 일수에는 안 셈
  assert.equal(C.reviewDays(r.entries, "Joy", C.weekStart("2026-12-10")).length, 1);
});

test("Ian: 오늘의 복습은 시험 본 최신 Unit, 도전 복습은 그 앞 Unit", () => {
  const W = (slug) => Array.from({ length: 25 }, (_, i) => ({ english: `${slug}-w${i}` }));
  const bySlug = { unit14: W("unit14"), unit15: W("unit15"), unit16: W("unit16") };
  const day = "2026-12-10";
  // 16 은 공개됐지만 아직 안 봄 → 복습 15, 도전 14 (15 에서 틀린 단어는 도전에 안 들어감)
  let entries = [
    { name: "Ian", type: "earn", round: "Unit 15", date: "2026-12-08", credits: 5, wrong_words: ["unit15-w1", "unit14-w3"] },
  ];
  assert.deepEqual(C.reviewRounds(config, "Ian", day, entries).map((r) => r.slug), ["unit15"]);
  let ch = C.challengePart(config, entries, "Ian", day, bySlug);
  assert.equal(ch.words.length, 25);
  assert.ok(ch.words.every((w) => w.slug === "unit14"));
  assert.ok(ch.words.some((w) => w.english === "unit14-w3"));
  assert.equal(ch.fromWrong, 1);
  // 16 을 20/25 로 본 다음 날은 16 두 번째 기회 날 → 복습 15, 도전 14 (하루 종일, 기회를 쓴 뒤에도)
  entries = entries.concat({ name: "Ian", type: "earn", kind: "new", round: "Unit 16", date: "2026-12-10", credits: 5, first_score: "20/25", wrong_words: [] });
  let next = "2026-12-11";
  assert.deepEqual(C.reviewRounds(config, "Ian", next, entries).map((r) => r.slug), ["unit15"]);
  assert.ok(C.challengePart(config, entries, "Ian", next, bySlug).words.every((w) => w.slug === "unit14"));
  const used = entries.concat({ name: "Ian", type: "earn", kind: "retake", round: "Unit 16", date: next, credits: 0, first_score: "22/25" });
  assert.deepEqual(C.reviewRounds(config, "Ian", next, used).map((r) => r.slug), ["unit15"]);
  // 그다음 날 → 복습 16, 도전 15
  next = "2026-12-12";
  assert.deepEqual(C.reviewRounds(config, "Ian", next, entries).map((r) => r.slug), ["unit16"]);
  ch = C.challengePart(config, entries, "Ian", next, bySlug);
  assert.ok(ch.words.every((w) => w.slug === "unit15"));
});

test("문법 회차(가정법): 신규 시험 보상, 오늘의 복습·도전 복습에는 안 나옴", () => {
  // 12/18 가정법 13/16(80%=12 이상) → 신규 5. 문법 구역 한도를 쓰고 단어 한도(2개)는 그대로 (2026-12-20)
  let r = rec([], { round: "가정법", firstScore: 13, total: 16, day: "2026-12-18", time: "20:00" });
  assert.equal(r.result.kind, "new");
  assert.equal(r.result.totalAwarded, 5);
  assert.deepEqual(C.rewardedRoundsToday(r.entries, "Joy", "2026-12-18"), []);
  assert.deepEqual(C.rewardedRoundsToday(r.entries, "Joy", "2026-12-18", "grammar"), ["가정법"]);
  assert.equal(r.entries[0].track, "grammar");
  // 다음 날: 두 번째 기회는 있고, 복습·도전 복습 회차에는 가정법이 없다
  const day = "2026-12-19";
  assert.equal(C.retakeInfo(r.entries, "Joy", "가정법", day, config).firstScore, 13);
  // 문법 두 번째는 문법 복습 기준(80%): 12/16 → 4, 15/16 → 5
  assert.equal(rec(r.entries, { round: "가정법", firstScore: 12, total: 16, day }).result.totalAwarded, 4);
  assert.equal(rec(r.entries, { round: "가정법", firstScore: 15, total: 16, day }).result.totalAwarded, 5);
  for (let d = 19; d <= 31; d++) {
    const dd = `2026-12-${d}`;
    assert.ok(C.reviewRounds(config, "Joy", dd, r.entries).every((x) => x.kind !== "grammar"), dd);
  }
  const words = Object.fromEntries(config.rounds.map((x) => [x.slug, [{ english: "w-" + x.slug }]]));
  const ch = C.challengePart(config, r.entries, "Joy", day, words);
  assert.ok(!ch.rounds.includes("grammar-if"));
});

// ---------- 문법 구역: 단어와 따로 하루 2개, 오늘의 문법 복습 ----------
const gcfg = {
  kids: [{ name: "Ian", slug: "ian", release_time: "17:00" }],
  rounds: [
    { slug: "unit17", kid: "Ian", shortLabel: "Unit 17", released: "2026-12-17" },
    { slug: "g16", kid: "Ian", kind: "grammar", shortLabel: "문법 16", released: "2026-12-20", release_time: "00:00" },
    { slug: "g15", kid: "Ian", kind: "grammar", shortLabel: "문법 15", released: "2026-12-24", release_time: "00:00" },
  ],
};
const gbank = {
  g16: [{ id: "16-Q1", c: "many" }, ...Array.from({ length: 9 }, (_, i) => ({ id: `16-Q${i + 2}`, c: i < 3 ? "many" : i < 6 ? "much" : "whose" })), ...Array.from({ length: 20 }, (_, i) => ({ id: `16-b${i}`, c: i < 5 ? "many" : i < 10 ? "much" : "whose", b: 1 }))],
  g15: [{ id: "15-Q1", c: "on" }, ...Array.from({ length: 9 }, (_, i) => ({ id: `15-Q${i + 2}`, c: i < 5 ? "on" : "at" })), ...Array.from({ length: 20 }, (_, i) => ({ id: `15-b${i}`, c: i < 10 ? "on" : "at", b: 1 }))],
};
const grec = (entries, o) => {
  const { result, add } = C.recordResult(entries, gcfg, { name: "Ian", attempts: 1, sessionId: "s" + Math.random(), time: "18:00", ...o });
  return { result, entries: entries.concat(add) };
};

test("문법 구역: 새 문법·문법 복습은 단어 하루 2개와 따로 2개", () => {
  const day = "2026-12-20";
  let r = grec([], { round: "Unit 17", firstScore: 25, total: 25, day });
  r = grec(r.entries, { round: "오늘의 복습", firstScore: 25, total: 25, day });
  r = grec(r.entries, { round: "문법 16", firstScore: 20, total: 23, day });
  assert.equal(r.result.kind, "new");
  assert.equal(r.result.totalAwarded, 5);
  const st = C.kidStatus(r.entries, gcfg, "Ian", day);
  assert.equal(st.slotsLeft, 0);
  assert.equal(st.grammarSlotsLeft, 1);
  // 주간 복습 일수에는 문법 복습이 안 들어간다
  r = grec(r.entries, { round: "오늘의 문법 복습", firstScore: 14, total: 15, day: "2026-12-21" });
  assert.equal(r.result.kind, "grammar_review");
  assert.equal(r.result.totalAwarded, 5); // 4 + 하나 틀림 1
  assert.deepEqual(C.reviewDays(r.entries, "Ian", "2026-12-21"), []);
  // 80% 기준: 15문제면 12개 통과, 11개는 0
  assert.equal(grec([], { round: "오늘의 문법 복습", firstScore: 12, total: 15, day: "2026-12-21" }).result.totalAwarded, 4);
  assert.equal(grec([], { round: "오늘의 문법 복습", firstScore: 11, total: 15, day: "2026-12-21" }).result.totalAwarded, 0);
  assert.equal(grec([], { round: "오늘의 문법 복습", firstScore: 16, total: 20, day: "2026-12-21" }).result.totalAwarded, 4);
});

test("오늘의 문법 복습: 어제까지 본 단원, 틀린 개념 먼저, 하루 동안 같은 문제", () => {
  // 공개 당일·아직 안 본 단원은 복습 없음
  assert.equal(C.grammarReviewPart(gcfg, [], "Ian", "2026-12-20", gbank), null);
  let r = grec([], { round: "문법 16", firstScore: 21, total: 23, day: "2026-12-20" });
  assert.equal(C.grammarReviewPart(gcfg, r.entries, "Ian", "2026-12-20", gbank), null);
  // 다음 날(두 번째 기회 날)도 아직 복습에 안 넣고, 그다음 날부터
  assert.equal(C.grammarReviewPart(gcfg, r.entries, "Ian", "2026-12-21", gbank), null);
  // 1차에 whose 개념 문제를 틀렸다고 하자 (책 문제 id 의 개념은 bank 에서 찾는다)
  gbank.g16[0].c = "whose";
  r.entries[0].wrong_words = ["16-Q1"];
  const p = C.grammarReviewPart(gcfg, r.entries, "Ian", "2026-12-22", gbank);
  assert.equal(p.items.length, 15);
  assert.equal(p.fromWrong, 2);
  assert.ok(p.items.every((x) => x.slug === "g16"));
  assert.equal(new Set(p.items.map((x) => x.id)).size, 15);
  // 책 문제 30%(15문제 중 5) + 새 예문 10
  assert.equal(p.items.filter((x) => x.id.startsWith("16-Q")).length, 5);
  assert.equal(p.items.filter((x) => x.id.startsWith("16-b")).length, 10);
  const whose = p.items.filter((x) => x.id.startsWith("16-b") && Number(x.id.slice(4)) >= 10).length;
  assert.ok(whose >= 1);
  assert.deepEqual(C.grammarReviewPart(gcfg, r.entries, "Ian", "2026-12-22", gbank), p);
  // 단원이 둘이 되면 최근 단원 + 예전 단원 5문제
  r = grec(r.entries, { round: "문법 15", firstScore: 23, total: 23, day: "2026-12-24" });
  const q = C.grammarReviewPart(gcfg, r.entries, "Ian", "2026-12-26", gbank);
  assert.equal(q.items.length, 15);
  assert.equal(q.items.filter((x) => x.slug === "g16").length, 7); // 틀린 개념 2 + 예전 단원 5
  assert.deepEqual(q.rounds, ["g15", "g16"]);
  const st = C.grammarReviewStatus(gcfg, r.entries, "Ian", "2026-12-26", gbank);
  assert.deepEqual(st.roundLabels, ["문법 15", "문법 16"]);
  assert.equal(st.canEarn, true);
});

test("두 번째 기회: 같은 날 함께 공개된 회차끼리는 막지 않고, 더 나중 회차가 나오면 막는다", () => {
  const cfg = {
    kids: [{ name: "Joy", slug: "joy" }],
    rounds: [
      { slug: "a1", kid: "Joy", shortLabel: "DAY 1", released: "2026-12-28" },
      { slug: "a2", kid: "Joy", shortLabel: "DAY 2", released: "2026-12-28" },
      { slug: "a3", kid: "Joy", shortLabel: "DAY 3", released: "2027-01-04" },
    ],
  };
  const first = (round, date) => ({ name: "Joy", type: "earn", kind: "new", round, date, first_score: "22/25", total: 25, credits: 5 });
  let entries = [first("DAY 1", "2026-12-29"), first("DAY 2", "2026-12-29")];
  assert.deepEqual(C.retakeInfo(entries, "Joy", "DAY 1", "2026-12-30", cfg), { firstScore: 22, total: 25 });
  assert.deepEqual(C.retakeInfo(entries, "Joy", "DAY 2", "2026-12-30", cfg), { firstScore: 22, total: 25 });
  entries = [first("DAY 1", "2027-01-03"), first("DAY 2", "2027-01-03")];
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 1", "2027-01-04", cfg), null);
  assert.equal(C.retakeInfo(entries, "Joy", "DAY 2", "2027-01-04", cfg), null);
});
