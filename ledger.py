#!/usr/bin/env python3
"""Family vocab-quiz credit ledger (Asia/Seoul).

Earning is based only on a result's FIRST attempt:
  - a NEW round (never taken before that day): first-attempt >= floor(0.8 * total)
    (80% rounded down, e.g. 22 questions need 17) -> 5; perfect -> +3 bonus (8 total);
    exactly one wrong -> +2 bonus (7 total)
  - "오늘의 복습" (the daily composite review): first-attempt >= floor(0.9 * total)
    (90% rounded down, e.g. 25 questions need 22) -> 5; perfect -> +3 bonus (8 total);
    exactly one wrong -> +2 bonus (7 total). Open when the child has at least one past
    round, including a `studied` marker dated on or before that day.
    The word list is the assigned review round plus a mix from other past
    rounds (~20 questions, or all words if only one past round). Assignment
    uses entries dated BEFORE that Seoul day, plus `studied` markers dated
    on or before it (oldest last attempt; tie: lower last first-attempt
    ratio, then older round). If a studied marker is already in effect,
    same-day named-round earns can be mixed in; same-day 오늘의 복습 is
    ignored so the assignment stays frozen.
  - retaking any other already-taken named round is practice (0 credits)
  - per child per Seoul day: at most 2 rewarded tests (typically a new
    round + 오늘의 복습)
  - the same round label counts only once per day, and only the FIRST
    submission of that label that day counts (later re-opens earn 0)
  - a first submission below the threshold still uses up that round for
    the day, but does not use one of the 2 daily reward slots
  - name TEST is ignored entirely
  - 1차 and 완료 emails of one session are deduped by session_id, message_id,
    or (round, name, first_score, date)
  - historical "섞어 풀기" entries are kept harmless and no longer earn
  - the assignment and the day's review word list are frozen at the start
    of the day, so the page and the ledger always agree.

Spending (dad / bot only):
  - 1 credit is 100원 or 2 minutes of game time (either/or, not both)
  - spend in 5-credit units only (500원 or 10분)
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
NEAR_PERFECT_BONUS = 2  # exactly one wrong on the first try
MAX_REWARDED_PER_DAY = 2
SPEND_UNIT_CREDITS = 5
WON_PER_CREDIT = 100
MIN_PER_CREDIT = 2
DAILY_GAME_MIN_CAP = 30
LEDGER_VERSION = 2


def format_credit_or(credits: int) -> str:
    """Human-facing conversion: credits can be spent as money OR game time, not both."""
    won = int(credits) * WON_PER_CREDIT
    minutes = int(credits) * MIN_PER_CREDIT
    return f"{won}원 또는 게임 {minutes}분"


def format_credit_balance(credits: int) -> str:
    return f"{int(credits)} 크레딧 ({format_credit_or(credits)})"
MILESTONE = 300  # fallback; actual step comes from rounds.json boxes.step
MIX_LABEL = "섞어 풀기"  # historical only; no longer awarded
MIX_SIZE = 20
REVIEW_LABEL = "오늘의 복습"
REVIEW_SIZE = 20
REVIEW_ASSIGNED_RATIO = 0.7
ROUNDS_PATH = ROOT / "rounds.json"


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
    # Google Sheets drops the leading zero of the hour ("2026-12-08 8:07:50"), so accept 1-2 digit hours.
    m = re.match(r"^(\d{4}-\d{2}-\d{2})(?:[ T](\d{1,2}):(\d{2})(?::\d{2})?)?$", text)
    if not m:
        raise SystemExit(f"날짜/시간 형식을 확인하세요: {value!r} (예: 2026-12-07 11:14)")
    if m.group(2) is None:
        return m.group(1), "00:00"
    return m.group(1), f"{int(m.group(2)):02d}:{m.group(3)}"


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


def is_mix_label(label: str) -> bool:
    return re.sub(r"\s+", "", label or "") == "섞어풀기"


def is_today_review_label(label: str) -> bool:
    return re.sub(r"\s+", "", label or "") == "오늘의복습"


def parse_wrong_words(value: Any) -> list[str]:
    """'a, b, c' / '없음' / list -> clean list of words."""
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        raw = [str(x) for x in value]
    else:
        raw = re.split(r"[,\n;]", str(value))
    out: list[str] = []
    for w in raw:
        w = bare_word(w)
        if not w or w in {"없음", "-", "none", "None"}:
            continue
        if w not in out:
            out.append(w)
    return out


def bare_word(value: str) -> str:
    """Strip 'policy(선택)' markers from email wrong_words_first entries."""
    return re.sub(r"\s*\(선택\)\s*$", "", str(value or "").strip()).strip()


def load_rounds_config(path: Path | None = None) -> dict[str, Any]:
    p = path or ROUNDS_PATH
    if not p.is_file():
        return {"rounds": []}
    return json.loads(p.read_text(encoding="utf-8"))


def box_config(cfg: dict[str, Any] | None = None) -> dict[str, Any]:
    cfg = cfg if cfg is not None else load_rounds_config()
    boxes = cfg.get("boxes") or {}
    step = int(boxes.get("step") or MILESTONE or 300)
    if step <= 0:
        step = 300
    rewards = boxes.get("rewards") or {}
    return {"step": step, "rewards": rewards}


def box_step(cfg: dict[str, Any] | None = None) -> int:
    return int(box_config(cfg)["step"])


def box_reward(name: str, *, short: bool = False, cfg: dict[str, Any] | None = None) -> str:
    rewards = box_config(cfg).get("rewards") or {}
    row = rewards.get(name) or {}
    if not isinstance(row, dict):
        row = {"label": str(row), "short": str(row)}
    if short:
        return (row.get("short") or row.get("label") or "보석 상자").strip()
    return (row.get("label") or row.get("short") or "보석 상자").strip()


def given_boxes(data: dict[str, Any], name: str) -> list[int]:
    out: list[int] = []
    for e in data.get("entries", []):
        if e.get("name") != name or e.get("type") != "box_given":
            continue
        try:
            m = int(e.get("milestone") or 0)
        except (TypeError, ValueError):
            continue
        if m and m not in out:
            out.append(m)
    return out


def unclaimed_boxes(data: dict[str, Any], name: str) -> list[tuple[int, str]]:
    given = set(given_boxes(data, name))
    reward = box_reward(name)
    return [(m, reward) for m in milestones_up_to(lifetime_earned(data, name)) if m not in given]


def kid_round_labels(name: str, cfg: dict[str, Any] | None = None) -> list[str] | None:
    """Round labels (shortLabel) of a child in config order (older first).

    Returns None when the child is not in rounds.json at all (rules that need
    the rotation are then switched off).
    """
    cfg = cfg if cfg is not None else load_rounds_config()
    want = name.strip().lower()
    labels = [
        r["shortLabel"]
        for r in cfg.get("rounds", [])
        if (r.get("kid") or "").strip().lower() == want
    ]
    return labels or None


# A `studied` entry is a zero-credit marker: "this round was already studied
# before it was added to the site". It counts as a past attempt (practice/review
# eligible, never a new rewarded test) but is never earn/bonus: no credits, no
# daily reward slot, no "taken today" lock.
STUDIED_TYPE = "studied"
PAST_ATTEMPT_TYPES = ("earn", STUDIED_TYPE)


def ratio_of(first_score: str | None) -> float:
    m = re.match(r"^\s*(\d+)\s*/\s*(\d+)\s*$", str(first_score or ""))
    if not m or int(m.group(2)) == 0:
        return 0.0
    return int(m.group(1)) / int(m.group(2))


def has_studied_on_or_before(data: dict[str, Any], name: str, day: str) -> bool:
    """True if this child has a `studied` marker dated on or before `day`."""
    for e in data.get("entries", []):
        if (
            e.get("name") == name
            and e.get("type") == STUDIED_TYPE
            and e.get("date", "") <= day
        ):
            return True
    return False


def attempts_before(data: dict[str, Any], name: str, day: str) -> dict[str, dict[str, Any]]:
    """Last attempt per (non-mix) round for review assignment on `day`.

    Earn entries count from the next day (frozen at the start of `day`).
    A `studied` marker counts from its own date, so a round marked studied
    today can open 오늘의 복습 today. If a studied marker is already in
    effect, same-day named-round earns are also included as mix-ins.
    Same-day 오늘의 복습 is still ignored so the assignment stays frozen.
    """
    out: dict[str, dict[str, Any]] = {}
    include_today_earns = has_studied_on_or_before(data, name, day)
    for e in data.get("entries", []):
        if e.get("name") != name or e.get("type") not in PAST_ATTEMPT_TYPES or not e.get("round"):
            continue
        if is_mix_label(e["round"]):
            continue
        typ = e.get("type")
        date = e.get("date", "")
        if typ == STUDIED_TYPE:
            if not (date <= day):
                continue
        elif date < day:
            pass
        elif (
            include_today_earns
            and date <= day
            and not is_today_review_label(e["round"])
        ):
            pass
        else:
            continue
        if is_today_review_label(e["round"]):
            label = (e.get("assigned") or e.get("review_of") or "").strip()
            if not label:
                continue
        else:
            label = e["round"]
        dt = e.get("datetime") or e.get("date", "")
        cur = out.get(label)
        if cur is None or dt >= cur["dt"]:
            out[label] = {
                "dt": dt,
                "date": e.get("date", ""),
                "ratio": ratio_of(e.get("first_score")),
            }
    return out


def assigned_review(
    data: dict[str, Any], name: str, day: str, labels: list[str]
) -> str | None:
    """Today's review round for `name` (deterministic, frozen at start of `day`)."""
    att = attempts_before(data, name, day)
    best: tuple[tuple[str, float, int], str] | None = None
    for idx, label in enumerate(labels):
        a = att.get(label)
        if not a:
            continue  # never taken before today -> a new round, not a review
        key = (a["date"], a["ratio"], idx)
        if best is None or key < best[0]:
            best = (key, label)
    return best[1] if best else None


