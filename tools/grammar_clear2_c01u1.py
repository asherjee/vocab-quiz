# 중학영문법 클리어 2 Chapter 1 Unit 1 (현재시제, 과거시제, 미래시제) → content/grammar/clear2-c01u1.json
# 실전 20 = K3 + A5 + B3 + C3 + M5 + E1 (책 연습문제 19개 + 비교 point 책 예문 1개)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T, BEAR_T

CONCEPTS = {
    "present": "현재시제: 현재 상태 · 반복 습관 (3인칭 단수 -s)",
    "truth": "현재시제: 일반적 사실 · 변함없는 진리",
    "schedule": "현재시제: 확정된 미래 일정 · 시간표",
    "past": "과거시제: 과거의 일 (yesterday, last ~, ~ ago)",
    "history": "과거시제: 역사적 사실 (in + 과거 연도)",
    "will": "미래시제: will + 동사원형 (예측 · 즉흥 결정)",
    "goingto": "미래시제: be going to + 동사원형 (미리 정한 계획 · 예측)",
    "whatdo": "What do you do?(직업) vs. What are you doing?(진행 중인 일)",
}

steps = [
 {"tag": "1단계 · 동아리와 과학 시간", "title": "현재시제 (습관 · 진리 · 확정 일정)",
  "html": comic("📚 방과 후 동아리와 내일 현장학습 이야기를 나눠요", [
      ("🏫", [(FOX, "I <b class=\"v\">usually study</b> at the library after school.", "l"),
              (PANDA, "Me too! And our science club <b class=\"v\">meets</b> every Friday.", "r")]),
      ("🌍", [(BEAR, "Remember for the quiz: the earth <b class=\"v\">moves</b> around the sun.", "l"),
              (FOX, "Right! Water <b class=\"v\">boils</b> at 100℃, too.", "r")]),
      ("🚄", [(PANDA_Q, "Wait! Our train <b class=\"r\">leaves</b> at 9 a.m. tomorrow!", "l"),
              (FOX_T, "Tomorrow인데 왜 will leave 대신 <b class=\"r\">leaves</b>를 쓰지?", "r")]),
    ]) + look("tomorrow(내일)가 있는데도 leaves처럼 현재시제를 쓴 이유는 뭘까?",
      "현재시제는 지금 상태·반복 습관·변함없는 진리뿐 아니라, <b>기차 시간표·개학일처럼 이미 확정된 미래 일정</b>을 말할 때도 써요.", FOX_T) + rule(
      "<b>현재시제</b>: 현재 상태 · 반복 습관(usually, always) · 일반적 사실/진리<br>"
      "주어가 3인칭 단수(he, she, it)면 동사에 <b>-(e)s</b>: The earth <b>moves</b> around the sun.<br>"
      "<b>확정된 미래 일정</b>(시간표·행사): The new semester <b>begins</b> in March. / The plane <b>leaves</b> at 11 a.m."),
  "qs": [q("My brother usually ____ his homework before dinner.", ["does", "do", "will do"], 0, "usually(보통)는 반복 습관이므로 현재시제, 3인칭 단수 → <b>does</b>."),
         q("The train ____ Seoul at 7 a.m. tomorrow.", ["leaves", "left"], 0, "확정된 기차 시간표는 tomorrow가 있어도 현재시제 → <b>leaves</b>.")]},
 {"tag": "2단계 · 지난 주말과 역사 퀴즈", "title": "과거시제 (과거의 일 · 역사적 사실)",
  "html": comic("🏛️ 지난 주말 이야기와 역사 시험 대비를 해요", [
      ("🎬", [(FOX, "I <b class=\"v\">watched</b> a movie <b class=\"r\">last night</b>.", "l"),
              (PANDA, "Nice! I <b class=\"v\">called</b> Minji <b class=\"r\">three days ago</b> and we studied together.", "r")]),
      ("📜", [(BEAR, "History review! The Korean War <b class=\"v\">broke out</b> <b class=\"r\">in 1950</b>.", "l"),
              (PANDA, "Got it! 역사적 사실은 언제나 <b class=\"v\">과거시제</b>죠!", "r")]),
    ]) + look("과거시제 문장들에 자주 따라붙는 시간 표현들은 무엇일까?",
      "<b>yesterday, last ~, ~ ago, in + 과거 연도</b>처럼 과거 시점을 분명히 알려 주는 표현과 함께 써요. 또 <b>역사적 사실</b>은 항상 과거시제로 써요.", PANDA_T) + rule(
      "<b>과거시제</b>: 과거의 일·동작 · <b>역사적 사실</b> → 동사의 <b>과거형</b> 사용<br>"
      "자주 함께 쓰는 표현: <b>yesterday</b>, <b>last</b> night/week/year, ~ <b>ago</b>, <b>in + 과거 연도</b><br>"
      "예: Jake <b>went</b> to the movies last night. / The Korean War <b>broke out</b> in 1950."),
  "qs": [q("I ____ my friend at the library yesterday.", ["meet", "met"], 1, "yesterday(어제)는 과거 표현이므로 meet의 과거형 → <b>met</b>."),
         q("World War II ____ in 1945.", ["ends", "ended"], 1, "in 1945와 함께 역사적 사실을 말하므로 항상 과거시제 → <b>ended</b>.")]},
 {"tag": "3단계 · 주말 계획 세우기", "title": "미래시제 (will vs. be going to)",
  "html": comic("🚲 내일 주말 계획을 이야기해요", [
      ("📅", [(FOX, "Do you have plans for tomorrow?", "l"),
              (PANDA, "Yes. I<b class=\"v\">'m going to ride</b> a bike with Jimin.", "r")]),
      ("💭", [(PANDA, "What about you?", "l"),
              (FOX_T, "No plans yet. I think I <b class=\"r\">will stay</b> home and watch TV.", "r")]),
      ("🌧️", [(BEAR, "Check the weather! It <b class=\"v\">will rain</b> soon.", "l"),
              (PANDA_Q, "Oh no! Then I'm not <b class=\"v\">going to ride</b> my bike tomorrow!", "r")]),
    ]) + look("둘 다 미래를 말하는데, be going to 와 will 은 언제 나눠 쓸까?",
      "<b>be going to + 동사원형</b>은 이미 <b>미리 계획한 일</b>에, <b>will + 동사원형</b>은 말하는 순간 <b>즉흥적으로 결정한 일</b>에 잘 써요. 날씨 같은 미래 예측에는 둘 다 쓸 수 있어요.", BEAR_T) + rule(
      "<b>미래시제</b>: <b>will + 동사원형</b> / <b>be going to + 동사원형</b><br>"
      "· 미리 계획한 일: I<b>'m going to visit</b> my uncle.<br>"
      "· 즉흥적으로 결정한 일: I think I <b>will stay</b> home.<br>"
      "· 미래 예측(둘 다 가능): It <b>will rain</b> soon. = It <b>is going to rain</b> soon."),
  "qs": [q("She is going ____ a science report tonight.", ["write", "to write"], 1, "be going <b>to + 동사원형</b> 형태 → <b>to write</b>."),
         q("It ____ cloudy tomorrow afternoon.", ["will be", "was"], 0, "tomorrow afternoon(내일 오후) 미래 예측 + 형용사 앞 be동사 → <b>will be</b>.")]},
 {"tag": "4단계 · 직업 vs. 지금 하는 일", "title": "What do you do? vs. What are you doing?",
  "html": comic("🩺 진로 탐색 시간에 가족 이야기를 해요", [
      ("💼", [(FOX, "<b class=\"v\">What does</b> your father <b class=\"v\">do</b>?", "l"),
              (PANDA, "He is a dentist. He works at a clinic near our school.", "r")]),
      ("📱", [(FOX, "Then <b class=\"r\">what is</b> your father <b class=\"r\">doing</b> now?", "l"),
              (PANDA, "He is cooking dinner for us right now!", "r")]),
    ]) + look("What does he do? 와 What is he doing? 은 뜻이 어떻게 다를까?",
      "현재시제 <b>What do/does ~ do?</b>는 평소 하는 일, 즉 <b>직업</b>을 물어요. 현재진행형 <b>What be ~ doing?</b>은 <b>지금 이 순간 진행 중인 일</b>을 물어요.", PANDA_T) + rule(
      "<b>What do/does + 주어 + do?</b> = 직업 묻기 (무슨 일을 하니?)<br>"
      "예: What <b>does</b> your father <b>do</b>? — 너희 아버지는 무슨 일을 하시니?<br>"
      "<b>What be + 주어 + doing?</b> = 진행 중인 일 묻기 (지금 뭐 하고 있니?)<br>"
      "예: What <b>is</b> your father <b>doing</b> now? — 너희 아버지는 지금 뭐 하고 계시니?"),
  "qs": [q("(너의 언니는 무슨 일을 하니? — 직업 묻기) ____", ["What does your sister do?", "What is your sister doing?"], 0, "직업을 물을 때는 현재시제 → <b>What does your sister do?</b>"),
         q("(너의 형은 지금 무엇을 하고 있니?) ____", ["What does your brother do?", "What is your brother doing now?"], 1, "지금 진행 중인 일을 물을 때는 현재진행형 → <b>What is your brother doing now?</b>")]},
]

