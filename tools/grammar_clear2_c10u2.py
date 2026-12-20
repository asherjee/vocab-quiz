# 중학영문법 클리어 2 Chapter 10 Unit 2 (명령문 + and / or, 짝을 이루는 접속사) → content/grammar/clear2-c10u2.json
# 실전 20 = K2 + A4 + B3 + C4 + M5 + E2 (시험 point 2문항 포함)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "impand": "명령문, and ~ = …해라, 그러면 ~",
    "impor": "명령문, or ~ = …해라, 그러지 않으면 ~",
    "impif": "명령문, and / or ↔ If / Unless 전환",
    "both": "both A and B = A와 B 둘 다 (항상 복수)",
    "either": "either A or B = A나 B 둘 중 하나",
    "neither": "neither A nor B = A도 B도 아닌",
    "notonly": "not only A but (also) B = B as well as A",
    "agree": "상관접속사 주어의 수 일치 (both 복수 / 나머지 B에 일치)",
}

steps = [
 {"tag": "1단계 · 아침 등굣길", "title": "명령문, and / or ~",
  "html": comic("🚌 핍과 모모가 등굣길에 서둘러요", [
      ("🏃", [(FOX, "Hurry up, <b class=\"v\">and</b> we'll catch the bus!", "l"),
              (PANDA_Q, "Run faster, <b class=\"r\">or</b> we'll be late for class!", "r")]),
      ("🏫", [(BEAR, "Study steadily, <b class=\"v\">and</b> you'll do well on the exam.", "l"),
              (PANDA, "<b class=\"v\">If</b> we study steadily, we'll get good grades!", "r")]),
      ("⏰", [(BEAR, "Get up early, <b class=\"r\">or</b> you'll miss the school bus.", "l"),
              (FOX, "That means '<b class=\"r\">Unless</b> you get up early, you'll miss it'!", "r")]),
    ]) + look("명령문 뒤에 and가 붙을 때와 or가 붙을 때, 뜻과 if / unless 전환이 어떻게 다를까?",
      "<b>명령문, and ~</b>는 '…해라, <b>그러면</b> ~'이라서 긍정 조건 <b>If you ~</b>로 바꿀 수 있어요. "
      "반대로 <b>명령문, or ~</b>는 '…해라, <b>그러지 않으면</b> ~'이라서 부정 조건 <b>If you don't ~</b> 또는 <b>Unless you ~</b>로 바꿔요.", FOX_T) + rule(
      "<b>명령문, and ~</b> = …해라, 그러면 ~ (= <b>If</b> you …)<br>"
      "예: Exercise regularly, <b>and</b> you'll be healthier. (= If you exercise regularly, …)<br>"
      "<b>명령문, or ~</b> = …해라, 그러지 않으면 ~ (= <b>If</b> you don't … / <b>Unless</b> you …)<br>"
      "예: Be careful, <b>or</b> you might get hurt. (= Unless you are careful, …)"),
  "qs": [q("Study hard, ____ you'll pass the test.", ["and", "or"], 0,
           "열심히 공부하면 합격할 것이므로 '…해라, 그러면' 뜻의 <b>and</b>를 써요."),
         q("Wear a jacket, ____ you'll catch a cold.", ["and", "or"], 1,
           "재킷을 입지 않으면 감기에 걸릴 것이므로 '그러지 않으면' 뜻의 <b>or</b>를 써요.")]},
 {"tag": "2단계 · 동아리 박람회", "title": "both A and B · either A or B · neither A nor B",
  "html": comic("🎨 핍과 모모가 새 학기 동아리를 골라요", [
      ("🎸", [(FOX, "I like <b class=\"v\">both</b> painting <b class=\"v\">and</b> playing guitar.", "l"),
              (PANDA, "Nice! You can join <b class=\"v\">either</b> the art club <b class=\"v\">or</b> the band club.", "r")]),
      ("⚽", [(BEAR, "How about a sports club? Soccer or basketball?", "l"),
              (PANDA_Q, "Hmm, I'm good at <b class=\"r\">neither</b> soccer <b class=\"r\">nor</b> basketball.", "r")]),
    ]) + look("both, either, neither는 각각 어떤 접속사와 짝을 이루고, A와 B는 어떤 형태로 쓸까?",
      "셋 다 두 대상을 연결하는 <b>상관접속사</b>예요. <b>both ~ and</b>는 '둘 다', <b>either ~ or</b>는 '둘 중 하나', "
      "<b>neither ~ nor</b>는 '둘 다 아닌' 뜻이에요. 이때 A와 B는 문법적으로 <b>같은 형태</b>(명사-명사, 동명사-동명사 등)로 맞춰요.", PANDA_T) + rule(
      "<b>both A and B</b>: A와 B 둘 다 (both cooking and baking)<br>"
      "<b>either A or B</b>: A나 B 둘 중 하나 (either pasta or pizza)<br>"
      "<b>neither A nor B</b>: A도 B도 아닌 (neither bored nor interested)<br>"
      "※ 연결되는 두 대상 A와 B는 문법적으로 같은 형태(병렬 구조)여야 해요."),
  "qs": [q("You can take ____ the subway or the bus to school.", ["both", "either", "neither"], 1,
           "뒤에 <b>or</b>와 짝을 이뤄 '둘 중 하나'를 뜻하는 접속사는 <b>either</b>예요."),
         q("The movie was neither exciting ____ funny.", ["and", "or", "nor"], 2,
           "<b>neither</b>는 <b>nor</b>와 짝을 이뤄 'A도 B도 아닌'을 뜻해요.")]},
 {"tag": "3단계 · 학교 축제 준비", "title": "not only A but (also) B = B as well as A",
  "html": comic("🎤 학교 축제 무대를 함께 준비해요", [
      ("🎶", [(FOX, "Momo is good at <b class=\"v\">not only</b> singing <b class=\"v\">but also</b> dancing!", "l"),
              (BEAR, "Wow, she's good at dancing <b class=\"r\">as well as</b> singing!", "r")]),
      ("🎭", [(PANDA, "Pip helps <b class=\"v\">not only</b> the band <b class=\"v\">but also</b> the drama club.", "l"),
              (FOX_Q, "Look — in <b class=\"r\">as well as</b>, the order of A and B flips!", "r")]),
    ]) + look("not only singing but also dancing을 as well as로 바꿨을 때 무엇이 달라졌을까?",
      "A와 B의 <b>순서가 반대로</b> 바뀌었어요! <b>not only A but (also) B</b>는 <b>B as well as A</b>와 같은 뜻이에요. "
      "또한 also는 생략할 수 있어요.", FOX_T) + rule(
      "<b>not only A but (also) B</b> = A뿐만 아니라 B도<br>"
      "= <b>B as well as A</b> (A와 B 순서가 바뀜에 주의!)<br>"
      "예: She likes <b>not only</b> singing <b>but also</b> dancing.<br>"
      "= She likes dancing <b>as well as</b> singing."),
  "qs": [q("He speaks not only Korean ____ Japanese.", ["but also", "and also", "as well as"], 0,
           "<b>not only A but (also) B</b>가 올바른 짝이에요."),
         q("Minji plays not only the piano but also the violin. → Minji plays the violin ____ the piano.",
           ["as well as", "as soon as", "as well or"], 0,
           "<b>not only A but also B = B as well as A</b>이므로 <b>as well as</b>를 써요.")]},
 {"tag": "4단계 · 시험 전날 복습", "title": "주어로 쓰일 때 동사 수 일치",
  "html": comic("📝 중간고사 전날, 수 일치 핵심을 정리해요", [
      ("🤔", [(FOX_T, "<b class=\"v\">Both</b> Momo <b class=\"v\">and</b> I <b class=\"v\">are</b> ready for the test. Why not 'am'?", "l"),
              (BEAR, "<b>Both A and B</b> means two people together, so it's <b>always plural</b>!", "r")]),
      ("💡", [(PANDA, "Then what about <b class=\"r\">either</b>, <b class=\"r\">neither</b>, and <b class=\"r\">not only</b>?", "l"),
              (BEAR, "Match the verb to <b>B</b>! '<b class=\"r\">Either</b> you <b class=\"r\">or</b> Minho <b class=\"r\">has</b> the notes.'", "r")]),
      ("🎯", [(FOX, "So '<b class=\"r\">Neither</b> Leo <b class=\"r\">nor</b> I <b class=\"r\">am</b> nervous' — B is 'I', so 'am'!", "l"),
              (PANDA, "And in <b class=\"r\">B as well as A</b>, it also matches B — the one in front!", "r")]),
    ]) + look("Both Momo and I 뒤에는 are, Neither Leo nor I 뒤에는 am. 왜 동사가 다를까?",
      "<b>Both A and B</b>는 둘 다를 가리키므로 B가 I나 단수여도 <b>항상 복수 동사</b>를 써요. "
      "반면 <b>either A or B / neither A nor B / not only A but also B</b>는 동사를 <b>B에 일치</b>시켜요. "
      "(B as well as A도 강조 대상인 앞쪽 B에 수 일치!)", PANDA_T) + rule(
      "<b>Both A and B</b> + <b>복수 동사</b> (항상 복수 취급)<br>"
      "예: Both learning and playing <b>are</b> important.<br>"
      "<b>Either A or B / Neither A nor B / Not only A but (also) B</b> + <b>B에 수 일치</b><br>"
      "예: Either you or Harry <b>has</b> to cook dinner. / Not only you but also Tom <b>is</b> wrong.<br>"
      "※ <b>B as well as A</b>도 <b>B</b>(앞쪽)에 수 일치: Tom as well as you <b>is</b> wrong."),
  "qs": [q("Both Mina and I ____ in the same class.", ["am", "are"], 1,
           "<b>Both A and B</b>가 주어면 항상 복수 취급하므로 <b>are</b>를 써요."),
         q("Not only you but also Junho ____ to visit Jeju.", ["want", "wants"], 1,
           "<b>not only A but also B</b>는 B(<b>Junho</b>, 3인칭 단수)에 수 일치 → <b>wants</b>.")]},
]

