#!/usr/bin/env python3
"""Unit-style tests for vocab-quiz credit rules."""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import traceback
from pathlib import Path

import ledger as L
from test_study import run_study_tests

# Explicit rotation fixtures so tests never depend on rounds.json.
KID_ROUNDS = {
    "Joy": ["DAY 33", "DAY 34", "DAY 35"],
    "Ian": ["Unit 15", "Unit 16"],
}


class Fail(Exception):
    pass


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise Fail(msg)


def fresh() -> dict:
    return {
        "version": 1,
        "updated_at": "2026-12-07 11:00",
        "children": {"Joy": {"balance": 0}, "Ian": {"balance": 0}},
        "entries": [],
    }


def rec(data, **kw):
    defaults = dict(
        name="Joy",
        round_label="DAY 33",
        first_score=27,
        total=30,
        attempts=2,
        day="2026-12-07",
        time="11:14",
        session_id="",
        message_id="",
    )
    defaults.update(kw)
    if "kid_rounds" not in defaults:
        defaults["kid_rounds"] = KID_ROUNDS.get(defaults["name"])
    return L.record_result(data, **defaults)



def _run_node(script: str) -> str:
    node = shutil.which("node")
    if not node:
        return ""
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "t.js"
        f.write_text(script, encoding="utf-8")
        out = subprocess.check_output([node, str(f)], text=True)
    return out.strip()


def test_pending_credits_js() -> None:
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    import credit_js

    labels = ["DAY 33", "DAY 34", "DAY 35"]
    cases = []
    # new 80% floor
    cases.append(("new-17/22", fresh(), "Joy", "DAY 33", 17, 22, "2026-12-07", labels, 5))
    cases.append(("new-16/22", fresh(), "Joy", "DAY 33", 16, 22, "2026-12-07", labels, 0))
    cases.append(("new-25/25", fresh(), "Joy", "DAY 33", 25, 25, "2026-12-07", labels, 8))
    # review 90% floor after past rounds
    drev = fresh()
    _two_rounds_done(drev)
    cases.append(("rev-22/25", drev, "Joy", "오늘의 복습", 22, 25, "2026-12-03", labels, 5))
    drev2 = fresh()
    _two_rounds_done(drev2)
    cases.append(("rev-21/25", drev2, "Joy", "오늘의 복습", 21, 25, "2026-12-03", labels, 0))
    drev3 = fresh()
    _two_rounds_done(drev3)
    cases.append(("rev-20/20", drev3, "Joy", "오늘의 복습", 20, 20, "2026-12-03", labels, 8))
    # practice: named past round
    dpr = fresh()
    _two_rounds_done(dpr)
    cases.append(("practice", dpr, "Joy", "DAY 33", 30, 30, "2026-12-03", labels, 0))
    # already used today
    dal = fresh()
    rec(dal, round_label="DAY 33", first_score=24, total=30, session_id="al1", day="2026-12-07")
    cases.append(("already", dal, "Joy", "DAY 33", 30, 30, "2026-12-07", labels, 0))
    # daily cap
    dcap = fresh()
    rec(dcap, round_label="DAY 33", first_score=24, total=30, session_id="c1", day="2026-12-07")
    rec(dcap, round_label="DAY 34", first_score=30, total=30, session_id="c2", day="2026-12-07")
    cases.append(("cap", dcap, "Joy", "DAY 35", 30, 30, "2026-12-07", labels, 0))
    # no review history
    cases.append(("no-rev", fresh(), "Ian", "오늘의 복습", 20, 20, "2026-12-07", ["Unit 15"], 0))

    payload = []
    expected = []
    for key, data, name, rnd, score, total, day, labs, _exp in cases:
        # python record on a copy
        d2 = json.loads(json.dumps(data))
        r = L.record_result(
            d2, name=name, round_label=rnd, first_score=score, total=total,
            attempts=1, day=day, time="12:00", session_id="est-" + key, kid_rounds=labs,
        )
        expected.append({"key": key, "credits": int(r.get("total_awarded") or 0)})
        payload.append({
            "key": key,
            "entries": data["entries"],
            "name": name,
            "round": rnd,
            "score": score,
            "total": total,
            "day": day,
            "labels": labs,
        })

    script = (
        "const mem = {};\n"
        "global.localStorage = { getItem: (k) => (k in mem ? mem[k] : null),\n"
        "  setItem: (k, v) => { mem[k] = String(v); }, removeItem: (k) => { delete mem[k]; } };\n"
        + credit_js.CREDIT_JS + "\n"
        "const cases = " + json.dumps(payload, ensure_ascii=False) + ";\n"
        "const out = cases.map((c) => {\n"
        "  const est = creditEstimateAward(c.entries, c.name, c.round, c.score, c.total, c.day, c.labels, true);\n"
        "  return {key: c.key, credits: est.unsure ? null : Number(est.credits || 0), reason: est.reason};\n"
        "});\n"
        "console.log(JSON.stringify(out));\n"
    )
    raw = _run_node(script)
    check(bool(raw), "node produced no output")
    got = {row["key"]: row for row in json.loads(raw)}
    for row in expected:
        g = got[row["key"]]
        check(g["credits"] == row["credits"], f"{row['key']}: js={g} py={row}")

    # no ledger -> unsure / 확인 중
    script2 = (
        "const mem = {};\n"
        "global.localStorage = { getItem: (k) => (k in mem ? mem[k] : null),\n"
        "  setItem: (k, v) => { mem[k] = String(v); }, removeItem: (k) => { delete mem[k]; } };\n"
        + credit_js.CREDIT_JS + "\n"
        "const est = creditEstimateAward([], 'Joy', 'DAY 33', 30, 30, '2026-12-07', ['DAY 33'], false);\n"
        "const rec = creditMakePending({entries: [], ledgerLoaded: false, name: 'Joy', round: 'DAY 33',\n"
        "  firstScore: 30, total: 30, day: '2026-12-07', labels: ['DAY 33'], session_id: 's-unsure'});\n"
        "const msg = creditPendingStatusText(rec);\n"
        "const yes = creditPendingStatusText({expected: 8, round: 'DAY 33'});\n"
        "const zero = creditPendingStatusText({expected: 0, round: 'DAY 33'});\n"
        "creditSavePending([]);\n"
        "creditUpsertPending({name:'Joy', round:'DAY 33', session_id:'keep', first_score:30, total:30, expected:8, date:'2026-12-07', created_at: Date.now()});\n"
        "creditUpsertPending({name:'Joy', round:'DAY 34', session_id:'gone-sid', first_score:30, total:30, expected:8, date:'2026-12-07', created_at: Date.now()});\n"
        "creditUpsertPending({name:'Ian', round:'Unit 15', session_id:'old', first_score:25, total:25, expected:8, date:'2026-12-07', created_at: Date.now() - 46*60*1000});\n"
        "const entries = [{type:'earn', name:'Joy', round:'DAY 34', session_id:'gone-sid', first_score:'30/30', date:'2026-12-07', credits:8}];\n"
        "const left = creditReconcilePending(entries, Date.now());\n"
        "const joy = creditPendingForName('Joy', entries);\n"
        "console.log(JSON.stringify({unsure: est.unsure, recExpected: rec.expected, msg, yes, zero,\n"
        "  left: left.map(p => p.session_id), joy: joy.map(p => p.session_id)}));\n"
    )
    raw2 = _run_node(script2)
    info = json.loads(raw2)
    check(info["unsure"] is True and info["recExpected"] is None, info)
    check("확인 중" in info["msg"], info["msg"])
    check("예상 +8" in info["yes"], info["yes"])
    check("크레딧이 없을" in info["zero"], info["zero"])
    check(info["left"] == ["keep"] and info["joy"] == ["keep"], info)

    site = Path(__file__).resolve().parent
    unit = (site / "quizzes" / "unit15.html").read_text(encoding="utf-8")
    check("creditMakePending" in unit, "quiz missing pending helper")
    check("크레딧 기록 중 ⏳ 보통 15분 안에 들어와요" in unit, "quiz pending copy")
    check("id=\"creditPendingQuiz\"" in unit, "pending slot")
    joy = (site / "joy" / "index.html").read_text(encoding="utf-8")
    check("기록 중" in joy and "pendingCredits" in joy, "kid pending UI")
    cred = (site / "credits.html").read_text(encoding="utf-8")
    check("credit-helpers.js" in cred and "pending-lines" in cred, "credits pending UI")
    helpers = site / "credit-helpers.js"
    check(helpers.is_file() and "creditReconcilePending" in helpers.read_text(encoding="utf-8"), "helpers file")
    check("api.web3forms.com" not in script and "api.web3forms.com" not in script2, "tests must not hit mail")



