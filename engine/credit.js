// 단어시험 크레딧 규칙 엔진 (Asia/Seoul 기준).
// Worker(실제 기록)·브라우저(복습 단어 표시)·node 테스트가 이 파일 하나를 같이 쓴다.
// 모든 함수는 순수 함수: 장부 entries 와 설정(content/rounds.json)만 입력으로 받는다.
// 원본 규칙: 이전 ledger.py(record_result/spend_credits/adjust_credits) 와 사이트의 review-rounds.js.

export const RULES = Object.freeze({
  rewardCredits: 5,
  perfectBonus: 3,
  nearPerfectBonus: 2, // 1차에서 딱 하나 틀림
  maxRewardedPerDay: 2,
  spendUnitCredits: 5,
  wonPerCredit: 100,
  minPerCredit: 2,
  dailyGameMinCap: 30,
  boxStep: 300,
  weeklyReviewDays: 5,     // 한 주(월~일)에 복습을 통과한 날이 5일이 되면
  weeklyReviewBonus: 5,    // 주간 보너스 (2026-12-13: 10 → 5)
  familyBonus: 5,          // 가족 목표: 아이 모두 이번 주 복습 5일 → 각자 (2026-12-19 지급 중단, 지난 기록 해석용)
  lifePenaltyCap: 8,       // 생활 크레딧 하루 차감 한도
  saveRate: 0.3,           // 용돈(현금)으로 바꿀 때 30% 는 저금 (현금 7 : 저금 3)
  saveMatch: 0.5,          // 저금한 금액의 50% 를 아빠가 더 얹어 줌
  saveGoal: 30000,         // 저금통 목표 (채우면 실제 통장으로)
  challengeSize: 25,       // 도전 복습 문제 수 (한→영 쓰기 6 · 빈칸 쓰기 6 · 듣고 쓰기 6 · 빈칸 고르기 7, 사용자 결정 2026-12-27)
  challengePick: 7,        // 그중 예문 빈칸에 알맞은 단어 고르기(보기 4개) 문제 수
  challengeWrongDays: 14,  // 최근 며칠 동안 틀린 단어를 먼저
  retakeFrom: "2026-12-10", // 이 날부터 처음 본 새 시험은 다음 날 한 번 더 볼 수 있다
  // 문법 구역 (2026-12-20): 단어와 따로 하루 2번(새 문법 + 오늘의 문법 복습) 크레딧
  grammarCap: 2,
  grammarReviewSize: 15,
  grammarReviewSizeBig: 20, grammarReviewBigUnits: 3, // 복습 단원이 3개(16·15·14) 이상이면 20문제. 사용자 결정 2026-12-20
  grammarBookShare: 0.3, // 오늘의 문법 복습 중 책 문제 비율 (나머지는 새 예문). 사용자 결정 2026-12-20   // 오늘의 문법 복습 문제 수
  grammarWrongDays: 14,    // 최근 며칠 동안 틀린 개념을 먼저
});

// 종류별 보상 {통과, 하나 틀림 추가, 만점 추가, 기준(%)}
//   새 시험 5 / 7 / 8 (80%), 오늘의 복습 4 / 5 / 6 (90%), 도전 복습 4 / 5 / 6 (80%)
export const REWARDS = Object.freeze({
  new: { base: 5, near: 2, perfect: 3, pct: 80 },
  review: { base: 4, near: 1, perfect: 2, pct: 90 },
  challenge: { base: 4, near: 1, perfect: 2, pct: 80 },
  grammar_review: { base: 4, near: 1, perfect: 2, pct: 80 }, // 오늘의 문법 복습: 점수는 단어 오늘의 복습과 같고 통과는 80% (2026-12-20)
});
// 오늘의 문법 복습: 단어의 오늘의 복습 + 도전 복습을 하나로 합친 문법 복습 (틀린 개념 먼저 + 최근 단원 + 예전 단원)
export const GRAMMAR_REVIEW_LABEL = "오늘의 문법 복습";
export const isGrammarReviewLabel = (label) => String(label || "").replace(/\s+/g, "") === "오늘의문법복습";
export const CHALLENGE_LABEL = "도전 복습";
export const isChallengeLabel = (label) => String(label || "").replace(/\s+/g, "") === "도전복습";

export const REVIEW_LABEL = "오늘의 복습";
const ZERO_TYPES = new Set(["studied", "box_given", "review_override", "reopen", "life_claim", "life_ok", "save_reset", "review_extra", "life_reject"]);
export const LIFE_TYPE = "life";

// ---------- 날짜 ----------

// Date → {day:"YYYY-MM-DD", time:"HH:MM"} (서울)
export function seoulParts(date = new Date()) {
  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone: "Asia/Seoul", year: "numeric", month: "2-digit", day: "2-digit",
    hour: "2-digit", minute: "2-digit", hourCycle: "h23",
  }).formatToParts(date);
  const get = (t) => parts.find((p) => p.type === t).value;
  return { day: `${get("year")}-${get("month")}-${get("day")}`, time: `${get("hour")}:${get("minute")}` };
}

// "2026-12-07", "2026-12-07 8:07", "2026-12-07T08:07:50" → {day, time} 또는 null
export function parseStamp(value) {
  const m = /^(\d{4}-\d{2}-\d{2})(?:[ T](\d{1,2}):(\d{2})(?::\d{2})?)?$/.exec(String(value || "").trim());
  if (!m) return null;
  return { day: m[1], time: m[2] == null ? "00:00" : `${m[2].padStart(2, "0")}:${m[3]}` };
}

// 그 날짜가 속한 주의 월요일 (YYYY-MM-DD)
export function weekStart(day) {
  const t = Date.parse(`${day}T00:00:00Z`);
  const dow = new Date(t).getUTCDay(); // 0=일
  return new Date(t - ((dow + 6) % 7) * 86400000).toISOString().slice(0, 10);
}

// 그 주(월요일 week)에 복습을 통과(크레딧 받음)한 날짜들
export function reviewDays(entries, name, week) {
  return [...new Set(live(entries).filter((e) => e.name === name && e.type === "earn" && e.kind === "review" &&
    Number(e.credits) > 0 && weekStart(e.date) === week).map((e) => e.date))].sort();
}

// 가족 목표: 모든 아이가 이번 주 복습 5일 → 아직 못 받은 아이들에게 각자 보너스.
// entries 는 모든 아이 장부. 반환: 보너스를 줄 아이 이름 배열.
export function familyBonusDue(entries, config, day) {
  const week = weekStart(day);
  const names = config.kids.map((k) => k.name);
  if (!names.every((n) => reviewDays(entries, n, week).length >= RULES.weeklyReviewDays)) return [];
  return names.filter((n) => !hasFamilyBonus(entries, n, week));
}

export function hasFamilyBonus(entries, name, week) {
  return live(entries).some((e) => e.name === name && e.type === "bonus" && e.kind === "family" && e.week === week);
}

export function familyBonusEntry(name, day, time = "00:00") {
  return { name, date: day, datetime: `${day} ${time}`, type: "bonus", kind: "family", week: weekStart(day),
    credits: RULES.familyBonus, note: `가족 목표 달성: 모두 이번 주 복습 ${RULES.weeklyReviewDays}일` };
}

// 첫 화면 대시보드 (잔액·점수·차감은 넣지 않는다: 노력만 나란히)
export function dashboard(entries, config, day, time = "23:59") {
  const week = weekStart(day);
  const weekDays = Array.from({ length: 7 }, (_, i) => new Date(Date.parse(`${week}T00:00:00Z`) + i * 86400000).toISOString().slice(0, 10));
  const kids = config.kids.map((k) => {
    const mine = entries.filter((e) => e.name === k.name);
    const st = kidStatus(mine, config, k.name, day, time);
    const life = lifeDay(mine, k.name, day);
    return {
      name: k.name, slug: k.slug,
      reviewDays: reviewDays(mine, k.name, week),
      review: { total: st.review.length, done: st.review.filter((p) => p.submittedToday).length },
      slotsLeft: st.slotsLeft,
      life: life.claim && life.claim.pending ? "pending" : life.savedAt ? "ok" : life.claim ? "ok" : "none",
      weekly: mine.some((e) => !e.voided && e.type === "bonus" && e.kind === "weekly" && e.week === week),
    };
  });
  return { day, week, weekDays, need: RULES.weeklyReviewDays, kids,
    family: { bonus: RULES.familyBonus, done: kids.every((k) => hasFamilyBonus(entries, k.name, week)) } };
}

