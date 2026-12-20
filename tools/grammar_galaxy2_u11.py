# Galaxy Grammar 2 Unit 11 (Modal Verbs, 책 p.50~51) → content/grammar/galaxy2-u11.json
# 책 문제 추출본과 원본 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "canability": "can + 동사원형 = 지금 할 수 있는 능력",
    "couldability": "could + 동사원형 = 과거에 할 수 있었던 능력",
    "permission": "can으로 허락을 묻거나 허락·금지를 말하기",
    "modalbase": "can·could·should 뒤에는 동사원형, can의 부정은 can't/cannot",
    "advice": "should/shouldn't + 동사원형 = 좋은/나쁜 생각을 알려 주는 조언",
    "necessity": "have/has to + 동사원형 = 꼭 해야 하는 필요",
    "noneed": "don't/doesn't have to + 동사원형 = 할 필요가 없음",
}

steps = [
 {"tag": "1단계 · 자전거 놀이터", "title": "can · could",
  "html": comic("🚲 핍과 모모가 자전거를 타요", [
      ("🚲", [(FOX, "I <b class=\"v\">can ride</b> a bike now!", "l"), (PANDA, "Great!", "r")]),
      ("🛴", [(PANDA, "I <b class=\"r\">couldn't ride</b> one at age 5.", "l"), (FOX_Q, "But you can now!", "r")]),
    ]) + look("now에는 can, at age 5에는 could를 썼어요. 무엇이 다를까?",
      "<b>지금</b> 할 수 있으면 can, <b>과거</b>에 할 수 있었으면 could를 써요. 못 했으면 couldn't예요.") + rule(
      "지금의 능력 → <b>can + 동사원형</b>: I can swim.<br>과거의 능력 → <b>could + 동사원형</b>: I could swim at age 6.<br>"
      "질문: Can you swim? / Could you swim then?"),
  "qs": [q("I ____ read now.", ["can", "could"], 0, "now(지금)의 능력 → <b>can</b>."),
         q("Momo ____ count at age 4.", ["can", "could"], 1, "at age 4(과거)의 능력 → <b>could</b>.")]},
 {"tag": "2단계 · 공원 안내판", "title": "허락의 can",
  "html": comic("🌳 공원에서 규칙을 확인해요", [
      ("⚽", [(FOX, "<b class=\"v\">Can I play</b> here?", "l"), (BEAR, "Yes, you <b class=\"v\">can</b>.", "r")]),
      ("🚫🐶", [(PANDA_Q, "Can I bring my dog?", "l"), (BEAR, "No. You <b class=\"r\">can't</b> bring dogs here.", "r")]),
    ]) + look("같은 can인데 자전거를 탈 수 있다는 말과 무엇이 다를까?",
      "여기서는 실력이 아니라 <b>해도 되는지</b> 묻고 답해요. can은 지금의 <b>허락</b>에도 써요.", PANDA_T) + rule(
      "허락 묻기 → <b>Can I + 동사원형?</b><br>허락 → You can + 동사원형. · 금지 → You <b>can't/cannot</b> + 동사원형.<br>"
      "can의 부정은 don't can이 아니에요."),
  "qs": [q("____ I use your pencil?", ["Can", "Do"], 0, "해도 되는지 묻는 허락 → <b>Can I</b>."),
         q("You ____ run in the library.", ["don't can", "cannot"], 1, "can의 부정은 <b>cannot</b> 또는 can't예요.")]},
 {"tag": "3단계 · 보건실", "title": "should · shouldn't",
  "html": comic("🤒 모모가 감기에 걸렸어요", [
      ("🌡️", [(PANDA, "I feel sick.", "l"), (BEAR, "You <b class=\"v\">should rest</b>.", "r")]),
      ("🍦", [(FOX, "Can Momo eat ice cream?", "l"), (BEAR_Q, "No. Momo <b class=\"r\">shouldn't eat</b> it.", "r")]),
    ]) + look("should rest와 shouldn't eat은 명령일까, 좋은 생각을 알려 주는 말일까?",
      "꼭 지키라는 명령보다 <b>이렇게 하는 게 좋아</b>라고 알려 주는 <b>조언</b>이에요.") + rule(
      "좋은 생각을 조언 → <b>should + 동사원형</b><br>나쁜 생각을 말림 → <b>shouldn't + 동사원형</b><br>"
      "should 뒤에는 to나 -ing를 붙이지 않아요."),
  "qs": [q("You should ____ some water.", ["drink", "drinking"], 0, "should 뒤에는 동사원형 <b>drink</b>."),
         q("The plate is hot. You ____ touch it.", ["should", "shouldn't"], 1, "뜨거운 접시는 만지지 않는 게 좋아요 → <b>shouldn't</b>.")]},
 {"tag": "4단계 · 소풍 준비", "title": "have to · don't have to",
  "html": comic("🧺 핍과 모모가 소풍을 준비해요", [
      ("🥪", [(FOX, "I <b class=\"v\">have to make</b> sandwiches.", "l"), (PANDA, "I <b class=\"v\">have to bring</b> water.", "r")]),
      ("☀️", [(BEAR, "Momo <b class=\"r\">has to wear</b> a hat.", "l"), (PANDA, "But I <b class=\"v\">don't have to bring</b> a coat.", "r")]),
    ]) + look("have to와 don't have to는 반대예요. 각각 어떤 뜻일까?",
      "have/has to는 <b>꼭 해야 해</b>, don't/doesn't have to는 <b>할 필요 없어</b>라는 뜻이에요.", FOX_T) + rule(
      "I/you/we/they → <b>have to</b> · he/she → <b>has to</b><br>필요 없음 → <b>don't/doesn't have to</b><br>"
      "have/has to는 should보다 더 강한 <b>필요</b>를 말해요."),
  "qs": [q("She ____ wear a school uniform.", ["have to", "has to"], 1, "she 뒤에는 <b>has to</b>."),
         q("It's Sunday. We ____ go to school.", ["don't have to", "have to"], 0, "일요일에는 학교에 갈 <b>필요가 없어요</b> → don't have to.")]},
]

