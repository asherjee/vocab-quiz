# 중학영문법 클리어 2 Chapter 11 Unit 1 (관계대명사의 개념) → content/grammar/clear2-c11u1.json
# 실전 20 = K3 + A4 + B5 + C4 + M4
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "meaning": "관계대명사절은 앞 명사(선행사)를 뒤에서 수식 (~하는/한 명사)",
    "antecedent": "선행사 = 관계대명사 바로 앞에서 수식을 받는 명사",
    "person": "선행사가 사람 → 주격 who, 목적격 who(m)",
    "thing": "선행사가 사물·동물 → 주격·목적격 which",
    "that": "관계대명사 that = 사람·사물·동물 모두 가능 (사물·동물에 자주 씀)",
    "whose": "소유격 관계대명사 whose = '~의' (선행사 종류 무관)",
    "whodiff": "의문사 who('누가/누구') vs. 관계대명사 who(선행사 수식)",
}

steps = [
 {"tag": "1단계 · 동아리 친구 소개", "title": "관계대명사의 개념과 선행사",
  "html": comic("🎬 점심시간, 핍과 모모가 영화와 친구 이야기를 해요", [
      ("🎥", [(FOX, "I saw a scary movie yesterday.", "l"),
              (PANDA, "Oh! I saw <b class=\"r\">the movie</b> <b class=\"v\">that</b> you talked about!", "r")]),
      ("🎸", [(FOX, "By the way, I have <b class=\"r\">a friend</b> <b class=\"v\">who</b> plays the guitar well.", "l"),
              (PANDA_Q, "Really? You joined two sentences into one!", "r")]),
      ("✨", [(BEAR, "Right! <b class=\"r\">a friend</b> + <b class=\"v\">who plays the guitar well</b> = 기타를 잘 치는 친구!", "l")]),
    ]) + look("a scary movie 와 the movie that you talked about 은 꾸며 주는 위치가 어떻게 다를까?",
      "scary(형용사)는 명사 <b>앞</b>에서 꾸미지만, <b class=\"v\">that you talked about</b>(관계대명사절)은 명사(<b>선행사</b>) <b>뒤</b>에서 꾸며 줘요. "
      "두 문장(I have a friend. + He plays the guitar well.)을 관계대명사로 한 문장으로 연결한 거예요.", FOX_T) + rule(
      "<b>관계대명사</b> = 두 문장을 연결하며 앞의 명사(<b>선행사</b>)를 뒤에서 수식하는 절을 이끔<br>"
      "<b>선행사</b> = 관계대명사절의 수식을 받는 앞의 명사 (예: <b class=\"r\">the movie</b> <b class=\"v\">that</b> you talked about)<br>"
      "해석: <b>~하는 / ~한 + 선행사</b> (예: the boy who I met → 내가 만난 소년)"),
  "qs": [q("올바른 해석 고르기: the student who won the prize → ____", ["학생은 상을 받았다", "상을 받은 학생"], 1,
           "관계대명사절 <b>who won the prize</b>가 선행사 the student를 뒤에서 수식 → <b>상을 받은 학생</b>."),
         q("I read the book that Minho recommended. → 선행사와 관계대명사: ____",
           ["the book / that", "Minho / that", "I / that"], 0,
           "관계대명사 <b>that</b> 바로 앞에서 수식을 받는 선행사는 <b>the book</b>.")]},
 {"tag": "2단계 · 학교 신문 인터뷰", "title": "선행사에 따른 who · whom · which",
  "html": comic("📰 교지 기자 모모가 새 선생님과 도서관 책을 소개해요", [
      ("🧑‍🏫", [(PANDA, "Ms. Kim is <b class=\"r\">the teacher</b> <b class=\"v\">who</b> teaches science.", "l"),
               (FOX, "She's also <b class=\"r\">the teacher</b> <b class=\"v\">who(m)</b> students like most!", "r")]),
      ("📚", [(FOX, "And this is <b class=\"r\">a book</b> <b class=\"v\">which</b> explains space clearly.", "l"),
              (BEAR, "Good! People take <b class=\"v\">who(m)</b>, and things or animals take <b class=\"v\">which</b>.", "r")]),
    ]) + look("두 문장 모두 선행사가 the teacher인데, 왜 두 번째 문장에는 whom도 쓸 수 있을까?",
      "첫 번째는 동사 teaches의 <b>주어(주격)</b> 자리라서 <b>who</b>를 쓰고, 두 번째는 like의 <b>목적어(목적격)</b> 자리라서 <b>whom</b>이나 <b>who</b>를 써요. "
      "구어체에서는 목적격도 주로 <b>who</b>를 써요.", PANDA_T) + rule(
      "<b>선행사 = 사람</b>: 주격 <b>who</b> / 목적격 <b>who(m)</b> (구어체에서는 목적격도 주로 who)<br>"
      "<b>선행사 = 사물·동물</b>: 주격 <b>which</b> / 목적격 <b>which</b><br>"
      "예: someone <b>who</b> doesn't eat meat (사람) · a house <b>which</b> has a garden (사물)"),
  "qs": [q("I know a singer ____ writes her own songs.", ["who", "which"], 0,
           "선행사 <b>a singer</b>(사람)의 주격 → <b>who</b>."),
         q("This is the cafe ____ has great waffles.", ["who", "which"], 1,
           "선행사 <b>the cafe</b>(사물)의 주격 → <b>which</b>.")]},
 {"tag": "3단계 · 방학 여행 사진", "title": "만능 that 과 소유격 whose",
  "html": comic("📷 핍이 방학 때 찍은 사진들을 보여 줘요", [
      ("🐶", [(FOX, "Look! This is <b class=\"r\">the puppy</b> <b class=\"v\">that</b> I met in Jeju.", "l"),
              (PANDA, "So cute! I love <b class=\"r\">the photos</b> <b class=\"v\">that</b> you took at the beach.", "r")]),
      ("🏊", [(FOX, "Here is <b class=\"r\">a boy</b> <b class=\"v\">whose</b> sister is a famous swimmer.", "l"),
              (PANDA_Q, "Wait — why <b class=\"v\">whose</b> instead of who?", "r"),
              (BEAR, "Because it means 'his sister' — '<b class=\"v\">그 소년의</b> 여동생'!", "l")]),
    ]) + look("that은 언제 쓰고, whose는 어떤 자리에서 쓸까?",
      "<b>that</b>은 선행사가 사람·사물·동물 어느 것이든 주격·목적격 자리에 쓸 수 있어요(특히 사물·동물에 자주 씀). "
      "<b>whose</b>는 선행사의 <b>'~의'(소유격)</b>를 나타낼 때 바로 뒤 명사 앞에 써요.", FOX_T) + rule(
      "<b>that</b>: 선행사 종류에 관계없이 주격·목적격으로 사용 (사물·동물에 특히 자주 씀)<br>"
      "<b>whose</b>: 선행사 종류에 관계없이 <b>whose + 명사</b> 형태로 '~의'를 표현<br>"
      "정리 표 — 사람: <b>who·that</b>(주) / <b>who(m)·that</b>(목) / <b>whose</b>(소유) · 사물·동물: <b>which·that</b>(주·목) / <b>whose</b>(소유)"),
  "qs": [q("She found the cat ____ got lost last night.", ["who", "that"], 1,
           "선행사 <b>the cat</b>(동물)에는 who 불가 → <b>that</b>(또는 which)."),
         q("I met a girl ____ dream is to be a pilot.", ["who", "whose"], 1,
           "'그 소녀의 꿈(her dream)'이라는 소유 의미 + 명사 dream 앞 → <b>whose</b>.")]},
 {"tag": "4단계 · 깨진 교실 창문", "title": "의문사 who vs. 관계대명사 who",
  "html": comic("🪟 방과 후, 교실 창문이 깨져 있어요", [
      ("❓", [(BEAR_Q, "<b class=\"r\">Who</b> broke the classroom window?", "l"),
              (FOX_Q, "Not me! Wait — is that <b class=\"r\">who</b> a relative pronoun too?", "r")]),
      ("💡", [(PANDA, "No! '<b class=\"r\">Who</b> broke the window?' asks '<b>누가</b>?' — it has no antecedent.", "l"),
              (BEAR, "Right! In 'I know <b class=\"v\">the student who</b> fixed it', <b class=\"v\">who</b> modifies the student.", "r")]),
    ]) + look("같은 who인데, 의문사 who와 관계대명사 who를 한눈에 구별하는 방법은?",
      "<b>의문사 who</b>는 주로 의문문 앞에 와서 선행사 없이 <b>'누가 / 누구'</b>라고 해석해요. "
      "<b>관계대명사 who</b>는 바로 앞에 꾸며 주는 <b>사람 명사(선행사)</b>가 있어요.", PANDA_T) + rule(
      "<b>의문사 who</b>: 주로 의문문에 쓰여 <b>'누가, 누구'</b>의 의미 (선행사 없음)<br>"
      "예: <b>Who</b> broke the window? (누가 그 창문을 깼니?)<br>"
      "<b>관계대명사 who</b>: 앞의 사람 선행사를 수식하는 절을 이끔 (~하는/한)<br>"
      "예: I have an aunt <b>who</b> lives in London. (런던에 사는 고모)"),
  "qs": [q("\"Who called you this morning?\"에서 Who의 쓰임은? ____",
           ["의문사 ('누가')", "관계대명사 (선행사 수식)"], 0,
           "선행사 없이 문장 맨 앞에서 <b>'누가'</b>를 묻는 <b>의문사</b>."),
         q("\"I have a cousin who lives in Busan.\"에서 who의 쓰임은? ____",
           ["의문사 ('누가')", "관계대명사 (선행사 수식)"], 1,
           "앞의 선행사 <b>a cousin</b>을 뒤에서 수식하는 <b>관계대명사</b>.")]},
]

