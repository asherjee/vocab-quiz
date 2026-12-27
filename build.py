#!/usr/bin/env python3
"""영어 단어 시험 사이트 빌드 (Cloudflare Worker 가 dist/ 를 정적 파일로 서빙).

  python3 build.py                 # content/ 기준으로 전체 다시 만들기 (결정적: 두 번 돌려도 같은 결과)
  python3 build.py add --from <폴더> --slug day36 --kid Joy \\
      --heading "DAY 36 Title" --short-label "DAY 36" --topic "Title" [--released 2026-12-10]

원본: content/rounds.json, content/words/<slug>.json, content/icons/<slug>/
템플릿: web/  ·  크레딧 규칙: engine/credit.js (assets/credit.js 로 복사)
크레딧 계산과 기록은 Cloudflare Worker(worker/)가 한다. 이 사이트는 결과를 보내고 받은 값을 보여 줄 뿐이다.
출력: dist/ (git 에 넣지 않음, `cd worker && npm run deploy` 가 올림)
저장소 루트의 페이지들은 예전 GitHub Pages 주소를 새 주소(site_url)로 보내는 안내 페이지다.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
WEB = ROOT / "web"
SITE = ROOT / "dist"
REVIEW_LABEL = "오늘의 복습"
GRAMMAR_REVIEW_LABEL = "오늘의 문법 복습"
# 공개 config.json 에 넣는 필드 (그 밖의 설정은 사이트에 올리지 않는다)
PUBLIC_FIELDS = ("api_url", "exam_mail", "web3forms", "access_key", "kids", "rounds", "boxes")


def load_config() -> dict:
    return json.loads((CONTENT / "rounds.json").read_text(encoding="utf-8"))


def save_config(cfg: dict) -> None:
    (CONTENT / "rounds.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def dumps(obj) -> str:
    """HTML 에 넣는 JSON (</script> 가 끼어들지 않게)."""
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")


def template(name: str) -> str:
    return (WEB / name).read_text(encoding="utf-8")


def fill(text: str, values: dict) -> str:
    for key, value in values.items():
        text = text.replace(f"__{key}__", value)
    left = re.findall(r"__[A-Z][A-Z_]*__", text)
    if left:
        raise SystemExit(f"템플릿 자리표시자가 남았어요: {sorted(set(left))}")
    return text


# ---------- 단어 ----------

def load_words(slug: str) -> dict:
    return json.loads((CONTENT / "words" / f"{slug}.json").read_text(encoding="utf-8"))


def quiz_items(data: dict, label: str) -> list[dict]:
    """시험용 단어: 시험 뜻(test_korean) 우선, 아이콘 없음. assets/app.js quizItems 와 같은 규칙."""
    meaning = {}
    for row in data.get("test_order") or []:
        eng = (row.get("english") or "").strip()
        if eng:
            meaning[eng] = (row.get("test_korean") or row.get("korean") or "").strip()
    out, seen = [], set()
    for row in data.get("words") or []:
        eng = (row.get("english") or "").strip()
        if not eng or eng in seen:
            continue
        seen.add(eng)
        out.append({"english": eng, "korean": meaning.get(eng) or (row.get("korean") or "").strip(), "round": label})
    if not out:
        raise SystemExit(f"{label}: 단어가 없어요")
    return out


_PARTS: dict | None = None


def word_parts(eng: str) -> dict | None:
    """content/parts.json: 접두사·어원·접미사 풀이 {p: 조각, g: 그래서, l: 같은 조각 단어}. 풀이가 분명한 단어만."""
    global _PARTS
    if _PARTS is None:
        f = CONTENT / "parts.json"
        _PARTS = json.loads(f.read_text(encoding="utf-8")) if f.is_file() else {}
    return _PARTS.get(eng.strip().lower())


def study_items(data: dict, slug: str, icon_prefix: str) -> list[dict]:
    """외우기용 단어: 카드 뜻과 아이콘, 단어 풀이(있으면) 포함."""
    out, seen = [], set()
    for row in data.get("words") or []:
        eng = (row.get("english") or "").strip()
        if not eng or eng in seen:
            continue
        seen.add(eng)
        stem = eng.replace(" ", "_")
        icon = CONTENT / "icons" / slug / f"{stem}.png"
        out.append({
            "english": eng,
            "korean": (row.get("card_korean") or row.get("korean") or "").strip(),
            "icon": f"{icon_prefix}{slug}/{stem}.png" if icon.is_file() else "",
        })
        parts = word_parts(eng)
        if parts:
            out[-1]["parts"] = parts
    return out


# ---------- 페이지 ----------

def kid_of(cfg: dict, name: str) -> dict:
    return next(k for k in cfg["kids"] if k["name"] == name)


def render_quiz(cfg: dict, kid: dict, *, heading: str, label: str, topic: str, words: list[dict],
                practice: bool, review: bool, practice_href: str, fmt: str = "") -> str:
    data = {
        "heading": heading, "shortLabel": label, "subjectLabel": label, "topic": topic,
        "kid": kid["name"], "kidSlug": kid["slug"], "nameMode": "select", "names": [kid["name"]],
        "words": words, "practice": practice, "review": review, "practiceHref": practice_href,
    }
    if fmt:
        data["format"] = fmt
    html = fill(template("quiz.html"), {
        "HEADING": heading + (" · 연습하기" if practice else ""),
        "ROOT": "../",
        "DATA": dumps(data),
    })
    if practice:
        html = html.replace(">시험 결과</h2>", ">연습 결과</h2>")
    return html


def render_study(kid: dict, *, title: str, slug: str, words: list[dict], root: str,
                 home: str, practice: str, quiz: str, review: bool) -> str:
    data = {"kid": kid["name"], "kidSlug": kid["slug"], "slug": slug, "round": title, "topic": title,
            "quiz": quiz, "words": words, "review": review, "root": root}
    return fill(template("study.html"), {
        "TITLE": title, "KID": kid["name"], "HOME": home, "PRACTICE": practice, "QUIZ": quiz, "DATA": dumps(data),
    })


def release_at(kid: dict, r: dict) -> str:
    """회차 공개 시각 "YYYY-MM-DD HH:MM" (engine/credit.js releaseAt 과 같은 규칙). 공개일이 없으면 ""."""
    if not r.get("released"):
        return ""
    return f'{r["released"]} {r.get("release_time") or kid.get("release_time") or "00:00"}'


def render_kid(kid: dict, rounds: list[dict], counts: dict[str, int]) -> str:
    cards, gcards = [], []
    for r in reversed(rounds):  # 최근 회차가 위로
        if r.get("kind") == "grammar":
            gcards.append(
                f'''      <div class="card" data-round="{r["shortLabel"]}" data-kind="grammar" data-released="{release_at(kid, r)}" hidden>
        <div class="label">{r["shortLabel"]}</div>
        <h2>📘 {r.get("topic") or r["heading"]}</h2>
        <div class="meta">만화로 배우기 + 책 문제 {counts[r["slug"]]}문제</div>
        <div class="actions">
          <a class="go practice" href="../quizzes/{r["slug"]}.html?practice=1">연습하기</a>
          <a class="go test" href="../quizzes/{r["slug"]}.html">배우며 풀기</a>
        </div>
      </div>''')
            continue
        cards.append(
            f'''      <div class="card" data-round="{r["shortLabel"]}" data-released="{release_at(kid, r)}" hidden>
        <div class="label">{r["shortLabel"]}</div>
        <h2>{r.get("topic") or r["heading"]}</h2>
        <div class="meta">{counts[r["slug"]]}문제</div>
        <div class="actions">
          <a class="go practice" href="../quizzes/{r["slug"]}-practice.html">연습하기</a>
          <a class="go test" href="../quizzes/{r["slug"]}.html">시험보기</a>
          <a class="go study" href="{r["slug"]}/study.html">✨ 외우기</a>
        </div>
      </div>''')
    labels = {r["slug"]: r["shortLabel"] for r in rounds}
    return fill(template("kid.html"), {
        "NAME": kid["name"], "SLUG": kid["slug"],
        "CARDS": "\n".join(cards) or "      <p>아직 시험이 없어요.</p>",
        "GCARDS": "\n".join(gcards),
        "HASGRAMMAR": "1" if gcards else "",
        "LABELS": dumps(labels),
    })


def render_index(cfg: dict) -> str:
    cards = []
    for k in cfg["kids"]:
        n = sum(1 for r in cfg["rounds"] if r.get("kid") == k["name"])
        cards.append(
            f'''      <a class="card" href="{k["slug"]}/" data-kid="{k["slug"]}">
        <h2>{k["name"]}</h2>
        <div class="dash"><div class="meta">시험 {n}개</div></div>
        <span class="go">{k["name"]} 들어가기 →</span>
      </a>''')
    return fill(template("index.html"), {"CARDS": "\n".join(cards)})


def sync_tree(src: Path, dst: Path) -> None:
    """src 를 dst 로 맞춘다 (바뀐 파일만 복사, src 에 없는 파일은 지움)."""
    want = {p.relative_to(src) for p in src.rglob("*") if p.is_file()}
    if dst.exists():
        for p in sorted(dst.rglob("*"), reverse=True):
            rel = p.relative_to(dst)
            if p.is_file() and rel not in want:
                p.unlink()
            elif p.is_dir() and not any(p.iterdir()):
                p.rmdir()
    for rel in sorted(want):
        a, b = src / rel, dst / rel
        if not b.exists() or a.read_bytes() != b.read_bytes():
            b.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(a, b)


def redirect_page(site_url: str, rel: str) -> str:
    """예전 GitHub Pages 주소 → 새 주소 (경로·쿼리 유지)."""
    target = site_url.rstrip("/") + "/" + ("" if rel == "index.html" else rel.removesuffix("index.html"))
    return f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>주소가 바뀌었어요</title>
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace({json.dumps(site_url.rstrip("/"))} + location.pathname.replace(/^\/vocab-quiz/, "") + location.search + location.hash);</script>
</head><body style="font-family:sans-serif;padding:24px">
<p>단어 시험 주소가 바뀌었어요. <a href="{target}">새 주소로 가기</a></p>
</body></html>
"""


