# 중학영문법 클리어 2 Chapter 2 Unit 2 (must, should, had better, used to) → content/grammar/clear2-c02u2.json
# 실전 20 = K3 + A4 + B3 + C3 + M6 + E1
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "mustob": "must = have to (의무: ~해야 한다 / 과거 had to, 미래 will have to)",
    "mustnot": "must not (금지: ~해서는 안 된다)",
    "donthave": "don't[doesn't] have to (불필요: ~할 필요가 없다)",
    "mustguess": "must (강한 추측: ~임에 틀림없다)",
    "should": "should (의무·충고: ~해야 한다 / ~하는 게 좋다)",
    "hadbetter": "had better (충고·권고: ~하는 게 좋겠다)",
    "hadbetternot": "had better not (부정 충고: ~하지 않는 게 좋겠다)",
    "usedhabit": "used to = would (과거의 습관: ~하곤 했다)",
    "usedstate": "used to (과거의 상태: (과거에) ~이었다·있었다, would 불가)",
}

steps = [
 {"tag": "1단계 · 자전거 동아리", "title": "must · have to (의무 · 시제 · 추측)",
  "html": comic("🚲 방과 후 자전거 동아리 모임이에요", [
      ("⛑️", [(BEAR, "You <b class=\"v\">must</b> wear a helmet. Everyone <b class=\"v\">has to</b> follow the safety rules.", "l"),
              (FOX, "Yesterday I <b class=\"v\">had to</b> fix my bike first.", "r")]),
      ("😴", [(PANDA, "I stayed up all night for the math test.", "l"),
              (FOX_Q, "Really? You <b class=\"r\">must</b> be tired!", "r")]),
    ]) + look("must가 두 번 나왔는데 뜻이 달라요. 첫 번째와 두 번째는 각각 무슨 뜻일까요?",
      "첫 번째는 <b>의무(~해야 한다 = have to)</b>, 두 번째는 확실한 근거를 보고 내리는 <b>강한 추측(~임에 틀림없다)</b>이에요. "
      "의무의 must는 과거형으로 <b>had to</b>, 미래형으로 <b>will have to</b>를 써요.", FOX_T) + rule(
      "<b>must = have to</b> (의무: ~해야 한다) · 주어가 3인칭 단수면 <b>has to</b><br>"
      "과거형: <b>had to</b> (~해야만 했다) · 미래형: <b>will have to</b> (~해야만 할 것이다)<br>"
      "<b>must</b> (강한 추측: ~임에 틀림없다): She must be tired."),
  "qs": [q("I ____ finish my science report yesterday.", ["must", "had to"], 1, "yesterday(과거)이므로 의무의 과거형 <b>had to</b>를 써요."),
         q("He won first place again. He ____ be very smart.", ["must", "had to"], 0, "근거를 보고 내리는 강한 추측(~임에 틀림없다) → <b>must</b>.")]},
 {"tag": "2단계 · 시험 기간 도서관", "title": "must not vs. don't have to",
  "html": comic("📚 시험 기간 학교 도서관이에요", [
      ("🤫", [(BEAR, "You <b class=\"r\">must not</b> talk loudly in the library.", "l"),
              (FOX_Q, "Oops, sorry! We'll be quiet.", "r")]),
      ("🎒", [(PANDA, "Do I have to bring my own notebook?", "l"),
              (BEAR, "No, you <b class=\"v\">don't have to</b> bring one. We have free paper here.", "r")]),
    ]) + look("must와 have to는 뜻이 같은데, 부정형인 must not과 don't have to도 뜻이 같을까요?",
      "<b>전혀 달라요!</b> <b>must not</b>은 <b>금지(~해서는 안 된다)</b>이고, <b>don't have to</b>는 <b>불필요(~할 필요가 없다)</b>예요. "
      "중학교 시험에서 가장 자주 나오는 구별 포인트예요.", PANDA_T) + rule(
      "<b>must not + 동사원형</b> = ~해서는 안 된다 (금지)<br>"
      "<b>don't[doesn't] have to + 동사원형</b> = ~할 필요가 없다 (불필요)<br>"
      "주어가 3인칭 단수(he/she/it)면 <b>doesn't have to</b>를 써요."),
  "qs": [q("You ____ cross the street on a red light. It's dangerous.", ["must not", "don't have to"], 0, "위험하므로 금지(~해서는 안 된다) → <b>must not</b>."),
         q("Today is a holiday, so she ____ go to school.", ["must not", "doesn't have to"], 1, "휴일이라 갈 필요가 없고(불필요) 3인칭 단수 주어 → <b>doesn't have to</b>.")]},
 {"tag": "3단계 · 비 오는 하굣길", "title": "should · had better (not)",
  "html": comic("🌧️ 방과 후 하굣길에 비가 와요", [
      ("🤒", [(PANDA_Q, "I have a bad cold, and it's starting to rain.", "l"),
              (FOX, "I think you <b class=\"v\">should</b> see a doctor.", "r")]),
      ("🚇", [(BEAR, "The bus is stuck in traffic. You <b class=\"v\">had better</b> take the subway.", "l"),
              (PANDA, "Got it! And I <b class=\"r\">had better not</b> stay out late.", "r")]),
    ]) + look("had better를 부정할 때 not은 어디에 붙였나요?",
      "<b>had better not + 동사원형</b>처럼 <b>better 바로 뒤</b>에 not을 붙여요. "
      "had not better나 don't had better는 틀린 표현이에요.", FOX_T) + rule(
      "<b>should + 동사원형</b> = (마땅히) ~해야 한다(의무) / ~하는 게 좋다(충고)<br>"
      "<b>had better + 동사원형</b> = ~하는 게 좋겠다(충고·권고)<br>"
      "부정형: <b>had better not + 동사원형</b> (~하지 않는 게 좋겠다)"),
  "qs": [q("We ____ keep our classroom clean.", ["should", "would"], 0, "(마땅히) ~해야 한다는 의무 → <b>should</b>."),
         q("(너는 너무 늦게 자지 않는 게 좋겠다.) You ____ go to bed too late.", ["had better not", "had not better", "don't had better"], 0, "had better의 부정은 <b>had better not</b> + 동사원형이에요.")]},
 {"tag": "4단계 · 옛 동네 산책", "title": "used to vs. would",
  "html": comic("🏫 학교 앞 옛 골목을 함께 걸어요", [
      ("🌳", [(BEAR, "There <b class=\"r\">used to</b> be a small bookstore here ten years ago.", "l"),
              (FOX_Q, "Really? Now it's a big cafe!", "r")]),
      ("⚽", [(PANDA, "I <b class=\"v\">used to</b> play soccer here after school, but I don't anymore.", "l"),
              (BEAR, "For past habits, you can also say \"I <b class=\"v\">would</b> play soccer here.\"", "r")]),
    ]) + look("둘 다 used to를 썼는데, 첫 번째 문장의 used to도 would로 바꿀 수 있을까요?",
      "<b>바꿀 수 없어요!</b> <b>과거의 습관(~하곤 했다)</b>은 used to와 would를 둘 다 쓸 수 있지만, "
      "<b>과거의 상태(~이 있었다·~이었다)</b>에는 <b>used to만</b> 쓰고 would는 못 써요.", PANDA_T) + rule(
      "<b>used to + 동사원형</b>: 과거에는 ~했으나 <b>현재는 그렇지 않다</b>는 뜻을 포함해요<br>"
      "① 과거의 습관 (~하곤 했다): <b>used to = would</b> (I used to/would write in my diary.)<br>"
      "② 과거의 상태 ((과거에) ~이었다·있었다): <b>used to만 가능</b>, would ❌ (There used to be a fountain here.)"),
  "qs": [q("When I was young, I ____ read comic books every weekend.", ["used to", "had better"], 0, "과거의 습관(~하곤 했다) → <b>used to</b>."),
         q("((과거에) 이 공원에 큰 나무가 있었다.) There ____ be a big tree in this park.", ["used to", "would"], 0, "과거의 상태(~이 있었다)에는 would를 쓸 수 없고 <b>used to</b>만 가능해요.")]},
]

