#!/usr/bin/env python3
"""Generate a self-contained, offline HTML vocabulary quiz from words.json.

Example:
  python3 make_quiz.py /workspace/vocab/day34/words.json \\
      -o /workspace/vocab/day34/day34_quiz.html \\
      --title "DAY 34 Law & Order"
"""

from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path


def load_items(data: dict, icons_dir: Path | None) -> list[dict]:
    """Build quiz items: english, korean (test meaning), no icons (tests never show images)."""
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
        # 시험에는 이미지/아이콘을 넣지 않아요 (아이콘은 암기 단어장에만).
        items.append(item)
    if not items:
        raise SystemExit("No words found in words.json")
    return items


def embed_icon(icons_dir: Path, english: str) -> str | None:
    if not icons_dir or not icons_dir.is_dir():
        return None
    stem = english.replace(" ", "_")
    for name in (f"{stem}.png", f"{stem}.svg", f"{english}.png"):
        path = icons_dir / name
        if path.is_file():
            raw = path.read_bytes()
            if path.suffix.lower() == ".svg":
                mime = "image/svg+xml"
            else:
                mime = "image/png"
            return f"data:{mime};base64,{base64.b64encode(raw).decode('ascii')}"
    return None


def heading_from(data: dict, title_override: str | None) -> tuple[str, str]:
    """Return (full heading, short label like 'DAY 34')."""
    day = data.get("day")
    topic = (data.get("title") or "").strip()
    if title_override:
        heading = title_override.strip()
    elif day is not None and topic:
        heading = f"DAY {day} {topic}"
    elif topic:
        heading = topic
    elif day is not None:
        heading = f"DAY {day}"
    else:
        heading = "영어 단어 시험"

    short = ""
    parts = heading.split()
    if len(parts) >= 2 and parts[0].upper() == "DAY" and parts[1].isdigit():
        short = f"DAY {parts[1]}"
    elif day is not None:
        short = f"DAY {day}"
    else:
        short = heading
    return heading, short