final = [
 # 0(K) 개념 우선 확인 — 옳은 문장 고르기
 q("(택시를 타, 그러면 늦지 않을 거야.) ____",
   ["Take a taxi, or you won't be late.", "Take a taxi, and you won't be late."], 1,
   "'…해라, 그러면 ~'은 <b>명령문, and ~</b>로 써요. → <b>Take a taxi, and you won't be late.</b>",
   "10-2-K1 and", "impand"),
 q("(나는 여름도 겨울도 좋아하지 않는다.) ____",
   ["I like either summer or winter.", "I like neither summer nor winter."], 1,
   "'A도 B도 아닌'은 <b>neither A nor B</b>예요. → <b>I like neither summer nor winter.</b>",
   "10-2-K2 neither", "neither"),
 # A 괄호 안에서 알맞은 것 고르기
 q("Put on your coat, ____ you'll be cold.", ["and", "or"], 1,
   "코트를 입지 않으면 추울 것이므로 '그러지 않으면' 뜻의 <b>or</b>가 맞아요.",
   "10-2-A1 or", "impor"),
 q("I have been to ____ Spain and France.", ["either", "both"], 1,
   "뒤의 <b>and</b>와 짝을 이뤄 '둘 다'를 뜻하는 접속사는 <b>both</b>(both A and B)예요.",
   "10-2-A2 both", "both"),
 q("Either Jack ____ you have to clean the window.", ["or", "nor"], 0,
   "<b>either</b>는 <b>or</b>와 짝을 이뤄요(either A or B). nor는 neither의 짝이에요.",
   "10-2-A3 either", "either"),
 q("Neither Sally nor her brother ____ baseball.", ["like", "likes"], 1,
   "neither A nor B가 주어면 동사를 B(<b>her brother</b>, 3인칭 단수)에 일치시켜 <b>likes</b>를 써요.",
   "10-2-A4 likes", "agree"),
 # B 두 문장의 의미가 같도록 바꾸기
 q("Jenny is good at not only running but also swimming. → Jenny is good at swimming ____ running.",
   ["as well as", "as well", "as well or", "so well as"], 0,
   "<b>not only A but also B = B as well as A</b>이므로 <b>as well as</b>를 써요.",
   "10-2-B1 as well as", "notonly"),
 q("Go straight, and you'll find the restroom. → ____ straight, you'll find the restroom.",
   ["If you go", "Unless you go", "If you don't go", "If you will go"], 0,
   "'명령문, and ~'는 긍정 조건 <b>If you ~</b>로 바꾸며, 조건절에는 현재시제를 써요. → <b>If you go</b>",
   "10-2-B2 If", "impif"),
 q("Take this medicine, or you won't get better. → ____ this medicine, you won't get better.",
   ["Unless you take", "If you take", "Unless you don't take", "Unless you will take"], 0,
   "'명령문, or ~'는 부정 조건 <b>Unless you ~</b>로 바꿔요(unless 자체에 부정 뜻 포함). → <b>Unless you take</b>",
   "10-2-B3 Unless", "impif"),
 # C 우리말에 맞게 문장 완성하기
 q("(나는 행복하지도 슬프지도 않았다.) ____",
   ["I felt neither happy nor sad.", "I felt neither happy or sad.",
    "I felt either happy nor sad.", "I didn't feel neither happy nor sad."], 0,
   "과거시제 felt에 'A도 B도 아닌'의 <b>neither A nor B</b>를 써요(이중 부정 금지). → <b>I felt neither happy nor sad.</b>",
   "10-2-C1 neither", "neither"),
 q("(언니와 나는 둘 다 뮤지컬 보는 것을 즐긴다.) ____",
   ["Both my sister and I enjoys watching musicals.", "Both my sister and I enjoy watching musicals.",
    "Both my sister or I enjoy watching musicals.", "Either my sister and I enjoy watching musicals."], 1,
   "<b>Both A and B</b>는 항상 복수 동사를 써요. → <b>Both my sister and I enjoy watching musicals.</b>",
   "10-2-C2 both", "both"),
 q("(너는 점심으로 햄버거나 샌드위치 중 하나를 먹을 수 있다.) ____",
   ["You can have either a hamburger nor a sandwich for lunch.",
    "You can have neither a hamburger or a sandwich for lunch.",
    "You can have either a hamburger or a sandwich for lunch.",
    "You can have both a hamburger or a sandwich for lunch."], 2,
   "'둘 중 하나'는 <b>either A or B</b>로 써요. → <b>You can have either a hamburger or a sandwich for lunch.</b>",
   "10-2-C3 either", "either"),
 q("(너뿐만 아니라 Chris도 연극부에 가입하고 싶어 한다.) ____",
   ["Not only you but also Chris want to join the drama club.",
    "Not only you but also Chris wants to join the drama club.",
    "Not only Chris but also you wants to join the drama club.",
    "Not only you and also Chris wants to join the drama club."], 1,
   "<b>Not only A but also B</b>는 B(<b>Chris</b>, 3인칭 단수)에 수 일치 → <b>Not only you but also Chris wants to join the drama club.</b>",
   "10-2-C4 not only", "notonly"),
 # M 30초 완성 map
 q("Go straight, ____ you'll find the bank.", ["and", "or"], 0,
   "똑바로 가면 은행을 찾을 것이므로 '…해라, 그러면' 뜻의 <b>and</b>가 맞아요.",
   "10-2-M1 and", "impand"),
 q("Go to bed early, ____ you'll be tired tomorrow.", ["and", "or"], 1,
   "일찍 자지 않으면 내일 피곤할 것이므로 '그러지 않으면' 뜻의 <b>or</b>가 맞아요.",
   "10-2-M2 or", "impor"),
 q("Both Yuna and I ____ very hungry.", ["am", "are"], 1,
   "<b>Both A and B</b>가 주어면 B가 I여도 항상 복수 동사 <b>are</b>를 써요.",
   "10-2-M3 both are", "both"),
 q("Either you or I ____ wrong.", ["am", "are"], 0,
   "<b>Either A or B</b>가 주어면 동사를 B(<b>I</b>)에 일치시켜 <b>am</b>을 써요.",
   "10-2-M4 either am", "agree"),
 q("I'm good at neither math ____ English.", ["or", "nor"], 1,
   "<b>neither</b>와 짝을 이루는 접속사는 <b>nor</b>예요(neither A nor B).",
   "10-2-M5 nor", "neither"),
 # E 시험 point (책 설명 확인 문제)
 q("Neither Paul nor I ____ good at sports.", ["am", "is"], 0,
   "<b>Neither A nor B</b>가 주어면 동사를 B(<b>I</b>)에 일치시켜 <b>am</b>을 써요.",
   "10-2-E1 neither am", "agree"),
 q("Both Judy and I ____ interested in science.", ["am", "are"], 1,
   "<b>Both A and B</b>가 주어면 항상 복수 취급하므로 <b>are</b>를 써요.",
   "10-2-E2 both are", "agree"),
]