BBOX = ["should", "had better", "used to"]
final = [
 # 0(K) 개념 우선 확인: 옳은 해석 고르기 (3)
 q("(옳은 해석) He must be a genius.", ["그는 천재임에 틀림없다.", "그는 천재일지도 모른다."], 0,
   "must가 강한 추측으로 쓰이면 <b>~임에 틀림없다</b>예요. (~일지도 모른다는 may)", "2-2-K1 must be", "mustguess"),
 q("(옳은 해석) You must not lie.", ["너는 거짓말을 해서는 안 된다.", "너는 거짓말을 할 필요가 없다."], 0,
   "<b>must not</b>은 금지(<b>~해서는 안 된다</b>)예요. (~할 필요가 없다는 don't have to)", "2-2-K2 must not", "mustnot"),
 q("(옳은 해석) You had better leave now.", ["너는 지금 떠나는 게 좋겠다.", "너는 지금 떠나도 된다."], 0,
   "<b>had better</b>는 충고·권고(<b>~하는 게 좋겠다</b>)예요.", "2-2-K3 had better", "hadbetter"),
 # A 괄호 안에서 알맞은 것 고르기 (4)
 q("He ____ attend the meeting yesterday.", ["must", "had to"], 1,
   "yesterday(과거)가 있으므로 의무의 과거형 <b>had to</b>를 써요.", "2-2-A1 had to", "mustob"),
 q("You look tired. I think you ____ go home early today.", ["should", "would"], 0,
   "피곤해 보이는 상대에게 충고(~하는 게 좋다)할 때는 <b>should</b>를 써요.", "2-2-A2 should", "should"),
 q("You ____ swim here. The water is deep.", ["must not", "don't have to"], 0,
   "물이 깊어 위험하므로 금지(~해서는 안 된다)인 <b>must not</b>이 맞아요.", "2-2-A3 must not", "mustnot"),
 q("This bag ____ be Amy's. I can see her name on it.", ["must", "may"], 0,
   "이름이 적혀 있다는 확실한 근거가 있으므로 강한 추측 <b>must</b>(~임에 틀림없다)를 써요.", "2-2-A4 must", "mustguess"),
 # B 〈보기〉에서 알맞은 말 고르기 (3)
 q("(우리는 지금 표를 사는 게 좋겠다.) We ____ buy the tickets now.", ["must not", "had better", "used to"], 1,
   "'~하는 게 좋겠다'(권고·충고) → <b>had better</b>.", "2-2-B1 had better", "hadbetter"),
 q("(내 남동생은 내 장난감을 망가뜨리곤 했다.) My brother ____ break my toys.", BBOX, 2,
   "과거의 습관('~하곤 했다') → <b>used to</b>.", "2-2-B2 used to", "usedhabit"),
 q("(우리는 야생동물을 보호해야 한다.) We ____ protect wild animals.", BBOX, 0,
   "마땅히 해야 할 의무('~해야 한다') → <b>should</b>.", "2-2-B3 should", "should"),
 # C 우리말에 맞게 문장 완성하기 (3)
 q("(너는 지금 Tom에게 전화하지 않는 게 좋겠다.) You ____ Tom now.",
   ["had not better call", "had better not call", "don't had better call", "had better not to call"], 1,
   "had better의 부정은 <b>had better not + 동사원형</b> → <b>had better not call</b>.", "2-2-C1 had better not", "hadbetternot"),
 q("(그녀는 그것에 대해 걱정할 필요가 없다.) She ____ about that.",
   ["don't have to worry", "must not worry", "doesn't have to worry", "doesn't has to worry"], 2,
   "'~할 필요가 없다' + 3인칭 단수 주어(She) → <b>doesn't have to worry</b>.", "2-2-C2 doesn't have to", "donthave"),
 q("(너는 공공장소에서는 큰 소리로 이야기해서는 안 된다.) You ____ in public places.",
   ["must not talk loudly", "don't have to talk loudly", "must not to talk loudly", "not must talk loudly"], 0,
   "금지('~해서는 안 된다')는 <b>must not + 동사원형</b> → <b>must not talk loudly</b>.", "2-2-C3 must not", "mustnot"),
 # M 30초 완성 map (6)
 q("(그는 가야 한다.) He must go. = He ____ go.", ["have to", "has to", "had to"], 1,
   "must = have to이고, 주어 He가 3인칭 단수 현재이므로 <b>has to</b>예요.", "2-2-M1 has to", "mustob"),
 q("(그들은 부자임에 틀림없다.) They ____ rich.", ["must be", "may be", "must are"], 0,
   "강한 추측(~임에 틀림없다)은 must + 동사원형 → <b>must be</b>.", "2-2-M2 must be", "mustguess"),
 q("(너는 그곳에 갈 필요가 없다.) You ____ go there.", ["must not", "don't have to"], 1,
   "'~할 필요가 없다'(불필요)는 <b>don't have to</b>예요.", "2-2-M3 don't have to", "donthave"),
 q("You should study English. → 너는 영어를 ____.", ["공부해야 한다", "공부할 필요가 없다", "공부하곤 했다"], 0,
   "<b>should</b>는 의무(<b>~해야 한다</b>)나 충고(~하는 게 좋다)를 나타내요.", "2-2-M4 should", "should"),
 q("(너는 그곳에 가지 않는 게 좋겠다.) You ____ go there.", ["had not better", "don't had better", "had better not"], 2,
   "had better의 부정은 better 뒤에 not을 붙여 <b>had better not</b>이에요.", "2-2-M5 had better not", "hadbetternot"),
 q("((과거에) 이곳에 은행이 있었다.) There ____ be a bank here.", ["used to", "would"], 0,
   "과거의 상태(~이 있었다)에는 would를 쓸 수 없고 <b>used to</b>만 써요.", "2-2-M6 used to", "usedstate"),
 # E 책 설명 예문 보충 (1)
 q("(나는 내일 그 책을 반납해야만 할 것이다.) I ____ return the book tomorrow.", ["will must", "will have to", "had to"], 1,
   "조동사 will과 must는 나란히 쓸 수 없으므로 의무의 미래형은 <b>will have to</b>를 써요.", "2-2-E1 will have to", "mustob"),
]