def round_taken_before(data: dict[str, Any], name: str, label: str, day: str) -> bool:
    """True if `label` counts as an already-done round before taking it on `day`.

    A real `earn` entry counts from the next day (the same day is the "once per
    day" rule). A `studied` marker (the round was studied before it was put on
    the site) counts from its own date, so the round is practice right away.
    """
    for e in data.get("entries", []):
        if e.get("name") != name or e.get("round") != label:
            continue
        if e.get("type") == "earn" and e.get("date", "") < day:
            return True
        if e.get("type") == STUDIED_TYPE and e.get("date", "") <= day:
            return True
    return False


def round_taken_on_or_before(data: dict[str, Any], name: str, label: str, day: str) -> bool:
    """True if this named round was taken (or marked studied) on or before `day`."""
    for e in data.get("entries", []):
        if (
            e.get("name") == name
            and e.get("round") == label
            and e.get("type") in PAST_ATTEMPT_TYPES
            and e.get("date", "") <= day
        ):
            return True
    return False


# ---- mixed review plan (mirrors the JS in build.py exactly) ----

def fnv1a32(text: str) -> int:
    h = 2166136261
    for ch in text:
        h ^= ord(ch)
        h = (h * 16777619) & 0xFFFFFFFF
    return h


def mulberry32(seed: int):
    a = seed & 0xFFFFFFFF

    def rnd() -> float:
        nonlocal a
        a = (a + 0x6D2B79F5) & 0xFFFFFFFF
        t = (((a ^ (a >> 15)) * (1 | a)) & 0xFFFFFFFF)
        t = (((t + (((t ^ (t >> 7)) * (61 | t)) & 0xFFFFFFFF)) & 0xFFFFFFFF) ^ t)
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296

    return rnd