// ---------- 라벨·이름 ----------

export const isTestName = (name) => String(name || "").trim().toUpperCase() === "TEST";
export const isReviewLabel = (label) => /^오늘의복습/.test(String(label || "").replace(/\s+/g, ""));

// "오늘의 복습", "오늘의복습 B" → 정규화된 라벨
export function normalizeRound(label) {
  const raw = String(label || "").trim();
  if (!isReviewLabel(raw)) return raw;
  const part = raw.replace(/\s+/g, "").slice("오늘의복습".length);
  return part ? `${REVIEW_LABEL} ${part}` : REVIEW_LABEL;
}

// "policy(선택)" 표시 제거, 쉼표/줄바꿈 목록 → 중복 없는 배열
export function parseWrongWords(value) {
  const raw = Array.isArray(value) ? value.map(String) : String(value ?? "").split(/[,\n;]/);
  const out = [];
  for (const w of raw) {
    const clean = w.trim().replace(/\s*\(선택\)\s*$/, "").trim();
    if (!clean || ["없음", "-", "none", "None"].includes(clean)) continue;
    if (!out.includes(clean)) out.push(clean);
  }
  return out;
}

// ---------- 집계 ----------

// 취소(void)된 항목은 이미 걸러졌다고 가정하지 않고 여기서도 걸러낸다.
const live = (entries) => entries.filter((e) => !e.voided && e.type !== "void" && e.type !== "skip");

export function balance(entries, name) {
  return live(entries).reduce((s, e) => (e.name === name ? s + (Number(e.credits) || 0) : s), 0);
}

// 보석 상자용 누적: 시험 크레딧(earn·bonus 양수) + 생활 항목 중 box 표시된 것(학원 시험).
// 관리 페이지의 보호자 보너스·차감은 type "adjust" 라 넣지 않는다(2026-12-13 결정).
// 이관 때 bonus 로 들어온 12/8 보호자 보너스(Ian +10)는 그대로 둔다.
export function lifetimeEarned(entries, name) {
  return live(entries).reduce((s, e) => {
    if (e.name !== name) return s;
    if (e.type !== "earn" && e.type !== "bonus" && !(e.type === LIFE_TYPE && e.box)) return s;
    const c = Number(e.credits) || 0;
    return c > 0 ? s + c : s;
  }, 0);
}

export function todayEarned(entries, name, day) {
  return live(entries).reduce((s, e) => {
    if (e.name !== name || e.date !== day || (e.type !== "earn" && e.type !== "bonus")) return s;
    return s + Math.max(0, Number(e.credits) || 0);
  }, 0);
}

export function milestonesUpTo(earned, step = RULES.boxStep) {
  const out = [];
  for (let m = step; m <= earned; m += step) out.push(m);
  return out;
}

export function givenBoxes(entries, name) {
  return [...new Set(live(entries).filter((e) => e.name === name && e.type === "box_given")
    .map((e) => Number(e.milestone)).filter(Boolean))];
}

export function boxProgress(entries, name, step = RULES.boxStep) {
  const earned = lifetimeEarned(entries, name);
  const target = Math.floor(earned / step) * step + step;
  const given = givenBoxes(entries, name);
  return {
    earned, target, left: target - earned,
    unclaimed: milestonesUpTo(earned, step).filter((m) => !given.includes(m)),
  };
}

// ---------- 회차 상태 ----------

// 이미 본 회차인가 (그날 처음 보는 시험이면 false).
// earn 은 다음 날부터, studied 표시는 표시한 날부터 "이미 본 회차"가 된다.
export function roundTakenBefore(entries, name, label, day) {
  return live(entries).some((e) => e.name === name && e.round === label && (
    (e.type === "earn" && e.date < day) || (e.type === "studied" && e.date <= day)));
}

function firstRoundEntryToday(entries, name, label, day) {
  return live(entries).find((e) => e.name === name && e.round === label && e.date === day &&
    (e.type === "earn" || e.type === "bonus")) || null;
}

// track: "vocab"(단어, 하루 2개) | "grammar"(문법, 따로 하루 2개). 문법 기록에는 track:"grammar" 가 붙는다.
export function rewardedRoundsToday(entries, name, day, track = "vocab") {
  const seen = [];
  for (const e of live(entries)) {
    if (e.name === name && e.date === day && e.type === "earn" && Number(e.credits) > 0 && e.kind !== "challenge"
      && (e.track || "vocab") === track
      && (e.kind !== "retake" || e.slot) && !seen.includes(e.round)) {
      seen.push(e.round);
    }
  }
  return seen;
}

// ---------- 새 시험 두 번째 기회 ----------
// 새 시험은 처음 본 다음 날 한 번 더 볼 수 있다. 1차 점수와 상관없이 그 구역의 복습과 똑같이 4/5/6 을 준다
// (단어는 90%, 문법은 80% 기준. 하루 한도 1칸을 쓴다. 사용자 결정 2026-12-25, 그 전에는 1차와의 차액만 줬다).
// 1차가 만점이면 두 번째 기회 없음.
// 다음 날에 새 회차가 나와 있으면(공개일 <= 그날) 두 번째 기회 없이 바로 복습으로 간다.
// 같은 날 함께 공개된 회차끼리는 서로 막지 않는다(Word Wise 4 DAY 1·2, 사용자 결정 2026-12-28).
// 두 번째 기회 날에는 그 회차를 오늘의 복습·도전 복습에 넣지 않는다(그날은 하루 종일 같은 화면).
const retakeRewardKind = (track) => (track === "grammar" ? "grammar_review" : "review");

function addDays(day, n) {
  return new Date(Date.parse(`${day}T00:00:00Z`) + n * 86400000).toISOString().slice(0, 10);
}

// 오늘이 그 회차의 두 번째 기회 날인가 (오늘 이미 썼는지와 상관없이). 맞으면 1차 기록, 아니면 null
function retakeFirst(config, entries, name, label, day) {
  const firsts = live(entries).filter((e) => e.name === name && e.round === label && e.type === "earn" && e.kind === "new");
  if (firsts.length !== 1) return null;
  const first = firsts[0];
  if (first.date < RULES.retakeFrom || addDays(first.date, 1) !== day) return null;
  const [s, t] = String(first.first_score || "").split("/").map(Number);
  if (!(t > 0) || s >= t) return null;
  if (config) {
    // 다음 회차가 나와 있으면 기회 없음 (단어는 단어 회차끼리, 문법은 문법끼리 본다)
    const me = kidRounds(config, name).find((r) => r.shortLabel === label);
    const all = kidRounds(config, name).filter((r) => isGrammar(r) === isGrammar(me));
    const i = all.findIndex((r) => r.shortLabel === label);
    if (i >= 0 && all.slice(i + 1).some((r) => r.released != null && r.released <= day && r.released !== me.released)) return null;
  }
  return first;
}

// 두 번째 기회가 남았으면 {firstScore, total}, 아니면 null
export function retakeInfo(entries, name, label, day, config) {
  const first = retakeFirst(config, entries, name, label, day);
  if (!first) return null;
  const mine = live(entries).filter((e) => e.name === name && e.round === label);
  if (mine.some((e) => e.kind === "retake")) return null;
  const [s, t] = String(first.first_score).split("/").map(Number);
  return { firstScore: s, total: t };
}

// ---------- 오늘의 복습 ----------

