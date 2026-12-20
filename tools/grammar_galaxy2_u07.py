# Galaxy Grammar 2 Unit 7 (Simple Present vs. Present Continuous) → content/grammar/galaxy2-u07.json
# 책 문제 추출: Unit 7 원본·out.json 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "simple": "단순현재 = 습관·일정·사실",
    "continuous": "현재진행 = 지금 하고 있는 일",
    "nonaction": "생각·감정 동사는 보통 -ing 형태로 쓰지 않음",
    "simpleq": "단순현재 질문 = Do/Does + 주어 + 동사원형?",
    "continuousq": "현재진행 질문 = Am/Are/Is + 주어 + 동사-ing?",
    "simpleshort": "Do/Does 질문은 do/does로 짧게 대답",
    "continuousshort": "Am/Are/Is 질문은 am/are/is로 짧게 대답",
}

steps = [
 {"tag": "1단계 · 등굣하는 길", "title": "평소와 지금",
  "html": comic("🏫 핍과 모모가 학교에 가요", [
      ("🚏", [(FOX, "I <b class=\"v\">take</b> the bus every day.", "l"), (PANDA, "I <b class=\"v\">walk</b> to school.", "r")]),
      ("🌧️", [(PANDA_Q, "But it <b class=\"r\">is raining</b> now!", "l"), (FOX_Q, "The bus <b class=\"r\">is coming</b>!", "r")]),
    ]) + look("every day 문장과 now 문장의 동사 모양은 어떻게 다를까?",
      "every day와 함께는 <b>take, walk</b>. 지금 눈앞에서 일어나는 일은 <b>is raining, is coming</b>을 써요.") + rule(
      "습관·일정·사실 → <b>단순현재</b>: I walk every day. / School starts at 9:00.<br>"
      "지금 하고 있는 일 → <b>am/are/is + 동사-ing</b>: I am walking now."),
  "qs": [q("Mina ____ soccer every Saturday.", ["plays", "is playing"], 0, "every Saturday는 습관 → <b>plays</b>."),
         q("Look! The dog ____.", ["runs", "is running"], 1, "Look!은 지금 보라는 뜻 → <b>is running</b>.")]},
 {"tag": "2단계 · 교실 퀴즈", "title": "생각·감정 동사",
  "html": comic("🧠 곰 아저씨가 퀴즈를 내요", [
      ("🐾", [(BEAR, "Do you <b class=\"v\">know</b> this animal?", "l"), (FOX, "Yes! I <b class=\"v\">remember</b> it.", "r")]),
      ("🐼", [(PANDA, "I <b class=\"r\">love</b> pandas!", "l"), (BEAR_Q, "Not 'I am loving pandas'!", "r")]),
    ]) + look("know, remember, love에는 왜 -ing를 붙이지 않았을까?",
      "몸을 움직이는 행동이 아니라 <b>생각이나 감정</b>을 말하는 동사이기 때문이에요.", PANDA_T) + rule(
      "hate, know, like, love, need, remember, understand, want 같은 <b>상태동사</b>는 보통 현재진행형으로 쓰지 않아요.<br>"
      "We are needing a break. ❌ → We <b>need</b> a break. ⭕"),
  "qs": [q("I ____ this song.", ["love", "am loving"], 0, "love는 감정을 나타내는 상태동사 → <b>love</b>."),
         q("She ____ the answer.", ["is knowing", "knows"], 1, "know는 상태동사 → <b>knows</b>.")]},
 {"tag": "3단계 · 쉬는 시간", "title": "Do/Does? Am/Are/Is?",
  "html": comic("⚽ 운동장에서 친구를 만나요", [
      ("📅", [(FOX, "<b class=\"v\">Do</b> you play soccer every day?", "l"), (PANDA, "Yes, I do.", "r")]),
      ("⚽", [(BEAR, "<b class=\"r\">Are</b> you playing soccer now?", "l"), (FOX, "No, I'm not.", "r")]),
    ]) + look("play와 playing 앞에 각각 어떤 말을 써서 질문했을까?",
      "단순현재 play 앞에는 <b>Do</b>, 현재진행 playing 앞에는 <b>Are</b>를 썼어요.") + rule(
      "단순현재 질문: <b>Do/Does + 주어 + 동사원형?</b><br>"
      "현재진행 질문: <b>Am/Are/Is + 주어 + 동사-ing?</b>"),
  "qs": [q("____ he walk to school every day?", ["Does", "Is"], 0, "every day의 단순현재 질문 → <b>Does</b> he walk?"),
         q("____ they eating lunch now?", ["Do", "Are"], 1, "eating이 있는 현재진행 질문 → <b>Are</b> they eating?")]},
 {"tag": "4단계 · 전화 통화", "title": "짧게 대답하기",
  "html": comic("📞 핍과 모모가 통화해요", [
      ("🍳", [(FOX, "<b class=\"v\">Do</b> you cook every day?", "l"), (PANDA, "Yes, I <b class=\"v\">do</b>.", "r")]),
      ("🥣", [(FOX, "<b class=\"r\">Are</b> you cooking now?", "l"), (PANDA, "Yes, I <b class=\"r\">am</b>!", "r")]),
    ]) + look("Do로 물으면 do, Are로 물으면 am으로 대답했어. 어떤 규칙일까?",
      "질문 맨 앞의 말을 보면 되요. <b>Do/Does</b> 질문은 do/does, <b>Am/Are/Is</b> 질문은 am/are/is로 대답해요.", FOX_T) + rule(
      "Does she work? → Yes, she <b>does</b>. / No, she <b>doesn't</b>.<br>"
      "Is she working? → Yes, she <b>is</b>. / No, she <b>isn't</b>."),
  "qs": [q("A: Does Tom swim? B: Yes, he ____.", ["does", "is"], 0, "Does로 물었으므로 <b>does</b>로 대답해요."),
         q("A: Is Tom swimming? B: No, he ____.", ["doesn't", "isn't"], 1, "Is로 물었으므로 <b>isn't</b>로 대답해요.")]},
]

