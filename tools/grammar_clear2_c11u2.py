# 중학영문법 클리어 2 Chapter 11 Unit 2 (관계대명사의 역할) → content/grammar/clear2-c11u2.json
# 실전 20 = K3 + A4 + B4 + C4 + M3 + E2
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "subj": "주격 관계대명사: 절에서 주어 역할 (사람 who / 사물·동물 which / 공통 that)",
    "sva": "주격 관계대명사 뒤 동사의 수 일치: 선행사가 단수면 단수동사, 복수면 복수동사",
    "obj": "목적격 관계대명사: 절에서 목적어 역할 (사람 who(m) / 사물·동물 which / 공통 that)",
    "noobj": "목적격 관계대명사절 목적어 중복 금지 (that I like it ❌ → that I like ⭕)",
    "whose": "소유격 관계대명사 whose: 선행사 종류에 상관없이 소유(~의) 역할",
    "whosenoun": "whose + 명사: whose 뒤에 his·her·its·관사 없이 바로 명사",
}

steps = [
 {"tag": "1단계 · 영화 동아리", "title": "주격 관계대명사 (who · which · that)",
  "html": comic("🎬 동아리에서 좋아하는 배우와 영화 이야기를 해요", [
      ("🎥", [(FOX, "He is an actor <b class=\"v\">who</b> appears in a lot of popular movies.", "l"),
              (PANDA, "I know him! I like movies <b class=\"v\">which</b> tell exciting stories.", "r")]),
      ("❓", [(FOX_T, "Why did you use <b class=\"v\">which</b> instead of <b class=\"r\">who</b>?", "l"),
              (PANDA, "Because <b class=\"v\">movies</b> aren't people! You can also use <b class=\"v\">that</b>.", "r")]),
    ]) + look("who 와 which 바로 뒤에 어떤 품사가 왔고, 절 안에서 무슨 역할을 할까?",
      "<b>appears</b>, <b>tell</b> 처럼 바로 뒤에 <b>동사</b>가 왔어요. 즉 who 와 which 가 관계대명사절에서 <b>주어</b> 역할을 하는 <b>주격 관계대명사</b>예요.", FOX_T) + rule(
      "<b>주격 관계대명사</b> = 관계대명사절에서 <b>주어</b> 역할 (바로 뒤에 동사가 옴)<br>"
      "선행사가 <b>사람</b> → <b>who / that</b>: I saw a man <b>who</b> was sleeping on a bench.<br>"
      "선행사가 <b>사물·동물</b> → <b>which / that</b>: This is a bus <b>which</b> goes to school.<br>"
      "※ 주격 자리에는 목적격 <b>whom</b> 을 쓸 수 없어요."),
  "qs": [q("I have a friend ____ plays the drums in our school band.", ["who", "whom", "which"], 0,
           "선행사가 사람(a friend)이고 뒤에 동사 plays 가 오므로 주격 <b>who</b>. (whom 은 목적격)"),
         q("This is the app ____ helps me study English.", ["who", "which", "whom"], 1,
           "선행사가 사물(the app)이고 뒤에 동사 helps 가 오므로 주격 <b>which</b>.")]},

 {"tag": "2단계 · 시험 전날 공부", "title": "주격 관계대명사 뒤 동사의 수 일치",
  "html": comic("📝 곰 아저씨와 중간고사 포인트를 정리해요", [
      ("📚", [(FOX, "I have a sister who <b class=\"r\">are</b> studying in Germany.", "l"),
              (BEAR_Q, "Wait! Look before who. <b class=\"v\">A sister</b> is singular!", "r")]),
      ("💡", [(PANDA, "Oh! A sister who <b class=\"v\">is</b> studying, and movies which <b class=\"v\">have</b> happy endings!", "l"),
              (BEAR, "Exactly! Always match the verb to the noun before who or which.", "r")]),
    ]) + look("주격 관계대명사 뒤 동사의 단수·복수는 무엇을 보고 정할까?",
      "관계대명사 자체에는 단·복수가 없어요. 바로 앞의 <b>선행사</b>가 단수면 <b>단수동사</b>(is, lives, has), 복수면 <b>복수동사</b>(are, live, have)를 써요.", PANDA_T) + rule(
      "<b>시험 Point · 주격 관계대명사 뒤 동사의 수 일치</b><br>"
      "선행사가 <b>단수</b> → 단수동사: I have <b>a sister</b> who <b>is</b> studying in Germany.<br>"
      "선행사가 <b>복수</b> → 복수동사: I like <b>movies</b> which <b>have</b> happy endings.<br>"
      "※ 선행사의 인칭과 수에 동사를 일치시키는 건 내신 단골 출제 포인트!"),
  "qs": [q("I know a student who ____ three languages.", ["speak", "speaks"], 1,
           "선행사 <b>a student</b> 가 3인칭 단수 → 단수동사 <b>speaks</b>."),
         q("Look at the students who ____ cleaning the classroom.", ["is", "are"], 1,
           "선행사 <b>the students</b> 가 복수 → 복수동사 <b>are</b>.")]},

 {"tag": "3단계 · 분실물 센터", "title": "목적격 관계대명사 (목적어 중복 주의!)",
  "html": comic("📱 모모가 잃어버린 물건을 찾았어요", [
      ("🔍", [(PANDA_Q, "This is the cell phone <b class=\"v\">that</b> I bought <b class=\"r\">it</b> yesterday!", "l"),
              (BEAR, "Drop <b class=\"r\">it</b>! <b class=\"v\">that</b> already works as the object of bought.", "r")]),
      ("💍", [(FOX, "Like 'She lost the ring <b class=\"v\">which</b> Dave gave to her' — no extra 'it'!", "l"),
              (PANDA, "And for a person, we use <b class=\"v\">who</b>, <b class=\"v\">whom</b>, or <b class=\"v\">that</b>!", "r")]),
    ]) + look("This is the cell phone that I bought it yesterday. 에서 it 을 왜 빼야 할까?",
      "목적격 관계대명사 <b>that</b> 이 이미 <b>bought 의 목적어</b> 역할을 해요. 뒤에 <b>it</b> 을 또 쓰면 목적어가 중복돼서 틀린 문장이 돼요.", FOX_T) + rule(
      "<b>목적격 관계대명사</b> = 관계대명사절에서 <b>목적어</b> 역할 (뒤에 <b>주어 + 동사</b>가 옴)<br>"
      "선행사가 <b>사람</b> → <b>who / whom / that</b>: The man <b>whom</b> I met was my uncle.<br>"
      "선행사가 <b>사물·동물</b> → <b>which / that</b>: She lost the ring <b>which</b> Dave gave to her.<br>"
      "⚠️ 관계대명사절에 <b>목적어(it, them, him 등) 중복 금지</b>: the book that I like it (❌) → <b>the book that I like</b> (⭕)"),
  "qs": [q("Here is the jacket ____ I wore on the school trip.", ["who", "which", "whose"], 1,
           "선행사가 사물(the jacket)이고 wore 의 목적어 역할(뒤에 주어+동사 I wore) → 목적격 <b>which</b>."),
         q("(내가 가장 좋아하는 노래) the song ____", ["that I like most", "that I like it most"], 0,
           "목적격 관계대명사 that 이 이미 목적어 역할 → it 중복 금지! <b>that I like most</b>.")]},

 {"tag": "4단계 · 사진 전시회", "title": "소유격 관계대명사 whose",
  "html": comic("📸 학교 게시판에 사진과 소개 글을 붙였어요", [
      ("🐶", [(FOX, "I have a dog <b class=\"v\">whose legs</b> are short.", "l"),
              (PANDA, "Cute! And I met a boy <b class=\"v\">whose dream</b> is to be an astronaut.", "r")]),
      ("📖", [(FOX_T, "Wait, is it '<b class=\"r\">whose his dream</b>' or '<b class=\"v\">whose dream</b>'?", "l"),
              (BEAR, "Just <b class=\"v\">whose dream</b>! <b class=\"v\">whose</b> works for people, animals, and things.", "r")]),
    ]) + look("whose 뒤에는 항상 무엇이 오고, 선행사가 사람·동물·사물일 때 모양이 다를까?",
      "whose 뒤에는 항상 <b>명사</b>(legs, dream, cover 등)가 바로 와요. 선행사 종류와 상관없이 모두 <b>whose</b> 를 쓰고, 뒤에 <b>his·her·its</b> 를 겹쳐 쓰지 않아요.", PANDA_T) + rule(
      "<b>소유격 관계대명사 whose</b> = 선행사에 관계없이 <b>사람·동물·사물 모두 whose</b> (~의)<br>"
      "<b>whose + 명사</b> 어순: a boy <b>whose dream</b> is... / a dog <b>whose legs</b> are... / a book <b>whose cover</b> is...<br>"
      "⚠️ whose 뒤에 <b>his, her, its, the, a</b> 중복 금지: whose his father (❌) → <b>whose father</b> (⭕)"),
  "qs": [q("I met a girl ____ brother goes to our school.", ["who", "whom", "whose"], 2,
           "소녀의 남동생(소유격) + 명사 brother → <b>whose</b>."),
         q("(지붕이 파란색인 집) a house ____", ["whose roof is blue", "whose its roof is blue", "which roof is blue"], 0,
           "사물 선행사도 소유격은 <b>whose</b> + 명사이며 its 중복 금지 → <b>whose roof is blue</b>.")]},
]