final = [
 # K (0. 개념 우선 확인 — 옳은 해석 고르기)
 q("올바른 해석 고르기: the girl who is reading a book → ____",
   ["소녀는 책을 읽고 있다", "책을 읽고 있는 소녀"], 1,
   "관계대명사절 <b>who is reading a book</b>이 선행사 the girl을 수식 → <b>책을 읽고 있는 소녀</b>.",
   "11-1-K1 reading", "meaning"),
 q("올바른 해석 고르기: the boy who I met → ____",
   ["내가 만난 소년", "나와 소년을 만난 사람"], 0,
   "목적격 관계대명사절 <b>who I met</b>이 선행사 the boy를 수식 → <b>내가 만난 소년</b>.",
   "11-1-K2 boy", "meaning"),
 q("올바른 해석 고르기: the shoes that I want to buy → ____",
   ["내가 사고 싶은 신발", "내가 원하는 신발을 사다"], 0,
   "<b>that I want to buy</b>가 선행사 the shoes를 뒤에서 수식 → <b>내가 사고 싶은 신발</b>.",
   "11-1-K3 shoes", "meaning"),
 # A (선행사와 관계대명사 찾기)
 q("They are the people who visited us last week. → 선행사와 관계대명사: ____",
   ["the people / who", "They / who", "us / who", "the people / visited"], 0,
   "관계대명사 <b>who</b> 바로 앞에서 수식을 받는 선행사는 <b>the people</b>.",
   "11-1-A1 people", "antecedent"),
 q("We found the bike that Peter lost a few days ago. → 선행사와 관계대명사: ____",
   ["Peter / that", "the bike / that", "We / that", "a few days / that"], 1,
   "피터가 잃어버린 대상인 <b>the bike</b>가 선행사, 연결하는 <b>that</b>이 관계대명사.",
   "11-1-A2 bike", "antecedent"),
 q("Do you know the girl whom Daniel helped on the street? → 선행사와 관계대명사: ____",
   ["Daniel / whom", "the street / whom", "the girl / whom", "you / whom"], 2,
   "목적격 관계대명사 <b>whom</b>이 수식하는 앞의 명사 <b>the girl</b>이 선행사.",
   "11-1-A4 girl", "antecedent"),
 q("He talked about a man whose son is a soccer player. → 선행사와 관계대명사: ____",
   ["a man / whose", "son / whose", "He / whose", "a soccer player / whose"], 0,
   "소유격 관계대명사 <b>whose</b>('그 남자의')가 수식하는 선행사는 <b>a man</b>.",
   "11-1-A5 man", "whose"),
 # B (괄호 안에서 알맞은 것 고르기)
 q("This is a book ____ is about the Korean War.", ["who", "which"], 1,
   "선행사 <b>a book</b>(사물)의 주격 → <b>which</b>.", "11-1-B1 book", "thing"),
 q("I invited the man ____ I met in France.", ["who", "which"], 0,
   "선행사 <b>the man</b>(사람)의 목적격(구어체에서 whom 대신 주로 씀) → <b>who</b>.", "11-1-B2 man", "person"),
 q("I don't like movies ____ have sad endings.", ["who", "that"], 1,
   "선행사 <b>movies</b>(사물)에는 who 불가 → <b>that</b>.", "11-1-B3 movies", "that"),
 q("Susan interviewed the director ____ made the movie.", ["who", "which"], 0,
   "선행사 <b>the director</b>(사람)의 주격 → <b>who</b>.", "11-1-B4 director", "person"),
 q("Do you remember the dress ____ I wore for the party?", ["whom", "that"], 1,
   "선행사 <b>the dress</b>(사물)에는 사람 목적격 whom 불가 → <b>that</b>.", "11-1-B5 dress", "that"),
 # C (어법에 맞게 고쳐 쓰기)
 q("어법에 맞게 고치기: That is the tree who my grandfather planted. → ____",
   ["That is the tree that my grandfather planted.",
    "That is the tree whom my grandfather planted.",
    "That is the tree whose my grandfather planted."], 0,
   "선행사 <b>the tree</b>(사물)에는 who·whom 불가 → <b>that</b>으로 고쳐요.", "11-1-C1 tree", "that"),
 q("어법에 맞게 고치기: Did you see a boy which is wearing a backpack? → ____",
   ["Did you see a boy whom is wearing a backpack?",
    "Did you see a boy who is wearing a backpack?",
    "Did you see a boy whose is wearing a backpack?"], 1,
   "선행사 <b>a boy</b>(사람)의 주격(동사 is wearing 앞) → <b>who</b>로 고쳐요.", "11-1-C2 boy", "person"),
 q("어법에 맞게 고치기: A vet is someone which treats sick animals. → ____",
   ["A vet is someone whom treats sick animals.",
    "A vet is someone whose treats sick animals.",
    "A vet is someone who treats sick animals."], 2,
   "선행사 <b>someone</b>(사람)의 주격(동사 treats 앞) → <b>who</b>로 고쳐요.", "11-1-C4 vet", "person"),
 q("어법에 맞게 고치기: Julia showed me the pictures whom she took in Japan. → ____",
   ["Julia showed me the pictures that she took in Japan.",
    "Julia showed me the pictures who she took in Japan.",
    "Julia showed me the pictures whose she took in Japan."], 0,
   "선행사 <b>the pictures</b>(사물)에는 whom·who 불가 → <b>that</b>으로 고쳐요.", "11-1-C5 pictures", "that"),
 # M (30초 완성 map)
 q("(피아노를 칠 수 있는 친구) a friend ____ can play the piano", ["who", "which"], 0,
   "선행사 <b>a friend</b>(사람)의 주격 → <b>who</b>.", "11-1-M1 friend", "person"),
 q("(내가 가장 좋아하는 친구) the friend ____ I like most", ["which", "that"], 1,
   "선행사 <b>the friend</b>(사람)에는 which 불가, 사람에도 쓰는 <b>that</b>.", "11-1-M2 like", "that"),
 q("(달아난 개) the dog ____ ran away", ["who", "that"], 1,
   "선행사 <b>the dog</b>(동물)에는 who 불가 → <b>that</b>.", "11-1-M3 dog", "that"),
 q("(1950년에 쓰인 책) a book ____ was written in 1950", ["which", "who"], 0,
   "선행사 <b>a book</b>(사물)의 주격 → <b>which</b>.", "11-1-M4 book", "thing"),
]