final = [
 # A 올바른 문장 고르기
 q("Which sentence is correct?", ["Dan walks to school every day.", "Dan is walking to school every day."], 0, "every day는 반복되는 습관 → <b>Dan walks to school every day.</b>", "7-A1 walks every day", "simple"),
 q("Which sentence is correct?", ["Get dressed. We go now.", "Get dressed. We’re going now."], 1, "now는 지금 하고 있는 일 → <b>We’re going now.</b>", "7-A2 going now", "continuous"),
 q("Which sentence is correct?", ["Let’s stay inside. It rains.", "Let’s stay inside. It’s raining."], 1, "지금 비가 와서 안에 있자는 뜻 → <b>It’s raining.</b>", "7-A3 raining", "continuous"),
 q("Which sentence is correct?", ["I have art class on Fridays.", "I’m having art class on Fridays."], 0, "on Fridays는 반복되는 일정 → <b>I have art class on Fridays.</b>", "7-A4 art class", "simple"),
 q("Which sentence is correct?", ["He’s healthy. He doesn’t smoke.", "He’s healthy. He isn’t smoking."], 0, "흡연하지 않는 평소의 사실 → <b>He doesn’t smoke.</b>", "7-A5 smoke", "simple"),
 # B 알맞은 동사 고르기
 q("I’m so cold! I ____ a coat.", ["don’t wear", "am not wearing"], 1, "지금 추운 이유를 말해요 → <b>am not wearing</b> a coat.", "7-B1 not wearing", "continuous"),
 q("Dad ____ work at 9:00 every morning.", ["starts", "is starting"], 0, "every morning의 일정 → <b>starts</b>.", "7-B2 starts", "simple"),
 q("June ____ a lot about animals.", ["knows", "is knowing"], 0, "know는 상태동사 → <b>knows</b>.", "7-B3 knows", "nonaction"),
 q("Listen—the baby ____.", ["laughs", "is laughing"], 1, "Listen은 지금 들으라는 뜻 → <b>is laughing</b>.", "7-B4 laughing", "continuous"),
 q("____ the problem?", ["Do you understand", "Are you understanding"], 0, "understand는 상태동사 → <b>Do you understand</b>.", "7-B5 understand", "nonaction"),
 # C 질문 형태 고르기
 q("____ soon?", ["Are we leaving", "Do we leave"], 0, "곧 떠나는 현재진행 질문 → <b>Are we leaving</b> soon?", "7-C1 leaving", "continuousq"),
 q("____ sports?", ["Does Brian like", "Is Brian liking"], 0, "like는 상태동사이며 Does 뒤에는 동사원형 → <b>Does Brian like</b>.", "7-C2 like", "nonaction"),
 q("____ breakfast every morning?", ["Do you eat", "Are you eating"], 0, "every morning의 습관을 물음 → <b>Do you eat</b>.", "7-C3 eat", "simpleq"),
 q("____ your homework right now?", ["Are you doing", "Do you do"], 0, "right now의 현재진행 질문 → <b>Are you doing</b>.", "7-C4 doing", "continuousq"),
 q("____ on vacation every summer?", ["Are they going", "Do they go"], 1, "every summer의 반복되는 습관 → <b>Do they go</b>.", "7-C5 go", "simpleq"),
 # D 짧은 대답 고르기
 q("Does she work in the hospital?", ["Yes, she does.", "Yes, she is."], 0, "Does로 물었으므로 <b>Yes, she does.</b>", "7-D1 she does", "simpleshort"),
 q("Is Sunny working now?", ["Yes, she does.", "Yes, she is."], 1, "Is로 물었으므로 <b>Yes, she is.</b>", "7-D2 she is", "continuousshort"),
 q("Are you exercising?", ["No, I’m not.", "No, I don’t."], 0, "Are로 물었으므로 <b>No, I’m not.</b>", "7-D3 not", "continuousshort"),
 q("Do you exercise?", ["No, I’m not.", "No, I don’t."], 1, "Do로 물었으므로 <b>No, I don’t.</b>", "7-D4 dont", "simpleshort"),
 q("Do you go to bed early?", ["Yes, I do.", "Yes, I am."], 0, "Do로 물었으므로 <b>Yes, I do.</b>", "7-D5 I do", "simpleshort"),
]