// 설정의 kid.review:
//   { count: 2, words: "all" }                         → Joy: 최근 회차 단어 전부
//   { count: 2, words: "alternate-halves", size: 25 }  → Ian: 두 Unit 을 반씩 날마다 번갈아
// 회차의 released(YYYY-MM-DD 또는 null=예전부터) 기준. 오늘 새로 나온 회차는 복습에서 빼고 그 앞 회차를 쓴다.
export function kidRounds(config, name) {
  return (config.rounds || []).filter((r) => r.kid === name);
}

// 문법 회차(kind "grammar")는 신규 시험으로만 보고, 오늘의 복습·도전 복습에는 넣지 않는다 (2026-12-17).
export const isGrammar = (r) => !!r && r.kind === "grammar";
export function vocabRounds(config, name) {
  return kidRounds(config, name).filter((r) => !isGrammar(r));
}

// 회차 공개 시각 (YYYY-MM-DD HH:MM). 공개일 + 회차 release_time, 없으면 아이 release_time, 없으면 00:00.
export function releaseAt(config, r) {
  if (!r.released) return "";
  const kid = (config.kids || []).find((k) => k.name === r.kid) || {};
  return `${r.released} ${r.release_time || kid.release_time || "00:00"}`;
}

// 지금(day, time) 공개됐는가. time 을 모르면 그날 안에 공개되는 것도 공개로 본다.
export function isReleased(config, r, day, time = "23:59") {
  return !r.released || releaseAt(config, r) <= `${day} ${time}`;
}

// 요일별 복습 계획 (kid.review.plan, 일~토 7칸):
//   "latest" = 어제까지 공개된 가장 최근 회차, "previous" = 그 앞 회차,
//   "old" = 그보다 예전 회차를 돌아가며 (최근 oldWindow 개 안에서, 최근 것부터 거꾸로)
// 오늘 공개되는 회차는 시각과 상관없이 그날 복습에 넣지 않는다(하루 종일 같은 복습).
// plan 이 없으면 예전 규칙: 최근 count 개 (오늘 나온 회차가 있으면 그 직전 1개만).
// entries 를 주면 어제까지 시험을 본(또는 "이미 공부함" 표시된) 회차만 복습에 넣는다.
// (공개됐어도 아직 안 푼 새 회차는 복습에 나오지 않는다. 예전부터 있던 회차(released 없음)는 본 것으로 친다.)
function reviewable(config, entries, name, r, day) {
  if (r.released == null || !entries) return true;
  return roundTakenBefore(entries, name, r.shortLabel, day) && !retakeFirst(config, entries, name, r.shortLabel, day);
}

export function reviewRounds(config, name, day, entries) {
  const kid = (config.kids || []).find((k) => k.name === name) || {};
  const rv = kid.review || {};
  if (Array.isArray(rv.plan) && rv.plan.length === 7) {
    const pool = vocabRounds(config, name).filter((r) => (r.released == null || r.released < day) && reviewable(config, entries, name, r, day));
    if (!pool.length) return [];
    const t = Date.parse(`${day}T00:00:00Z`);
    const kind = rv.plan[new Date(t).getUTCDay()];
    const keep = rv.keep || 2; // "old" 에서 뺄 최근 회차 수
    if (kind === "previous" && pool.length > 1) return [pool[pool.length - 2]];
    if (kind === "old") {
      const pick = oldPick(config, name, rv, day, entries);
      if (pick) return [pick];
    }
    return [pool[pool.length - 1]];
  }
  const count = rv.count || 2;
  const recent = vocabRounds(config, name).filter((r) => r.released == null || r.released <= day);
  const latest = recent[recent.length - 1];
  const releasedToday = !!latest && latest.released === day;
  const pool = releasedToday ? recent.slice(0, -1) : recent;
  const n = releasedToday ? count - 1 : count;
  return n > 0 ? pool.slice(-n) : [];
}

// "old" 요일에 고를 회차: 예전 회차(최근 keep 개 제외, 최근 oldWindow 개 안) 중
// 계획상 가장 오래전에 복습한 것 (같으면 더 예전 회차). 28일 전부터 계획을 되짚어 계산한다.
function oldPick(config, name, rv, day, entries) {
  const all = vocabRounds(config, name);
  const last = {};
  const t0 = Date.parse(`${day}T00:00:00Z`);
  for (let k = 28; k >= 0; k--) {
    const d = new Date(t0 - k * 86400000).toISOString().slice(0, 10);
    const pool = all.filter((r) => (r.released == null || r.released < d) && reviewable(config, entries, name, r, d));
    if (!pool.length) continue;
    const kind = rv.plan[new Date(d + "T00:00:00Z").getUTCDay()];
    let r = pool[pool.length - 1];
    if (kind === "previous" && pool.length > 1) r = pool[pool.length - 2];
    if (kind === "old") {
      const old = pool.slice(0, -(rv.keep || 2)).slice(-(rv.oldWindow || 6));
      if (!old.length) continue;
      r = old.reduce((a, b) => ((last[b.slug] || "") < (last[a.slug] || "") ? b : a));
      if (k === 0) return r;
    }
    last[r.slug] = d;
  }
  return null;
}

