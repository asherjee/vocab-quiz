"""content/also.json (빈칸 고르기 보기에서 뺄 단어)이 단어 파일과 맞는지 확인."""
import json
import unittest
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"


class AlsoTest(unittest.TestCase):
    def test_matches_words(self):
        also = json.loads((CONTENT / "also.json").read_text(encoding="utf-8"))
        rounds = json.loads((CONTENT / "rounds.json").read_text(encoding="utf-8"))["rounds"]
        for r in rounds:
            if r.get("kind") == "grammar":
                continue
            words = json.loads((CONTENT / "words" / f'{r["slug"]}.json').read_text(encoding="utf-8"))["words"]
            answers = {w["english"]: w["example"]["answer"].lower() for w in words if (w.get("example") or {}).get("answer")}
            entry = also.get(r["slug"], {})
            self.assertEqual(set(entry), set(answers), r["slug"])  # 새 회차를 넣으면 also.json 도 만들어야 한다
            for english, bad in entry.items():
                self.assertLessEqual(set(bad), set(answers.values()) - {answers[english]}, f'{r["slug"]} {english}')


if __name__ == "__main__":
    unittest.main()