def write_redirects(site_url: str, pages: list[str]) -> list[Path]:
    out = []
    for rel in pages + ["404.html"]:
        path = ROOT / rel
        write(path, redirect_page(site_url, "index.html" if rel == "404.html" else rel))
        out.append(path)
    return out


def build_all() -> list[Path]:
    cfg = load_config()
    written: list[Path] = []

    def out(rel: str, text: str) -> None:
        write(SITE / rel, text)
        written.append(SITE / rel)

    # 단어·아이콘 원본을 그대로 복사 (복습 화면이 content/words 를 읽고, 외우기 화면이 아이콘을 씀)
    for sub in ("words", "icons", "audio", "grammar"):
        sync_tree(CONTENT / sub, SITE / "content" / sub)
    also = CONTENT / "also.json"  # 빈칸 고르기 보기에서 뺄 단어 (도전 복습)
    out("content/also.json", also.read_text(encoding="utf-8") if also.is_file() else "{}\n")
    out("robots.txt", "User-agent: *\nDisallow: /\n")

    # 공용 자산
    public = {k: cfg[k] for k in PUBLIC_FIELDS if k in cfg}
    out("assets/config.json", json.dumps(public, ensure_ascii=False, indent=2) + "\n")
    out("assets/credit.js", (ROOT / "engine" / "credit.js").read_text(encoding="utf-8"))
    out("assets/app.js", template("app.js"))
    boxes = dumps(cfg.get("boxes") or {})
    out("assets/gem.js", f"window.VOCAB_BOXES = {boxes};\n" + template("gem.js"))

    out("index.html", render_index(cfg))
    out("credits.html", template("credits.html"))

    counts: dict[str, int] = {}
    for kid in cfg["kids"]:
        rounds = [r for r in cfg["rounds"] if r.get("kid") == kid["name"]]
        all_study: list[dict] = []
        has_grammar = False
        for r in rounds:
            slug, label = r["slug"], r["shortLabel"]
            if r.get("kind") == "grammar":
                # 문법 배우며 풀기: 설명 + 확인 문제 + 실전(신규 시험으로 제출). 복습·외우기 없음.
                g = json.loads((CONTENT / "grammar" / f"{slug}.json").read_text(encoding="utf-8"))
                counts[slug] = len(g["final"])
                data = {"kid": kid["name"], "kidSlug": kid["slug"], "label": label, "heading": r["heading"],
                        "steps": g["steps"], "final": g["final"], "summary": g.get("summary", ""),
                        "finalIntro": g.get("finalIntro", "")}
                has_grammar = True  # 복습 문제(bank)가 없는 단원만 있으면 문법 복습 화면은 "오늘은 없어요"
                out(f"quizzes/{slug}.html", fill(template("grammar.html"), {
                    "TITLE": f'{r["heading"]} ({kid["name"]})', "KIDSLUG": kid["slug"], "DATA": dumps(data)}))
                continue
            data = load_words(slug)
            items = quiz_items(data, label)
            counts[slug] = len(items)
            fmt = r.get("format") or ""
            if is_wonders(r) and fmt != "wonders":
                raise SystemExit(f'{label}: 원더스 회차는 rounds.json 에 "format": "wonders" 가 있어야 해요')
            if fmt == "wonders":
                # 원더스(빈칸 고르기 70% + 뜻 고르기 30%, assets/app.js wondersFormat): 예문과 품사를 같이 넣는다 (시험에 아이콘은 여전히 없음)
                rows = {(w.get("english") or "").strip(): w for w in data.get("words") or []}
                for it in items:
                    w = rows.get(it["english"]) or {}
                    if not (w.get("example") or {}).get("en"):
                        raise SystemExit(f"{label}: {it['english']} 예문이 없어요 (원더스 빈칸 고르기)")
                    it["example"] = w["example"]
                    it["pos"] = w.get("part-of-speech") or ""
            topic = r.get("topic") or r["heading"]
            for practice in (False, True):
                name = f"quizzes/{slug}{'-practice' if practice else ''}.html"
                out(name, render_quiz(cfg, kid, heading=r["heading"], label=label, topic=topic, words=items,
                                      practice=practice, review=False, practice_href=f"{slug}-practice.html", fmt=fmt))
            out(f"{kid['slug']}/{slug}/study.html", render_study(
                kid, title=label, slug=slug, words=study_items(data, slug, "../../content/icons/"), root="../../",
                home="../", practice=f"../../quizzes/{slug}-practice.html", quiz=f"../../quizzes/{slug}.html", review=False))
            all_study += study_items(data, slug, "../content/icons/")

        # 오늘의 복습: 단어는 그날 서버 상태(status.review)로 브라우저에서 정한다
        for practice in (False, True):
            name = f"{kid['slug']}/review{'-practice' if practice else ''}.html"
            out(name, render_quiz(cfg, kid, heading=f"{REVIEW_LABEL} ({kid['name']})", label=REVIEW_LABEL,
                                  topic=REVIEW_LABEL, words=[], practice=practice, review=True,
                                  practice_href="review-practice.html"))
        out(f"{kid['slug']}/review-study.html", render_study(
            kid, title=REVIEW_LABEL, slug="review", words=all_study, root="../", home="./",
            practice="review-practice.html", quiz="review.html", review=True))
        if has_grammar:
            # 오늘의 문법 복습: 문제는 그날 서버 상태(status.grammarReview)로 브라우저에서 정한다 (?practice=1 이면 연습)
            data = {"kid": kid["name"], "kidSlug": kid["slug"], "label": GRAMMAR_REVIEW_LABEL, "heading": GRAMMAR_REVIEW_LABEL,
                    "review": True, "steps": [], "final": [], "summary": "",
                    "finalIntro": "새 예문으로 배운 문법을 다시 풀어요. 틀렸던 개념이 먼저 나와요. 답을 고르면 바로 해설이 나와요."}
            out(f"{kid['slug']}/grammar-review.html", fill(template("grammar.html"), {
                "TITLE": f"{GRAMMAR_REVIEW_LABEL} ({kid['name']})", "KIDSLUG": kid["slug"], "DATA": dumps(data)}))
        out(f"{kid['slug']}/index.html", render_kid(kid, rounds, counts))
    if cfg.get("site_url"):
        pages = sorted(str(p.relative_to(SITE)) for p in written if p.suffix == ".html")
        write_redirects(cfg["site_url"], pages)
    return written


