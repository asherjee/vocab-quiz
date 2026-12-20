# Galaxy Grammar 2 Unit 6 (Present Continuous) → content/grammar/galaxy2-u06.json
# 책 문제 추출: 원본 두 쪽과 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "affirmative": "지금 하는 일: am/is/are + 동사-ing",
    "negative": "현재진행 부정: am/is/are + not + 동사-ing",
    "question": "현재진행 의문: Am/Is/Are + 주어 + 동사-ing?",
    "shortanswer": "현재진행 짧은 답: Yes, 주어 + be. / No, 주어 + be not.",
    "adding": "대부분의 동사: 그대로 + -ing",
    "drope": "-e로 끝나는 동사: e를 빼고 + -ing",
    "double": "모음+자음으로 끝나는 동사: 마지막 자음을 한 번 더 + -ing",
    "iey": "-ie로 끝나는 동사: ie를 y로 바꾸고 + -ing",
}

steps = [
 {"tag": "1단계 · 공원의 지금", "title": "am · is · are + -ing",
  "html": comic("🌳 핍과 모모가 공원을 둘러봐요", [
      ("🏃", [(FOX, "I <b class=\"v\">am running</b> now!", "l"), (PANDA, "You are fast!", "r")]),
      ("🐕", [(PANDA, "That dog <b class=\"v\">is playing</b>.", "l"), (FOX, "The children <b class=\"v\">are laughing</b>.", "r")]),
    ]) + look("지금 하는 일을 말할 때 동사 앞과 뒤에 무엇이 붙었을까?",
      "앞에는 주어에 맞는 <b>am/is/are</b>, 뒤에는 <b>-ing</b>가 붙었어요.") + rule(
      "지금 하고 있는 일 → <b>am/is/are + 동사-ing</b><br>I <b>am</b> running. · He/She/It <b>is</b> running. · We/You/They <b>are</b> running."),
  "qs": [q("Mina ____ reading now.", ["is", "are"], 0, "Mina는 한 명 → <b>is reading</b>."),
         q("We are ____ lunch now.", ["have", "having"], 1, "am/is/are 뒤에는 동사-ing → <b>having</b>.")]},
 {"tag": "2단계 · 비 오는 날", "title": "하지 않고 있어요",
  "html": comic("🌧️ 비가 와서 소풍이 바뀌었어요", [
      ("☔", [(FOX_Q, "I <b class=\"r\">am not going</b> outside.", "l"), (PANDA, "I'm not going, either.", "r")]),
      ("🏠", [(BEAR, "The children <b class=\"r\">aren't playing</b> outside.", "l"), (FOX, "We are reading inside!", "r")]),
    ]) + look("am/is/are 뒤에 not을 넣으면 뜻이 어떻게 바뀔까?",
      "지금 하고 있다에서 지금 <b>하고 있지 않다</b>로 바뀌어요.", PANDA_T) + rule(
      "부정문 → <b>am/is/are + not + 동사-ing</b><br>is not = <b>isn't</b> · are not = <b>aren't</b> · I am not = <b>I'm not</b>"),
  "qs": [q("He ____ sleeping now.", ["isn't", "doesn't"], 0, "현재진행 부정 → <b>isn't sleeping</b>."),
         q("They are not ____ TV.", ["watch", "watching"], 1, "are not 뒤에는 동사-ing → <b>watching</b>.")]},
 {"tag": "3단계 · 전화 속 질문", "title": "지금 하고 있니?",
  "html": comic("📞 핍이 모모에게 전화해요", [
      ("🎵", [(FOX, "<b class=\"v\">Are you listening</b> to music?", "l"), (PANDA, "Yes, I am.", "r")]),
      ("🎮", [(FOX, "<b class=\"v\">Is Momo playing</b> a game?", "l"), (BEAR, "No, she isn't.", "r")]),
    ]) + look("평서문 You are listening이 질문이 되면 어떤 두 말의 자리가 바뀔까?",
      "<b>You</b>와 <b>are</b>의 자리가 바뀌어 Are you listening? 이 되었어요.") + rule(
      "질문 → <b>Am/Is/Are + 주어 + 동사-ing?</b><br>짧은 답 → Yes, I am. / No, I'm not. · Yes, he is. / No, he isn't. · Yes, they are. / No, they aren't."),
  "qs": [q("____ she making a cake?", ["Is", "Does"], 0, "현재진행 질문은 be동사를 앞으로 → <b>Is</b> she making?"),
         q("A: Are you studying? B: Yes, ____.", ["I am", "you are"], 0, "you로 물어보면 나는 <b>Yes, I am.</b>으로 답해요.")]},
 {"tag": "4단계 · -ing 변신소", "title": "-ing 철자 규칙",
  "html": comic("✍️ 곰 아저씨와 동사를 변신시켜요", [
      ("📝", [(BEAR, "look → <b class=\"v\">looking</b>, make → <b class=\"v\">making</b>", "l"), (FOX, "The e goes away!", "r")]),
      ("🏊", [(BEAR, "swim → <b class=\"r\">swimming</b>, tie → <b class=\"r\">tying</b>", "l"), (PANDA_Q, "Four rules!", "r")]),
    ]) + look("making, swimming, tying은 그냥 ing만 붙이지 않았어요. 무엇이 바뀌었을까?",
      "making은 <b>e를 빼고</b>, swimming은 <b>m을 한 번 더</b>, tying은 <b>ie를 y로</b> 바꿔어요.", FOX_T) + rule(
      "대부분: look → look<b>ing</b><br>-e: make → mak<b>ing</b><br>모음+자음: swim → swi<b>mm</b>ing<br>-ie: tie → t<b>y</b>ing"),
  "qs": [q("run → ____", ["runing", "running"], 1, "마지막 n을 한 번 더 → <b>running</b>."),
         q("lie → ____", ["lying", "lieing"], 0, "ie를 y로 바꾸고 ing → <b>lying</b>.")]},
]