final = [
 # K 개념 우선 확인 (책 섹션 0: 옳은 해석 고르기)
 q("Water boils at 100℃. (알맞은 해석)", ["물은 100도에서 끓는다.", "물은 100도에서 끓을 것이다."], 0,
   "변함없는 과학적 진리는 현재시제로 나타내며 '<b>끓는다</b>'로 해석해요.", "1-1-K1 boils", "truth"),
 q("The bus arrives at 8 o'clock. (알맞은 해석)", ["그 버스는 8시에 도착했다.", "그 버스는 8시에 도착할 것이다."], 1,
   "확정된 시간표·일정은 현재시제로 미래를 나타내므로 '<b>8시에 도착할 것이다</b>'가 맞아요.", "1-1-K2 arrives", "schedule"),
 q("I'm going to meet her. (알맞은 해석)", ["나는 그녀를 만날 것이다.", "나는 그녀를 만나고 있다."], 0,
   "be going to + 동사원형은 미래 계획을 뜻하므로 '<b>만날 것이다</b>'로 해석해요.", "1-1-K3 going to", "goingto"),
 # A 괄호 안에서 알맞은 것 고르기
 q("He usually ____ tennis at 6 p.m.", ["plays", "will play"], 0,
   "usually(보통)처럼 반복되는 습관은 현재시제 + 3인칭 단수 → <b>plays</b>.", "1-1-A1 plays", "present"),
 q("Henry ____ to bed early yesterday.", ["goes", "went"], 1,
   "yesterday(어제)는 과거 표현이므로 go의 과거형 → <b>went</b>.", "1-1-A2 went", "past"),
 q("The sun ____ in the east.", ["rises", "rose"], 0,
   "태양이 동쪽에서 뜬다는 변함없는 진리는 현재시제 → <b>rises</b>.", "1-1-A3 rises", "truth"),
 q("I'm going ____ lunch with Emily.", ["have", "to have"], 1,
   "미래 표현은 be going <b>to + 동사원형</b> → <b>to have</b>.", "1-1-A4 to have", "goingto"),
 q("I ____ a new tablet PC soon.", ["bought", "will buy"], 1,
   "soon(곧)은 미래를 나타내므로 will + 동사원형 → <b>will buy</b>.", "1-1-A5 will buy", "will"),
 # B 우리말과 일치하도록 문장 완성하기
 q("(나는 이틀 전에 그 식당에 자리를 예약했다.) I ____ a table at the restaurant two days ago.",
   ["reserve", "reserved", "will reserve"], 1,
   "two days ago(이틀 전)는 과거 표현이므로 reserve의 과거형 → <b>reserved</b>.", "1-1-B1 reserved", "past"),
 q("(내일 아침에는 화창할 것입니다.) It ____ sunny tomorrow morning.",
   ["will be", "is", "was", "will"], 0,
   "tomorrow morning(내일 아침)은 미래이고 형용사 sunny 앞에 be동사가 필요해요 → <b>will be</b>.", "1-1-B2 will be", "will"),
 q("(그녀는 항상 선글라스를 낀다.) She always ____ sunglasses.",
   ["wear", "wears", "wore"], 1,
   "always(항상)는 반복 습관이므로 현재시제, 3인칭 단수 주어 → <b>wears</b>.", "1-1-B3 wears", "present"),
 # C 우리말과 일치하도록 밑줄 친 부분 바르게 고치기
 q("(Lucy는 런던의 서점에서 일한다.) 바르게 고친 문장은?",
   ["Lucy works at a bookstore in London.",
    "Lucy work at a bookstore in London.",
    "Lucy worked at a bookstore in London.",
    "Lucy will work at a bookstore in London."], 0,
   "현재의 사실·상태이고 주어 Lucy가 3인칭 단수이므로 → <b>Lucy works at a bookstore in London.</b>", "1-1-C1 works", "present"),
 q("(나는 저녁으로 피자를 먹을 것이다.) 바르게 고친 문장은?",
   ["I ate pizza for dinner.",
    "I eat pizza for dinner.",
    "I will eat pizza for dinner.",
    "I will ate pizza for dinner."], 2,
   "미래의 일이므로 will + 동사원형 → <b>I will eat pizza for dinner.</b>", "1-1-C2 will eat", "will"),
 q("(Ted와 그의 친구들은 지난 주말에 놀이공원에 갔다.) 바르게 고친 문장은?",
   ["Ted and his friends go to an amusement park last weekend.",
    "Ted and his friends went to an amusement park last weekend.",
    "Ted and his friends will go to an amusement park last weekend.",
    "Ted and his friends goes to an amusement park last weekend."], 1,
   "last weekend(지난 주말)는 과거 표현이므로 go의 과거형 → <b>Ted and his friends went to an amusement park last weekend.</b>", "1-1-C3 went", "past"),
 # M 30초 완성 map
 q("He now ____ at a bank.", ["works", "worked"], 0,
   "now(지금)와 함께 현재의 상태를 말하므로 현재시제 → <b>works</b>.", "1-1-M1 works", "present"),
 q("There ____ no air on the moon.", ["is", "was"], 0,
   "달에 공기가 없다는 과학적 사실은 항상 현재시제 → <b>is</b>.", "1-1-M2 is", "truth"),
 q("Jack ____ Seoul last year.", ["visits", "visited"], 1,
   "last year(작년)는 과거 표현이므로 동사의 과거형 → <b>visited</b>.", "1-1-M3 visited", "past"),
 q("World War I ____ in 1918.", ["ends", "ended"], 1,
   "in 1918과 함께 역사적 사실을 말하므로 항상 과거시제 → <b>ended</b>.", "1-1-M4 ended", "history"),
 q("It will rain tomorrow. = It is ____ rain tomorrow.", ["going to", "going", "go to"], 0,
   "will + 동사원형은 <b>be going to + 동사원형</b>으로 바꿔 쓸 수 있어요 → <b>going to</b>.", "1-1-M5 going to", "goingto"),
 # E 책 설명 예문 (비교 point: What do you do? vs. What are you doing?)
 q("(너희 아버지는 무슨 일을 하시니? — 직업 묻기) ____",
   ["What does your father do?", "What is your father doing now?", "What did your father do?"], 0,
   "직업을 물을 때는 현재시제로 <b>What does your father do?</b>라고 해요.", "1-1-E1 what do", "whatdo"),
]