def test_apps_script_validation_and_sync() -> None:
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    site = Path(__file__).resolve().parent
    gs = (site / "apps_script" / "Code.gs").read_text(encoding="utf-8")
    check("OnlyCurrentDoc" in gs, "missing @OnlyCurrentDoc")
    check("GmailApp" not in gs and "DriveApp" not in gs, "unexpected scopes")
    check("UrlFetchApp.fetch" in gs and "CacheService" in gs, "allowlist fetch+cache")
    check("https://asherjee.github.io/vocab-quiz/results-config.json" in gs, "public allowlist url")
    start = gs.find("/* PORTABLE_START */")
    end = gs.find("/* PORTABLE_END */")
    check(start != -1 and end != -1, "portable markers")
    loader_start = gs.find("/* CONFIG_LOADER_START */")
    loader_end = gs.find("/* CONFIG_LOADER_END */")
    check(loader_start != -1 and loader_end != -1, "config loader markers")
    config_part = gs[gs.find("var CONFIG"): start]
    portable = gs[start:end]
    loader = gs[loader_start:loader_end]

    import build
    allowlist_path = site / "results-config.json"
    check(allowlist_path.is_file(), "missing results-config.json")
    allowlist = json.loads(allowlist_path.read_text(encoding="utf-8"))
    check(allowlist == build.results_config_from(build.load_rounds()), "results-config.json is stale; run build.py")
    check(allowlist["kids"]["Ian"]["rounds"].get("Unit 14") == 25, "Unit 14 must be in the allowlist")
    check("celebrity" in allowlist["kids"]["Ian"]["words"], "Unit 14 word celebrity")
    allow_text = allowlist_path.read_text(encoding="utf-8")
    check("book_range" not in allow_text and "Politics" not in allow_text, "no book or topic metadata")
    check("korean" not in allow_text.lower(), "no Korean meanings in allowlist")
    now_script = (
        "const now = Date.now();\n"
        "const d = new Date(now + 9*60*60*1000);\n"  # we'll use Python-provided stamp instead
        "function stampFromMs(ms) { return 'PLACEHOLDER'; }\n"
    )
    # Python builds a Seoul stamp
    from datetime import datetime, timedelta
    from zoneinfo import ZoneInfo
    now = datetime.now(ZoneInfo("Asia/Seoul"))
    stamp = now.strftime("%Y-%m-%d %H:%M")
    old = (now - timedelta(hours=25)).strftime("%Y-%m-%d %H:%M")
    now_ms = int(now.timestamp() * 1000)
    good = {
        "event": "first",
        "name": "Joy",
        "round": "DAY 33",
        "first_score": "30",
        "total": "30",
        "attempts": "1",
        "date": stamp,
        "finished_at": "",
        "session_id": "2d3c4b5a-6f71-4a89-8bcd-0123456789ab",
        "wrong_words_first": "없음",
        "result_line": "should not be echoed",
    }
    cases = [
        ("good", good, True),
        ("good-frac", {**good, "first_score": "24/30", "wrong_words_first": "mayor, official(선택)"}, True),
        ("review", {**good, "round": "오늘의 복습", "first_score": "18", "total": "20"}, True),
        ("bad-name", {**good, "name": "TEST"}, False),
        ("ian-day33", {**good, "name": "Ian"}, False),
        ("bad-round", {**good, "round": "DAY 99"}, False),
        ("bad-total", {**good, "total": "29"}, False),
        ("score-high", {**good, "first_score": "31"}, False),
        ("old-date", {**good, "date": old}, False),
        ("bad-session", {**good, "session_id": "abc"}, False),
        ("unknown-word", {**good, "wrong_words_first": "notaword"}, False),
        ("ian-unit", {**good, "name": "Ian", "round": "Unit 15", "first_score": "25", "total": "25",
                      "wrong_words_first": "attack"}, True),
        ("ian-unit14", {**good, "name": "Ian", "round": "Unit 14", "first_score": "25", "total": "25",
                        "wrong_words_first": "celebrity"}, True),
        ("ian-review-u14", {**good, "name": "Ian", "round": "오늘의 복습", "first_score": "19",
                            "total": "20", "wrong_words_first": "celebrity(선택)"}, True),
        ("ian-unit16-missing", {**good, "name": "Ian", "round": "Unit 16",
                                "first_score": "25", "total": "25"}, False),
        ("fallback-sid", {**good, "session_id": "s-abc123-def456"}, True),
    ]
    script = (
        config_part + "\n" + portable + "\n"
        "const nowMs = " + str(now_ms) + ";\n"
        "const cases = " + json.dumps(cases, ensure_ascii=False) + ";\n"
        "const out = cases.map(([key, data, expect]) => {\n"
        "  const r = validatePayload(data, CONFIG, nowMs);\n"
        "  return {key, ok: !!r.ok, expect, error: r.error || '', echoed: JSON.stringify(r).indexOf('should not be echoed') !== -1};\n"
        "});\n"
        "console.log(JSON.stringify(out));\n"
    )
    raw = _run_node(script)
    check(bool(raw), "no node output")
    for row in json.loads(raw):
        check(row["ok"] is row["expect"], row)
        check(row["echoed"] is False, "must not echo result_line")

    # A round listed only in the fetched allowlist is accepted; unknown stays rejected.
    unit16 = {**good, "name": "Ian", "round": "Unit 16", "first_score": "25", "total": "25"}
    unknown = {**good, "name": "Ian", "round": "Unit 99", "first_score": "25", "total": "25"}
    allow_script = (
        config_part + "\n" + portable + "\n"
        "const nowMs = " + str(now_ms) + ";\n"
        "const allow = JSON.parse(JSON.stringify(CONFIG));\n"
        "allow.kids.Ian.rounds['Unit 16'] = 25;\n"
        "const u16 = " + json.dumps(unit16, ensure_ascii=False) + ";\n"
        "const u99 = " + json.dumps(unknown, ensure_ascii=False) + ";\n"
        "const r16 = validatePayload(u16, allow, nowMs);\n"
        "const r16fb = validatePayload(u16, CONFIG, nowMs);\n"
        "const r99 = validatePayload(u99, allow, nowMs);\n"
        "console.log(JSON.stringify({ok16: !!r16.ok, fallback16: !!r16fb.ok, ok99: !!r99.ok}));\n"
    )
    extra = json.loads(_run_node(allow_script))
    check(extra["ok16"] is True, extra)
    check(extra["fallback16"] is False, extra)
    check(extra["ok99"] is False, extra)

    # Fetch + cache: success is cached; failure falls back to the embedded CONFIG.
    ian_review = {
        **good,
        "name": "Ian",
        "round": "오늘의 복습",
        "first_score": "19",
        "total": "20",
        "wrong_words_first": "celebrity(선택)",
    }
    fetch_script = (
        config_part + "\n" + portable + "\n"
        "const nowMs = " + str(now_ms) + ";\n"
        "const allow = JSON.parse(JSON.stringify(CONFIG));\n"
        "allow.kids.Ian.rounds['Unit 16'] = 25;\n"
        "const unit16 = " + json.dumps(unit16, ensure_ascii=False) + ";\n"
        "const review = " + json.dumps(ian_review, ensure_ascii=False) + ";\n"
        "function mockCache() {\n"
        "  const store = {};\n"
        "  return { get: (k) => (Object.prototype.hasOwnProperty.call(store, k) ? store[k] : null),\n"
        "           put: (k, v, _ttl) => { store[k] = v; } };\n"
        "}\n"
        "function mockFetch(impl) {\n"
        "  var n = 0;\n"
        "  var UrlFetchApp = { fetch: function(url, opts) { n += 1; return impl(url, opts, n); } };\n"
        "  var CacheService = { getScriptCache: function() { return cache; } };\n"
        "  var cache = mockCache();\n"
        + loader + "\n"
        "  return { getConfig_, fetchCount: () => n, cache };\n"
        "}\n"
        "const okFetch = mockFetch((_u, _o, _n) => ({\n"
        "  getResponseCode: () => 200,\n"
        "  getContentText: () => JSON.stringify(allow)\n"
        "}));\n"
        "const c1 = okFetch.getConfig_();\n"
        "const c2 = okFetch.getConfig_();\n"
        "const failFetch = mockFetch((_u, _o, _n) => { throw new Error('network'); });\n"
        "const cFail = failFetch.getConfig_();\n"
        "const badFetch = mockFetch((_u, _o, _n) => ({\n"
        "  getResponseCode: () => 500,\n"
        "  getContentText: () => 'nope'\n"
        "}));\n"
        "const cBad = badFetch.getConfig_();\n"
        "console.log(JSON.stringify({\n"
        "  fetchOnce: okFetch.fetchCount(),\n"
        "  has16: !!(c1.kids.Ian.rounds['Unit 16'] && c2.kids.Ian.rounds['Unit 16']),\n"
        "  unit16: !!validatePayload(unit16, c1, nowMs).ok,\n"
        "  review: !!validatePayload(review, c1, nowMs).ok,\n"
        "  failOk: failFetch.fetchCount() === 1,\n"
        "  failNo16: !cFail.kids.Ian.rounds['Unit 16'],\n"
        "  failReview: !!validatePayload(review, cFail, nowMs).ok,\n"
        "  failUnit16: !!validatePayload(unit16, cFail, nowMs).ok,\n"
        "  badNo16: !cBad.kids.Ian.rounds['Unit 16'],\n"
        "  badReview: !!validatePayload(review, cBad, nowMs).ok\n"
        "}));\n"
    )
    fetched = json.loads(_run_node(fetch_script))
    check(fetched["fetchOnce"] == 1, fetched)
    check(fetched["has16"] is True and fetched["unit16"] is True, fetched)
    check(fetched["review"] is True, fetched)
    check(fetched["failOk"] is True, fetched)
    check(fetched["failNo16"] is True and fetched["failUnit16"] is False, fetched)
    check(fetched["failReview"] is True, "fallback CONFIG must include Unit 14 review words")
    check(fetched["badNo16"] is True and fetched["badReview"] is True, fetched)

    # empty apps script url is skipped; no live endpoints in generated pages
    unit = (site / "quizzes" / "unit15.html").read_text(encoding="utf-8")
    script_url = "https://script.google.com/macros/s/AKfycbxmopTO98qql2KP3VQNxBT6oMrhBdw-Hr8bm7H1KlNtbTedJpTJ8QUs3s0QH-CDFUsf/exec"
    check(script_url in unit, "quiz must include the Apps Script url")
    check("postAppsScript" in unit and "text/plain" in unit, "script sender")
    check("function postAppsScript" in unit, "helper present")
    # confirmed wording
    import credit_js
    script2 = (
        "const mem = {};\n"
        "global.localStorage = { getItem: (k) => (k in mem ? mem[k] : null),\n"
        "  setItem: (k, v) => { mem[k] = String(v); }, removeItem: (k) => { delete mem[k]; } };\n"
        + credit_js.CREDIT_JS + "\n"
        "creditSavePending([]);\n"
        "creditUpsertPending({name:'Joy', round:'DAY 33', session_id:'s-ok', first_score:30, total:30, expected:8, date:'2026-12-07', created_at: Date.now()});\n"
        "const rec = creditMarkPendingConfirmed('s-ok');\n"
        "console.log(JSON.stringify({confirmed: rec.confirmed, status: creditPendingStatusText(rec), list: creditPendingListText(rec)}));\n"
    )
    info = json.loads(_run_node(script2))
    check(info["confirmed"] is True, info)
    check("받아 두었어요 ✅" in info["status"] and "예상 +8" in info["status"], info["status"])
    check("받아 둠 ✅" in info["list"], info["list"])

    # sync helper
    import ledger_sync_sheet as S
    csv_text = (
        "received_at,name,round,first_score,total,attempts,date,finished_at,session_id,event,wrong_words_first,status\n"
        "2026-12-07 16:00:00,Joy,DAY 33,30,30,1,2026-12-07 16:00,,sess-a,done,없음,new\n"
        "2026-12-07 16:00:01,Joy,DAY 33,30,30,1,2026-12-07 16:00,2026-12-07 16:01,sess-a,first,없음,new\n"
        "2026-12-07 16:02:00,Ian,Unit 15,20,25,2,2026-12-07 16:02,,sess-b,first,attack,recorded\n"
        "2026-12-07 16:03:00,Joy,DAY 34,24,30,1,2026-12-07 16:03,,sess-c,first,law,new\n"
        "2026-12-07 16:04:00,TEST,DAY 33,0,30,1,2026-12-07 16:04,,sess-test,first,없음,new\n"
        "2026-12-07 16:05:00,Joy,DAY 33,0,30,1,2026-12-07 16:05,,s-cafef00d-00d00d00,first,없음,new\n"
    )
    picked = S.pick_rows(S.parse_csv(csv_text))
    check([r["session_id"] for r in picked] == ["sess-a", "sess-c"], [r["session_id"] for r in picked])
    check(picked[0]["event"] == "first", picked[0])
    args = S.record_args(picked[1])
    check("--round" in args and "DAY 34" in args and "--session-id" in args and "sess-c" in args, args)
    check("api.web3forms.com" not in script and "api.web3forms.com" not in script2, "no live mail")
    check("api.web3forms.com" not in allow_script and "api.web3forms.com" not in fetch_script, "no live mail in allowlist tests")
    check("script.google.com" not in allow_script and "script.google.com" not in fetch_script, "no live Apps Script posts")



def test_is_review_includes_today() -> None:
    """A named round taken today is mixed practice, not a new write-only test."""
    d = fresh()
    check(L.is_review_round(d, "Joy", "DAY 34", "2026-12-07") is False, "untaken is new")
    rec(d, name="Joy", round_label="DAY 34", first_score=30, total=30, session_id="d34", day="2026-12-07")
    check(L.round_taken_before(d, "Joy", "DAY 34", "2026-12-07") is False, "before-today still false")
    check(L.round_taken_on_or_before(d, "Joy", "DAY 34", "2026-12-07") is True, "inclusive today")
    check(L.is_review_round(d, "Joy", "DAY 34", "2026-12-07") is True, "taken today is practice format")
    check(L.is_review_round(d, "Joy", "DAY 33", "2026-12-07") is False, "other round still new")
    check(L.is_review_round(d, "Ian", "DAY 34", "2026-12-07") is False, "other child")
    # past day still counts
    d2 = fresh()
    rec(d2, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="u15", day="2026-12-06")
    check(L.is_review_round(d2, "Ian", "Unit 15", "2026-12-07") is True, "taken yesterday")
    check(L.is_review_round(d2, "Ian", "오늘의 복습", "2026-12-07") is True, "review label")
    # awards for a first try today stay 'new'
    d3 = fresh()
    r = rec(d3, name="Joy", round_label="DAY 33", first_score=30, total=30, session_id="new33", day="2026-12-07")
    check(r["kind"] == "new" and r["total_awarded"] == 8, r)