B = Bank("10-2")
b = B.add
# impand (5)
b("impand", "Turn left at the corner, ____ you'll see the library.", ["and", "or"], 0,
  "모퉁이에서 왼쪽으로 돌면 도서관이 보일 것이므로 '그러면' 뜻의 <b>and</b>가 맞아요.")
b("impand", "Follow these steps, ____ you can make delicious pancakes.", ["or", "and"], 1,
  "이 단계를 따르면 맛있는 팬케이크를 만들 수 있으므로 <b>and</b>를 써요.")
b("impand", "Listen carefully to the teacher, ____ you'll understand the lesson.", ["and", "or"], 0,
  "설명을 잘 들으면 수업을 이해할 것이므로 긍정 결과를 잇는 <b>and</b>가 맞아요.")
b("impand", "Practice the song every day, ____ you'll play it well.", ["or", "and"], 1,
  "매일 연습하면 잘 연주할 것이므로 '…해라, 그러면' 뜻의 <b>and</b>를 써요.")
b("impand", "Smile at others, ____ they will smile back at you.", ["and", "or"], 0,
  "다른 사람에게 웃어 주면 함께 웃어 줄 것이므로 <b>and</b>가 알맞아요.")
# impor (5)
b("impor", "Bring an umbrella, ____ you'll get wet in the rain.", ["and", "or"], 1,
  "우산을 챙기지 않으면 비에 젖을 것이므로 '그러지 않으면' 뜻의 <b>or</b>를 써요.")
