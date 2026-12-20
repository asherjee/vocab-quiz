# Galaxy Grammar 2 Unit 1 (Nouns and Articles, 책 p.10~11) → content/grammar/galaxy2-u01.json
# 책 문제 추출본을 책 쪽 이미지와 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "count": "셀 수 있는 명사 (a desk, a boy) → 하나면 a/an",
    "noncount": "셀 수 없는 명사 (milk, money, homework) → a/an 안 붙임",
    "a": "a + 자음 소리로 시작하는 말 (a doctor, a good idea)",
    "an": "an + 모음 소리(a·e·i·o·u)로 시작하는 말 (an idea, an interesting story)",
    "new": "처음 말하는 아무거나 하나 → a/an",
    "the": "앞에서 말한 바로 그것 → the",
    "only": "하나뿐인 것 → the (the sun, the sky, the Internet)",
    "name": "사람·도시·나라 이름 → 관사 없음 (Dave, New York)",
    "subjmeal": "과목·식사 → 관사 없음 (science, dinner)",
}

steps = [
 {"tag": "1단계 · 피자 만들기", "title": "셀 수 있는 것 · 셀 수 없는 것",
  "html": comic("🍕 핍과 모모가 피자를 만들어요", [
      ("💡", [(PANDA, "I have <b class=\"v\">an</b> idea. Let's make <b class=\"v\">a</b> pizza!", "l"), (FOX, "Yes! We need <b class=\"v\">a</b> tomato.", "r")]),
      ("🧀🥛", [(FOX_T, "Do we need <b class=\"r\">a</b> cheese?", "l"), (PANDA, "No! We need <b class=\"r\">cheese</b> and <b class=\"r\">milk</b>.", "r")]),
    ]) + look("tomato 앞에는 a 가 있는데, cheese 랑 milk 앞에는 왜 없을까?",
      "토마토는 <b>하나, 둘</b> 셀 수 있어요. 치즈·우유는 덩어리나 물이라 <b>세지 않아요</b>. 셀 수 없는 것에는 a/an 을 안 붙여요.") + rule(
      "<b>a/an</b> = 하나. 셀 수 있는 것 <b>하나</b> 앞에만: a pizza, a teacher, an egg<br>"
      "셀 수 없는 것 → a/an ❌: homework, rice, money, milk, cool music, blond hair"),
  "qs": [q("I want ____ cookie.", ["a", "X"], 0, "쿠키는 하나, 둘 셀 수 있어요 → <b>a</b> cookie."),
         q("Let's buy ____ milk.", ["a", "X"], 1, "milk(우유)는 셀 수 없어요 → 아무것도 안 붙여요(<b>X</b>).")]},
 {"tag": "2단계 · 곰 아저씨 가게", "title": "a 일까? an 일까?",
  "html": comic("🏪 곰 아저씨 가게에서 물건을 사요", [
      ("🍌🍎", [(FOX, "<b class=\"v\">A</b> banana and <b class=\"r\">an</b> apple, please.", "l"), (BEAR, "Here you are!", "r")]),
      ("👜", [(PANDA, "I want <b class=\"r\">an</b> orange bag.", "l"), (BEAR, "Here's <b class=\"v\">a</b> big orange bag!", "r")]),
    ]) + look("banana 는 a, apple 은 an. 그런데 orange bag 은 an, big orange bag 은 a. 왜 그럴까?",
      "바로 뒤 단어의 <b>첫소리</b>를 들어 봐요. apple, orange 는 <b>애·오</b> 같은 모음 소리 → an. banana, big 은 <b>ㅂ</b> 소리 → a. "
      "명사가 아니라 <b>바로 뒤 단어</b>를 봐요.") + rule(
      "<b>an</b> + 모음 소리(a·e·i·o·u)로 시작: an idea, an egg, an airport, an interesting book<br>"
      "<b>a</b> + 그 밖의 소리로 시작: a pizza, a teacher, a mountain, a funny movie, a good idea"),
  "qs": [q("I want ____ egg.", ["a", "an"], 1, "egg 는 모음 소리(e)로 시작 → <b>an</b> egg."),
         q("He is ____ teacher.", ["a", "an"], 0, "teacher 는 t 소리로 시작 → <b>a</b> teacher.")]},
 {"tag": "3단계 · 소풍 가는 날", "title": "the = 바로 그것",
  "html": comic("🧺 핍과 모모가 소풍을 가요", [
      ("🥪🍪", [(PANDA, "I have <b class=\"v\">a</b> sandwich and <b class=\"v\">a</b> cookie.", "l"), (FOX, "Wow! Can I have <b class=\"r\">the</b> cookie?", "r")]),
      ("☀️", [(BEAR, "Look at <b class=\"r\">the</b> sky! <b class=\"r\">The</b> sun is bright.", "l"), (PANDA_Q, "It's hot!", "r")]),
    ]) + look("모모는 a cookie 라고 했는데, 핍은 왜 the cookie 라고 했을까? sun 앞에는 왜 the 일까?",
      "모모가 <b>방금 말한 바로 그</b> 쿠키라서 the. 해는 하늘에 <b>하나뿐</b>이라서 the sun 이에요.") + rule(
      "<b>a/an</b> = 처음 말하는 아무거나 하나: I need a pen.<br>"
      "<b>the</b> = 앞에서 말한 바로 그것: There are books in my bag. The books are heavy.<br>"
      "<b>the</b> = 하나뿐인 것: the moon, the sun, the sky, the earth, the Internet"),
  "qs": [q("I have a pen and a book. ____ book is red.", ["A", "The"], 1, "앞에서 말한 <b>바로 그</b> 책 → <b>The</b> book."),
         q("Look at ____ moon!", ["a", "the"], 1, "달은 <b>하나뿐</b> → <b>the</b> moon.")]},
 {"tag": "4단계 · 모모네 집", "title": "아무것도 안 붙여요",
  "html": comic("🏠 모모네 집에 친구가 놀러 왔어요", [
      ("👋", [(PANDA, "This is <b class=\"v\">Melissa</b>. She's from <b class=\"v\">Japan</b>.", "l"), (FOX, "Hi, Melissa!", "r")]),
      ("📚", [(FOX_T, "Do you like <b class=\"v\">English</b>?", "l"), (PANDA, "Yes! My mom teaches <b class=\"v\">English</b>.", "r")]),
      ("🍳", [(BEAR, "Let's eat <b class=\"r\">breakfast</b>!", "l"), (FOX_Q, "Yummy!", "r")]),
    ]) + look("Melissa, Japan, English, breakfast 앞에는 a 도 the 도 없어요. 공통점이 뭘까?",
      "사람·나라 <b>이름</b>, <b>과목</b>, <b>식사</b>예요. 이런 말 앞에는 <b>아무것도 안 붙여요</b>.") + rule(
      "관사 없음 (a/an/the ❌)<br>사람·도시·나라 이름: This is Melissa. Where is London? She's from Japan.<br>"
      "과목: He teaches English. · 식사: Let's eat breakfast."),
  "qs": [q("Let's eat ____.", ["a lunch", "lunch"], 1, "식사 이름은 관사 없이 → <b>lunch</b>."),
         q("My friend is from ____.", ["the Korea", "Korea"], 1, "나라 이름은 관사 없이 → <b>Korea</b>.")]},
]