def test_quiz_state_and_copy_js() -> None:
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    import credit_js

    # taken today
    d_today = fresh()
    rec(d_today, name="Joy", round_label="DAY 34", first_score=30, total=30, session_id="t34", day="2026-12-07")
    # taken before today
    d_past = fresh()
    rec(d_past, name="Joy", round_label="DAY 33", first_score=24, total=30, session_id="t33", day="2026-12-06")
    # cap: two rewarded new rounds today, a third is new-format practice
    d_cap = fresh()
    rec(d_cap, name="Joy", round_label="DAY 33", first_score=24, total=30, session_id="c1", day="2026-12-07")
    rec(d_cap, name="Joy", round_label="DAY 34", first_score=30, total=30, session_id="c2", day="2026-12-07")
    # 오늘의 복습 available
    d_rev = fresh()
    _two_rounds_done(d_rev)
    # 오늘의 복습 already done today
    d_rev_done = fresh()
    _two_rounds_done(d_rev_done)
    rec(d_rev_done, name="Joy", round_label="오늘의 복습", first_score=20, total=20, session_id="rv1", day="2026-12-03", kid_rounds=KID_ROUNDS["Joy"])

    payload = {
        "today": d_today["entries"],
        "past": d_past["entries"],
        "fresh": fresh()["entries"],
        "cap": d_cap["entries"],
        "rev": d_rev["entries"],
        "revDone": d_rev_done["entries"],
    }
    script = (
        credit_js.CREDIT_JS + "\n"
        "const d = " + __import__("json").dumps(payload, ensure_ascii=False) + ";\n"
        "function row(entries, name, label, day, loaded, n, nType, nChoice) {\n"
        "  const st = creditQuizState(entries, name, label, day, loaded);\n"
        "  const copy = creditStartCopy(st, {n:n, nType:nType, nChoice:nChoice});\n"
        "  return {isReview: creditIsReview(entries, name, label, day), state: st, copy: copy};\n"
        "}\n"
        "const out = {\n"
        "  today: row(d.today, 'Joy', 'DAY 34', '2026-12-07', true, 30, 21, 9),\n"
        "  todayOther: row(d.today, 'Joy', 'DAY 33', '2026-12-07', true, 30, 30, 0),\n"
        "  past: row(d.past, 'Joy', 'DAY 33', '2026-12-07', true, 30, 21, 9),\n"
        "  fresh: row(d.fresh, 'Joy', 'DAY 34', '2026-12-07', true, 30, 30, 0),\n"
        "  cap: row(d.cap, 'Joy', 'DAY 35', '2026-12-07', true, 30, 30, 0),\n"
        "  already: row(d.cap, 'Joy', 'DAY 34', '2026-12-07', true, 30, 21, 9),\n"
        "  rev: row(d.rev, 'Joy', '오늘의 복습', '2026-12-03', true, 20, 14, 6),\n"
        "  revDone: row(d.revDone, 'Joy', '오늘의 복습', '2026-12-03', true, 20, 14, 6),\n"
        "  noLedger: row([], 'Joy', 'DAY 34', '2026-12-07', false, 30, 30, 0),\n"
        "};\n"
        "console.log(JSON.stringify(out));\n"
    )
    raw = _run_node(script)
    check(bool(raw), "node produced no output")
    out = json.loads(raw)

    check(out["today"]["isReview"] is True, out["today"])
    check(out["today"]["state"]["mixed"] is True and out["today"]["state"]["reason"] == "already-today", out["today"]["state"])
    check("연습이라 크레딧은 없어요" in out["today"]["copy"]["startCount"], out["today"]["copy"]["startCount"])
    check("오늘은 이미 이 시험을 해서" in out["today"]["copy"]["startCount"], out["today"]["copy"]["startCount"])
    check("한→영 쓰기와 영→한 고르기" in out["today"]["copy"]["hero"], out["today"]["copy"]["hero"])
    check("고르기 문제" in out["today"]["copy"]["help"], out["today"]["copy"]["help"])
    check("쓰기 21개, 고르기 9개" in out["today"]["copy"]["startCount"], out["today"]["copy"]["startCount"])
    check("맞히면 크레딧을 받아요" not in out["today"]["copy"]["startCount"], out["today"]["copy"]["startCount"])

    check(out["todayOther"]["isReview"] is False, out["todayOther"])
    check(out["todayOther"]["state"]["reason"] == "new" and out["todayOther"]["state"]["mixed"] is False, out["todayOther"]["state"])
    check("30문제 중 24개 이상 맞히면 크레딧을 받아요" in out["todayOther"]["copy"]["startCount"], out["todayOther"]["copy"]["startCount"])
    check("한글 뜻을 보고 영어 단어를 써 보세요" in out["todayOther"]["copy"]["hero"], out["todayOther"]["copy"]["hero"])

    check(out["past"]["isReview"] is True, out["past"])
    check(out["past"]["state"]["reason"] == "practice" and out["past"]["state"]["mixed"] is True, out["past"]["state"])
    check("이미 본 시험이라 연습이에요. 연습이라 크레딧은 없어요" in out["past"]["copy"]["startCount"], out["past"]["copy"]["startCount"])

    check(out["fresh"]["isReview"] is False, out["fresh"])
    check(out["fresh"]["state"]["reason"] == "new", out["fresh"]["state"])
    check("30문제 중 24개 이상 맞히면 크레딧을 받아요. 6개까지 틀려도 통과예요" in out["fresh"]["copy"]["startCount"], out["fresh"]["copy"]["startCount"])
    check("다 맞히면 +3, 하나만 틀리면 +2 보너스예요" in out["fresh"]["copy"]["startCount"], out["fresh"]["copy"]["startCount"])

    check(out["cap"]["isReview"] is False, out["cap"])
    check(out["cap"]["state"]["reason"] == "cap" and out["cap"]["state"]["mixed"] is False, out["cap"]["state"])
    check("오늘은 크레딧 받는 시험을 이미 두 개 해서, 연습이라 크레딧은 없어요" in out["cap"]["copy"]["startCount"], out["cap"]["copy"]["startCount"])
    check("한글 뜻을 보고 영어 단어를 써 보세요" in out["cap"]["copy"]["hero"], out["cap"]["copy"]["hero"])

    check(out["already"]["state"]["reason"] == "already-today" and out["already"]["state"]["mixed"] is True, out["already"]["state"])

    check(out["rev"]["isReview"] is True, out["rev"])
    check(out["rev"]["state"]["reason"] == "review" and out["rev"]["state"]["mixed"] is True, out["rev"]["state"])
    sc = out["rev"]["copy"]["startCount"]
    check(sc.startswith("오늘의 복습은 20문제예요"), sc)
    check("20문제 중 18개 이상 맞히면 크레딧을 받아요" in sc, sc)
    check("하루 동안 같은 단어로 나와요" in sc, sc)

    check(out["revDone"]["state"]["reason"] == "already-today", out["revDone"]["state"])
    check("연습이라 크레딧은 없어요" in out["revDone"]["copy"]["startCount"], out["revDone"]["copy"]["startCount"])
    check("맞히면 크레딧을 받아요" not in out["revDone"]["copy"]["startCount"], out["revDone"]["copy"]["startCount"])

    check(out["noLedger"]["state"]["reason"] == "no-ledger" and out["noLedger"]["state"]["mixed"] is False, out["noLedger"]["state"])
    check("크레딧은 장부를 불러온 뒤에 안내할게요" in out["noLedger"]["copy"]["startCount"], out["noLedger"]["copy"]["startCount"])


def test_studied_round_is_review_only() -> None:
    """A 'studied' marker makes a round a past round: practice, never new, review-eligible."""
    labels = ["Unit 14", "Unit 15", "Unit 16"]
    d = fresh()
    rec(d, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="i15",
        day="2026-12-07", kid_rounds=labels)
    bal = d["children"]["Ian"]["balance"]
    entry, created = L.mark_studied(d, name="Ian", round_label="Unit 14", day="2026-12-07")
    check(created and entry["type"] == "studied" and entry["credits"] == 0, entry)
    check(d["children"]["Ian"]["balance"] == bal, "studied marker never changes the balance")
    again, created2 = L.mark_studied(d, name="Ian", round_label="Unit 14", day="2026-12-07")
    check(created2 is False and again["id"] == entry["id"], "marking twice is idempotent")
    check(L.lifetime_earned(d, "Ian") == bal, "studied marker adds no lifetime credits")
    check(L.rewarded_rounds_today(d, "Ian", "2026-12-07") == ["Unit 15"], "no reward slot used")
    # Unit 14 is a past round from the day it is marked, so it is practice today
    check(L.round_taken_before(d, "Ian", "Unit 14", "2026-12-07"), "practice, not new, even today")
    check(L.round_taken_on_or_before(d, "Ian", "Unit 14", "2026-12-07"), "review-format today")
    check(not L.round_taken_before(d, "Ian", "Unit 16", "2026-12-07"), "other rounds stay new")
    r = rec(d, name="Ian", round_label="Unit 14", first_score=25, total=25, session_id="i14",
            day="2026-12-07", kid_rounds=labels)
    check(r["kind"] == "practice" and r["total_awarded"] == 0, r)
    check(d["children"]["Ian"]["balance"] == bal, "perfect Unit 14 earns nothing")
    # not part of today's review (frozen at start of day), but the center from tomorrow
    d2 = fresh()
    rec(d2, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="j15",
        day="2026-12-07", kid_rounds=labels)
    L.mark_studied(d2, name="Ian", round_label="Unit 14", day="2026-12-07")
    # studied opens 오늘의 복습 today, and a same-day earn (Unit 15) is mixed in
    check(L.assigned_review(d2, "Ian", "2026-12-07", labels) == "Unit 14", "studied opens review today")
    check(L.assigned_review(d2, "Ian", "2026-12-08", labels) == "Unit 14", "still Unit 14 tomorrow until reviewed")
    pool = [{"english": "k%d" % i, "korean": "k", "round": "Unit 14"} for i in range(25)]
    pool += [{"english": "f%d" % i, "korean": "f", "round": "Unit 15"} for i in range(25)]
    plan_today = L.review_plan(d2, "Ian", "2026-12-07", labels, pool)
    rounds_today = {w["round"] for w in plan_today}
    check(len(plan_today) == 20 and rounds_today == {"Unit 14", "Unit 15"},
          f"today mix of both: {rounds_today} {len(plan_today)}")
    plan = L.review_plan(d2, "Ian", "2026-12-08", labels, pool)
    rounds = {w["round"] for w in plan}
    check(len(plan) == 20 and rounds == {"Unit 14", "Unit 15"}, f"mixed review of both: {rounds} {len(plan)}")
    # Joy took two new rounds today and has no studied marker: still no review today
    rec(d2, name="Joy", round_label="DAY 33", first_score=30, total=30, session_id="j33", day="2026-12-07")
    rec(d2, name="Joy", round_label="DAY 34", first_score=30, total=30, session_id="j34", day="2026-12-07")
    check(L.assigned_review(d2, "Joy", "2026-12-07", KID_ROUNDS["Joy"]) is None, "Joy review unchanged")
    # recording today's review earns at the 90% line; one wrong is +2
    before = d2["children"]["Ian"]["balance"]
    rrev = rec(d2, name="Ian", round_label="오늘의 복습", first_score=19, total=20, session_id="r0",
               day="2026-12-07", kid_rounds=labels)
    check(rrev["kind"] == "review" and rrev["awarded"] == 5 and rrev["bonus"] == 2
          and rrev["total_awarded"] == 7, rrev)
    check(rrev["assigned_review"] == "Unit 14", rrev)
    check(d2["children"]["Ian"]["balance"] == before + 7, "Ian +7 for one-wrong review")
    # tomorrow uses the normal rotation (both last attempts are 12-07; Unit 14 has the lower ratio)
    check(L.assigned_review(d2, "Ian", "2026-12-08", labels) == "Unit 14", "normal rotation tomorrow")
    rec(d2, name="Ian", round_label="오늘의 복습", first_score=20, total=20, session_id="r1",
        day="2026-12-08", kid_rounds=labels)
    check(L.assigned_review(d2, "Ian", "2026-12-09", labels) == "Unit 15", "rotation moves on")