B = Bank("1-1")
b = B.add
# present (6)
b("present", "Minho usually ____ to school by subway.", ["goes", "go", "will go"], 0,
  "usually(보통)는 반복 습관이므로 현재시제, 3인칭 단수 주어 → <b>goes</b>.")
b("present", "My sister ____ basketball every Saturday.", ["play", "plays", "playing"], 1,
  "every Saturday(매주 토요일)는 반복 습관, 3인칭 단수 주어 → <b>plays</b>.")
b("present", "I always ____ my teeth after lunch.", ["brushing", "brush", "will brush"], 1,
  "always(항상)는 반복 습관이므로 현재시제 → <b>brush</b>.")
b("present", "Sora ____ in Busan with her family now.", ["lives", "lived", "live"], 0,
  "now(지금)와 함께 현재 상태를 말하며 3인칭 단수 주어 → <b>lives</b>.")
b("present", "He ____ coffee every morning before work.", ["drinking", "drink", "drinks"], 2,
  "every morning(매일 아침)은 반복 습관, 3인칭 단수 주어 → <b>drinks</b>.")
b("present", "They ____ members of the school band now.", ["are", "were", "is"], 0,
  "now(지금) 현재 상태를 말하며 복수 주어 They → <b>are</b>.")
# truth (5)
b("truth", "Water ____ at 0℃.", ["froze", "freezes", "freezing"], 1,
  "물이 0도에서 언다는 과학적 진리는 항상 현재시제 → <b>freezes</b>.")