HTML_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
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
    .wrap {
      max-width: 720px;
      margin: 0 auto;
      padding: 0 16px 48px;
    }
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
    header.app .sub {
      margin-top: 4px;
      color: #D6DEE8;
      font-size: 0.95rem;
    }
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
    input[type="text"], input[type="search"] {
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
    input[type="text"]:focus, input[type="search"]:focus {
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
    .q-top {
      display: flex;
      align-items: flex-start;
      gap: 10px;
      margin-bottom: 8px;
    }
    .q-num {
      flex: 0 0 auto;
      width: 32px;
      height: 32px;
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
    .verdict {
      margin-top: 8px;
      font-size: 1rem;
      font-weight: 600;
      display: none;
    }
    .q.ok .verdict, .q.bad .verdict { display: block; }
    .q.ok .verdict { color: var(--ok); }
    .q.bad .verdict { color: var(--bad); }
    .verdict .ans { font-weight: 800; }

    #questionList { padding-bottom: 8px; }
    #screen-quiz { padding-bottom: 72px; }
    .sticky-actions {
      position: sticky;
      bottom: 0;
      background: linear-gradient(180deg, rgba(232,238,244,0) 0%, #E8EEF4 18%, #E8EEF4 100%);
      padding: 16px 0 calc(16px + env(safe-area-inset-bottom));
      margin-top: 8px;
    }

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

    .celebrate {
      display: none;
      text-align: center;
      padding: 10px 8px 4px;
    }
    .celebrate.show { display: block; }
    .celebrate .emoji { font-size: 3rem; line-height: 1; }
    .celebrate h2 { margin: 8px 0 4px; color: var(--navy); font-size: 1.55rem; }
    .celebrate p { margin: 0; color: var(--muted); }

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
    .summary-list li.block {
      flex-direction: column;
      gap: 8px;
    }
    .summary-list .k { color: var(--muted); flex: 0 0 auto; }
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
    footer.note {
      text-align: center;
      color: var(--muted);
      font-size: 0.8rem;
      margin-top: 20px;
    }
    @media (min-width: 640px) {
      header.app { padding: 22px 28px 18px; border-radius: 0 0 18px 18px; }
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
        <label class="field" for="nameInput">이름 <span class="hint">(선택)</span></label>
        <input id="nameInput" type="text" maxlength="40" placeholder="이름을 적어 주세요" autocomplete="name">
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btnStart">시작하기</button>
        </div>
        <p style="margin:16px 0 0;color:var(--muted);font-size:0.95rem;" id="startCount"></p>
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
      <div class="btn-row after-grade" id="afterActions" style="display:none;">
        <button type="button" class="btn btn-gold" id="btnRetest">틀린 단어 다시 풀기</button>
        <button type="button" class="btn btn-primary" id="btnToSummary">결과 보기</button>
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
        <div class="btn-row">
          <button type="button" class="btn btn-primary" id="btnCopy">결과 복사</button>
          <button type="button" class="btn btn-ghost" id="btnRestart">처음부터 다시</button>
        </div>
      </div>
    </section>

    <footer class="note">이 파일은 인터넷 없이 열 수 있어요.</footer>
  </div>
  <div class="toast" id="toast" role="status"></div>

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
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
      hour: "2-digit",
      minute: "2-digit",
      hour12: false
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
    window.scrollTo({ top: 0, behavior: "instant" in window ? "instant" : "auto" });
  }

  function toast(msg) {
    const el = $("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("show"), 1800);
  }

  const state = {
    name: "",
    round: 0,
    current: [],
    firstScore: null,
    firstTotal: 0,
    firstWrong: [],
    roundsTaken: 0,
    finished: false,
    copyText: ""
  };

  function setHeader() {
    $("kicker").textContent = DATA.shortLabel;
    $("heading").textContent = DATA.topic || DATA.heading;
    $("headerSub").textContent = "영어 단어 시험";
    $("startCount").textContent = "모두 " + DATA.words.length + "문제예요.";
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
    renderQuestions(state.current, false);
    showScreen("screen-quiz");
    const first = document.querySelector("#questionList input.answer");
    if (first) first.focus();
  }

  function renderQuestions(items, locked) {
    const list = $("questionList");
    list.replaceChildren();
    items.forEach((w, i) => {
      const q = document.createElement("div");
      q.className = "q";
      q.dataset.index = String(i);

      const top = document.createElement("div");
      top.className = "q-top";

      const num = document.createElement("div");
      num.className = "q-num";
      num.textContent = String(i + 1);

      top.appendChild(num);
      const ko = document.createElement("div");
      ko.className = "q-ko";
      ko.textContent = w.korean;
      top.appendChild(ko);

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
      if (locked) input.setAttribute("readonly", "readonly");

      const verdict = document.createElement("div");
      verdict.className = "verdict";

      q.appendChild(top);
      q.appendChild(input);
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
      const input = q.querySelector("input.answer");
      const given = input.value;
      const ok = normalize(given) === normalize(word.english);
      input.setAttribute("readonly", "readonly");
      q.classList.remove("ok", "bad");
      q.classList.add(ok ? "ok" : "bad");
      const verdict = q.querySelector(".verdict");
      if (ok) {
        correct += 1;
        verdict.textContent = "정답이에요!  " + word.english;
      } else {
        const typed = given.trim();
        verdict.innerHTML = "";
        const prefix = document.createTextNode(
          (typed ? ("적은 답: " + typed + "  ·  ") : "답을 적지 않았어요.  ") + "정답: "
        );
        const ans = document.createElement("span");
        ans.className = "ans";
        ans.textContent = word.english;
        verdict.appendChild(prefix);
        verdict.appendChild(ans);
        wrong.push(word);
      }
    });
    return { correct, total: nodes.length, wrong };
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
      state.firstWrong = result.wrong.map((w) => w.english);
    }

    if (result.wrong.length === 0) {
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
        vs.textContent = "";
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

    const bits = [DATA.shortLabel, when.date];
    if (name) bits.push(name);
    bits.push("1차 " + firstScore + "/" + firstTotal);
    bits.push("틀린 단어: " + (wrong.length ? wrong.join(", ") : "없음"));
    bits.push("시도 " + state.roundsTaken + "회");
    state.copyText = bits.join(" | ");
  }

  async function copySummary() {
    const text = state.copyText || "";
    if (!text) return;
    let ok = false;
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(text);
        ok = true;
      }
    } catch (e) { ok = false; }
    if (!ok) {
      const ta = document.createElement("textarea");
      ta.value = text;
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
      box.value = text;
      box.focus();
      box.select();
    }
  }

  $("btnStart").addEventListener("click", () => {
    state.name = $("nameInput").value.trim();
    state.round = 0;
    state.firstScore = null;
    state.firstWrong = [];
    state.roundsTaken = 0;
    startRound(DATA.words, "1차 시험");
  });

  $("nameInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      $("btnStart").click();
    }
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
    $("headerSub").textContent = "영어 단어 시험";
    $("nameInput").focus();
  });

  document.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    const quiz = $("screen-quiz");
    if (!quiz.classList.contains("active")) return;
    if ($("btnSubmit").style.display === "none") return;
    const items = [...document.querySelectorAll("#questionList input.answer")];
    const i = items.indexOf(document.activeElement);
    if (i === -1) return;
    e.preventDefault();
    if (i < items.length - 1) {
      items[i + 1].focus();
      items[i + 1].select();
    } else {
      $("btnSubmit").focus();
    }
  });

  setHeader();
  </script>
</body>
</html>
'''


def render_html(heading: str, short_label: str, topic: str, items: list[dict]) -> str:
    data = {
        "heading": heading,
        "shortLabel": short_label,
        "topic": topic or heading,
        "words": items,
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    html = HTML_TEMPLATE.replace("__HEADING__", heading)
    html = html.replace("__DATA__", payload)
    return html


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Build a self-contained HTML vocab quiz.")
    p.add_argument("words_json", type=Path, help="Path to words.json")
    p.add_argument("-o", "--output", type=Path, help="Output HTML path")
    p.add_argument("--title", help='Full title, e.g. "DAY 34 Law & Order"')
    p.add_argument("--icons", type=Path, default=None, help="Folder of word-named PNG icons")
    args = p.parse_args(argv)

    src: Path = args.words_json
    if not src.is_file():
        print(f"Not found: {src}", file=sys.stderr)
        return 1
    data = json.loads(src.read_text(encoding="utf-8"))

    icons_dir = args.icons
    if icons_dir is None:
        candidate = src.parent / "icons"
        icons_dir = candidate if candidate.is_dir() else None
    elif not icons_dir.is_dir():
        print(f"Warning: icons folder not found: {icons_dir}", file=sys.stderr)
        icons_dir = None

    items = load_items(data, icons_dir)
    heading, short = heading_from(data, args.title)
    topic = (data.get("title") or "").strip()
    html = render_html(heading, short, topic, items)

    out = args.output
    if out is None:
        out = src.with_name(f"day{data.get('day', 'quiz')}_quiz.html")
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({out.stat().st_size} bytes, {len(items)} words, icons=no (tests have no images))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