def test_studied_round_js_parity() -> None:
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    import credit_js

    labels = ["Unit 14", "Unit 15", "Unit 16"]
    d = fresh()
    rec(d, name="Ian", round_label="Unit 15", first_score=24, total=25, session_id="p15",
        day="2026-12-07", kid_rounds=labels)
    L.mark_studied(d, name="Ian", round_label="Unit 14", day="2026-12-07")
    script = (
        credit_js.CREDIT_JS + "\n"
        "const entries = " + json.dumps(d["entries"], ensure_ascii=False) + ";\n"
        "const labels = " + json.dumps(labels) + ";\n"
        "function row(label, day) {\n"
        "  const st = creditQuizState(entries, 'Ian', label, day, true);\n"
        "  return {st: st, copy: creditStartCopy(st, {n: 25, nType: 18, nChoice: 7}).startCount,\n"
        "    est: creditEstimateAward(entries, 'Ian', label, 25, 25, day, labels, true)};\n"
        "}\n"
        "console.log(JSON.stringify({\n"
        "  u14: row('Unit 14', '2026-12-07'),\n"
        "  u16: row('Unit 16', '2026-12-07'),\n"
        "  rev: [creditAssignedReview(entries, 'Ian', '2026-12-07', labels),\n"
        "        creditAssignedReview(entries, 'Ian', '2026-12-08', labels)],\n"
        "}));\n"
    )
    out = json.loads(_run_node(script))
    u14 = out["u14"]
    check(u14["st"]["kind"] == "practice" and u14["st"]["reason"] == "practice", u14["st"])
    check("이미 본 시험이라 연습이에요. 연습이라 크레딧은 없어요" in u14["copy"], u14["copy"])
    check("맞히면 크레딧을 받아요" not in u14["copy"], u14["copy"])
    check(not u14["est"]["credits"], f"no credit estimate for a studied round: {u14['est']}")
    check(out["u16"]["st"]["kind"] == "new", out["u16"]["st"])
    check(out["rev"] == ["Unit 14", "Unit 14"], out["rev"])
    py = [L.assigned_review(d, "Ian", day, labels) for day in ("2026-12-07", "2026-12-08")]
    check(out["rev"] == py, f"js {out['rev']} vs py {py}")


def test_near_perfect_bonus_js_parity() -> None:
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    import credit_js

    labels = KID_ROUNDS["Joy"]
    d = fresh()
    rec(d, round_label="DAY 33", first_score=27, total=30, session_id="b33", day="2026-12-01")
    rec(d, round_label="DAY 34", first_score=27, total=30, session_id="b34", day="2026-12-01")
    cases = [
        ("DAY 35", 30, 30, "2026-12-07", 8),   # perfect new
        ("DAY 35", 29, 30, "2026-12-07", 7),   # one wrong new
        ("DAY 35", 28, 30, "2026-12-07", 5),   # pass, no bonus
        ("DAY 35", 23, 30, "2026-12-07", 0),   # below 80%
        ("오늘의 복습", 20, 20, "2026-12-02", 8),
        ("오늘의 복습", 19, 20, "2026-12-02", 7),
        ("오늘의 복습", 18, 20, "2026-12-02", 5),
        ("오늘의 복습", 17, 20, "2026-12-02", 0),
        ("DAY 33", 30, 30, "2026-12-02", 0),   # practice stays 0
    ]
    script = (
        credit_js.CREDIT_JS + "\n"
        "const entries = " + __import__("json").dumps(d["entries"], ensure_ascii=False) + ";\n"
        "const labels = " + __import__("json").dumps(labels) + ";\n"
        "const cases = " + __import__("json").dumps(cases) + ";\n"
        "const out = cases.map((c) => creditEstimateAward(entries, 'Joy', c[0], c[1], c[2], c[3], labels, true));\n"
        "console.log(JSON.stringify({out, bonus: [creditFirstTryBonus(30,30), creditFirstTryBonus(29,30), creditFirstTryBonus(28,30)]}));\n"
    )
    raw = _run_node(script)
    js = __import__("json").loads(raw)
    check(js["bonus"] == [3, 2, 0], js["bonus"])
    for i, (label, score, total, day, expect) in enumerate(cases):
        got = js["out"][i]["credits"]
        check(got == expect, f"js {label} {score}/{total}: {js['out'][i]}")
        # Python record path should match the estimate for a fresh clone
        d2 = fresh()
        d2["entries"] = [dict(e) for e in d["entries"]]
        d2["children"]["Joy"]["balance"] = sum(e["credits"] for e in d["entries"] if e["name"]=="Joy")
        r = rec(d2, name="Joy", round_label=label, first_score=score, total=total,
                session_id="est%d" % i, day=day, kid_rounds=labels)
        check(r["total_awarded"] == expect, f"py {label} {score}/{total}: {r}")


def run_tests() -> int:
    tests = [
        test_threshold_and_bonus,
        test_parse_stamp_single_digit_hour,
        test_voided_practice_rerecorded_as_review,
        test_fail_locks_round_but_not_reward_slot,
        test_same_round_once_per_day,
        test_daily_reward_cap,
        test_test_name_ignored,
        test_dedupe_session_and_message,
        test_dedupe_fallback_tuple,
        test_ian_separate_from_joy,
        test_spend_units_and_cap,
        test_cannot_go_below_zero,
        test_cli_roundtrip,
        test_new_round_earns_even_when_review_exists,
        test_non_assigned_review_earns_zero,
        test_assigned_review_earns,
        test_rotation_advances,
        test_tiebreak_lower_score_then_older_round,
        test_assignment_frozen_within_day,
        test_review_uses_round_slot_not_reward_slot,
        test_today_review_earns_once_per_day_and_counts_toward_cap,
        test_today_review_needs_past_round,
        test_today_review_threshold_90,
        test_historical_mix_is_harmless,
        test_wrong_words_stored,
        test_review_plan_deterministic_and_weighted,
        test_js_parity_with_node,
        test_wrong_words_strips_choice_marker,
        test_review_format_ratio_and_distractors,
        test_review_format_js_parity,
        test_lifetime_earned_and_milestones,
        test_dedupe_message_id_across_names,
        test_skip_blocks_later_record,
        test_record_from_finish_email_fields,
        test_quiz_name_locked_to_kid,
        test_void_clears_lifetime_and_daily_slot,
        test_credit_wording_is_either_or,
        test_box_given_and_unclaimed,
        test_pending_credits_js,
        test_is_review_includes_today,
        test_quiz_state_and_copy_js,
        test_apps_script_validation_and_sync,
        test_studied_round_is_review_only,
        test_studied_round_js_parity,
        test_near_perfect_bonus_js_parity,
    ] + run_study_tests()
    passed = 0
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"  PASS  {fn.__name__}")
            passed += 1
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"  FAIL  {fn.__name__}: {exc}")
            if not isinstance(exc, Fail):
                traceback.print_exc()
    print(f"{passed} passed, {failed} failed, {len(tests)} total")
    return 1 if failed else 0


def test_threshold_and_bonus() -> None:
    d = fresh()
    # 23/30 = 76.6% -> no reward
    r = rec(d, first_score=23, total=30, session_id="s-low")
    check(r["awarded"] == 0 and r["bonus"] == 0, f"23/30 should be 0: {r}")
    check(d["children"]["Joy"]["balance"] == 0, "balance stayed 0")

    # 24/30 = 80% exactly -> 5, no bonus
    d2 = fresh()
    r = rec(d2, first_score=24, total=30, session_id="s-80")
    check(r["awarded"] == 5 and r["bonus"] == 0 and r["total_awarded"] == 5, f"24/30: {r}")
    check(d2["children"]["Joy"]["balance"] == 5, f"bal {d2['children']['Joy']}")
    types = [e["type"] for e in d2["entries"]]
    check(types == ["earn"], f"entries {types}")

    # 30/30 -> 5 + 3 bonus
    d3 = fresh()
    r = rec(d3, first_score=30, total=30, session_id="s-perf")
    check(r["awarded"] == 5 and r["bonus"] == 3 and r["total_awarded"] == 8, f"perfect: {r}")
    check(d3["children"]["Joy"]["balance"] == 8, "perfect balance 8")
    check([e["type"] for e in d3["entries"]] == ["earn", "bonus"], "earn+bonus entries")
    check(d3["entries"][1]["note"] == "DAY 33 만점 보너스", d3["entries"][1]["note"])
    check(d3["entries"][0]["note"] == "DAY 33 1차 30/30", d3["entries"][0]["note"])

    # Unit 15 20/25 = 80%
    d4 = fresh()
    r = rec(d4, name="Ian", round_label="Unit 15", first_score=20, total=25, session_id="u20")
    check(r["total_awarded"] == 5, f"20/25: {r}")
    r = rec(d4, name="Ian", round_label="Other", first_score=19, total=25, session_id="u19", day="2026-12-07")
    # wait, that's a different round. 19/25 should be 0.
    # I overwrote - let me use a new ledger
    d5 = fresh()
    r = rec(d5, name="Ian", round_label="Unit 15", first_score=19, total=25, session_id="u19")
    check(r["total_awarded"] == 0, f"19/25 should be 0: {r}")
    # 22 questions: floor(0.8*22)=17 passes, 16 fails
    d6 = fresh()
    r = rec(d6, first_score=17, total=22, session_id="n17")
    check(r["kind"] == "new" and r["total_awarded"] == 5, f"17/22: {r}")
    d7 = fresh()
    r = rec(d7, first_score=16, total=22, session_id="n16")
    check(r["total_awarded"] == 0, f"16/22 should be 0: {r}")

    # 29/30 = exactly one wrong -> 5 + 2 bonus (does not change past entries)
    d8 = fresh()
    r = rec(d8, first_score=29, total=30, session_id="s-one")
    check(r["awarded"] == 5 and r["bonus"] == 2 and r["total_awarded"] == 7, f"29/30: {r}")
    check(d8["children"]["Joy"]["balance"] == 7, "one-wrong balance 7")
    check([e["type"] for e in d8["entries"]] == ["earn", "bonus"], "earn+near-perfect bonus")
    check(d8["entries"][1]["note"] == "DAY 33 하나만 틀린 보너스", d8["entries"][1]["note"])
    check(d8["entries"][1]["credits"] == 2, d8["entries"][1])
    # 28/30 = two wrong, pass but no bonus
    d9 = fresh()
    r = rec(d9, first_score=28, total=30, session_id="s-two")
    check(r["awarded"] == 5 and r["bonus"] == 0 and r["total_awarded"] == 5, f"28/30: {r}")


def test_fail_locks_round_but_not_reward_slot() -> None:
    d = fresh()
    r = rec(d, first_score=20, total=30, session_id="fail-33")
    check(r["awarded"] == 0, "no credits")
    check(r["used_round_slot"] is True, "round used")
    check(r["used_reward_slot"] is False, "reward slot not used")
    check(d["children"]["Joy"]["balance"] == 0, "still 0")

    # later better score same round same day -> 0
    r2 = rec(d, first_score=30, total=30, session_id="fail-33-b")
    check(r2["awarded"] == 0 and r2["bonus"] == 0, f"later perfect still 0: {r2}")
    check(r2["duplicate"] is False, "not a session dedupe, just same-round lock")
    check("이미 처음 제출" in r2["reason"] or "하루에 한 번" in r2["reason"], r2["reason"])
    check(d["children"]["Joy"]["balance"] == 0, "still 0 after later perfect")

    # a different round the same day can still be rewarded
    r3 = rec(d, round_label="DAY 34", first_score=27, total=30, session_id="ok-34")
    check(r3["total_awarded"] == 5, f"other round should pay: {r3}")
    check(r3["used_reward_slot"] is True, "this uses a reward slot")
    check(d["children"]["Joy"]["balance"] == 5, "balance 5")


