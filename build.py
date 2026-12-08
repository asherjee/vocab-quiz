#!/usr/bin/env python3
"""Build GitHub Pages vocab quizzes, study (외우기) pages, and the index page.

Rebuild everything from rounds.json + data/<slug>/:
  python3 build.py

Every round also gets a per-kid study page at <kid>/<slug>/study.html.
Future rounds added with --kid (or the schedule routine: Joy Tue/Thu, Ian Wed/Sat) get one automatically.

Add a new round, then rebuild:
  python3 build.py --from /workspace/vocab/day35 --slug day35 \\
      --heading "DAY 35 Title" --short-label "DAY 35" --topic "Title" \\
      --name-mode select --names Joy
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROUNDS_PATH = ROOT / "rounds.json"


def load_rounds() -> dict:
    return json.loads(ROUNDS_PATH.read_text(encoding="utf-8"))


def save_rounds(cfg: dict) -> None:
    ROUNDS_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_boxes_config(cfg: dict) -> None:
    """Write the boxes section of rounds.json for the browser (one source of truth)."""
    boxes = cfg.get("boxes") or {"step": 300, "rewards": {}}
    body = (
        "/* Generated from rounds.json boxes — edit rounds.json, then rebuild. */\n"
        "window.VOCAB_BOXES = "
        + json.dumps(boxes, ensure_ascii=False)
        + ";\n"
    )
    (ROOT / "boxes-config.js").write_text(body, encoding="utf-8")


def load_items(data: dict, icon_web_prefix: str, icons_dir: Path) -> list[dict]:
    meaning: dict[str, str] = {}
    for row in data.get("test_order") or []:
        eng = (row.get("english") or "").strip()
        if not eng:
            continue
        meaning[eng] = (row.get("test_korean") or row.get("korean") or "").strip()

    items: list[dict] = []
    seen: set[str] = set()
    for row in data.get("words") or []:
        eng = (row.get("english") or "").strip()
        if not eng or eng in seen:
            continue
        seen.add(eng)
        ko = meaning.get(eng) or (row.get("korean") or "").strip()
        item = {"english": eng, "korean": ko}
        stem = eng.replace(" ", "_")
        icon_file = icons_dir / f"{stem}.png"
        if icon_file.is_file():
            item["icon"] = f"{icon_web_prefix}/{stem}.png"
        items.append(item)
    if not items:
        raise SystemExit("No words found in words.json")
    return items


from credit_js import CREDIT_JS  # noqa: E402


INDEX_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow">
  <meta name="color-scheme" content="light">
  <title>영어 단어 시험</title>
  <style>
    :root {
      --navy: #1E3A5F;
      --navy-deep: #14283F;
      --gold: #C99438;
      --gold-soft: #E8C882;
      --paper: #FFFEFB;
      --ink: #1A2332;
      --muted: #5B6775;
      --line: #D0D7E2;
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; padding: 0; }
    body {
      font-family: "Apple SD Gothic Neo", "Apple SD 고딕 Neo", "Noto Sans KR",
        "Noto Sans CJK KR", "Malgun Gothic", "맑은 고딕", "Nanum Gothic",
        system-ui, -apple-system, sans-serif;
      background: #E8EEF4;
      color: var(--ink);
      min-height: 100vh;
      line-height: 1.45;
    }
    header.app {
      background: var(--navy);
      color: #fff;
      padding: 22px 20px 18px;
      border-bottom: 5px solid var(--gold);
    }
    header.app .kicker {
      color: var(--gold-soft);
      font-weight: 600;
      font-size: 0.9rem;
    }
    header.app h1 {
      margin: 6px 0 0;
      font-size: 1.85rem;
      letter-spacing: -0.02em;
    }
    header.app p { margin: 8px 0 0; color: #D6DEE8; }
    .wrap { max-width: 720px; margin: 0 auto; padding: 20px 16px 48px; }
    .list { display: grid; gap: 14px; }
    a.card {
      display: block;
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 20px 20px 18px;
      text-decoration: none;
      color: inherit;
      box-shadow: 0 8px 28px rgba(20, 40, 68, 0.08);
    }
    a.card:hover { border-color: var(--navy); }
    a.card:active { transform: translateY(1px); }
    a.card .label {
      color: var(--gold);
      font-weight: 700;
      font-size: 0.9rem;
    }
    a.card h2 {
      margin: 4px 0 6px;
      color: var(--navy);
      font-size: 1.45rem;
    }
    a.card .meta { color: var(--muted); font-weight: 600; }
    .go {
      display: inline-block;
      margin-top: 12px;
      background: var(--navy);
      color: #fff;
      font-weight: 700;
      padding: 10px 16px;
      border-radius: 10px;
    }
    footer {
      text-align: center;
      color: var(--muted);
      font-size: 0.8rem;
      margin-top: 28px;
    }
  </style>
</head>
<body>
  <header class="app">
    <div class="kicker">영어 단어</div>
    <h1>단어 시험</h1>
    <p>누구의 시험인지 골라 보세요.</p>
  </header>
  <div class="wrap">
    <div class="list">
__CARDS__
    </div>
    <p style="text-align:center;margin-top:22px;">
      <a href="credits.html" style="color:#1E3A5F;font-weight:700;text-decoration:none;">💎 크레딧 장부 보기</a>
    </p>
    <footer>아이콘: Twemoji (CC-BY 4.0)</footer>
  </div>
</body>
</html>
'''


KID_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow">
  <meta name="color-scheme" content="light">
  <title>__NAME__의 단어 시험</title>
  <style>
    :root {
      --navy: #1E3A5F;
      --navy-deep: #14283F;
      --gold: #C99438;
      --gold-soft: #E8C882;
      --paper: #FFFEFB;
      --ink: #1A2332;
      --muted: #5B6775;
      --line: #D0D7E2;
      --ok: #14643C;
      --ok-bg: #E7F6EE;
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; padding: 0; }
    body {
      font-family: "Apple SD Gothic Neo", "Apple SD 고딕 Neo", "Noto Sans KR",
        "Noto Sans CJK KR", "Malgun Gothic", "맑은 고딕", "Nanum Gothic",
        system-ui, -apple-system, sans-serif;
      background: #E8EEF4;
      color: var(--ink);
      min-height: 100vh;
      line-height: 1.45;
    }
    header.app {
      background: var(--navy);
      color: #fff;
      padding: 22px 20px 18px;
      border-bottom: 5px solid var(--gold);
    }
    header.app .kicker { color: var(--gold-soft); font-weight: 600; font-size: 0.9rem; }
    header.app h1 { margin: 6px 0 0; font-size: 1.85rem; letter-spacing: -0.02em; }
    header.app p { margin: 8px 0 0; color: #D6DEE8; }
    .wrap { max-width: 720px; margin: 0 auto; padding: 20px 16px 48px; }
    .credit {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 18px 20px;
      margin-bottom: 16px;
      box-shadow: 0 8px 28px rgba(20, 40, 68, 0.08);
      text-align: center;
    }
    .credit .label { color: var(--gold); font-weight: 700; }
    .credit .big { font-size: 2.4rem; font-weight: 800; color: var(--navy); letter-spacing: -0.03em; }
    .credit .eq { margin-top: 4px; font-weight: 700; color: var(--navy-deep); }
    .credit a { display: inline-block; margin-top: 10px; color: var(--navy); font-weight: 700; text-decoration: none; }
    .pending-lines {
      display: none;
      margin-top: 12px;
      padding: 10px 12px;
      border-radius: 12px;
      background: #FFF8E8;
      color: var(--navy);
      font-weight: 700;
      font-size: 0.95rem;
      text-align: left;
    }
    .pending-lines.show { display: block; }
    .pending-line + .pending-line { margin-top: 6px; }
    .today-note {
      background: var(--ok-bg);
      color: var(--ok);
      border-radius: 12px;
      padding: 10px 14px;
      font-weight: 700;
      margin-bottom: 14px;
      text-align: center;
    }
    h3.section { margin: 22px 0 10px; color: var(--navy); font-size: 1.05rem; }
    .list { display: grid; gap: 14px; }
    .card {
      display: block;
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 20px 20px 18px;
      text-decoration: none;
      color: inherit;
      box-shadow: 0 8px 28px rgba(20, 40, 68, 0.08);
    }
    a.card:hover { border-color: var(--navy); }
    .card.featured { border: 3px solid var(--gold); background: #FFFBF1; }
    .card.disabled { opacity: 0.7; }
    .card .label { color: var(--gold); font-weight: 700; font-size: 0.9rem; }
    .card h2 { margin: 4px 0 6px; color: var(--navy); font-size: 1.45rem; }
    .card .sub-round { color: var(--muted); font-size: 0.9rem; font-weight: 600; margin: -2px 0 6px; }
    .card .meta { color: var(--muted); font-weight: 600; }
    .badge {
      display: inline-block;
      margin-left: 6px;
      padding: 2px 10px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
      vertical-align: middle;
    }
    .badge.reward { background: var(--ok-bg); color: var(--ok); }
    .badge.none { background: #EEF1F5; color: var(--muted); }
    .badge.done { background: #E8EEF9; color: var(--navy); }
    .go {
      display: inline-block;
      margin-top: 12px;
      background: var(--navy);
      color: #fff;
      font-weight: 700;
      padding: 10px 16px;
      border-radius: 10px;
    }
    .go.gold { background: var(--gold); color: #fff; }
    .go.grey { background: #8A94A3; }
    .card .actions {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      margin-top: 14px;
    }
    .card .actions .go {
      margin-top: 0;
      text-align: center;
      text-decoration: none;
    }
    .card .actions .go.study {
      grid-column: 1 / -1;
      background: var(--gold);
      color: #fff;
      font-size: 1.08rem;
      box-shadow: 0 6px 16px rgba(201, 148, 56, 0.35);
    }
    .card .actions .go.practice {
      border: 1px solid var(--navy);
      background: var(--paper);
      color: var(--navy);
    }
    .card .actions .go.test { background: var(--navy); color: #fff; }
    .rules {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 18px 20px;
      margin-top: 22px;
      color: var(--ink);
    }
    .rules h2 { margin: 0 0 8px; color: var(--navy); font-size: 1.15rem; }
    .rules ul { margin: 0; padding-left: 1.2em; }
    .rules li { margin: 6px 0; }
    .home { display: inline-block; margin-top: 18px; color: var(--navy); font-weight: 700; text-decoration: none; }
    footer { text-align: center; color: var(--muted); font-size: 0.8rem; margin-top: 28px; }
  </style>
</head>
<body>
  <header class="app">
    <div class="kicker">영어 단어</div>
    <h1>__NAME__의 단어 시험</h1>
    <p>먼저 외우고, 시험을 봐 보세요. 이름은 이미 들어 있어요.</p>
  </header>
  <div class="wrap">
    <div class="credit" id="creditBox">
      <div class="label">내 크레딧 💎</div>
      <div class="big">…</div>
    </div>
    <div id="todayNote"></div>
    <div id="plan">
__CARDS__
    </div>
    <div class="rules">
      <h2>크레딧은 이렇게 모여요</h2>
      <ul>
        <li>처음 보는 시험은 80% 기준(내림)으로 통과하면 5 크레딧을 받아요. 다 맞히면 +3, 하나만 틀리면 +2 보너스예요.</li>
        <li>오늘의 복습은 90% 기준(내림)으로 통과하면 5 크레딧을 받아요. 다 맞히면 +3, 하나만 틀리면 +2 보너스예요. 중심 회차에 다른 회차 단어가 조금 섞여요.</li>
        <li>이미 본 다른 시험을 다시 보면 연습이에요(보상 없음). 하루에 크레딧을 받는 시험은 두 개까지예요.</li>
        <li>5 크레딧은 500원 또는 게임 10분이에요. 쓰는 것은 아빠가 도와줘요.</li>
        <li>받은 크레딧을 300개씩 모으면 💎 보석 상자를 열어요. 상자 선물은 크레딧을 쓰지 않아요. 열리면 아빠한테 보여 주세요.</li>
      </ul>
    </div>
    <a class="home" href="../credits.html?name=__NAME__">💎 내 크레딧 자세히 보기</a><br>
    <a class="home" href="../index.html">← 처음 화면</a>
    <footer>아이콘: Twemoji (CC-BY 4.0)</footer>
  </div>
  <script src="../boxes-config.js"></script>
  <script src="../gem.js"></script>
  <script>
  const NAME = "__NAME__";
  const ROUNDS = __ROUNDS_JSON__;
__CREDIT_JS__
  function esc(s) {
    return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  }
  function quizHref(r) { return "../quizzes/" + r.slug + ".html?name=" + encodeURIComponent(NAME); }
  function roundCard(r, state) {
    let badge = "";
    let cls = "card";
    if (state === "review") {
      cls += " featured";
      badge = '<span class="badge reward">복습 대상 · 시험에서 크레딧 받아요</span>';
    } else if (state === "new") {
      badge = '<span class="badge reward">처음 보는 시험 · 크레딧 받아요</span>';
    } else if (state === "done") {
      badge = '<span class="badge done">오늘 완료</span>';
    } else if (state === "capped") {
      badge = '<span class="badge none">오늘 크레딧 한도 도달</span>';
    } else {
      badge = '<span class="badge none">이 회차 시험은 보상 없음</span>';
    }
    const studyHref = r.slug + "/study.html";
    return '<div class="' + cls + '">'
      + '<div class="label">' + esc(r.label) + badge + '</div>'
      + '<h2>' + esc(r.topic || r.label) + '</h2>'
      + '<div class="meta">' + r.count + '문제</div>'
      + '<div class="actions">'
      + '<a class="go practice" href="../quizzes/' + r.slug + '-practice.html">연습하기</a>'
      + '<a class="go test" href="' + quizHref(r) + '">시험보기</a>'
      + '<a class="go study" href="' + studyHref + '">✨ 외우기</a>'
      + "</div></div>";
  }
  function reviewCard(rev, done, capped) {
    if (!rev) {
      return '<div class="card disabled"><div class="label">오늘의 복습</div><h2>오늘은 복습할 시험이 없어요</h2>'
        + '<div class="meta">이전에 본 시험이 있으면, 내일부터 오늘의 복습이 열려요.</div></div>';
    }
    const href = "review.html";
    const others = ROUNDS.length > 1;
    const base = others
      ? esc(rev.label) + "을 중심으로 다른 회차 단어도 조금 섞여요. 한→영 쓰기 + 영→한 고르기"
      : esc(rev.label) + " 단어를 다시 봐요. 한→영 쓰기 + 영→한 고르기";
    const meta = done
      ? base + " · 오늘은 이미 했어요. 연습이라 크레딧은 없어요"
      : (capped
        ? base + " · 오늘은 크레딧 한도라 연습이에요. 연습이라 크레딧은 없어요"
        : base + " · 90% 기준(내림)이면 크레딧");
    if (done) {
      return '<a class="card" href="' + href + '"><div class="label">오늘의 복습<span class="badge done">오늘 완료</span></div>'
        + '<h2>오늘의 복습</h2><div class="sub-round">중심 회차: ' + esc(rev.label) + '</div><div class="meta">' + meta + '</div><span class="go grey">연습하기</span></a>';
    }
    if (capped) {
      return '<a class="card" href="' + href + '"><div class="label">오늘의 복습<span class="badge none">오늘은 한도예요 · 연습</span></div>'
        + '<h2>오늘의 복습</h2><div class="sub-round">중심 회차: ' + esc(rev.label) + '</div><div class="meta">' + meta + '</div><span class="go grey">연습하기</span></a>';
    }
    return '<a class="card featured" href="' + href + '"><div class="label">오늘의 복습<span class="badge reward">크레딧 받아요</span></div>'
      + '<h2>오늘의 복습</h2><div class="sub-round">중심 회차: ' + esc(rev.label) + '</div><div class="meta">' + meta + '</div><span class="go gold">복습 시작</span></a>';
  }
  let pendingTimer = null;
  function renderPendingLines(entries) {
    const credit = document.getElementById("creditBox");
    if (!credit || typeof creditPendingForName !== "function") return 0;
    let el = document.getElementById("pendingCredits");
    if (!el) {
      el = document.createElement("div");
      el.id = "pendingCredits";
      el.className = "pending-lines";
      const more = credit.querySelector("a");
      if (more) credit.insertBefore(el, more);
      else credit.appendChild(el);
    }
    const list = creditPendingForName(NAME, entries || []);
    if (!list.length) {
      el.classList.remove("show");
      el.replaceChildren();
      return 0;
    }
    el.classList.add("show");
    el.replaceChildren();
    list.forEach((p) => {
      const row = document.createElement("div");
      row.className = "pending-line";
      row.textContent = creditPendingListText(p);
      el.appendChild(row);
    });
    return list.length;
  }
  function schedulePendingPoll(count) {
    if (count > 0 && !pendingTimer) {
      pendingTimer = setInterval(() => { load(); }, 60000);
    }
    if (count <= 0 && pendingTimer) {
      clearInterval(pendingTimer);
      pendingTimer = null;
    }
  }
  async function load() {
    const credit = document.getElementById("creditBox");
    let data;
    try {
      const res = await fetch("../data/ledger.json?t=" + Date.now(), { cache: "no-store" });
      if (!res.ok) throw new Error("HTTP " + res.status);
      data = await res.json();
    } catch (err) {
      credit.innerHTML = '<div class="label">내 크레딧</div><div class="eq">크레딧 기록은 비공개예요. 시험은 바로 시작할 수 있어요.</div>';
      renderPendingLines([]);
      return;
    }
    const bal = (data.children && data.children[NAME] && data.children[NAME].balance) || 0;
    const earned = (typeof gemLifetimeEarned === "function")
      ? gemLifetimeEarned(data.entries || [], NAME)
      : 0;
    credit.innerHTML = '<div class="label">내 크레딧 💎</div><div class="gem-slot"></div>';
    const given = (typeof gemGivenBoxes === "function")
      ? gemGivenBoxes(data.entries || [], NAME)
      : [];
    if (typeof gemMountBalance === "function") {
      gemMountBalance(credit.querySelector(".gem-slot"), {
        name: NAME, balance: bal, earned: earned, given: given, showName: false, showBadges: true, size: "lg"
      });
    }
    const more = document.createElement("a");
    more.href = "../credits.html?name=" + encodeURIComponent(NAME);
    more.textContent = "자세히 보기";
    credit.appendChild(more);
    if (typeof gemRevealMilestones === "function") gemRevealMilestones(NAME, earned);
    schedulePendingPoll(renderPendingLines(data.entries || []));

    const today = creditTodaySeoul();
    const entries = data.entries || [];
    const mine = entries.filter((e) => e.name === NAME && e.type === "earn");
    const labels = ROUNDS.map((r) => r.label);
    const takenToday = {};
    const everTaken = {};
    let rewardedToday = 0;
    let reviewToday = false;
    // Rounds marked "studied" (already studied before they were added) are past rounds:
    // practice, not a new rewarded test. They never lock a round today or use a reward slot.
    entries.forEach((e) => {
      if (e.name === NAME && e.type === "studied" && e.round && (e.date || "") <= today) everTaken[e.round] = true;
    });
    mine.forEach((e) => {
      if (typeof creditIsTodayReview === "function" && creditIsTodayReview(e.round)) {
        if (e.date === today) reviewToday = true;
        return;
      }
      if (typeof creditIsMix === "function" && creditIsMix(e.round)) return;
      everTaken[e.round] = true;
      if (e.date === today) takenToday[e.round] = true;
      if (e.date === today && Number(e.credits || 0) > 0) rewardedToday += 1;
    });
    if (reviewToday && mine.some((e) => e.date === today && Number(e.credits || 0) > 0 && (typeof creditIsTodayReview === "function") && creditIsTodayReview(e.round))) {
      rewardedToday += 1;
    }
    const assigned = creditAssignedReview(entries, NAME, today, labels);

    if (rewardedToday >= 2) {
      document.getElementById("todayNote").innerHTML = '<div class="today-note">오늘 크레딧 받는 시험을 두 개 다 했어요! 더 풀어도 연습이에요.</div>';
    }

    let html = "";
    html += '<h3 class="section">오늘의 복습</h3><div class="list">';
    const rev = ROUNDS.find((r) => r.label === assigned);
    html += reviewCard(rev, reviewToday, !reviewToday && rewardedToday >= 2);
    html += "</div>";
    // other rounds
    const others = ROUNDS.filter((r) => !rev || r.label !== rev.label);
    if (others.length) {
      html += '<h3 class="section">다른 시험</h3><div class="list">';
      others.forEach((r) => {
        let state = "practice";
        if (takenToday[r.label]) state = "done";
        else if (!everTaken[r.label]) state = (rewardedToday >= 2) ? "capped" : "new";
        html += roundCard(r, state);
      });
      html += "</div>";
    }
    document.getElementById("plan").innerHTML = html;
  }
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") load();
  });
  window.addEventListener("pageshow", () => { load(); });
  load();
  </script>
</body>
</html>
'''


STUDY_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="robots" content="noindex,nofollow">
  <meta name="color-scheme" content="light">
  <title>__TITLE__ 외우기</title>
  <style>
    :root {
      --navy: #1E3A5F;
      --navy-deep: #14283F;
      --gold: #C99438;
      --gold-soft: #E8C882;
      --paper: #FFFEFB;
      --page: #E8EEF4;
      --ink: #1A2332;
      --muted: #5B6775;
      --line: #D5DEE8;
      --ok: #14643C;
      --ok-bg: #E7F6EE;
      --warn: #9A5B12;
      --warn-bg: #FFF3DC;
      --safe: max(16px, env(safe-area-inset-bottom));
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; }
    body {
      font-family: "Apple SD Gothic Neo", "Noto Sans KR", "Noto Sans CJK KR", sans-serif;
      background: var(--page);
      color: var(--ink);
      min-height: 100vh;
      min-height: 100dvh;
    }
    header.app {
      background: var(--navy);
      color: #fff;
      padding: 16px 18px 18px;
      padding-top: max(16px, env(safe-area-inset-top));
    }
    header .kicker { opacity: .8; font-weight: 700; font-size: .85rem; }
    header h1 { margin: 4px 0 0; font-size: 1.45rem; letter-spacing: -.02em; }
    header .sub { margin-top: 6px; opacity: .9; font-weight: 600; font-size: .95rem; word-break: keep-all; }
    .wrap { max-width: 520px; margin: 0 auto; padding: 14px 16px calc(var(--safe) + 12px); }
    .toolbar {
      display: flex; flex-wrap: wrap; gap: 8px; align-items: center;
      margin-bottom: 12px;
    }
    .seg {
      display: flex; background: #fff; border: 1px solid var(--line);
      border-radius: 999px; overflow: hidden; flex: 1 1 auto;
    }
    .seg button {
      flex: 1; border: 0; background: transparent; font: inherit;
      font-weight: 800; padding: 10px 12px; color: var(--muted); cursor: pointer;
    }
    .seg button.on { background: var(--navy); color: #fff; }
    .btn-reset {
      border: 0; background: #fff; color: var(--navy); font: inherit;
      font-weight: 800; padding: 10px 12px; border-radius: 999px;
      border: 1px solid var(--line); cursor: pointer;
    }
    .progress {
      background: #fff; border: 1px solid var(--line); border-radius: 14px;
      padding: 10px 14px; margin-bottom: 12px; font-weight: 700;
    }
    .progress .bar { height: 10px; background: #E4EAF1; border-radius: 999px; overflow: hidden; margin-top: 8px; }
    .progress .bar > i { display: block; height: 100%; width: 0; background: linear-gradient(90deg, #7AD7F0, #C99438); border-radius: 999px; transition: width .3s ease; }
    .pass-note { margin-top: 6px; color: var(--warn); font-size: .9rem; }
    .star { color: #C99438; font-weight: 800; }
    .flip-wrap { perspective: 1400px; margin: 8px 0 14px; }
    .flip {
      position: relative;
      min-height: min(58vh, 460px);
      transform-style: preserve-3d;
      transition: transform .45s ease;
      cursor: pointer;
    }
    .flip.is-back { transform: rotateY(180deg); }
    .face {
      position: absolute; inset: 0;
      -webkit-backface-visibility: hidden;
      backface-visibility: hidden;
      border-radius: 24px;
      background: var(--paper);
      border: 2px solid var(--line);
      display: flex; flex-direction: column;
      align-items: center; justify-content: center;
      padding: 22px 18px 20px;
      box-shadow: 0 14px 36px rgba(20,40,68,.12);
      text-align: center;
    }
    .face.back { transform: rotateY(180deg); background: var(--navy); color: #fff; border-color: var(--navy-deep); }
    .flag {
      position: absolute; top: 12px; left: 12px;
      background: var(--warn-bg); color: var(--warn);
      font-weight: 800; font-size: .85rem;
      padding: 4px 10px; border-radius: 999px;
    }
    .face.back .flag { background: rgba(255,255,255,.16); color: #FFE7A8; }
    .pic {
      width: min(42vw, 160px); height: min(42vw, 160px);
      object-fit: contain; margin-bottom: 14px;
    }
    .ko { font-size: clamp(1.5rem, 7vw, 2.15rem); font-weight: 800; word-break: keep-all; line-height: 1.3; }
    .en { font-size: clamp(2.1rem, 9vw, 3.2rem); font-weight: 800; letter-spacing: -.03em; word-break: break-word; line-height: 1.2; }
    .hint { margin-top: 14px; color: var(--muted); font-weight: 700; font-size: .95rem; }
    .face.back .hint { color: rgba(255,255,255,.8); }
    .speak {
      margin-top: 16px; border: 0; border-radius: 999px;
      background: #fff; color: var(--navy); font: inherit; font-weight: 800;
      padding: 10px 18px; cursor: pointer;
    }
    .face.front .speak { background: #EEF3F9; }
    .rate {
      display: grid; grid-template-columns: 1fr 1fr; gap: 10px;
      position: sticky; bottom: 0;
      padding-bottom: 4px;
      padding-bottom: var(--safe);
    }
    .rate button {
      font: inherit; font-weight: 800; font-size: 1.15rem;
      border: 0; border-radius: 16px; padding: 16px 10px;
      cursor: pointer; min-height: 58px; word-break: keep-all;
    }
    .rate .yes { background: #14643C; color: #fff; }
    .rate .no { background: #fff; color: var(--navy-deep); border: 2px solid var(--line); }
    .done {
      background: var(--paper); border-radius: 24px; padding: 32px 20px;
      text-align: center; box-shadow: 0 14px 36px rgba(20,40,68,.12);
    }
    .done h2 { margin: 0 0 8px; color: var(--navy); font-size: 1.7rem; word-break: keep-all; }
    .done p { font-weight: 700; color: var(--muted); }
    .done .go {
      display: inline-block; margin-top: 18px; background: var(--gold);
      color: #fff; font-weight: 800; text-decoration: none;
      padding: 14px 22px; border-radius: 14px; font-size: 1.1rem;
    }
    .list-tools { display: flex; justify-content: space-between; align-items: center; margin: 4px 0 10px; font-weight: 700; }
    .list-tools label { display: flex; gap: 8px; align-items: center; }
    table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 16px; overflow: hidden; }
    th, td { text-align: left; padding: 10px 8px; border-bottom: 1px solid var(--line); vertical-align: middle; }
    th { color: var(--muted); font-size: .85rem; }
    td.enw { font-weight: 800; color: var(--navy); font-size: 1.05rem; }
    td.kow { font-weight: 700; word-break: keep-all; }
    td img { width: 36px; height: 36px; object-fit: contain; display: block; }
    tr.review { background: #FFF8E8; }
    .hide-en td.enw { color: transparent; text-shadow: 0 0 10px rgba(30,58,95,.45); user-select: none; }
    .nav { margin-top: 22px; }
    .nav a { color: var(--navy); font-weight: 800; text-decoration: none; display: inline-block; margin-right: 14px; }
    footer { text-align: center; color: var(--muted); font-size: .8rem; margin-top: 24px; }
    .hidden { display: none !important; }
  </style>
</head>
<body>
  <header class="app">
    <div class="kicker">외우기</div>
    <h1 id="title">__TITLE__</h1>
    <p class="sub">한글과 그림을 보고, 카드를 눌러 영어를 확인해요.</p>
  </header>
  <div class="wrap">
    <div class="toolbar">
      <div class="seg" role="tablist">
        <button type="button" id="tabCard" class="on">카드</button>
        <button type="button" id="tabList">목록</button>
      </div>
      <button type="button" class="btn-reset" id="btnReset">처음부터</button>
    </div>
    <div id="screen-card">
      <div class="progress" id="progressBox"></div>
      <div id="cardStage"></div>
    </div>
    <div id="screen-list" class="hidden">
      <div class="list-tools">
        <label><input type="checkbox" id="hideEn"> 영어 가리기</label>
        <span id="listCount"></span>
      </div>
      <table>
        <thead>
          <tr><th></th><th>뜻</th><th>영어</th></tr>
        </thead>
        <tbody id="listBody"></tbody>
      </table>
    </div>
    <div class="nav">
      <a href="__HOME__">← __KID__의 시험</a>
      <a href="__PRACTICE__">연습하기</a>
      <a href="__QUIZ__">시험보기</a>
    </div>
    <footer>아이콘: Twemoji (CC-BY 4.0)</footer>
  </div>
  <script>
  const DATA = __DATA__;

  function bareWord(value) {
    return String(value || "").replace(/\s*\(선택\)\s*$/, "").trim();
  }

  function orderStudyWords(words, wrongList) {
    const byEng = {};
    (words || []).forEach((w) => { byEng[bareWord(w.english).toLowerCase()] = w; });
    const used = {};
    const first = [];
    (wrongList || []).forEach((raw) => {
      const key = bareWord(raw).toLowerCase();
      if (!key || used[key] || !byEng[key]) return;
      used[key] = true;
      first.push(byEng[key]);
    });
    const rest = (words || []).filter((w) => !used[bareWord(w.english).toLowerCase()]);
    return first.concat(rest);
  }

  function storageKey() {
    return "vocab-quiz-study:v1:" + DATA.kid + ":" + DATA.slug;
  }

  function loadProgress() {
    try {
      const raw = localStorage.getItem(storageKey());
      const data = raw ? JSON.parse(raw) : null;
      return data && typeof data === "object" ? data : null;
    } catch (err) {
      return null;
    }
  }

  function saveProgress(state) {
    try {
      localStorage.setItem(storageKey(), JSON.stringify({
        known: state.known.slice(),
        leftover: state.leftover.slice(),
        pass: state.pass,
        done: !!state.done
      }));
    } catch (err) {}
  }

  function clearProgress() {
    try { localStorage.removeItem(storageKey()); } catch (err) {}
  }

  function canSpeak() {
    return typeof window.speechSynthesis !== "undefined" && typeof window.SpeechSynthesisUtterance !== "undefined";
  }

  function speak(word) {
    if (!canSpeak() || !word) return;
    try {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(word);
      u.lang = "en-US";
      u.rate = 0.85;
      window.speechSynthesis.speak(u);
    } catch (err) {}
  }

  function uniqueWrongs(entries) {
    const out = [];
    const seen = {};
    const rows = (entries || []).slice().reverse();
    rows.forEach((e) => {
      if (e.name !== DATA.kid || e.type !== "earn") return;
      if ((e.round || "") !== DATA.round) return;
      (e.wrong_words || []).forEach((w) => {
        const b = bareWord(w);
        const key = b.toLowerCase();
        if (!b || seen[key]) return;
        seen[key] = true;
        out.push(b);
      });
    });
    return out;
  }

  const state = {
    words: [],
    review: {},
    queue: [],
    leftover: [],
    known: [],
    pass: 1,
    flipped: false,
    done: false,
    list: false
  };

  function knownSet() {
    const s = {};
    state.known.forEach((w) => { s[w] = true; });
    return s;
  }

  function current() {
    return state.queue[0] || null;
  }

  function renderProgress() {
    const total = state.words.length;
    const ok = state.known.length;
    const left = state.done ? 0 : (state.queue.length + state.leftover.length);
    const pct = total ? Math.round((ok / total) * 100) : 0;
    const passNote = state.pass > 1 && !state.done
      ? '<div class="pass-note">아직 모르는 단어만 다시 보고 있어요 (' + state.pass + '번째)</div>'
      : "";
    document.getElementById("progressBox").innerHTML =
      '알아요 ' + ok + ' / ' + total + '  ·  남은 단어 ' + left +
      '<div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct + '"><i style="width:' + pct + '%"></i></div>' +
      passNote;
  }

  function speakBtn(word) {
    if (!canSpeak()) return "";
    return '<button type="button" class="speak" data-speak="' + escapeAttr(word) + '">소리 듣기</button>';
  }

  function escapeAttr(s) {
    return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  }

  function star(w) {
    return state.review[bareWord(w.english).toLowerCase()]
      ? '<div class="flag">⭐ 다시 보기</div>' : "";
  }

  function renderCard() {
    const stage = document.getElementById("cardStage");
    renderProgress();
    if (state.done) {
      stage.innerHTML =
        '<div class="done">' +
        "<h2>정말 잘했어요!</h2>" +
        "<p>이 회차 단어를 모두 외웠어요. 이제 시험을 해 볼까요?</p>" +
        '<a class="go" href="' + DATA.quiz + '">이 시험 보러 가기</a>' +
        "</div>";
      return;
    }
    const w = current();
    if (!w) {
      stage.innerHTML = "";
      return;
    }
    const icon = w.icon
      ? '<img class="pic" src="' + escapeAttr(w.icon) + '" alt="">'
      : "";
    stage.innerHTML =
      '<div class="flip-wrap"><div class="flip" id="flip" role="button" tabindex="0" aria-label="카드 뒤집기">' +
      '<div class="face front">' + star(w) + icon +
      '<div class="ko">' + escapeAttr(w.korean) + "</div>" +
      '<div class="hint">카드를 눌러 영어를 보세요</div></div>' +
      '<div class="face back">' + star(w) +
      '<div class="en">' + escapeAttr(w.english) + "</div>" +
      '<div class="hint">' + escapeAttr(w.korean) + "</div>" +
      speakBtn(w.english) + "</div></div></div>" +
      '<div class="rate">' +
      '<button type="button" class="yes" id="btnYes">알아요</button>' +
      '<button type="button" class="no" id="btnNo">아직 몰라요</button>' +
      "</div>";
    const flip = document.getElementById("flip");
    const setFlip = (on) => {
      state.flipped = !!on;
      flip.classList.toggle("is-back", state.flipped);
    };
    setFlip(false);
    const toggle = () => setFlip(!state.flipped);
    flip.addEventListener("click", (ev) => {
      if (ev.target.closest("[data-speak]")) return;
      toggle();
    });
    flip.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); toggle(); }
    });
    stage.querySelectorAll("[data-speak]").forEach((btn) => {
      btn.addEventListener("click", (ev) => {
        ev.stopPropagation();
        speak(btn.getAttribute("data-speak"));
      });
    });
    document.getElementById("btnYes").addEventListener("click", () => rate(true));
    document.getElementById("btnNo").addEventListener("click", () => rate(false));
  }

  function rate(knows) {
    const w = current();
    if (!w) return;
    const eng = bareWord(w.english);
    state.queue.shift();
    if (knows) {
      if (state.known.indexOf(eng) === -1) state.known.push(eng);
    } else {
      state.leftover.push(eng);
    }
    if (!state.queue.length) {
      if (state.leftover.length) {
        state.pass += 1;
        state.queue = wordsByNames(state.leftover);
        state.leftover = [];
      } else {
        state.done = true;
      }
    }
    saveProgress(state);
    renderCard();
  }

  function wordsByNames(names) {
    const map = {};
    state.words.forEach((w) => { map[bareWord(w.english)] = w; });
    return names.map((n) => map[bareWord(n)]).filter(Boolean);
  }

  function renderList() {
    const hide = document.getElementById("hideEn").checked;
    document.getElementById("listCount").textContent = state.words.length + "개";
    document.getElementById("listBody").innerHTML = state.words.map((w) => {
      const review = state.review[bareWord(w.english).toLowerCase()];
      const icon = w.icon ? '<img src="' + escapeAttr(w.icon) + '" alt="">' : "";
      const starCell = review ? "⭐ " : "";
      return '<tr class="' + (review ? "review" : "") + '">' +
        "<td>" + icon + "</td>" +
        '<td class="kow">' + starCell + escapeAttr(w.korean) + "</td>" +
        '<td class="enw">' + escapeAttr(w.english) + "</td></tr>";
    }).join("");
    document.getElementById("screen-list").classList.toggle("hide-en", hide);
  }

  function showMode(list) {
    state.list = !!list;
    document.getElementById("tabCard").classList.toggle("on", !list);
    document.getElementById("tabList").classList.toggle("on", list);
    document.getElementById("screen-card").classList.toggle("hidden", list);
    document.getElementById("screen-list").classList.toggle("hidden", !list);
    if (list) renderList();
    else renderCard();
  }

  function startFresh(wrongList) {
    state.words = orderStudyWords(DATA.words, wrongList || []);
    state.review = {};
    (wrongList || []).forEach((w) => {
      const k = bareWord(w).toLowerCase();
      if (k) state.review[k] = true;
    });
    const saved = loadProgress();
    const all = state.words.map((w) => bareWord(w.english));
    const valid = saved && Array.isArray(saved.known);
    if (valid && !saved.done) {
      const known = (saved.known || []).filter((n) => all.indexOf(bareWord(n)) !== -1);
      const leftover = (saved.leftover || []).filter((n) => all.indexOf(bareWord(n)) !== -1 && known.indexOf(bareWord(n)) === -1);
      const remaining = all.filter((n) => known.indexOf(n) === -1 && leftover.indexOf(n) === -1);
      // Prefer leftover (current pass misses) then not-yet-seen remaining, in study order
      const ordered = orderStudyWords(state.words, leftover.concat(remaining))
        .map((w) => bareWord(w.english))
        .filter((n) => known.indexOf(n) === -1);
      state.known = known;
      state.leftover = [];
      state.queue = wordsByNames(ordered);
      state.pass = Math.max(1, Number(saved.pass) || 1);
      state.done = !state.queue.length;
    } else if (valid && saved.done && (saved.known || []).length >= all.length) {
      state.known = all.slice();
      state.queue = [];
      state.leftover = [];
      state.pass = Math.max(1, Number(saved.pass) || 1);
      state.done = true;
    } else {
      state.known = [];
      state.leftover = [];
      state.queue = state.words.slice();
      state.pass = 1;
      state.done = false;
    }
    state.flipped = false;
    saveProgress(state);
  }

  async function loadWrongs() {
    try {
      const res = await fetch(DATA.ledger, { cache: "no-store" });
      if (!res.ok) return [];
      const data = await res.json();
      return uniqueWrongs(data.entries || []);
    } catch (err) {
      return [];
    }
  }

  document.getElementById("tabCard").addEventListener("click", () => showMode(false));
  document.getElementById("tabList").addEventListener("click", () => showMode(true));
  document.getElementById("hideEn").addEventListener("change", renderList);
  document.getElementById("btnReset").addEventListener("click", () => {
    if (!confirm("처음부터 다시 외울까요?")) return;
    clearProgress();
    const wrongs = Object.keys(state.review);
    startFresh(wrongs);
    showMode(state.list);
  });

  (async function init() {
    const wrongs = await loadWrongs();
    startFresh(wrongs);
    showMode(false);
  })();
  </script>
</body>
</html>
'''


QUIZ_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex,nofollow">
  <meta name="color-scheme" content="light">
  <title>__HEADING__</title>
  <style>
    :root {
      --navy: #1E3A5F;
      --navy-deep: #14283F;
      --gold: #C99438;
      --gold-soft: #E8C882;
      --paper: #FFFEFB;
      --ink: #1A2332;
      --muted: #5B6775;
      --line: #D0D7E2;
      --card: #F3F6FA;
      --ok: #14643C;
      --ok-bg: #E7F6EE;
      --bad: #B42318;
      --bad-bg: #FDECEC;
      --white: #FFFFFF;
      --shadow: 0 8px 28px rgba(20, 40, 68, 0.10);
      --radius: 16px;
    }
    * { box-sizing: border-box; }
    html, body { margin: 0; padding: 0; }
    body {
      font-family: "Apple SD Gothic Neo", "Apple SD 고딕 Neo", "Noto Sans KR",
        "Noto Sans CJK KR", "Malgun Gothic", "맑은 고딕", "Nanum Gothic",
        "Gothic A1", system-ui, -apple-system, sans-serif;
      background: #E8EEF4;
      color: var(--ink);
      line-height: 1.45;
      min-height: 100vh;
    }
    .wrap { max-width: 720px; margin: 0 auto; padding: 0 16px 48px; }
    header.app {
      background: var(--navy);
      color: var(--white);
      padding: 18px 20px 16px;
      border-bottom: 5px solid var(--gold);
    }
    header.app .kicker {
      font-size: 0.85rem;
      letter-spacing: 0.04em;
      color: var(--gold-soft);
      font-weight: 600;
    }
    header.app h1 {
      margin: 4px 0 0;
      font-size: 1.7rem;
      font-weight: 800;
      letter-spacing: -0.02em;
    }
    header.app .sub { margin-top: 4px; color: #D6DEE8; font-size: 0.95rem; }
    .screen { display: none; }
    .screen.active { display: block; }
    .card {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: var(--radius);
      box-shadow: var(--shadow);
      padding: 28px 22px;
      margin-top: 22px;
    }
    .start-card { text-align: center; padding: 36px 22px 28px; }
    .start-card .hero {
      font-size: 1.15rem;
      color: var(--muted);
      margin: 0 0 22px;
    }
    label.field {
      display: block;
      text-align: left;
      font-weight: 600;
      margin: 0 auto 8px;
      max-width: 420px;
      color: var(--navy);
    }
    label.field span.hint {
      font-weight: 500;
      color: var(--muted);
      font-size: 0.9rem;
    }
    input[type="text"], input[type="search"], select {
      width: 100%;
      max-width: 420px;
      font-size: 1.15rem;
      padding: 12px 14px;
      border: 2px solid var(--line);
      border-radius: 12px;
      background: var(--white);
      color: var(--ink);
      outline: none;
      font-family: inherit;
    }
    input[type="text"]:focus, select:focus {
      border-color: var(--navy);
      box-shadow: 0 0 0 3px rgba(30, 58, 95, 0.15);
    }
    .btn {
      appearance: none;
      border: 0;
      border-radius: 12px;
      font-family: inherit;
      font-weight: 700;
      font-size: 1.1rem;
      padding: 14px 22px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      min-height: 52px;
      transition: transform 0.05s ease, background 0.15s ease;
    }
    .btn:active { transform: translateY(1px); }
    .btn[disabled] { opacity: 0.55; cursor: not-allowed; }
    .btn-primary { background: var(--navy); color: var(--white); width: 100%; max-width: 420px; }
    .btn-primary:hover { background: var(--navy-deep); }
    .btn-gold { background: var(--gold); color: var(--navy-deep); width: 100%; max-width: 420px; }
    .btn-ghost {
      background: var(--white);
      color: var(--navy);
      border: 2px solid var(--navy);
      width: 100%;
      max-width: 420px;
    }
    .btn-row { display: grid; gap: 10px; margin-top: 18px; justify-items: center; }
    .after-grade { margin: 8px 0 16px; }
    .home {
      display: inline-block;
      margin: 14px 0 0;
      color: var(--navy);
      font-weight: 700;
      text-decoration: none;
    }
    .home + .home { margin-left: 16px; }
    .preset-name {
      font-weight: 700;
      color: var(--navy);
      font-size: 1.15rem;
      margin: 4px 0 8px;
    }
    .quiz-meta {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 12px;
      margin: 16px 0 8px;
      color: var(--muted);
      font-size: 0.95rem;
    }
    .quiz-meta strong { color: var(--navy); }
    .help {
      background: var(--card);
      border-radius: 12px;
      padding: 10px 14px;
      color: var(--navy);
      font-weight: 600;
      margin-bottom: 12px;
    }
    .q {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 14px 14px 12px;
      margin: 0 0 10px;
    }
    .q:nth-child(odd) { background: #F7F9FC; }
    .q.ok { background: var(--ok-bg); border-color: #B7E0C6; }
    .q.bad { background: var(--bad-bg); border-color: #F3C0BC; }
    .q-top { display: flex; align-items: flex-start; gap: 10px; margin-bottom: 8px; }
    .q-num {
      flex: 0 0 auto;
      width: 32px; height: 32px;
      border-radius: 50%;
      background: var(--navy);
      color: var(--white);
      font-weight: 700;
      font-size: 0.85rem;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-top: 2px;
    }
    .q.ok .q-num { background: var(--ok); }
    .q.bad .q-num { background: var(--bad); }
    .q-ko {
      font-size: 1.2rem;
      font-weight: 600;
      line-height: 1.35;
      padding-top: 4px;
      flex: 1;
      word-break: keep-all;
      overflow-wrap: break-word;
    }
    .q input.answer {
      max-width: none;
      width: 100%;
      font-size: 1.2rem;
      padding: 11px 12px;
    }
    .q input.answer[readonly] { background: #F3F5F7; }
    .q-en {
      font-size: 1.35rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--navy);
      padding-top: 4px;
      flex: 1;
    }
    .q-tag {
      display: inline-block;
      margin: 0 0 8px;
      padding: 2px 8px;
      border-radius: 999px;
      background: #EEF3F9;
      color: var(--navy);
      font-size: 0.75rem;
      font-weight: 700;
    }
    .q-choices { display: grid; gap: 8px; }
    .q-choice {
      display: block;
      width: 100%;
      text-align: left;
      padding: 11px 12px;
      border: 2px solid var(--line);
      border-radius: 12px;
      background: #fff;
      color: var(--ink);
      font-size: 1.05rem;
      font-weight: 600;
      font-family: inherit;
      cursor: pointer;
      word-break: keep-all;
    }
    .q-choice.selected { border-color: var(--navy); background: #EEF3F9; }
    .q-choice[disabled] { cursor: default; }
    .q.ok .q-choice.selected { border-color: var(--ok); background: var(--ok-bg); }
    .q.bad .q-choice.selected { border-color: var(--bad); background: #fff; }
    .q.bad .q-choice.correct { border-color: var(--ok); background: var(--ok-bg); }
    .verdict { margin-top: 8px; font-size: 1rem; font-weight: 600; display: none; }
    .q.ok .verdict, .q.bad .verdict { display: block; }
    .q.ok .verdict { color: var(--ok); }
    .q.bad .verdict { color: var(--bad); }
    .verdict .ans { font-weight: 800; }
    .sticky-actions {
      position: sticky;
      bottom: 0;
      background: linear-gradient(180deg, rgba(232,238,244,0) 0%, #E8EEF4 18%, #E8EEF4 100%);
      padding: 16px 0 calc(16px + env(safe-area-inset-bottom));
      margin-top: 8px;
    }
    #questionList { padding-bottom: 8px; }
    #screen-quiz { padding-bottom: 180px; }
    .score-banner {
      display: none;
      margin: 16px 0 12px;
      padding: 16px 18px;
      border-radius: 14px;
      background: var(--navy);
      color: var(--white);
      text-align: center;
    }
    .score-banner.show { display: block; }
    .score-banner .big {
      font-size: 2rem;
      font-weight: 800;
      letter-spacing: -0.03em;
    }
    .score-banner p { margin: 4px 0 0; color: #D6DEE8; }
    .celebrate { display: none; text-align: center; padding: 10px 8px 4px; }
    .celebrate.show { display: block; }
    .celebrate .emoji { font-size: 3rem; line-height: 1; }
    .celebrate h2 { margin: 8px 0 4px; color: var(--navy); font-size: 1.55rem; }
    .celebrate p { margin: 0; color: var(--muted); }
    .mail-status {
      display: none;
      margin: 10px 0 0;
      padding: 12px 14px;
      border-radius: 12px;
      font-weight: 700;
      text-align: center;
    }
    .mail-status.show { display: block; }
    .mail-status.ok { background: var(--ok-bg); color: var(--ok); }
    .mail-status.bad { background: var(--bad-bg); color: var(--bad); }
    .mail-status.wait { background: var(--card); color: var(--navy); }
    .credit-pending {
      display: none;
      margin: 10px 0 0;
      padding: 12px 14px;
      border-radius: 12px;
      background: #FFF8E8;
      color: var(--navy);
      font-weight: 700;
      text-align: center;
    }
    .credit-pending.show { display: block; }
    .summary-list { margin: 0; padding: 0; list-style: none; }
    .summary-list li {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 12px;
      padding: 10px 0;
      border-bottom: 1px solid var(--line);
      font-size: 1.05rem;
    }
    .summary-list li.block { flex-direction: column; gap: 8px; }
    .summary-list .k { color: var(--muted); }
    .summary-list .v { font-weight: 700; color: var(--navy); text-align: right; }
    .wrong-chips { display: flex; flex-wrap: wrap; gap: 6px; justify-content: flex-start; }
    .chip {
      background: var(--bad-bg);
      color: var(--bad);
      border-radius: 999px;
      padding: 3px 10px;
      font-weight: 700;
      font-size: 0.95rem;
    }
    .toast {
      position: fixed;
      left: 50%;
      bottom: 24px;
      transform: translateX(-50%) translateY(16px);
      background: var(--navy-deep);
      color: var(--white);
      padding: 10px 16px;
      border-radius: 999px;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s, transform 0.2s;
      z-index: 20;
      font-weight: 600;
    }
    .toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
    footer.note { text-align: center; color: var(--muted); font-size: 0.8rem; margin-top: 20px; }
    @media (min-width: 640px) {
      header.app { padding: 22px 28px 18px; }
      header.app h1 { font-size: 2rem; }
      .q-ko { font-size: 1.28rem; }
    }
  </style>
</head>
<body>
  <header class="app">
    <div class="kicker" id="kicker">DAY</div>
    <h1 id="heading">영어 단어 시험</h1>
    <div class="sub" id="headerSub">영어 단어 시험</div>
  </header>

  <div class="wrap">
    <section id="screen-start" class="screen active">
      <div class="card start-card">
        <p class="hero">한글 뜻을 보고 영어 단어를 써 보세요.<br>순서는 매번 섞여요.</p>
        <div id="nameBlock"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btnStart">시작하기</button>
        </div>
        <p style="margin:16px 0 0;color:var(--muted);font-size:0.95rem;" id="startCount"></p>
        <a class="home" data-credits-link href="../credits.html">내 크레딧 보기</a>
        <a class="home" data-kid-home href="../index.html">← 시험 목록</a>
      </div>
    </section>

    <section id="screen-quiz" class="screen">
      <div class="quiz-meta">
        <span id="roundLabel"><strong>1차 시험</strong></span>
        <span id="nameTag"></span>
      </div>
      <div class="help" id="quizHelp">한글 뜻을 보고 영어 단어를 쓰세요.</div>
      <div class="score-banner" id="scoreBanner">
        <div class="big" id="scoreBig">0 / 0</div>
        <p id="scoreMsg"></p>
      </div>
      <div class="celebrate" id="celebrate">
        <div class="emoji">🎉</div>
        <h2>모두 맞혔어요!</h2>
        <p>정말 잘했어요. 수고했어요!</p>
      </div>
      <div class="mail-status" id="mailStatusQuiz"></div>
      <div class="credit-pending" id="creditPendingQuiz"></div>
      <div id="creditTeaserQuiz"></div>
      <div class="btn-row after-grade" id="afterActions" style="display:none;">
        <button type="button" class="btn btn-gold" id="btnRetest">틀린 단어 다시 풀기</button>
        <button type="button" class="btn btn-primary" id="btnToSummary">결과 보기</button>
        <a class="btn btn-ghost" data-credits-link href="../credits.html">내 크레딧 보기</a>
      </div>
      <div id="questionList"></div>
      <div class="sticky-actions" id="quizActions">
        <button type="button" class="btn btn-primary" id="btnSubmit">제출</button>
      </div>
    </section>

    <section id="screen-summary" class="screen">
      <div class="card">
        <h2 style="margin:0 0 12px;color:var(--navy);">시험 결과</h2>
        <ul class="summary-list" id="summaryList"></ul>
        <div class="mail-status" id="mailStatusSummary"></div>
        <div class="credit-pending" id="creditPendingSummary"></div>
        <div id="creditTeaserSummary"></div>
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btnCopy">결과 복사</button>
          <button type="button" class="btn btn-ghost" id="btnRestart">처음부터 다시</button>
        </div>
        <a class="home" data-credits-link href="../credits.html">내 크레딧 보기</a>
        <a class="home" data-kid-home href="../index.html">← 시험 목록</a>
      </div>
    </section>

  </div>
  <div class="toast" id="toast" role="status"></div>

  __QUIZ_SCRIPTS__
  <script>
  const DATA = __DATA__;

  const $ = (id) => document.getElementById(id);

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      const t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function normalize(s) {
    return String(s || "")
      .trim()
      .replace(/\s+/g, " ")
      .replace(/\.+$/, "")
      .trim()
      .toLowerCase();
  }

  function nowSeoulParts() {
    const fmt = new Intl.DateTimeFormat("en-CA", {
      timeZone: "Asia/Seoul",
      year: "numeric", month: "2-digit", day: "2-digit",
      hour: "2-digit", minute: "2-digit", hour12: false
    });
    const parts = {};
    for (const p of fmt.formatToParts(new Date())) {
      if (p.type !== "literal") parts[p.type] = p.value;
    }
    const date = `${parts.year}-${parts.month}-${parts.day}`;
    const time = `${parts.hour}:${parts.minute}`;
    return { date, time, stamp: date + " " + time };
  }

  function showScreen(id) {
    document.querySelectorAll(".screen").forEach((el) => el.classList.remove("active"));
    $(id).classList.add("active");
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  function toast(msg) {
    const el = $("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 1800);
  }

  function setMailStatus(kind, msg) {
    ["mailStatusQuiz", "mailStatusSummary"].forEach((id) => {
      const el = $(id);
      if (!el) return;
      el.className = "mail-status show " + kind;
      el.textContent = msg;
    });
  }

  const state = {
    name: "",
    sessionId: "",
    round: 0,
    current: [],
    firstScore: null,
    firstTotal: 0,
    firstWrong: [],
    roundsTaken: 0,
    finished: false,
    copyText: "",
    sentFirst: false,
    sentFinish: false,
    pendingStored: false,
    ledgerEntries: [],
    ledgerLoaded: false
  };

  function assignedName() {
    return (DATA.kid || "").trim();
  }

  function queryName() {
    // A round assigned to a child always uses that child's name.
    // Ignore ?name=, autofill, and anything stored in the browser.
    const assigned = assignedName();
    if (assigned) return assigned;
    try {
      const q = new URLSearchParams(location.search).get("name");
      return q ? q.trim() : "";
    } catch (err) {
      return "";
    }
  }

  function newSessionId() {
    if (window.crypto && crypto.randomUUID) return crypto.randomUUID();
    return "s-" + Date.now().toString(16) + "-" + Math.random().toString(16).slice(2);
  }

  function setNavLinks() {
    const name = state.name || queryName() || DATA.kid || "";
    const credits = name
      ? "../credits.html?name=" + encodeURIComponent(name)
      : "../credits.html";
    document.querySelectorAll("[data-credits-link]").forEach((a) => { a.href = credits; });
    let home = "../index.html";
    let homeLabel = "← 시험 목록";
    if (name && DATA.kidSlug) {
      home = "../" + DATA.kidSlug + "/";
      homeLabel = "← " + name + "의 시험";
    }
    document.querySelectorAll("[data-kid-home]").forEach((a) => {
      a.href = home;
      a.textContent = homeLabel;
    });
  }

  function buildNameField() {
    const box = $("nameBlock");
    box.replaceChildren();
    const preset = queryName();
    if (preset) {
      const shown = document.createElement("div");
      shown.className = "preset-name";
      shown.textContent = "이름: " + preset;
      box.appendChild(shown);
      return;
    }
    const label = document.createElement("label");
    label.className = "field";
    label.setAttribute("for", "nameInput");
    if (DATA.nameMode === "select") {
      label.textContent = "이름";
      box.appendChild(label);
      const sel = document.createElement("select");
      sel.id = "nameInput";
      (DATA.names || []).forEach((n) => {
        const opt = document.createElement("option");
        opt.value = n;
        opt.textContent = n;
        sel.appendChild(opt);
      });
      if (!sel.options.length) {
        const opt = document.createElement("option");
        opt.value = "";
        opt.textContent = "이름 선택";
        sel.appendChild(opt);
      }
      box.appendChild(sel);
    } else {
      label.innerHTML = '이름 <span class="hint">(적어 주세요)</span>';
      box.appendChild(label);
      const input = document.createElement("input");
      input.id = "nameInput";
      input.type = "text";
      input.maxLength = 40;
      input.placeholder = "이름을 적어 주세요";
      input.setAttribute("autocomplete", "name");
      box.appendChild(input);
    }
  }

  function readName() {
    const assigned = assignedName();
    if (assigned) return assigned;
    const el = $("nameInput");
    return el ? el.value.trim() : "";
  }

  function setHeader() {
    $("kicker").textContent = DATA.shortLabel;
    $("heading").textContent = DATA.topic || DATA.heading;
    $("headerSub").textContent = DATA.practice ? "영어 단어 연습" : "영어 단어 시험";
    $("startCount").textContent = DATA.review
      ? "오늘의 복습을 준비하고 있어요…"
      : "시험을 준비하고 있어요…";
  }

  function startRound(items, label) {
    state.round += 1;
    state.roundsTaken = state.round;
    state.current = shuffle(items);
    state.finished = false;
    $("roundLabel").innerHTML = "<strong>" + label + "</strong> · " + state.current.length + "문제";
    $("nameTag").textContent = state.name ? state.name : "";
    $("quizHelp").style.display = "";
    $("scoreBanner").classList.remove("show");
    $("celebrate").classList.remove("show");
    $("btnSubmit").style.display = "";
    $("quizActions").style.display = "";
    $("afterActions").style.display = "none";
    $("btnToSummary").style.display = "none";
    renderQuestions(state.current);
    showScreen("screen-quiz");
    const first = document.querySelector("#questionList input.answer, #questionList .q-choice");
    if (first) first.focus();
  }

  function renderQuestions(items) {
    const list = $("questionList");
    list.replaceChildren();
    items.forEach((w, i) => {
      const q = document.createElement("div");
      q.className = "q";
      q.dataset.qtype = w.qtype === "choice" ? "choice" : "type";
      const top = document.createElement("div");
      top.className = "q-top";
      const num = document.createElement("div");
      num.className = "q-num";
      num.textContent = String(i + 1);
      top.appendChild(num);
      if (w.qtype === "choice") {
        const en = document.createElement("div");
        en.className = "q-en";
        en.textContent = w.english;
        top.appendChild(en);
      } else {
        // 시험에는 이미지/아이콘을 넣지 않아요 (아이콘은 암기 단어장에만).
        const ko = document.createElement("div");
        ko.className = "q-ko";
        ko.textContent = w.korean;
        top.appendChild(ko);
      }

      const verdict = document.createElement("div");
      verdict.className = "verdict";
      q.appendChild(top);
      if (w.qtype === "choice") {
        const tag = document.createElement("div");
        tag.className = "q-tag";
        tag.textContent = "영→한 고르기";
        q.appendChild(tag);
        const box = document.createElement("div");
        box.className = "q-choices";
        box.setAttribute("role", "group");
        box.setAttribute("aria-label", (i + 1) + "번 뜻 고르기");
        shuffle(w.choices || []).forEach((opt) => {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "q-choice";
          btn.dataset.value = opt;
          btn.textContent = opt;
          btn.addEventListener("click", () => {
            if (btn.disabled) return;
            box.querySelectorAll(".q-choice").forEach((b) => b.classList.remove("selected"));
            btn.classList.add("selected");
          });
          box.appendChild(btn);
        });
        q.appendChild(box);
      } else {
        const input = document.createElement("input");
        input.type = "text";
        input.className = "answer";
        input.setAttribute("autocomplete", "off");
        input.setAttribute("autocorrect", "off");
        input.setAttribute("autocapitalize", "off");
        input.setAttribute("spellcheck", "false");
        input.setAttribute("data-gramm", "false");
        input.setAttribute("data-gramm_editor", "false");
        input.setAttribute("data-enable-grammarly", "false");
        input.setAttribute("inputmode", "text");
        input.setAttribute("lang", "en");
        input.setAttribute("enterkeyhint", i === items.length - 1 ? "done" : "next");
        input.setAttribute("aria-label", (i + 1) + "번 영어 단어");
        q.appendChild(input);
      }
      q.appendChild(verdict);
      list.appendChild(q);
    });
  }

  function gradeCurrent() {
    const nodes = [...document.querySelectorAll("#questionList .q")];
    let correct = 0;
    const wrong = [];
    nodes.forEach((q, i) => {
      const word = state.current[i];
      const verdict = q.querySelector(".verdict");
      q.classList.remove("ok", "bad");
      let ok = false;
      let given = "";
      if (word.qtype === "choice") {
        const buttons = [...q.querySelectorAll(".q-choice")];
        const selected = buttons.find((b) => b.classList.contains("selected"));
        given = selected ? (selected.dataset.value || "") : "";
        ok = given === word.korean;
        buttons.forEach((b) => {
          b.disabled = true;
          if (b.dataset.value === word.korean) b.classList.add("correct");
        });
      } else {
        const input = q.querySelector("input.answer");
        given = input ? input.value : "";
        ok = normalize(given) === normalize(word.english);
        if (input) input.setAttribute("readonly", "readonly");
      }
      q.classList.add(ok ? "ok" : "bad");
      if (ok) {
        correct += 1;
        verdict.textContent = word.qtype === "choice"
          ? ("정답이에요!  " + word.korean)
          : ("정답이에요!  " + word.english);
      } else {
        verdict.replaceChildren();
        const prefix = document.createTextNode(
          word.qtype === "choice"
            ? ((given ? ("고른 답: " + given + "  ·  ") : "고르지 않았어요.  ") + "정답: ")
            : ((given.trim() ? ("적은 답: " + given.trim() + "  ·  ") : "답을 적지 않았어요.  ") + "정답: ")
        );
        const ans = document.createElement("span");
        ans.className = "ans";
        ans.textContent = word.qtype === "choice" ? word.korean : word.english;
        verdict.appendChild(prefix);
        verdict.appendChild(ans);
        wrong.push(word);
      }
    });
    return { correct, total: nodes.length, wrong };
  }

  function resultLine(when) {
    const firstTotal = state.firstTotal || DATA.words.length;
    const firstScore = state.firstScore == null ? 0 : state.firstScore;
    const wrong = state.firstWrong;
    const name = assignedName() || state.name || "이름 없음";
    const bits = [
      DATA.shortLabel,
      when.date,
      name,
      "1차 " + firstScore + "/" + firstTotal,
      "틀린 단어: " + (wrong.length ? wrong.join(", ") : "없음"),
      "시도 " + state.roundsTaken + "회"
    ];
    return bits.join(" | ");
  }

  function buildMailPayload(finished) {
    const when = nowSeoulParts();
    const firstTotal = state.firstTotal || DATA.words.length;
    const firstScore = state.firstScore == null ? 0 : state.firstScore;
    const first_score = firstScore + "/" + firstTotal;
    const name = assignedName() || state.name || "이름 없음";
    const round = DATA.shortLabel;
    const line = resultLine(when);
    state.copyText = line;
    const subjectLabel = DATA.subjectLabel || round;
    const subject = finished
      ? "[단어시험] " + subjectLabel + " " + name + " 완료"
      : "[단어시험] " + subjectLabel + " " + name + " 1차 " + first_score;
    return {
      access_key: DATA.accessKey,
      subject: subject,
      from_name: "단어시험",
      botcheck: "",
      round: round,
      name: name,
      date: when.stamp,
      first_score: first_score,
      total: String(firstTotal),
      wrong_words_first: state.firstWrong.length ? state.firstWrong.join(", ") : "없음",
      attempts: String(state.roundsTaken),
      finished_at: finished ? when.stamp : "",
      result_line: line,
      session_id: state.sessionId || ""
    };
  }

  function showPendingCreditNote(rec) {
    const text = (typeof creditPendingStatusText === "function")
      ? creditPendingStatusText(rec)
      : "크레딧 기록 중 ⏳ 보통 15분 안에 들어와요 (확인 중)";
    ["creditPendingQuiz", "creditPendingSummary"].forEach((id) => {
      const el = $(id);
      if (!el) return;
      el.className = "credit-pending show";
      el.textContent = text;
    });
  }

  function clearPendingCreditNote() {
    ["creditPendingQuiz", "creditPendingSummary"].forEach((id) => {
      const el = $(id);
      if (!el) return;
      el.className = "credit-pending";
      el.textContent = "";
    });
  }

  let resultPendingTimer = null;
  async function pollPendingOnResult() {
    if (typeof creditReconcilePending !== "function" || !state.sessionId) return;
    try {
      const res = await fetch("../data/ledger.json?t=" + Date.now(), { cache: "no-store" });
      if (!res.ok) return;
      const data = await res.json();
      const left = creditReconcilePending(data.entries || []);
      const still = left.some((p) => p.session_id === state.sessionId);
      if (!still && creditPendingHasSession(data.entries || [], state.sessionId)) {
        ["creditPendingQuiz", "creditPendingSummary"].forEach((id) => {
          const el = $(id);
          if (!el) return;
          el.className = "credit-pending show";
          el.textContent = "크레딧 기록이 반영됐어요 ✅ 잔액은 크레딧 페이지에서 볼 수 있어요.";
        });
        if (resultPendingTimer) { clearInterval(resultPendingTimer); resultPendingTimer = null; }
      }
    } catch (err) {}
  }

  function appsScriptPayload(event, mailPayload) {
    return {
      event: event,
      round: mailPayload.round,
      name: mailPayload.name,
      date: mailPayload.date,
      first_score: String(state.firstScore),
      total: String(mailPayload.total),
      wrong_words_first: mailPayload.wrong_words_first,
      attempts: mailPayload.attempts,
      finished_at: mailPayload.finished_at,
      session_id: mailPayload.session_id,
      result_line: mailPayload.result_line
    };
  }

  async function postAppsScript(event, mailPayload) {
    if (DATA.practice) return false;
    const url = String((DATA && DATA.appsScriptUrl) || "").trim();
    if (!url) return false;
    try {
      const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "text/plain;charset=utf-8" },
        body: JSON.stringify(appsScriptPayload(event, mailPayload))
      });
      if (!res.ok) return false;
      const text = await res.text();
      try {
        const body = JSON.parse(text);
        return !!(body && (body.ok === true || body.status === "ok" || body.status === "duplicate"));
      } catch (err) {
        return true;
      }
    } catch (err) {
      return false;
    }
  }

  async function sendResult(finished) {
    if (DATA.practice) return { ok: true, skipped: true };
    const hasMail = !!(DATA.web3forms && DATA.accessKey);
    const hasScript = !!(DATA.appsScriptUrl && String(DATA.appsScriptUrl).trim());
    if (!hasMail && !hasScript) return { ok: false, reason: "no-endpoint" };
    if (finished && state.sentFinish) return { ok: true, skipped: true };
    if (!finished && state.sentFirst) return { ok: true, skipped: true };
    if (hasMail) setMailStatus("wait", "결과를 보내는 중이에요…");
    const kind = finished ? "finish" : "first";
    const event = finished ? "done" : "first";
    const payload = buildMailPayload(finished);
    const post = (typeof gemPostMail === "function")
      ? gemPostMail
      : (body) => fetch(DATA.web3forms, {
          method: "POST",
          headers: { "Content-Type": "application/json", "Accept": "application/json" },
          body: JSON.stringify(body)
        }).then((res) => { if (!res.ok) throw new Error("HTTP " + res.status); return res.json().catch(() => ({})); });
    const tryOnce = () => post(payload).then((body) => {
      if (body && body.message && /error/i.test(String(body.message)) && body.success !== true && body.success !== "true") {
        throw new Error(body.message);
      }
    });
    const markOk = () => {
      if (finished) { state.sentFinish = true; state.sentFirst = true; }
      else state.sentFirst = true;
      if (typeof gemDropMail === "function") {
        gemDropMail(kind, payload.session_id);
        if (finished) gemDropMail("first", payload.session_id);
      }
      setMailStatus("ok", "선생님(아빠)께 결과 보냈어요!");
    };
    // Persist first so a closed tab or failed network can resend on the next page load.
    if (hasMail && typeof gemQueueMail === "function") gemQueueMail(kind, payload);
    if (typeof creditMakePending === "function" && state.firstScore != null && state.firstTotal && !state.pendingStored && state.ledgerLoaded) {
      const rec = creditMakePending({
        entries: state.ledgerEntries || [],
        ledgerLoaded: !!state.ledgerLoaded,
        name: assignedName() || state.name,
        round: DATA.shortLabel,
        firstScore: state.firstScore,
        total: state.firstTotal,
        day: (typeof creditTodaySeoul === "function") ? creditTodaySeoul() : "",
        labels: DATA.labels || [],
        session_id: payload.session_id
      });
      state.pendingStored = true;
      showPendingCreditNote(rec);
    }
    const scriptP = hasScript
      ? postAppsScript(event, payload).then((ok) => {
          if (ok && typeof creditMarkPendingConfirmed === "function") {
            const rec = creditMarkPendingConfirmed(payload.session_id);
            if (rec) showPendingCreditNote(rec);
          }
          return ok;
        }).catch(() => false)
      : Promise.resolve(false);
    const markBad = () => {
      setMailStatus("bad", "결과를 바로 보내지 못했어요. 다시 시도하고 있어요. ‘결과 복사’로도 보낼 수 있어요.");
    };
    let mailResult = { ok: true, skipped: !hasMail };
    if (hasMail) {
      try {
        await tryOnce();
        markOk();
        mailResult = { ok: true };
      } catch (err) {
        markBad();
        mailResult = { ok: false, error: String(err) };
        for (let i = 0; i < 2; i++) {
          await new Promise((r) => setTimeout(r, 600 * (i + 1)));
          try {
            await tryOnce();
            markOk();
            mailResult = { ok: true };
            break;
          } catch (e2) {}
        }
      }
    }
    try { await scriptP; } catch (e3) {}
    return mailResult;
  }

  async function showCreditTeaser() {
    if (typeof gemMountTeaser !== "function" || !state.name || !state.ledgerLoaded) return;
    let earned = 0;
    try {
      const res = await fetch("../data/ledger.json?t=" + Date.now(), { cache: "no-store" });
      if (res.ok) {
        const data = await res.json();
        earned = gemLifetimeEarned(data.entries || [], state.name);
      }
    } catch (err) {}
    let pending = 0;
    if (typeof creditEstimateAward === "function" && state.firstTotal && state.firstScore != null) {
      const est = creditEstimateAward(
        state.ledgerEntries || [],
        state.name || (DATA.kid || ""),
        DATA.shortLabel,
        state.firstScore,
        state.firstTotal,
        creditTodaySeoul(),
        DATA.labels || [],
        state.ledgerLoaded !== false
      );
      if (!est.unsure && Number(est.credits || 0) > 0) pending = Number(est.credits);
    }
    const opts = { name: state.name || (DATA.kid || ""), earned: earned, pending: pending };
    gemMountTeaser($("creditTeaserQuiz"), opts);
    gemMountTeaser($("creditTeaserSummary"), opts);
  }

  function showResults(result) {
    $("quizHelp").style.display = "none";
    $("scoreBanner").classList.add("show");
    $("scoreBig").textContent = result.correct + " / " + result.total;
    $("btnSubmit").style.display = "none";
    $("quizActions").style.display = "none";
    $("afterActions").style.display = "grid";

    if (state.round === 1) {
      state.firstScore = result.correct;
      state.firstTotal = result.total;
      state.firstWrong = result.wrong.map((w) =>
        w.qtype === "choice" ? (w.english + "(선택)") : w.english
      );
    }

    const allCorrect = result.wrong.length === 0;
    if (allCorrect) {
      $("scoreMsg").textContent = "전부 맞혔어요!";
      $("celebrate").classList.add("show");
      $("btnRetest").style.display = "none";
      $("btnToSummary").style.display = "";
      buildSummary();
    } else {
      $("celebrate").classList.remove("show");
      const missed = result.total - result.correct;
      $("scoreMsg").textContent = missed + "개를 틀렸어요. 틀린 단어만 다시 풀어 볼까요?";
      $("btnRetest").style.display = "";
      $("btnToSummary").style.display = "none";
    }
    $("scoreBanner").scrollIntoView({ behavior: "smooth", block: "start" });

    if (DATA.practice) return;
    if (state.round === 1) {
      sendResult(allCorrect).then(() => {
        if (state.pendingStored && !resultPendingTimer) {
          resultPendingTimer = setInterval(pollPendingOnResult, 60000);
          pollPendingOnResult();
        }
      });
      showCreditTeaser();
    } else if (allCorrect) {
      sendResult(true);
    }
  }

  function buildSummary() {
    const when = nowSeoulParts();
    const firstTotal = state.firstTotal || DATA.words.length;
    const firstScore = state.firstScore == null ? 0 : state.firstScore;
    const wrong = state.firstWrong;
    const name = state.name;
    const rows = [
      ["날짜", when.stamp + " (Asia/Seoul)"],
      ["이름", name || "—"],
      ["1차 점수", firstScore + " / " + firstTotal],
      ["1차에서 틀린 단어", wrong.length ? wrong.join(", ") : "없음"],
      ["푼 횟수", state.roundsTaken + "회"]
    ];
    const ul = $("summaryList");
    ul.replaceChildren();
    rows.forEach(([k, v]) => {
      const li = document.createElement("li");
      const ks = document.createElement("span");
      ks.className = "k";
      ks.textContent = k;
      const vs = document.createElement("span");
      vs.className = "v";
      if (k === "1차에서 틀린 단어" && wrong.length) {
        li.className = "block";
        vs.className = "v wrong-chips";
        wrong.forEach((w) => {
          const c = document.createElement("span");
          c.className = "chip";
          c.textContent = w;
          vs.appendChild(c);
        });
      } else {
        vs.textContent = v;
      }
      li.appendChild(ks);
      li.appendChild(vs);
      ul.appendChild(li);
    });
    state.copyText = resultLine(when);
  }

  async function copySummary() {
    const text = state.copyText || "";
    if (!text) buildSummary();
    const value = state.copyText || "";
    let ok = false;
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(value);
        ok = true;
      }
    } catch (e) { ok = false; }
    if (!ok) {
      const ta = document.createElement("textarea");
      ta.value = value;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      document.body.removeChild(ta);
    }
    if (ok) {
      toast("결과를 복사했어요!");
    } else {
      toast("복사가 안 되면 아래 글을 길게 눌러 복사해 주세요.");
      let box = $("copyFallback");
      if (!box) {
        box = document.createElement("textarea");
        box.id = "copyFallback";
        box.setAttribute("readonly", "");
        box.style.width = "100%";
        box.style.minHeight = "80px";
        box.style.marginTop = "12px";
        box.style.fontSize = "0.95rem";
        $("screen-summary").querySelector(".card").appendChild(box);
      }
      box.value = value;
      box.focus();
      box.select();
    }
  }

  $("btnStart").addEventListener("click", () => {
    const name = readName();
    if (!name) {
      toast(DATA.nameMode === "select" ? "이름을 골라 주세요." : "이름을 적어 주세요.");
      const el = $("nameInput");
      if (el) el.focus();
      return;
    }
    state.name = name;
    state.sessionId = newSessionId();
    state.round = 0;
    state.firstScore = null;
    state.firstWrong = [];
    state.roundsTaken = 0;
    state.sentFirst = false;
    state.sentFinish = false;
    state.copyText = "";
    setNavLinks();
    ["mailStatusQuiz", "mailStatusSummary"].forEach((id) => {
      const el = $(id);
      if (el) { el.className = "mail-status"; el.textContent = ""; }
    });
    startRound(DATA.words, DATA.practice ? "연습 문제" : "1차 시험");
  });

  $("btnSubmit").addEventListener("click", () => {
    const result = gradeCurrent();
    showResults(result);
  });

  $("btnRetest").addEventListener("click", () => {
    const nodes = [...document.querySelectorAll("#questionList .q")];
    const wrong = [];
    nodes.forEach((q, i) => {
      if (q.classList.contains("bad")) wrong.push(state.current[i]);
    });
    if (!wrong.length) return;
    startRound(wrong, "틀린 단어 다시 풀기");
  });

  $("btnToSummary").addEventListener("click", () => {
    if (!state.copyText) buildSummary();
    showScreen("screen-summary");
  });

  $("btnCopy").addEventListener("click", () => { copySummary(); });

  $("btnRestart").addEventListener("click", () => {
    showScreen("screen-start");
    $("headerSub").textContent = DATA.practice ? "영어 단어 연습" : "영어 단어 시험";
    const el = $("nameInput");
    if (el && el.tagName === "INPUT") el.focus();
  });

  document.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    if ($("screen-start").classList.contains("active")) {
      e.preventDefault();
      $("btnStart").click();
      return;
    }
    const quiz = $("screen-quiz");
    if (!quiz.classList.contains("active")) return;
    if ($("btnSubmit").style.display === "none") return;
    const items = [...document.querySelectorAll("#questionList .q")].map((q) =>
      q.querySelector("input.answer") || q.querySelector(".q-choice.selected") || q.querySelector(".q-choice")
    );
    const i = items.indexOf(document.activeElement);
    if (i === -1) return;
    e.preventDefault();
    if (i < items.length - 1) {
      items[i + 1].focus();
      if (items[i + 1].select) items[i + 1].select();
    } else {
      $("btnSubmit").focus();
    }
  });

__CREDIT_JS__

  function neededCorrect(n, review) {
    if (review) {
      return (typeof creditReviewNeeded === "function") ? creditReviewNeeded(n) : Math.floor((n * 9) / 10);
    }
    return (typeof creditNewNeeded === "function") ? creditNewNeeded(n) : Math.floor((n * 8) / 10);
  }

  function applyQuizCopy(qstate) {
    const nChoice = (DATA.words || []).filter((w) => w.qtype === "choice").length;
    const nType = (DATA.words || []).length - nChoice;
    const copy = creditStartCopy(qstate, {
      n: (DATA.words || []).length,
      nType: nType,
      nChoice: nChoice
    });
    const hero = document.querySelector(".hero");
    if (hero) hero.innerHTML = copy.hero;
    $("quizHelp").textContent = copy.help;
    $("startCount").textContent = copy.startCount;
  }

  async function prepareQuiz() {
    $("btnStart").disabled = true;
    if (DATA.practice) {
      const hero = document.querySelector(".hero");
      if (hero) hero.textContent = "한글 뜻을 보고 영어 단어를 써 보세요. 연습 결과는 전송되지 않아요.";
      $("startCount").textContent = DATA.words.length + "문제 · 시험 기록과 크레딧에 반영되지 않아요.";
      $("btnStart").textContent = "연습 시작";
      $("btnSubmit").textContent = "채점하기";
      $("btnStart").disabled = !DATA.words.length;
      return;
    }
    $("startCount").textContent = DATA.review
      ? "오늘의 복습을 준비하고 있어요…"
      : "시험을 준비하고 있어요…";
    const name = queryName() || DATA.kid || "";
    let entries = [];
    let ledgerLoaded = false;
    try {
      const res = await fetch("../data/ledger.json?t=" + Date.now(), { cache: "no-store" });
      if (res.ok) {
        const ledger = await res.json();
        entries = ledger.entries || [];
        ledgerLoaded = true;
      }
    } catch (err) {}
    state.ledgerEntries = entries;
    state.ledgerLoaded = ledgerLoaded;
    const day = creditTodaySeoul();
    if (DATA.review) {
      if (!ledgerLoaded) {
        $("startCount").textContent = "개인별 복습은 비공개 기록이 연결될 때까지 쉬어요. 회차별 시험과 외우기는 그대로 이용할 수 있어요.";
        return;
      }
      try {
        const picked = creditReviewPlan(DATA.pool, DATA.labels, entries, DATA.kid, day, DATA.reviewSize || 20);
        if (!picked.length) {
          $("startCount").textContent = "오늘은 복습할 시험이 없어요. 이전에 본 시험이 있으면 내일 열려요.";
          $("btnStart").disabled = true;
          return;
        }
        DATA.words = picked.map((w) => ({
          english: w.english, korean: w.korean, round: w.round
        }));
      } catch (err) {
        $("startCount").textContent = "단어를 불러오지 못했어요. 새로고침해 주세요.";
        return;
      }
    }
    const roundLabel = DATA.review ? "오늘의 복습" : DATA.shortLabel;
    const qstate = creditQuizState(entries, name, roundLabel, day, ledgerLoaded);
    DATA.quizState = qstate;
    DATA.isReview = !!qstate.mixed;
    if (qstate.mixed) {
      DATA.words = creditAssignReviewFormat(
        DATA.words, DATA.pool || DATA.words, name, day, roundLabel
      );
    }
    applyQuizCopy(qstate);
    $("btnStart").disabled = false;
  }

  setHeader();
  buildNameField();
  setNavLinks();
  prepareQuiz();
  </script>
</body>
</html>
'''


def kid_slug(name: str) -> str:
    return (name or "").strip().lower()


def apps_script_url_from_cfg() -> str:
    try:
        return str((load_rounds().get("apps_script_url") or "")).strip()
    except Exception:
        return ""


def render_quiz(
    round_meta: dict,
    items: list[dict],
    endpoint: str,
    access_key: str,
    pool: list[dict] | None = None,
    labels: list[str] | None = None,
    *,
    practice: bool = False,
) -> str:
    kid = (round_meta.get("kid") or "").strip()
    label = round_meta["shortLabel"]
    words = []
    for it in items:
        row = {k: v for k, v in it.items() if k != "icon"}  # 시험에는 아이콘 없음
        row["round"] = label
        words.append(row)
    data = {
        "heading": round_meta["heading"],
        "shortLabel": label,
        "topic": round_meta.get("topic") or round_meta["heading"],
        "nameMode": round_meta.get("name_mode") or "text",
        "names": round_meta.get("names") or [],
        "kid": kid,
        "kidSlug": kid_slug(kid) if kid else "",
        "web3forms": endpoint,
        "accessKey": access_key,
        "appsScriptUrl": apps_script_url_from_cfg(),
        "words": words,
        "pool": [{k: v for k, v in w.items() if k != "icon"} for w in (pool if pool is not None else words)],
        "labels": labels or [label],
    }
    if practice:
        for field in ("web3forms", "accessKey", "appsScriptUrl", "pool", "labels"):
            data.pop(field, None)
        data["practice"] = True
    return render_quiz_template(data, round_meta["heading"], practice=practice)


def render_quiz_template(data: dict, heading: str, *, practice: bool = False) -> str:
    html = QUIZ_TEMPLATE.replace("__HEADING__", heading + (" · 연습하기" if practice else ""))
    html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    scripts = '<script src="../boxes-config.js"></script>\n  <script src="../gem.js"></script>'
    html = html.replace("__QUIZ_SCRIPTS__", "" if practice else scripts)
    html = html.replace("__CREDIT_JS__", "" if practice else CREDIT_JS)
    if practice:
        html = re.sub(r"<a [^>]*data-credits-link[^>]*>[^<]*</a>", "", html)
        html = html.replace(">시험 결과</h2>", ">연습 결과</h2>")
    return html


REVIEW_SIZE = 20
REVIEW_LABEL = "오늘의 복습"


def kid_rounds_of(cfg: dict, kid: dict) -> list[dict]:
    return [r for r in cfg["rounds"] if (r.get("kid") or "") == kid["name"]]


def build_pool(rounds_of_kid: list[dict]) -> list[dict]:
    """All words of a child's rounds (config order, then words.json order)."""
    pool: list[dict] = []
    for r in rounds_of_kid:
        slug = r["slug"]
        data = json.loads((ROOT / "data" / slug / "words.json").read_text(encoding="utf-8"))
        items = load_items(data, f"../icons/{slug}", ROOT / "data" / slug / "icons")
        for it in items:
            # 시험(퀴즈) 풀에는 아이콘을 넣지 않아요: 아이콘은 암기 단어장 전용.
            row = {"english": it["english"], "korean": it["korean"], "round": r["shortLabel"]}
            pool.append(row)
    return pool