B = Bank("11-1")
b = B.add
# meaning (6)
b("meaning", "올바른 해석 고르기: the boy who plays basketball → ____",
  ["농구를 하는 소년", "소년은 농구를 한다"], 0,
  "<b>who plays basketball</b>이 선행사 the boy를 수식 → <b>농구를 하는 소년</b>.")
b("meaning", "올바른 해석 고르기: the song that she sang → ____",
  ["그녀가 노래를 불렀다", "그녀가 부른 노래"], 1,
  "목적격 관계대명사절 <b>that she sang</b>이 the song을 수식 → <b>그녀가 부른 노래</b>.")
b("meaning", "올바른 해석 고르기: a cafe which sells fresh bread → ____",
  ["신선한 빵을 파는 카페", "카페는 신선한 빵을 판다"], 0,
  "<b>which sells fresh bread</b>가 선행사 a cafe를 뒤에서 수식 → <b>신선한 빵을 파는 카페</b>.")
b("meaning", "올바른 해석 고르기: the teacher who(m) we met → ____",
  ["우리를 가르치는 선생님", "우리가 만난 선생님"], 1,
  "목적격 관계대명사절 <b>who(m) we met</b>이 the teacher를 수식 → <b>우리가 만난 선생님</b>.")
b("meaning", "올바른 해석 고르기: the movie that I watched yesterday → ____",
  ["내가 어제 본 영화", "나는 어제 영화를 보았다"], 0,
  "<b>that I watched yesterday</b>가 선행사 the movie를 수식 → <b>내가 어제 본 영화</b>.")