def test_same_round_once_per_day() -> None:
    d = fresh()
    rec(d, first_score=24, total=30, session_id="a1")
    r = rec(d, first_score=30, total=30, session_id="a2")
    check(r["total_awarded"] == 0, f"second open of same round: {r}")
    check(d["children"]["Joy"]["balance"] == 5, "stays at first-submission award")
    # next day, retaking the named round is practice; 오늘의 복습 can earn
    r2 = rec(d, first_score=30, total=30, session_id="a3", day="2026-12-08")
    check(r2["kind"] == "practice" and r2["total_awarded"] == 0, f"named retake is practice: {r2}")
    r3 = rec(d, round_label="오늘의 복습", first_score=20, total=20, session_id="a4", day="2026-12-08")
    check(r3["kind"] == "review" and r3["total_awarded"] == 8, f"next-day review should pay: {r3}")
    check(d["children"]["Joy"]["balance"] == 13, "5+8")


def test_daily_reward_cap() -> None:
    d = fresh()
    r1 = rec(d, round_label="DAY 33", first_score=24, total=30, session_id="c1")
    r2 = rec(d, round_label="DAY 34", first_score=30, total=30, session_id="c2")
    r3 = rec(d, round_label="Unit 15", first_score=25, total=25, session_id="c3", name="Joy")
    check(r1["total_awarded"] == 5, r1)
    check(r2["total_awarded"] == 8, r2)
    check(r3["total_awarded"] == 0, f"third rewarded test blocked: {r3}")
    check("하루 보상" in r3["reason"] or "2회" in r3["reason"], r3["reason"])
    check(d["children"]["Joy"]["balance"] == 13, "5+8, third is 0")
    # the third still locks that round for the day
    r4 = rec(d, round_label="Unit 15", first_score=25, total=25, session_id="c4", name="Joy")
    check(r4["total_awarded"] == 0, r4)
    # but the 0-credit cap entry should exist for first submit of unit 15
    notes = [e["note"] for e in d["entries"] if e.get("round") == "Unit 15"]
    check(any("하루 보상 한도" in n for n in notes), notes)


def test_test_name_ignored() -> None:
    d = fresh()
    r = rec(d, name="TEST", first_score=30, total=30, session_id="t1")
    check(r["ignored"] is True and r["total_awarded"] == 0, r)
    check(d["entries"] == [], "no entries for TEST")
    check(d["children"]["Joy"]["balance"] == 0, "joy untouched")
    check("TEST" not in d["children"] or d["children"].get("TEST") is None, "no TEST child")
    r2 = rec(d, name="test", first_score=30, total=30, session_id="t2")
    check(r2["ignored"] is True, "case-insensitive TEST")

    sp = L.spend_credits(d, name="TEST", game_min=10)
    check(sp.get("ignored") is True, sp)
    adj = L.adjust_credits(d, name="TEST", credits=5, note="nope")
    check(adj.get("ignored") is True, adj)


def test_dedupe_session_and_message() -> None:
    d = fresh()
    r1 = rec(d, first_score=27, total=30, session_id="sess-1", message_id="m-first")
    check(r1["total_awarded"] == 5, r1)
    # 완료 email, same session, different message id
    r2 = rec(d, first_score=27, total=30, session_id="sess-1", message_id="m-done")
    check(r2["duplicate"] is True and r2["total_awarded"] == 0, r2)
    check(d["children"]["Joy"]["balance"] == 5, "not double counted")
    # same message id only
    d2 = fresh()
    rec(d2, first_score=27, total=30, session_id="s-a", message_id="mid-1")
    r3 = rec(d2, first_score=27, total=30, session_id="s-b", message_id="mid-1")
    check(r3["duplicate"] is True, r3)
    check(d2["children"]["Joy"]["balance"] == 5, "message_id dedupe")


def test_dedupe_fallback_tuple() -> None:
    # 1차 and 완료 without session_id, same (round, name, first_score, date)
    d = fresh()
    r1 = rec(d, first_score=27, total=30, session_id="", message_id="")
    r2 = rec(d, first_score=27, total=30, session_id="", message_id="")
    check(r1["total_awarded"] == 5, r1)
    check(r2["duplicate"] is True or r2["total_awarded"] == 0, r2)
    check(d["children"]["Joy"]["balance"] == 5, "tuple dedupe")


def test_ian_separate_from_joy() -> None:
    d = fresh()
    rec(d, name="Joy", round_label="DAY 33", first_score=30, total=30, session_id="j")
    rec(d, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="i")
    check(d["children"]["Joy"]["balance"] == 8, "Joy 8")
    check(d["children"]["Ian"]["balance"] == 8, "Ian 8")
    # same round name different child is fine; daily caps are per child
    rec(d, name="Ian", round_label="DAY 33", first_score=24, total=30, session_id="i2")
    check(d["children"]["Ian"]["balance"] == 13, "Ian can also do DAY 33")


def test_spend_units_and_cap() -> None:
    d = fresh()
    rec(d, first_score=30, total=30, session_id="s1")  # 8 credits = 16 min worth, but spend in 5s
    # 8 credits can only spend 5 (10 min)
    bad = L.spend_credits(d, name="Joy", game_min=16, day="2026-12-07", time="12:00")
    check(bad["ok"] is False, f"16 min not a 10-min step: {bad}")
    badu = L.spend_credits(d, name="Joy", won=400, day="2026-12-07", time="12:00")
    check(badu["ok"] is False, "400 won not a 500 step")

    # give enough credits to test the 30-min cap: need 15 credits for 30 min, plus more
    L.adjust_credits(d, name="Joy", credits=20, note="test top-up", day="2026-12-07", time="12:01")
    # balance is 8+20=28
    ok = L.spend_credits(d, name="Joy", game_min=20, day="2026-12-07", time="12:02")
    check(ok["ok"] is True and ok["credits"] == 10 and ok["won"] == 1000, ok)
    check(d["children"]["Joy"]["balance"] == 18, d["children"]["Joy"])
    # 20 already used, 10 left; 20 more should fail cap
    cap = L.spend_credits(d, name="Joy", game_min=20, day="2026-12-07", time="12:03")
    check(cap["ok"] is False and "30분" in cap["reason"], cap)
    ok2 = L.spend_credits(d, name="Joy", won=500, day="2026-12-07", time="12:04")
    check(ok2["ok"] is True and ok2["game_min"] == 10, ok2)
    # now 30 min used
    cap2 = L.spend_credits(d, name="Joy", game_min=10, day="2026-12-07", time="12:05")
    check(cap2["ok"] is False, cap2)
    # next day ok
    ok3 = L.spend_credits(d, name="Joy", game_min=10, day="2026-12-08", time="09:00")
    check(ok3["ok"] is True, ok3)


def test_cannot_go_below_zero() -> None:
    d = fresh()
    rec(d, first_score=24, total=30, session_id="z1")  # 5 credits
    sp = L.spend_credits(d, name="Joy", game_min=20, day="2026-12-07", time="13:00")
    check(sp["ok"] is False and "잔액" in sp["reason"], sp)
    check(d["children"]["Joy"]["balance"] == 5, "unchanged")
    ok = L.spend_credits(d, name="Joy", game_min=10, day="2026-12-07", time="13:01")
    check(ok["ok"] is True and d["children"]["Joy"]["balance"] == 0, ok)
    adj = L.adjust_credits(d, name="Joy", credits=-5, note="too much", day="2026-12-07", time="13:02")
    check(adj["ok"] is False and d["children"]["Joy"]["balance"] == 0, adj)


def test_cli_roundtrip() -> None:
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "ledger.json"
        path.write_text(json.dumps(fresh(), ensure_ascii=False), encoding="utf-8")
        rc = L.main(
            [
                "--ledger",
                str(path),
                "record",
                "--round",
                "DAY 33",
                "--name",
                "Joy",
                "--first-score",
                "27",
                "--total",
                "30",
                "--attempts",
                "3",
                "--finished-at",
                "2026-12-07 11:14",
                "--session-id",
                "cli-sess",
                "--message-id",
                "cli-msg",
            ]
        )
        check(rc == 0, f"cli rc {rc}")
        data = json.loads(path.read_text(encoding="utf-8"))
        check(data["children"]["Joy"]["balance"] == 5, data["children"])
        rc2 = L.main(
            [
                "--ledger",
                str(path),
                "record",
                "--round",
                "DAY 33",
                "--name",
                "Joy",
                "--first-score",
                "27",
                "--total",
                "30",
                "--session-id",
                "cli-sess",
                "--message-id",
                "cli-msg-2",
            ]
        )
        check(rc2 == 0, "duplicate record still exits 0")
        data = json.loads(path.read_text(encoding="utf-8"))
        check(data["children"]["Joy"]["balance"] == 5, "cli dedupe")
        rc3 = L.main(["--ledger", str(path), "show", "--name", "Joy"])
        check(rc3 == 0, "show")


def _two_rounds_done(d, day1="2026-12-01", day2="2026-12-02"):
    rec(d, round_label="DAY 33", first_score=27, total=30, session_id="n33", day=day1)
    rec(d, round_label="DAY 34", first_score=27, total=30, session_id="n34", day=day2)


def test_new_round_earns_even_when_review_exists() -> None:
    d = fresh()
    _two_rounds_done(d)
    # 12-03: DAY 35 is brand new -> earns normally
    r = rec(d, round_label="DAY 35", first_score=24, total=30, session_id="n35", day="2026-12-03")
    check(r["kind"] == "new" and r["total_awarded"] == 5, r)


def test_non_assigned_review_earns_zero() -> None:
    d = fresh()
    _two_rounds_done(d)  # DAY 33 last 12-01 (oldest), DAY 34 last 12-02
    check(L.assigned_review(d, "Joy", "2026-12-03", KID_ROUNDS["Joy"]) == "DAY 33", "assigned DAY 33")
    before = d["children"]["Joy"]["balance"]
    r = rec(d, round_label="DAY 34", first_score=30, total=30, session_id="r34", day="2026-12-03")
    check(r["kind"] == "practice" and r["total_awarded"] == 0, f"past-round practice: {r}")
    check(r["assigned_review"] == "DAY 33", r)
    check(d["children"]["Joy"]["balance"] == before, "balance unchanged")
    check(r["used_round_slot"] is True and r["used_reward_slot"] is False, r)
    check("연습" in d["entries"][-1]["note"], d["entries"][-1]["note"])
    # even the assigned *named* round is practice if taken on its own quiz page
    r2 = rec(d, round_label="DAY 33", first_score=30, total=30, session_id="r33", day="2026-12-03")
    check(r2["kind"] == "practice" and r2["total_awarded"] == 0, r2)


def test_assigned_review_earns() -> None:
    d = fresh()
    _two_rounds_done(d)
    before = d["children"]["Joy"]["balance"]
    r = rec(d, round_label="오늘의 복습", first_score=20, total=20, session_id="a33", day="2026-12-03")
    check(r["kind"] == "review" and r["total_awarded"] == 8, f"perfect today review: {r}")
    check(r["assigned_review"] == "DAY 33", r)
    check(d["children"]["Joy"]["balance"] == before + 8, "balance +8")
    check(any(e.get("assigned") == "DAY 33" and e["type"] == "earn" for e in d["entries"]), "stores assigned")
    # below 90% on today's review: 0, but it still counts as that label's day slot
    d2 = fresh()
    _two_rounds_done(d2)
    r = rec(d2, round_label="오늘의 복습", first_score=17, total=20, session_id="a33b", day="2026-12-03")
    check(r["total_awarded"] == 0 and r["used_reward_slot"] is False, r)
    check("90%" in (r["reason"] or ""), r["reason"])
    r2 = rec(d2, round_label="오늘의 복습", first_score=20, total=20, session_id="a33c", day="2026-12-03")
    check(r2["total_awarded"] == 0, "locked after a fail")