AOPT = ["Count Nouns", "Noncount Nouns"]
BOPT = ["a", "an", "X"]
final = [
 # A 알맞은 칸에 쓰기 (Count Nouns / Noncount Nouns)
 q("a leaf → ____", AOPT, 0, "나뭇잎은 한 장, 두 장 셀 수 있어요 → <b>Count Nouns</b>.", "1-A3 a leaf", "count"),
 q("hair → ____", AOPT, 1, "머리카락 전체(hair)는 하나, 둘 세지 않아요. a 도 없죠 → <b>Noncount Nouns</b>.", "1-A5 hair", "noncount"),
 q("a potato → ____", AOPT, 0, "감자는 한 개, 두 개 셀 수 있어요 → <b>Count Nouns</b>.", "1-A6 a potato", "count"),
 q("an airport → ____", AOPT, 0, "공항은 하나, 둘 셀 수 있어요. 앞에 an 이 붙었죠 → <b>Count Nouns</b>.", "1-A7 an airport", "count"),
 q("money → ____", AOPT, 1, "'돈' 자체는 하나, 둘 세지 않아요 → <b>Noncount Nouns</b>.", "1-A11 money", "noncount"),
 # B a / an / X 고르기
 q("Karen's mom is ____ doctor.", BOPT, 0, "doctor 는 d 소리로 시작 → <b>a</b> doctor.", "1-B1 a doctor", "a"),
 q("Let's find ____ interesting story to read.", BOPT, 1, "바로 뒤 interesting 이 모음 소리(i)로 시작 → <b>an</b>.", "1-B2 an interesting", "an"),
 q("Do you live in a house or ____ apartment?", BOPT, 1, "apartment 는 모음 소리(a)로 시작 → <b>an</b> apartment.", "1-B3 an apartment", "an"),
 q("Victoria is doing ____ homework in her room.", BOPT, 2, "homework(숙제)는 셀 수 없어요 → 아무것도 안 붙여요(<b>X</b>).", "1-B4 homework", "noncount"),
 q("I don't listen to ____ rock music.", BOPT, 2, "music(음악)은 셀 수 없어요 → <b>X</b>.", "1-B6 rock music", "noncount"),
 # C a / the 고르기
 q("Samantha has ____ big brother. His name is André.", ["a", "the"], 0, "오빠 이야기를 <b>처음</b> 꺼내요 → <b>a</b> big brother.", "1-C1 a big brother", "new"),
 q("You can take a bus or a train. ____ train is faster.", ["A", "The"], 1, "앞에서 말한 <b>바로 그</b> 기차 → <b>The</b> train.", "1-C2 the train", "the"),
 q("We saw some kids today. ____ kids were playing a game.", ["A", "The"], 1, "앞에서 말한 그 아이들. kids 는 여러 명이라 A 는 못 써요 → <b>The</b>.", "1-C3 the kids", "the"),
 q("I need ____ pen. Can I use yours?", ["a", "the"], 0, "아무 펜이나 <b>하나</b> 필요해요 → <b>a</b> pen.", "1-C4 a pen", "new"),
 q("There are clouds in ____ sky.", ["a", "the"], 1, "하늘은 <b>하나뿐</b> → <b>the</b> sky.", "1-C6 the sky", "only"),
 # D 알맞은 말 고르기
 q("Can we have ____ now?", ["a dinner", "the dinner", "dinner"], 2, "식사 이름은 관사 없이 → <b>dinner</b>.", "1-D2 dinner", "subjmeal"),
 q("Mr. Green teaches ____.", ["a science", "the science", "science"], 2, "과목 이름은 관사 없이 → <b>science</b>.", "1-D3 science", "subjmeal"),
 q("I'm ____.", ["a Dave", "Dave"], 1, "사람 이름은 관사 없이 → <b>Dave</b>.", "1-D4 Dave", "name"),
 q("He buys his clothes on ____.", ["an Internet", "the Internet", "Internet"], 1, "인터넷은 <b>하나뿐</b> → <b>the Internet</b>.", "1-D5 the Internet", "only"),
 q("My dad is in ____ now.", ["the New York", "New York"], 1, "도시 이름은 관사 없이 → <b>New York</b>.", "1-D6 New York", "name"),
]