B = Bank("2-2")
b = B.add
# mustob (6)
b("mustob", "He ____ wear a uniform at school.", ["have to", "has to", "musts"], 1,
  "주어 He가 3인칭 단수 현재이므로 have to 대신 <b>has to</b>를 써요.")
b("mustob", "I ____ clean my room yesterday.", ["must", "had to", "will have to"], 1,
  "yesterday(과거)이므로 의무의 과거형 <b>had to</b>를 써요.")
b("mustob", "We ____ leave early tomorrow morning.", ["will must", "will have to", "had to"], 1,
  "미래의 의무(~해야만 할 것이다)는 <b>will have to</b>로 써요. (will must ❌)")
b("mustob", "My sister ____ study for her exam last night.", ["had to", "must", "has to"], 0,
  "last night(과거)이므로 의무의 과거형 <b>had to</b>가 맞아요.")
b("mustob", "You ____ finish this project by next Friday.", ["will have to", "will must", "had to"], 0,
  "next Friday(미래)이므로 의무의 미래형 <b>will have to</b>를 써요.")
b("mustob", "(지민이는 지금 집에 가야 한다.) Jimin must go home now. = Jimin ____ go home now.", ["have to", "had to", "has to"], 2,
  "현재 시제이고 주어 Jimin이 3인칭 단수이므로 <b>has to</b>로 바꿔 써요.")