b("impor", "Write down the password, ____ you might forget it.", ["or", "and"], 0,
  "비밀번호를 적어 두지 않으면 잊어버릴 수 있으므로 <b>or</b>가 맞아요.")
b("impor", "Leave now, ____ we'll miss the last train.", ["and", "or"], 1,
  "지금 출발하지 않으면 막차를 놓칠 것이므로 <b>or</b>를 써요.")
b("impor", "Water the plant regularly, ____ it will die.", ["or", "and"], 0,
  "식물에 물을 주지 않으면 죽을 것이므로 '그러지 않으면'의 <b>or</b>가 알맞아요.")
b("impor", "Speak louder, ____ nobody at the back can hear you.", ["and", "or"], 1,
  "크게 말하지 않으면 뒤에서 못 듣기 때문에 <b>or</b>를 써요.")
# impif (6)
b("impif", "Read this book, and you'll learn a lot. → ____ this book, you'll learn a lot.",
  ["If you read", "Unless you read", "If you don't read"], 0,
  "'명령문, and ~'는 긍정 조건 <b>If you ~</b>로 바꿔요. → <b>If you read</b>")
b("impif", "Save your money, or you won't buy the bike. → ____ your money, you won't buy the bike.",
  ["If you save", "Unless you save", "Unless you don't save"], 1,
  "'명령문, or ~'는 부정 조건 <b>Unless you ~</b>로 바꿔요. → <b>Unless you save</b>")
