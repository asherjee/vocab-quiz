#!/usr/bin/env python3
"""Tests for 외우기 (study) pages."""

from __future__ import annotations

import json
import re
from pathlib import Path

import build


class Fail(Exception):
    pass


def check(cond: bool, msg: str) -> None:
    if not cond:
        raise Fail(msg)

ROOT = Path(__file__).resolve().parent

ROUNDS = [
    ("joy", "day33", "DAY 33", 30),
    ("joy", "day34", "DAY 34", 30),
    ("ian", "unit14", "Unit 14", 25),
    ("ian", "unit15", "Unit 15", 25),
]


def test_study_pages_built() -> None:
    for kid, slug, label, count in ROUNDS:
        path = ROOT / kid / slug / "study.html"
        check(path.is_file(), f"missing {path}")
        html = path.read_text(encoding="utf-8")
        check('name="robots" content="noindex,nofollow"' in html, f"noindex {path}")
        check(label in html, f"title {label}")
        check(html.count('class="pic"') >= 0, "template")
        # word count in DATA
        n = len(re.findall(r'"english":"', html))
        check(n == count, f"{path} has {n} words, expected {count}")
        check(f"../../icons/{slug}/" in html, f"icon path {slug}")
        # icon file for first word exists
        m = re.search(rf'"icon":"../../icons/{slug}/([^"]+)"', html)
        check(bool(m), f"no icon in {path}")
        icon = ROOT / "icons" / slug / m.group(1)
        check(icon.is_file(), f"missing icon {icon}")


def test_study_pages_have_no_web3forms() -> None:
    for kid, slug, _label, _n in ROUNDS:
        html = (ROOT / kid / slug / "study.html").read_text(encoding="utf-8")
        low = html.lower()
        check("web3forms" not in low, f"web3forms leaked in {kid}/{slug}")
        check("access_key" not in low and "accesskey" not in low, f"access key in {kid}/{slug}")
        check("api.web3forms.com" not in low, "endpoint")


def test_study_page_has_flashcard_features() -> None:
    html = (ROOT / "ian" / "unit15" / "study.html").read_text(encoding="utf-8")
    check("알아요" in html and "아직 몰라요" in html, "rate buttons")
    check("speechSynthesis" in html and "en-US" in html, "pronunciation")
    check("영어 가리기" in html and "목록" in html, "list toggle")
    check("vocab-quiz-study:v1:" in html, "localStorage key")
    check("⭐ 다시 보기" in html, "review flag")
    check("../../data/ledger.json" in html, "ledger fetch for wrong words")
    check("이 시험 보러 가기" in html, "test CTA")
    check("function orderStudyWords" in html, "client order fn")


def test_kid_pages_put_study_before_quiz() -> None:
    for kid in ("joy", "ian"):
        html = (ROOT / kid / "index.html").read_text(encoding="utf-8")
        check("✨ 외우기" in html, f"{kid} missing 외우기")
        static = html.split("function roundCard", 1)[0]
        dynamic = html.split("function roundCard", 1)[1].split("function reviewCard", 1)[0]
        for source in (static, dynamic):
            check(0 <= source.find("연습하기") < source.find("시험보기") < source.find("✨ 외우기"), f"{kid} button order")
            check('-practice.html' in source, "practice link")
        check("grid-template-columns: repeat(2, minmax(0, 1fr));" in static, "parallel links")
        check('class="go study"' in html, "study button class")
        review_fn = html[html.find("function reviewCard"): html.find("async function load")]
        check("외우기" not in review_fn, "review card should not have 외우기")


def test_order_study_words_flags_first() -> None:
    words = [
        {"english": "attack", "korean": "공격"},
        {"english": "smooth", "korean": "부드러운"},
        {"english": "engine", "korean": "엔진"},
        {"english": "grade", "korean": "성적"},
    ]
    ordered = build.order_study_words(words, ["engine(선택)", "grade", "engine", "missing"])
    check([w["english"] for w in ordered] == ["engine", "grade", "attack", "smooth"], ordered)
    check(build.bare_study_word("policy(선택)") == "policy", "bare")
    check(build.order_study_words(words, []) == words, "no wrongs keeps order")