final = [
 # A 능력(A) / 허락(P)
 q("My baby sister can read, and she's only 4! → ____", ["할 수 있다 (능력)", "해도 된다 (허락)"], 0, "네 살 동생이 읽을 <b>수 있는 능력</b> → A.", "11-A1 can read", "canability"),
 q("I couldn't hear him. He spoke too softly. → ____", ["할 수 있다 (능력)", "해도 된다 (허락)"], 0, "목소리가 너무 작아서 들을 <b>수 없었던 능력</b> → A.", "11-A2 couldn't hear", "couldability"),
 q("You can't bring your dog into the restaurant. → ____", ["할 수 있다 (능력)", "해도 된다 (허락)"], 1, "식당에 개를 데려오면 안 된다는 <b>금지</b> → P.", "11-A3 can't bring", "permission"),
 q("Sonia couldn't speak English last year. → ____", ["할 수 있다 (능력)", "해도 된다 (허락)"], 0, "작년에 영어를 말할 <b>수 없었던 능력</b> → A.", "11-A5 couldn't speak", "couldability"),
 q("You can watch TV after dinner. → ____", ["할 수 있다 (능력)", "해도 된다 (허락)"], 1, "저녁 식사 뒤에 TV를 봐도 된다는 <b>허락</b> → P.", "11-A7 can watch", "permission"),
 # B 알맞은 말 고르기
 q("Michel can ____ that heavy table.", ["move", "to move"], 0, "can 뒤에는 동사원형 <b>move</b>.", "11-B1 move", "modalbase"),
 q("Can ____ a phone call?", ["I making", "I make"], 1, "Can I 뒤에는 동사원형 <b>make</b>.", "11-B2 I make", "permission"),
 q("Students ____ talk during the test.", ["don't can", "cannot"], 1, "can의 부정은 <b>cannot</b> 또는 can't예요.", "11-B3 cannot", "modalbase"),
 q("Could your mom ____ a car then?", ["drive", "drives"], 0, "could 뒤에는 동사원형 <b>drive</b>.", "11-B4 drive", "modalbase"),
 q("____ you talk before age 2?", ["Can", "Could"], 1, "before age 2는 과거의 능력 → <b>Could</b>.", "11-B6 Could", "couldability"),
 # C 알맞은 말 고르기
 q("You should ____ \"please\" and \"thank you.\"", ["saying", "say"], 1, "should 뒤에는 동사원형 <b>say</b>.", "11-C1 say", "advice"),
 q("Greg ____ see a doctor.", ["has to", "should to"], 0, "꼭 진찰을 받아야 하고, Greg는 한 사람 → <b>has to</b>.", "11-C2 has to", "necessity"),
 q("We can walk. Mom doesn't have to ____ us.", ["drive", "driving"], 0, "doesn't have to 뒤에는 동사원형 <b>drive</b>.", "11-C3 drive", "noneed"),
 q("It's a holiday. We ____ go to school.", ["should not to", "don't have to"], 1, "휴일에는 학교에 갈 필요가 없어요 → <b>don't have to</b>.", "11-C4 don't have to", "noneed"),
 q("I ____ to finish my homework. Then I can play outside.", ["should", "have"], 1, "놀기 전에 숙제를 꼭 끝내야 해요 → <b>have</b> to.", "11-C5 have to", "necessity"),
 # D 알맞은 문장 고르기
 q("The weather will be cool later. → ____", ["You should bring a sweater.", "You shouldn't bring a sweater."], 0, "쌀쌀해질 때 스웨터를 가져가는 게 좋아요 → <b>You should bring a sweater.</b>", "11-D1 sweater", "advice"),
 q("We can't go into the theater yet. → ____", ["We don't have to buy tickets first.", "We have to buy tickets first."], 1, "극장에 들어가려면 표를 먼저 사야 해요 → <b>We have to buy tickets first.</b>", "11-D2 tickets", "necessity"),
 q("The plate is hot. → ____", ["You shouldn't touch it.", "You don't have to touch it."], 0, "뜨거운 접시는 만지지 않는 게 좋다는 조언 → <b>You shouldn't touch it.</b>", "11-D3 hot plate", "advice"),
 q("I can carry these bags easily. → ____", ["You shouldn't help me.", "You don't have to help me."], 1, "혼자 쉽게 들 수 있으니 도울 필요가 없어요 → <b>You don't have to help me.</b>", "11-D4 no help", "noneed"),
 q("Fast food isn't healthy. → ____", ["We shouldn't eat a lot of it.", "We don't have to eat a lot of it."], 0, "건강에 좋지 않으니 많이 먹지 않는 게 좋아요 → <b>We shouldn't eat a lot of it.</b>", "11-D6 fast food", "advice"),
]