b("meaning", "올바른 해석 고르기: a girl whose hair is very long → ____",
  ["머리카락이 아주 긴 소녀", "긴 머리카락을 자른 소녀"], 0,
  "소유격 관계대명사절 <b>whose hair is very long</b>이 a girl을 수식 → <b>머리카락이 아주 긴 소녀</b>.")
# antecedent (6)
b("antecedent", "I have a sister who studies art in Seoul. → 선행사는? ____",
  ["I", "a sister", "Seoul"], 1,
  "관계대명사 <b>who</b> 바로 앞에서 수식을 받는 명사는 <b>a sister</b>.")
b("antecedent", "She bought a jacket which looked warm. → 선행사는? ____",
  ["a jacket", "She", "warm"], 0,
  "관계대명사 <b>which</b>가 수식하는 앞의 명사는 <b>a jacket</b>.")
b("antecedent", "Did you eat the cake that Mom made? → 선행사는? ____",
  ["Mom", "you", "the cake"], 2,
  "엄마가 만든 대상이자 <b>that</b> 바로 앞 명사인 <b>the cake</b>가 선행사.")
b("antecedent", "He is the singer whom my friends love. → 선행사는? ____",
  ["the singer", "my friends", "He"], 0,
  "목적격 관계대명사 <b>whom</b>이 수식하는 선행사는 <b>the singer</b>.")