def mix_plan(
    data: dict[str, Any],
    name: str,
    day: str,
    labels: list[str],
    pool: list[dict[str, Any]],
    size: int = MIX_SIZE,
) -> list[dict[str, Any]]:
    """Pick the day's mixed-review words. pool items: {english, round}."""
    n = len(labels)
    if n < 2:
        return []
    att = attempts_before(data, name, day)
    order = sorted(
        range(n), key=lambda i: (att[labels[i]]["date"] if labels[i] in att else "", i)
    )
    rank = {labels[i]: r for r, i in enumerate(order)}
    wrong_count: dict[str, int] = {}
    for e in data.get("entries", []):
        if e.get("name") != name or e.get("type") != "earn":
            continue
        if not (e.get("date", "") < day):
            continue
        for w in e.get("wrong_words") or []:
            k = bare_word(w).lower()
            if k:
                wrong_count[k] = wrong_count.get(k, 0) + 1
    d = n - 1
    items = [w for w in pool if w.get("round") in rank]
    weights = [
        d
        + 3 * d * min(wrong_count.get(str(w["english"]).strip().lower(), 0), 3)
        + 2 * (n - 1 - rank[w["round"]])
        for w in items
    ]
    rnd = mulberry32(fnv1a32(f"{name}|{day}|mix"))
    picked: list[dict[str, Any]] = []
    remaining = list(range(len(items)))
    for _ in range(min(size, len(items))):
        total = sum(weights[i] for i in remaining)
        t = rnd() * total
        acc = 0
        chosen = remaining[-1]
        for i in remaining:
            acc += weights[i]
            if t < acc:
                chosen = i
                break
        picked.append(items[chosen])
        remaining.remove(chosen)
    return picked


def wrong_word_counts(data: dict[str, Any], name: str, day: str) -> dict[str, int]:
    wrong_count: dict[str, int] = {}
    for e in data.get("entries", []):
        if e.get("name") != name or e.get("type") != "earn":
            continue
        if not (e.get("date", "") < day):
            continue
        for w in e.get("wrong_words") or []:
            k = bare_word(w).lower()
            if k:
                wrong_count[k] = wrong_count.get(k, 0) + 1
    return wrong_count


def _weighted_sample(items: list[dict[str, Any]], k: int, weights: list[int], rnd) -> list[dict[str, Any]]:
    picked: list[dict[str, Any]] = []
    remaining = list(range(len(items)))
    for _ in range(min(k, len(remaining))):
        total = sum(weights[i] for i in remaining)
        if total <= 0:
            break
        t = rnd() * total
        acc = 0.0
        chosen = remaining[-1]
        for i in remaining:
            acc += weights[i]
            if t < acc:
                chosen = i
                break
        picked.append(items[chosen])
        remaining.remove(chosen)
    return picked


def review_plan(
    data: dict[str, Any],
    name: str,
    day: str,
    labels: list[str],
    pool: list[dict[str, Any]],
    size: int = REVIEW_SIZE,
) -> list[dict[str, Any]]:
    """Build today's 오늘의 복습 word list (deterministic for name+day).

    One past round: all of that round's words.
    Two or more: all (or ~70% if the assigned round has >= size words) of the
    assigned review round, plus mix-ins from other past rounds to reach
    about `size`, preferring words previously missed.
    """
    assigned = assigned_review(data, name, day, labels)
    if not assigned:
        return []
    att = attempts_before(data, name, day)
    past = [lab for lab in labels if lab in att]
    assigned_words = [dict(w) for w in pool if (w.get("round") or "") == assigned]
    other_words = [
        dict(w)
        for w in pool
        if (w.get("round") or "") in att and (w.get("round") or "") != assigned
    ]
    rnd = mulberry32(fnv1a32(f"{name}|{day}|review"))
    if len(past) < 2 or not other_words:
        return _shuffle(assigned_words, rnd)
    counts = wrong_word_counts(data, name, day)

    def weights_for(items: list[dict[str, Any]]) -> list[int]:
        out = []
        for w in items:
            key = bare_word(w.get("english") or "").lower()
            out.append(1 + 8 * min(counts.get(key, 0), 3))
        return out

    if len(assigned_words) >= size:
        n_other_target = size - int(round(size * REVIEW_ASSIGNED_RATIO))
        n_other = min(len(other_words), max(1, n_other_target))
        n_assigned = min(len(assigned_words), size - n_other)
    else:
        n_assigned = len(assigned_words)
        n_other = min(len(other_words), max(0, size - n_assigned))
    picked_a = _weighted_sample(assigned_words, n_assigned, weights_for(assigned_words), rnd)
    picked_o = _weighted_sample(other_words, n_other, weights_for(other_words), rnd)
    return _shuffle(picked_a + picked_o, rnd)


