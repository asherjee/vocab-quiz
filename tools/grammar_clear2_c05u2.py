# 중학영문법 클리어 2 Chapter 5 Unit 2 (분사구문) → content/grammar/clear2-c05u2.json
# 실전 20 = K2 + A3 + B4 + C3 + M3 + E5 (책 연습문제 15 + 책 설명 예문 5)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "make": "분사구문 만들기 (접속사·주어 생략, 동사원형+-ing)",
    "prog": "진행형 부사절의 분사구문 (be동사 생략, -ing만 남김)",
    "being": "be동사 부사절의 분사구문 (Being + 형용사/명사)",
    "time": "시간의 분사구문 (~할 때 / ~하는 동안 / ~한 후에)",
    "reason": "이유의 분사구문 (~하기 때문에)",
    "simul": "동시 동작의 분사구문 (~하면서)",
    "keepconj": "접속사를 생략하지 않는 분사구문 (After/Before/While + -ing)",
    "toadverb": "분사구문을 부사절(접속사+주어+동사)로 바꾸기",
}

steps = [
 {"tag": "1단계 · 분사구문 만들기", "title": "부사절 → 분사구문 (기본 · 진행형)",
  "html": comic("🏫 학교 발표회 날, 핍과 모모가 이야기를 나눠요", [
      ("🏃", [(FOX, "Because we arrived late, we sat in the back row.", "l"),
              (BEAR, "Shorter! <b class=\"v\">Arriving</b> late, we sat in the back row.", "r")]),
      ("🌈", [(PANDA, "While I was taking a walk, I saw a rainbow in the sky.", "l"),
              (BEAR, "Drop \"was\" too: <b class=\"r\">Taking</b> a walk, I saw a rainbow in the sky.", "r")]),
    ]) + look("Because we arrived late 가 Arriving late 로, While I was taking a walk 가 Taking a walk 로 바뀌었어요. 무엇이 생략되었을까요?",
      "<b>접속사</b>(Because, While)와 주절과 같은 <b>주어</b>(we, I)를 생략하고, 동사를 <b>현재분사(-ing)</b>로 바꿨어요. 진행형(was taking)에서는 <b>be동사(was)까지 생략</b>하고 현재분사만 남겨요.") + rule(
      "<b>분사구문 만드는 3단계</b><br>"
      "① <b>접속사</b> 생략 · ② 부사절과 주절의 주어가 같으면 부사절 <b>주어</b> 생략 · ③ 동사를 <b>현재분사(동사원형+-ing)</b>로 바꾸기<br>"
      "※ 부사절의 동사가 <b>진행형(be + -ing)</b>이면 be동사는 생략하고 현재분사로 시작해요.<br>"
      "When she entered the room, she found a present. → <b>Entering</b> the room, she found a present."),
  "qs": [q("When she opened the door, she saw her friend. → ____ the door, she saw her friend.",
           ["Opening", "Opened", "Open"], 0,
           "접속사 When과 주어 she를 생략하고, opened를 현재분사 <b>Opening</b>으로 바꿔요."),
         q("While I was waiting for the bus, I met Minho. → ____ for the bus, I met Minho.",
           ["Waiting", "Was waiting", "Waited"], 0,
           "진행형 부사절(was waiting)은 be동사 was를 생략하고 현재분사 <b>Waiting</b>으로 시작해요.")]},
 {"tag": "2단계 · 분사구문의 의미", "title": "시간 · 이유 · 동시 동작",
  "html": comic("📚 시험 기간 도서관 앞, 핍과 모모가 대화해요", [
      ("😴", [(FOX_T, "<b class=\"v\">Feeling</b> tired, I took a nap after class.", "l"),
              (PANDA, "<b class=\"v\">Seeing</b> the exam schedule, I got nervous.", "r")]),
      ("😊", [(BEAR, "Cheer up! You two are doing great.", "l"),
              (PANDA, "Thanks! <b class=\"r\">Listening</b> to music, I'll review my notes tonight.", "r")]),
    ]) + look("Feeling tired, Seeing the exam schedule, Listening to music — 모양은 모두 -ing 인데 뜻이 달라요. 각각 어떻게 해석할까요?",
      "문맥에 따라 <b>이유</b>(피곤해서), <b>시간</b>(시험 일정을 봤을 때), <b>동시 동작</b>(음악을 들으면서)으로 해석해요. 주절과의 관계를 보고 뜻을 판단해야 해요.") + rule(
      "<b>분사구문의 3가지 주요 의미</b><br>"
      "① <b>시간</b> (~할 때, ~하는 동안, ~한 후에): <b>Seeing</b> my brother, I waved to him. (= When I saw ...)<br>"
      "② <b>이유</b> (~하기 때문에): <b>Feeling</b> tired, he took a nap. (= Because he felt ...)<br>"
      "③ <b>동시 동작</b> (~하면서): <b>Smiling</b> at me, she walked toward me. (= As she was smiling ...)"),
  "qs": [q("(치통이 있었기 때문에 나는 치과에 갔다.) ____ a toothache, I went to the dentist.",
           ["Having", "Had", "Have"], 0,
           "이유(~ 때문에)를 나타내는 분사구문이므로 현재분사 <b>Having</b>을 써요."),
         q("Listening to music, Mina cleaned her room. 에서 'Listening to music'의 가장 자연스러운 해석은?",
           ["음악을 들으면서", "음악을 듣지 않아서", "음악을 듣기 전에"], 0,
           "방을 청소하는 행동과 동시에 일어나므로 동시 동작 <b>음악을 들으면서</b>가 알맞아요.")]},
 {"tag": "3단계 · 시험 포인트", "title": "Being 분사구문 · 접속사 남기기",
  "html": comic("🎸 동아리 연습 후, 곰 아저씨와 이야기해요", [
      ("⏰", [(FOX_Q, "Since I was busy, I forgot to call you!", "l"),
              (BEAR, "With a \"be\" verb, use <b class=\"v\">Being</b>: <b class=\"v\">Being</b> busy, I forgot to call you.", "r")]),
      ("📝", [(PANDA_T, "What if the order of events isn't clear?", "l"),
              (BEAR, "Keep the conjunction! <b class=\"r\">After</b> finishing practice, we went home.", "r")]),
    ]) + look("Since I was busy 에서는 왜 Being 을 썼고, After finishing practice 에서는 왜 After 를 지우지 않았을까요?",
      "부사절의 동사가 <b>be동사</b>이고 주절과 시제가 같을 때는 <b>Being</b>으로 바꿔요. 또 시간 순서를 분명히 하려고 <b>After / Before</b> 같은 접속사를 생략하지 않고 남기기도 해요.", PANDA_T) + rule(
      "<b>시험 Point ① be동사 부사절</b>: 부사절과 주절의 시제가 같으면 <b>Being</b> + 형용사/명사<br>"
      "Since I was busy, I forgot to call him. → <b>Being</b> busy, I forgot to call him.<br>"
      "<b>시험 Point ② 접속사 살리기</b>: 의미를 명확히 하려고 접속사를 남길 수 있음 (뒤에는 여전히 -ing)<br>"
      "<b>After</b> breaking the window, he ran away. / <b>Before</b> spending money, think carefully."),
  "qs": [q("Since he was sick, he stayed at home. → ____ sick, he stayed at home.",
           ["Being", "Was", "Be"], 0,
           "부사절의 동사가 be동사(was)이고 주절과 시제가 같으므로 <b>Being</b>으로 바꿔요."),
         q("(숙제를 끝낸 후에 나는 게임을 했다.) ____ my homework, I played a game.",
           ["After finishing", "After finished", "After finish"], 0,
           "접속사 After를 남겨도 뒤에는 현재분사(-ing)가 와야 하므로 <b>After finishing</b>이 맞아요.")]},
 {"tag": "4단계 · 부사절로 되돌리기", "title": "분사구문 → 접속사 + 주어 + 동사",
  "html": comic("✈️ 방학 여행 일기를 보며 문장을 풀어요", [
      ("🚗", [(PANDA, "<b class=\"v\">Being</b> rich, he can buy the expensive car.", "l"),
              (FOX_T, "Because <b class=\"r\">he is</b> rich, he can buy the expensive car!", "r")]),
      ("🎹", [(FOX, "<b class=\"v\">Playing</b> the piano, he sang a song.", "l"),
              (BEAR, "Main verb is \"sang\"(과거)! So \"As <b class=\"r\">he was playing</b> the piano, he sang a song.\"", "r")]),
    ]) + look("Being rich 는 he is rich 로, Playing the piano 는 he was playing the piano 로 바뀌었어요. 동사 시제는 어떻게 정했을까요?",
      "분사구문을 부사절로 바꿀 때는 <b>주절의 주어</b>를 그대로 쓰고, <b>주절의 시제</b>(can buy → 현재, sang → 과거)에 맞춰 동사 시제를 결정해요.", FOX_T) + rule(
      "<b>분사구문 → 부사절 되돌리기 3단계</b><br>"
      "① 문맥에 맞는 <b>접속사</b> 쓰기 (when, while, because, as, after 등)<br>"
      "② <b>주절의 주어</b>를 부사절 주어로 쓰기 · ③ <b>주절의 시제</b>에 맞춰 분사를 동사로 바꾸기<br>"
      "Being rich, he <b>can</b> buy it. → Because <b>he is</b> rich, ... (현재)<br>"
      "After washing her hands, she <b>started</b> cooking. → After <b>she washed</b> her hands, ... (과거)"),
  "qs": [q("Feeling cold, she closed the window. → Because ____, she closed the window.",
           ["she felt cold", "she feels cold", "she feeling cold"], 0,
           "주절 주어 she, 주절 시제 과거(closed)에 맞춰 <b>she felt cold</b>로 바꿔요."),
         q("Being tired, I want to go home early. → Since ____, I want to go home early.",
           ["I am tired", "I was tired", "I being tired"], 0,
           "주절 주어 I, 주절 시제 현재(want)에 맞춰 <b>I am tired</b>로 바꿔요.")]},
]