b("truth", "The sun ____ in the west.", ["sets", "set", "will set"], 0,
  "태양이 서쪽으로 진다는 변함없는 진리는 현재시제 → <b>sets</b>.")
b("truth", "The moon ____ around the earth.", ["moved", "moves", "will move"], 1,
  "달이 지구 주위를 돈다는 과학적 사실은 현재시제 → <b>moves</b>.")
b("truth", "Light ____ faster than sound.", ["travels", "traveled", "travel"], 0,
  "빛이 소리보다 빠르다는 일반적 진리는 현재시제 → <b>travels</b>.")
b("truth", "Ice ____ into water in a warm room.", ["turned", "turns", "turn"], 1,
  "얼음이 따뜻한 방에서 물로 변한다는 일반적 사실은 현재시제 → <b>turns</b>.")
# schedule (5)
b("schedule", "The concert ____ at 7 p.m. tomorrow.", ["starts", "started"], 0,
  "확정된 공연 시간표는 tomorrow가 있어도 현재시제로 나타낼 수 있어요 → <b>starts</b>.")
b("schedule", "The last train ____ at 11:30 every night.", ["left", "leaves"], 1,
  "기차 시간표처럼 확정된 일정은 현재시제 → <b>leaves</b>.")
b("schedule", "Our winter vacation ____ next Friday.", ["begins", "began"], 0,
  "방학 시작일처럼 확정된 일정은 현재시제 → <b>begins</b>.")