def choice_count(n: int) -> int:
    return int(round(n * 0.3))


def _shuffle(arr: list, rnd) -> list:
    a = list(arr)
    for i in range(len(a) - 1, 0, -1):
        j = int(rnd() * (i + 1))
        a[i], a[j] = a[j], a[i]
    return a


def make_choices(word: dict, pool: list[dict], rnd) -> list[str]:
    correct = str(word.get("korean") or "")
    self = str(word.get("english") or "").lower()
    same: list[dict] = []
    other: list[dict] = []
    for w in pool or []:
        if not w or str(w.get("english") or "").lower() == self:
            continue
        if not w.get("korean") or str(w.get("korean")) == correct:
            continue
        if (w.get("round") or "") == (word.get("round") or ""):
            same.append(w)
        else:
            other.append(w)
    same = _shuffle(same, rnd)
    other = _shuffle(other, rnd)
    picked: list[str] = []
    seen = {correct}
    for src in (same, other):
        for w in src:
            k = str(w["korean"])
            if k in seen:
                continue
            seen.add(k)
            picked.append(k)
            if len(picked) >= 3:
                break
        if len(picked) >= 3:
            break
    return _shuffle([correct] + picked, rnd)


def assign_review_format(
    items: list[dict],
    pool: list[dict],
    name: str,
    day: str,
    round_label: str,
) -> list[dict]:
    """Tag ~30% of items as English→Korean 4-choice; rest stay typing.

    Which items and which distractors are deterministic for (name, day, round).
    """
    rnd = mulberry32(fnv1a32(f"{name}|{day}|{round_label}|fmt"))
    n = len(items)
    n_choice = choice_count(n)
    idx = _shuffle(list(range(n)), rnd)
    choice_at = set(idx[:n_choice])
    out: list[dict] = []
    for i, w in enumerate(items):
        item = dict(w)
        if not item.get("round"):
            item["round"] = round_label
        if i in choice_at:
            item["qtype"] = "choice"
            item["choices"] = make_choices(item, pool, rnd)
        else:
            item["qtype"] = "type"
        out.append(item)
    return out


def is_review_round(data: dict, name: str, round_label: str, day: str) -> bool:
    """Mixed practice/review format: 오늘의 복습, or a named round already taken (including today)."""
    if is_today_review_label(round_label) or is_mix_label(round_label):
        return True
    return round_taken_on_or_before(data, name, round_label, day)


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
    total: int | None = None,
    wrong_words: list[str] | None = None,
    kind: str | None = None,
    milestone: int | None = None,
    reward: str | None = None,
    assigned: str | None = None,
) -> dict[str, Any]:
    if typ == "skip":
        entry = {
            "id": uuid.uuid4().hex[:12],
            "datetime": f"{day} {time}",
            "date": day,
            "name": name or "system",
            "type": typ,
            "credits": 0,
            "balance_after": 0,
            "note": note,
        }
    else:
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
    if total is not None:
        entry["total"] = int(total)
    if kind:
        entry["kind"] = kind
    if wrong_words is not None and typ == "earn":
        entry["wrong_words"] = list(wrong_words)
    if session_id:
        entry["session_id"] = session_id
    if message_id:
        entry["message_id"] = message_id
    if milestone is not None:
        entry["milestone"] = int(milestone)
    if reward:
        entry["reward"] = reward
    if assigned:
        entry["assigned"] = assigned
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
        # A voided entry no longer counts, so its session can be recorded again
        # (e.g. re-recorded under the correct round). `skip` markers still block.
        if e.get("type") == "void":
            continue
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


def review_needed(total: int) -> int:
    """Minimum correct answers for 오늘의 복습: floor(0.9 * total), integer math."""
    if total <= 0:
        return 0
    return (total * 9) // 10


def new_needed(total: int) -> int:
    """Minimum correct answers for a new round: floor(0.8 * total), integer math."""
    if total <= 0:
        return 0
    return (total * 8) // 10


def qualifies(score: int, total: int, *, review: bool = False) -> bool:
    """New rounds: score >= floor(0.8 * total). 오늘의 복습: score >=
    floor(0.9 * total). Integer math only."""
    if total <= 0:
        return False
    need = review_needed(total) if review else new_needed(total)
    return score >= need


def is_perfect(score: int, total: int) -> bool:
    return total > 0 and score == total


def missed_one(score: int, total: int) -> bool:
    """Exactly one wrong on a completed first try."""
    return total > 0 and score == total - 1


def first_try_bonus(score: int, total: int) -> int:
    """Bonus on a passing first try: +3 if perfect, +2 if exactly one wrong."""
    if is_perfect(score, total):
        return PERFECT_BONUS
    if missed_one(score, total):
        return NEAR_PERFECT_BONUS
    return 0


def lifetime_earned(data: dict[str, Any], name: str) -> int:
    """Sum of earn+bonus credits (spending and adjusts do not count)."""
    total = 0
    for e in data.get("entries") or []:
        if e.get("name") != name:
            continue
        if e.get("type") not in {"earn", "bonus"}:
            continue
        c = int(e.get("credits") or 0)
        if c > 0:
            total += c
    return total