BBOX = ["Before spending money", "After having dinner", "Staying in New York", "Studying hard for the test"]
final = [
 # K 개념 우선 확인 (책 섹션 0)
 q("Having no time, I couldn't help you. 에서 'Having no time'의 알맞은 해석은?",
   ["시간이 없어도", "시간이 없었기 때문에"], 1,
   "도와줄 수 없었던 이유를 나타내므로 <b>시간이 없었기 때문에</b>가 알맞아요.",
   "5-2-K1 having no time", "reason"),
 q("Finishing my homework, I started to watch TV. 에서 'Finishing my homework'의 알맞은 해석은?",
   ["숙제를 끝낸 후에", "숙제를 끝내지 않아도"], 0,
   "TV를 보기 시작한 때를 나타내므로 시간의 의미 <b>숙제를 끝낸 후에</b>가 알맞아요.",
   "5-2-K2 finishing hw", "time"),
 # A 분사구문으로 바꿔 쓰기
 q("While he walked his dog, he met Sumin. → ____ his dog, he met Sumin.",
   ["Walking", "Walked", "Walk"], 0,
   "접속사 While과 주어 he를 생략하고, walked를 현재분사 <b>Walking</b>으로 바꿔요.",
   "5-2-A1 walking dog", "make"),
 q("Because she had a headache, she took some medicine. → ____ a headache, she took some medicine.",
   ["Had", "Having", "Have"], 1,
   "접속사 Because와 주어 she를 생략하고, had를 현재분사 <b>Having</b>으로 바꿔요.",
   "5-2-A2 having headache", "make"),
 q("As they were hungry, they went to a fast-food restaurant. → ____ hungry, they went to a fast-food restaurant.",
   ["Were", "Be", "Being"], 2,
   "부사절의 동사가 be동사(were)이고 주절과 시제가 같으므로 <b>Being</b>을 써요.",
   "5-2-A3 being hungry", "being"),
 # B 알맞은 분사구문 고르기
 q("(뉴욕에 머무는 동안 우리는 많은 곳을 방문했다.) ____, we visited a lot of places.",
   BBOX, 2,
   "많은 곳을 방문했다는 내용과 자연스럽게 이어지는 것은 <b>Staying in New York</b>(뉴욕에 머무는 동안)이에요.",
   "5-2-B1 New York", "time"),
 q("____, she got a good grade.",
   BBOX, 3,
   "좋은 성적을 받은 이유를 나타내는 <b>Studying hard for the test</b>(시험공부를 열심히 해서)가 알맞아요.",
   "5-2-B2 studying hard", "reason"),
 q("____, I washed the dishes.",
   BBOX, 1,
   "설거지를 한 시점을 나타내는 <b>After having dinner</b>(저녁을 먹은 후에)가 알맞아요.",
   "5-2-B3 after dinner", "keepconj"),
 q("____, you should think carefully.",
   BBOX, 0,
   "신중하게 생각해야 하는 때를 나타내는 <b>Before spending money</b>(돈을 쓰기 전에)가 알맞아요.",
   "5-2-B4 before spending", "keepconj"),
 # C 부사절로 바꿔 쓰기
 q("After washing her hands, she started cooking. → After ____, she started cooking.",
   ["she washed her hands", "she washes her hands", "she washing her hands", "washed her hands"], 0,
   "주절 주어 she와 과거 시제(started)에 맞춰 <b>she washed her hands</b>로 바꿔요.",
   "5-2-C1 after clause", "toadverb"),
 q("Being rich, he can buy the expensive car. → Because ____, he can buy the expensive car.",
   ["he was rich", "he is rich", "he being rich", "is rich"], 1,
   "주절 주어 he와 현재 시제(can buy)에 맞춰 Being을 <b>he is rich</b>로 바꿔요.",
   "5-2-C2 because clause", "toadverb"),
 q("Playing the piano, he sang a song. → As ____, he sang a song.",
   ["he is playing the piano", "he plays the piano", "he was playing the piano", "he playing the piano"], 2,
   "주절 주어 he와 과거 시제(sang), 동시 진행 동작에 맞춰 <b>he was playing the piano</b>로 바꿔요.",
   "5-2-C3 as clause", "toadverb"),
 # M 30초 완성 map
 q("(쥐를 보았을 때 그녀는 비명을 질렀다.) When she saw a rat, she screamed. → ____, she screamed.",
   ["Seeing a rat", "Saw a rat", "Seen a rat", "To see a rat"], 0,
   "접속사 When과 주어 she를 생략하고, saw를 현재분사 <b>Seeing a rat</b>으로 바꿔요.",
   "5-2-M1 seeing rat", "make"),
 q("(그 소식을 ____ 그녀는 울기 시작했다.) Hearing the news, she began to cry.",
   ["듣고", "들었지만", "듣기 전에"], 0,
   "소식을 들은 때(시간)를 나타내므로 <b>듣고</b>(들었을 때)가 알맞아요.",
   "5-2-M2 hearing news", "time"),
 q("(늦게 ____ 나는 버스를 놓쳤다.) Waking up late, I missed the bus.",
   ["일어나도", "일어났기 때문에", "일어나기 전에"], 1,
   "버스를 놓친 이유를 나타내므로 <b>일어났기 때문에</b>가 알맞아요.",
   "5-2-M3 waking late", "reason"),
 # E 책 본문 설명 예문
 q("(산책을 하다가, 나는 하늘의 무지개를 보았다.) While I was taking a walk, I saw a rainbow in the sky. 를 분사구문으로 바르게 바꾼 것은?",
   ["Taking a walk, I saw a rainbow in the sky.",
    "Was taking a walk, I saw a rainbow in the sky.",
    "Took a walk, I saw a rainbow in the sky.",
    "Being take a walk, I saw a rainbow in the sky."], 0,
   "진행형 부사절(was taking)은 be동사 was를 생략하고 <b>Taking a walk, I saw a rainbow in the sky.</b>로 써요.",
   "5-2-E1 taking walk", "prog"),
 q("Smiling at me, she walked toward me. 에서 'Smiling at me'의 알맞은 해석은?",
   ["나에게 미소 지으면서", "나에게 미소 짓지 않아서", "나에게 미소 짓기 전에"], 0,
   "걸어오는 동작과 함께 일어나므로 동시 동작 <b>나에게 미소 지으면서</b>가 알맞아요.",
   "5-2-E2 smiling", "simul"),
 q("Since I was busy, I forgot to call him. 을 분사구문으로 바르게 바꾼 것은?",
   ["Was busy, I forgot to call him.",
    "Be busy, I forgot to call him.",
    "Being busy, I forgot to call him.",
    "Busy being, I forgot to call him."], 2,
   "부사절 동사가 be동사(was)이고 주절과 시제가 같으므로 <b>Being busy, I forgot to call him.</b>이 맞아요.",
   "5-2-E3 being busy", "being"),
 q("(창문을 깬 후 그는 달아났다.) After he broke the window, he ran away. → ____ the window, he ran away.",
   ["After breaking", "After broke", "After broken", "After break"], 0,
   "접속사 After를 남겨도 동사는 현재분사로 써야 하므로 <b>After breaking</b>이 맞아요.",
   "5-2-E4 after breaking", "keepconj"),
 q("(늦게 도착했기 때문에 우리는 뒷줄에 앉았다.) Because we arrived late, we sat in the back row. 를 분사구문으로 바르게 바꾼 것은?",
   ["Arrived late, we sat in the back row.",
    "Arriving late, we sat in the back row.",
    "Arrive late, we sat in the back row.",
    "We arriving late, we sat in the back row."], 1,
   "접속사와 주절과 같은 주어 we를 생략하고 arrived를 현재분사로 바꿔 <b>Arriving late, we sat in the back row.</b>로 써요.",
   "5-2-E5 arriving late", "make"),
]

