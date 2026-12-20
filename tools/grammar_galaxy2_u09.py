# Galaxy Grammar 2 Unit 9 (Simple Past I) → content/grammar/galaxy2-u09.json
# 책 문제 추출과 원본 이미지를 대조함. 실전 20 = A5 + B4 + C5 + D6
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "affirmative": "과거 긍정문: 주어 + 동사의 과거형",
    "negative": "과거 부정문: did not(didn't) + 동사원형",
    "question": "과거 의문문: Did + 주어 + 동사원형?",
    "shortanswer": "Did 짧은 대답: Yes, 주어 + did. / No, 주어 + didn't.",
    "time": "과거 시간 표현: yesterday, last night, an hour ago, in 2007",
    "ed": "대부분의 규칙동사: 동사 + -ed",
    "finale": "-e로 끝나는 동사: -d만 붙임",
    "double": "모음 + 자음으로 끝나면 끝 자음을 한 번 더 쓰고 -ed",
    "yied": "자음 + y로 끝나면 y를 i로 바꾸고 -ed",
}

steps = [
 {"tag": "1단계 · 학교 축구", "title": "과거에 한 일",
  "html": comic("⚽ 핀과 모모가 어제 경기를 떠올려요", [
      ("🏟️", [(FOX, "We <b class=\"v\">played</b> soccer yesterday.", "l"), (PANDA, "I <b class=\"v\">scored</b>!", "r")]),
      ("📅", [(FOX, "Our team <b class=\"r\">played</b> well last night.", "l"), (PANDA_Q, "What a great game!", "r")]),
    ]) + look("played와 scored는 왜 -ed로 끝날까?",
      "yesterday, last night처럼 <b>지난 때</b>의 일을 말해서 동사를 과거형으로 썼어요.") + rule(
      "지난 일을 말할 때: <b>주어 + 동사의 과거형</b><br>"
      "과거 시간 표현: <b>yesterday</b>, <b>last night</b>, <b>an hour ago</b>, <b>in 2007</b>"),
  "qs": [q("We ____ at the park yesterday.", ["walked", "walk"], 0, "yesterday는 지난 때 → <b>walked</b>."),
         q("Mina called me ____.", ["last night", "tomorrow"], 0, "called는 과거형이니 과거 표현 <b>last night</b>.")]},
 {"tag": "2단계 · 방 청소", "title": "didn't + 동사원형",
  "html": comic("🧹 핀과 모모가 어제 한 일을 말해요", [
      ("🧸", [(PANDA, "I cleaned my room.", "l"), (FOX_Q, "I <b class=\"r\">didn't clean</b> mine.", "r")]),
      ("🎮", [(FOX, "I <b class=\"v\">didn't play</b> games.", "l"), (BEAR, "Good. Clean your room now!", "r")]),
    ]) + look("didn't 뒤에 cleaned가 아니라 clean을 쓴 이유는?",
      "didn't 안에 이미 <b>과거의 뜻</b>이 들어 있어요. 그래서 뒤의 동사는 원래 모양으로 돌아가요.", FOX_T) + rule(
      "과거 부정문: <b>주어 + did not(didn't) + 동사원형</b><br>"
      "I didn't <b>score</b>. (○) · I didn't scored. (✕)"),
  "qs": [q("She didn't ____ TV last night.", ["watched", "watch"], 1, "didn't 뒤에는 동사원형 <b>watch</b>."),
         q("We ____ visit the zoo yesterday.", ["didn't", "don't"], 0, "yesterday의 부정문 → <b>didn't</b>.")]},
 {"tag": "3단계 · 곰 아저씨의 퀴즈", "title": "Did 질문과 짧은 대답",
  "html": comic("❓ 곰 아저씨가 어제 일을 물어봐요", [
      ("📚", [(BEAR, "<b class=\"v\">Did</b> you <b class=\"r\">study</b> yesterday?", "l"), (PANDA, "Yes, I <b class=\"v\">did</b>.", "r")]),
      ("🏀", [(BEAR, "Did Pip play basketball?", "l"), (FOX_Q, "No, I <b class=\"r\">didn't</b>.", "r")]),
    ]) + look("Did로 물으면 동사와 짧은 대답은 어떻게 바뀐었을까?",
      "Did가 과거를 나타내므로 동사는 <b>원형</b>이에요. 대답은 Yes면 <b>did</b>, No면 <b>didn't</b>로 짧게 해요.", PANDA_T) + rule(
      "질문: <b>Did + 주어 + 동사원형?</b><br>"
      "대답: <b>Yes, 주어 + did.</b> / <b>No, 주어 + didn't.</b>"),
  "qs": [q("Did Ben ____ the door?", ["open", "opened"], 0, "Did 뒤에는 동사원형 <b>open</b>."),
         q("Did they finish? — Yes, they ____.", ["did", "didn't"], 0, "Yes로 대답하면 <b>did</b>.")]},
 {"tag": "4단계 · 과거형 제작소", "title": "규칙동사 -ed 철자",
  "html": comic("✍️ 동사를 과거형으로 바꿠어요", [
      ("walk ➡️ walked", [(FOX, "Most verbs add <b class=\"v\">-ed</b>.", "l"), (PANDA, "love ends in e, so <b class=\"v\">loved</b>!", "r")]),
      ("plan ➡️ planned", [(BEAR_Q, "Double the last letter: <b class=\"r\">planned</b>.", "l"), (FOX, "study becomes <b class=\"r\">studied</b>.", "r")]),
    ]) + look("walk, love, plan, study는 어떻게 다르게 바뀌었을까?",
      "끝 철자를 보고 -ed를 붙이는 방법이 달라져요. <b>e</b>, <b>모음+자음</b>, <b>자음+y</b>를 찾아봐요.") + rule(
      "대부분: walk → walk<b>ed</b><br>-e: love → love<b>d</b><br>"
      "모음 + 자음: plan → plan<b>ned</b><br>자음 + y: study → stud<b>ied</b>"),
  "qs": [q("shop → ____", ["shoped", "shopped"], 1, "모음 o + 자음 p로 끝나서 p를 한 번 더 쓴 <b>shopped</b>."),
         q("carry → ____", ["carried", "carryed"], 0, "자음 + y는 y를 i로 바꾸고 -ed → <b>carried</b>.")]},
]