def test_rotation_advances() -> None:
    d = fresh()
    labels = KID_ROUNDS["Joy"]
    rec(d, round_label="DAY 33", first_score=27, total=30, session_id="s1", day="2026-12-01")
    rec(d, round_label="DAY 34", first_score=27, total=30, session_id="s2", day="2026-12-02")
    rec(d, round_label="DAY 35", first_score=27, total=30, session_id="s3", day="2026-12-03")
    check(L.assigned_review(d, "Joy", "2026-12-04", labels) == "DAY 33", "d4 -> DAY 33")
    r = rec(d, round_label="오늘의 복습", first_score=18, total=20, session_id="s4", day="2026-12-04")
    check(r["kind"] == "review" and r["total_awarded"] == 5 and r["assigned_review"] == "DAY 33", r)
    check(L.assigned_review(d, "Joy", "2026-12-05", labels) == "DAY 34", "d5 -> DAY 34")
    rec(d, round_label="오늘의 복습", first_score=18, total=20, session_id="s5", day="2026-12-05")
    check(L.assigned_review(d, "Joy", "2026-12-06", labels) == "DAY 35", "d6 -> DAY 35")
    rec(d, round_label="오늘의 복습", first_score=20, total=20, session_id="s6", day="2026-12-06")
    check(L.assigned_review(d, "Joy", "2026-12-07", labels) == "DAY 33", "d7 wraps to DAY 33")
    # a round first taken today is never the assigned review
    d2 = fresh()
    rec(d2, round_label="DAY 33", first_score=27, total=30, session_id="x", day="2026-12-01")
    check(L.assigned_review(d2, "Joy", "2026-12-01", labels) is None, "nothing taken before day 1")
    check(L.assigned_review(d2, "Joy", "2026-12-02", labels) == "DAY 33", "only DAY 33 taken")


def test_tiebreak_lower_score_then_older_round() -> None:
    d = fresh()
    # same last date; DAY 34 had a lower score -> assigned
    rec(d, round_label="DAY 33", first_score=27, total=30, session_id="t1", day="2026-12-01")
    rec(d, round_label="DAY 34", first_score=21, total=30, session_id="t2", day="2026-12-01")
    check(L.assigned_review(d, "Joy", "2026-12-02", KID_ROUNDS["Joy"]) == "DAY 34", "lower score wins")
    # equal ratio -> older round (earlier in config) wins
    d2 = fresh()
    rec(d2, round_label="DAY 34", first_score=27, total=30, session_id="u1", day="2026-12-01")
    rec(d2, round_label="DAY 33", first_score=27, total=30, session_id="u2", day="2026-12-01")
    check(L.assigned_review(d2, "Joy", "2026-12-02", KID_ROUNDS["Joy"]) == "DAY 33", "older round wins")


def test_assignment_frozen_within_day() -> None:
    d = fresh()
    _two_rounds_done(d)
    # today: do the assigned DAY 33 first, then DAY 34 (not assigned today)
    rec(d, round_label="오늘의 복습", first_score=18, total=20, session_id="f1", day="2026-12-03")
    check(L.assigned_review(d, "Joy", "2026-12-03", KID_ROUNDS["Joy"]) == "DAY 33", "still DAY 33 all day")
    r = rec(d, round_label="DAY 34", first_score=30, total=30, session_id="f2", day="2026-12-03")
    check(r["total_awarded"] == 0 and r["kind"] == "practice", r)


def test_review_uses_round_slot_not_reward_slot() -> None:
    d = fresh()
    _two_rounds_done(d)
    rec(d, round_label="DAY 34", first_score=30, total=30, session_id="p1", day="2026-12-03")  # practice, 0
    # both reward slots are still free: 오늘의 복습 + a new round
    r1 = rec(d, round_label="오늘의 복습", first_score=18, total=20, session_id="p2", day="2026-12-03")
    r2 = rec(d, round_label="DAY 35", first_score=24, total=30, session_id="p3", day="2026-12-03")
    check(r1["total_awarded"] == 5 and r2["total_awarded"] == 5, (r1, r2))


def test_today_review_earns_once_per_day_and_counts_toward_cap() -> None:
    d = fresh()
    _two_rounds_done(d)
    m1 = rec(d, round_label="오늘의 복습", first_score=20, total=20, session_id="m1", day="2026-12-03")
    check(m1["kind"] == "review" and m1["total_awarded"] == 8, m1)
    m2 = rec(d, round_label="오늘의복습", first_score=20, total=20, session_id="m2", day="2026-12-03")
    check(m2["total_awarded"] == 0, f"review twice same day: {m2}")
    # review + new round = two rewards; a third is blocked
    new = rec(d, round_label="DAY 35", first_score=30, total=30, session_id="m4", day="2026-12-03")
    check(new["total_awarded"] == 8, new)
    extra = rec(d, round_label="DAY 36", first_score=30, total=30, session_id="m5x", day="2026-12-03",
                kid_rounds=KID_ROUNDS["Joy"] + ["DAY 36"])
    check(extra["total_awarded"] == 0 and "2회" in extra["reason"], extra)
    # next day review earns again
    m3 = rec(d, round_label="오늘의 복습", first_score=18, total=20, session_id="m6", day="2026-12-04")
    check(m3["total_awarded"] == 5, m3)
    # failing review locks the label for the day without using a reward slot
    d2 = fresh()
    _two_rounds_done(d2)
    f = rec(d2, round_label="오늘의 복습", first_score=10, total=20, session_id="mf1", day="2026-12-03")
    check(f["total_awarded"] == 0 and f["used_reward_slot"] is False, f)
    f2 = rec(d2, round_label="오늘의 복습", first_score=20, total=20, session_id="mf2", day="2026-12-03")
    check(f2["total_awarded"] == 0, f2)


def test_today_review_needs_past_round() -> None:
    d = fresh()
    r = rec(d, name="Ian", round_label="오늘의 복습", first_score=20, total=20, session_id="i0",
            day="2026-12-03", kid_rounds=["Unit 15"])
    check(r["total_awarded"] == 0 and d["entries"] == [], r)
    check("이전에 본 시험" in r["reason"], r["reason"])
    # After Unit 15 is taken, 오늘의 복습 opens even with only one past round
    rec(d, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="i1",
        day="2026-12-02", kid_rounds=["Unit 15"])
    r2 = rec(d, name="Ian", round_label="오늘의 복습", first_score=25, total=25, session_id="i2",
             day="2026-12-03", kid_rounds=["Unit 15"])
    check(r2["kind"] == "review" and r2["total_awarded"] == 8, r2)
    check(r2["assigned_review"] == "Unit 15", r2)


def test_today_review_threshold_90() -> None:
    check(L.new_needed(22) == 17 and L.new_needed(25) == 20 and L.new_needed(13) == 10, "floor 0.8")
    check(L.qualifies(24, 30) is True and L.qualifies(23, 30) is False, "new 80% of 30")
    check(L.qualifies(17, 22) is True and L.qualifies(16, 22) is False, "new 80% floor of 22")
    check(L.qualifies(20, 25) is True and L.qualifies(19, 25) is False, "new 80% of 25")
    check(L.review_needed(25) == 22 and L.review_needed(20) == 18 and L.review_needed(10) == 9, "floor 0.9")
    check(L.qualifies(18, 20, review=True) is True and L.qualifies(17, 20, review=True) is False, "review 90% of 20")
    check(L.qualifies(22, 25, review=True) is True and L.qualifies(21, 25, review=True) is False, "review 90% floor of 25")
    check(L.qualifies(27, 30, review=True) is True and L.qualifies(26, 30, review=True) is False, "review 90% of 30")
    d = fresh()
    _two_rounds_done(d)
    mid = rec(d, round_label="오늘의 복습", first_score=18, total=20, session_id="t90", day="2026-12-03")
    check(mid["total_awarded"] == 5 and mid["bonus"] == 0, mid)
    d25 = fresh()
    _two_rounds_done(d25)
    fail25 = rec(d25, round_label="오늘의 복습", first_score=21, total=25, session_id="t25f", day="2026-12-03")
    check(fail25["total_awarded"] == 0 and fail25["used_reward_slot"] is False, fail25)
    d25b = fresh()
    _two_rounds_done(d25b)
    pass25 = rec(d25b, round_label="오늘의 복습", first_score=22, total=25, session_id="t25p", day="2026-12-03")
    check(pass25["total_awarded"] == 5 and pass25["bonus"] == 0, pass25)
    # a new round still uses 80%
    d2 = fresh()
    r = rec(d2, round_label="DAY 33", first_score=24, total=30, session_id="n80")
    check(r["kind"] == "new" and r["total_awarded"] == 5, r)


def test_historical_mix_is_harmless() -> None:
    d = fresh()
    _two_rounds_done(d)
    r = rec(d, round_label="섞어 풀기", first_score=20, total=20, session_id="hx", day="2026-12-03")
    check(r["kind"] == "mix" and r["total_awarded"] == 0, r)
    check(d["children"]["Joy"]["balance"] == 10, "no mix credits")  # 5+5 from the two new rounds
    # today's review can still earn the same day
    r2 = rec(d, round_label="오늘의 복습", first_score=20, total=20, session_id="hx2", day="2026-12-03")
    check(r2["total_awarded"] == 8, r2)


def test_wrong_words_stored() -> None:
    d = fresh()
    r = rec(d, first_score=27, total=30, session_id="w1", wrong_words="mayor, 'union', 없음")
    e = [x for x in d["entries"] if x["type"] == "earn"][0]
    check(e["wrong_words"] == ["mayor", "'union'"], e)
    check(e["total"] == 30 and e["kind"] == "new", e)
    r = rec(d, round_label="DAY 34", first_score=30, total=30, session_id="w2", wrong_words="없음")
    e2 = [x for x in d["entries"] if x.get("round") == "DAY 34" and x["type"] == "earn"][0]
    check(e2["wrong_words"] == [], e2)
    check(L.parse_wrong_words("a,b; c\nd, a") == ["a", "b", "c", "d"], "parse")


def _pool():
    pool = []
    for label, words in (("DAY 33", ["a1", "a2", "a3", "a4", "a5", "a6", "a7", "a8", "a9", "a10",
                                      "a11", "a12", "a13", "a14", "a15"]),
                         ("DAY 34", ["b1", "b2", "b3", "b4", "b5", "b6", "b7", "b8", "b9", "b10",
                                      "b11", "b12", "b13", "b14", "b15"])):
        for w in words:
            pool.append({"english": w, "korean": w + "뜻", "round": label})
    return pool