b("antecedent", "We saw a dog whose tail was very short. → 선행사는? ____",
  ["tail", "a dog", "We"], 1,
  "소유격 <b>whose</b>('그 개의')가 수식하는 선행사는 <b>a dog</b>.")
b("antecedent", "This is the museum that opened last month. → 선행사와 관계대명사: ____",
  ["last month / that", "This / that", "the museum / that"], 2,
  "<b>that</b>이 이끄는 절이 수식하는 선행사는 <b>the museum</b>.")
# person (7)
b("person", "I have an uncle ____ works at a hospital.", ["who", "which"], 0,
  "선행사 <b>an uncle</b>(사람)의 주격 → <b>who</b>.")
b("person", "She is the dancer ____ won first place.", ["which", "who"], 1,
  "선행사 <b>the dancer</b>(사람)의 주격 → <b>who</b>.")
b("person", "Do you know the student ____ I talked with?", ["which", "who"], 1,
  "선행사 <b>the student</b>(사람)의 목적격 → <b>who</b>.")
b("person", "A chef is a person ____ cooks food at a restaurant.", ["who", "which", "whose"], 0,
  "선행사 <b>a person</b>(사람)의 주격(동사 cooks 앞) → <b>who</b>.")
b("person", "He is the coach ____ the players respect.", ["which", "whom", "whose"], 1,
  "선행사 <b>the coach</b>(사람)의 목적격(respect의 목적어) → <b>whom</b>.")
