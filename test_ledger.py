#!/usr/bin/env python3
"""Unit-style tests for vocab-quiz credit rules."""

from __future__ import annotations

import json
import tempfile
import traceback
from pathlib import Path

import ledger as L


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
    return L.record_result(data, **defaults)


def run_tests() -> int:
    tests = [
        test_threshold_and_bonus,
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
    ]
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
    # next day is allowed
    r2 = rec(d, first_score=30, total=30, session_id="a3", day="2026-12-08")
    check(r2["total_awarded"] == 8, f"next day should pay: {r2}")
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


if __name__ == "__main__":
    raise SystemExit(run_tests())
