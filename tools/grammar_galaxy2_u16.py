# Galaxy Grammar 2 Unit 16 → content/grammar/galaxy2-u16.json
import json, sys
out = sys.argv[1]

def q(s, o, a, w, id=None, c=None):
    d = {"s": s, "o": o, "a": a, "w": w}
    if id: d["id"] = id
    if c: d["c"] = c
    return d

CONCEPTS = {
    "howmany": "How many + 여러 개(셀 수 있는 것)",
    "howmuch": "How much + 셀 수 없는 것(양)",
    "price": "How much = 얼마예요? (가격)",
    "verb": "How many/much 질문의 is·are·do·does",
    "whose": "Whose = 누구의 것? (Who's 와 구별)",
    "what": "What + 명사 (고를 게 많을 때)",
    "which": "Which + 명사 (몇 개 중에서 고를 때)",
}

# 만화식 설명: 장면(말풍선) → 🔍 찾아봐(규칙을 스스로 발견) → 🔑 비밀 규칙 한 줄 → 바로 풀어 보기
# 캐릭터 그림: content/grammar/chars/<이름>-<표정>.webp (Codex 이미지 생성, 2026-12-20). 페이지 기준 ../content/grammar/chars/
CHAR_NAMES = {"pip": "핍", "momo": "모모", "bear": "곰 아저씨"}
def who(key):
    name, mood = key.split("-")
    return f'<img class="who" src="../content/grammar/chars/{key}.webp" alt="{CHAR_NAMES[name]}">'

def comic(title, panels):
    out = f'<div class="comic"><div class="scene">{title}</div>'
    for pic, lines in panels:
        out += '<div class="panel">' + (f'<div class="pic">{pic}</div>' if pic else '')
        for w, text, side in lines:
            out += f'<div class="line {side}">{who(w)}<span class="bubble">{text}</span></div>'
        out += '</div>'
    return out + '</div>'

def look(q, a, key="pip-thinking"):
    return f'<details class="look"><summary>{who(key)}<span>🔍 찾아봐! {q}</span></summary><div>{a}</div></details>'

def rule(text):
    return f'<div class="rule">🔑 <b>비밀 규칙</b><br>{text}</div>'