b("person", "The woman ____ helped me was very kind.", ["who", "whom", "which"], 0,
  "선행사 <b>The woman</b>(사람)의 주격(동사 helped 앞)이라 whom 불가 → <b>who</b>.")
b("person", "I called the friend ____ I saw at the subway station.", ["which", "who", "whose"], 1,
  "선행사 <b>the friend</b>(사람)의 목적격 → <b>who</b>.")
# thing (6)
b("thing", "I need a bag ____ is big enough for my laptop.", ["who", "which"], 1,
  "선행사 <b>a bag</b>(사물)의 주격 → <b>which</b>.")
b("thing", "This is the bridge ____ connects the two cities.", ["which", "who"], 0,
  "선행사 <b>the bridge</b>(사물)의 주격 → <b>which</b>.")
b("thing", "We stayed at a hotel ____ was near the beach.", ["whom", "which"], 1,
  "선행사 <b>a hotel</b>(사물)의 주격 → <b>which</b>.")
b("thing", "Look at the bird ____ is sitting on the roof.", ["which", "who"], 0,
  "선행사 <b>the bird</b>(동물)의 주격 → <b>which</b>.")
b("thing", "I lost the umbrella ____ I bought last week.", ["who", "which", "whose"], 1,
  "선행사 <b>the umbrella</b>(사물)의 목적격 → <b>which</b>.")
b("thing", "She drew a picture ____ won the school contest.", ["which", "whom", "who"], 0,
  "선행사 <b>a picture</b>(사물)의 주격 → <b>which</b>.")
# that (7)
b("that", "I like comic books ____ make me laugh.", ["who", "that"], 1,
  "선행사 <b>comic books</b>(사물)에는 who 불가 → <b>that</b>.")
b("that", "He adopted a puppy ____ had brown spots.", ["that", "who"], 0,
  "선행사 <b>a puppy</b>(동물)에는 who 불가 → <b>that</b>.")
b("that", "Here is the key ____ opens the front door.", ["whom", "that"], 1,
  "선행사 <b>the key</b>(사물)에는 whom 불가 → <b>that</b>.")
b("that", "She is the classmate ____ I sit next to.", ["which", "that"], 1,
  "선행사 <b>the classmate</b>(사람)에는 which 불가, 사람에도 쓰는 <b>that</b>.")
b("that", "I enjoyed the noodles ____ my brother cooked.", ["who", "that", "whose"], 1,
  "선행사 <b>the noodles</b>(사물)의 목적격 → <b>that</b>.")
b("that", "We visited the town ____ became famous for apples.", ["that", "who", "whom"], 0,
  "선행사 <b>the town</b>(사물, 주격) → <b>that</b>.")