b("schedule", "The library ____ at 9 a.m. tomorrow.", ["opened", "opens"], 1,
  "도서관 개관 시간표처럼 확정된 일정은 현재시제 → <b>opens</b>.")
b("schedule", "Flight 205 ____ in Tokyo at 3 p.m. tomorrow.", ["arrived", "arrives"], 1,
  "비행기 도착 시간표처럼 확정된 일정은 현재시제 → <b>arrives</b>.")
# past (6)
b("past", "I ____ my phone on the bus yesterday.", ["lose", "lost", "will lose"], 1,
  "yesterday(어제)는 과거 표현이므로 lose의 과거형 → <b>lost</b>.")
b("past", "We ____ a great museum last Saturday.", ["visit", "visited", "will visit"], 1,
  "last Saturday(지난 토요일)는 과거 표현 → <b>visited</b>.")
b("past", "Jiwon ____ me a text message an hour ago.", ["sends", "will send", "sent"], 2,
  "an hour ago(1시간 전)는 과거 표현이므로 send의 과거형 → <b>sent</b>.")
b("past", "My dad ____ delicious pasta last night.", ["cooked", "cooks", "will cook"], 0,
  "last night(어젯밤)은 과거 표현 → <b>cooked</b>.")
b("past", "They ____ soccer in the park two days ago.", ["play", "will play", "played"], 2,
  "two days ago(이틀 전)는 과거 표현 → <b>played</b>.")
b("past", "She ____ a new backpack yesterday afternoon.", ["buys", "bought", "will buy"], 1,
  "yesterday afternoon(어제 오후)은 과거 표현이므로 buy의 과거형 → <b>bought</b>.")
# history (5)
b("history", "Columbus ____ America in 1492.", ["discovers", "discovered", "will discover"], 1,
  "역사적 사실과 in 1492는 항상 과거시제 → <b>discovered</b>.")
b("history", "The Wright brothers ____ the first airplane in 1903.", ["flew", "fly", "will fly"], 0,
  "역사적 사실과 in 1903은 과거시제, fly의 과거형 → <b>flew</b>.")
b("history", "Thomas Edison ____ the light bulb in 1879.", ["invents", "invented", "will invent"], 1,
  "역사적 사실과 in 1879는 항상 과거시제 → <b>invented</b>.")
b("history", "Neil Armstrong ____ on the moon in 1969.", ["walked", "walks", "will walk"], 0,
  "역사적 사실과 in 1969는 항상 과거시제 → <b>walked</b>.")
b("history", "Seoul ____ the Summer Olympics in 1988.", ["hosts", "will host", "hosted"], 2,
  "1988년의 역사적 사실은 항상 과거시제 → <b>hosted</b>.")
# will (6)
b("will", "It ____ snow heavily tonight.", ["will", "is", "was"], 0,
  "tonight(오늘 밤) 미래 예측 + 동사원형 snow 앞에는 조동사 → <b>will</b>.")
b("will", "I'm cold. I think I ____ a cup of hot tea.", ["had", "will have", "will had"], 1,
  "즉흥적으로 결정할 때 will + 동사원형 → <b>will have</b>.")