B = Bank("5-2")
b = B.add
# make (6)
b("make", "When he arrived at the station, he called his mom. → ____ at the station, he called his mom.",
  ["Arriving", "Arrived", "Arrive"], 0,
  "접속사 When과 주어 he를 생략하고 arrived를 현재분사 <b>Arriving</b>으로 바꿔요.")
b("make", "Because she lost her umbrella, she got wet in the rain. → ____ her umbrella, she got wet in the rain.",
  ["Lost", "Losing", "Lose"], 1,
  "접속사 Because와 주어 she를 생략하고 lost를 현재분사 <b>Losing</b>으로 바꿔요.")
b("make", "When I opened the email, I jumped for joy. → ____ the email, I jumped for joy.",
  ["Opening", "Opened", "Open"], 0,
  "접속사 When과 주어 I를 생략하고 opened를 현재분사 <b>Opening</b>으로 바꿔요.")
b("make", "Because they knew the shortcut, they got to school on time. → ____ the shortcut, they got to school on time.",
  ["Knew", "Know", "Knowing"], 2,
  "접속사 Because와 주어 they를 생략하고 knew를 현재분사 <b>Knowing</b>으로 바꿔요.")
b("make", "When Minji turned the corner, she saw her teacher. → ____ the corner, she saw her teacher.",
  ["Turning", "Turned", "Turn"], 0,
  "접속사 When과 주어 Minji를 생략하고 turned를 현재분사 <b>Turning</b>으로 바꿔요.")