def render_review(kid: dict, rounds_of_kid: list[dict], endpoint: str, access_key: str) -> str:
    pool = build_pool(rounds_of_kid)
    data = {
        "heading": REVIEW_LABEL,
        "shortLabel": REVIEW_LABEL,
        "subjectLabel": REVIEW_LABEL,
        "topic": REVIEW_LABEL,
        "nameMode": "select",
        "names": [kid["name"]],
        "kid": kid["name"],
        "kidSlug": kid["slug"],
        "review": True,
        "reviewSize": REVIEW_SIZE,
        "labels": [r["shortLabel"] for r in rounds_of_kid],
        "pool": pool,
        "web3forms": endpoint,
        "accessKey": access_key,
        "appsScriptUrl": apps_script_url_from_cfg(),
        "words": [],
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = QUIZ_TEMPLATE.replace("__HEADING__", f"{REVIEW_LABEL} ({kid['name']})")
    html = html.replace("__DATA__", payload)
    html = html.replace("__QUIZ_SCRIPTS__", '<script src="../boxes-config.js"></script>\n  <script src="../gem.js"></script>')
    html = html.replace("__CREDIT_JS__", CREDIT_JS)
    return html


def load_kids(cfg: dict) -> list[dict]:
    kids = cfg.get("kids") or []
    if kids:
        out = []
        for k in kids:
            if isinstance(k, str):
                out.append({"name": k, "slug": kid_slug(k)})
            else:
                name = k.get("name") or ""
                out.append({"name": name, "slug": k.get("slug") or kid_slug(name)})
        return [k for k in out if k["name"]]
    seen: list[dict] = []
    names: list[str] = []
    for r in cfg.get("rounds") or []:
        name = (r.get("kid") or "").strip()
        if name and name not in names:
            names.append(name)
            seen.append({"name": name, "slug": kid_slug(name)})
    return seen


def results_config_from(cfg: dict) -> dict:
    """Public allowlist for the Apps Script receiver: names, rounds, totals, words.

    Only english headwords and round labels. No book titles, meanings, or examples.
    """
    kids_out: dict[str, dict] = {}
    names: list[str] = []
    for kid in load_kids(cfg):
        names.append(kid["name"])
        rounds_meta: dict[str, int] = {}
        words: list[str] = []
        seen: set[str] = set()
        for r in kid_rounds_of(cfg, kid):
            slug = r["slug"]
            words_path = ROOT / "data" / slug / "words.json"
            if not words_path.is_file():
                raise SystemExit(f"Missing {words_path}")
            data = json.loads(words_path.read_text(encoding="utf-8"))
            items = load_items(data, f"icons/{slug}", ROOT / "data" / slug / "icons")
            rounds_meta[r["shortLabel"]] = len(items)
            for it in items:
                eng = it["english"]
                if eng not in seen:
                    seen.add(eng)
                    words.append(eng)
        kids_out[kid["name"]] = {"rounds": rounds_meta, "words": words}
    return {
        "names": names,
        "reviewLabel": REVIEW_LABEL,
        "kids": kids_out,
        "maxAttempts": 20,
        "dateWindowMs": 86400000,
        "futureGraceMs": 600000,
    }


def write_results_config(cfg: dict) -> Path:
    payload = results_config_from(cfg)
    path = ROOT / "results-config.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {path}")
    return path