FOX, PANDA, BEAR = "pip-happy", "momo-happy", "bear-happy"
FOX_Q = "pip-surprised"
steps = [
 {"tag": "1단계 · 피자 만들기", "title": "몇 개? 얼마나?",
  "html": comic("🍕 핍과 모모가 피자를 만들어요", [
      ("🍅🍅🍅", [(FOX, "How <b class=\"v\">many</b> tomatoes do we need?", "l"), (PANDA, "Three tomatoes!", "r")]),
      ("🧀", [(FOX, "How <b class=\"v\">much</b> cheese do we need?", "l"), (PANDA, "A lot!", "r")]),
    ]) + look("토마토는 many, 치즈는 much. 왜 다를까?",
      "토마토는 <b>하나, 둘, 셋</b> 셀 수 있어요. 치즈는 덩어리라 <b>몇 개라고 세기 어려워요</b>.") + rule(
      "셀 수 있는 것(tomatoes, pets, people) → <b>How many</b><br>셀 수 없는 것(cheese, water, milk, money) → <b>How much</b>"),
  "qs": [q("How ____ pets do you have?", ["many", "much"], 0, "pets(반려동물들)는 하나, 둘 셀 수 있어요 → <b>How many</b>."),
         q("How ____ water is there?", ["many", "much"], 1, "water(물)는 셀 수 없어요 → <b>How much</b>.")]},
 {"tag": "2단계 · 가게 놀이", "title": "얼마예요?",
  "html": comic("🛍️ 곰 아저씨 가게에 갔어요", [
      ("🧢", [(FOX, "How much <b class=\"r\">is</b> this hat?", "l"), (BEAR, "It's $5.", "r")]),
      ("👕👕", [(FOX, "How much <b class=\"r\">are</b> these T-shirts?", "l"), (BEAR, "They're $10.", "r")]),
    ]) + look("모자는 is, 티셔츠는 are. 왜 다를까?",
      "모자는 <b>하나</b>, 티셔츠는 <b>여러 개</b>예요.") + rule(
      "값을 물을 때도 <b>How much</b>!<br>하나면 How much <b>is</b> ~? · 여러 개면 How much <b>are</b> ~?<br>"
      "그냥 몇 개인지 물을 때도 같아요: How many chairs <b>are</b> there? · How many pets <b>do</b> you have?"),
  "qs": [q("How much ____ these T-shirts?", ["is", "are"], 1, "T-shirts는 여러 개 → <b>are</b>."),
         q("How much ____ this hat?", ["is", "are"], 0, "hat은 하나 → <b>is</b>.")]},
 {"tag": "3단계 · 분실물 찾기", "title": "누구 거야?",
  "html": comic("👓 모모가 안경을 주웠어요", [
      ("👓", [(PANDA, "<b class=\"v\">Whose</b> glasses are these?", "l"), (FOX_Q, "They're mine! Thanks!", "r")]),
      ("🧒", [(PANDA, "<b class=\"r\">Who's</b> that boy?", "l"), (FOX, "That's Ryan. He's my friend.", "r")]),
    ]) + look("Whose 와 Who's, 소리는 같은데 뭐가 다를까?",
      "Whose 질문에는 \"<b>내 거야</b>(mine)\"라고 대답했어요. Who's 질문에는 \"<b>라이언이야</b>\"라고 대답했어요.") + rule(
      "<b>Whose</b> = 누구의 거야? (주인 찾기) → It's mine. / It's Jenny's.<br><b>Who's</b> = Who is = 누구야?"),
  "qs": [q("____ glasses are these?", ["Who's", "Whose"], 1, "안경의 <b>주인</b>을 묻는 말 → <b>Whose</b>."),
         q("A: Whose is that? B: ____", ["It's Jenny's.", "It's Jenny."], 0, "누구 <b>거</b>냐고 물었으니 Jenny<b>'s</b> (제니 거).")]},
 {"tag": "4단계 · 아이스크림 가게", "title": "무엇? 어느 것?",
  "html": comic("🍦 곰 아저씨 아이스크림 가게", [
      ("🍓🍫🍋🍦🍪", [(BEAR, "<b class=\"v\">What</b> flavor do you want?", "l"), (FOX, "Strawberry, please!", "r")]),
      ("🍦 / 🍦🍦", [(BEAR, "<b class=\"r\">Which</b> size do you want, small or big?", "l"), (FOX, "Big, please!", "r")]),
    ]) + look("What 과 Which, 언제 다를까?",
      "맛은 <b>아주 많아서</b> What. 크기는 <b>small or big 둘 중에서</b> 골라서 Which.") + rule(
      "고를 게 많거나 정해져 있지 않으면 → <b>What</b> (What time? What color? What kind?)<br>"
      "\"A or B\"처럼 몇 개 중에서 고르면 → <b>Which</b>"),
  "qs": [q("____ time is it?", ["What", "Which"], 0, "몇 시인지 그냥 묻는 말 → <b>What</b> time."),
         q("____ color do you want, blue or yellow?", ["What", "Which"], 1, "blue or yellow 둘 중에서 → <b>Which</b>.")]},
]