b("make", "Because he needed some rest, he sat on the bench. → ____ some rest, he sat on the bench.",
  ["Needed", "Needing", "Need"], 1,
  "접속사 Because와 주어 he를 생략하고 needed를 현재분사 <b>Needing</b>으로 바꿔요.")
# prog (5)
b("prog", "While she was reading a book, she fell asleep. → ____ a book, she fell asleep.",
  ["Reading", "Was reading", "Read"], 0,
  "진행형 부사절(was reading)은 be동사를 생략하고 현재분사 <b>Reading</b>으로 시작해요.")
b("prog", "While they were walking home, they talked about the movie. → ____ home, they talked about the movie.",
  ["Were walking", "Walking", "Walked"], 1,
  "진행형 부사절(were walking)은 be동사 were를 생략하고 현재분사 <b>Walking</b>만 남겨요.")
b("prog", "While he was cooking pasta, he burned his hand. → ____ pasta, he burned his hand.",
  ["Cooked", "Was cooking", "Cooking"], 2,
  "진행형 부사절(was cooking)은 be동사를 생략하고 현재분사 <b>Cooking</b>으로 바꿔요.")
b("prog", "While I was riding my bike, I saw a deer in the park. → ____ my bike, I saw a deer in the park.",
  ["Riding", "Was riding", "Rode"], 0,
  "진행형 부사절(was riding)은 be동사를 생략하고 현재분사 <b>Riding</b>으로 시작해요.")