B = Bank(11)
b = B.add
# can: 지금의 능력
b("canability", "I ____ swim now.", ["can", "could"], 0, "now(지금)의 능력 → <b>can</b>.")
b("canability", "Ben can ____ a bike now.", ["ride", "rode"], 0, "can 뒤에는 동사원형 <b>ride</b>.")
b("canability", "A: Can Amy skate? B: Yes, she ____.", ["can", "could"], 0, "Can으로 물은 지금의 능력 → Yes, she <b>can</b>.")
b("canability", "My little brother ____ count to ten now.", ["can", "couldn't"], 0, "now(지금) 할 수 있는 능력 → <b>can</b>.")
b("canability", "We can ____ the big box together.", ["carry", "carrying"], 0, "can 뒤에는 동사원형 <b>carry</b>.")
b("canability", "A: Can you draw a cat? B: No, I ____.", ["can't", "couldn't"], 0, "Can으로 물은 지금의 능력 → No, I <b>can't</b>.")
# could: 과거의 능력
b("couldability", "I ____ read at age 5.", ["can", "could"], 1, "at age 5(과거)의 능력 → <b>could</b>.")
b("couldability", "Mina couldn't ____ last year.", ["swim", "swam"], 0, "couldn't 뒤에는 동사원형 <b>swim</b>.")
b("couldability", "____ you write your name at age 4?", ["Can", "Could"], 1, "at age 4(과거)의 능력 → <b>Could</b>.")
b("couldability", "A: Could he walk then? B: Yes, he ____.", ["can", "could"], 1, "Could로 물은 과거의 능력 → Yes, he <b>could</b>.")
b("couldability", "She ____ play the piano when she was six.", ["could", "can"], 0, "when she was six(과거)의 능력 → <b>could</b>.")
b("couldability", "A: Could you speak English then? B: No, I ____.", ["can't", "couldn't"], 1, "Could로 물은 과거의 능력 → No, I <b>couldn't</b>.")
# can: 허락과 금지
b("permission", "____ I play outside?", ["Can", "Do"], 0, "밖에서 놀아도 되는지 묻는 허락 → <b>Can I</b>.")
b("permission", "You ____ have some juice.", ["can", "couldn't"], 0, "주스를 마셔도 된다는 허락 → <b>can</b>.")
b("permission", "You ____ use your phone in class.", ["can't", "don't can"], 0, "수업 중 휴대폰 사용 금지 → <b>can't</b>.")
b("permission", "A: Can I sit here? B: Yes, you ____.", ["can", "could"], 0, "허락을 묻는 Can I에 허락하기 → Yes, you <b>can</b>.")
b("permission", "Students ____ eat in the library.", ["cannot", "don't can"], 0, "도서관에서 먹으면 안 돼요. can의 부정 → <b>cannot</b>.")
b("permission", "A: Can I watch TV now? B: No, you ____.", ["can't", "don't"], 0, "허락하지 않을 때 → No, you <b>can't</b>.")
# 조동사 + 동사원형과 can의 부정
b("modalbase", "Leo can ____ very fast.", ["run", "runs"], 0, "can 뒤에는 동사원형 <b>run</b>.")
b("modalbase", "Could your sister ____ then?", ["dance", "dances"], 0, "could 뒤에는 동사원형 <b>dance</b>.")
b("modalbase", "You should ____ your hands.", ["wash", "washing"], 0, "should 뒤에는 동사원형 <b>wash</b>.")
b("modalbase", "I ____ lift this heavy chair.", ["don't can", "cannot"], 1, "can의 부정은 <b>cannot</b> 또는 can't예요.")
b("modalbase", "She can't ____ the door.", ["open", "opens"], 0, "can't 뒤에는 동사원형 <b>open</b>.")
b("modalbase", "We should not ____ here.", ["shout", "shouting"], 0, "should not 뒤에는 동사원형 <b>shout</b>.")
# should / shouldn't: 조언
b("advice", "You look tired. You ____ rest.", ["should", "shouldn't"], 0, "피곤할 때 쉬는 건 좋은 생각 → <b>should</b>.")
b("advice", "It's cold. You ____ wear a coat.", ["should", "shouldn't"], 0, "추울 때 코트를 입는 게 좋아요 → <b>should</b>.")
b("advice", "You ____ eat too much candy.", ["should", "shouldn't"], 1, "사탕을 너무 많이 먹는 건 좋지 않아요 → <b>shouldn't</b>.")
b("advice", "The floor is wet. You ____ run.", ["should", "shouldn't"], 1, "젖은 바닥에서 뛰는 건 위험해요 → <b>shouldn't</b>.")
b("advice", "You should ____ your homework now.", ["do", "doing"], 0, "should 뒤에는 동사원형 <b>do</b>.")
b("advice", "It's sunny. You ____ wear a hat.", ["should", "shouldn't"], 0, "햇빛이 강할 때 모자를 쓰는 게 좋아요 → <b>should</b>.")
b("advice", "You shouldn't ____ to bed late.", ["go", "going"], 0, "shouldn't 뒤에는 동사원형 <b>go</b>.")
# have/has to: 꼭 해야 하는 필요
b("necessity", "I ____ finish this work today.", ["have to", "has to"], 0, "I 뒤에는 <b>have to</b>.")
b("necessity", "Jina ____ clean her room today.", ["have to", "has to"], 1, "Jina 한 사람 → <b>has to</b>.")
b("necessity", "We ____ wear seat belts.", ["have to", "has to"], 0, "we 뒤에는 <b>have to</b>.")
b("necessity", "Dad ____ go to work now.", ["have to", "has to"], 1, "Dad 한 사람 → <b>has to</b>.")
b("necessity", "You have to ____ a ticket first.", ["buy", "buying"], 0, "have to 뒤에는 동사원형 <b>buy</b>.")
b("necessity", "The dog ____ eat every day.", ["have to", "has to"], 1, "the dog 한 마리 → <b>has to</b>.")
b("necessity", "They ____ be at school by nine.", ["have to", "has to"], 0, "they 뒤에는 <b>have to</b>.")
# don't/doesn't have to: 필요 없음
b("noneed", "It's Saturday. I ____ get up early.", ["have to", "don't have to"], 1, "토요일에는 일찍 일어날 <b>필요가 없어요</b>.")
b("noneed", "We can walk. Dad ____ drive us.", ["has to", "doesn't have to"], 1, "걸어갈 수 있으니 아빠가 태워 줄 <b>필요가 없어요</b>.")
b("noneed", "You ____ bring food. We have enough.", ["don't have to", "have to"], 0, "음식이 충분하니 가져올 <b>필요가 없어요</b>.")
b("noneed", "Mina ____ cook tonight. Dad will cook.", ["has to", "doesn't have to"], 1, "아빠가 요리하니 Mina가 요리할 <b>필요가 없어요</b>.")
b("noneed", "They don't have to ____ today.", ["study", "studying"], 0, "don't have to 뒤에는 동사원형 <b>study</b>.")
b("noneed", "He doesn't have to ____ a uniform today.", ["wear", "wears"], 0, "doesn't have to 뒤에는 동사원형 <b>wear</b>.")

save(sys.argv[1], 11, "Galaxy Grammar 2 · Unit 11",
     "grammer galaxy2.pdf (Google Drive) Unit 11: Modal Verbs",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"지금 할 수 있어? 과거에 할 수 있었어? 해도 돼? 하는 게 좋아? 꼭 해야 해?\"</b> 중 어떤 뜻인지 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 지금 능력 can / 과거 능력 could · 허락도 can · can·could·should 뒤에는 동사원형 · "
     "조언 should/shouldn't · 필요 have/has to · 필요 없음 don't/doesn't have to")