final = [
 # C (How many/How much) 짝 맞추기
 q("How many bedrooms ____", ["are there?", "do you eat?", "coffee did he drink?"], 0, "bedrooms(방들) 몇 개 → How many bedrooms <b>are there?</b>", "16-C1 bedrooms", "howmany"),
 q("How much ____", ["pages do I have to read?", "coffee did he drink?", "bedrooms are there?"], 1, "coffee는 셀 수 없어요 → How much <b>coffee did he drink?</b>", "16-C2 coffee", "howmuch"),
 q("How many ____", ["pages do I have to read?", "coffee did he drink?", "meat do you eat?"], 0, "pages(쪽들)는 셀 수 있어요 → How many <b>pages do I have to read?</b>", "16-C3 pages", "howmany"),
 q("How much meat ____", ["do you eat?", "are there?", "pages do I have to read?"], 0, "meat(고기)는 셀 수 없어요 → How much meat <b>do you eat?</b>", "16-C4 meat", "howmuch"),
 q("How ____ people will you invite?", ["many", "much"], 0, "people(사람들)은 셀 수 있어요 → How <b>many</b> people.", "16-C5 people", "howmany"),
 # D 고르기
 q("How many ____ did they catch?", ["fish", "fishes"], 0, "fish는 여러 마리여도 <b>fish</b> 그대로예요.", "16-D1 fish", "howmany"),
 q("How much ____ a box of pencils?", ["does", "is"], 1, "값을 물을 때: How much <b>is</b> + 물건 하나?", "16-D2 is", "price"),
 q("How ____ legs does a spider have?", ["much", "many"], 1, "legs(다리들)는 셀 수 있어요 → How <b>many</b>.", "16-D3 legs", "howmany"),
 q("How ____ are these bags?", ["much", "many"], 0, "가방 <b>값</b>을 묻는 말 → How <b>much</b> are these bags?", "16-D4 bags", "price"),
 q("How ____ is a candy bar?", ["much", "many"], 0, "사탕 <b>값</b>을 묻는 말 → How <b>much</b> is a candy bar?", "16-D5 candy", "price"),
 q("How many chairs ____ there?", ["do", "are"], 1, "There are chairs → How many chairs <b>are</b> there?", "16-D6 are", "verb"),
 # A (Whose/What/Which) 대답 고르기
 q("What color is their car? → ____", ["It's gray.", "They're Angela's.", "At 7:15."], 0, "무슨 <b>색</b>이냐고 물었어요 → It's gray.", "16-A1 color", "what"),
 q("Whose are these? → ____", ["Strawberry.", "They're Angela's.", "The right one."], 1, "누구 <b>거</b>냐고 물었어요 → They're Angela's.", "16-A2 whose", "whose"),
 q("What time will she get home? → ____", ["At 7:15.", "It's yours.", "It's gray."], 0, "<b>몇 시</b>냐고 물었어요 → At 7:15.", "16-A3 time", "what"),
 q("What kind of ice cream do you want? → ____", ["The right one.", "Strawberry.", "They're Angela's."], 1, "무슨 <b>종류</b>냐고 물었어요 → Strawberry.", "16-A4 kind", "what"),
 q("Whose lunch is this? → ____", ["It's yours.", "At 7:15.", "Strawberry."], 0, "누구 <b>거</b>냐고 물었어요 → It's yours.", "16-A5 lunch", "whose"),
 q("Which hand did you hurt? → ____", ["It's gray.", "It's yours.", "The right one."], 2, "두 손 중 <b>어느 쪽</b>? → The right one.", "16-A6 hand", "which"),
 # B 고르기
 q("____ computer is this?", ["Who's", "Whose"], 1, "컴퓨터의 <b>주인</b>을 묻는 말 → <b>Whose</b>.", "16-B1 whose", "whose"),
 q("____ time do you get up?", ["What", "Which"], 0, "몇 시인지 그냥 묻는 말 → <b>What</b> time.", "16-B2 what time", "what"),
 q("____ kinds of movies do you like?", ["Whose", "What"], 1, "무슨 <b>종류</b>의 영화? → <b>What</b> kinds.", "16-B3 what kinds", "what"),
 q("____ parents are the oldest?", ["Whose", "What"], 0, "<b>누구의</b> 부모님이 가장 나이가 많아? → <b>Whose</b>.", "16-B4 whose parents", "whose"),
 q("____ job should I have in the future?", ["What", "Which"], 0, "고를 직업이 정해져 있지 않아요(아주 많음) → <b>What</b>.", "16-B5 what job", "what"),
 q("____ team will win, the Lions or the Bears?", ["What", "Which"], 1, "Lions or Bears 둘 중에서 → <b>Which</b>.", "16-B6 which team", "which"),
]