b("prog", "While we were watching the soccer match, we cheered loudly. → ____ the soccer match, we cheered loudly.",
  ["Watched", "Watching", "Were watching"], 1,
  "진행형 부사절(were watching)은 be동사 were를 생략하고 <b>Watching</b>으로 시작해요.")
# being (6)
b("being", "Because she was nervous, she couldn't speak well. → ____ nervous, she couldn't speak well.",
  ["Being", "Was", "Be"], 0,
  "부사절의 동사가 be동사(was)이고 주절과 시제가 같으므로 <b>Being</b>을 써요.")
b("being", "Since he is tall, he can reach the top shelf easily. → ____ tall, he can reach the top shelf easily.",
  ["Is", "Being", "Be"], 1,
  "부사절의 동사가 be동사(is)이고 주절과 시제가 같으므로 <b>Being</b>으로 바꿔요.")
b("being", "As I was sleepy, I went to bed early last night. → ____ sleepy, I went to bed early last night.",
  ["Was", "Been", "Being"], 2,
  "부사절의 동사가 be동사(was)이고 주절과 시제가 같으므로 <b>Being</b>을 써요.")
b("being", "Because they were late for class, they ran down the hall. → ____ late for class, they ran down the hall.",
  ["Being", "Were", "Be"], 0,
  "부사절의 동사가 be동사(were)이고 주절과 시제가 같으므로 <b>Being</b>으로 바꿔요.")
