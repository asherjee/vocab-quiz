"""Joy 중학영문법 클리어 2: 소단원 두 개를 30문제 시험 하나로 합친다 (사용자 결정 2027-01-01, 1/3 공개분부터).

원본 단원 JSON(content/grammar/clear2-cCCuU.json)은 그대로 두고 합친 JSON 과 rounds.json 회차를 다시 만든다.
- 설명: 두 소단원의 단계를 이어 붙인다. 실전: 소단원당 책 문제 15개를 번갈아. 복습용 새 예문(bank)은 전부.
- 짝이 없는 마지막 소단원(1-4)은 원래 회차(20문제) 그대로 마지막 날에 혼자 연다.
다시 실행해도 같은 결과: python3 tools/grammar_pairs.py
"""
import json
import re
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

CONTENT = Path(__file__).resolve().parent.parent / "content"
GRAMMAR = CONTENT / "grammar"
START = date(2027, 1, 3)  # 일요일. 이후 목·일
PER_UNIT = 15
UNITS = ["c10u1", "c10u2", "c09u1", "c09u2", "c08u1", "c08u2", "c07u1", "c07u2", "c07u3", "c06u1", "c06u2", "c06u3",
         "c05u1", "c05u2", "c04u1", "c04u2", "c03u1", "c03u2", "c03u3", "c02u1", "c02u2", "c01u1", "c01u2", "c01u3", "c01u4"]
TOPICS = {  # 회차 제목 (원래 소단원 제목)
    "c10u1": "시간·이유·조건의 접속사", "c10u2": "명령문 + and / or, 짝을 이루는 접속사",
    "c09u1": "감각동사, 수여동사", "c09u2": "목적격보어가 필요한 동사",
    "c08u1": "원급, 비교급, 최상급", "c08u2": "다양한 비교 표현",
    "c07u1": "부정대명사 I (one, another, other)", "c07u2": "부정대명사 II (each, every, both, all, some, any)",
    "c07u3": "재귀대명사", "c06u1": "수동태의 기본 개념", "c06u2": "수동태의 여러 가지 형태", "c06u3": "주의해야 할 수동태",
    "c05u1": "현재분사와 과거분사", "c05u2": "분사구문", "c04u1": "동명사의 역할", "c04u2": "동명사와 to부정사",
    "c03u1": "to부정사의 명사적 용법", "c03u2": "to부정사의 형용사적·부사적 용법", "c03u3": "to부정사의 의미상 주어, to부정사 구문",
    "c02u1": "can, may, will", "c02u2": "must, should, had better, used to",
    "c01u1": "현재시제, 과거시제, 미래시제", "c01u2": "현재진행형, 과거진행형", "c01u3": "현재완료의 개념", "c01u4": "현재완료의 쓰임",
}


def num(u: str) -> str:
    return f"{int(u[1:3])}-{u[4:]}"


def load(u: str) -> dict:
    return json.loads((GRAMMAR / f"clear2-{u}.json").read_text(encoding="utf-8"))


def intro(doc: dict) -> str:
    """첫 문장("이제 책 문제를 섞어서 풀어요.")은 빼고 풀이 요령만"""
    return re.sub(r"^이제 [^.<]*?(풀어요|풀어 보세요|풀어 봅니다)\.\s*", "", doc["finalIntro"])


def pick(final: list[dict], n: int) -> list[dict]:
    """n 개만 남긴다: 가장 많이 나온 개념에서 뒤쪽 문제부터 빼서 모든 개념이 남게 한다. 순서는 책 그대로."""
    keep = list(final)
    while len(keep) > n:
        c, k = Counter(x["c"] for x in keep).most_common(1)[0]
        assert k > 1, "개념이 빠져요"
        keep.pop(max(i for i, x in enumerate(keep) if x["c"] == c))
    return keep


def merge(a: str, b: str) -> dict:
    A, B = load(a), load(b)
    assert not set(A["concepts"]) & set(B["concepts"]), (a, b, "개념 이름이 겹쳐요")
    steps = []
    for u, doc in ((a, A), (b, B)):
        for s in doc["steps"]:
            steps.append({**s, "tag": re.sub(r"^\d+단계", f"{len(steps) + 1}단계 · {num(u)}", s["tag"])})
    final = [q for pair in zip(pick(A["final"], PER_UNIT), pick(B["final"], PER_UNIT)) for q in pair]
    bank = A["bank"] + B["bank"]
    ids = [x["id"] for x in final + bank]
    assert len(ids) == len(set(ids)) and len(final) == PER_UNIT * 2
    return {
        "title": f"중학영문법 클리어 2 · {num(a)} + {num(b)}",
        "source": f'{A["source"]} / {B["source"]}',
        "concepts": {**A["concepts"], **B["concepts"]},
        "finalIntro": f"두 단원 문제가 번갈아 나와요.<br><b>{num(a)}</b> · {intro(A)}<br><b>{num(b)}</b> · {intro(B)}",
        "steps": steps, "final": final, "bank": bank,
        "summary": f"<b>{num(a)}</b> {A['summary']}<br><br><b>{num(b)}</b> {B['summary']}",
    }


def main() -> None:
    path = CONTENT / "rounds.json"
    cfg = json.loads(path.read_text(encoding="utf-8"))
    day, new = START, []
    for i in range(0, len(UNITS), 2):
        us = UNITS[i:i + 2]
        slug = "clear2-" + "-".join(us)
        if len(us) == 2:
            (GRAMMAR / f"{slug}.json").write_text(json.dumps(merge(*us), ensure_ascii=False, indent=1), encoding="utf-8")
        label = "·".join(num(u) for u in us)
        new.append({"slug": slug, "kid": "Joy", "kind": "grammar", "heading": f"Grammar {label}", "shortLabel": f"문법 {label}",
                    "topic": " / ".join(TOPICS[u] for u in us), "released": day.isoformat(), "release_time": "00:00"})
        day += timedelta(days=4 if day.weekday() == 6 else 3)  # 일→목 4일, 목→일 3일
    old = [i for i, r in enumerate(cfg["rounds"]) if r["slug"].startswith("clear2-") and r["released"] >= START.isoformat()]
    at = old[0]
    rest = [r for i, r in enumerate(cfg["rounds"]) if i not in set(old)]
    cfg["rounds"] = rest[:at] + new + rest[at:]
    path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for r in new:
        print(r["released"], r["shortLabel"], r["topic"])


if __name__ == "__main__":
    main()
