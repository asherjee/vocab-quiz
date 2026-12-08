#!/usr/bin/env python3
"""Family vocab-quiz credit ledger (Asia/Seoul).

Earning is based only on a result's FIRST attempt:
  - first-attempt score >= 80% of total -> 5 credits
  - first-attempt perfect -> +3 bonus (8 total)
  - any round counts, including reviews of earlier rounds
  - per child per Seoul day: at most 2 rewarded tests
  - the same round counts only once per day, and only the FIRST submission
    of that round that day counts (later re-opens earn 0 even if better)
  - a first submission below 80% still uses up that round for the day, but
    does not use one of the 2 daily reward slots
  - name TEST is ignored entirely
  - 1차 and 완료 emails of one session are deduped by session_id, message_id,
    or (round, name, first_score, date)

Spending (dad / bot only):
  - 1 credit = 100원 = 2 minutes of game time
  - spend in 5-credit units only (500원 / 10분)
  - game time cap 30 minutes per child per Seoul day
  - balance cannot go below 0
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import uuid
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
LEDGER_PATH = ROOT / "data" / "ledger.json"
SEOUL = ZoneInfo("Asia/Seoul")

REWARD_CREDITS = 5
PERFECT_BONUS = 3
MAX_REWARDED_PER_DAY = 2
SPEND_UNIT_CREDITS = 5
WON_PER_CREDIT = 100
MIN_PER_CREDIT = 2
DAILY_GAME_MIN_CAP = 30
LEDGER_VERSION = 1


def now_seoul() -> datetime:
    return datetime.now(SEOUL)


def stamp_from_dt(dt: datetime) -> str:
    return dt.strftime("%Y-%m-%d %H:%M")


def today_seoul() -> str:
    return now_seoul().strftime("%Y-%m-%d")


def parse_stamp(value: str | None) -> tuple[str, str] | None:
    """Return (YYYY-MM-DD, HH:MM) from a Seoul stamp or date."""
    if not value:
        return None
    text = value.strip()
    if not text:
        return None
    # Allow "2026-12-07" or "2026-12-07 11:14" or "2026-12-07 11:14:00"
    m = re.match(r"^(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2})(?::\d{2})?)?$", text)
    if not m:
        raise SystemExit(f"날짜/시간 형식을 확인하세요: {value!r} (예: 2026-12-07 11:14)")
    return m.group(1), (m.group(2) or "00:00")


def resolve_when(date_value: str | None, finished_at: str | None) -> tuple[str, str]:
    """Daily rules use the first-attempt date (--date, else finished-at, else now)."""
    parsed = parse_stamp(date_value) or parse_stamp(finished_at)
    if parsed:
        return parsed
    n = now_seoul()
    return n.strftime("%Y-%m-%d"), n.strftime("%H:%M")


def parse_score(first_score: str | int, total: str | int | None) -> tuple[int, int]:
    raw = str(first_score).strip()
    m = re.match(r"^(\d+)\s*/\s*(\d+)$", raw)
    if m:
        score, tot = int(m.group(1)), int(m.group(2))
    else:
        if total is None or str(total).strip() == "":
            raise SystemExit("--first-score 와 --total 이 필요해요. 예: --first-score 27 --total 30")
        score, tot = int(raw), int(str(total).strip().split("/")[0])
    if tot <= 0:
        raise SystemExit("총 문제 수는 1 이상이어야 해요.")
    if score < 0 or score > tot:
        raise SystemExit(f"점수 {score}/{tot} 가 이상해요.")
    return score, tot


def is_test_name(name: str) -> bool:
    return name.strip().upper() == "TEST"


def empty_ledger() -> dict[str, Any]:
    return {
        "version": LEDGER_VERSION,
        "updated_at": stamp_from_dt(now_seoul()),
        "children": {
            "Joy": {"balance": 0},
            "Ian": {"balance": 0},
        },
        "entries": [],
    }


def load_ledger(path: Path | None = None) -> dict[str, Any]:
    p = path or LEDGER_PATH
    if not p.is_file():
        return empty_ledger()
    data = json.loads(p.read_text(encoding="utf-8"))
    data.setdefault("version", LEDGER_VERSION)
    data.setdefault("children", {})
    data.setdefault("entries", [])
    for child in ("Joy", "Ian"):
        data["children"].setdefault(child, {"balance": 0})
        data["children"][child].setdefault("balance", 0)
    return data


def save_ledger(data: dict[str, Any], path: Path | None = None) -> None:
    p = path or LEDGER_PATH
    p.parent.mkdir(parents=True, exist_ok=True)
    data["version"] = LEDGER_VERSION
    data["updated_at"] = stamp_from_dt(now_seoul())
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def ensure_child(data: dict[str, Any], name: str) -> dict[str, Any]:
    children = data.setdefault("children", {})
    if name not in children:
        children[name] = {"balance": 0}
    children[name].setdefault("balance", 0)
    return children[name]


def add_entry(
    data: dict[str, Any],
    *,
    name: str,
    typ: str,
    credits: int,
    note: str,
    day: str,
    time: str,
    round_label: str | None = None,
    first_score: str | None = None,
    attempts: int | None = None,
    session_id: str | None = None,
    message_id: str | None = None,
) -> dict[str, Any]:
    child = ensure_child(data, name)
    child["balance"] = int(child["balance"]) + int(credits)
    entry = {
        "id": uuid.uuid4().hex[:12],
        "datetime": f"{day} {time}",
        "date": day,
        "name": name,
        "type": typ,
        "credits": int(credits),
        "balance_after": child["balance"],
        "note": note,
    }
    if round_label:
        entry["round"] = round_label
    if first_score:
        entry["first_score"] = first_score
    if attempts is not None:
        entry["attempts"] = int(attempts)
    if session_id:
        entry["session_id"] = session_id
    if message_id:
        entry["message_id"] = message_id
    data.setdefault("entries", []).append(entry)
    return entry


def find_duplicate(
    data: dict[str, Any],
    *,
    session_id: str,
    message_id: str,
    name: str,
    round_label: str,
    first_score_label: str,
    day: str,
) -> dict[str, Any] | None:
    for e in data.get("entries", []):
        if message_id and e.get("message_id") and e["message_id"] == message_id:
            return e
        if session_id and e.get("session_id") and e["session_id"] == session_id:
            return e
        if (
            e.get("name") == name
            and e.get("round") == round_label
            and e.get("first_score") == first_score_label
            and e.get("date") == day
            and e.get("type") in {"earn", "bonus"}
        ):
            return e
    return None


def first_round_entry_today(
    data: dict[str, Any], name: str, round_label: str, day: str
) -> dict[str, Any] | None:
    for e in data.get("entries", []):
        if (
            e.get("name") == name
            and e.get("round") == round_label
            and e.get("date") == day
            and e.get("type") in {"earn", "bonus"}
        ):
            return e
    return None


def rewarded_rounds_today(data: dict[str, Any], name: str, day: str) -> list[str]:
    seen: list[str] = []
    for e in data.get("entries", []):
        if (
            e.get("name") == name
            and e.get("date") == day
            and e.get("type") == "earn"
            and int(e.get("credits") or 0) > 0
        ):
            rnd = e.get("round") or ""
            if rnd not in seen:
                seen.append(rnd)
    return seen


def qualifies(score: int, total: int) -> bool:
    return score * 10 >= total * 8


def is_perfect(score: int, total: int) -> bool:
    return total > 0 and score == total


def record_result(
    data: dict[str, Any],
    *,
    name: str,
    round_label: str,
    first_score: int,
    total: int,
    attempts: int | None = None,
    day: str,
    time: str,
    session_id: str = "",
    message_id: str = "",
) -> dict[str, Any]:
    name = name.strip()
    round_label = round_label.strip()
    session_id = (session_id or "").strip()
    message_id = (message_id or "").strip()
    score_label = f"{first_score}/{total}"
    note = f"{round_label} 1차 {score_label}"

    result: dict[str, Any] = {
        "ignored": False,
        "duplicate": False,
        "awarded": 0,
        "bonus": 0,
        "total_awarded": 0,
        "reason": "",
        "name": name,
        "round": round_label,
        "date": day,
        "first_score": score_label,
        "balance": None,
        "used_round_slot": False,
        "used_reward_slot": False,
    }

    if is_test_name(name):
        result["ignored"] = True
        result["reason"] = "이름 TEST는 무시해요."
        return result

    if not name:
        raise SystemExit("이름이 필요해요.")
    if not round_label:
        raise SystemExit("회차(--round)가 필요해요.")

    dup = find_duplicate(
        data,
        session_id=session_id,
        message_id=message_id,
        name=name,
        round_label=round_label,
        first_score_label=score_label,
        day=day,
    )
    if dup:
        result["duplicate"] = True
        result["reason"] = (
            f"이미 반영된 결과예요 (id {dup.get('id')}, "
            f"{dup.get('type')} {dup.get('credits')} / {dup.get('note')}). "
            "같은 시험 세션은 두 번 세지 않아요."
        )
        result["balance"] = int(ensure_child(data, name)["balance"])
        return result

    existing = first_round_entry_today(data, name, round_label, day)
    if existing:
        result["reason"] = (
            f"오늘({day}) {name}의 {round_label}은 이미 처음 제출이 기록돼 있어요 "
            f"({existing.get('note')}). 같은 회차는 하루에 한 번만 세고, "
            "나중에 다시 봐도 크레딧은 0이에요."
        )
        result["balance"] = int(ensure_child(data, name)["balance"])
        return result

    ensure_child(data, name)
    result["used_round_slot"] = True

    if not qualifies(first_score, total):
        add_entry(
            data,
            name=name,
            typ="earn",
            credits=0,
            note=note + " (80% 미만, 크레딧 없음)",
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
        )
        result["reason"] = (
            f"1차 {score_label}는 80% 미만이라 크레딧이 없어요. "
            f"오늘 {round_label}은 더 이상 점수를 받을 수 없지만, "
            "하루 보상 횟수(2회)는 쓰지 않았어요."
        )
        result["balance"] = int(data["children"][name]["balance"])
        return result

    rewarded = rewarded_rounds_today(data, name, day)
    if len(rewarded) >= MAX_REWARDED_PER_DAY:
        add_entry(
            data,
            name=name,
            typ="earn",
            credits=0,
            note=note + " (하루 보상 한도)",
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
        )
        result["reason"] = (
            f"1차 {score_label}는 80% 이상이지만, 오늘 보상은 이미 "
            f"{MAX_REWARDED_PER_DAY}회 받았어요 ({', '.join(rewarded)}). "
            "크레딧은 0이고, 이 회차의 오늘 첫 제출로 기록했어요."
        )
        result["balance"] = int(data["children"][name]["balance"])
        return result

    add_entry(
        data,
        name=name,
        typ="earn",
        credits=REWARD_CREDITS,
        note=note,
        day=day,
        time=time,
        round_label=round_label,
        first_score=score_label,
        attempts=attempts,
        session_id=session_id,
        message_id=message_id,
    )
    result["awarded"] = REWARD_CREDITS
    result["used_reward_slot"] = True
    reason = f"1차 {score_label}로 80% 이상이라 {REWARD_CREDITS} 크레딧을 받아요."
    if is_perfect(first_score, total):
        add_entry(
            data,
            name=name,
            typ="bonus",
            credits=PERFECT_BONUS,
            note=f"{round_label} 만점 보너스",
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
        )
        result["bonus"] = PERFECT_BONUS
        reason += f" 만점이라 보너스 {PERFECT_BONUS} 크레딧을 더 받아요."
    result["total_awarded"] = result["awarded"] + result["bonus"]
    result["reason"] = reason
    result["balance"] = int(data["children"][name]["balance"])
    return result


def game_minutes_spent_today(data: dict[str, Any], name: str, day: str) -> int:
    minutes = 0
    for e in data.get("entries", []):
        if e.get("name") == name and e.get("date") == day and e.get("type") == "spend":
            if "game_min" in e:
                minutes += int(e["game_min"])
            else:
                minutes += abs(int(e.get("credits") or 0)) * MIN_PER_CREDIT
    return minutes


def credits_from_spend_args(game_min: int | None, won: int | None) -> tuple[int, int, int]:
    """Return (credits, minutes, won). Raises ValueError on bad input."""
    if (game_min is None) == (won is None):
        raise ValueError("쓰기는 --game-min 또는 --won 중 하나만 넣으세요.")
    if game_min is not None:
        if game_min <= 0:
            raise ValueError("게임 시간은 1분보다 커야 해요.")
        if game_min % (SPEND_UNIT_CREDITS * MIN_PER_CREDIT) != 0:
            raise ValueError(
                f"게임 시간은 {SPEND_UNIT_CREDITS * MIN_PER_CREDIT}분 단위로만 쓸 수 있어요 "
                f"(5크레딧 = 500원 = 10분)."
            )
        credits = game_min // MIN_PER_CREDIT
        return credits, game_min, credits * WON_PER_CREDIT
    assert won is not None
    if won <= 0:
        raise ValueError("금액은 0보다 커야 해요.")
    unit_won = SPEND_UNIT_CREDITS * WON_PER_CREDIT
    if won % unit_won != 0:
        raise ValueError(f"금액은 {unit_won}원 단위로만 쓸 수 있어요 (5크레딧 = 500원 = 10분).")
    credits = won // WON_PER_CREDIT
    return credits, credits * MIN_PER_CREDIT, won


def spend_credits(
    data: dict[str, Any],
    *,
    name: str,
    game_min: int | None = None,
    won: int | None = None,
    day: str | None = None,
    time: str | None = None,
) -> dict[str, Any]:
    name = name.strip()
    if is_test_name(name):
        return {
            "ok": False,
            "ignored": True,
            "reason": "이름 TEST는 무시해요.",
            "balance": None,
        }
    if not name:
        raise SystemExit("이름이 필요해요.")
    try:
        credits, minutes, amount = credits_from_spend_args(game_min, won)
    except ValueError as exc:
        return {"ok": False, "reason": str(exc), "balance": int(ensure_child(data, name)["balance"])}
    day = day or today_seoul()
    time = time or now_seoul().strftime("%H:%M")
    child = ensure_child(data, name)
    balance = int(child["balance"])
    if credits > balance:
        return {
            "ok": False,
            "reason": f"잔액이 {balance} 크레딧뿐이라 {credits} 크레딧을 쓸 수 없어요.",
            "balance": balance,
            "credits": credits,
            "game_min": minutes,
            "won": amount,
        }
    already = game_minutes_spent_today(data, name, day)
    if already + minutes > DAILY_GAME_MIN_CAP:
        left = max(0, DAILY_GAME_MIN_CAP - already)
        return {
            "ok": False,
            "reason": (
                f"오늘 게임 시간은 아이마다 {DAILY_GAME_MIN_CAP}분까지예요. "
                f"{name}는 오늘 이미 {already}분을 썼고, {minutes}분을 더하면 넘어요. "
                f"남은 시간은 {left}분이에요."
            ),
            "balance": balance,
            "already_min": already,
            "game_min": minutes,
            "credits": credits,
            "won": amount,
        }
    entry = add_entry(
        data,
        name=name,
        typ="spend",
        credits=-credits,
        note=f"게임 {minutes}분 ({amount}원)",
        day=day,
        time=time,
    )
    entry["game_min"] = minutes
    entry["won"] = amount
    return {
        "ok": True,
        "reason": f"{name}의 크레딧 {credits}개를 썼어요. 게임 {minutes}분 ({amount}원).",
        "credits": credits,
        "game_min": minutes,
        "won": amount,
        "balance": int(child["balance"]),
        "already_min": already + minutes,
    }


def adjust_credits(
    data: dict[str, Any],
    *,
    name: str,
    credits: int,
    note: str,
    day: str | None = None,
    time: str | None = None,
) -> dict[str, Any]:
    name = name.strip()
    if is_test_name(name):
        return {"ok": False, "ignored": True, "reason": "이름 TEST는 무시해요.", "balance": None}
    if not name:
        raise SystemExit("이름이 필요해요.")
    if credits == 0:
        raise SystemExit("--credits 는 0이 아니어야 해요.")
    note = (note or "").strip() or "수동 조정"
    day = day or today_seoul()
    time = time or now_seoul().strftime("%H:%M")
    child = ensure_child(data, name)
    balance = int(child["balance"])
    if balance + credits < 0:
        return {
            "ok": False,
            "reason": f"잔액이 {balance} 크레딧이라 {credits} 조정을 하면 0 아래로 내려가요.",
            "balance": balance,
        }
    add_entry(
        data,
        name=name,
        typ="adjust",
        credits=credits,
        note=note,
        day=day,
        time=time,
    )
    return {
        "ok": True,
        "reason": f"{name}의 크레딧을 {credits:+d} 조정했어요 ({note}).",
        "credits": credits,
        "balance": int(child["balance"]),
        "note": note,
    }


def format_show(data: dict[str, Any], name: str | None = None) -> str:
    lines: list[str] = []
    lines.append(f"업데이트: {data.get('updated_at', '-')} (Asia/Seoul)")
    children = data.get("children", {})
    names = [name] if name else list(children.keys())
    if name and name not in children:
        lines.append(f"{name}: 기록 없음")
        return "\n".join(lines)
    for n in names:
        bal = int(children.get(n, {}).get("balance", 0))
        lines.append(
            f"{n}: {bal} 크레딧  =  {bal * WON_PER_CREDIT}원  =  게임 {bal * MIN_PER_CREDIT}분"
        )
    entries = data.get("entries", [])
    if name:
        entries = [e for e in entries if e.get("name") == name]
    recent = list(reversed(entries[-20:])) if entries else []
    lines.append("")
    lines.append("최근 기록" + (f" ({name})" if name else "") + ":")
    if not recent:
        lines.append("  (아직 없어요)")
    else:
        for e in recent:
            sign = f"{int(e.get('credits', 0)):+d}"
            lines.append(
                f"  {e.get('datetime')}  {e.get('name')}  {e.get('type')}  {sign}  {e.get('note')}"
            )
    return "\n".join(lines)


def print_result(kind: str, result: dict[str, Any]) -> None:
    print(kind)
    for k in (
        "name",
        "round",
        "date",
        "first_score",
        "awarded",
        "bonus",
        "total_awarded",
        "credits",
        "game_min",
        "won",
        "balance",
        "ignored",
        "duplicate",
        "used_round_slot",
        "used_reward_slot",
        "ok",
        "reason",
    ):
        if k in result and result[k] is not None:
            print(f"  {k}: {result[k]}")
    print("RESULT " + json.dumps(result, ensure_ascii=False, default=str))


def git_push_ledger(path: Path | None = None) -> None:
    target = path or LEDGER_PATH
    rel = str(target.relative_to(ROOT)) if target.is_relative_to(ROOT) else str(target)
    subprocess.run(["git", "add", "--", rel], cwd=ROOT, check=True)
    porcelain = subprocess.run(
        ["git", "status", "--porcelain", "--", rel],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if not porcelain:
        print("ledger.json 에 커밋할 변경이 없어요.")
        return
    subprocess.run(
        ["git", "commit", "-m", "Update credit ledger."],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(["git", "push", "origin", "HEAD"], cwd=ROOT, check=True)
    print("ledger.json 을 올렸어요.")


def cmd_record(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    score, total = parse_score(args.first_score, args.total)
    day, time = resolve_when(args.date, args.finished_at)
    # If finished-at has a time and --date was only a date, keep finished-at time
    # when both share the same day; daily rules still use first-attempt --date.
    if args.date and args.finished_at:
        d_only = parse_stamp(args.date)
        f = parse_stamp(args.finished_at)
        if d_only:
            day = d_only[0]
            time = (f[1] if f and f[0] == d_only[0] else d_only[1])
            if time == "00:00" and f:
                time = f[1]
    result = record_result(
        data,
        name=args.name,
        round_label=args.round,
        first_score=score,
        total=total,
        attempts=args.attempts,
        day=day,
        time=time,
        session_id=args.session_id or "",
        message_id=args.message_id or "",
    )
    if not result.get("ignored") and not result.get("duplicate"):
        # Save even 0-credit first submissions so the round is locked for the day.
        if result.get("used_round_slot"):
            save_ledger(data, path)
        else:
            # same-round later open: no new entry
            pass
    elif result.get("used_round_slot"):
        save_ledger(data, path)
    print_result("기록", result)
    if args.push and path == LEDGER_PATH:
        git_push_ledger(path)
    return 0


def cmd_spend(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    day, time = resolve_when(args.date, None)
    if not args.date:
        day, time = today_seoul(), now_seoul().strftime("%H:%M")
    result = spend_credits(
        data,
        name=args.name,
        game_min=args.game_min,
        won=args.won,
        day=day,
        time=time,
    )
    print_result("사용", result)
    if result.get("ok"):
        save_ledger(data, path)
        if args.push and path == LEDGER_PATH:
            git_push_ledger(path)
        return 0
    return 1


def cmd_adjust(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    day, time = today_seoul(), now_seoul().strftime("%H:%M")
    result = adjust_credits(
        data,
        name=args.name,
        credits=args.credits,
        note=args.note or "",
        day=day,
        time=time,
    )
    print_result("조정", result)
    if result.get("ok"):
        save_ledger(data, path)
        if args.push and path == LEDGER_PATH:
            git_push_ledger(path)
        return 0
    return 1


def cmd_show(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    print(format_show(data, args.name))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Vocab quiz credit ledger")
    p.add_argument("--ledger", default=str(LEDGER_PATH), help="Path to ledger.json")
    p.add_argument("--push", action="store_true", help="Commit data/ledger.json and push")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("record", help="Record a quiz result (first attempt rules)")
    r.add_argument("--round", required=True)
    r.add_argument("--name", required=True)
    r.add_argument("--first-score", required=True)
    r.add_argument("--total", default=None)
    r.add_argument("--attempts", type=int, default=None)
    r.add_argument("--date", default=None, help="First-attempt Seoul stamp or date")
    r.add_argument("--finished-at", default=None)
    r.add_argument("--session-id", default="")
    r.add_argument("--message-id", default="")
    r.set_defaults(func=cmd_record)

    s = sub.add_parser("spend", help="Spend credits on game time (dad only)")
    s.add_argument("--name", required=True)
    s.add_argument("--game-min", type=int, default=None)
    s.add_argument("--won", type=int, default=None)
    s.add_argument("--date", default=None)
    s.set_defaults(func=cmd_spend)

    a = sub.add_parser("adjust", help="Manual credit adjustment")
    a.add_argument("--name", required=True)
    a.add_argument("--credits", type=int, required=True)
    a.add_argument("--note", default="")
    a.set_defaults(func=cmd_adjust)

    h = sub.add_parser("show", help="Show balances and recent entries")
    h.add_argument("--name", default=None)
    h.set_defaults(func=cmd_show)

    sub.add_parser("push", help="Commit data/ledger.json and push")
    sub.add_parser("selftest", help="Run built-in rule tests")
    return p


def main(argv: list[str] | None = None) -> int:
    # Allow `ledger.py --push` with a subcommand: put --push anywhere.
    p = build_parser()
    args = p.parse_args(argv)
    path = Path(args.ledger)
    if args.cmd == "push":
        git_push_ledger(path if path != LEDGER_PATH else LEDGER_PATH)
        return 0
    if args.cmd == "selftest":
        from test_ledger import run_tests

        return run_tests()
    return args.func(args, path)


if __name__ == "__main__":
    raise SystemExit(main())