// ---------- 도전 복습 (복습 B) ----------
// 최근 14일(오늘 제외) 동안 틀린 단어를 많이 틀린 순·최근 순으로 먼저 넣고,
// 모자라면 오늘의 복습(A)에 없는 예전 회차를 날마다 돌아가며 섞어서 채운다.
// 오늘 결과는 빼고 계산하므로 하루 동안 같은 단어로 나온다.
// wordsBySlug: {slug: [{english, ...}]}. 반환 {label, words:[{slug, english}], fromWrong, rounds:[slug]} 또는 null
function seededShuffle(arr, key) {
  let h = 0x811c9dc5;
  for (let i = 0; i < key.length; i++) { h ^= key.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; }
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    h = (Math.imul(h ^ (h >>> 15), 0x2c1b3c6d) + 0x6d2b79f5) >>> 0;
    const j = h % (i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

export function challengePart(config, entries, name, day, wordsBySlug) {
  const size = RULES.challengeSize;
  let rounds = vocabRounds(config, name).filter((r) => (r.released == null || r.released < day) && reviewable(config, entries, name, r, day));
  if (!rounds.length) return null;
  // kid.challenge.rounds === "previous": 오늘의 복습(A) 바로 앞 회차 하나만 쓴다 (Ian: 복습 15 → 도전 14).
  const kid = (config.kids || []).find((k) => k.name === name) || {};
  if ((kid.challenge || {}).rounds === "previous") {
    const aSet = new Set(reviewRounds(config, name, day, entries).map((r) => r.slug));
    const i = rounds.findIndex((r) => aSet.has(r.slug));
    if (i > 0) rounds = [rounds[i - 1]];
  }
  const owner = new Map();
  for (const r of rounds) for (const w of wordsBySlug[r.slug] || []) if (!owner.has(w.english)) owner.set(w.english, r.slug);
  const from = new Date(Date.parse(`${day}T00:00:00Z`) - RULES.challengeWrongDays * 86400000).toISOString().slice(0, 10);
  const count = new Map(), last = new Map();
  for (const e of live(entries)) {
    if (e.name !== name || e.type !== "earn" || e.date < from || e.date >= day || !Array.isArray(e.wrong_words)) continue;
    for (const w of e.wrong_words) {
      if (!owner.has(w)) continue;
      count.set(w, (count.get(w) || 0) + 1);
      if ((last.get(w) || "") < e.date) last.set(w, e.date);
    }
  }
  const wrong = [...count.keys()].sort((a, b) => count.get(b) - count.get(a) || (last.get(b) < last.get(a) ? -1 : last.get(b) > last.get(a) ? 1 : 0) || (a < b ? -1 : 1));
  const out = wrong.slice(0, size).map((english) => ({ slug: owner.get(english), english }));
  const fromWrong = out.length;
  const have = new Set(out.map((w) => w.english));
  const aSlugs = new Set(reviewRounds(config, name, day, entries).map((r) => r.slug));
  const cands = rounds.filter((r) => !aSlugs.has(r.slug));
  const pool = cands.length ? cands : rounds;
  const start = Math.floor(Date.parse(`${day}T00:00:00Z`) / 86400000) % pool.length;
  const used = [];
  for (let k = 0; k < pool.length && out.length < size; k++) {
    const r = pool[(start - k + pool.length * 2) % pool.length];
    used.push(r.slug);
    for (const w of seededShuffle(wordsBySlug[r.slug] || [], `${name}|${day}|${r.slug}`)) {
      if (out.length >= size) break;
      if (have.has(w.english)) continue;
      have.add(w.english);
      out.push({ slug: r.slug, english: w.english });
    }
  }
  if (!out.length) return null;
  return { label: CHALLENGE_LABEL, words: seededShuffle(out, `${name}|${day}|order`), fromWrong, rounds: used };
}

// 아이 화면용: 도전 복습 상태
export function challengeStatus(config, entries, name, day, wordsBySlug) {
  const part = challengePart(config, entries, name, day, wordsBySlug);
  if (!part) return null;
  const submitted = !!firstRoundEntryToday(entries, name, CHALLENGE_LABEL, day);
  const label = (slug) => (kidRounds(config, name).find((r) => r.slug === slug) || {}).shortLabel || slug;
  return { ...part, roundLabels: part.rounds.map(label), submittedToday: submitted, canEarn: !submitted };
}

// ---------- 오늘의 문법 복습 ----------
// 단어의 "오늘의 복습 + 도전 복습"을 하나로: 어제까지 본 문법 단원의 새 예문 문제(bank)에서 하루 15문제.
//   1) 최근 14일(오늘 제외) 동안 틀린 개념의 문제를 먼저 (많이 틀린 개념 순, 개념당 2문제, 절반까지)
//   2) 가장 최근 단원으로 채우고, 3) 예전 단원이 있으면 날마다 돌아가며 5문제 섞는다.
// bank: {slug: [{id, c(개념), b(1=복습용 새 예문)}]} — 실전(책 문제) id 도 개념을 찾으려고 같이 들어 있다.
// 오늘 결과는 빼고 계산하므로 하루 동안 같은 문제다. 반환 {label, items:[{slug,id}], fromWrong, rounds} 또는 null
export function grammarReviewPart(config, entries, name, day, bank) {
  const units = kidRounds(config, name).filter((r) => isGrammar(r) && (r.released == null || r.released < day) &&
    reviewable(config, entries, name, r, day) && (bank[r.slug] || []).some((q) => q.b));
  if (!units.length) return null;
  const size = units.length >= RULES.grammarReviewBigUnits ? RULES.grammarReviewSizeBig : RULES.grammarReviewSize;
  const owner = new Map(); // id → {slug, c}
  for (const r of kidRounds(config, name).filter(isGrammar)) for (const q of bank[r.slug] || []) owner.set(q.id, { slug: r.slug, c: q.c });
  const useSlugs = new Set(units.map((r) => r.slug));
  const from = new Date(Date.parse(`${day}T00:00:00Z`) - RULES.grammarWrongDays * 86400000).toISOString().slice(0, 10);
  const count = new Map(), last = new Map();
  for (const e of live(entries)) {
    if (e.name !== name || e.type !== "earn" || e.date < from || e.date >= day || !Array.isArray(e.wrong_words)) continue;
    for (const id of e.wrong_words) {
      const o = owner.get(id);
      if (!o || !o.c || !useSlugs.has(o.slug)) continue;
      const key = `${o.slug}|${o.c}`;
      count.set(key, (count.get(key) || 0) + 1);
      if ((last.get(key) || "") < e.date) last.set(key, e.date);
    }
  }
  const weak = [...count.keys()].sort((a, b) => count.get(b) - count.get(a) || (last.get(b) < last.get(a) ? -1 : last.get(b) > last.get(a) ? 1 : 0) || (a < b ? -1 : 1));
  const out = [], have = new Set();
  // 책 문제(b 없음) 30%, 새 예문(b:1) 70%. 한쪽이 모자라면 마지막에 다른 쪽으로 채운다.
  const bookMax = Math.round(size * RULES.grammarBookShare);
  const quota = { book: bookMax, fresh: size - bookMax };
  let strict = true;
  const take = (slug, qs, n) => {
    for (const q of qs) {
      if (n <= 0 || out.length >= size) break;
      if (have.has(q.id)) continue;
      const kind = q.b ? "fresh" : "book";
      if (strict && quota[kind] <= 0) continue;
      quota[kind]--;
      have.add(q.id); out.push({ slug, id: q.id }); n--;
    }
  };
  const pool = (slug) => seededShuffle((bank[slug] || []).filter((q) => q.c || q.b), `${name}|${day}|${slug}`);
  for (const key of weak) {
    if (out.length >= Math.ceil(size / 2)) break;
    const [slug, c] = key.split("|");
    take(slug, pool(slug).filter((q) => q.c === c), Math.min(2, Math.ceil(size / 2) - out.length));
  }
  const fromWrong = out.length;
  const latest = units[units.length - 1];
  const older = units.slice(0, -1);
  const olderQuota = older.length ? Math.min(5, size - out.length) : 0;
  take(latest.slug, pool(latest.slug), size - out.length - olderQuota);
  const used = new Set(out.map((x) => x.slug));
  used.add(latest.slug);
  if (older.length) {
    const start = Math.floor(Date.parse(`${day}T00:00:00Z`) / 86400000) % older.length;
    for (let k = 0; k < older.length && out.length < size; k++) {
      const r = older[(start - k + older.length * 2) % older.length];
      const before = out.length;
      take(r.slug, pool(r.slug), size - out.length);
      if (out.length > before) used.add(r.slug);
    }
  }
  for (const r of [...units].reverse()) take(r.slug, pool(r.slug), size - out.length); // 그래도 모자라면
  strict = false;
  for (const r of [...units].reverse()) take(r.slug, pool(r.slug), size - out.length); // 비율을 못 맞추면
  if (!out.length) return null;
  const order = units.map((r) => r.slug).filter((s) => used.has(s)).reverse();
  return { label: GRAMMAR_REVIEW_LABEL, items: seededShuffle(out, `${name}|${day}|grammar-order`), fromWrong, rounds: order };
}

// 아이 화면용: 오늘의 문법 복습 상태
export function grammarReviewStatus(config, entries, name, day, bank) {
  const part = grammarReviewPart(config, entries, name, day, bank);
  if (!part) return null;
  const submitted = !!firstRoundEntryToday(entries, name, GRAMMAR_REVIEW_LABEL, day);
  const left = Math.max(0, dailyCap(entries, name, day, "grammar") - rewardedRoundsToday(entries, name, day, "grammar").length);
  const label = (slug) => (kidRounds(config, name).find((r) => r.slug === slug) || {}).shortLabel || slug;
  return { ...part, roundLabels: part.rounds.map(label), submittedToday: submitted, canEarn: !submitted && left > 0 };
}

// 관리자가 그날 복습을 직접 지정(review_override)했으면 그것을 쓴다.
// 반환: [{label, rounds:[slug...]}]  (보통 하나, 분할하면 "오늘의 복습 A", "오늘의 복습 B")
export function reviewParts(config, entries, name, day) {
  const parts = baseReviewParts(config, entries, name, day);
  // 관리자 "오늘 복습 한 번 더": 라벨을 바꿔(오늘의 복습 2) 새 제출로 받고, 하루 한도도 그만큼 늘린다
  const extra = extraReviews(entries, name, day);
  return extra ? parts.map((p) => ({ ...p, label: `${p.label} ${extra + 1}` })) : parts;
}

export function extraReviews(entries, name, day) {
  return live(entries).filter((e) => e.type === "review_extra" && e.name === name && e.date === day).length;
}

// 그날 크레딧 받는 시험 한도 (기본 2 + 관리자가 연 추가 복습 수)
export function dailyCap(entries, name, day, track = "vocab") {
  if (track === "grammar") return RULES.grammarCap;
  return RULES.maxRewardedPerDay + extraReviews(entries, name, day);
}

// 이 시험 라벨이 문법 구역인가 (오늘의 문법 복습 또는 문법 회차)
export function trackOf(config, name, label) {
  if (isGrammarReviewLabel(label)) return "grammar";
  return isGrammar(kidRounds(config || {}, name).find((r) => r.shortLabel === label)) ? "grammar" : "vocab";
}

function baseReviewParts(config, entries, name, day) {
  const override = live(entries).filter((e) => e.type === "review_override" && e.name === name && e.date === day).pop();
  if (override && Array.isArray(override.parts) && override.parts.length) {
    if (override.parts.length === 1) return [{ label: REVIEW_LABEL, rounds: override.parts[0] }];
    return override.parts.map((rounds, i) => ({ label: `${REVIEW_LABEL} ${"ABCDEFGH"[i]}`, rounds }));
  }
  const rounds = reviewRounds(config, name, day, entries).map((r) => r.slug);
  return rounds.length ? [{ label: REVIEW_LABEL, rounds }] : [];
}

// 복습 단어 목록. wordsBySlug: {slug: [{english, ...}]}
export function reviewWords(config, name, day, slugs, wordsBySlug) {
  const kid = (config.kids || []).find((k) => k.name === name) || {};
  const mode = (kid.review && kid.review.words) || "all";
  const groups = slugs.map((s) => (wordsBySlug[s] || []).slice());
  if (mode !== "alternate-halves" || groups.length !== 2) return groups.flat();
  // 각 Unit 을 영어 순으로 고정 정렬한 뒤 12/13 으로 자르고, 날짜 홀짝으로 앞/뒤 반을 바꾼다.
  const parity = Math.floor(Date.parse(`${day}T00:00:00Z`) / 86400000) % 2;
  return groups.flatMap((words, i) => {
    const sorted = words.sort((a, b) => (a.english < b.english ? -1 : a.english > b.english ? 1 : 0));
    // 25개 Unit 기준 첫 Unit 은 12에서, 둘째는 13에서 자른다 → 날마다 12+13 / 13+12.
    const cut = Math.min(sorted.length, Math.floor(sorted.length / 2) + i);
    return parity === 0 ? sorted.slice(0, cut) : sorted.slice(cut);
  });
}

// ---------- 시험 결과 기록 ----------

// input: {name, round, firstScore, total, attempts, day, time, sessionId, wrongWords}
// 반환: {result, add:[새 항목...]}  — 호출자가 add 를 장부에 저장한다.
export function recordResult(entries, config, input) {
  const name = String(input.name || "").trim();
  const round = normalizeRound(input.round);
  const score = Number(input.firstScore);
  const total = Number(input.total);
  const { day, time } = input;
  const scoreLabel = `${score}/${total}`;
  const track = trackOf(config, name, round);
  const base = {
    name, round, date: day, datetime: `${day} ${time}`, first_score: scoreLabel, total,
    attempts: input.attempts == null ? null : Number(input.attempts),
    session_id: input.sessionId || null,
    ...(track === "grammar" ? { track } : {}),
  };
  const result = {
    ignored: false, duplicate: false, kind: "", awarded: 0, bonus: 0, totalAwarded: 0,
    reason: "", name, round, date: day, firstScore: scoreLabel,
  };
  const finish = (add) => {
    const all = entries.concat(add);
    const before = lifetimeEarned(entries, name);
    const after = lifetimeEarned(all, name);
    const step = (config.boxes && config.boxes.step) || RULES.boxStep;
    result.balance = balance(all, name);
    result.today = todayEarned(all, name, day);
    result.lifetimeEarned = after;
    result.milestonesReached = milestonesUpTo(after, step).filter((m) => m > before);
    return { result, add };
  };

  if (isTestName(name)) {
    result.ignored = true;
    result.reason = "이름 TEST는 기록하지 않아요.";
    return { result, add: [] };
  }

  // 같은 시험 세션은 한 번만 (1차/완료 두 번 와도)
  const dup = live(entries).find((e) => input.sessionId && e.session_id === input.sessionId);
  if (dup) {
    result.duplicate = true;
    result.reason = "이미 반영된 결과예요.";
    return finish([]);
  }

  const wrongs = parseWrongWords(input.wrongWords);
  const earn = (credits, kind, note) => ({ ...base, type: "earn", kind, credits, wrong_words: wrongs, note });

  // 새 시험 두 번째 기회: 복습과 같은 보상
  if (!isChallengeLabel(round) && !isReviewLabel(round) && !isGrammarReviewLabel(round)) {
    const rt = retakeInfo(entries, name, round, day, config);
    if (rt) {
      const R = REWARDS[retakeRewardKind(track)];
      const need = Math.floor((total * R.pct) / 100);
      const firstLabel = `${rt.firstScore}/${rt.total}`;
      const cap = dailyCap(entries, name, day, track);
      const note = `${round} 두 번째 ${scoreLabel} (1차 ${firstLabel})`;
      if (!(total > 0 && score >= need)) {
        result.kind = "retake";
        result.reason = `두 번째 시험 ${scoreLabel}는 ${R.pct}% 기준(${need}개) 미만이라 크레딧이 없어요. 1차에 받은 크레딧은 그대로예요.`;
        return finish([earn(0, "retake", `${note} (${R.pct}% 미만)`)]);
      }
      if (rewardedRoundsToday(entries, name, day, track).length >= cap) {
        result.kind = "practice";
        result.reason = `기준은 넘었지만 오늘 크레딧은 이미 ${cap}번 받았어요.`;
        return finish([earn(0, "practice", `${round} 두 번째 ${scoreLabel} (하루 보상 한도)`)]);
      }
      const extra = score === total ? R.perfect : score === total - 1 ? R.near : 0;
      const add = [{ ...earn(R.base, "retake", note), slot: true }];
      if (extra) {
        add.push({ ...base, type: "bonus", kind: "retake", credits: extra,
          note: score === total ? `${round} 두 번째 만점 보너스` : `${round} 두 번째 하나만 틀린 보너스` });
      }
      result.kind = "retake";
      result.awarded = R.base;
      result.bonus = extra;
      result.totalAwarded = R.base + extra;
      result.reason = `두 번째 시험 ${scoreLabel}! ${result.totalAwarded} 크레딧을 받았어요!`
        + (score === total ? " (만점 보너스 포함)" : extra ? " (하나만 틀린 보너스 포함)" : "");
      return finish(add);
    }
  }

  if (firstRoundEntryToday(entries, name, round, day)) {
    result.kind = "repeat";
    result.reason = `오늘 ${round}은 이미 처음 제출이 기록돼 있어요. 같은 회차는 하루에 한 번만 세요.`;
    return finish([earn(0, "repeat", `${round} 1차 ${scoreLabel} (오늘 두 번째 제출)`)]);
  }

  let kind;
  if (isChallengeLabel(round)) {
    kind = "challenge";
  } else if (isGrammarReviewLabel(round)) {
    kind = "grammar_review"; // 문제 목록은 서버가 제출 검증 때 확인한다 (grammarReviewPart)
  } else if (isReviewLabel(round)) {
    const parts = reviewParts(config, entries, name, day);
    const part = parts.find((p) => p.label === round);
    if (!part) {
      result.kind = "review";
      result.reason = "오늘의 복습은 이전에 본 시험이 있을 때 열려요. 이번 결과는 연습으로 기록했어요.";
      return finish([earn(0, "practice", `${round} 1차 ${scoreLabel} (복습 없음)`)]);
    }
    kind = "review";
    base.review_of = part.rounds.join(",");
  } else if (roundTakenBefore(entries, name, round, day)) {
    result.kind = "practice";
    result.reason = `${round}은 이미 본 시험이라 연습이에요. 크레딧은 오늘의 복습과 처음 보는 시험에서만 받아요.`;
    return finish([earn(0, "practice", `${round} 1차 ${scoreLabel} (연습)`)]);
  } else {
    kind = "new";
  }
  result.kind = kind;
  const again = kind === "new" && day >= RULES.retakeFrom && score < total
    ? " 내일 한 번 더 볼 수 있어요(내일 새 단어가 나오면 복습으로 가요). 통과하면 복습처럼 4~6 크레딧을 줘요." : "";

  const R = REWARDS[kind];
  const need = Math.floor((total * R.pct) / 100);
  const pct = R.pct + "%";
  if (!(total > 0 && score >= need)) {
    result.reason = `1차 ${scoreLabel}는 ${pct} 기준(${need}개) 미만이라 크레딧이 없어요.` + again;
    return finish([earn(0, kind, `${round} 1차 ${scoreLabel} (${pct} 미만)`)]);
  }

  const rewarded = rewardedRoundsToday(entries, name, day, track);
  if (kind !== "challenge" && rewarded.length >= dailyCap(entries, name, day, track)) {
    result.reason = `기준은 넘었지만 오늘 ${track === "grammar" ? "문법 " : ""}크레딧은 이미 ${dailyCap(entries, name, day, track)}번 받았어요.` + again;
    return finish([earn(0, kind, `${round} 1차 ${scoreLabel} (하루 보상 한도)`)]);
  }

  const add = [earn(R.base, kind, `${round} 1차 ${scoreLabel}`)];
  result.awarded = R.base;
  let bonus = 0;
  if (score === total) bonus = R.perfect;
  else if (score === total - 1) bonus = R.near;
  if (bonus) {
    add.push({ ...base, type: "bonus", kind, credits: bonus,
      note: score === total ? `${round} 만점 보너스` : `${round} 하나만 틀린 보너스` });
  }
  result.bonus = bonus;
  // 주간 꾸준함 보너스: 이번 주 복습 통과한 날이 오늘로 5일째가 되면 한 번
  let weekly = 0;
  if (kind === "review") {
    const week = weekStart(day);
    const days = new Set(reviewDays(entries, name, week));
    days.add(day);
    const already = live(entries).some((e) => e.name === name && e.type === "bonus" && e.kind === "weekly" && e.week === week);
    if (!already && days.size >= RULES.weeklyReviewDays) {
      weekly = RULES.weeklyReviewBonus;
      add.push({ ...base, session_id: null, type: "bonus", kind: "weekly", week, credits: weekly,
        note: `이번 주 복습 ${RULES.weeklyReviewDays}일 보너스` });
    }
  }
  result.weeklyBonus = weekly;
  result.totalAwarded = result.awarded + bonus + weekly;
  result.reason = `${result.totalAwarded} 크레딧을 받았어요!` + (score === total ? " (만점 보너스 포함)" : bonus ? " (하나만 틀린 보너스 포함)" : "")
    + (weekly ? ` 이번 주 복습 ${RULES.weeklyReviewDays}일 달성 +${weekly}!` : "") + again;
  return finish(add);
}

// ---------- 부모 조작 ----------

export function formatCreditOr(credits) {
  return `${credits * RULES.wonPerCredit}원 또는 게임 ${credits * RULES.minPerCredit}분`;
}

// 사용: 게임(gameMin)·유투브(youtubeMin)·용돈(won) 중 하나. 5크레딧 단위(10분 또는 500원),
// 게임·유투브는 각각 하루 30분까지, 잔액 아래로 못 감. memo 는 기록에 괄호로 붙는다.
export const SPEND_KINDS = Object.freeze({
  game: { label: "게임", field: "game_min", unit: "분" },
  youtube: { label: "유투브", field: "youtube_min", unit: "분" },
  won: { label: "용돈", field: "won", unit: "원" },
});

// 그날 이미 쓴 양 {game, youtube, won}
export function usedToday(entries, name, day) {
  const out = { game: 0, youtube: 0, won: 0 };
  for (const e of live(entries)) {
    if (e.name !== name || e.date !== day || e.type !== "spend") continue;
    out.game += Number(e.game_min) || 0;
    out.youtube += Number(e.youtube_min) || 0;
    out.won += Number(e.won) || 0;
  }
  return out;
}

export function spend(entries, { name, gameMin = null, youtubeMin = null, won = null, day, time, actor = "", memo = "" }) {
  const bal = balance(entries, name);
  const given = [["game", gameMin], ["youtube", youtubeMin], ["won", won]].filter(([, v]) => v != null);
  if (given.length !== 1) return { ok: false, reason: "게임·유투브·용돈 중 하나만 골라 주세요.", balance: bal };
  const [kind, amount] = given[0];
  const K = SPEND_KINDS[kind];
  const tail = memo ? ` (${String(memo).slice(0, 30)})` : "";
  let credits;
  if (kind !== "won") {
    const unit = RULES.spendUnitCredits * RULES.minPerCredit;
    if (!(amount > 0) || amount % unit) return { ok: false, reason: `${K.label} 시간은 ${unit}분 단위로만 쓸 수 있어요.`, balance: bal };
    credits = amount / RULES.minPerCredit;
    const already = usedToday(entries, name, day)[kind];
    if (already + amount > RULES.dailyGameMinCap) {
      return { ok: false, reason: `오늘 ${K.label}은 ${RULES.dailyGameMinCap}분까지예요. 이미 ${already}분 썼어요.`, balance: bal };
    }
  } else {
    const unit = RULES.spendUnitCredits * RULES.wonPerCredit;
    if (!(amount > 0) || amount % unit) return { ok: false, reason: `금액은 ${unit}원 단위로만 쓸 수 있어요.`, balance: bal };
    credits = amount / RULES.wonPerCredit;
  }
  if (credits > bal) return { ok: false, reason: `잔액이 ${bal} 크레딧뿐이라 ${credits} 크레딧을 쓸 수 없어요.`, balance: bal };
  const entry = {
    name, type: "spend", spend_kind: kind, credits: -credits, date: day, datetime: `${day} ${time}`, actor,
    game_min: kind === "game" ? amount : 0, youtube_min: kind === "youtube" ? amount : 0, won: kind === "won" ? amount : 0,
    note: `${K.label} ${kind === "won" ? amount + "원" : amount + "분"} 사용` + tail,
  };
  if (kind === "won") {
    // 용돈: 30% 는 저금통으로, 저금한 만큼의 50% 를 아빠가 더 얹는다 (취소하면 저금도 같이 빠짐)
    entry.saved = Math.round((amount * RULES.saveRate) / 10) * 10;   // 10원 단위 (500원 → 150원)
    entry.match = Math.round((entry.saved * RULES.saveMatch) / 10) * 10;
    entry.cash = amount - entry.saved;
    entry.note = `용돈 ${amount}원 → 현금 ${entry.cash}원 · 저금 ${entry.saved}원 + 아빠 ${entry.match}원` + tail;
    return { ok: true, add: [entry], balance: bal - credits,
      reason: `${credits} 크레딧: 현금 ${entry.cash}원, 저금 ${entry.saved + entry.match}원 (아빠 +${entry.match}원)` };
  }
  return { ok: true, add: [entry], balance: bal - credits, reason: `${K.label} ${amount}분 · ${credits} 크레딧을 썼어요.` };
}

// 저금통: 마지막 통장 입금(save_reset) 뒤의 용돈 저금 + 아빠 보탬.
// 반환 {principal, match, total, goal, left, reached, lifetime, deposited, deposits:[{date, amount}]}
export function savings(entries, name) {
  let principal = 0, match = 0, lifetime = 0, deposited = 0;
  const deposits = [];
  for (const e of live(entries)) {
    if (e.name !== name) continue;
    if (e.type === "spend") {
      const p = Number(e.saved) || 0, m = Number(e.match) || 0;
      principal += p; match += m; lifetime += p + m;
    } else if (e.type === "save_reset") {
      deposits.push({ date: e.date, amount: Number(e.amount) || 0 });
      deposited += Number(e.amount) || 0;
      principal = 0; match = 0;
    }
  }
  const total = principal + match;
  return { principal, match, total, goal: RULES.saveGoal, left: Math.max(0, RULES.saveGoal - total),
    reached: total >= RULES.saveGoal, lifetime, deposited, deposits };
}

// 저금통을 실제 통장에 넣고 0 으로 (관리자)
export function saveReset(entries, { name, day, time, actor = "" }) {
  const s = savings(entries, name);
  if (!s.total) return { ok: false, reason: "저금통이 비어 있어요.", add: [] };
  return { ok: true, reason: `${s.total.toLocaleString("ko-KR")}원을 통장에 넣은 것으로 기록하고 저금통을 비웠어요.`,
    add: [marker("save_reset", { name, date: day, time, actor, amount: s.total, principal: s.principal, match: s.match })] };
}

// 보너스(+)/차감(-). 차감은 잔액 범위 안에서만.
export function adjust(entries, { name, credits, note, day, time, actor = "" }) {
  const bal = balance(entries, name);
  const n = Number(credits);
  if (!Number.isInteger(n) || n === 0) return { ok: false, reason: "0이 아닌 정수를 넣어 주세요.", balance: bal };
  if (bal + n < 0) return { ok: false, reason: `잔액이 ${bal} 크레딧이라 ${n}만큼 뺄 수 없어요.`, balance: bal };
  const entry = { name, type: "adjust", credits: n, date: day, datetime: `${day} ${time}`, actor,
    note: String(note || "").trim().slice(0, 30) || (n > 0 ? "보너스" : "차감") };
  return { ok: true, add: [entry], balance: bal + n, reason: `${n > 0 ? "+" : ""}${n} 크레딧 반영했어요.` };
}

// 크레딧 변화 없는 표시 항목 (상자 전달·이미 공부함·재응시 허용·복습 지정)
export function marker(type, fields) {
  if (!ZERO_TYPES.has(type)) throw new Error("unknown marker " + type);
  return { ...fields, type, credits: 0, datetime: `${fields.date} ${fields.time || "00:00"}` };
}

// ---------- 아이 화면용 공개 상태 (집계만) ----------

export function kidStatus(entries, config, name, day, time = "23:59") {
  const rewarded = rewardedRoundsToday(entries, name, day);
  const slotsLeft = Math.max(0, dailyCap(entries, name, day) - rewarded.length);
  const grammarSlotsLeft = Math.max(0, dailyCap(entries, name, day, "grammar") - rewardedRoundsToday(entries, name, day, "grammar").length);
  const reopened = new Set(live(entries).filter((e) => e.type === "reopen" && e.name === name && e.date === day).map((e) => e.round));
  const rounds = {};
  for (const r of kidRounds(config, name)) {
    if (!isReleased(config, r, day, time)) continue;
    const label = r.shortLabel;
    const submitted = !!firstRoundEntryToday(entries, name, label, day);
    const taken = roundTakenBefore(entries, name, label, day);
    const rt = retakeInfo(entries, name, label, day, config);
    const left = isGrammar(r) ? grammarSlotsLeft : slotsLeft;
    rounds[label] = rt
      // 두 번째 기회가 남은 새 시험: 다시 볼 수 있음 (복습처럼 하루 한도 1칸)
      ? { submittedToday: false, canEarn: left > 0, practiceOnly: false,
          retake: true, firstScore: `${rt.firstScore}/${rt.total}` }
      : { submittedToday: submitted && !reopened.has(label), canEarn: !submitted && !taken && left > 0, practiceOnly: taken };
    if (isGrammar(r)) rounds[label].grammar = true;
  }
  const review = reviewParts(config, entries, name, day).map((p) => {
    const submitted = !!firstRoundEntryToday(entries, name, p.label, day);
    return { label: p.label, rounds: p.rounds, submittedToday: submitted && !reopened.has(p.label), canEarn: !submitted && slotsLeft > 0 };
  });
  const step = (config.boxes && config.boxes.step) || RULES.boxStep;
  const d = dailySummary(entries, name, { days: 1, today: day })[0] || { test: 0, life: 0, adjust: 0 };
  return {
    name, day, balance: balance(entries, name), today: todayEarned(entries, name, day),
    // 아이 화면 "오늘 +N": 시험·생활·보너스(차감 포함)를 합친 값 (사용은 뺌)
    // 사용(게임·용돈)은 따로 보여 준다
    todayParts: { test: d.test, life: d.life, adjust: d.adjust, spend: d.spend || 0, total: d.test + d.life + d.adjust + (d.spend || 0) },
    slotsLeft, grammarSlotsLeft, rounds, review, box: boxProgress(entries, name, step), savings: savings(entries, name),
    used: usedToday(entries, name, day),
  };
}

// ---------- 생활 크레딧 ----------
// config.life: [{id, label, kind:"check"|"choice"|"count", credits | options[{value,label,credits}] | per,max,unit, kids?}]
// 흐름: 아이가 아이 화면에서 체크해 보냄(life_claim, 0 크레딧) → 부모가 관리 화면에서 확인·수정해 저장(setLife).
// 한 아이·한 날짜의 생활 항목은 저장할 때마다 통째로 바뀐다(이전 항목은 취소하고 새로 기록).
// 생활 크레딧은 잔액에만 들어가고, 보석 상자 누적·"오늘 획득"(시험)에는 넣지 않는다.
// 하루 차감은 RULES.lifePenaltyCap 까지, 그리고 잔액이 0 아래로 내려가지 않게 줄여서 기록한다.

export function lifeItems(config, name) {
  return (config.life || []).filter((i) => !Array.isArray(i.kids) || i.kids.includes(name));
}

// 항목 하나의 값 → 크레딧. 값이 비었거나 잘못되면 null.
export function lifeCredits(item, value) {
  if (value == null || value === "" || value === false) return null;
  if (item.kind === "check") return value === true ? Number(item.credits) || 0 : null;
  if (item.kind === "choice") {
    const opt = (item.options || []).find((o) => o.value === value);
    return opt ? Number(opt.credits) || 0 : null;
  }
  if (item.kind === "count") {
    const n = Number(value);
    if (!Number.isInteger(n) || n <= 0 || n > 100) return null;
    const c = n * (Number(item.per) || 0);
    return item.max != null ? Math.min(c, Number(item.max)) : c;
  }
  return null;
}

function lifeNote(item, value) {
  if (item.kind === "check") return item.label;
  if (item.kind === "choice") return `${item.label} ${(item.options.find((o) => o.value === value) || {}).label || value}`;
  return `${item.label} ${value}${item.unit || ""}`;
}

// 값 묶음 검사: {ok, rows:[{item, value, credits}], reason}
export function checkLifeValues(config, name, values) {
  const known = new Map(lifeItems(config, name).map((i) => [i.id, i]));
  const rows = [];
  if (!values || typeof values !== "object" || Array.isArray(values)) return { ok: false, reason: "값을 확인해 주세요.", rows };
  for (const [id, value] of Object.entries(values)) {
    const item = known.get(id);
    if (!item) return { ok: false, reason: `알 수 없는 항목: ${id}`, rows: [] };
    if (value == null || value === "" || value === false || value === 0) continue;
    const credits = lifeCredits(item, value);
    if (credits == null) return { ok: false, reason: `${item.label} 값을 확인해 주세요.`, rows: [] };
    rows.push({ item, value, credits });
  }
  return { ok: true, rows };
}

// 장부 순서상 마지막 항목 (없으면 null). 같은 분 안의 순서도 지키려고 배열 순서를 쓴다.
function lastOf(entries, pred) {
  for (let i = entries.length - 1; i >= 0; i--) if (pred(entries[i])) return { e: entries[i], i };
  return null;
}

// 그날 생활 상태: 저장된 값(부모 확인) + 아이가 보낸 값(확인 대기 여부)
export function lifeDay(entries, name, day) {
  const L = live(entries);
  const rows = L.filter((e) => e.type === LIFE_TYPE && e.name === name && e.date === day);
  const values = {};
  for (const e of rows) if (e.item && e.item[0] !== "_") values[e.item] = e.value;
  const claim = lastOf(L, (e) => e.type === "life_claim" && e.name === name && e.date === day);
  const ok = lastOf(L, (e) => e.type === "life_ok" && e.name === name && e.date === day);
  const rej = lastOf(L, (e) => e.type === "life_reject" && e.name === name && e.date === day);
  // 거절: 아이가 보낸 체크 뒤에(그리고 마지막 승인 뒤에) 부모가 거절했으면 대기 해제 + 거절 표시
  const rejected = !!(claim && rej && rej.i > claim.i && (!ok || rej.i > ok.i));
  return {
    values,
    total: rows.reduce((s, e) => s + (Number(e.credits) || 0), 0),
    ids: rows.map((e) => e.id).filter((x) => x != null),
    savedAt: ok ? String(ok.e.datetime || "").slice(11, 16) : null,
    claim: claim ? { values: claim.e.values || {}, at: String(claim.e.datetime || "").slice(11, 16),
      pending: (!ok || claim.i > ok.i) && !rejected,
      rejected, rejectNote: rejected ? String(rej.e.note || "") : "" } : null,
  };
}

// 아이가 보낸 체크 (크레딧 없음). 반환 {ok, reason, add}
export function claimLife(entries, config, { name, day, values, time = "00:00" }) {
  const chk = checkLifeValues(config, name, values);
  if (!chk.ok) return { ok: false, reason: chk.reason, add: [] };
  const clean = Object.fromEntries(chk.rows.map((r) => [r.item.id, r.value]));
  return { ok: true, reason: "엄마·아빠에게 보냈어요. 확인하면 크레딧이 들어가요.",
    add: [marker("life_claim", { name, date: day, time, values: clean })] };
}

// 부모 저장: values {id: true | "done" | 3 ...}. 반환 {ok, reason, add, voidIds, balance, total}
export function setLife(entries, config, { name, day, values, time = "00:00", actor = "", today = null }) {
  const bal = balance(entries, name);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(String(day || ""))) return { ok: false, reason: "날짜를 확인해 주세요.", add: [], balance: bal };
  if (today && day > today) return { ok: false, reason: "앞으로의 날짜는 기록할 수 없어요.", add: [], balance: bal };
  const chk = checkLifeValues(config, name, values);
  if (!chk.ok) return { ok: false, reason: chk.reason, add: [], balance: bal };
  const stamp = { name, date: day, datetime: `${day} ${time}`, actor };
  const add = chk.rows.map((r) => ({ ...stamp, type: LIFE_TYPE, item: r.item.id, value: r.value, credits: r.credits, note: lifeNote(r.item, r.value),
    ...(r.item.box ? { box: true } : {}) }));
  const prev = lifeDay(entries, name, day);
  // 차감 줄이기: 하루 한도, 그리고 잔액 0 바닥 (이전 저장분을 뺀 잔액 기준)
  const plus = add.reduce((s, e) => s + Math.max(0, e.credits), 0);
  const minus = add.reduce((s, e) => s + Math.min(0, e.credits), 0);
  const base = bal - prev.total;
  let applied = Math.max(minus, -RULES.lifePenaltyCap);
  applied = Math.min(0, Math.max(applied, -(base + plus)));
  const relief = applied - minus;
  if (relief > 0) {
    const why = applied === -RULES.lifePenaltyCap ? `하루 차감 한도 ${RULES.lifePenaltyCap}` : "잔액 0 아래로는 안 내려가요";
    add.push({ ...stamp, type: LIFE_TYPE, item: "_limit", value: relief, credits: relief, note: `차감 조정 +${relief} (${why})` });
  }
  const total = plus + applied;
  add.push(marker("life_ok", { name, date: day, time, actor }));
  const same = JSON.stringify(Object.entries(prev.values).sort()) === JSON.stringify(chk.rows.map((r) => [r.item.id, r.value]).sort());
  if (same && prev.total === total) {
    // 값은 그대로 → 확인 표시만 남긴다 (아이 체크 대기 해제)
    return { ok: true, reason: `${name} ${day} 확인했어요 (바뀐 크레딧 없음).`, add: add.slice(-1), voidIds: [], balance: bal, total };
  }
  return { ok: true, reason: `${name} ${day} 생활 크레딧 ${total > 0 ? "+" : ""}${total} 저장했어요.`, add, voidIds: prev.ids,
    balance: base + total, total };
}

// 아이가 보낸 체크 거절 (크레딧 변화 없음). 아이는 고쳐서 다시 보낼 수 있다.
export function lifeReject(entries, name, day, { time = "00:00", actor = "", note = "" } = {}) {
  const c = lifeDay(entries, name, day).claim;
  if (!c || !c.pending) return { ok: false, reason: `${name} ${day} 에 확인 대기 중인 체크가 없어요.`, add: [] };
  return { ok: true, reason: `${name} ${day} 체크를 거절했어요. 아이 화면에 다시 확인해 달라고 보여요.`,
    add: [marker("life_reject", { name, date: day, time, actor, note: String(note || "").trim().slice(0, 30) })] };
}

// 그날 승인 취소: 그날 생활 크레딧(차감 조정 포함)과 확인 표시를 모두 취소한다.
// 아이가 보낸 체크가 있으면 다시 "확인 대기"가 된다.
export function lifeUndo(entries, name, day) {
  const ids = live(entries).filter((e) => e.name === name && e.date === day && (e.type === LIFE_TYPE || e.type === "life_ok"))
    .map((e) => e.id).filter((x) => x != null);
  if (!ids.length) return { ok: false, reason: `${name} ${day} 에 취소할 승인이 없어요.`, add: [], voidIds: [] };
  const total = lifeDay(entries, name, day).total;
  return { ok: true, reason: `${name} ${day} 승인을 취소했어요 (${total > 0 ? "−" + total : total < 0 ? "+" + -total : "크레딧 변화 없음"}).`, add: [], voidIds: ids };
}

// 아이 화면용 생활 상태 (오늘)
export function lifeStatus(entries, config, name, day) {
  const d = lifeDay(entries, name, day);
  return { day, items: lifeItems(config, name), values: d.values, total: d.total, savedAt: d.savedAt, claim: d.claim,
    penaltyCap: RULES.lifePenaltyCap };
}

// ---------- 날짜별 요약 ----------
// 반환: [{day, test, life, adjust, spend, net, items:[{note, credits, type}]}] (최근 날짜 먼저)
export function dailySummary(entries, name, { days = 30, today = seoulParts().day } = {}) {
  const from = new Date(Date.parse(`${today}T00:00:00Z`) - (days - 1) * 86400000).toISOString().slice(0, 10);
  const byDay = new Map();
  for (const e of live(entries)) {
    if (e.name !== name || e.date < from || e.date > today) continue;
    const c = Number(e.credits) || 0;
    if (!c) continue;
    const d = byDay.get(e.date) || { day: e.date, test: 0, life: 0, adjust: 0, spend: 0, net: 0, items: [] };
    const key = e.type === "earn" || e.type === "bonus" ? "test" : e.type === LIFE_TYPE ? "life" : e.type === "spend" ? "spend" : "adjust";
    d[key] += c;
    d.net += c;
    d.items.push({ type: key, note: e.note || e.type, credits: c, time: String(e.datetime || "").slice(11, 16) });
    byDay.set(e.date, d);
  }
  return [...byDay.values()].sort((a, b) => (a.day < b.day ? 1 : -1));
}