final = [
 # A 알맞은 단어 고르기
 q("I ____ my vacation last month.", ["enjoy", "enjoyed"], 1, "last month의 일이므로 과거형 <b>enjoyed</b>.", "9-A1 enjoyed", "affirmative"),
 q("The baby ____ at me.", ["smiling", "smiled"], 1, "지난 일을 말하는 문장에는 과거형 <b>smiled</b>.", "9-A2 smiled", "affirmative"),
 q("The rain ____ at 9:00 last night.", ["started", "starts"], 0, "last night은 과거 표현이므로 <b>started</b>.", "9-A3 last night", "time"),
 q("Gail ____ me a question in an email.", ["asked", "did ask"], 0, "일반 과거 긍정문은 동사의 과거형 <b>asked</b>.", "9-A4 asked", "affirmative"),
 q("Jeff ____ change his clothes yesterday.", ["doesn't", "didn't"], 1, "yesterday의 부정문은 <b>didn't</b> + 동사원형.", "9-A5 didn't", "negative"),
 # B Did 질문과 did/didn't 대답
 q("Q: ____ they finish their homework yesterday? A: Yes, they ____.", ["Does; did", "Did; did", "Did; didn't"], 1, "과거 질문은 <b>Did</b>, Yes의 짧은 대답은 <b>did</b>.", "9-B1 Did did", "shortanswer"),
 q("Q: ____ you have any dreams last night? A: No, I ____.", ["Did; didn't", "Do; didn't", "Did; did"], 0, "last night의 질문은 <b>Did</b>, No의 대답은 <b>didn't</b>.", "9-B2 Did didn't", "shortanswer"),
 q("Q: ____ at the park? A: Yes, we ____.", ["Did you exercise; did", "You exercised; did", "Did you exercise; didn't"], 0, "질문은 <b>Did you exercise</b>, Yes의 대답은 <b>did</b>.", "9-B3 exercise did", "question"),
 q("Q: Did Irina ____ the game? A: No, she ____.", ["watched; didn't", "watch; didn't", "watch; did"], 1, "Did 뒤에는 동사원형 <b>watch</b>, No의 대답은 <b>didn't</b>.", "9-B4 watch didn't", "question"),
 # C 동사의 과거형 쓰기
 q("play → ____", ["playd", "played", "playied"], 1, "대부분의 동사는 -ed를 붙여 <b>played</b>.", "9-C1 played", "ed"),
 q("love → ____", ["loveed", "loved", "lovied"], 1, "-e로 끝나면 -d만 붙여 <b>loved</b>.", "9-C2 loved", "finale"),
 q("shop → ____", ["shoped", "shopped", "shopied"], 1, "끝 자음 p를 한 번 더 쓰고 -ed → <b>shopped</b>.", "9-C4 shopped", "double"),
 q("marry → ____", ["marryed", "married", "marryied"], 1, "자음 + y는 y를 i로 바꾸고 -ed → <b>married</b>.", "9-C5 married", "yied"),
 q("dry → ____", ["dryed", "dried", "dryied"], 1, "자음 + y는 y를 i로 바꾸고 -ed → <b>dried</b>.", "9-C8 dried", "yied"),
 # D 올바른 철자 고르기
 q("I ____ my mom.", ["callied", "called"], 1, "call은 그대로 -ed를 붙여 <b>called</b>.", "9-D1 called", "ed"),
 q("He ____ at me.", ["smiled", "smilied"], 0, "smile은 -e로 끝나서 -d만 붙인 <b>smiled</b>.", "9-D2 smiled", "finale"),
 q("They ____ a big box.", ["carryed", "carried"], 1, "자음 + y는 y를 i로 바꾸고 -ed → <b>carried</b>.", "9-D3 carried", "yied"),
 q("The plane ____ on time.", ["arriveed", "arrived"], 1, "arrive는 -e로 끝나서 -d만 붙인 <b>arrived</b>.", "9-D4 arrived", "finale"),
 q("My sister ____ very hard.", ["studied", "studyed"], 0, "자음 + y는 y를 i로 바꾸고 -ed → <b>studied</b>.", "9-D5 studied", "yied"),
 q("We once ____ in the city.", ["liveed", "lived"], 1, "live는 -e로 끝나서 -d만 붙인 <b>lived</b>.", "9-D6 lived", "finale"),
]