def test_review_plan_deterministic_and_weighted() -> None:
    labels = ["DAY 33", "DAY 34"]
    pool = _pool()  # 15 + 15; assigned DAY 33 has 15 (<20) so all 15 + 5 others
    d = fresh()
    rec(d, round_label="DAY 33", first_score=20, total=30, session_id="p1", day="2026-12-01",
        wrong_words="a1,a2,a3,a4,a5", kid_rounds=labels)
    rec(d, round_label="DAY 34", first_score=27, total=30, session_id="p2", day="2026-12-02",
        wrong_words="b1,b2,b3,b4,b5", kid_rounds=labels)
    day = "2026-12-03"
    check(L.assigned_review(d, "Joy", day, labels) == "DAY 33", "core is DAY 33")
    a = L.review_plan(d, "Joy", day, labels, pool)
    b = L.review_plan(d, "Joy", day, labels, pool)
    check([w["english"] for w in a] == [w["english"] for w in b], "same day -> same set")
    check(len(a) == 20 and len({w["english"] for w in a}) == 20, "20 unique words")
    from_assigned = [w for w in a if w["round"] == "DAY 33"]
    from_other = [w for w in a if w["round"] == "DAY 34"]
    check(len(from_assigned) == 15 and len(from_other) == 5, (len(from_assigned), len(from_other)))
    # one past round: all of that round, no mix-in
    d1 = fresh()
    rec(d1, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="u1",
        day="2026-12-01", kid_rounds=["Unit 15"])
    ian_pool = [{"english": f"u{i}", "korean": "뜻", "round": "Unit 15"} for i in range(25)]
    only = L.review_plan(d1, "Ian", "2026-12-02", ["Unit 15"], ian_pool)
    check(len(only) == 25 and all(w["round"] == "Unit 15" for w in only), len(only))
    # 70/30 when assigned has >= 20
    big = []
    for label, prefix, n in (("DAY 33", "a", 25), ("DAY 34", "b", 25)):
        for i in range(1, n + 1):
            big.append({"english": f"{prefix}{i}", "korean": f"{prefix}{i}뜻", "round": label})
    plan70 = L.review_plan(d, "Joy", day, labels, big)
    n33 = sum(1 for w in plan70 if w["round"] == "DAY 33")
    n34 = sum(1 for w in plan70 if w["round"] == "DAY 34")
    check(len(plan70) == 20 and n33 == 14 and n34 == 6, (len(plan70), n33, n34))
    other = L.review_plan(d, "Joy", "2026-12-04", labels, big)
    check([w["english"] for w in plan70] != [w["english"] for w in other], "different day")
    # wrong words from the *other* round are preferred in the mix-in slots
    hits = 0
    runs = 60
    for i in range(runs):
        plan = L.review_plan(d, "Joy", f"2027-01-{(i % 28) + 1:02d}-{i}", labels, big)
        others = [w["english"] for w in plan if w["round"] == "DAY 34"]
        hits += sum(1 for w in others if w in {"b1", "b2", "b3", "b4", "b5"})
    # 5 of 25 others, 6 slots -> chance 1.2 per run; weighting should beat that clearly
    check(hits / runs > 2.0, f"wrong others weighted: {hits / runs:.2f} per run")
    # entries from the test day itself must not change the day's set (frozen)
    d2 = json.loads(json.dumps(d))
    L.record_result(d2, name="Joy", round_label="DAY 34", first_score=30, total=30, attempts=1,
                    day=day, time="09:00", session_id="later", wrong_words="b6,b7", kid_rounds=labels)
    c = L.review_plan(d2, "Joy", day, labels, pool)
    check([w["english"] for w in a] == [w["english"] for w in c], "frozen during the day")
    # no assignment -> empty plan
    check(L.review_plan(fresh(), "Joy", day, labels, pool) == [], "no past rounds")


def test_js_parity_with_node() -> None:
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    import credit_js

    labels = ["DAY 33", "DAY 34", "DAY 35"]
    pool = _pool()
    pool += [{"english": "c%d" % i, "korean": "c", "round": "DAY 35"} for i in range(1, 16)]
    d = fresh()
    rec(d, round_label="DAY 33", first_score=21, total=30, session_id="j1", day="2026-12-01",
        wrong_words="a1,a2,a3", kid_rounds=labels)
    rec(d, round_label="DAY 34", first_score=27, total=30, session_id="j2", day="2026-12-01",
        wrong_words="b4", kid_rounds=labels)
    rec(d, round_label="DAY 35", first_score=24, total=30, session_id="j3", day="2026-12-02",
        wrong_words="c1,c2", kid_rounds=labels)
    rec(d, round_label="오늘의 복습", first_score=15, total=20, session_id="j4", day="2026-12-03",
        wrong_words="a1,c3", kid_rounds=labels)
    days = ["2026-12-02", "2026-12-03", "2026-12-04", "2026-12-09", "2027-02-28"]
    script = (
        "const entries = " + json.dumps(d["entries"], ensure_ascii=False) + ";\n"
        "const pool = " + json.dumps(pool, ensure_ascii=False) + ";\n"
        "const labels = " + json.dumps(labels) + ";\n"
        + credit_js.CREDIT_JS +
        "const out = [];\n"
        "for (const day of " + json.dumps(days) + ") {\n"
        "  out.push({day, review: creditAssignedReview(entries, 'Joy', day, labels),\n"
        "    plan: creditReviewPlan(pool, labels, entries, 'Joy', day, 20).map(w => w.english)});\n"
        "}\n"
        "console.log(JSON.stringify(out));\n"
    )
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "parity.js"
        f.write_text(script, encoding="utf-8")
        res = subprocess.run([node, str(f)], capture_output=True, text=True, timeout=30)
    check(res.returncode == 0, res.stderr)
    js = json.loads(res.stdout)
    for row in js:
        day = row["day"]
        py_review = L.assigned_review(d, "Joy", day, labels)
        py_plan = [w["english"] for w in L.review_plan(d, "Joy", day, labels, pool)]
        check(row["review"] == py_review, f"{day}: review js={row['review']} py={py_review}")
        check(row["plan"] == py_plan, f"{day}: plan differs\n js={row['plan']}\n py={py_plan}")



def test_wrong_words_strips_choice_marker() -> None:
    check(L.parse_wrong_words("policy(선택), union, assume (선택)") == ["policy", "union", "assume"], "strip")
    check(L.parse_wrong_words("없음") == [], "없음")
    check(L.bare_word("policy(선택)") == "policy", "bare")
    # stored in the ledger without the marker, so mix weighting still hits the English word
    d = fresh()
    rec(d, first_score=27, total=30, session_id="mk", wrong_words="mayor(선택), union")
    e = [x for x in d["entries"] if x["type"] == "earn"][0]
    check(e["wrong_words"] == ["mayor", "union"], e)


def test_review_format_ratio_and_distractors() -> None:
    check(L.choice_count(20) == 6 and L.choice_count(30) == 9 and L.choice_count(25) == 8, "30%")
    check(L.choice_count(0) == 0 and L.choice_count(1) == 0 and L.choice_count(2) == 1, "tiny")
    pool = _pool()
    day = "2026-12-10"
    a = L.assign_review_format(pool[:], pool, "Joy", day, "DAY 33")
    b = L.assign_review_format(pool[:], pool, "Joy", day, "DAY 33")
    check([ (w["english"], w["qtype"], w.get("choices")) for w in a ] ==
          [ (w["english"], w["qtype"], w.get("choices")) for w in b ], "deterministic")
    n_choice = sum(1 for w in a if w["qtype"] == "choice")
    check(n_choice == L.choice_count(len(pool)), f"count {n_choice}")
    # not all choice items bunched at the start or end in original order
    flags = [1 if w["qtype"] == "choice" else 0 for w in a]
    bunched = flags[:n_choice] == [1] * n_choice or flags[-n_choice:] == [1] * n_choice
    # over one seed it might bunch; check several days and require most are interleaved
    bunched_days = 0
    for i in range(12):
        plan = L.assign_review_format(pool[:], pool, "Joy", f"2026-12-{10+i:02d}", "오늘의 복습")
        fl = [1 if w["qtype"] == "choice" else 0 for w in plan]
        nc = sum(fl)
        if fl[:nc] == [1] * nc or fl[-nc:] == [1] * nc:
            bunched_days += 1
    check(bunched_days <= 3, f"too often grouped: {bunched_days}/12")
    for w in a:
        if w["qtype"] != "choice":
            continue
        ch = w["choices"]
        check(w["korean"] in ch, "correct present")
        check(len(ch) == len(set(ch)), f"unique {ch}")
        check(len(ch) == 4, f"4 choices {ch}")
        # same-round preference: all 3 distractors from the same round when possible
        others = [c for c in ch if c != w["korean"]]
        same_meanings = {x["korean"] for x in pool if x["round"] == w["round"] and x["english"] != w["english"]}
        check(all(c in same_meanings for c in others), f"prefer same round: {w['english']} {others}")
    other_day = L.assign_review_format(pool[:], pool, "Joy", "2026-12-28", "DAY 33")
    check([w["qtype"] for w in a] != [w["qtype"] for w in other_day] or
          [w.get("choices") for w in a] != [w.get("choices") for w in other_day], "day seed changes")
    # retry keeps type: the objects themselves carry qtype/choices
    retry = [dict(w) for w in a if w["qtype"] == "choice"][:3]
    check(all(w["qtype"] == "choice" and w["choices"] == a[[x["english"] for x in a].index(w["english"])]["choices"] for w in retry), "retry same type")


def test_review_format_js_parity() -> None:
    import shutil, subprocess, tempfile, json as _json
    from pathlib import Path as P
    node = shutil.which("node")
    if not node:
        print("        (node not found, skipping)")
        return
    import credit_js
    pool = _pool()
    days = ["2026-12-10", "2026-12-11", "2026-12-25"]
    py = {}
    for day in days:
        plan = L.assign_review_format(pool[:], pool, "Joy", day, "오늘의 복습")
        py[day] = [{"english": w["english"], "qtype": w["qtype"], "choices": w.get("choices"), "korean": w["korean"]} for w in plan]
    script = (
        "const pool = " + _json.dumps(pool, ensure_ascii=False) + ";\n"
        + credit_js.CREDIT_JS +
        "const days = " + _json.dumps(days) + ";\n"
        "const out = {};\n"
        "for (const day of days) {\n"
        "  const plan = creditAssignReviewFormat(pool, pool, 'Joy', day, '오늘의 복습');\n"
        "  out[day] = plan.map(w => ({english: w.english, qtype: w.qtype, choices: w.choices || null, korean: w.korean}));\n"
        "}\n"
        "console.log(JSON.stringify(out));\n"
    )
    with tempfile.TemporaryDirectory() as td:
        f = P(td) / "fmt.js"
        f.write_text(script, encoding="utf-8")
        res = subprocess.run([node, str(f)], capture_output=True, text=True, timeout=30)
    check(res.returncode == 0, res.stderr or res.stdout)
    js = _json.loads(res.stdout)
    for day in days:
        check(js[day] == py[day], f"{day} js/py differ\n js={js[day][:3]}\n py={py[day][:3]}")




def test_lifetime_earned_and_milestones() -> None:
    check(L.box_step() == 300, L.box_step())
    check(L.milestones_up_to(0) == [] and L.milestones_up_to(299) == [] and L.milestones_up_to(300) == [300], "up to")
    check(L.milestones_up_to(600) == [300, 600] and L.next_milestone(0) == 300 and L.next_milestone(300) == 600, "next")
    check(L.milestones_crossed(299, 300) == [300], "cross 300")
    check(L.milestones_crossed(300, 305) == [], "already at 300")
    check(L.milestones_crossed(296, 304) == [300], "296+8")
    check(L.milestones_crossed(596, 604) == [600], "596+8")
    check(L.milestones_crossed(295, 605) == [300, 600], "jump two")
    d = fresh()
    # 12 perfect *new* rounds on different days = 8*12 = 96
    labels = ["DAY 33", "DAY 34", "DAY 35"]
    extra = [f"DAY {i+1:02d}" for i in range(12)]
    for i in range(12):
        rec(d, name="Joy", round_label=extra[i], first_score=30, total=30,
            session_id=f"ms-{i}", day=f"2026-11-{i+1:02d}", kid_rounds=labels + extra)
    check(L.lifetime_earned(d, "Joy") == 96, L.lifetime_earned(d, "Joy"))
    # spend should not reduce lifetime earned
    L.spend_credits(d, name="Joy", game_min=10, day="2026-12-01", time="12:00")
    check(L.lifetime_earned(d, "Joy") == 96, "spend ignored")
    L.adjust_credits(d, name="Joy", credits=20, note="gift", day="2026-12-01", time="12:01")
    check(L.lifetime_earned(d, "Joy") == 96, "adjust ignored")
    # seed 200 more lifetime (not a spend/adjust) so 96+200=296, then a 5-credit award crosses 300
    L.add_entry(d, name="Joy", typ="earn", credits=200, note="seed", day="2026-12-01", time="10:00")
    check(L.lifetime_earned(d, "Joy") == 296, L.lifetime_earned(d, "Joy"))
    r = rec(d, name="Joy", round_label="DAY 34", first_score=24, total=30,
            session_id="ms-cross", day="2026-12-02", kid_rounds=labels)
    check(r["total_awarded"] == 5, r)
    check(r["lifetime_earned"] == 301, r)
    check(r["milestone_reached"] == 300, r)
    check(r["milestones_reached"] == [300], r)
    check(r["milestone_reward"] == "다이소 또는 올리브영 5천원권", r)
    # next award does not re-cross 300
    r2 = rec(d, name="Joy", round_label="DAY 35", first_score=30, total=30,
             session_id="ms-after", day="2026-12-03", kid_rounds=labels)
    check(r2["lifetime_earned"] == 309 and r2["milestone_reached"] is None and r2["milestone_reward"] is None, r2)
    # Ian independent
    check(L.lifetime_earned(d, "Ian") == 0, "ian")
    # TEST has milestone fields but ignored
    r3 = rec(d, name="TEST", first_score=30, total=30, session_id="tms")
    check(r3["ignored"] is True and r3["milestone_reached"] is None and r3["milestone_reward"] is None, r3)