def test_review_pages_replace_mix() -> None:
    for kid, name in (("joy", "Joy"), ("ian", "Ian")):
        mix = ROOT / kid / "mix.html"
        check(not mix.exists(), f"{mix} should be removed")
        path = ROOT / kid / "review.html"
        check(path.is_file(), f"missing {path}")
        html = path.read_text(encoding="utf-8")
        check('name="robots" content="noindex,nofollow"' in html, f"noindex {path}")
        check("오늘의 복습" in html, f"title {path}")
        check('"review":true' in html or '"review": true' in html, f"review flag {path}")
        check('"kid":"' + name + '"' in html or '"kid": "' + name + '"' in html, f"kid lock {path}")
        check("creditReviewPlan" in html, "plan fn")
        check("90% 기준(내림)" in html or "개 이상 맞히면 크레딧" in html, "90% copy")
        check("섞어 풀기" not in html, f"mix leftover in {path}")
        index = (ROOT / kid / "index.html").read_text(encoding="utf-8")
        check("섞어 풀기" not in index, f"mix card on {kid} index")
        check("90% 기준(내림)" in index, f"90% on {kid} index")
        check("80% 기준(내림)" in index, f"80% on {kid} index")
        check("review.html" in index, f"review link on {kid} index")
    unit = (ROOT / "quizzes" / "unit15.html").read_text(encoding="utf-8")
    check("function creditNewNeeded" in unit, "new needed helper")
    check("function creditQuizState" in unit, "quiz state helper")
    check("function creditStartCopy" in unit, "start copy helper")
    check("function applyQuizCopy" in unit, "applyQuizCopy")
    check("function newRoundStartMessage" not in unit, "removed newRoundStartMessage")
    check("function applyReviewCopy" not in unit, "removed applyReviewCopy")
    check("개 이상 맞히면 크레딧" in unit and "개까지 틀려도 통과" in unit, "new-round start copy")
    check("연습이라 크레딧은 없어요" in unit, "practice copy")
    check("오늘은 크레딧 받는 시험을 이미 두 개 해서" in unit, "cap copy")
    check("오늘은 이미 이 시험을 해서" in unit, "already-today copy")
    credits = (ROOT / "credits.html").read_text(encoding="utf-8")
    check("오늘의 복습" in credits and "90% 기준(내림)" in credits, "credits 90%")
    check("처음 보는 시험" in credits and "80% 기준(내림)" in credits, "credits 80%")
    check("섞어 풀기" not in credits, "mix leftover on credits")


def test_quiz_answer_inputs_disable_suggestions() -> None:
    """Answer inputs stay type=text but turn off autocomplete/autocorrect/spellcheck."""
    pages = sorted((build.ROOT / "quizzes").glob("*.html")) + [
        build.ROOT / k / "review.html" for k in ("ian", "joy")
    ]
    for page in pages:
        if not page.is_file():
            continue
        html = page.read_text(encoding="utf-8")
        i = html.index('input.className = "answer"')
        block = html[i - 120 : i + 900]
        for needle in ('input.type = "text"', '"autocomplete", "off"', '"autocorrect", "off"',
                       '"autocapitalize", "off"', '"spellcheck", "false"', '"data-gramm", "false"'):
            assert needle in block, (page.name, needle)


def run_study_tests() -> list:
    return [
        test_review_pages_replace_mix,
        test_study_pages_built,
        test_study_pages_have_no_web3forms,
        test_study_page_has_flashcard_features,
        test_kid_pages_put_study_before_quiz,
        test_generated_practice_uses_own_round_with_no_result_endpoint,
        test_order_study_words_flags_first,
        test_quizzes_have_no_icons,
        test_quiz_answer_inputs_disable_suggestions,
    ]


def test_quizzes_have_no_icons() -> None:
    """Tests (incl. review) never show images/icons; only study pages do."""
    quizzes = sorted((build.ROOT / "quizzes").glob("*.html"))
    assert quizzes
    for q in quizzes:
        html = q.read_text(encoding="utf-8")
        assert "q-icon" not in html, q.name
        assert '"icon"' not in html, q.name
        assert "../icons/" not in html, q.name
        assert "Twemoji" not in html, q.name
    for kid in ("ian", "joy"):
        review = build.ROOT / kid / "review.html"
        if review.is_file():
            html = review.read_text(encoding="utf-8")
            assert '"icon"' not in html and "q-icon" not in html, review.name


def test_generated_practice_uses_own_round_with_no_result_endpoint() -> None:
    for kid, slug, _label, n in ROUNDS:
        practice_html = (ROOT / "quizzes" / f"{slug}-practice.html").read_text(encoding="utf-8")
        official_html = (ROOT / "quizzes" / f"{slug}.html").read_text(encoding="utf-8")
        get_data = lambda html: json.loads(re.search(r"const DATA = (.*?);\n", html).group(1))
        practice, official = get_data(practice_html), get_data(official_html)
        check(practice["practice"] is True and "practice" not in official, f"{slug} independent modes")
        check(practice["words"] == official["words"] and len(practice["words"]) == n, f"{slug} same round contents")
        check(not any(k in practice for k in ("web3forms", "accessKey", "appsScriptUrl")), "practice no credentials/endpoints")
        check('src="../gem.js"' not in practice_html and 'src="../gem.js"' in official_html, "practice cannot flush a queued official result")
        check("반영되지 않아요" in practice_html, "practice notice")