def bare_study_word(value: str) -> str:
    """Strip the 'word(선택)' marker used in quiz result emails."""
    return re.sub(r"\s*\(선택\)\s*$", "", str(value or "").strip()).strip()


def order_study_words(words: list[dict], wrong_words: list[str] | None = None) -> list[dict]:
    """Put previously missed words first, keeping each group in original order."""
    by_eng: dict[str, dict] = {}
    for w in words or []:
        key = bare_study_word(w.get("english") or "").lower()
        if key and key not in by_eng:
            by_eng[key] = w
    used: set[str] = set()
    first: list[dict] = []
    for raw in wrong_words or []:
        key = bare_study_word(raw).lower()
        if not key or key in used or key not in by_eng:
            continue
        used.add(key)
        first.append(by_eng[key])
    rest = [w for w in (words or []) if bare_study_word(w.get("english") or "").lower() not in used]
    return first + rest


def render_study(round_info: dict, items: list[dict], kid: dict) -> str:
    """Study (외우기) page for one kid and one round. No credits, no mail."""
    label = round_info.get("shortLabel") or round_info.get("heading") or ""
    slug = round_info["slug"]
    topic = round_info.get("topic") or label
    data = {
        "kid": kid["name"],
        "kidSlug": kid["slug"],
        "slug": slug,
        "round": label,
        "topic": topic,
        "quiz": f"../../quizzes/{slug}.html",
        "ledger": "../../data/ledger.json",
        "words": [
            {
                "english": w["english"],
                "korean": w["korean"],
                "icon": w.get("icon") or "",
            }
            for w in items
        ],
    }
    html = STUDY_TEMPLATE
    html = html.replace("__TITLE__", label)
    html = html.replace("__KID__", kid["name"])
    html = html.replace("__HOME__", "../")
    html = html.replace("__QUIZ__", f"../../quizzes/{slug}.html")
    html = html.replace("__PRACTICE__", f"../../quizzes/{slug}-practice.html")
    html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    return html