b("being", "Since she is kind to everyone, she has many friends. → ____ kind to everyone, she has many friends.",
  ["Is", "Being", "Been"], 1,
  "부사절의 동사가 be동사(is)이고 주절과 시제가 같으므로 <b>Being</b>을 써요.")
b("being", "As he was thirsty, he drank two glasses of water. → ____ thirsty, he drank two glasses of water.",
  ["Was", "Be", "Being"], 2,
  "부사절의 동사가 be동사(was)이고 주절과 시제가 같으므로 <b>Being</b>으로 바꿔요.")
# time (5)
b("time", "Crossing the street, you should look both ways. 에서 'Crossing the street'의 알맞은 해석은?",
  ["길을 건널 때", "길을 건너지 않아도", "길을 건너서 기쁘기 때문에"], 0,
  "양쪽을 살펴야 하는 때를 나타내므로 시간의 의미 <b>길을 건널 때</b>가 알맞아요.")
b("time", "Arriving in Jeju, we took pictures at the airport. 에서 'Arriving in Jeju'의 알맞은 해석은?",
  ["제주에 도착하지 않아도", "제주에 도착했을 때", "제주에 도착하기 전에"], 1,
  "공항에서 사진을 찍은 때를 나타내므로 <b>제주에 도착했을 때</b>가 알맞아요.")
b("time", "Living in London, Jisu visited many museums. 에서 'Living in London'의 알맞은 해석은?",
  ["런던에 살지 않아서", "런던에 살기 전에", "런던에 사는 동안"], 2,
  "박물관을 많이 방문한 기간을 나타내므로 시간의 의미 <b>런던에 사는 동안</b>이 알맞아요.")
b("time", "Leaving the classroom, he turned off the lights. 에서 'Leaving the classroom'의 알맞은 해석은?",
  ["교실을 나올 때", "교실을 나오지 않았기 때문에", "교실에 들어갔지만"], 0,
  "불을 끈 시점을 나타내므로 시간의 의미 <b>교실을 나올 때</b>가 알맞아요.")
b("time", "Opening the window, Mom let in some fresh air. 에서 'Opening the window'의 알맞은 해석은?",
  ["창문을 열지 않아도", "창문을 열고서", "창문을 열기 전에"], 1,
  "창문을 연 뒤 신선한 공기를 들였으므로 시간 순서 <b>창문을 열고서</b>가 알맞아요.")