b("that", "This is the phone ____ I want for my birthday.", ["whom", "who", "that"], 2,
  "선행사 <b>the phone</b>(사물)의 목적격 → <b>that</b>.")
# whose (6)
b("whose", "I have a friend ____ dad is a firefighter.", ["who", "whose"], 1,
  "'그 친구의 아빠(his/her dad)'라는 소유 의미 → <b>whose</b>.")
b("whose", "She lives in a house ____ roof is blue.", ["whose", "which"], 0,
  "'그 집의 지붕(its roof)'이라는 소유 의미 → <b>whose</b>.")
b("whose", "We met a boy ____ name was Kevin.", ["who", "whose", "which"], 1,
  "'그 소년의 이름(his name)'이라는 소유 의미 → <b>whose</b>.")
b("whose", "I read a book ____ ending surprised everyone.", ["whose", "that", "who"], 0,
  "'그 책의 결말(its ending)'이라는 소유 의미 → <b>whose</b>.")
b("whose", "Look at the dog ____ legs are very short.", ["which", "who", "whose"], 2,
  "'그 개의 다리(its legs)'라는 소유 의미 → <b>whose</b>.")
b("whose", "Do you know the singer ____ voice is so sweet?", ["whose", "whom", "which"], 0,
  "'그 가수의 목소리(his/her voice)'라는 소유 의미 → <b>whose</b>.")
# whodiff (6)
b("whodiff", "\"Who left this notebook on my desk?\"에서 Who의 쓰임은? ____",
  ["의문사 ('누가')", "관계대명사 (선행사 수식)"], 0,
  "선행사 없이 문장 앞에서 <b>'누가'</b>를 묻는 <b>의문사</b>.")
b("whodiff", "\"I know a girl who speaks three languages.\"에서 who의 쓰임은? ____",
  ["의문사 ('누가')", "관계대명사 (선행사 수식)"], 1,
  "앞의 선행사 <b>a girl</b>을 뒤에서 수식하는 <b>관계대명사</b>.")
b("whodiff", "\"Who is your homeroom teacher?\"에서 Who의 쓰임은? ____",
  ["의문사 ('누구')", "관계대명사 (선행사 수식)"], 0,
  "의문문 맨 앞에서 <b>'누구'</b>를 묻는 <b>의문사</b>.")
b("whodiff", "\"The boy who sits behind me is very funny.\"에서 who의 쓰임은? ____",
  ["의문사 ('누가')", "관계대명사 (선행사 수식)"], 1,
  "선행사 <b>The boy</b>를 수식하는 절을 이끄는 <b>관계대명사</b>.")
b("whodiff", "다음 중 who가 관계대명사로 쓰인 문장은? ____",
  ["Who wants to join our club?", "She is the writer who wrote this story.", "Who did you meet at the mall?"], 1,
  "선행사 <b>the writer</b>를 뒤에서 수식하는 두 번째 문장이 <b>관계대명사</b>.")
b("whodiff", "다음 중 who가 의문사로 쓰인 문장은? ____",
  ["Who baked these cookies?", "I have an uncle who lives in Canada.", "He is the doctor who treated my cat."], 0,
  "선행사 없이 <b>'누가'</b>를 묻는 첫 번째 문장이 <b>의문사</b>.")

save(sys.argv[1], "11-1", "중학영문법 클리어 2 · Chapter 11 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 11 Unit 1: 관계대명사의 개념",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>선행사가 사람인지 사물·동물인지</b>, 그리고 관계대명사가 <b>주격·목적격·소유격 중 어떤 역할인지</b> 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 관계대명사는 앞 명사(선행사)를 뒤에서 수식 · 사람: who(주) / who(m)(목) · 사물·동물: which(주·목) · "
     "만능: that(사물·동물에 자주 씀) · 소유격('~의'): whose · 의문사 who('누가/누구')는 선행사 없음")