BBOX = ["who", "whom", "whose", "which"]
final = [
 # K (개념 우선 확인 0: 옳은 표현 고르기)
 q("(내가 좋아하는 책) ____", ["the book that I like", "the book that I like it"], 0,
   "목적격 관계대명사 that 이 이미 목적어 역할을 하므로 it 을 또 쓰지 않아요 → <b>the book that I like</b>.", "11-2-K1 like", "noobj"),
 q("(아버지가 의사인 어떤 남자) ____", ["a man whose his father is a doctor", "a man whose father is a doctor"], 1,
   "whose 가 이미 소유격이므로 뒤에 his 를 겹쳐 쓰지 않아요 → <b>a man whose father is a doctor</b>.", "11-2-K2 whose father", "whosenoun"),
 q("(도움이 필요한 사람들) ____", ["people who need help", "people who needs help"], 0,
   "선행사 people 이 복수이므로 주격 관계대명사 뒤 동사도 복수형 → <b>people who need help</b>.", "11-2-K3 people need", "sva"),
 # A (괄호 안에서 고르기)
 q("I have a brother ____ is 10 years old.", ["who", "whom"], 0,
   "뒤에 동사 is 가 바로 오므로 주어 역할인 주격 관계대명사 <b>who</b>. (whom 은 목적격)", "11-2-A1 who", "subj"),
 q("My dad helped a woman ____ car broke down.", ["who", "whose"], 1,
   "그 여자의 차(her car)를 나타내는 소유격 + 명사 car → <b>whose</b>.", "11-2-A2 whose car", "whose"),
 q("I have an aunt who ____ in London.", ["live", "lives"], 1,
   "선행사 an aunt 가 3인칭 단수이므로 단수동사 <b>lives</b>.", "11-2-A3 lives", "sva"),
 q("Look at the children who ____ playing football.", ["is", "are"], 1,
   "선행사 the children 이 복수이므로 복수동사 <b>are</b>.", "11-2-A4 are", "sva"),
 # B (<보기>에서 고르기)
 q("The girl ____ called me yesterday was Sophia.", BBOX, 0,
   "선행사가 사람(The girl)이고 동사 called 의 주어 역할이므로 주격 <b>who</b>.", "11-2-B1 who called", "subj"),
 q("I have a cat ____ eyes are blue.", BBOX, 2,
   "고양이의 눈(its eyes)처럼 소유를 나타내고 뒤에 명사 eyes 가 오므로 <b>whose</b>.", "11-2-B2 whose eyes", "whose"),
 q("He made a salad with the tomatoes ____ he grew.", BBOX, 3,
   "선행사가 사물(the tomatoes)이고 grew 의 목적어 역할이므로 목적격 <b>which</b>.", "11-2-B3 which grew", "obj"),
 q("The man ____ I met this morning was my uncle.", ["whom", "whose", "which"], 0,
   "선행사가 사람(The man)이고 met 의 목적어 역할(뒤에 주어+동사 I met)이므로 목적격 <b>whom</b>.", "11-2-B4 whom met", "obj"),
 # C (우리말에 맞게 완성)
 q("(너는 이 기계를 발명한 사람을 아니?) Do you know the person ____ this machine?",
   ["whom invented", "who invented", "which invented", "whose invented"], 1,
   "선행사가 사람(the person)이고 동사 invented 의 주어 역할 → <b>who invented</b>.", "11-2-C1 who invented", "subj"),
 q("(나는 꿈이 우주비행사가 되는 것인 한 소년을 만났다.) I met ____ is to be an astronaut.",
   ["a boy who dream", "a boy whose his dream", "a boy whose dream", "a boy whom dream"], 2,
   "그 소년의 꿈(his dream)은 소유격 <b>whose</b> + 명사 dream (his 중복 ❌) → <b>a boy whose dream</b>.", "11-2-C2 whose dream", "whose"),
 q("(나는 우리가 어젯밤에 봤던 영화가 정말 좋았어.) I really liked the movie ____ last night.",
   ["which we saw it", "who we saw", "which we saw", "whose we saw"], 2,
   "선행사가 사물(the movie)이고 saw 의 목적어 역할이며 it 중복 금지 → <b>which we saw</b>.", "11-2-C3 which we saw", "obj"),
 q("(표지가 빨간색인 책이 있다.) There is ____ is red.",
   ["a book whose cover", "a book whose its cover", "a book which cover", "a book who cover"], 0,
   "사물 선행사(a book)도 소유격은 <b>whose</b> + 명사 cover (its 중복 ❌) → <b>a book whose cover</b>.", "11-2-C4 whose cover", "whosenoun"),
 # M (30초 완성 map)
 q("(나는 프랑스어를 할 수 있는 한 남자를 안다.) I know a man ____ can speak French.", ["who", "which"], 0,
   "선행사가 사람(a man)이고 주어 역할이므로 주격 관계대명사 <b>who</b>.", "11-2-M1 who French", "subj"),
 q("(나는 어제 잃어버린 펜을 찾았다.) I found the pen ____ I lost yesterday.", ["whom", "that"], 1,
   "선행사가 사물(the pen)이므로 사람을 받는 whom 은 불가, 목적격 <b>that</b> 이 정답.", "11-2-M2 that pen", "obj"),
 q("(나는 어머니가 유명한 여배우인 한 소년을 안다.) I know a boy ____ mother is a famous actress.", ["who", "whose"], 1,
   "그 소년의 어머니(his mother)를 나타내는 소유격 + 명사 mother → <b>whose</b>.", "11-2-M3 whose mother", "whose"),
 # E (책 설명 예문 보충)
 q("I like movies which ____ happy endings.", ["has", "have"], 1,
   "선행사 movies 가 복수이므로 주격 관계대명사 뒤 동사도 복수형 <b>have</b>.", "11-2-E1 movies have", "sva"),
 q("(이것이 내가 어제 산 휴대전화이다.) This is the cell phone ____.",
   ["that I bought it yesterday", "that I bought yesterday", "who I bought yesterday"], 1,
   "목적격 관계대명사 that 이 bought 의 목적어를 대신하므로 it 중복 금지 → <b>that I bought yesterday</b>.", "11-2-E2 bought", "noobj"),
]