b("impif", "Start early, or you'll arrive late. → ____ early, you'll arrive late.",
  ["If you start", "If you don't start", "Unless you don't start"], 1,
  "'명령문, or ~'는 <b>If you don't ~</b>로 바꿀 수 있어요. → <b>If you don't start</b>")
b("impif", "If you ask for help, someone will help you. → ____, and someone will help you.",
  ["Ask for help", "Asking for help", "Don't ask for help"], 0,
  "<b>If you ~</b> 조건절은 동사원형으로 시작하는 <b>명령문, and ~</b>로 바꿔요. → <b>Ask for help</b>")
b("impif", "Unless you lock the door, it isn't safe. → Lock the door, ____ it isn't safe.",
  ["and", "or", "so"], 1,
  "<b>Unless you ~</b>(하지 않으면)는 <b>명령문, or ~</b>와 같은 뜻이에요.")
b("impif", "Check your bag, or you'll leave your notebook behind. → ____ your bag, you'll leave your notebook behind.",
  ["If you check", "Unless you check", "Unless you will check"], 1,
  "'명령문, or ~'는 <b>Unless you ~</b>로 바꾸며 조건절에는 will을 쓰지 않아요. → <b>Unless you check</b>")
# both (5)
b("both", "We visited ____ Busan and Gyeongju during the break.", ["both", "either", "neither"], 0,
  "뒤의 <b>and</b>와 짝을 이뤄 '둘 다'를 뜻하는 접속사는 <b>both</b>예요.")