def test_box_given_and_unclaimed() -> None:
    check(L.box_reward("Joy") == "다이소 또는 올리브영 5천원권", L.box_reward("Joy"))
    check(L.box_reward("Ian", short=True) == "포켓몬 카드 3팩", L.box_reward("Ian", short=True))
    d = fresh()
    L.add_entry(d, name="Ian", typ="earn", credits=300, note="seed", day="2026-12-01", time="10:00")
    check(L.lifetime_earned(d, "Ian") == 300, L.lifetime_earned(d, "Ian"))
    check(L.unclaimed_boxes(d, "Ian") == [(300, "포켓몬 카드 확장팩 3팩")], L.unclaimed_boxes(d, "Ian"))
    text = L.format_show(d, "Ian")
    check("다음 보석 상자(포켓몬 카드 3팩) 600까지 300" in text, text)
    check("미수령 보석 상자: 300 (포켓몬 카드 확장팩 3팩)" in text, text)
    bal = int(d["children"]["Ian"]["balance"])
    r = L.mark_box_given(d, name="Ian", milestone=300, day="2026-12-07", time="14:00")
    check(r["ok"] is True and not r.get("already"), r)
    check(int(d["children"]["Ian"]["balance"]) == bal, "balance unchanged")
    check(L.lifetime_earned(d, "Ian") == 300, "lifetime unchanged")
    check(L.unclaimed_boxes(d, "Ian") == [], L.unclaimed_boxes(d, "Ian"))
    text2 = L.format_show(d, "Ian")
    check("미수령 보석 상자: 없음" in text2, text2)
    r2 = L.mark_box_given(d, name="Ian", milestone=300, day="2026-12-07", time="14:01")
    check(r2.get("duplicate") is True or r2.get("already") is True, r2)
    r3 = L.mark_box_given(d, name="Ian", milestone=600, day="2026-12-07", time="14:02")
    check(r3["ok"] is False and "아직" in (r3.get("reason") or ""), r3)
    r4 = L.mark_box_given(d, name="Ian", milestone=100, day="2026-12-07", time="14:03")
    check(r4["ok"] is False and "300" in (r4.get("reason") or ""), r4)
    # a box_given entry must not look like an earn in lifetime or daily cap
    check(L.rewarded_rounds_today(d, "Ian", "2026-12-07") == [], "box is not a rewarded test")


def test_dedupe_message_id_across_names() -> None:
    d = fresh()
    r1 = rec(
        d, name="Ian", round_label="Unit 15", first_score=25, total=25,
        session_id="s-ian", message_id="mid-shared",
    )
    check(r1["total_awarded"] == 8, r1)
    r2 = rec(
        d, name="Joy", round_label="Unit 15", first_score=25, total=25,
        session_id="s-joy", message_id="mid-shared",
    )
    check(r2.get("duplicate") is True, r2)
    check(d["children"]["Joy"]["balance"] == 0, "Joy must not be credited")
    check(d["children"]["Ian"]["balance"] == 8, "Ian stays at 8")


def test_skip_blocks_later_record() -> None:
    d = fresh()
    L.add_entry(
        d, name="system", typ="skip", credits=0,
        note="localhost test, do not credit",
        day="2026-12-07", time="13:59",
        session_id="fixture-session_id-007",
        message_id="fixture-message_id-000",
    )
    check("system" not in d["children"], "skip must not create a child")
    for name in ("Joy", "Ian"):
        r = rec(
            d, name=name, round_label="Unit 15", first_score=25, total=25,
            session_id="fixture-session_id-007",
            message_id="fixture-message_id-000",
        )
        check(r.get("duplicate") is True, (name, r))
        check(d["children"][name]["balance"] == 0, name + " not credited")


def test_record_from_finish_email_fields() -> None:
    # A first-try perfect sends only the 완료 email, which already carries first_score.
    d = fresh()
    r = rec(
        d, name="Ian", round_label="Unit 15", first_score=25, total=25,
        attempts=1, day="2026-12-07", time="13:59",
        session_id="fin-only", message_id="mid-fin",
        wrong_words=[],
    )
    check(r.get("duplicate") is not True and r["total_awarded"] == 8, r)
    check(r["first_score"] == "25/25", r)


def test_quiz_name_locked_to_kid() -> None:
    site = Path(__file__).resolve().parent
    unit = (site / "quizzes" / "unit15.html").read_text(encoding="utf-8")
    check('"kid":"Ian"' in unit or '"kid": "Ian"' in unit, "unit15 should be assigned to Ian")
    check("function assignedName()" in unit, "assignedName missing")
    check("const assigned = assignedName();" in unit, "queryName must prefer assigned name")
    # A kid-assigned page must not expose a hidden/overridable name input
    # whose value can be preset from ?name= or autofill.
    check('hidden.id = "nameInput"' not in unit, "hidden name input should not be built")
    check("assignedName() || state.name" in unit or "assignedName() || state.name" in unit, "payload uses assigned name")
    joy = (site / "quizzes" / "day33.html").read_text(encoding="utf-8")
    check('"kid":"Joy"' in joy or '"kid": "Joy"' in joy, "day33 should be assigned to Joy")
    check("function assignedName()" in joy, "assignedName missing on Joy quiz")




def test_void_clears_lifetime_and_daily_slot() -> None:
    d = fresh()
    r = rec(
        d, name="Joy", round_label="DAY 33", first_score=30, total=30,
        session_id="sess-void", message_id="mid-void",
    )
    check(r["total_awarded"] == 8, r)
    check(L.lifetime_earned(d, "Joy") == 8, "before void")
    check(L.rewarded_rounds_today(d, "Joy", "2026-12-07") == ["DAY 33"], "slot before")
    out = L.void_entries(d, message_id="mid-void", note="테스트 취소")
    check(out["voided"] >= 2, out)
    check(d["children"]["Joy"]["balance"] == 0, d["children"])
    check(L.lifetime_earned(d, "Joy") == 0, L.lifetime_earned(d, "Joy"))
    check(L.rewarded_rounds_today(d, "Joy", "2026-12-07") == [], "daily slot restored")
    check(L.first_round_entry_today(d, "Joy", "DAY 33", "2026-12-07") is None, "round lock cleared")
    # A voided session/message no longer blocks recording (re-record under the right round).
    r2 = rec(
        d, name="Ian", round_label="Unit 15", first_score=25, total=25,
        session_id="sess-void", message_id="mid-void",
    )
    check(not r2.get("duplicate"), r2)
    check(d["children"]["Ian"]["balance"] == 8, "re-record after void is allowed")
    # A later real result (new message) on the same day can still earn.
    r3 = rec(
        d, name="Joy", round_label="DAY 34", first_score=30, total=30,
        session_id="sess-new", message_id="mid-new",
    )
    check(r3["total_awarded"] == 8, r3)
    check(L.lifetime_earned(d, "Joy") == 8, "new result counts")
    # voiding that session again cancels the re-recorded entries too
    out2 = L.void_entries(d, message_id="mid-void")
    check(out2["voided"] >= 1, out2)
    check(d["children"]["Ian"]["balance"] == 0, "re-recorded entries voided")



def test_credit_wording_is_either_or() -> None:
    check(L.format_credit_or(8) == "800원 또는 게임 16분", L.format_credit_or(8))
    check(L.format_credit_balance(8) == "8 크레딧 (800원 또는 게임 16분)", L.format_credit_balance(8))
    d = fresh()
    rec(d, first_score=30, total=30, session_id="word-1")
    text = L.format_show(d)
    check("8 크레딧 (800원 또는 게임 16분)" in text, text)
    head = text.split("최근 기록")[0]
    check(" = " not in head, head)
    r = L.spend_credits(d, name="Joy", game_min=10, day="2026-12-07", time="12:00")
    check(r["ok"] is True, r)
    check("500원 또는 게임 10분" in r["reason"] and " = " not in r["reason"], r["reason"])
    notes = [e["note"] for e in d["entries"] if e["type"] == "spend"]
    check(notes and "또는" in notes[0] and " = " not in notes[0], notes)
    try:
        L.credits_from_spend_args(game_min=16, won=None)
        check(False, "16분 should be rejected")
    except ValueError as exc:
        msg = str(exc)
        check("또는" in msg and " = " not in msg, msg)


def test_parse_stamp_single_digit_hour() -> None:
    check(L.parse_stamp("2026-12-08 8:07") == ("2026-12-08", "08:07"), L.parse_stamp("2026-12-08 8:07"))
    check(L.parse_stamp("2026-12-08 8:07:50") == ("2026-12-08", "08:07"), "seconds")
    check(L.parse_stamp("2026-12-08 08:07") == ("2026-12-08", "08:07"), "padded")
    check(L.parse_stamp("2026-12-08") == ("2026-12-08", "00:00"), "date only")
    import ledger_sync_sheet as S
    csv_text = (
        "received_at,name,round,first_score,total,attempts,date,finished_at,session_id,event,wrong_words_first,status\n"
        "2026-12-08 8:07:50,Ian,Unit 15,23,25,1,2026-12-08 8:07,,fixture-session_id-006,first,example,new\n"
    )
    rows = S.pick_rows(S.parse_csv(csv_text))
    check(len(rows) == 1, rows)
    args = S.record_args(rows[0])
    check(args[args.index("--date") + 1] == "2026-12-08 08:07", args)


def test_voided_practice_rerecorded_as_review() -> None:
    d = fresh()
    rec(d, name="Ian", round_label="Unit 15", first_score=25, total=25, session_id="u15", day="2026-12-07")
    before_bal = d["children"]["Ian"]["balance"]
    before_life = L.lifetime_earned(d, "Ian")
    p = rec(d, name="Ian", round_label="Unit 15", first_score=24, total=25, session_id="rev-1", day="2026-12-08")
    check(p["kind"] == "practice" and p["total_awarded"] == 0, p)
    L.void_entries(d, session_id="rev-1", note="오늘의 복습으로 다시 기록")
    r = rec(d, name="Ian", round_label="오늘의 복습", first_score=24, total=25, session_id="rev-1", day="2026-12-08")
    check(not r.get("duplicate"), r)
    check(r["kind"] == "review" and r["total_awarded"] == 7, r)
    check(d["children"]["Ian"]["balance"] == before_bal + 7, d["children"])
    check(L.lifetime_earned(d, "Ian") == before_life + 7, "lifetime +7")
    # same session again is still a duplicate
    again = rec(d, name="Ian", round_label="오늘의 복습", first_score=24, total=25, session_id="rev-1", day="2026-12-08")
    check(again.get("duplicate") is True, again)
    check("오늘의 복습" in L.rewarded_rounds_today(d, "Ian", "2026-12-08"), "review uses daily slot")
    # skip markers still block
    L.void_entries(d, session_id="rev-1")
    d["entries"].append({"id": "sk", "name": "system", "type": "skip", "credits": 0, "session_id": "rev-1", "date": "2026-12-08"})
    blocked = rec(d, name="Ian", round_label="오늘의 복습", first_score=24, total=25, session_id="rev-1", day="2026-12-08")
    check(blocked.get("duplicate") is True, blocked)


if __name__ == "__main__":
    raise SystemExit(run_tests())