b("will", "Don't worry. I ____ you with your math homework.", ["helped", "will help", "will helps"], 1,
  "말하는 순간 도와주기로 결정할 때 will + 동사원형 → <b>will help</b>.")
b("will", "The weather ____ warm next week.", ["will be", "was", "will is"], 0,
  "next week(다음 주) 미래 예측 + 형용사 warm 앞에는 be동사가 필요해요 → <b>will be</b>.")
b("will", "I'm tired. I think I ____ to bed early tonight.", ["went", "will go", "will went"], 1,
  "즉흥적 결정 + tonight → will + 동사원형 <b>will go</b>.")
b("will", "He ____ fourteen years old next month.", ["was", "will be", "will is"], 1,
  "next month(다음 달) 미래 사실, will 뒤에는 동사원형 be → <b>will be</b>.")
# goingto (6)
b("goingto", "We are going ____ our aunt this Sunday.", ["visit", "to visit", "visiting"], 1,
  "미래 계획은 be going <b>to + 동사원형</b> → <b>to visit</b>.")
b("goingto", "She ____ going to join the art club next semester.", ["is", "are", "am"], 0,
  "주어 She에 알맞은 be동사는 <b>is</b> (is going to + 동사원형).")
b("goingto", "They are ____ a soccer game tomorrow.", ["going to watch", "going watch", "go to watch"], 0,
  "미래 계획은 be <b>going to + 동사원형</b> → <b>going to watch</b>.")
b("goingto", "I am going to ____ my room this afternoon.", ["cleaned", "cleans", "clean"], 2,
  "be going to 뒤에는 반드시 동사원형 → <b>clean</b>.")
b("goingto", "Look at the dark sky! It is ____ rain soon.", ["go to", "going to", "going"], 1,
  "곧 일어날 미래 예측은 be <b>going to</b> + 동사원형 → <b>going to</b>.")
b("goingto", "Are you going ____ to Jeju Island during vacation?", ["to travel", "travel", "traveled"], 0,
  "의문문에서도 be + 주어 + going <b>to + 동사원형</b> → <b>to travel</b>.")
# whatdo (5)
b("whatdo", "(너의 어머니는 무슨 일을 하시니? — 직업 묻기) ____",
  ["What does your mother do?", "What is your mother doing?", "What did your mother do?"], 0,
  "직업을 물을 때는 현재시제 <b>What does your mother do?</b>를 써요.")
b("whatdo", "(너는 지금 무엇을 하고 있니?) ____",
  ["What do you do?", "What are you doing now?", "What did you do?"], 1,
  "지금 진행 중인 일을 물을 때는 현재진행형 <b>What are you doing now?</b>를 써요.")
b("whatdo", "A: ____  B: He is a firefighter.",
  ["What does your uncle do?", "What is your uncle doing?"], 0,
  "대답이 직업(firefighter)이므로 직업을 묻는 <b>What does your uncle do?</b>가 맞아요.")
b("whatdo", "A: ____  B: She is listening to music in her room.",
  ["What does Minji do?", "What is Minji doing now?"], 1,
  "대답이 지금 하고 있는 일(listening to music)이므로 <b>What is Minji doing now?</b>가 맞아요.")
b("whatdo", "A: What does your brother do?  B: ____",
  ["He is a doctor at a hospital.", "He is playing soccer right now."], 0,
  "What does ~ do?는 직업을 묻는 질문이므로 <b>He is a doctor at a hospital.</b>이 알맞아요.")

save(sys.argv[1], "1-1", "중학영문법 클리어 2 · Chapter 1 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 1 Unit 1: 현재시제, 과거시제, 미래시제",
     CONCEPTS,
     "이제 책 연습문제를 섞어서 풀어요. 문장 속 <b>시간 표현(usually, yesterday, in 1918, tomorrow 등)</b>과 <b>문맥(진리·확정 일정·계획·직업)</b>을 먼저 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 현재시제(상태·습관·진리·확정된 미래 일정, 3인칭 단수 -s) · 과거시제(yesterday, last ~, ~ ago, in+연도·역사적 사실) · "
     "미래시제(will + 동사원형: 예측·즉흥 결정 / be going to + 동사원형: 미리 정한 계획·예측) · "
     "What do you do?(직업) vs. What are you doing?(진행 중인 일)")