B = Bank(7)
b = B.add
# 단순현재: 습관·일정·사실
b("simple", "Leo ____ his bike every Sunday.", ["rides", "is riding"], 0, "every Sunday의 습관 → <b>rides</b>.")
b("simple", "The store ____ at 10:00 every day.", ["opens", "is opening"], 0, "매일 같은 시간의 일정 → <b>opens</b>.")
b("simple", "Birds ____ wings.", ["have", "are having"], 0, "새에게 날개가 있다는 사실 → <b>have</b>.")
b("simple", "My sister ____ milk every morning.", ["drinks", "is drinking"], 0, "every morning의 습관 → <b>drinks</b>.")
b("simple", "Our class ____ at 2:30 on Fridays.", ["ends", "is ending"], 0, "on Fridays의 일정 → <b>ends</b>.")
b("simple", "Fish ____ in water.", ["live", "are living"], 0, "물고기에 대한 사실 → <b>live</b>.")
# 현재진행: 지금
b("continuous", "Be quiet. The baby ____ now.", ["sleeps", "is sleeping"], 1, "now 지금 자고 있음 → <b>is sleeping</b>.")
b("continuous", "Look! Amy ____ a kite.", ["flies", "is flying"], 1, "Look!은 지금 보라는 뜻 → <b>is flying</b>.")
b("continuous", "We ____ dinner right now.", ["eat", "are eating"], 1, "right now 지금 먹고 있음 → <b>are eating</b>.")
b("continuous", "Listen! Dad ____ a song.", ["sings", "is singing"], 1, "Listen!은 지금 들으라는 뜻 → <b>is singing</b>.")
b("continuous", "I ____ my room at the moment.", ["clean", "am cleaning"], 1, "at the moment는 바로 지금 → <b>am cleaning</b>.")
b("continuous", "The children ____ in the yard now.", ["play", "are playing"], 1, "now 지금 놀고 있음 → <b>are playing</b>.")
b("continuous", "Watch out! The ball ____ at you.", ["comes", "is coming"], 1, "Watch out!은 지금 일어나는 일 → <b>is coming</b>.")
# 상태동사
b("nonaction", "I ____ your name.", ["remember", "am remembering"], 0, "remember는 생각 상태 → <b>remember</b>.")
b("nonaction", "Mina ____ a new pencil.", ["needs", "is needing"], 0, "need는 상태동사 → <b>needs</b>.")
b("nonaction", "We ____ this game.", ["like", "are liking"], 0, "like는 감정 상태 → <b>like</b>.")
b("nonaction", "He ____ the math question.", ["understands", "is understanding"], 0, "understand는 상태동사 → <b>understands</b>.")
b("nonaction", "They ____ some water.", ["want", "are wanting"], 0, "want는 상태동사 → <b>want</b>.")
b("nonaction", "Jin ____ scary movies.", ["hates", "is hating"], 0, "hate는 감정 상태 → <b>hates</b>.")
b("nonaction", "I ____ that man.", ["know", "am knowing"], 0, "know는 생각 상태 → <b>know</b>.")
# 단순현재 질문
b("simpleq", "____ you walk to school every day?", ["Do", "Are"], 0, "every day의 단순현재 질문 → <b>Do</b>.")
b("simpleq", "____ Ella play tennis on Saturdays?", ["Does", "Is"], 0, "Ella의 단순현재 질문 → <b>Does</b>.")
b("simpleq", "Does your dad ____ at a bank?", ["works", "work"], 1, "Does 뒤에는 동사원형 → <b>work</b>.")
b("simpleq", "Do the buses ____ at 8:00?", ["leave", "leaving"], 0, "Do 뒤에는 동사원형 → <b>leave</b>.")
b("simpleq", "____ this shop close at 8:00?", ["Does", "Is"], 0, "close를 쓴 단순현재 질문 → <b>Does</b>.")
b("simpleq", "____ your brother like apples?", ["Does", "Is"], 0, "like를 쓴 단순현재 질문 → <b>Does</b>.")
# 현재진행 질문
b("continuousq", "____ you reading now?", ["Do", "Are"], 1, "reading이 있는 현재진행 질문 → <b>Are</b>.")
b("continuousq", "____ Mom cooking dinner?", ["Does", "Is"], 1, "cooking이 있는 현재진행 질문 → <b>Is</b>.")
b("continuousq", "Are the boys ____ outside?", ["playing", "play"], 0, "Are + 동사-ing → <b>playing</b>.")
b("continuousq", "Is the cat ____ on the sofa?", ["sleep", "sleeping"], 1, "Is + 동사-ing → <b>sleeping</b>.")
b("continuousq", "____ I talking too loudly?", ["Am", "Do"], 0, "I의 현재진행 질문 → <b>Am</b> I talking?" )
b("continuousq", "____ they waiting for the bus now?", ["Are", "Do"], 0, "waiting이 있는 현재진행 질문 → <b>Are</b>.")
# 단순현재 짧은 대답
b("simpleshort", "A: Do you read every night? B: Yes, I ____.", ["do", "am"], 0, "Do로 물었으므로 <b>do</b>.")
b("simpleshort", "A: Does Ben swim? B: No, he ____.", ["isn't", "doesn't"], 1, "Does로 물었으므로 <b>doesn't</b>.")
b("simpleshort", "A: Do they live here? B: Yes, they ____.", ["do", "are"], 0, "Do로 물었으므로 <b>do</b>.")
b("simpleshort", "A: Does she like cats? B: Yes, she ____.", ["does", "is"], 0, "Does로 물었으므로 <b>does</b>.")
b("simpleshort", "A: Do we have class today? B: No, we ____.", ["aren't", "don't"], 1, "Do로 물었으므로 <b>don't</b>.")
b("simpleshort", "A: Does the movie start at 7:00? B: Yes, it ____.", ["does", "is"], 0, "Does로 물었으므로 <b>does</b>.")
# 현재진행 짧은 대답
b("continuousshort", "A: Are you studying now? B: Yes, I ____.", ["do", "am"], 1, "Are you로 물었으므로 <b>am</b>.")
b("continuousshort", "A: Is Mia sleeping? B: No, she ____.", ["doesn't", "isn't"], 1, "Is로 물었으므로 <b>isn't</b>.")
b("continuousshort", "A: Are they running? B: Yes, they ____.", ["are", "do"], 0, "Are로 물었으므로 <b>are</b>.")
b("continuousshort", "A: Is Dad driving? B: Yes, he ____.", ["does", "is"], 1, "Is로 물었으므로 <b>is</b>.")
b("continuousshort", "A: Are we leaving now? B: No, we ____.", ["don't", "aren't"], 1, "Are로 물었으므로 <b>aren't</b>.")
b("continuousshort", "A: Is it raining? B: No, it ____.", ["doesn't", "isn't"], 1, "Is로 물었으므로 <b>isn't</b>.")

save(sys.argv[1], 7, "Galaxy Grammar 2 · Unit 7",
     "grammer galaxy2.pdf (Google Drive) Unit 7: Simple Present vs. Present Continuous",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"평소의 일인지, 지금 하는 일인지\"</b> 확인하고, 생각·감정 동사인지 살펴보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 습관·일정·사실은 단순현재 · 지금 하는 일은 am/are/is + 동사-ing · "
     "생각·감정 동사는 보통 -ing 안 쓰기 · Do/Does 질문은 do/does로, Am/Are/Is 질문은 am/are/is로 대답")