def milestones_up_to(earned: int, step: int | None = None) -> list[int]:
    step = int(step or box_step())
    if step <= 0 or earned < step:
        return []
    return list(range(step, (earned // step) * step + 1, step))


def next_milestone(earned: int, step: int | None = None) -> int:
    step = int(step or box_step())
    return (earned // step) * step + step


def milestones_crossed(before: int, after: int) -> list[int]:
    return [m for m in milestones_up_to(after) if m > before]


def attach_milestones(result: dict[str, Any], data: dict[str, Any], name: str, before: int) -> dict[str, Any]:
    after = lifetime_earned(data, name)
    crossed = milestones_crossed(before, after)
    result["lifetime_earned"] = after
    result["milestones_reached"] = crossed
    result["milestone_reached"] = crossed[-1] if crossed else None
    result["milestone_reward"] = box_reward(name) if result["milestone_reached"] else None
    return result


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
    wrong_words: Any = None,
    kid_rounds: list[str] | None = None,
) -> dict[str, Any]:
    name = name.strip()
    round_label = round_label.strip()
    if is_mix_label(round_label):
        round_label = MIX_LABEL
    elif is_today_review_label(round_label):
        round_label = REVIEW_LABEL
    session_id = (session_id or "").strip()
    message_id = (message_id or "").strip()
    score_label = f"{first_score}/{total}"
    note = f"{round_label} 1차 {score_label}"
    wrongs = parse_wrong_words(wrong_words)
    if kid_rounds is None and not is_test_name(name):
        kid_rounds = kid_round_labels(name)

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
        "kind": "",
        "assigned_review": None,
    }

    if is_test_name(name):
        result["ignored"] = True
        result["reason"] = "이름 TEST는 무시해요."
        result["lifetime_earned"] = 0
        result["milestones_reached"] = []
        result["milestone_reached"] = None
        result["milestone_reward"] = None
        return result

    if not name:
        raise SystemExit("이름이 필요해요.")
    if not round_label:
        raise SystemExit("회차(--round)가 필요해요.")

    before = lifetime_earned(data, name)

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
        return attach_milestones(result, data, name, before)

    existing = first_round_entry_today(data, name, round_label, day)
    if existing:
        result["reason"] = (
            f"오늘({day}) {name}의 {round_label}은 이미 처음 제출이 기록돼 있어요 "
            f"({existing.get('note')}). 같은 회차는 하루에 한 번만 세고, "
            "나중에 다시 봐도 크레딧은 0이에요."
        )
        result["balance"] = int(ensure_child(data, name)["balance"])
        return attach_milestones(result, data, name, before)

    ensure_child(data, name)

    extra = dict(total=total, wrong_words=wrongs)
    assigned = None
    if round_label == MIX_LABEL:
        kind = "mix"
        result["kind"] = kind
        result["used_round_slot"] = True
        extra["kind"] = kind
        add_entry(
            data,
            name=name,
            typ="earn",
            credits=0,
            note=note + " (섞어 풀기는 오늘의 복습으로 합쳐짐)",
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
            **extra,
        )
        result["reason"] = (
            "섞어 풀기는 오늘의 복습으로 합쳐졌어요. 크레딧은 0이고, 연습으로만 기록했어요."
        )
        result["balance"] = int(data["children"][name]["balance"])
        return attach_milestones(result, data, name, before)
    if round_label == REVIEW_LABEL:
        kind = "review"
        if kid_rounds is not None:
            assigned = assigned_review(data, name, day, kid_rounds)
            result["assigned_review"] = assigned
            if not assigned:
                result["reason"] = (
                    "오늘의 복습은 이전에 본 시험이 있을 때 열려요. "
                    "이번 결과는 기록하지 않았어요."
                )
                result["kind"] = kind
                result["balance"] = int(ensure_child(data, name)["balance"])
                return attach_milestones(result, data, name, before)
            extra["assigned"] = assigned
    elif round_taken_before(data, name, round_label, day):
        kind = "practice"
        result["kind"] = kind
        result["used_round_slot"] = True
        extra["kind"] = kind
        if kid_rounds is not None:
            result["assigned_review"] = assigned_review(data, name, day, kid_rounds)
        add_entry(
            data,
            name=name,
            typ="earn",
            credits=0,
            note=note + " (연습)",
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
            **extra,
        )
        result["reason"] = (
            f"{round_label}은 이미 본 시험이라 연습이에요. 크레딧은 오늘의 복습과 "
            "처음 보는 시험에서만 받아요. 하루 보상 횟수(2회)는 쓰지 않았어요."
        )
        result["balance"] = int(data["children"][name]["balance"])
        return attach_milestones(result, data, name, before)
    else:
        kind = "new"
    result["kind"] = kind
    result["used_round_slot"] = True
    extra["kind"] = kind

    is_review = kind == "review"
    threshold_label = "90% 기준(내림)" if is_review else "80% 기준(내림)"
    if not qualifies(first_score, total, review=is_review):
        add_entry(
            data,
            name=name,
            typ="earn",
            credits=0,
            note=note + f" ({threshold_label} 미만, 크레딧 없음)",
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
            **extra,
        )
        result["reason"] = (
            f"1차 {score_label}는 {threshold_label} 미만이라 크레딧이 없어요. "
            f"오늘 {round_label}은 더 이상 점수를 받을 수 없지만, "
            "하루 보상 횟수(2회)는 쓰지 않았어요."
        )
        result["balance"] = int(data["children"][name]["balance"])
        return attach_milestones(result, data, name, before)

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
            **extra,
        )
        result["reason"] = (
            f"1차 {score_label}는 기준 이상이지만, 오늘 보상은 이미 "
            f"{MAX_REWARDED_PER_DAY}회 받았어요 ({', '.join(rewarded)}). "
            "크레딧은 0이고, 이 회차의 오늘 첫 제출로 기록했어요."
        )
        result["balance"] = int(data["children"][name]["balance"])
        return attach_milestones(result, data, name, before)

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
        **extra,
    )
    result["awarded"] = REWARD_CREDITS
    result["used_reward_slot"] = True
    kind_ko = {"new": "새 시험", "review": "오늘의 복습"}.get(kind, kind)
    threshold_label = "90% 기준(내림)" if kind == "review" else "80% 기준(내림)"
    reason = f"{kind_ko} 1차 {score_label}로 {threshold_label} 이상이라 {REWARD_CREDITS} 크레딧을 받아요."
    bonus = first_try_bonus(first_score, total)
    if bonus:
        if is_perfect(first_score, total):
            bonus_note = f"{round_label} 만점 보너스"
            bonus_reason = f" 만점이라 보너스 {bonus} 크레딧을 더 받아요."
        else:
            bonus_note = f"{round_label} 하나만 틀린 보너스"
            bonus_reason = f" 하나만 틀려서 보너스 {bonus} 크레딧을 더 받아요."
        add_entry(
            data,
            name=name,
            typ="bonus",
            credits=bonus,
            note=bonus_note,
            day=day,
            time=time,
            round_label=round_label,
            first_score=score_label,
            attempts=attempts,
            session_id=session_id,
            message_id=message_id,
        )
        result["bonus"] = bonus
        reason += bonus_reason
    result["total_awarded"] = result["awarded"] + result["bonus"]
    result["reason"] = reason
    result["balance"] = int(data["children"][name]["balance"])
    return attach_milestones(result, data, name, before)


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
                f"(5 크레딧은 {format_credit_or(SPEND_UNIT_CREDITS)})."
            )
        credits = game_min // MIN_PER_CREDIT
        return credits, game_min, credits * WON_PER_CREDIT
    assert won is not None
    if won <= 0:
        raise ValueError("금액은 0보다 커야 해요.")
    unit_won = SPEND_UNIT_CREDITS * WON_PER_CREDIT
    if won % unit_won != 0:
        raise ValueError(f"금액은 {unit_won}원 단위로만 쓸 수 있어요 (5 크레딧은 {format_credit_or(SPEND_UNIT_CREDITS)}).")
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
        note=f"{credits} 크레딧 사용 ({format_credit_or(credits)})",
        day=day,
        time=time,
    )
    entry["game_min"] = minutes
    entry["won"] = amount
    return {
        "ok": True,
        "reason": f"{name}의 크레딧 {credits}개를 썼어요 ({format_credit_or(credits)}).",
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
    names = [name] if name else [n for n in children.keys() if n not in {"system", "SKIP", ""}]
    if name and name not in children and name not in {"system", "SKIP"}:
        lines.append(f"{name}: 기록 없음")
        return "\n".join(lines)
    for n in names:
        bal = int(children.get(n, {}).get("balance", 0))
        earned = lifetime_earned(data, n)
        nxt = next_milestone(earned)
        short = box_reward(n, short=True)
        lines.append(
            f"{n}: {format_credit_balance(bal)}"
            f"  (누적 획득 {earned}, 다음 보석 상자({short}) {nxt}까지 {nxt - earned})"
        )
        unclaimed = unclaimed_boxes(data, n)
        if unclaimed:
            bits = ", ".join(f"{m} ({lab})" for m, lab in unclaimed)
            lines.append(f"  미수령 보석 상자: {bits}")
        else:
            lines.append("  미수령 보석 상자: 없음")
    entries = data.get("entries", [])
    if name:
        entries = [e for e in entries if e.get("name") == name]
    entries = [e for e in entries if e.get("type") not in {"skip", "void"}]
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
        "kind",
        "assigned_review",
        "assigned",
        "lifetime_earned",
        "milestone_reached",
        "milestones_reached",
        "milestone_reward",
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
        wrong_words=args.wrong_words,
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


def cmd_plan(args: argparse.Namespace, path: Path) -> int:
    """Show today's assigned review core and the composite 오늘의 복습 words."""
    import build  # same folder; only imported for this command

    data = load_ledger(path)
    day = args.date or today_seoul()
    if args.date and " " not in str(args.date):
        day = str(args.date)
    elif args.date:
        parsed = parse_stamp(args.date)
        if parsed:
            day = parsed[0]
    cfg = load_rounds_config()
    labels = kid_round_labels(args.name, cfg) or []
    review = assigned_review(data, args.name, day, labels) if labels else None
    print(f"{args.name} {day}")
    print(f"  rounds: {', '.join(labels) or '-'}")
    print(f"  오늘의 복습 중심 회차: {review or '(없음)'}")
    if not review:
        return 0
    pool: list[dict[str, Any]] = []
    for r in cfg.get("rounds", []):
        if r["shortLabel"] not in labels or (r.get("kid") or "").lower() != args.name.lower():
            continue
        words = json.loads((ROOT / "data" / r["slug"] / "words.json").read_text(encoding="utf-8"))
        for item in build.load_items(words, f"../icons/{r['slug']}", ROOT / "data" / r["slug"] / "icons"):
            pool.append({"english": item["english"], "korean": item["korean"], "round": r["shortLabel"]})
    picked = review_plan(data, args.name, day, labels, pool)
    print(f"  오늘의 복습 ({len(picked)}문제): " + ", ".join(w["english"] for w in picked))
    return 0



def void_entries(
    data: dict[str, Any],
    *,
    message_id: str = "",
    session_id: str = "",
    note: str = "",
) -> dict[str, Any]:
    mid = (message_id or "").strip()
    sid = (session_id or "").strip()
    if not mid and not sid:
        raise SystemExit("--message-id 또는 --session-id 가 필요해요.")
    found = []
    for e in data.get("entries", []):
        if mid and e.get("message_id") == mid:
            found.append(e)
        elif sid and e.get("session_id") == sid:
            found.append(e)
    active = [e for e in found if e.get("type") not in {"void", "skip"}]
    if not found:
        return {"ok": False, "voided": 0, "reason": "해당 메일/세션 기록이 없어요."}
    if not active:
        return {
            "ok": True,
            "voided": 0,
            "already": True,
            "reason": "이미 취소된 기록이에요.",
            "message_id": mid,
            "session_id": sid,
        }
    touched: dict[str, int] = {}
    for e in active:
        name = (e.get("name") or "").strip()
        cred = int(e.get("credits") or 0)
        e["voided_type"] = e.get("type")
        e["voided_credits"] = cred
        e["type"] = "void"
        e["credits"] = 0
        extra = (note or "기록 취소").strip()
        prev = (e.get("note") or "").strip()
        e["note"] = (prev + " [취소: " + extra + "]").strip() if prev else ("취소: " + extra)
        if name and name not in {"system", "SKIP"} and name in data.get("children", {}):
            child = data["children"][name]
            child["balance"] = int(child.get("balance") or 0) - cred
            e["balance_after"] = child["balance"]
            touched[name] = int(child["balance"])
        else:
            e["balance_after"] = 0
    data["updated_at"] = now_seoul().strftime("%Y-%m-%d %H:%M")
    return {
        "ok": True,
        "voided": len(active),
        "already": False,
        "balances": touched,
        "reason": f"{len(active)}건을 취소해서 잔액과 누적 획득에서 빼 두었어요.",
        "message_id": mid,
        "session_id": sid,
    }



def cmd_void(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    result = void_entries(
        data,
        message_id=args.message_id,
        session_id=args.session_id,
        note=args.note,
    )
    if result.get("ok") and result.get("voided"):
        save_ledger(data, path)
    print_result("취소", result)
    if args.push and path == LEDGER_PATH and result.get("ok") and result.get("voided"):
        git_push_ledger(path)
    return 0 if result.get("ok") else 1


def cmd_skip(args: argparse.Namespace, path: Path) -> int:
    """Register a message/session as already handled so it will not be recorded later."""
    data = load_ledger(path)
    mid = (args.message_id or "").strip()
    sid = (args.session_id or "").strip()
    if not mid and not sid:
        raise SystemExit("--message-id 또는 --session-id 가 필요해요.")
    dup = find_duplicate(
        data,
        session_id=sid,
        message_id=mid,
        name="",
        round_label="",
        first_score_label="",
        day="",
    )
    if dup:
        print_result("건너뜀", {
            "ok": True,
            "duplicate": True,
            "reason": f"이미 있는 기록이에요 (id {dup.get('id')}, {dup.get('note')}).",
            "message_id": mid,
            "session_id": sid,
        })
        return 0
    day, time = today_seoul(), now_seoul().strftime("%H:%M")
    add_entry(
        data,
        name="system",
        typ="skip",
        credits=0,
        note=(args.note or "기록하지 않음").strip(),
        day=day,
        time=time,
        session_id=sid or None,
        message_id=mid or None,
    )
    save_ledger(data, path)
    print_result("건너뜀", {
        "ok": True,
        "duplicate": False,
        "reason": "이 메일/세션은 이후 record 에서 중복으로 무시돼요.",
        "message_id": mid,
        "session_id": sid,
        "note": args.note,
    })
    if args.push and path == LEDGER_PATH:
        git_push_ledger(path)
    return 0


def mark_box_given(
    data: dict[str, Any],
    *,
    name: str,
    milestone: int,
    day: str | None = None,
    time: str | None = None,
) -> dict[str, Any]:
    name = (name or "").strip()
    if not name:
        raise SystemExit("이름이 필요해요.")
    if is_test_name(name):
        return {"ok": False, "ignored": True, "reason": "이름 TEST는 무시해요.", "name": name}
    step = box_step()
    try:
        milestone = int(milestone)
    except (TypeError, ValueError):
        return {"ok": False, "reason": "상자 숫자는 300, 600처럼 넣으세요.", "name": name}
    if milestone <= 0 or milestone % step != 0:
        return {
            "ok": False,
            "reason": f"보석 상자는 {step} 단위예요 (예: {step}, {step * 2}).",
            "name": name,
            "milestone": milestone,
        }
    earned = lifetime_earned(data, name)
    if earned < milestone:
        return {
            "ok": False,
            "reason": (
                f"{name}의 누적 획득은 {earned} 크레딧이라 "
                f"{milestone} 상자를 아직 열 수 없어요."
            ),
            "name": name,
            "milestone": milestone,
            "lifetime_earned": earned,
            "balance": int(ensure_child(data, name)["balance"]),
        }
    if milestone in given_boxes(data, name):
        return {
            "ok": True,
            "already": True,
            "duplicate": True,
            "reason": f"{name}의 {milestone} 보석 상자는 이미 전달했다고 기록되어 있어요.",
            "name": name,
            "milestone": milestone,
            "reward": box_reward(name),
            "balance": int(ensure_child(data, name)["balance"]),
        }
    day = day or today_seoul()
    time = time or now_seoul().strftime("%H:%M")
    reward = box_reward(name)
    child = ensure_child(data, name)
    before = int(child["balance"])
    add_entry(
        data,
        name=name,
        typ="box_given",
        credits=0,
        note=f"보석 상자 {milestone} 전달: {reward}",
        day=day,
        time=time,
        milestone=milestone,
        reward=reward,
    )
    if int(child["balance"]) != before:
        child["balance"] = before  # safety: never deduct for a box reward
    return {
        "ok": True,
        "already": False,
        "duplicate": False,
        "reason": f"{name}에게 {milestone} 보석 상자 보상({reward})을 전달했다고 기록했어요. 크레딧은 그대로예요.",
        "name": name,
        "milestone": milestone,
        "reward": reward,
        "balance": int(child["balance"]),
        "lifetime_earned": earned,
    }


def cmd_box_given(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    day, time = (None, None)
    if getattr(args, "date", None):
        parsed = parse_stamp(args.date)
        if parsed:
            day, time = parsed
    result = mark_box_given(
        data,
        name=args.name,
        milestone=args.milestone,
        day=day,
        time=time,
    )
    if result.get("ok") and not result.get("already") and not result.get("ignored"):
        save_ledger(data, path)
    print_result("상자전달", result)
    if args.push and path == LEDGER_PATH and result.get("ok") and not result.get("already") and not result.get("ignored"):
        git_push_ledger(path)
    return 0 if result.get("ok") else 1


def mark_studied(
    data: dict[str, Any],
    *,
    name: str,
    round_label: str,
    day: str,
    note: str = "",
) -> tuple[dict[str, Any], bool]:
    """Register `round_label` as already studied for `name` (0 credits). Idempotent."""
    for e in data.get("entries", []):
        if e.get("name") == name and e.get("round") == round_label and e.get("type") == STUDIED_TYPE:
            return e, False
    ensure_child(data, name)
    entry = add_entry(
        data,
        name=name,
        typ=STUDIED_TYPE,
        credits=0,
        note=note or f"{round_label} 이미 공부한 회차 (복습용, 크레딧 없음)",
        day=day,
        time=now_seoul().strftime("%H:%M"),
        round_label=round_label,
        kind="studied",
    )
    return entry, True


def cmd_studied(args: argparse.Namespace, path: Path) -> int:
    data = load_ledger(path)
    day = (args.date or today_seoul()).strip()
    labels = kid_round_labels(args.name) or []
    if labels and args.round not in labels:
        print(f"경고: {args.round} 은(는) rounds.json 에 {args.name}의 회차로 없어요.", file=sys.stderr)
    entry, created = mark_studied(
        data, name=args.name, round_label=args.round, day=day, note=args.note or ""
    )
    if created:
        save_ledger(data, path)
    print_result("공부한 회차", {
        "ok": True,
        "created": created,
        "reason": (
            f"{args.name}의 {args.round}은(는) 이미 공부한 회차로 표시했어요. "
            "처음 보는 시험이 아니라 연습이고, 다음 날부터 오늘의 복습에 들어가요. 크레딧은 없어요."
            if created else f"이미 표시돼 있어요 (id {entry.get('id')})."
        ),
        "id": entry.get("id"),
        "date": entry.get("date"),
    })
    if created and args.push and path == LEDGER_PATH:
        git_push_ledger(path)
    return 0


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
    r.add_argument(
        "--wrong-words",
        default="",
        help='First-attempt wrong words, comma separated (the email field wrong_words_first; "없음" ok)',
    )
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

    pl = sub.add_parser("plan", help="Show today's 오늘의 복습 word list")
    pl.add_argument("--name", required=True)
    pl.add_argument("--date", default=None)
    pl.set_defaults(func=cmd_plan)

    vd = sub.add_parser("void", help="Undo a recorded result without an adjust (clears lifetime and daily slot)")
    vd.add_argument("--message-id", default="")
    vd.add_argument("--session-id", default="")
    vd.add_argument("--note", default="기록 취소")
    vd.set_defaults(func=cmd_void)

    sk = sub.add_parser("skip", help="Mark a message/session as already handled (no credits)")
    sk.add_argument("--message-id", default="")
    sk.add_argument("--session-id", default="")
    sk.add_argument("--note", default="기록하지 않음")
    sk.set_defaults(func=cmd_skip)

    bg = sub.add_parser("box-given", help="Mark a gem-box reward as given in person (no credit change)")
    bg.add_argument("--name", required=True)
    bg.add_argument("--milestone", type=int, required=True)
    bg.add_argument("--date", default=None)
    bg.set_defaults(func=cmd_box_given)

    st = sub.add_parser(
        "studied",
        help="Mark a round as already studied (0 credits): practice now, 오늘의 복습 from the next day",
    )
    st.add_argument("--name", required=True)
    st.add_argument("--round", required=True)
    st.add_argument("--date", default=None, help="YYYY-MM-DD (default: today, Seoul)")
    st.add_argument("--note", default="")
    st.set_defaults(func=cmd_studied)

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
