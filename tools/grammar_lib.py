# 문법 단원 JSON 공통 도구 (Galaxy Grammar 2 단원 생성 스크립트가 같이 쓴다)
# 만화식 설명: 장면(말풍선) → 🔍 찾아봐(규칙을 스스로 발견) → 🔑 비밀 규칙 → 바로 풀어 보기
# 캐릭터 그림: content/grammar/chars/<이름>-<표정>.webp (happy 는 사용자 제공 그림, 놀람·고민은 agy(Gemini) 생성, 2026-12-20). 페이지 기준 ../content/grammar/chars/
import json

CHAR_NAMES = {"pip": "핍", "momo": "모모", "bear": "곰 아저씨"}
# 말하는 캐릭터 (이름-표정). 표정: happy / surprised / thinking
FOX, PANDA, BEAR = "pip-happy", "momo-happy", "bear-happy"
FOX_Q, PANDA_Q, BEAR_Q = "pip-surprised", "momo-surprised", "bear-surprised"
FOX_T, PANDA_T, BEAR_T = "pip-thinking", "momo-thinking", "bear-thinking"


def q(s, o, a, w, id=None, c=None):
    """문제 하나: s 문장(빈칸 ____), o 보기, a 정답 번호, w 해설(HTML), id·c 는 실전·복습 문제용"""
    d = {"s": s, "o": o, "a": a, "w": w}
    if id:
        d["id"] = id
    if c:
        d["c"] = c
    return d


def who(key):
    name, _mood = key.split("-")
    return f'<img class="who" src="../content/grammar/chars/{key}.webp" alt="{CHAR_NAMES[name]}">'


def comic(title, panels):
    """panels = [(그림 이모지 또는 "", [(캐릭터, 말, "l"|"r"), ...]), ...]"""
    out = f'<div class="comic"><div class="scene">{title}</div>'
    for pic, lines in panels:
        out += '<div class="panel">' + (f'<div class="pic">{pic}</div>' if pic else '')
        for w, text, side in lines:
            out += f'<div class="line {side}">{who(w)}<span class="bubble">{text}</span></div>'
        out += '</div>'
    return out + '</div>'


def look(question, answer, key=FOX_T):
    return f'<details class="look"><summary>{who(key)}<span>🔍 찾아봐! {question}</span></summary><div>{answer}</div></details>'


def rule(text):
    return f'<div class="rule">🔑 <b>비밀 규칙</b><br>{text}</div>'


class Bank:
    """복습용 새 예문 모음. id = <단원>-rNN"""
    def __init__(self, unit):
        self.unit, self.items = unit, []

    def add(self, c, s, o, a, w):
        self.items.append(q(s, o, a, w, f"{self.unit}-r{len(self.items) + 1:02d}", c))


def save(out, unit, title, source, concepts, final_intro, steps, final, bank, summary):
    """검사 후 content/grammar/galaxy2-uNN.json 저장"""
    items = final + bank
    ids = [x["id"] for x in items]
    assert len(ids) == len(set(ids)), "id 중복"
    assert all(x["c"] in concepts for x in items), "모르는 개념"
    assert len(final) == 20, f"실전 문제는 20개 ({len(final)})"
    assert len(bank) >= 40, f"복습 예문은 40개 이상 ({len(bank)})"
    for x in items + [qq for s in steps for qq in s["qs"]]:
        assert 0 <= x["a"] < len(x["o"]) and len(set(x["o"])) == len(x["o"]), x
    assert all(c in {x["c"] for x in bank} for c in concepts), "복습 예문이 없는 개념"
    doc = {"title": title, "source": source, "concepts": concepts, "finalIntro": final_intro,
           "steps": steps, "final": final, "bank": bank, "summary": summary}
    json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"Unit {unit}: {len(final)} final, {len(bank)} bank")
