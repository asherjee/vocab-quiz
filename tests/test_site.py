"""생성된 정적 사이트 점검 (python3 -m unittest discover -s tests)."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

FORBIDDEN = ("ledger.json", "docs.google.com", "script.google.com", "credit-helpers", "boxes-config")


def pages() -> list[Path]:
    return sorted(p for p in build.build_all() if p.suffix == ".html")


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = pages()

    def test_build_is_deterministic(self):
        before = {p: p.read_bytes() for p in self.pages}
        build.build_all()
        for p, data in before.items():
            self.assertEqual(p.read_bytes(), data, p)

    def test_quizzes_have_no_images(self):
        # 단어 시험(공식·연습·복습)에는 아이콘·이미지를 넣지 않는다 (그림이 답 힌트가 되므로).
        # 문법 배우며 풀기(만화 캐릭터 그림)는 예외: 그림이 답과 상관없다.
        grammar = {f"{r['slug']}.html" for r in build.load_config()["rounds"] if r.get("kind") == "grammar"}
        quiz_pages = [p for p in self.pages if (p.parent.name == "quizzes" and p.name not in grammar)
                      or p.name.startswith("review") and "study" not in p.name]
        self.assertTrue(quiz_pages)
        for p in quiz_pages:
            text = p.read_text(encoding="utf-8")
            self.assertNotIn("<img", text, p)
            self.assertNotIn('"icon"', text, p)

    def test_answer_inputs_disable_suggestions(self):
        text = (build.SITE / "quizzes" / "day35.html").read_text(encoding="utf-8")
        for attr in ('"autocomplete", "off"', '"autocorrect", "off"', '"autocapitalize", "off"',
                     '"spellcheck", "false"', '"data-gramm", "false"', '"data-enable-grammarly", "false"'):
            self.assertIn(attr, text)

    def test_practice_and_study_flags(self):
        practice = (build.SITE / "quizzes" / "day35-practice.html").read_text(encoding="utf-8")
        self.assertIn('"practice":true', practice)
        official = (build.SITE / "quizzes" / "day35.html").read_text(encoding="utf-8")
        self.assertIn('"practice":false', official)
        for p in self.pages:
            if p.name == "study.html" or p.name == "review-study.html":
                self.assertNotIn("submitResult", p.read_text(encoding="utf-8"), p)

    def test_no_private_or_old_endpoints(self):
        site = build.SITE
        for p in list(site.glob("*.html")) + list(site.glob("*/*.html")) + list(site.glob("*/*/*.html")) + list((site / "assets").glob("*")):
            if "node_modules" in p.parts or "worker" in p.parts:
                continue
            text = p.read_text(encoding="utf-8")
            for bad in FORBIDDEN:
                self.assertNotIn(bad, text, f"{p}: {bad}")

    def test_relative_links_exist(self):
        for p in self.pages:
            text = p.read_text(encoding="utf-8")
            for ref in re.findall(r'(?:href|src)="([^"#?:]+)', text) + re.findall(r'from "([^"]+)"', text):
                if ref.startswith(("http", "mailto")) or "' +" in ref or ref.endswith("/") and (p.parent / ref).is_dir():
                    continue
                target = (p.parent / ref).resolve()
                self.assertTrue(target.exists(), f"{p.relative_to(build.SITE)} → {ref}")

    def test_no_placeholders_left(self):
        for p in self.pages:
            self.assertIsNone(re.search(r"__[A-Z][A-Z_]*__", p.read_text(encoding="utf-8")), p)

    def test_config_is_public_subset(self):
        import json
        cfg = json.loads((build.SITE / "assets" / "config.json").read_text(encoding="utf-8"))
        self.assertEqual(set(cfg) - set(build.PUBLIC_FIELDS), set())
        self.assertNotIn("email", cfg)

    def test_wonders_format_is_70_30(self):
        # 원더스 단어는 신규·복습 모두 빈칸 고르기 70% + 뜻 고르기 30%, 다른 단어는 넘겨받은 형식 그대로
        import json
        html = (build.SITE / "quizzes" / "wonders1.html").read_text(encoding="utf-8")
        self.assertIn('"format":"wonders"', html)
        words = build.load_words("wonders1")["words"]
        items = [{"english": w["english"], "korean": w["korean"], "round": "Wonders 1", "format": "wonders",
                  "example": w["example"], "pos": w["part-of-speech"]} for w in words]
        items.insert(3, {"english": "slope", "korean": "비탈", "round": "Unit 16"})
        js = """
        globalThis.window = { addEventListener() {} };
        const { assignByRound } = await import(process.argv[1]);
        const items = JSON.parse(process.argv[2]);
        const go = () => assignByRound(items, items, "Ian", "2026-12-16", "오늘의 복습", (r) => r.map((w) => ({ ...w, qtype: "type" })));
        console.log(JSON.stringify([go(), go()]));
        """
        r = subprocess.run(["node", "--input-type=module", "-e", js, (build.SITE / "assets" / "app.js").as_uri(),
                            json.dumps(items)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr[-2000:])
        first, second = json.loads(r.stdout)
        self.assertEqual(first, second)  # 하루 동안 같은 형식
        kinds = [w["qtype"] for w in first]
        self.assertEqual((kinds.count("pick"), kinds.count("choice"), kinds[3]), (18, 8, "type"))
        for w in first:
            if w["qtype"] == "type":
                continue
            right = w["example"]["answer"].lower() if w["qtype"] == "pick" else w["korean"]
            self.assertEqual(len(set(w["choices"])), 4, w)
            self.assertIn(right, w["choices"])

    def test_engine_tests_pass(self):
        r = subprocess.run(["node", "--test", *map(str, (ROOT / "engine").glob("*.test.mjs"))],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])


class RedirectTest(unittest.TestCase):
    def test_old_github_pages_addresses_redirect(self):
        import json
        site_url = json.loads((ROOT / "content" / "rounds.json").read_text(encoding="utf-8"))["site_url"]
        built = sorted(str(p.relative_to(build.SITE)) for p in build.build_all() if p.suffix == ".html")
        for rel in built + ["404.html"]:
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn(site_url, text, rel)
            self.assertIn("location.replace", text, rel)
        self.assertIn(f'url={site_url}/joy/"', (ROOT / "joy" / "index.html").read_text(encoding="utf-8"))
        self.assertIn(f'url={site_url}/quizzes/day35.html"', (ROOT / "quizzes" / "day35.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
