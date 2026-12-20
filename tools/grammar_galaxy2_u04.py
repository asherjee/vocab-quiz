# Galaxy Grammar 2 Unit 4 (The Verb Be) → content/grammar/galaxy2-u04.json
# 책 문제 추출본과 원본 p.22~24 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "present_am": "현재의 I에는 am / 부정은 am not",
    "present_is": "현재의 he·she·it·하나에는 is",
    "present_are": "현재의 you·we·they·여럿에는 are",
    "present_neg": "현재 부정: am not / isn't / aren't",
    "present_q": "현재 질문: Am/Are/Is + 주어 ...?",
    "past_was": "과거의 I·he·she·it·하나에는 was",
    "past_were": "과거의 you·we·they·여럿에는 were",
    "past_q": "과거 질문: Was/Were + 주어 ...?",
}

steps = [
 {"tag": "1단계 · 교실에서", "title": "현재형 am · is · are",
  "html": comic("🏫 새 학기 교실에서 인사해요", [
      ("🙋", [(FOX, "I <b class=\"v\">am</b> Pip.", "l"), (PANDA, "I <b class=\"v\">am</b> Momo!", "r")]),
      ("👨‍🏫", [(BEAR, "I <b class=\"r\">am</b> your teacher.", "l"), (FOX, "He <b class=\"r\">is</b> nice!", "r")]),
      ("🦊🐼", [(PANDA, "We <b class=\"v\">are</b> in the same class.", "l")]),
    ]) + look("I는 am, he는 is, we는 are. 주어가 바뀌면 무엇이 달라질까?",
      "be동사는 주어와 짝을 맞춰요. <b>I-am</b>, <b>he/she/it-is</b>, <b>you/we/they-are</b>로 짝지어요.") + rule(
      "<b>I am</b> · <b>He/She/It is</b> · <b>You/We/They are</b><br>한 사람·한 물건은 is, 여러 사람·여러 물건은 are예요."),
  "qs": [q("I ____ ten years old.", ["am", "is"], 0, "I와 짝은 <b>am</b>."),
         q("My friends ____ kind.", ["is", "are"], 1, "friends는 여러 명 → <b>are</b>.")]},
 {"tag": "2단계 · 오늘의 상태", "title": "현재 부정문과 질문",
  "html": comic("🌦️ 소풍을 가도 될까요?", [
      ("☁️", [(FOX, "It <b class=\"v\">isn't</b> sunny.", "l"), (PANDA, "We <b class=\"v\">aren't</b> ready.", "r")]),
      ("🎒", [(BEAR, "<b class=\"r\">Are</b> you ready now?", "l"), (PANDA_Q, "Yes, I <b class=\"r\">am</b>!", "r")]),
    ]) + look("isn't와 aren't는 어떤 뜻이고, Are you ...?에서는 왜 Are가 앞에 왔을까?",
      "isn't와 aren't는 <b>아니다</b>라는 뜻이에요. 질문할 때는 be동사를 <b>주어 앞으로</b> 보내요.", PANDA_T) + rule(
      "부정: am not · is not = <b>isn't</b> · are not = <b>aren't</b><br>질문: <b>Am/Are/Is + 주어</b> ...? → Are you ready? / Is it sunny?"),
  "qs": [q("She ____ sad. She is happy.", ["isn't", "aren't"], 0, "she의 부정은 <b>isn't</b>."),
         q("____ they at school?", ["Are", "Is"], 0, "they와 짝은 are, 질문에서는 앞으로 → <b>Are</b> they ...?")]},
 {"tag": "3단계 · 어제의 공원", "title": "과거형 was · were",
  "html": comic("🛝 어제 공원 이야기를 해요", [
      ("🌧️", [(FOX, "It <b class=\"v\">was</b> rainy yesterday.", "l"), (PANDA, "I <b class=\"v\">was</b> at home.", "r")]),
      ("⚽", [(BEAR, "The kids <b class=\"r\">were</b> in the gym.", "l"), (FOX_Q, "They <b class=\"r\">weren't</b> outside!", "r")]),
    ]) + look("현재의 is·are가 어제 이야기에서는 무엇으로 바뀌었을까?",
      "is는 <b>was</b>로, are는 <b>were</b>로 바뀌어요. I도 과거에는 was를 써요.") + rule(
      "과거: <b>I/He/She/It was</b> · <b>You/We/They were</b><br>과거 부정: was not = <b>wasn't</b> · were not = <b>weren't</b>"),
  "qs": [q("My dog ____ sleepy last night.", ["was", "were"], 0, "dog 한 마리의 과거 → <b>was</b>."),
         q("We ____ busy yesterday.", ["was", "were"], 1, "we의 과거 → <b>were</b>.")]},
 {"tag": "4단계 · 박물관 기억", "title": "과거 질문과 짧은 대답",
  "html": comic("🏛️ 어제 박물관은 어땠을까요?", [
      ("🖼️", [(PANDA, "<b class=\"v\">Was</b> the museum fun?", "l"), (FOX, "Yes, it <b class=\"v\">was</b>.", "r")]),
      ("👫", [(BEAR, "<b class=\"r\">Were</b> the children quiet?", "l"), (PANDA_Q, "No, they <b class=\"r\">weren't</b>.", "r")]),
    ]) + look("Was the museum ...?과 Were the children ...?에서 was와 were는 어디에 있을까?",
      "과거 질문에서도 be동사를 <b>주어 앞으로</b> 보내요. 하나면 Was, 여럿이면 Were로 시작해요.", FOX_T) + rule(
      "과거 질문: <b>Was/Were + 주어</b> ...?<br>Was it fun? → Yes, it was. / No, it wasn't.<br>Were they quiet? → Yes, they were. / No, they weren't."),
  "qs": [q("____ Mina sick yesterday?", ["Was", "Were"], 0, "Mina 한 명의 과거 질문 → <b>Was</b>."),
         q("Were the boys tired? — Yes, they ____.", ["was", "were"], 1, "boys를 they로 받아 <b>were</b>.")]},
]