B = Bank(1)
b = B.add
# 셀 수 있는 명사
b("count", "a chair → ____", AOPT, 0, "의자는 한 개, 두 개 셀 수 있어요 → <b>Count Nouns</b>.")
b("count", "an apple → ____", AOPT, 0, "사과는 한 개, 두 개 셀 수 있어요 → <b>Count Nouns</b>.")
b("count", "There is ____ cat on the bed.", ["a", "X"], 0, "고양이는 한 마리, 두 마리 셀 수 있어요 → <b>a</b> cat.")
b("count", "I have ____ new bike.", ["a", "X"], 0, "자전거는 한 대, 두 대 셀 수 있어요 → <b>a</b> new bike.")
b("count", "Tom is eating ____ banana.", ["a", "X"], 0, "바나나는 하나, 둘 셀 수 있어요 → <b>a</b> banana.")
# 셀 수 없는 명사
b("noncount", "bread → ____", AOPT, 1, "빵(bread)은 하나, 둘 세지 않아요 → <b>Noncount Nouns</b>.")
b("noncount", "sugar → ____", AOPT, 1, "설탕은 가루라 세지 않아요 → <b>Noncount Nouns</b>.")
b("noncount", "I drink ____ water every day.", ["a", "X"], 1, "water(물)는 셀 수 없어요 → <b>X</b>.")
b("noncount", "We need ____ rice for dinner.", ["a", "X"], 1, "rice(쌀·밥)는 셀 수 없어요 → <b>X</b>.")
b("noncount", "Dad doesn't have ____ money.", ["a", "X"], 1, "money(돈)는 셀 수 없어요 → <b>X</b>.")
# a + 자음 소리
b("a", "My dad is ____ cook.", ["a", "an"], 0, "cook 은 k 소리로 시작 → <b>a</b> cook.")
b("a", "I read ____ good book.", ["a", "an"], 0, "good 은 g 소리로 시작 → <b>a</b> good book.")
b("a", "There is ____ bird in the tree.", ["a", "an"], 0, "bird 는 b 소리로 시작 → <b>a</b> bird.")
b("a", "She has ____ big umbrella.", ["a", "an"], 0, "바로 뒤 big 이 b 소리로 시작 → <b>a</b> big umbrella.")
b("a", "Is that ____ lemon?", ["a", "an"], 0, "lemon 은 l 소리로 시작 → <b>a</b> lemon.")
# an + 모음 소리
b("an", "I ate ____ apple.", ["a", "an"], 1, "apple 은 모음 소리(a)로 시작 → <b>an</b> apple.")
b("an", "Look! ____ elephant!", ["A", "An"], 1, "elephant 는 모음 소리(e)로 시작 → <b>An</b> elephant.")
b("an", "Can I have ____ orange?", ["a", "an"], 1, "orange 는 모음 소리(o)로 시작 → <b>an</b> orange.")
b("an", "It's ____ old house.", ["a", "an"], 1, "바로 뒤 old 가 모음 소리(o)로 시작 → <b>an</b> old house.")
b("an", "I need ____ umbrella.", ["a", "an"], 1, "umbrella 는 모음 소리(u)로 시작 → <b>an</b> umbrella.")
# 처음 말하는 아무거나 하나 → a/an
b("new", "Can I borrow ____ pencil? I don't have one.", ["a", "the"], 0, "아무 연필이나 <b>하나</b> → <b>a</b> pencil.")
b("new", "There is ____ bird on the roof.", ["a", "the"], 0, "새 이야기를 <b>처음</b> 꺼내요 → <b>a</b> bird.")
b("new", "Jenny has ____ little sister. Her name is Amy.", ["a", "the"], 0, "여동생 이야기를 <b>처음</b> 꺼내요 → <b>a</b> little sister.")
b("new", "I have ____ idea! Let's play tag.", ["an", "the"], 0, "<b>처음</b> 떠오른 생각 하나 → <b>an</b> idea.")
b("new", "We have ____ new student. His name is Ben.", ["a", "the"], 0, "새 친구 이야기를 <b>처음</b> 꺼내요 → <b>a</b> new student.")
# 앞에서 말한 그것 → the
b("the", "I have a dog and a cat. ____ cat is black.", ["A", "The"], 1, "앞에서 말한 <b>바로 그</b> 고양이 → <b>The</b> cat.")
b("the", "Mom bought a cake. ____ cake was sweet.", ["A", "The"], 1, "앞에서 말한 <b>바로 그</b> 케이크 → <b>The</b> cake.")
b("the", "There is a box on the desk. What's in ____ box?", ["a", "the"], 1, "앞에서 말한 <b>바로 그</b> 상자 → <b>the</b> box.")
b("the", "I saw a movie yesterday. ____ movie was funny.", ["A", "The"], 1, "앞에서 말한 <b>바로 그</b> 영화 → <b>The</b> movie.")
b("the", "We have a red ball and a blue ball. ____ blue ball is mine.", ["A", "The"], 1, "앞에서 말한 두 공 중 <b>바로 그</b> 파란 공 → <b>The</b>.")
# 하나뿐인 것 → the
b("only", "____ moon is round tonight.", ["A", "The"], 1, "달은 <b>하나뿐</b> → <b>The</b> moon.")
b("only", "____ sky is blue today.", ["A", "The"], 1, "하늘은 <b>하나뿐</b> → <b>The</b> sky.")
b("only", "____ earth is round.", ["An", "The"], 1, "지구는 <b>하나뿐</b> → <b>The</b> earth.")
b("only", "I found a game on ____ Internet.", ["an", "the"], 1, "인터넷은 <b>하나뿐</b> → <b>the</b> Internet.")
b("only", "____ sun is very hot.", ["A", "The"], 1, "해는 <b>하나뿐</b> → <b>The</b> sun.")
# 이름 → 관사 없음
b("name", "Hi! I'm ____.", ["a Mina", "Mina"], 1, "사람 이름은 관사 없이 → <b>Mina</b>.")
b("name", "My uncle lives in ____.", ["the Seoul", "Seoul"], 1, "도시 이름은 관사 없이 → <b>Seoul</b>.")
b("name", "Tom is from ____.", ["the Canada", "Canada"], 1, "나라 이름은 관사 없이 → <b>Canada</b>.")
b("name", "This is ____. She is my friend.", ["Jenny", "the Jenny"], 0, "사람 이름은 관사 없이 → <b>Jenny</b>.")
b("name", "Where is ____?", ["the Paris", "Paris"], 1, "도시 이름은 관사 없이 → <b>Paris</b>.")
# 과목·식사 → 관사 없음
b("subjmeal", "I like ____.", ["the math", "math"], 1, "과목 이름은 관사 없이 → <b>math</b>.")
b("subjmeal", "Let's eat ____ now.", ["lunch", "a lunch"], 0, "식사 이름은 관사 없이 → <b>lunch</b>.")
b("subjmeal", "Ms. Kim teaches ____.", ["English", "an English"], 0, "과목 이름은 관사 없이 → <b>English</b>.")
b("subjmeal", "What did you have for ____?", ["breakfast", "the breakfast"], 0, "식사 이름은 관사 없이 → <b>breakfast</b>.")

save(sys.argv[1], 1, "Galaxy Grammar 2 · Unit 1",
     "grammer galaxy2.pdf (Google Drive) Unit 1: Nouns and Articles",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"셀 수 있나? 처음 말하나, 아까 말한 그것인가? 이름·과목·식사인가?\"</b>를 생각하세요. "
     "보기의 <b>X</b> 는 아무것도 안 붙인다는 뜻이에요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 셀 수 있는 것 하나 → a/an · 셀 수 없는 것(milk, money, homework) → a/an ❌ · "
     "모음 소리 앞 an (an idea), 나머지 a (a good idea) · 처음 말할 땐 a, 다시 말할 땐 the · "
     "하나뿐인 것 the sun, the sky, the Internet · 이름·도시·나라·과목·식사엔 관사 없음")