b("both", "The cafe is famous for both its coffee ____ its cakes.", ["or", "and", "nor"], 1,
  "<b>both</b>는 <b>and</b>와 짝을 이뤄요(both A and B).")
b("both", "He enjoys both reading novels and ____ short stories.", ["write", "writing", "to write"], 1,
  "both A and B에서 A(reading)가 동명사이므로 B도 같은 형태인 <b>writing</b>을 써요.")
b("both", "(그 방은 넓기도 하고 밝기도 하다.) The room is ____.",
  ["both large and bright", "both large or bright", "either large and bright"], 0,
  "'A와 B 둘 다'는 <b>both A and B</b>로 써요. → <b>both large and bright</b>")
b("both", "Both math and history ____ my favorite subjects.", ["is", "are"], 1,
  "<b>Both A and B</b>가 주어면 항상 복수 취급하므로 <b>are</b>가 맞아요.")
# either (5)
b("either", "We can meet ____ today or tomorrow.", ["both", "either", "neither"], 1,
  "뒤의 <b>or</b>와 짝을 이뤄 '둘 중 하나'를 뜻하는 접속사는 <b>either</b>예요.")
b("either", "You can pay either by card ____ in cash.", ["and", "or", "nor"], 1,
  "<b>either</b>는 <b>or</b>와 짝을 이뤄요(either A or B).")
b("either", "After dinner, I either watch TV or ____ to music.", ["listen", "listening", "to listen"], 0,
  "either A or B에서 A(watch)가 동사원형이므로 B도 같은 형태인 <b>listen</b>을 써요.")
b("either", "(너는 차나 주스 중 하나를 마실 수 있다.) You can drink ____.",
  ["either tea or juice", "neither tea nor juice", "both tea and juice"], 0,
  "'A나 B 둘 중 하나'는 <b>either A or B</b>예요. → <b>either tea or juice</b>")
b("either", "My umbrella is either in my locker ____ on the bus.", ["nor", "or", "and"], 1,
  "<b>either</b>와 짝을 이루는 접속사는 <b>or</b>예요.")
# neither (6)
b("neither", "The soup was ____ too salty nor too spicy.", ["both", "either", "neither"], 2,
  "뒤의 <b>nor</b>와 짝을 이뤄 '둘 다 아닌'을 뜻하는 접속사는 <b>neither</b>예요.")
b("neither", "She wears neither glasses ____ a watch.", ["or", "nor", "and"], 1,
  "<b>neither</b>는 <b>nor</b>와 짝을 이뤄요(neither A nor B).")
b("neither", "(나는 커피도 녹차도 마시지 않는다.) ____",
  ["I drink neither coffee nor green tea.", "I don't drink neither coffee nor green tea.",
   "I drink neither coffee or green tea."], 0,
  "<b>neither</b>에 이미 부정 뜻이 있어 don't를 중복해 쓰지 않고 <b>nor</b>와 짝을 이뤄요.")
b("neither", "Today is neither windy ____ rainy, so let's ride bikes.", ["and", "or", "nor"], 2,
  "'바람도 불지 않고 비도 오지 않는' → <b>neither A nor B</b>이므로 <b>nor</b>.")