final = [
 # A 현재형 고르기
 q("We ____ in the computer club.", ["am", "is", "are"], 2, "we와 짝은 <b>are</b>.", "4-A1 we are", "present_are"),
 q("She ____ angry at you.", ["am not", "isn't", "aren't"], 1, "she의 현재 부정은 <b>isn't</b>.", "4-A2 she isn't", "present_neg"),
 q("I ____ hungry after basketball practice.", ["am", "is", "are"], 0, "I와 짝은 <b>am</b>.", "4-A3 I am", "present_am"),
 q("Billy and Don ____ at school today.", ["am not", "isn't", "aren't"], 2, "Billy and Don은 두 명 → <b>aren't</b>.", "4-A5 aren't", "present_neg"),
 q("Q: Are those TVs new? A: No, they ____.", ["isn't", "aren't"], 1, "TVs를 they로 받으므로 <b>aren't</b>.", "4-A8 TVs aren't", "present_q"),
 # B 현재형 짝 맞추기
 q("You and Jumi ____", ["are old friends.", "is near the beach.", "aren't dry."], 0, "You and Jumi는 두 명 → <b>are old friends.</b>", "4-B1 old friends", "present_are"),
 q("Our hotel ____", ["isn't very sweet.", "is near the beach.", "are old friends."], 1, "hotel 하나이므로 <b>is near the beach.</b>", "4-B2 hotel is", "present_is"),
 q("That cake ____", ["isn't very sweet.", "aren't dry.", "am not afraid of snakes."], 0, "cake 하나의 부정 → <b>isn't very sweet.</b>", "4-B3 cake isn't", "present_neg"),
 q("Those towels ____", ["is near the beach.", "aren't dry.", "isn't very sweet."], 1, "towels는 여러 장 → <b>aren't dry.</b>", "4-B4 towels aren't", "present_neg"),
 q("I ____", ["are old friends.", "am not afraid of snakes.", "is near the beach."], 1, "I의 부정은 <b>am not</b>.", "4-B5 I am not", "present_am"),
 # C 과거형 고르기
 q("I ____ sick last week.", ["was", "were"], 0, "I의 과거형은 <b>was</b>.", "4-C1 I was", "past_was"),
 q("That milk ____ fresh in the morning.", ["was", "were"], 0, "milk는 하나로 보아 과거형 <b>was</b>.", "4-C2 milk was", "past_was"),
 q("Q: Were your parents at home? A: Yes, they ____.", ["was", "were"], 1, "parents를 they로 받아 <b>were</b>.", "4-C4 parents were", "past_were"),
 q("____ at the hotel?", ["Were they", "They were"], 0, "질문은 Were가 주어 앞에 와서 <b>Were they</b> ...?", "4-C6 were they", "past_q"),
 q("____ funny?", ["Was the movie", "The movie was"], 0, "질문은 Was가 주어 앞에 와서 <b>Was the movie</b> ...?", "4-C7 was movie", "past_q"),
 # D 과거형 문맥에 맞게 쓰기
 q("The TV show ____ very good. It was boring.", ["was", "wasn't"], 1, "지루했으니 좋지 않았어요 → <b>wasn't</b>.", "4-D1 show wasn't", "past_was"),
 q("Mary and I ____ best friends. We were always together.", ["was", "were"], 1, "Mary and I는 두 명이고 늘 함께였어요 → <b>were</b>.", "4-D2 friends were", "past_were"),
 q("We ____ cold. We were hot.", ["were", "weren't"], 1, "더웠으니 춥지 않았어요 → <b>weren't</b>.", "4-D3 weren't cold", "past_were"),
 q("Sam ____ at school last week. He was very sick.", ["was", "wasn't"], 1, "매우 아팠으니 학교에 없었어요 → <b>wasn't</b>.", "4-D5 Sam wasn't", "past_was"),
 q("The weather ____ bad yesterday. It was windy and rainy.", ["was", "wasn't"], 0, "바람이 불고 비가 왔으니 날씨가 나빴어요 → <b>was</b>.", "4-D6 weather was", "past_was"),
]