# ---------- 새 회차 ----------

def is_wonders(r: dict) -> bool:
    """원더스 회차인지 (slug 가 wonders 로 시작). 원더스는 항상 format "wonders" 로 낸다 (사용자 결정 2026-12-16)."""
    return r["slug"].lower().startswith("wonders")


def seoul_today() -> str:
    return (datetime.now(timezone.utc) + timedelta(hours=9)).strftime("%Y-%m-%d")


def add_round(args: argparse.Namespace) -> None:
    src = Path(args.src).expanduser().resolve()
    if not (src / "words.json").is_file():
        raise SystemExit(f"words.json 이 없어요: {src}")
    cfg = load_config()
    if args.kid not in {k["name"] for k in cfg["kids"]}:
        raise SystemExit(f"아이 이름을 확인해 주세요: {args.kid}")
    if any(r["slug"] == args.slug for r in cfg["rounds"]):
        raise SystemExit(f"이미 있는 회차예요: {args.slug}")
    shutil.copyfile(src / "words.json", CONTENT / "words" / f"{args.slug}.json")
    if (src / "icons").is_dir():
        dst = CONTENT / "icons" / args.slug
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src / "icons", dst)
    cfg["rounds"].append({
        "slug": args.slug, "kid": args.kid, "heading": args.heading, "shortLabel": args.short_label,
        "topic": args.topic or args.heading, "released": args.released or seoul_today(),
    })
    if is_wonders(cfg["rounds"][-1]):
        cfg["rounds"][-1]["format"] = "wonders"
    save_config(cfg)
    print(f"추가: {args.kid} {args.short_label}")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("add", help="새 회차 추가 후 전체 빌드")
    a.add_argument("--from", dest="src", required=True)
    a.add_argument("--slug", required=True)
    a.add_argument("--kid", required=True)
    a.add_argument("--heading", required=True)
    a.add_argument("--short-label", required=True)
    a.add_argument("--topic", default="")
    a.add_argument("--released", default="", help="YYYY-MM-DD (기본: 오늘, 서울)")
    args = p.parse_args(argv)
    if args.cmd == "add":
        add_round(args)
    files = build_all()
    print(f"빌드 완료: {len(files)}개 파일")
    return 0


if __name__ == "__main__":
    sys.exit(main())