B = []
def b(c, s, o, a, w):
    B.append(q(s, o, a, w, f"16-r{len(B) + 1:02d}", c))
# How many (셀 수 있는 것)
b("howmany", "How ____ apples are in the box?", ["many", "much"], 0, "apples(사과들)는 셀 수 있어요 → How <b>many</b>.")
b("howmany", "How ____ brothers do you have?", ["much", "many"], 1, "brothers(형제들)는 셀 수 있어요 → How <b>many</b>.")
b("howmany", "How many ____ are in your class?", ["student", "students"], 1, "How many 뒤에는 여러 개 → <b>students</b>.")
b("howmany", "How ____ books did you read?", ["many", "much"], 0, "books(책들)는 셀 수 있어요 → How <b>many</b>.")
b("howmany", "How ____ eggs do we need?", ["much", "many"], 1, "eggs(달걀들)는 셀 수 있어요 → How <b>many</b>.")
b("howmany", "How ____ cats does she have?", ["many", "much"], 0, "cats(고양이들)는 셀 수 있어요 → How <b>many</b>.")
b("howmany", "How many ____ are on the table?", ["cup", "cups"], 1, "How many 뒤에는 여러 개 → <b>cups</b>.")
# How much (셀 수 없는 것)
b("howmuch", "How ____ milk is in the glass?", ["many", "much"], 1, "milk(우유)는 셀 수 없어요 → How <b>much</b>.")
b("howmuch", "How ____ juice do you want?", ["much", "many"], 0, "juice(주스)는 셀 수 없어요 → How <b>much</b>.")
b("howmuch", "How ____ homework do you have?", ["many", "much"], 1, "homework(숙제)는 셀 수 없어요 → How <b>much</b>.")
b("howmuch", "How ____ rice do you eat?", ["much", "many"], 0, "rice(밥)는 셀 수 없어요 → How <b>much</b>.")
b("howmuch", "How ____ money do you have?", ["many", "much"], 1, "money(돈)는 셀 수 없어요 → How <b>much</b>.")
b("howmuch", "How ____ sugar is there?", ["much", "many"], 0, "sugar(설탕)는 셀 수 없어요 → How <b>much</b>.")
b("howmuch", "How much ____ is in the bottle?", ["water", "waters"], 0, "water는 셀 수 없어서 -s를 붙이지 않아요 → <b>water</b>.")
# 가격
b("price", "How much ____ this pen?", ["is", "are"], 0, "pen 하나 → How much <b>is</b>.")
b("price", "How much ____ these shoes?", ["is", "are"], 1, "shoes(신발)는 여러 개 → How much <b>are</b>.")
b("price", "How ____ is this cake?", ["many", "much"], 1, "케이크 <b>값</b>을 묻는 말 → How <b>much</b>.")
b("price", "A: How much is the ball? B: ____", ["It's $5.", "Five balls."], 0, "<b>값</b>을 물었어요 → It's $5.")
b("price", "How much ____ the socks?", ["is", "are"], 1, "socks(양말)는 여러 개 → How much <b>are</b>.")
b("price", "How ____ are these toys?", ["much", "many"], 0, "장난감 <b>값</b>을 묻는 말 → How <b>much</b> are these toys?")
# is/are/do/does
b("verb", "How many dogs ____ there?", ["is", "are"], 1, "There are dogs → How many dogs <b>are</b> there?")
b("verb", "How much water ____ there?", ["is", "are"], 0, "There is water → How much water <b>is</b> there?")
b("verb", "How many pets ____ you have?", ["do", "are"], 0, "You have pets → How many pets <b>do</b> you have?")
b("verb", "How many brothers ____ he have?", ["do", "does"], 1, "he 뒤에는 <b>does</b> → How many brothers does he have?")
b("verb", "How much milk ____ you drink?", ["do", "are"], 0, "You drink milk → How much milk <b>do</b> you drink?")
# Whose
b("whose", "____ bag is this?", ["Who's", "Whose"], 1, "가방의 <b>주인</b>을 묻는 말 → <b>Whose</b>.")
b("whose", "____ that boy? He's my cousin.", ["Who's", "Whose"], 0, "\"저 남자애 <b>누구야</b>?\" → Who is = <b>Who's</b>.")
b("whose", "Whose pencils are these? — They're ____.", ["Tom", "Tom's"], 1, "누구 <b>거</b>냐고 물었으니 <b>Tom's</b> (톰 거).")
b("whose", "____ shoes are those?", ["Whose", "What"], 0, "신발의 <b>주인</b>을 묻는 말 → <b>Whose</b>.")
b("whose", "A: Whose cap is this? B: ____", ["It's mine.", "It's red."], 0, "누구 <b>거</b>냐고 물었어요 → It's mine. (내 거야)")
b("whose", "____ dog is that? — It's Mina's.", ["Who's", "Whose"], 1, "대답이 Mina's(미나 거) → 주인을 물은 <b>Whose</b>.")
b("whose", "A: Whose is this book? B: ____", ["It's hers.", "At 3:00."], 0, "누구 <b>거</b>냐고 물었어요 → It's hers. (그녀 거야)")
# What
b("what", "____ time is it now?", ["What", "Which"], 0, "몇 시인지 그냥 묻는 말 → <b>What</b> time.")
b("what", "____ color do you like?", ["What", "Whose"], 0, "무슨 <b>색</b>을 좋아하는지 → <b>What</b> color.")
b("what", "____ kind of music do you like?", ["What", "Which"], 0, "고를 것이 정해져 있지 않아요 → <b>What</b> kind.")
b("what", "A: What time do you go to bed? B: ____", ["At 9:30.", "It's mine."], 0, "<b>몇 시</b>냐고 물었어요 → At 9:30.")
b("what", "____ sports do you play?", ["What", "Whose"], 0, "무슨 <b>운동</b>? → <b>What</b> sports.")
b("what", "A: What color is your bike? B: ____", ["It's blue.", "It's Ben's."], 0, "무슨 <b>색</b>이냐고 물었어요 → It's blue.")
# Which
b("which", "____ do you want, milk or juice?", ["What", "Which"], 1, "milk or juice 둘 중에서 → <b>Which</b>.")
b("which", "____ cap is yours, the red one or the blue one?", ["What", "Which"], 1, "빨간 것, 파란 것 둘 중에서 → <b>Which</b>.")
b("which", "____ hand do you write with, left or right?", ["What", "Which"], 1, "left or right 둘 중에서 → <b>Which</b>.")
b("which", "A: Which bus goes to the zoo, number 5 or 7? B: ____", ["Number 5.", "At 8:00."], 0, "5번, 7번 중 <b>어느 버스</b>? → Number 5.")
b("which", "____ room is yours, this one or that one?", ["What", "Which"], 1, "이것, 저것 둘 중에서 → <b>Which</b>.")
b("which", "____ season do you like, summer or winter?", ["What", "Which"], 1, "summer or winter 둘 중에서 → <b>Which</b>.")

doc = {
  "title": "Galaxy Grammar 2 · Unit 16",
  "source": "grammer galaxy2.pdf (Google Drive) Unit 16: How many/How much, Whose/What/Which",
  "concepts": CONCEPTS,
  "finalIntro": "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"몇 개? 얼마나? 얼마예요? 누구 거? 무엇? 어느 것?\"</b> 중 무엇을 묻는지 생각하세요. 답을 고르면 바로 해설이 나와요.",
  "steps": steps, "final": final, "bank": B,
  "summary": "⭐ <b>정리</b> · 셀 수 있으면 How many, 셀 수 없거나 값이면 How much · 주인은 Whose (Who's = Who is) · 고를 게 많으면 What, \"A or B\"처럼 정해져 있으면 Which",
}
ids = [x["id"] for x in final + B]
assert len(ids) == len(set(ids))
assert all(x["c"] in CONCEPTS for x in final + B)
json.dump(doc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(final), "final,", len(B), "bank")