B = Bank(9)
b = B.add
# 과거 긍정문
b("affirmative", "We ____ the kitchen yesterday.", ["clean", "cleaned"], 1, "yesterday의 일 → 과거형 <b>cleaned</b>.")
b("affirmative", "Tom ____ the window this morning.", ["opened", "open"], 0, "오늘 아침에 한 일 → <b>opened</b>.")
b("affirmative", "I ____ my aunt last Sunday.", ["visit", "visited"], 1, "last Sunday의 일 → <b>visited</b>.")
b("affirmative", "The movie ____ at 8:00.", ["ended", "end"], 0, "지난 일을 말하므로 과거형 <b>ended</b>.")
b("affirmative", "Mina ____ home after school.", ["walk", "walked"], 1, "방과 후에 한 일 → <b>walked</b>.")
# 과거 부정문
b("negative", "I didn't ____ my bag.", ["pack", "packed"], 0, "didn't 뒤에는 동사원형 <b>pack</b>.")
b("negative", "She ____ call me yesterday.", ["doesn't", "didn't"], 1, "yesterday의 부정문 → <b>didn't</b>.")
b("negative", "We did not ____ the bus.", ["miss", "missed"], 0, "did not 뒤에는 동사원형 <b>miss</b>.")
b("negative", "Ben didn't ____ his room.", ["tidied", "tidy"], 1, "didn't 뒤에는 동사원형 <b>tidy</b>.")
b("negative", "They ____ play outside last night.", ["don't", "didn't"], 1, "last night의 부정문 → <b>didn't</b>.")
# Did 의문문
b("question", "____ you wash the dishes?", ["Do", "Did"], 1, "지난 일을 묻는 말 → <b>Did</b>.")
b("question", "Did Amy ____ the letter?", ["mail", "mailed"], 0, "Did 뒤에는 동사원형 <b>mail</b>.")
b("question", "____ they arrive on time?", ["Did", "Does"], 0, "주어가 they여도 과거 질문은 <b>Did</b>.")
b("question", "Did the baby ____?", ["cry", "cried"], 0, "Did 뒤에는 동사원형 <b>cry</b>.")
b("question", "Did Dad ____ the car yesterday?", ["washed", "wash"], 1, "Did 뒤에는 동사원형 <b>wash</b>.")
# Did 짧은 대답
b("shortanswer", "Did you cook dinner? — Yes, I ____.", ["did", "didn't"], 0, "Yes의 짧은 대답 → <b>did</b>.")
b("shortanswer", "Did Leo call? — No, he ____.", ["did", "didn't"], 1, "No의 짧은 대답 → <b>didn't</b>.")
b("shortanswer", "Did they dance? — Yes, they ____.", ["do", "did"], 1, "Did로 물은 Yes 대답 → <b>did</b>.")
b("shortanswer", "Did Sara smile? — No, she ____.", ["doesn't", "didn't"], 1, "Did로 물은 No 대답 → <b>didn't</b>.")
# 과거 시간 표현
b("time", "We visited Grandpa ____.", ["last Sunday", "next Sunday"], 0, "visited와 어울리는 과거 표현 → <b>last Sunday</b>.")
b("time", "Jina walked to school ____.", ["tomorrow", "yesterday"], 1, "walked와 어울리는 과거 표현 → <b>yesterday</b>.")
b("time", "The class ended ten minutes ____.", ["ago", "next"], 0, "지금보다 10분 전 → ten minutes <b>ago</b>.")
b("time", "My family lived here ____ 2018.", ["in", "on"], 0, "지난 연도는 <b>in</b> 2018.")
# 대부분의 동사 + -ed
b("ed", "jump → ____", ["jumped", "jumpd"], 0, "jump + -ed → <b>jumped</b>.")
b("ed", "help → ____", ["helpied", "helped"], 1, "help + -ed → <b>helped</b>.")
b("ed", "paint → ____", ["painted", "paintd"], 0, "paint + -ed → <b>painted</b>.")
b("ed", "cook → ____", ["cooked", "cookied"], 0, "cook + -ed → <b>cooked</b>.")
b("ed", "start → ____", ["startd", "started"], 1, "start + -ed → <b>started</b>.")
# -e + d
b("finale", "dance → ____", ["danced", "danceed"], 0, "-e로 끝나서 -d만 붙여 <b>danced</b>.")
b("finale", "close → ____", ["closeed", "closed"], 1, "-e로 끝나서 -d만 붙여 <b>closed</b>.")
b("finale", "use → ____", ["used", "useed"], 0, "-e로 끝나서 -d만 붙여 <b>used</b>.")
b("finale", "move → ____", ["moveed", "moved"], 1, "-e로 끝나서 -d만 붙여 <b>moved</b>.")
b("finale", "bake → ____", ["baked", "bakeed"], 0, "-e로 끝나서 -d만 붙여 <b>baked</b>.")
# 끝 자음 두 번 + -ed
b("double", "hop → ____", ["hoped", "hopped"], 1, "끝 자음 p를 한 번 더 쓰고 -ed → <b>hopped</b>.")
b("double", "clap → ____", ["clapped", "claped"], 0, "끝 자음 p를 한 번 더 쓰고 -ed → <b>clapped</b>.")
b("double", "drop → ____", ["droped", "dropped"], 1, "끝 자음 p를 한 번 더 쓰고 -ed → <b>dropped</b>.")
b("double", "nod → ____", ["nodded", "noded"], 0, "끝 자음 d를 한 번 더 쓰고 -ed → <b>nodded</b>.")
b("double", "hug → ____", ["huged", "hugged"], 1, "끝 자음 g를 한 번 더 쓰고 -ed → <b>hugged</b>.")
# 자음 + y → ied
b("yied", "try → ____", ["tried", "tryed"], 0, "자음 + y는 y를 i로 바꾸고 -ed → <b>tried</b>.")
b("yied", "copy → ____", ["copyed", "copied"], 1, "자음 + y는 y를 i로 바꾸고 -ed → <b>copied</b>.")
b("yied", "worry → ____", ["worried", "worryed"], 0, "자음 + y는 y를 i로 바꾸고 -ed → <b>worried</b>.")
b("yied", "hurry → ____", ["hurryed", "hurried"], 1, "자음 + y는 y를 i로 바꾸고 -ed → <b>hurried</b>.")
b("yied", "tidy → ____", ["tidied", "tidyed"], 0, "자음 + y는 y를 i로 바꾸고 -ed → <b>tidied</b>.")
b("yied", "fry → ____", ["fryed", "fried"], 1, "자음 + y는 y를 i로 바꾸고 -ed → <b>fried</b>.")

save(sys.argv[1], 9, "Galaxy Grammar 2 · Unit 9",
     "grammer galaxy2.pdf (Google Drive) Unit 9: Simple Past I",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"지난 일? 안 한 일? Did로 묻기? -ed 철자?\"</b> 중 무엇을 확인하는지 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 과거 긍정문은 동사의 과거형 · 부정문은 didn't + 동사원형 · 질문은 Did + 주어 + 동사원형 · "
     "Yes면 did / No면 didn't · 규칙동사는 끝 철자에 따라 -ed, -d, 자음+-ed, -ied")