final = [
 # A 알맞은 말 고르기
 q("____ are having lunch now.", ["I", "We"], 1, "are와 맞는 주어는 <b>We</b>예요.", "6-A1 We are", "affirmative"),
 q("The birds are ____.", ["singing", "sing"], 0, "are 뒤에는 동사-ing → <b>singing</b>.", "6-A2 singing", "affirmative"),
 q("You're not ____ your gloves.", ["wear", "wearing"], 1, "are not 뒤에는 동사-ing → <b>wearing</b>.", "6-A5 not wearing", "negative"),
 q("____ coming to our house?", ["Are Tom and Liz", "Tom and Liz are"], 0, "질문은 Are가 주어 앞에 와요 → <b>Are Tom and Liz</b>.", "6-A7 question order", "question"),
 q("____ talking about the new book?", ["Is he", "Does he"], 0, "현재진행 질문 → <b>Is he</b> talking?", "6-A8 Is he", "question"),
 # B 어울리는 문장 짝 맞추기
 q("Sandra is cooking some soup. → ____", ["She isn't washing dishes.", "I'm watching a soccer game.", "Yes, he is. He has a test tomorrow."], 0, "산드라는 요리 중이므로 설거지 중이 아니에요 → <b>She isn't washing dishes.</b>", "6-B1 cooking", "negative"),
 q("I'm not watching a movie. → ____", ["No, I'm not. I'm on the phone.", "I'm watching a soccer game.", "She isn't washing dishes."], 1, "영화가 아니라 축구 경기를 보고 있어요 → <b>I'm watching a soccer game.</b>", "6-B2 soccer game", "affirmative"),
 q("Are you listening to music? → ____", ["No, I'm not. I'm on the phone.", "Yes, you are. Slow down.", "Yes, he is. He has a test tomorrow."], 0, "Are you ~? 부정 답은 <b>No, I'm not.</b>으로 시작해요.", "6-B3 No I'm not", "shortanswer"),
 q("Am I driving fast? → ____", ["Yes, he is. He has a test tomorrow.", "Yes, you are. Slow down.", "No, I'm not. I'm on the phone."], 1, "Am I ~? 라고 물으면 상대방은 <b>Yes, you are.</b>로 답해요.", "6-B4 Yes you are", "shortanswer"),
 q("Is Nick studying? → ____", ["Yes, he is. He has a test tomorrow.", "I'm watching a soccer game.", "Yes, you are. Slow down."], 0, "Nick은 he로 받아서 <b>Yes, he is.</b>", "6-B5 Yes he is", "shortanswer"),
 # C -ing형 쓰기
 q("drink → ____", ["drinkking", "drinking"], 1, "대부분의 동사는 그대로 ing → <b>drinking</b>.", "6-C1 drinking", "adding"),
 q("leave → ____", ["leaveing", "leaving"], 1, "마지막 e를 빼고 ing → <b>leaving</b>.", "6-C2 leaving", "drope"),
 q("sit → ____", ["siting", "sitting"], 1, "마지막 t를 한 번 더 쓰고 ing → <b>sitting</b>.", "6-C5 sitting", "double"),
 q("tie → ____", ["tying", "tieing"], 0, "ie를 y로 바꾸고 ing → <b>tying</b>.", "6-C6 tying", "iey"),
 q("have → ____", ["haveing", "having"], 1, "마지막 e를 빼고 ing → <b>having</b>.", "6-C8 having", "drope"),
 # D 단어 상자를 현재진행형으로 바꾸기
 q("Kim ____ the news on TV.", ["watching", "is watching", "are watching"], 1, "Kim은 한 명이고 watch에 ing를 붙여 → <b>is watching</b>.", "6-D1 is watching", "affirmative"),
 q("The score is 2-0. Our team ____.", ["is wining", "are winning", "is winning"], 2, "team은 하나로 보고 n을 한 번 더 쓰어 → <b>is winning</b>.", "6-D2 is winning", "double"),
 q("She ____ the violin right now.", ["is practicing", "is practiceing", "are practicing"], 0, "She → is, practice의 e를 빼고 ing → <b>is practicing</b>.", "6-D4 is practicing", "drope"),
 q("Your clothes ____ on the floor. Pick them up!", ["are lieing", "is lying", "are lying"], 2, "clothes는 여러 개이고 lie의 ie를 y로 바꿔 → <b>are lying</b>.", "6-D5 are lying", "iey"),
 q("I ____ chocolate cookies for everyone.", ["am baking", "am bakeing", "is baking"], 0, "I → am, bake의 e를 빼고 ing → <b>am baking</b>.", "6-D6 am baking", "drope"),
]

