#!/usr/bin/env python3
"""Turn 단어시험 결과 기록 sheet rows into ledger.py record commands.

The results routine should poll the sheet with the Google Drive connector
tool `sheets_read_range` (namespace user-Google-drive):

    spreadsheetId: 1dE8Jj2HrPqOJUNGg0Jbc6x9ucD20_YbQc_ct8G14vYI
    ranges: [{"sheet": "단어시험 결과 기록", "cells": "A1:L500"}]

The tool returns CSV in ranges[0].content (not cell-level JSON).
Header row (columns A-L):

    received_at, name, round, first_score, total, attempts, date,
    finished_at, session_id, event, wrong_words_first, status

Row id for dedupe: session_id + "::" + event
  e.g. parsed.session_id, parsed.event
  JSON-like pointers after CSV parse: rows[i].session_id, rows[i].event

Fields to pass to `python3 ledger.py record`:
    --name              name
    --round             round
    --first-score       first_score   (integer; also pass --total)
    --total             total
    --attempts          attempts
    --date              date          (Seoul stamp, first attempt)
    --finished-at       finished_at   (optional)
    --session-id        session_id
    --wrong-words       wrong_words_first

Process only status == "new" (or blank). For the same session_id, record
once: prefer event "first" if both first and done exist. ledger.py already
dedupes by session_id, so a second event of the same session is safe.

This script can also ingest a CSV export or the `content` string from the
tool and print (or run) the record commands.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import subprocess
import sys

from ledger import LEDGER_PATH
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SHEET_ID = "1dE8Jj2HrPqOJUNGg0Jbc6x9ucD20_YbQc_ct8G14vYI"
SHEET_TAB = "단어시험 결과 기록"
COLUMNS = [
    "received_at",
    "name",
    "round",
    "first_score",
    "total",
    "attempts",
    "date",
    "finished_at",
    "session_id",
    "event",
    "wrong_words_first",
    "status",
]


def parse_csv(text: str) -> list[dict[str, str]]:
    rows = list(csv.reader(io.StringIO(text)))
    if not rows:
        return []
    header = [h.strip() for h in rows[0]]
    out: list[dict[str, str]] = []
    for raw in rows[1:]:
        if not any(str(c).strip() for c in raw):
            continue
        item = {COLUMNS[i]: "" for i in range(len(COLUMNS))}
        for i, key in enumerate(header):
            if i < len(raw) and key:
                if key in item:
                    item[key] = str(raw[i]).strip()
        # positional fallback if header is missing/unexpected
        if "session_id" not in header:
            for i, key in enumerate(COLUMNS):
                if i < len(raw):
                    item[key] = str(raw[i]).strip()
        out.append(item)
    return out


def row_id(row: dict[str, str]) -> str:
    return f"{row.get('session_id', '').strip()}::{row.get('event', '').strip()}"


def is_pending(row: dict[str, str]) -> bool:
    status = (row.get("status") or "").strip().lower()
    return status in {"", "new"}


def is_test_row(row: dict[str, str]) -> bool:
    """Ignore name TEST and clearly marked probe sessions, never credit them."""
    name = (row.get("name") or "").strip()
    if name.upper() == "TEST":
        return True
    sid = (row.get("session_id") or "").strip().lower()
    if sid.startswith("s-cafef00d-") or "00d00d00" in sid or "test-delete" in sid:
        return True
    return False


def pick_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """One row per session_id, preferring event=first."""
    chosen: dict[str, dict[str, str]] = {}
    order: list[str] = []
    for row in rows:
        if not is_pending(row) or is_test_row(row):
            continue
        sid = (row.get("session_id") or "").strip()
        if not sid:
            continue
        ev = (row.get("event") or "").strip().lower()
        prev = chosen.get(sid)
        if prev is None:
            chosen[sid] = row
            order.append(sid)
        elif ev == "first" and (prev.get("event") or "").strip().lower() != "first":
            chosen[sid] = row
    return [chosen[sid] for sid in order]


def pad_stamp(value: str) -> str:
    """Sheets shows "2026-12-08 8:07"; ledger.py wants "2026-12-08 08:07"."""
    text = (value or "").strip()
    m = re.match(r"^(\d{4}-\d{2}-\d{2})[ T](\d{1,2}):(\d{2})(?::\d{2})?$", text)
    if not m:
        return text
    return f"{m.group(1)} {int(m.group(2)):02d}:{m.group(3)}"


def record_args(row: dict[str, str]) -> list[str]:
    args = [
        "record",
        "--name",
        row["name"],
        "--round",
        row["round"],
        "--first-score",
        str(row["first_score"]),
        "--total",
        str(row["total"]),
        "--session-id",
        row["session_id"],
    ]
    if row.get("attempts"):
        args.extend(["--attempts", str(row["attempts"])])
    if row.get("date"):
        args.extend(["--date", pad_stamp(row["date"])])
    if row.get("finished_at"):
        args.extend(["--finished-at", pad_stamp(row["finished_at"])])
    if row.get("wrong_words_first"):
        args.extend(["--wrong-words", row["wrong_words_first"]])
    return args


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv", help="CSV file or - for stdin")
    p.add_argument("--content", help="Raw CSV content (e.g. sheets_read_range ranges[0].content)")
    p.add_argument("--dry-run", action="store_true", help="Print commands only")
    p.add_argument("--push", action="store_true", help=argparse.SUPPRESS)
    p.add_argument("--ledger", default=str(LEDGER_PATH))
    p.add_argument("--run", action="store_true", help="Actually call ledger.py record")
    args = p.parse_args(argv)
    if args.push:
        p.error("장부는 비공개로만 저장합니다. --push를 지워 주세요.")
    if args.csv:
        text = sys.stdin.read() if args.csv == "-" else Path(args.csv).read_text(encoding="utf-8")
    elif args.content:
        text = args.content
    else:
        print("Pass --csv or --content. See the docstring for the routine poll spec.", file=sys.stderr)
        return 2
    selected = pick_rows(parse_csv(text))
    for row in selected:
        cmd = ["python3", str(ROOT / "ledger.py"), "--ledger", args.ledger]
        cmd.extend(record_args(row))
        if args.dry_run or not args.run:
            print(" ".join(cmd))
        if args.run:
            rc = subprocess.call(cmd, cwd=str(ROOT))
            if rc != 0:
                return rc
    print(f"# {len(selected)} session(s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