B = Bank("11-2")
b = B.add
# subj (8)
b("subj", "I have a classmate ____ writes comic books.", ["who", "whom", "which"], 0,
  "선행사가 사람(a classmate)이고 동사 writes 의 주어 역할 → 주격 <b>who</b>.")
b("subj", "She bought a bike ____ was on sale.", ["who", "which", "whose"], 1,
  "선행사가 사물(a bike)이고 동사 was 의 주어 역할 → 주격 <b>which</b>.")
b("subj", "Do you know the singer ____ won first prize?", ["which", "who", "whom"], 1,
  "선행사가 사람(the singer)이고 동사 won 의 주어 역할 → 주격 <b>who</b>.")
b("subj", "There is a cafe ____ sells fresh bread near my house.", ["who", "whom", "that"], 2,
  "선행사가 사물(a cafe)이고 동사 sells 의 주어 역할 → 주격 <b>that</b>.")
b("subj", "He is the coach ____ trains our basketball team.", ["whom", "who", "which"], 1,
  "선행사가 사람(the coach)이고 동사 trains 의 주어 역할 → 주격 <b>who</b>.")
b("subj", "We saw a puppy ____ was running across the park.", ["which", "who", "whom"], 0,
  "선행사가 동물(a puppy)이고 동사 was running 의 주어 역할 → 주격 <b>which</b>.")