# mustnot (5)
b("mustnot", "You ____ touch the paintings in the museum.", ["must not", "don't have to"], 0,
  "박물관 그림을 만지면 안 되므로 금지(~해서는 안 된다) → <b>must not</b>.")
b("mustnot", "Students ____ use their phones during the exam.", ["don't have to", "must not"], 1,
  "시험 중 휴대폰 사용은 금지(~해서는 안 된다) → <b>must not</b>.")
b("mustnot", "You ____ feed the animals at the zoo. It can make them sick.", ["must not", "don't have to"], 0,
  "동물이 아플 수 있으므로 금지(~해서는 안 된다) → <b>must not</b>.")
b("mustnot", "You ____ drive fast on an icy road. It is very dangerous.", ["don't have to", "must not"], 1,
  "빙판길 과속은 매우 위험하므로 금지 → <b>must not</b>.")
b("mustnot", "(너는 여기에 쓰레기를 버려서는 안 된다.) You ____ throw trash here.", ["must not", "don't have to", "must not to"], 0,
  "금지('~해서는 안 된다')는 <b>must not</b> + 동사원형이에요.")
# donthave (5)
b("donthave", "You ____ buy a ticket. The museum is free today.", ["must not", "don't have to"], 1,
  "오늘 무료이므로 표를 살 필요가 없다(불필요) → <b>don't have to</b>.")
b("donthave", "Minho ____ get up early on Sunday.", ["doesn't have to", "don't have to", "must not"], 0,
  "일요일이라 일찍 일어날 필요가 없고, 주어 Minho가 3인칭 단수 → <b>doesn't have to</b>.")
