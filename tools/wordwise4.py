"""조이 단어: Word Wise 4 (DAY 1~25) → content/words/ww4-dayNN.json + 아이콘 + 회차 등록

원본: Google Drive 단어장/Joy/word wise4.pdf 사진을 agy(gemini-helium-high)로 추출한 tools/wordwise4.json
(2026-12-26, 맥 문자 인식으로 교차 확인). 책의 뜻과 예문을 그대로 쓴다.
공개: DAY 1 = 2026-12-28, 매주 월·수 17:00. 빠진 쪽이 있는 DAY(SKIP)는 날짜만 비워 두고 등록하지 않는다.
다시 실행해도 같은 결과. 실행: python3 tools/wordwise4.py
"""
import datetime as dt
import json
import random
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SRC = json.loads((ROOT / "tools" / "wordwise4.json").read_text(encoding="utf-8"))
START = dt.date(2026, 12, 28)
SKIP = {18: "104쪽(1~7번)", 23: "134쪽(17~25번)"}  # 사진에 없는 쪽

# 책의 (선택)·/ 표시를 시험에서 쓸 수 있는 한 가지 모양으로
ENGLISH = {
    "turn one's back (on)": "turn one's back", "meet the needs/requirements": "meet the needs",
    "cut back (on)": "cut back", "speak volumes (about)": "speak volumes",
    "speak well/ill of": "speak well of", "think ahead (to)": "think ahead",
}
POS = {"proper": "adj.", "widespread": "adj."}  # 책에 품사가 없거나 잘못 인쇄됨
FIX = {"처벌받고 않고": "처벌받지 않고", "get stated": "get started", "(+to) ~에서 시작되다": "(+in) ~에서 시작되다"}  # 책의 오타


def clean(s):
    s = re.sub(r"\s*·\s*", "·", s.replace("〈", "(").replace("〉", ")"))
    s = re.sub(r"\s+", " ", s).strip()
    for a, b in FIX.items():
        s = s.replace(a, b)
    return s


def example(e):
    """빈칸으로 만들 수 있는(정답이 한 덩어리로 나오는) 첫 예문."""
    for x in e["examples"]:
        en, answer = clean(x["en"]), clean(x["answer"])
        if answer and re.search(r"(?<![A-Za-z])" + re.escape(answer) + r"(?![A-Za-z])", en):
            return {"en": en, "ko": clean(x["ko"]), "answer": answer}
    return None


def icons():
    """이모지 → 이미 있는 아이콘 파일."""
    out = {}
    for f in sorted((CONTENT / "words").glob("*.json")):
        if f.stem.startswith("ww4-"):
            continue
        for w in json.loads(f.read_text(encoding="utf-8"))["words"]:
            p = CONTENT / "icons" / f.stem / f"{w['english'].replace(' ', '_')}.png"
            if w.get("emoji") and p.is_file():
                out.setdefault(w["emoji"], p)
    return out


def main():
    extra = json.loads((ROOT / "tools" / "wordwise4_extra.json").read_text(encoding="utf-8"))
    have = icons()
    cfg_path = CONTENT / "rounds.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
    cfg["rounds"] = [r for r in cfg["rounds"] if not r["slug"].startswith("ww4-")]
    for day in range(1, 26):
        if day in SKIP:
            continue
        slug = f"ww4-day{day:02d}"
        words = []
        icon_dir = CONTENT / "icons" / slug
        shutil.rmtree(icon_dir, ignore_errors=True)
        icon_dir.mkdir(parents=True)
        for i, e in enumerate(SRC[str(day)], 1):
            eng = ENGLISH.get(e["english"], e["english"])
            groups = {}
            for s in e["senses"]:
                groups.setdefault(POS.get(eng) or s["pos"] or "phr.", []).append(clean(s["ko"]))
            korean = " / ".join("; ".join(v) for v in groups.values())
            if e["english"] == "speak well/ill of":
                korean = "~를 칭찬하다"
            w = {"no": i, "english": eng, "korean": korean, "card_korean": korean,
                 "part-of-speech": "/".join(groups), "emoji": (extra.get(e["english"]) or {}).get("emoji", "")}
            if w["emoji"] in have:
                shutil.copyfile(have[w["emoji"]], icon_dir / f"{eng.replace(' ', '_')}.png")
            else:
                w["emoji"] = ""
            ex = example(e)
            if ex:
                w["example"] = ex
            words.append(w)
        assert len({w["english"] for w in words}) == len(words), day
        order = words[:]
        random.Random(400 + day).shuffle(order)
        pages = sorted({e["page"] for e in SRC[str(day)]})
        title = "숙어와 연어" if day % 5 == 0 else "Word Wise 4"
        data = {"day": day, "title": title, "book": "Word Wise 4", "book_range": [pages[0], pages[-1]], "shuffle_seed": 400 + day,
                "test_order": [{"number": n, "english": w["english"], "korean": w["korean"],
                                "test_korean": w["korean"].replace(" / ", "; "), "pos": w["part-of-speech"], "no": w["no"]}
                               for n, w in enumerate(order, 1)],
                "words": words}
        (CONTENT / "words" / f"{slug}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        released = START + dt.timedelta(days=(day - 1) // 2 * 7 + (day - 1) % 2 * 2)  # 월, 수
        if day == 2:
            released = START  # DAY 1·2 는 첫날 함께 공개 (2026-12-28 사용자 요청)
        cfg["rounds"].append({"slug": slug, "kid": "Joy", "heading": f"Word Wise 4 · DAY {day}", "shortLabel": f"DAY {day}",
                              "topic": title, "released": released.isoformat()})
    # 어원 풀이: 이미 있는 단어는 그대로 둔다
    parts_path = CONTENT / "parts.json"
    parts = json.loads(parts_path.read_text(encoding="utf-8"))
    for eng, x in extra.items():
        if x.get("p") and x.get("g") and " " not in eng:
            parts.setdefault(eng.lower(), {k: x[k] for k in ("g", "l", "p") if x.get(k)})
    parts_path.write_text(json.dumps(dict(sorted(parts.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    cfg_path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