B = Bank(6)
b = B.add
# 긍정문
b("affirmative", "I ____ drawing a cat now.", ["am", "is"], 0, "I와 함께 쓰는 be동사 → <b>am</b> drawing.")
b("affirmative", "The baby ____ sleeping.", ["is", "are"], 0, "baby 한 명 → <b>is</b> sleeping.")
b("affirmative", "My friends ____ playing soccer now.", ["is", "are"], 1, "friends는 여러 명 → <b>are</b> playing.")
b("affirmative", "Dad is ____ dinner right now.", ["cook", "cooking"], 1, "is 뒤에는 동사-ing → <b>cooking</b>.")
b("affirmative", "We ____ waiting for the bus.", ["are", "is"], 0, "We와 함께 쓰는 be동사 → <b>are</b>.")
b("affirmative", "It ____ raining now.", ["am", "is"], 1, "It과 함께 쓰는 be동사 → <b>is</b>.")
# 부정문
b("negative", "I ____ not wearing a hat.", ["am", "do"], 0, "현재진행 부정 → I <b>am not wearing</b>.")
b("negative", "She ____ reading now.", ["isn't", "doesn't"], 0, "현재진행 부정 → <b>isn't reading</b>.")
b("negative", "The boys ____ sleeping.", ["isn't", "aren't"], 1, "boys는 여러 명 → <b>aren't</b> sleeping.")
b("negative", "We're not ____ outside today.", ["play", "playing"], 1, "are not 뒤에는 동사-ing → <b>playing</b>.")
b("negative", "Tom is not ____ to school now.", ["walk", "walking"], 1, "is not 뒤에는 동사-ing → <b>walking</b>.")
# 의문문
b("question", "____ you doing your homework?", ["Are", "Do"], 0, "현재진행 질문 → <b>Are</b> you doing?")
b("question", "____ he swimming now?", ["Is", "Does"], 0, "현재진행 질문 → <b>Is</b> he swimming?")
b("question", "____ they coming with us?", ["Are", "Is"], 0, "they와 함께 쓰는 be동사 → <b>Are</b>.")
b("question", "____ I talking too loudly?", ["Am", "Are"], 0, "I의 질문은 <b>Am I</b> ~?")
b("question", "____ your mom making lunch?", ["Is", "Are"], 0, "your mom은 한 명 → <b>Is</b>.")
b("question", "Are the dogs ____ in the yard?", ["run", "running"], 1, "Are + 주어 뒤에는 동사-ing → <b>running</b>.")
# 짧은 답
b("shortanswer", "A: Is Jane singing? B: Yes, ____.", ["she is", "Jane does"], 0, "Is Jane ~? 긍정 답 → <b>Yes, she is.</b>")
b("shortanswer", "A: Are you reading now? B: No, ____.", ["I'm not", "you aren't"], 0, "Are you ~? 부정 답 → <b>No, I'm not.</b>")
b("shortanswer", "A: Are the children playing? B: Yes, ____.", ["they are", "we are"], 0, "the children은 they로 받아 → <b>Yes, they are.</b>")
b("shortanswer", "A: Is the cat eating? B: No, ____.", ["it isn't", "he doesn't"], 0, "the cat은 it으로 받아 → <b>No, it isn't.</b>")
b("shortanswer", "A: Am I sitting here? B: Yes, ____.", ["I am", "you are"], 1, "Am I ~? 라고 물으면 상대방은 → <b>Yes, you are.</b>")
# 그대로 + ing
b("adding", "read → ____", ["reading", "readding"], 0, "read에 그대로 ing → <b>reading</b>.")
b("adding", "play → ____", ["plaing", "playing"], 1, "play에 그대로 ing → <b>playing</b>.")
b("adding", "cook → ____", ["cooking", "cookking"], 0, "cook에 그대로 ing → <b>cooking</b>.")
b("adding", "talk → ____", ["talkking", "talking"], 1, "talk에 그대로 ing → <b>talking</b>.")
b("adding", "wash → ____", ["washing", "washhing"], 0, "wash에 그대로 ing → <b>washing</b>.")
# e 빼고 + ing
b("drope", "make → ____", ["making", "makeing"], 0, "마지막 e를 빼고 ing → <b>making</b>.")
b("drope", "write → ____", ["writeing", "writing"], 1, "마지막 e를 빼고 ing → <b>writing</b>.")
b("drope", "dance → ____", ["dancing", "danceing"], 0, "마지막 e를 빼고 ing → <b>dancing</b>.")
b("drope", "ride → ____", ["rideing", "riding"], 1, "마지막 e를 빼고 ing → <b>riding</b>.")
b("drope", "smile → ____", ["smiling", "smileing"], 0, "마지막 e를 빼고 ing → <b>smiling</b>.")
b("drope", "come → ____", ["comeing", "coming"], 1, "마지막 e를 빼고 ing → <b>coming</b>.")
# 마지막 자음 한 번 더
b("double", "swim → ____", ["swiming", "swimming"], 1, "마지막 m을 한 번 더 쓰고 ing → <b>swimming</b>.")
b("double", "run → ____", ["running", "runing"], 0, "마지막 n을 한 번 더 쓰고 ing → <b>running</b>.")
b("double", "get → ____", ["geting", "getting"], 1, "마지막 t를 한 번 더 쓰고 ing → <b>getting</b>.")
b("double", "cut → ____", ["cutting", "cuting"], 0, "마지막 t를 한 번 더 쓰고 ing → <b>cutting</b>.")
b("double", "hop → ____", ["hoping", "hopping"], 1, "마지막 p를 한 번 더 쓰고 ing → <b>hopping</b>.")
b("double", "stop → ____", ["stopping", "stoping"], 0, "마지막 p를 한 번 더 쓰고 ing → <b>stopping</b>.")
# ie를 y로
b("iey", "die → ____", ["dieing", "dying"], 1, "ie를 y로 바꾸고 ing → <b>dying</b>.")
b("iey", "lie → ____", ["lying", "lieing"], 0, "ie를 y로 바꾸고 ing → <b>lying</b>.")
b("iey", "tie → ____", ["tieing", "tying"], 1, "ie를 y로 바꾸고 ing → <b>tying</b>.")
b("iey", "The dog is ____ under the table.", ["lieing", "lying"], 1, "lie의 ie를 y로 바꾸고 ing → <b>lying</b>.")
b("iey", "Mom is ____ my shoes.", ["tying", "tieing"], 0, "tie의 ie를 y로 바꾸고 ing → <b>tying</b>.")

save(sys.argv[1], 6, "Galaxy Grammar 2 · Unit 6",
     "grammer galaxy2.pdf (Google Drive) Unit 6: I'm not going outside today.",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"지금 하는 중? 하지 않는 중? 질문? -ing 철자?\"</b> 중 무엇을 묻는지 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 지금 하는 일은 am/is/are + 동사-ing · 부정은 be + not · 질문은 be를 주어 앞으로 · "
     "-ing는 그대로 붙이기 / e 빼기 / 마지막 자음 한 번 더 / ie를 y로 바꾸기")