b("donthave", "We ____ rush. We still have plenty of time.", ["must not", "don't have to"], 1,
  "시간이 충분해 서두를 필요가 없다(불필요) → <b>don't have to</b>.")
b("donthave", "She ____ cook dinner tonight because we are eating out.", ["don't have to", "must not", "doesn't have to"], 2,
  "외식할 예정이라 요리할 필요가 없고, 주어가 She이므로 <b>doesn't have to</b>.")
b("donthave", "(너는 모든 단어를 외울 필요가 없다.) You ____ memorize every word.", ["don't have to", "must not", "haven't to"], 0,
  "불필요('~할 필요가 없다')는 <b>don't have to</b>로 써요.")
# mustguess (5)
b("mustguess", "Look at all those trophies in his room. He ____ be a great player.", ["must", "should"], 0,
  "트로피가 많은 근거를 보고 내리는 강한 추측(~임에 틀림없다) → <b>must</b>.")
b("mustguess", "She didn't eat breakfast or lunch. She ____ be very hungry.", ["would", "must"], 1,
  "아침·점심을 다 걸렀으므로 강한 추측(~임에 틀림없다) → <b>must</b>.")
b("mustguess", "(그녀는 친절함에 틀림없다.) She ____ kind.", ["must be", "may be", "must is"], 0,
  "강한 추측(~임에 틀림없다)은 <b>must</b> + 동사원형 → <b>must be</b>.")
b("mustguess", "(그는 유명한 가수임에 틀림없다.) He ____ a famous singer.", ["may be", "must be", "should be"], 1,
  "'~임에 틀림없다'(강한 추측) → <b>must be</b>.")
b("mustguess", "(옳은 해석) That story must be true.", ["그 이야기는 사실임에 틀림없다.", "그 이야기는 사실일지도 모른다."], 0,
  "must의 강한 추측은 <b>~임에 틀림없다</b>예요.")
# should (5)
b("should", "You have a fever. I think you ____ get some rest.", ["should", "would"], 0,
  "열이 나는 친구에게 충고(~하는 게 좋다)할 때는 <b>should</b>를 써요.")
b("should", "We ____ save water and electricity.", ["would", "should"], 1,
  "마땅히 해야 할 의무(~해야 한다) → <b>should</b>.")
b("should", "(너는 어른들께 예의를 지켜야 한다.) You ____ be polite to older people.", ["should", "used to"], 0,
  "어른께 예의를 지켜야 한다는 의무(~해야 한다) → <b>should</b>.")
b("should", "If you want to pass the test, you ____ study harder.", ["would", "should"], 1,
  "시험 합격을 위한 충고(~하는 게 좋다) → <b>should</b>.")
b("should", "(옳은 해석) You should listen to your parents.", ["너는 부모님 말씀을 들어야 한다.", "너는 부모님 말씀을 듣곤 했다."], 0,
  "<b>should</b>는 '(마땅히) <b>~해야 한다</b>'는 의무의 뜻이에요.")
# hadbetter (5)
b("hadbetter", "(너는 우산을 챙기는 게 좋겠다.) You ____ take an umbrella.", ["had better", "used to", "had better to"], 0,
  "'~하는 게 좋겠다'(권고)는 <b>had better</b> + 동사원형이에요. (to ❌)")
b("hadbetter", "(우리는 택시를 타는 게 좋겠다.) We ____ a taxi.", ["had better to take", "had better take", "had better taking"], 1,
  "<b>had better</b> 뒤에는 동사원형을 써요 → <b>had better take</b>.")
b("hadbetter", "(너는 지금 출발하는 게 좋겠다.) You ____ start now.", ["used to", "had better", "have better"], 1,
  "'~하는 게 좋겠다'는 have better가 아니라 <b>had better</b>로 써요.")
b("hadbetter", "(그는 그녀에게 사과하는 게 좋겠다.) He ____ sorry to her.", ["had better say", "had better says", "had better to say"], 0,
  "주어가 He여도 <b>had better</b> 뒤에는 동사원형 → <b>had better say</b>.")
b("hadbetter", "(옳은 해석) You had better hurry up.", ["너는 서두르곤 했다.", "너는 서두르는 게 좋겠다."], 1,
  "<b>had better</b>는 충고·권고(<b>~하는 게 좋겠다</b>)를 나타내요.")