# reason (6)
b("reason", "Having a bad cold, Sora stayed in bed all day. 에서 'Having a bad cold'의 알맞은 해석은?",
  ["심한 감기에 걸렸기 때문에", "심한 감기에 걸리기 전에", "심한 감기에 걸려도"], 0,
  "하루 종일 침대에 누워 있었던 이유를 말하므로 <b>심한 감기에 걸렸기 때문에</b>가 알맞아요.")
b("reason", "Forgetting his wallet, Junho couldn't buy lunch. 에서 'Forgetting his wallet'의 알맞은 해석은?",
  ["지갑을 챙겼지만", "지갑을 깜빡했기 때문에", "지갑을 찾기 전에"], 1,
  "점심을 살 수 없었던 이유를 나타내므로 <b>지갑을 깜빡했기 때문에</b>가 알맞아요.")
b("reason", "Living near the subway station, she gets to work fast. 에서 'Living near the subway station'의 알맞은 해석은?",
  ["지하철역 근처에 살기 전에", "지하철역 근처에 살지만", "지하철역 근처에 살기 때문에"], 2,
  "직장에 빨리 도착하는 이유를 나타내므로 <b>지하철역 근처에 살기 때문에</b>가 알맞아요.")
b("reason", "Knowing the answer, Taeho raised his hand. 에서 'Knowing the answer'의 알맞은 해석은?",
  ["답을 알았기 때문에", "답을 모르기 때문에", "답을 알기 전에"], 0,
  "손을 든 이유를 나타내므로 <b>답을 알았기 때문에</b>가 알맞아요.")
b("reason", "Being very heavy, the box was hard to carry. 에서 'Being very heavy'의 알맞은 해석은?",
  ["매우 무겁기 전에", "매우 무거웠기 때문에", "매우 가벼웠기 때문에"], 1,
  "상자를 나르기 힘들었던 이유를 말하므로 <b>매우 무거웠기 때문에</b>가 알맞아요.")
b("reason", "(숙제가 많아서 나는 영화 보러 갈 수 없었다.) ____ a lot of homework, I couldn't go to the movies.",
  ["Had", "Have", "Having"], 2,
  "이유(~ 때문에)를 나타내는 분사구문이므로 현재분사 <b>Having</b>이 맞아요.")
# simul (5)
b("simul", "Singing a song, he walked along the river. 에서 'Singing a song'의 알맞은 해석은?",
  ["노래를 부르면서", "노래를 부르기 전에", "노래를 부르지 않아서"], 0,
  "강가를 걷는 동작과 동시에 일어나므로 <b>노래를 부르면서</b>가 알맞아요.")
b("simul", "Drinking hot tea, we chatted about our weekend. 에서 'Drinking hot tea'의 알맞은 해석은?",
  ["뜨거운 차를 마시기 전에", "뜨거운 차를 마시면서", "뜨거운 차를 안 마셔서"], 1,
  "주말 이야기를 나누며 함께 하는 행동이므로 동시 동작 <b>뜨거운 차를 마시면서</b>가 알맞아요.")
b("simul", "Waving goodbye, she got on the train. 에서 'Waving goodbye'의 알맞은 해석은?",
  ["작별 인사를 하지 않아서", "작별 인사를 하기 전에", "작별 인사를 하며 손을 흔들면서"], 2,
  "기차에 타며 동시에 하는 행동이므로 <b>작별 인사를 하며 손을 흔들면서</b>가 알맞아요.")
b("simul", "(큰 소리로 웃으면서 우리는 그 코미디 영화를 보았다.) ____ loudly, we watched the comedy movie.",
  ["Laughing", "Laughed", "Laugh"], 0,
  "동시 동작(~하면서)을 나타내는 분사구문이므로 현재분사 <b>Laughing</b>을 써요.")
b("simul", "(기타를 치면서 민수는 노래를 불렀다.) ____ the guitar, Minsu sang a song.",
  ["Played", "Playing", "Play"], 1,
  "동시 동작(~하면서)을 나타내는 분사구문이므로 현재분사 <b>Playing</b>을 써요.")