def render_index(kids: list[dict], rounds: list[dict]) -> str:
    cards = []
    for k in kids:
        n = sum(1 for r in rounds if r.get("kid") == k["name"])
        cards.append(
            f'''      <a class="card" href="{k["slug"]}/">
        <div class="label">{k["name"]}</div>
        <h2>{k["name"]}의 시험</h2>
        <div class="meta">시험 {n}개</div>
        <span class="go">들어가기</span>
      </a>'''
        )
    return INDEX_TEMPLATE.replace("__CARDS__", "\n".join(cards))


def render_kid_page(kid: dict, rounds: list[dict], counts: dict[str, int]) -> str:
    cards = []
    mine = [r for r in rounds if r.get("kid") == kid["name"]]
    for r in mine:
        n = counts.get(r["slug"], 0)
        cards.append(
            f'''      <div class="card">
        <div class="label">{r["shortLabel"]}</div>
        <h2>{r["topic"] or r["heading"]}</h2>
        <div class="meta">{n}문제</div>
        <div class="actions">
          <a class="go practice" href="../quizzes/{r["slug"]}-practice.html">연습하기</a>
          <a class="go test" href="../quizzes/{r["slug"]}.html">시험보기</a>
          <a class="go study" href="{r["slug"]}/study.html">✨ 외우기</a>
        </div>
      </div>'''
        )
    rounds_json = json.dumps(
        [
            {
                "label": r["shortLabel"],
                "slug": r["slug"],
                "topic": r.get("topic") or r["heading"],
                "count": counts.get(r["slug"], 0),
            }
            for r in mine
        ],
        ensure_ascii=False,
        separators=(",", ":"),
    )
    html = KID_TEMPLATE.replace("__NAME__", kid["name"])
    html = html.replace("__SLUG__", kid["slug"])
    if kid["name"] == "Ian":
        html = html.replace('../gem.js"', '../gem.js?v=ian25"')
    sections = []
    if cards:
        sections.append(
            '      <h3 class="section">신규 시험 <small>· 가장 최근에 올라온 회차</small></h3>\n'
            '      <div class="list" id="new-rounds">\n' + cards[-1] + '\n      </div>'
        )
        if len(cards) > 1 and kid["name"] not in ("Joy", "Ian"):
            sections.append(
                '      <h3 class="section">복습 <small>· 지난 회차</small></h3>\n'
                '      <div class="list" id="previous-rounds">\n'
                + "\n".join(cards[:-1]) + '\n      </div>'
            )
    html = html.replace("__CARDS__", "\n".join(sections) or "      <p>아직 시험이 없어요.</p>")
    html = html.replace("__ROUNDS_JSON__", rounds_json)
    html = html.replace("__CREDIT_JS__", CREDIT_JS)
    return html