b("neither", "He could neither swim nor ____.", ["skate", "skating", "to skate"], 0,
  "A(swim)가 조동사 뒤 동사원형이므로 B도 같은 형태인 <b>skate</b>를 써요.")
b("neither", "(그 영화는 지루하지도 무섭지도 않았다.) The movie was ____.",
  ["neither boring nor scary", "either boring or scary", "neither boring or scary"], 0,
  "'A도 B도 아닌'은 <b>neither A nor B</b>예요. → <b>neither boring nor scary</b>")
# notonly (6)
b("notonly", "This app is ____ useful but also free.", ["both", "not only", "neither"], 1,
  "뒤의 <b>but also</b>와 짝을 이루는 표현은 <b>not only</b>예요.")
b("notonly", "He is good at not only science ____ art.", ["but also", "and also", "or also"], 0,
  "<b>not only A but (also) B</b>가 올바른 짝이에요.")
b("notonly", "The jacket is not only warm but also ____.", ["light", "lightly", "lightness"], 0,
  "A(warm, 형용사)와 같은 품사로 맞춰 형용사 <b>light</b>를 써요.")
b("notonly", "Mina speaks not only English but also Spanish. → Mina speaks Spanish ____ English.",
  ["as well as", "as well or", "not only"], 0,
  "<b>not only A but also B = B as well as A</b>이므로 <b>as well as</b>를 써요.")
b("notonly", "The park has not only a lake but also a zoo. → The park has a zoo ____ a lake.",
  ["as soon as", "as well as", "as far as"], 1,
  "'A뿐만 아니라 B도'는 <b>B as well as A</b>로 바꿀 수 있어요. → <b>as well as</b>")
b("notonly", "(그녀는 친절할 뿐만 아니라 똑똑하기도 하다.) ____",
  ["She is not only kind but also smart.", "She is not only kind and also smart.",
   "She is not only kind or smart."], 0,
  "'A뿐만 아니라 B도'는 <b>not only A but also B</b>예요.")
# agree (6)
b("agree", "Either you or Jinho ____ to bring the snacks.", ["have", "has"], 1,
  "<b>either A or B</b>가 주어면 동사를 B(<b>Jinho</b>, 3인칭 단수)에 일치시켜 <b>has</b>를 써요.")
b("agree", "Neither my parents nor my sister ____ spicy food.", ["like", "likes"], 1,
  "<b>neither A nor B</b>는 B(<b>my sister</b>, 3인칭 단수)에 수 일치 → <b>likes</b>.")
b("agree", "Neither the teacher nor the students ____ in the room now.", ["is", "are"], 1,
  "<b>neither A nor B</b>는 B(<b>the students</b>, 복수)에 수 일치 → <b>are</b>.")
b("agree", "Not only Mia but also her friends ____ playing badminton.", ["enjoys", "enjoy"], 1,
  "<b>not only A but also B</b>는 B(<b>her friends</b>, 복수)에 수 일치 → <b>enjoy</b>.")
b("agree", "Both Sora and I ____ going to the concert tonight.", ["am", "are"], 1,
  "<b>Both A and B</b>는 B가 I여도 항상 복수 취급하므로 <b>are</b>를 써요.")
b("agree", "Kevin as well as his brothers ____ soccer every Sunday.", ["play", "plays"], 1,
  "<b>B as well as A</b>는 앞쪽의 B(<b>Kevin</b>, 3인칭 단수)에 동사를 일치시켜 <b>plays</b>를 써요.")

save(sys.argv[1], "10-2", "중학영문법 클리어 2 · Chapter 10 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 10 Unit 2: 명령문 + and / or, 짝을 이루는 접속사",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>명령문 뒤가 긍정 결과(and)인지 부정 결과(or)인지</b>, "
     "그리고 <b>상관접속사의 짝과 동사 수 일치(both는 복수, 나머지는 B에 일치)</b>를 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 명령문, and(그러면 = If you ~) / or(그러지 않으면 = If you don't ~ / Unless you ~) · "
     "both A and B(둘 다, 항상 복수) · either A or B(둘 중 하나) · neither A nor B(둘 다 아닌) · "
     "not only A but (also) B = B as well as A · 수 일치: both만 복수, 나머지는 B에 일치")