# keepconj (5)
b("keepconj", "(잠자리에 들기 전에 나는 항상 양치를 한다.) ____ to bed, I always brush my teeth.",
  ["Before going", "Before went", "Before go"], 0,
  "의미를 분명히 하려고 접속사 Before를 남겨도 뒤에는 현재분사를 쓰므로 <b>Before going</b>이 맞아요.")
b("keepconj", "(수업을 마친 후에 우리는 체육관으로 갔다.) ____ class, we went to the gym.",
  ["After finished", "After finishing", "After finish"], 1,
  "접속사 After 뒤에 현재분사(-ing)를 써서 <b>After finishing</b>으로 나타내요.")
b("keepconj", "(박물관에 들어가기 전에 가방을 맡겨야 한다.) ____ the museum, you should leave your bag at the front desk.",
  ["Before entered", "Before enter", "Before entering"], 2,
  "접속사 Before 뒤에 현재분사를 써서 <b>Before entering</b>으로 나타내요.")
b("keepconj", "(점심을 먹은 후에 그는 커피를 한 잔 마셨다.) ____ lunch, he drank a cup of coffee.",
  ["After eating", "After ate", "After eat"], 0,
  "접속사 After 뒤에 현재분사를 써서 <b>After eating</b>으로 나타내요.")
b("keepconj", "(운동을 하는 동안 너는 물을 충분히 마셔야 한다.) ____, you should drink plenty of water.",
  ["While exercised", "While exercising", "While exercise"], 1,
  "접속사 While 뒤에 현재분사를 이어 써서 <b>While exercising</b>이 맞아요.")
# toadverb (6)
b("toadverb", "Seeing the dark clouds, he took an umbrella. → When ____, he took an umbrella.",
  ["he saw the dark clouds", "he sees the dark clouds", "he seeing the dark clouds"], 0,
  "주절 주어 he와 과거 시제(took)에 맞춰 <b>he saw the dark clouds</b>로 바꿔요.")
b("toadverb", "Being sick, Mina didn't come to school yesterday. → Because ____, Mina didn't come to school yesterday.",
  ["she is sick", "she was sick", "she being sick"], 1,
  "주절 시제가 과거(didn't come)이므로 Being을 과거형 <b>she was sick</b>으로 바꿔요.")
b("toadverb", "After finishing the race, she smiled happily. → After ____, she smiled happily.",
  ["she finishes the race", "she finishing the race", "she finished the race"], 2,
  "주절 주어 she와 과거 시제(smiled)에 맞춰 <b>she finished the race</b>로 바꿔요.")
b("toadverb", "Living far from school, he takes the bus every morning. → Because ____, he takes the bus every morning.",
  ["he lives far from school", "he lived far from school", "he living far from school"], 0,
  "주절 주어 he와 현재 시제(takes)에 맞춰 <b>he lives far from school</b>로 바꿔요.")
b("toadverb", "Before leaving the house, she checked the windows. → Before ____, she checked the windows.",
  ["she leaves the house", "she left the house", "she leaving the house"], 1,
  "주절 주어 she와 과거 시제(checked)에 맞춰 <b>she left the house</b>로 바꿔요.")
b("toadverb", "Listening to the radio, Dad washed his car. → While ____, Dad washed his car.",
  ["he is listening to the radio", "he listens to the radio", "he was listening to the radio"], 2,
  "주절 시제가 과거(washed)이고 동시 진행 동작이므로 <b>he was listening to the radio</b>가 맞아요.")

save(sys.argv[1], "5-2", "중학영문법 클리어 2 · Chapter 5 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 5 Unit 2: 분사구문",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"분사구문 만들기 / 의미(시간·이유·동시 동작) / Being·접속사 / 부사절로 바꾸기\"</b> 중 무엇을 묻는지 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 분사구문 = 접속사·같은 주어 생략 + 동사원형+-ing (진행형은 be동사 생략) · "
     "be동사 부사절은 Being · 의미는 시간(~할 때/동안/후에)·이유(~ 때문에)·동시 동작(~하면서) · "
     "의미를 분명히 하려면 After/Before/While + -ing · 부사절로 바꿀 땐 주절 주어와 시제에 맞추기")