b("subj", "I met a tour guide ____ knew a lot about Korean history.", ["which", "whose", "who"], 2,
  "선행사가 사람(a tour guide)이고 동사 knew 의 주어 역할 → 주격 <b>who</b>.")
b("subj", "Take the subway ____ goes to Gangnam Station.", ["who", "which", "whose"], 1,
  "선행사가 사물(the subway)이고 동사 goes 의 주어 역할 → 주격 <b>which</b>.")
# sva (8)
b("sva", "I have a cousin who ____ in Busan.", ["live", "lives"], 1,
  "선행사 a cousin 이 3인칭 단수 → 단수동사 <b>lives</b>.")
b("sva", "Look at the birds which ____ sitting on the roof.", ["is", "are"], 1,
  "선행사 the birds 가 복수 → 복수동사 <b>are</b>.")
b("sva", "She likes songs that ____ a fast beat.", ["has", "have"], 1,
  "선행사 songs 가 복수 → 복수동사 <b>have</b>.")
b("sva", "He is a baker who ____ delicious cookies every morning.", ["make", "makes"], 1,
  "선행사 a baker 가 3인칭 단수 → 단수동사 <b>makes</b>.")
b("sva", "I want to read a book which ____ easy to understand.", ["is", "are"], 0,
  "선행사 a book 이 단수 → 단수동사 <b>is</b>.")