B = Bank(4)
b = B.add
# 현재 I + am
b("present_am", "I ____ ready for school.", ["am", "is"], 0, "I와 짝은 <b>am</b>.")
b("present_am", "I ____ nine years old.", ["am", "are"], 0, "I와 짝은 <b>am</b>.")
b("present_am", "I ____ in the art club.", ["is", "am"], 1, "I와 짝은 <b>am</b>.")
b("present_am", "I ____ happy today.", ["am", "are"], 0, "I와 짝은 <b>am</b>.")
b("present_am", "I ____ a good swimmer.", ["is", "am"], 1, "I와 짝은 <b>am</b>.")
# 현재 하나 + is
b("present_is", "My cat ____ sleepy.", ["is", "are"], 0, "cat 한 마리 → <b>is</b>.")
b("present_is", "She ____ my cousin.", ["are", "is"], 1, "she와 짝은 <b>is</b>.")
b("present_is", "This book ____ funny.", ["is", "am"], 0, "book 한 권 → <b>is</b>.")
b("present_is", "He ____ in the kitchen.", ["are", "is"], 1, "he와 짝은 <b>is</b>.")
b("present_is", "The bus ____ here.", ["is", "are"], 0, "bus 한 대 → <b>is</b>.")
# 현재 여럿·you + are
b("present_are", "We ____ on the same team.", ["is", "are"], 1, "we와 짝은 <b>are</b>.")
b("present_are", "They ____ at the library.", ["are", "is"], 0, "they와 짝은 <b>are</b>.")
b("present_are", "You ____ very kind.", ["am", "are"], 1, "you와 짝은 <b>are</b>.")
b("present_are", "These shoes ____ new.", ["is", "are"], 1, "shoes는 여러 짝 → <b>are</b>.")
b("present_are", "Tom and Ben ____ brothers.", ["are", "is"], 0, "Tom and Ben은 두 명 → <b>are</b>.")
# 현재 부정
b("present_neg", "I ____ tired. I have lots of energy.", ["am not", "isn't"], 0, "I의 부정은 <b>am not</b>.")
b("present_neg", "The soup ____ hot. It is cold.", ["isn't", "aren't"], 0, "soup은 하나로 보고, 차가우니 <b>isn't</b> hot.")
b("present_neg", "We ____ late. We are early.", ["isn't", "aren't"], 1, "we의 부정은 <b>aren't</b>.")
b("present_neg", "Jake ____ at home. He is at school.", ["isn't", "aren't"], 0, "Jake 한 명의 부정 → <b>isn't</b>.")
b("present_neg", "Those shoes ____ clean. They are dirty.", ["isn't", "aren't"], 1, "shoes는 여러 짝 → <b>aren't</b>.")
b("present_neg", "You ____ alone. I am with you.", ["isn't", "aren't"], 1, "you의 부정은 <b>aren't</b>.")
# 현재 질문과 짧은 대답
b("present_q", "____ she your sister?", ["Is", "Are"], 0, "she와 짝인 is를 앞으로 → <b>Is</b> she ...?")
b("present_q", "____ you ready?", ["Are", "Is"], 0, "you와 짝인 are를 앞으로 → <b>Are</b> you ...?")
b("present_q", "____ the dogs hungry?", ["Is", "Are"], 1, "dogs는 여러 마리 → <b>Are</b> the dogs ...?")
b("present_q", "Are the kids outside? — Yes, they ____.", ["is", "are"], 1, "kids를 they로 받아 <b>are</b>.")
b("present_q", "Is the bus here? — No, it ____.", ["isn't", "aren't"], 0, "bus를 it으로 받아 <b>isn't</b>.")
# 과거 하나 + was
b("past_was", "I ____ at the zoo yesterday.", ["was", "were"], 0, "I의 과거형은 <b>was</b>.")
b("past_was", "Mina ____ busy last night.", ["were", "was"], 1, "Mina 한 명의 과거 → <b>was</b>.")
b("past_was", "The game ____ fun yesterday.", ["was", "were"], 0, "game 하나의 과거 → <b>was</b>.")
b("past_was", "My lunch ____ in my bag.", ["were", "was"], 1, "lunch는 하나로 보고 과거형 <b>was</b>.")
b("past_was", "It ____ cold this morning.", ["was", "were"], 0, "it의 과거형은 <b>was</b>.")
b("past_was", "Dad ____ at work yesterday.", ["were", "was"], 1, "Dad 한 명의 과거 → <b>was</b>.")
# 과거 여럿·you + were
b("past_were", "We ____ tired after the game.", ["was", "were"], 1, "we의 과거형은 <b>were</b>.")
b("past_were", "The girls ____ at the park.", ["were", "was"], 0, "girls는 여러 명 → <b>were</b>.")
b("past_were", "You ____ very quiet yesterday.", ["was", "were"], 1, "you의 과거형은 <b>were</b>.")
b("past_were", "My shoes ____ wet after the rain.", ["were", "was"], 0, "shoes는 여러 짝 → <b>were</b>.")
b("past_were", "Mom and Dad ____ in the garden.", ["was", "were"], 1, "Mom and Dad은 두 명 → <b>were</b>.")
b("past_were", "They ____ happy at the party.", ["were", "was"], 0, "they의 과거형은 <b>were</b>.")
# 과거 질문과 짧은 대답
b("past_q", "____ the movie good?", ["Was", "Were"], 0, "movie 하나의 과거 질문 → <b>Was</b>.")
b("past_q", "____ your friends at school?", ["Was", "Were"], 1, "friends는 여러 명 → <b>Were</b>.")
b("past_q", "____ you tired last night?", ["Were", "Was"], 0, "you의 과거 질문 → <b>Were</b>.")
b("past_q", "Was Amy at the party? — Yes, she ____.", ["were", "was"], 1, "Amy를 she로 받아 <b>was</b>.")
b("past_q", "Were the boys noisy? — No, they ____.", ["wasn't", "weren't"], 1, "boys를 they로 받아 <b>weren't</b>.")
b("past_q", "____ at home yesterday?", ["Were they", "They were"], 0, "질문은 were가 주어 앞에 와서 <b>Were they</b> ...?")

save(sys.argv[1], 4, "Galaxy Grammar 2 · Unit 4",
     "grammer galaxy2.pdf (Google Drive) Unit 4: The Verb Be",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"지금일까, 지난 일일까? 주어가 하나일까, 여럿일까? 질문일까?\"</b>를 살펴보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 현재는 I-am, 하나-is, you·여럿-are · 부정은 am not / isn't / aren't · "
     "과거는 I·하나-was, you·여럿-were · 질문은 be동사를 주어 앞으로")