def copy_icons(slug: str) -> Path:
    src = ROOT / "data" / slug / "icons"
    dst = ROOT / "icons" / slug
    if dst.exists():
        shutil.rmtree(dst)
    if not src.is_dir():
        raise SystemExit(f"Missing icons: {src}")
    shutil.copytree(src, dst)
    return dst


def write_credit_helpers() -> None:
    path = ROOT / "credit-helpers.js"
    path.write_text(
        "/* Shared credit helpers generated from credit_js.py. */\n" + CREDIT_JS + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {path}")


def build_all() -> None:
    cfg = load_rounds()
    write_boxes_config(cfg)
    write_results_config(cfg)
    write_credit_helpers()
    endpoint = cfg.get("web3forms") or "https://api.web3forms.com/submit"
    access_key = cfg.get("access_key") or ""
    (ROOT / "quizzes").mkdir(exist_ok=True)
    (ROOT / "icons").mkdir(exist_ok=True)
    counts: dict[str, int] = {}
    for r in cfg["rounds"]:
        slug = r["slug"]
        words_path = ROOT / "data" / slug / "words.json"
        icons_dir = ROOT / "data" / slug / "icons"
        if not words_path.is_file():
            raise SystemExit(f"Missing {words_path}")
        data = json.loads(words_path.read_text(encoding="utf-8"))
        copy_icons(slug)
        items = load_items(data, f"../icons/{slug}", icons_dir)
        counts[slug] = len(items)
        kid_name = (r.get("kid") or "").strip()
        kid_rounds = [x for x in cfg["rounds"] if (x.get("kid") or "") == kid_name] if kid_name else [r]
        pool = build_pool(kid_rounds) if kid_name else None
        labels = [x["shortLabel"] for x in kid_rounds]
        html = render_quiz(r, items, endpoint, access_key, pool=pool, labels=labels)
        out = ROOT / "quizzes" / f"{slug}.html"
        out.write_text(html, encoding="utf-8")
        print(f"Wrote {out} ({len(items)} words)")
        if kid_name:
            practice = render_quiz(r, items, "", "", practice=True)
            pout = ROOT / "quizzes" / f"{slug}-practice.html"
            pout.write_text(practice, encoding="utf-8")
            print(f"Wrote {pout} ({len(items)} practice words)")
            kslug = kid_slug(kid_name)
            study_items = load_items(data, f"../../icons/{slug}", icons_dir)
            sdir = ROOT / kslug / slug
            sdir.mkdir(parents=True, exist_ok=True)
            study_html = render_study(r, study_items, {"name": kid_name, "slug": kslug})
            sout = sdir / "study.html"
            sout.write_text(study_html, encoding="utf-8")
            print(f"Wrote {sout} ({len(study_items)} words)")
    kids = load_kids(cfg)
    index = render_index(kids, cfg["rounds"])
    (ROOT / "index.html").write_text(index, encoding="utf-8")
    print(f"Wrote {ROOT / 'index.html'} ({len(kids)} kids, {len(cfg['rounds'])} rounds)")
    for k in kids:
        kdir = ROOT / k["slug"]
        kdir.mkdir(exist_ok=True)
        page = render_kid_page(k, cfg["rounds"], counts)
        (kdir / "index.html").write_text(page, encoding="utf-8")
        print(f"Wrote {kdir / 'index.html'}")
        mine = kid_rounds_of(cfg, k)
        review_path = kdir / "review.html"
        if mine:
            review_path.write_text(render_review(k, mine, endpoint, access_key), encoding="utf-8")
            print(f"Wrote {review_path} ({len(mine)} rounds)")
        elif review_path.exists():
            review_path.unlink()
        mix_path = kdir / "mix.html"
        if mix_path.exists():
            mix_path.unlink()
            print(f"Removed {mix_path}")


def add_round(args: argparse.Namespace) -> None:
    src = Path(args.from_dir)
    if not src.is_dir():
        raise SystemExit(f"Not a folder: {src}")
    words = src / "words.json"
    icons = src / "icons"
    if not words.is_file():
        raise SystemExit(f"Missing {words}")
    if not icons.is_dir():
        raise SystemExit(f"Missing {icons}")
    slug = args.slug
    dst = ROOT / "data" / slug
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copy2(words, dst / "words.json")
    idst = dst / "icons"
    if idst.exists():
        shutil.rmtree(idst)
    shutil.copytree(icons, idst)

    cfg = load_rounds()
    kid = (args.kid or "").strip()
    names = args.names if args.names is not None else ([] if not kid else [kid])
    if args.name_mode == "select" and kid and kid not in names:
        names = [kid] + [n for n in names if n != kid]
    entry = {
        "slug": slug,
        "heading": args.heading,
        "shortLabel": args.short_label or args.heading,
        "topic": args.topic or args.heading,
        "kid": kid,
        "name_mode": args.name_mode,
        "names": names,
    }
    existing = [r for r in cfg["rounds"] if r["slug"] != slug]
    existing.append(entry)
    cfg["rounds"] = existing
    if kid:
        kids = load_kids(cfg)
        if not any(k["name"] == kid for k in kids):
            kids.append({"name": kid, "slug": kid_slug(kid)})
        cfg["kids"] = kids
    save_rounds(cfg)
    print(f"Registered {slug} in rounds.json (kid={kid or '-'})")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Build vocab quiz Pages site.")
    p.add_argument("--from", dest="from_dir", help="Source folder with words.json and icons/")
    p.add_argument("--slug", help="URL slug, e.g. day35")
    p.add_argument("--heading", help='Full heading, e.g. "DAY 35 Title"')
    p.add_argument("--short-label", help='Short label, e.g. "DAY 35"')
    p.add_argument("--topic", help='Topic shown as the big title, e.g. "Title"')
    p.add_argument("--name-mode", choices=("select", "text"), default="select")
    p.add_argument("--names", nargs="*", default=None, help="Names for select mode, e.g. Joy")
    p.add_argument("--kid", help="Child this round belongs to, e.g. Joy or Ian")
    args = p.parse_args(argv)

    if args.from_dir:
        if not args.slug or not args.heading:
            print("--from requires --slug and --heading", file=sys.stderr)
            return 1
        if not (args.kid or "").strip():
            print("--from requires --kid (e.g. --kid Joy)", file=sys.stderr)
            return 1
        add_round(args)

    build_all()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