b("sva", "The students who ____ in the library should be quiet.", ["study", "studies"], 0,
  "선행사 The students 가 복수 → 복수동사 <b>study</b>.")
b("sva", "There is a museum that ____ free on Sundays.", ["is", "are"], 0,
  "선행사 a museum 이 단수 → 단수동사 <b>is</b>.")
b("sva", "We met two girls who ____ to the same middle school.", ["go", "goes"], 0,
  "선행사 two girls 가 복수 → 복수동사 <b>go</b>.")
# obj (8)
b("obj", "The soup ____ my mom cooked was really warm.", ["who", "which", "whose"], 1,
  "선행사가 사물(The soup)이고 cooked 의 목적어 역할 → 목적격 <b>which</b>.")
b("obj", "The teacher ____ we respect most is Mr. Kim.", ["whom", "which", "whose"], 0,
  "선행사가 사람(The teacher)이고 respect 의 목적어 역할 → 목적격 <b>whom</b>.")
b("obj", "I still have the letter ____ you sent me last winter.", ["who", "whom", "that"], 2,
  "선행사가 사물(the letter)이고 sent 의 목적어 역할 → 목적격 <b>that</b>.")
b("obj", "She is the friend ____ I invited to my birthday party.", ["which", "whom", "whose"], 1,
  "선행사가 사람(the friend)이고 invited 의 목적어 역할 → 목적격 <b>whom</b>.")
b("obj", "Did you enjoy the concert ____ we watched on TV?", ["who", "which", "whose"], 1,
  "선행사가 사물(the concert)이고 watched 의 목적어 역할 → 목적격 <b>which</b>.")
b("obj", "The boy ____ I helped yesterday thanked me today.", ["whom", "which", "whose"], 0,
  "선행사가 사람(The boy)이고 helped 의 목적어 역할 → 목적격 <b>whom</b>.")
b("obj", "This is the camera ____ my dad gave me for my birthday.", ["who", "whom", "which"], 2,
  "선행사가 사물(the camera)이고 gave 의 목적어 역할 → 목적격 <b>which</b>.")
b("obj", "I forgot the password ____ I made last week.", ["whom", "that", "whose"], 1,
  "선행사가 사물(the password)이고 made 의 목적어 역할 → 목적격 <b>that</b>.")
# noobj (6)
b("noobj", "(내가 어제 빌린 책) the book ____", ["that I borrowed it yesterday", "that I borrowed yesterday"], 1,
  "목적격 관계대명사 that 이 목적어 역할이므로 it 중복 금지 → <b>that I borrowed yesterday</b>.")
b("noobj", "(그녀가 찍은 사진들) the photos ____", ["which she took", "which she took them"], 0,
  "목적격 관계대명사 which 가 took 의 목적어 역할이므로 them 중복 금지 → <b>which she took</b>.")
b("noobj", "This is the cake ____.", ["that my sister baked", "that my sister baked it"], 0,
  "that 이 baked 의 목적어를 대신하므로 it 을 쓰지 않아요 → <b>that my sister baked</b>.")
b("noobj", "He is the player ____.", ["whom everyone admires him", "whom everyone admires"], 1,
  "whom 이 admires 의 목적어 역할이므로 him 중복 금지 → <b>whom everyone admires</b>.")