# hadbetternot (5)
b("hadbetternot", "(너는 사탕을 너무 많이 먹지 않는 게 좋겠다.) You ____ eat too much candy.", ["had not better", "had better not", "don't had better"], 1,
  "had better의 부정은 better 뒤에 not을 붙여 <b>had better not</b>이에요.")
b("hadbetternot", "(우리는 그에게 말하지 않는 게 좋겠다.) We ____ him.", ["had better not tell", "had not better tell", "had better not to tell"], 0,
  "<b>had better not</b> + 동사원형 → <b>had better not tell</b>.")
b("hadbetternot", "(너는 오늘 밤 늦게까지 깨어 있지 않는 게 좋겠다.) You ____ stay up late tonight.", ["didn't better", "had not better", "had better not"], 2,
  "부정 충고('~하지 않는 게 좋겠다') → <b>had better not</b>.")
b("hadbetternot", "(그녀는 혼자 가지 않는 게 좋겠다.) She ____ alone.", ["had better not goes", "had better not go", "doesn't had better go"], 1,
  "주어가 She여도 <b>had better not</b> 뒤에는 동사원형 → <b>had better not go</b>.")
b("hadbetternot", "(너는 그 비밀을 잊지 않는 게 좋겠다.) You ____ forget the secret.", ["had better not", "not had better", "don't had better"], 0,
  "not은 반드시 better 뒤에 와야 해요 → <b>had better not</b>.")
# usedhabit (4)
b("usedhabit", "(나는 어릴 때 매일 만화를 보곤 했다.) I ____ watch cartoons every day when I was young.", ["used to", "had better"], 0,
  "과거의 습관('~하곤 했다') → <b>used to</b>.")
b("usedhabit", "(우리 아빠는 매주 일요일에 낚시를 가곤 했다.) My dad ____ go fishing every Sunday.", ["should", "used to"], 1,
  "과거에는 그랬지만 지금은 아닌 습관('~하곤 했다') → <b>used to</b>.")
b("usedhabit", "(바꿔 쓸 수 있는 표현) I used to walk to school. = I ____ walk to school.", ["would", "must", "had better"], 0,
  "<b>과거의 습관</b>을 나타내는 used to는 <b>would</b>로 바꿔 쓸 수 있어요.")
b("usedhabit", "(우리는 여름마다 해변에 가곤 했다.) We ____ go to the beach every summer.", ["used to", "use to", "had better"], 0,
  "과거의 습관은 <b>used to</b> + 동사원형으로 써요. (use to ❌)")
# usedstate (4)
b("usedstate", "((과거에) 이 거리에 작은 빵집이 있었다.) There ____ be a small bakery on this street.", ["used to", "would"], 0,
  "과거의 상태(~이 있었다)에는 would를 쓸 수 없고 <b>used to</b>만 써요.")
b("usedstate", "((과거에) 나는 부산에 살았다.) I ____ live in Busan, but now I live in Seoul.", ["would", "used to"], 1,
  "어디에 살았다는 <b>과거의 상태</b>이므로 would가 아니라 <b>used to</b>만 가능해요.")
b("usedstate", "((과거에) 그녀는 긴 머리를 가지고 있었다.) She ____ have long hair, but now it is short.", ["used to", "would"], 0,
  "긴 머리를 가졌다는 <b>과거의 상태</b>에는 <b>used to</b>만 쓰고 would는 못 써요.")
b("usedstate", "((과거에) 그 마을은 매우 조용했다.) The village ____ be very quiet.", ["would", "used to"], 1,
  "조용했다는 <b>과거의 상태</b>를 나타내므로 would 대신 <b>used to</b>를 써요.")

save(sys.argv[1], "2-2", "중학영문법 클리어 2 · Chapter 2 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 2 Unit 2: must, should, had better, used to",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 문장이 <b>의무·금지·불필요·강한 추측·충고·과거 습관/상태</b> 중 무엇을 말하는지와 <b>시제·주어</b>를 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · must = have to(과거 had to, 미래 will have to) · must not 금지 / don't have to 불필요 · "
     "must ~임에 틀림없다 · should 의무·충고 · had better (not) + 동사원형 · "
     "used to 과거 습관(= would) / 과거 상태(would ❌)")