b("noobj", "I found the gloves ____.", ["which I lost them on the bus", "which I lost on the bus"], 1,
  "which 가 lost 의 목적어를 대신하므로 them 을 빼야 해요 → <b>which I lost on the bus</b>.")
b("noobj", "(우리가 점심에 먹은 피자) the pizza ____", ["that we ate for lunch", "that we ate it for lunch"], 0,
  "that 이 ate 의 목적어 역할이므로 it 중복 금지 → <b>that we ate for lunch</b>.")
# whose (8)
b("whose", "I have a friend ____ sister is a famous swimmer.", ["who", "whom", "whose"], 2,
  "친구의 여동생(소유격) + 명사 sister → <b>whose</b>.")
b("whose", "We saw a bird ____ wings were bright blue.", ["which", "whose", "who"], 1,
  "새의 날개(소유격) + 명사 wings → 동물 선행사도 <b>whose</b>.")
b("whose", "She lives in an apartment ____ windows face the river.", ["whose", "which", "who"], 0,
  "아파트의 창문(소유격) + 명사 windows → 사물 선행사도 <b>whose</b>.")
b("whose", "Do you know the student ____ painting won the contest?", ["who", "whose", "whom"], 1,
  "학생의 그림(소유격) + 명사 painting → <b>whose</b>.")
b("whose", "They adopted a rabbit ____ ears are very long.", ["which", "who", "whose"], 2,
  "토끼의 귀(소유격) + 명사 ears → 동물 선행사도 <b>whose</b>.")
b("whose", "I bought a desk ____ drawers are very deep.", ["whose", "which", "whom"], 0,
  "책상의 서랍(소유격) + 명사 drawers → 사물 선행사도 <b>whose</b>.")
b("whose", "He is a writer ____ books are popular around the world.", ["who", "whose", "which"], 1,
  "작가의 책들(소유격) + 명사 books → <b>whose</b>.")
b("whose", "We visited a town ____ streets were full of flowers.", ["which", "who", "whose"], 2,
  "마을의 거리(소유격) + 명사 streets → 사물 선행사도 <b>whose</b>.")
# whosenoun (6)
b("whosenoun", "(이름이 민수인 소년) a boy ____", ["whose his name is Minsu", "whose name is Minsu"], 1,
  "whose 뒤에 소유격 his 를 중복해서 쓰지 않아요 → <b>whose name is Minsu</b>.")
b("whosenoun", "(꼬리가 긴 고양이) a cat ____", ["whose tail is long", "whose its tail is long"], 0,
  "whose 뒤에 소유격 its 를 중복하지 않고 바로 명사 → <b>whose tail is long</b>.")
b("whosenoun", "(삼촌이 파일럿인 소녀) a girl ____",
  ["whose uncle is a pilot", "whose her uncle is a pilot", "who uncle is a pilot"], 0,
  "whose 뒤에 her 없이 바로 명사 uncle → <b>whose uncle is a pilot</b>.")
b("whosenoun", "I know a girl ____.",
  ["whose her hobby is baking", "whose hobby is baking", "who hobby is baking"], 1,
  "whose 뒤에 her 없이 바로 명사 hobby → <b>whose hobby is baking</b>.")
b("whosenoun", "We found a tree ____.",
  ["whose its leaves are yellow", "which leaves are yellow", "whose leaves are yellow"], 2,
  "사물 선행사도 소유격은 <b>whose</b> + 명사(its 중복 금지) → <b>whose leaves are yellow</b>.")
b("whosenoun", "(부모님이 선생님인 친구들) friends ____",
  ["whose their parents are teachers", "whose parents are teachers"], 1,
  "whose 뒤에 their 를 또 쓰지 않고 바로 명사 parents → <b>whose parents are teachers</b>.")

save(sys.argv[1], "11-2", "중학영문법 클리어 2 · Chapter 11 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 11 Unit 2: 관계대명사의 역할",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 빈칸 뒤가 <b>동사</b>면 주격(선행사에 수 일치!), <b>주어+동사</b>면 목적격(목적어 중복 ❌), <b>명사</b>면 소유격 <b>whose</b>(his·its 중복 ❌)를 떠올리세요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 주격(who·which·that + 동사, 선행사에 동사 수 일치) · 목적격(who(m)·which·that + 주어+동사, 목적어 중복 ❌) · 소유격(사람·사물·동물 모두 whose + 명사, his·her·its 중복 ❌)")
