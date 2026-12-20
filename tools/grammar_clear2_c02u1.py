# 중학영문법 클리어 2 Chapter 2 Unit 1 (can, may, will) → content/grammar/clear2-c02u1.json
# 실전 20 = K3 + A4 + B3 + C3 + M6 + E1
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "base": "조동사 + 동사원형 (주어 인칭·수와 무관하게 동사원형)",
    "ability": "can / be able to: 현재 능력 (~할 수 있다)",
    "pastable": "could / was·were able to: 과거 능력 (~할 수 있었다)",
    "willable": "will be able to: 미래 능력 (조동사 두 개 연속 불가)",
    "perm": "can / may: 허가 (~해도 좋다 · Can/May I ~?)",
    "guess": "may / might: 불확실한 추측 (~일지도 모른다 · 부정 may not)",
    "future": "will / won't: 예정 (~할 것이다 · 부정 won't)",
    "request": "Can/Could/Will/Would you ~?: 요청 (~해 주시겠어요?)",
}

steps = [
 {"tag": "1단계 · 밴드부 오디션", "title": "조동사+동사원형 · can / be able to",
  "html": comic("🎸 핍과 모모가 학교 밴드부 오디션을 이야기해요", [
      ("🎹", [(FOX, "Momo <b class=\"v\">can play</b> the guitar really well!", "l"),
              (PANDA, "Thanks! I <b class=\"v\">was able to</b> play it at age ten.", "r")]),
      ("🚀", [(BEAR, "Keep practicing, and you <b class=\"r\">will be able to</b> join the band.", "l"),
              (FOX_Q, "Not 'will can'?", "r")]),
      ("💡", [(BEAR, "Right! Never use two modals together.", "l")]),
    ]) + look("주어가 Momo(3인칭 단수)인데 왜 plays가 아니라 can play일까? 또 왜 will can 대신 will be able to를 썼을까?",
      "조동사 뒤에는 주어의 인칭·수와 관계없이 항상 <b>동사원형</b>이 와요. 그리고 <b>조동사는 두 개를 연달아 쓸 수 없어서</b>, 미래 능력은 will can이 아니라 <b>will be able to</b>로 써요.", FOX_T) + rule(
      "<b>조동사 + 동사원형</b>: He can <b>ride</b> a bike. (rides ❌)<br>"
      "<b>can = be able to</b> (~할 수 있다): She can play the piano. = She is able to play the piano.<br>"
      "과거(~할 수 있었다): <b>could / was·were able to</b> · 미래(~할 수 있을 것이다): <b>will be able to</b> (will can ❌)"),
  "qs": [q("She can ____ the guitar very well.", ["play", "plays", "playing"], 0,
           "조동사 can 뒤에는 주어가 3인칭 단수여도 <b>동사원형</b> → <b>play</b>."),
         q("You will ____ swim well after this class.", ["can", "be able to", "able to"], 1,
           "조동사 두 개를 연달아 쓸 수 없으므로(will can ❌) 미래 능력은 <b>will be able to</b>.")]},
 {"tag": "2단계 · 방과 후 도서관", "title": "can · may (허가)",
  "html": comic("📚 모모와 핍이 방과 후 도서관에 왔어요", [
      ("📱", [(PANDA, "<b class=\"v\">May</b> I use this tablet PC?", "l"),
              (BEAR, "Sure, you <b class=\"v\">can</b> use it until 5:00.", "r")]),
      ("🪑", [(FOX, "<b class=\"v\">Can</b> I sit here and study?", "l"),
              (BEAR, "Yes, you <b class=\"r\">may</b> stay here quietly.", "r")]),
    ]) + look("May I ~?와 Can I ~?, 그리고 대답의 you can / you may는 어떤 뜻일까?",
      "둘 다 <b>허가(~해도 좋다 / ~해도 될까요?)</b>를 나타내요. 허가의 의미일 때는 <b>can과 may를 바꿔 쓸 수 있고</b>, may가 조금 더 정중한 표현이에요.", PANDA_T) + rule(
      "<b>허가 (~해도 좋다)</b>: <b>can = may</b><br>"
      "You <b>can / may</b> use my umbrella. · <b>Can / May</b> I ask a question?"),
  "qs": [q("After the test is over, you ____ leave the room.", ["will", "may", "would"], 1,
           "시험이 끝나면 나가도 좋다는 <b>허가</b>(~해도 좋다) → <b>may</b>."),
         q("(제가 질문 하나 해도 될까요?) ____ I ask a question?", ["May", "Will", "Do"], 0,
           "허가를 구하는 표현(~해도 될까요?) → <b>May</b> I ~?.")]},
 {"tag": "3단계 · 체험학습 전날", "title": "may · might (불확실한 추측)",
  "html": comic("☁️ 핍과 모모가 내일 현장 체험학습 날씨를 걱정해요", [
      ("🌧️", [(FOX, "Look at the dark clouds. It <b class=\"v\">may</b> rain today.", "l"),
              (PANDA_Q, "Oh no! It <b class=\"r\">might</b> be very cold tomorrow.", "r")]),
      ("🏫", [(FOX_T, "Our teacher <b class=\"v\">may not</b> be in the classroom now.", "l"),
              (PANDA, "Let's check the school website!", "r")]),
    ]) + look("2단계의 may(허가)와 여기서 나온 may / might는 뜻이 어떻게 다를까?",
      "여기서는 확실하지 않은 <b>추측(~일지도 모른다)</b>을 뜻해요. <b>might</b>는 may보다 더 약한 추측이고, 부정은 <b>may not(~이 아닐지도 모른다)</b>으로 써요.", FOX_T) + rule(
      "<b>불확실한 추측 (~일지도 모른다)</b>: <b>may</b> · 더 약한 추측: <b>might</b><br>"
      "It's cloudy. It <b>may(might)</b> rain today.<br>"
      "부정(~이 아닐지도 모른다): <b>may not</b> (He <b>may not</b> be home now.)"),
  "qs": [q("It's very cloudy. It ____ rain this afternoon.", ["can't", "may", "would"], 1,
           "구름이 많아 비가 올지도 모른다는 <b>추측</b> → <b>may</b>."),
         q("(그 이야기는 사실이 아닐지도 모른다.) That story ____ be true.", ["may not", "won't", "can"], 0,
           "~이 아닐지도 모른다는 <b>부정 추측</b> → <b>may not</b>.")]},
 {"tag": "4단계 · 시험 기간 스터디", "title": "will (예정) · 요청 표현",
  "html": comic("📝 핍과 모모가 기말고사 공부를 계획해요", [
      ("📅", [(PANDA, "I <b class=\"v\">will</b> study science tonight. I <b class=\"r\">won't</b> play games.", "l"),
              (FOX, "Good! I <b class=\"v\">will</b> review English grammar.", "r")]),
      ("📖", [(FOX, "<b class=\"v\">Could</b> you lend me your notebook?", "l"),
              (PANDA, "Of course! <b class=\"v\">Would</b> you help me with math later?", "r")]),
    ]) + look("평서문의 will / won't와 의문문 Can/Could/Will/Would you ~?는 각각 어떤 의미일까?",
      "평서문의 <b>will</b>은 <b>예정(~할 것이다)</b>, 부정은 <b>won't(= will not)</b>이에요. 의문문 <b>Can/Could/Will/Would you ~?</b>는 상대에게 부탁하는 <b>요청(~해 주시겠어요?)</b>이고, <b>Could / Would</b>가 더 정중한 표현이에요.", PANDA_T) + rule(
      "<b>will (예정 ~할 것이다)</b>: I <b>will</b> visit my grandparents. · 부정: <b>won't</b>(= will not)<br>"
      "<b>요청 (~해 주시겠어요?)</b>: <b>Can / Will you ~?</b> · 더 정중한 표현: <b>Could / Would you ~?</b><br>"
      "<b>Can(Could)</b> you close the door? · <b>Will(Would)</b> you do me a favor?"),
  "qs": [q("(나는 내일 늦지 않을 것이다.) I ____ be late tomorrow.", ["may not", "can't", "won't"], 2,
           "미래 예정의 부정(~하지 않을 것이다) → <b>won't</b>(= will not)."),
         q("<u>Could</u> you close the window? (밑줄 친 조동사의 의미는?)", ["요청", "과거 능력", "추측"], 0,
           "Could you + 동사원형 ~?은 정중한 <b>요청</b>(~해 주시겠어요?).")]},
]

final = [
 # K(0) 개념 우선 확인 | 옳은 해석 고르기 (3)
 q("He can play the guitar. (옳은 해석은?)",
   ["그는 기타를 칠 것이다.", "그는 기타를 칠 수 있다."], 1,
   "can은 능력(~할 수 있다)을 나타내요 → <b>그는 기타를 칠 수 있다.</b>", "2-1-K1 can play", "ability"),
 q("That may be true. (옳은 해석은?)",
   ["그것은 사실일 것이다.", "그것은 사실일지도 모른다."], 1,
   "may는 불확실한 추측(~일지도 모른다)을 나타내요 → <b>그것은 사실일지도 모른다.</b>", "2-1-K2 may be true", "guess"),
 q("Will you help me? (옳은 해석은?)",
   ["나를 도와줄래?", "내가 도와줄까?"], 0,
   "Will you + 동사원형 ~?은 상대에게 부탁하는 요청 표현이에요 → <b>나를 도와줄래?</b>", "2-1-K3 Will you", "request"),
 # A 밑줄 친 조동사의 의미 고르기 (4)
 q("I <u>can</u> speak Chinese. (밑줄 친 조동사의 의미는?)",
   ["능력", "허가"], 0,
   "중국어를 말할 수 있다는 <b>능력</b>을 나타내요.", "2-1-A1 can speak", "ability"),
 q("It <u>will</u> rain a lot tomorrow. (밑줄 친 조동사의 의미는?)",
   ["요청", "예정"], 1,
   "내일 비가 많이 올 것이라는 미래 <b>예정</b>을 나타내요.", "2-1-A2 will rain", "future"),
 q("After the class is over, you <u>may</u> go home. (밑줄 친 조동사의 의미는?)",
   ["허가", "추측"], 0,
   "수업이 끝나면 집에 가도 좋다는 <b>허가</b>(~해도 좋다)예요.", "2-1-A3 may go", "perm"),
 q("<u>Could</u> you take me to the subway station? (밑줄 친 조동사의 의미는?)",
   ["능력", "요청"], 1,
   "Could you ~?는 can보다 정중한 <b>요청</b>(~해 주시겠어요?)이에요.", "2-1-A4 Could you", "request"),
 # B 우리말과 일치하도록 알맞은 것 고르기 (3)
 q("(저와 결혼해 주시겠어요?) ____ you marry me?",
   ["May", "Will"], 1,
   "상대에게 정중히 요청할 때는 <b>Will</b> you ~?를 써요.", "2-1-B1 Will you", "request"),
 q("(너는 스노보드를 탈 수 있니?) ____ you ride a snowboard?",
   ["Can", "Will"], 0,
   "능력(~할 수 있니?)을 물을 때는 <b>Can</b>을 써요.", "2-1-B2 Can you", "ability"),
 q("(그는 지금 집에 없을지도 모른다.) He ____ be home now.",
   ["won't", "may not"], 1,
   "불확실한 추측의 부정(~이 아닐지도 모른다)은 <b>may not</b>이에요.", "2-1-B3 may not", "guess"),
 # C 우리말과 일치하도록 문장 완성하기 (3)
 q("(내가 너의 태블릿 PC를 사용해도 되니?) ____ your tablet PC?",
   ["May I use", "May I using", "Will I use", "May I to use"], 0,
   "허가를 구하는 의문문은 May I + 동사원형 → <b>May I use</b>.", "2-1-C1 May I use", "perm"),
 q("(나는 그의 이름을 잊지 않을 것이다.) I ____ his name.",
   ["won't forgets", "may not forget", "won't forget", "don't will forget"], 2,
   "예정의 부정(~하지 않을 것이다)은 won't + 동사원형 → <b>won't forget</b>.", "2-1-C2 won't forget", "future"),
 q("(나는 그 문제를 쉽게 풀 수 있었다.) I ____ the problem easily.",
   ["am able to solve", "was able to solved", "will be able to solve", "was able to solve"], 3,
   "과거 능력(~할 수 있었다)은 was/were able to + 동사원형 → <b>was able to solve</b>.", "2-1-C3 was able to", "pastable"),
 # M 30초 완성 map (6)
 q("(나는 수영을 할 수 있다.) I can swim. = I am ____ swim.",
   ["can to", "able to", "able"], 1,
   "능력을 나타내는 can은 be <b>able to</b>로 바꿔 쓸 수 있어요.", "2-1-M1 able to", "ability"),
 q("(나를 도와줄래?) ____ help me?",
   ["May you", "Can you to", "Can you"], 2,
   "상대에게 부탁하는 요청 표현은 <b>Can you</b> + 동사원형이에요.", "2-1-M2 Can you", "request"),
 q("(너는 그 일을 끝낼 수 있을 것이다.) You will ____ finish the work.",
   ["can", "be able to"], 1,
   "조동사 두 개를 연달아 쓸 수 없으므로(will can ❌) <b>be able to</b>를 써요.", "2-1-M3 be able to", "willable"),
 q("(그녀는 배가 고플지도 모른다.) She ____ be hungry.",
   ["may", "will", "can't"], 0,
   "불확실한 추측(~일지도 모른다)을 나타내는 조동사는 <b>may</b>예요.", "2-1-M4 may", "guess"),
 q("(제가 여기에 앉아도 될까요?) ____ I sit here? (= Can I sit here?)",
   ["Will", "May", "Would"], 1,
   "허가(~해도 될까요?)를 구할 때 Can I ~?와 바꿔 쓸 수 있는 말은 <b>May</b>예요.", "2-1-M5 May I", "perm"),
 q("(나는 내일 병원에 갈 것이다.) I ____ see a doctor tomorrow.",
   ["may", "can", "will"], 2,
   "내일 ~할 것이라는 미래 예정은 <b>will</b>로 나타내요.", "2-1-M6 will", "future"),
 # E 책 설명 예문 (1)
 q("(그는 자전거를 탈 수 있다.) He can ____ a bike.",
   ["ride", "rides", "riding"], 0,
   "조동사 뒤에는 주어가 3인칭 단수여도 항상 <b>동사원형</b> → <b>ride</b>.", "2-1-E1 can ride", "base"),
]

B = Bank("2-1")
b = B.add
# base (6)
b("base", "Jimin can ____ very fast.", ["run", "runs", "running"], 0,
  "조동사 can 뒤에는 주어가 3인칭 단수여도 <b>동사원형</b> → <b>run</b>.")
b("base", "My brother will ____ to Busan tomorrow.", ["go", "goes", "going"], 0,
  "조동사 will 뒤에는 항상 <b>동사원형</b> → <b>go</b>.")
b("base", "She may ____ tired after the long hike.", ["be", "is", "being"], 0,
  "조동사 may 뒤에는 be동사의 원형 <b>be</b>를 써요.")
b("base", "Could you ____ me your eraser?", ["lend", "lends", "to lend"], 0,
  "조동사 Could 뒤에는 to 없이 <b>동사원형</b> → <b>lend</b>.")
b("base", "Tom won't ____ late for school again.", ["be", "is", "was"], 0,
  "won't(= will not) 뒤에도 항상 <b>동사원형</b> → <b>be</b>.")
b("base", "He could ____ animals well when he was young.", ["draw", "draws", "drew"], 0,
  "과거 조동사 could 뒤에도 과거형이 아니라 <b>동사원형</b> → <b>draw</b>.")
# ability (6)
b("ability", "(그녀는 일본어를 읽을 수 있다.) She ____ read Japanese.", ["can", "may", "will"], 0,
  "능력(~할 수 있다)을 나타내는 조동사는 <b>can</b>이에요.")
b("ability", "Mina can bake cookies. = Mina ____ bake cookies.", ["is able to", "are able to", "able to"], 0,
  "3인칭 단수 주어 Mina에 맞춰 can은 <b>is able to</b>로 바꿔 써요.")
b("ability", "They can fix the computer. = They ____ fix the computer.", ["are able to", "is able to", "be able to"], 0,
  "복수 주어 They에 맞춰 can은 <b>are able to</b>로 바꿔 써요.")
b("ability", "(나는 이 무거운 상자를 들 수 없다.) I ____ lift this heavy box.", ["can't", "may not", "won't"], 0,
  "능력의 부정(~할 수 없다)은 <b>can't</b>(= cannot)예요.")
b("ability", "I can't find my keys. = I'm ____ find my keys.", ["not able to", "able not to", "not can to"], 0,
  "can't는 be <b>not able to</b>로 바꿔 쓸 수 있어요.")
b("ability", "My sister <u>can</u> skate very well. (밑줄 친 조동사의 의미는?)", ["능력", "허가", "요청"], 0,
  "스케이트를 잘 탈 수 있다는 <b>능력</b>을 나타내요.")
# pastable (5)
b("pastable", "(나는 어렸을 때 빠르게 달릴 수 있었다.) I ____ run fast when I was little.", ["could", "can", "will"], 0,
  "과거 시점(when I was little)의 능력은 <b>could</b>로 나타내요.")
b("pastable", "(우리는 어젯밤에 그 영화를 볼 수 있었다.) We ____ watch the movie last night.", ["were able to", "was able to", "are able to"], 0,
  "복수 주어 We의 과거 능력은 <b>were able to</b>예요.")
b("pastable", "(그녀는 어제 일찍 일어날 수 없었다.) She ____ get up early yesterday.", ["couldn't", "can't", "won't"], 0,
  "과거(yesterday)의 능력 부정은 <b>couldn't</b>(= was not able to)예요.")
b("pastable", "He could swim well when he was young. = He ____ swim well when he was young.", ["was able to", "were able to", "is able to"], 0,
  "단수 주어 He의 과거 능력 could는 <b>was able to</b>와 같아요.")
b("pastable", "(그들은 제시간에 기차를 탈 수 있었다.) They ____ catch the train on time.", ["were able to", "are able to", "will be able to"], 0,
  "과거 능력(~할 수 있었다) + 복수 주어 They → <b>were able to</b>.")
# willable (6)
b("willable", "(너는 곧 영어를 잘 말할 수 있을 것이다.) You ____ speak English well soon.", ["will be able to", "will can", "can will"], 0,
  "조동사 두 개를 연달아 쓸 수 없으므로(will can ❌) <b>will be able to</b>를 써요.")
b("willable", "(나는 내년 겨울에 스키를 탈 수 있을 것이다.) I ____ ski next winter.", ["will be able to", "will can", "was able to"], 0,
  "미래(next winter)의 능력(~할 수 있을 것이다)은 <b>will be able to</b>예요.")
b("willable", "(우리는 내년 여름에 제주도에 갈 수 있을 것이다.) We ____ visit Jeju next summer.", ["will be able to", "will can", "were able to"], 0,
  "미래 능력은 will can이 아니라 <b>will be able to</b>로 나타내요.")
b("willable", "(그는 내일 경기에 참가할 수 없을 것이다.) He ____ join the game tomorrow.", ["won't be able to", "won't can", "wasn't able to"], 0,
  "미래 능력의 부정(~할 수 없을 것이다)은 <b>won't be able to</b>예요.")
b("willable", "(그녀는 곧 운전할 수 있을 것이다.) She will ____ drive soon.", ["be able to", "can", "able to"], 0,
  "조동사 will 뒤에는 동사원형 be가 와야 하므로 <b>be able to</b>예요.")
b("willable", "(그들은 10분 뒤에 출발할 수 있을 것이다.) 알맞은 문장은?",
  ["They will be able to leave in ten minutes.", "They will can leave in ten minutes.", "They will able to leave in ten minutes."], 0,
  "조동사 2개 연속(will can)과 be 누락(will able to) 모두 틀려요 → <b>They will be able to leave in ten minutes.</b>")
# perm (5)
b("perm", "(제가 창문을 열어도 될까요?) ____ I open the window?", ["May", "Will", "Would"], 0,
  "허가(~해도 될까요?)를 구하는 의문문은 <b>May</b> I ~?예요.")
b("perm", "(여기에 가방을 두어도 좋다.) You ____ put your bag here.", ["may", "will", "would"], 0,
  "상대에게 허락(~해도 좋다)할 때는 <b>may</b>를 써요.")
b("perm", "(제가 당신의 연필을 빌려도 될까요?) ____ I borrow your pencil?", ["Can", "Will", "Would"], 0,
  "허가를 구할 때 <b>Can</b> I ~?(= May I ~?)를 써요.")
b("perm", "You <u>can</u> eat the cake on the table. (밑줄 친 조동사의 의미는?)", ["허가", "추측", "요청"], 0,
  "식탁 위 케이크를 먹어도 좋다는 <b>허가</b>를 나타내요.")
b("perm", "You <u>may</u> use the restroom over there. (밑줄 친 조동사의 의미는?)", ["허가", "추측", "예정"], 0,
  "화장실을 사용해도 좋다는 <b>허가</b>(~해도 좋다)예요.")
# guess (5)
b("guess", "(오늘 밤에 눈이 올지도 모른다.) It ____ snow tonight.", ["may", "can", "would"], 0,
  "불확실한 추측(~일지도 모른다)은 <b>may</b>로 나타내요.")
b("guess", "(수진이는 지금 바쁠지도 모른다.) Sujin ____ be busy right now.", ["might", "will", "can"], 0,
  "불확실한 추측(~일지도 모른다)에 약한 추측의 <b>might</b>를 써요.")
b("guess", "(이 지도는 정확하지 않을지도 모른다.) This map ____ be right.", ["may not", "won't", "can"], 0,
  "추측의 부정(~이 아닐지도 모른다)은 <b>may not</b>이에요.")
b("guess", "(민수는 오늘 파티에 오지 않을지도 모른다.) Minsu ____ come to the party today.", ["may not", "won't", "couldn't"], 0,
  "~하지 않을지도 모른다는 불확실한 부정 추측은 <b>may not</b>이에요.")
b("guess", "He <u>may</u> know the answer to this quiz. (밑줄 친 조동사의 의미는?)", ["추측", "허가", "요청"], 0,
  "답을 알고 있을지도 모른다는 불확실한 <b>추측</b>이에요.")
# future (5)
b("future", "(나는 이번 주말에 방을 청소할 것이다.) I ____ clean my room this weekend.", ["will", "may", "could"], 0,
  "앞으로의 예정(~할 것이다)은 <b>will</b>로 나타내요.")
b("future", "(우리는 내일 박물관에 갈 것이다.) We ____ go to the museum tomorrow.", ["will", "may", "can"], 0,
  "내일 일정·예정(~할 것이다)을 말할 때는 <b>will</b>을 써요.")
b("future", "(그녀는 그 비밀을 아무에게도 말하지 않을 것이다.) She ____ tell anyone the secret.", ["won't", "may not", "can't"], 0,
  "미래 예정의 부정(~하지 않을 것이다)은 <b>won't</b>(= will not)예요.")
b("future", "(그는 오늘 밤 TV를 보지 않을 것이다.) He ____ watch TV tonight.", ["won't", "may not", "couldn't"], 0,
  "미래 예정의 부정(~하지 않을 것이다)은 <b>won't</b>(= will not)예요.")
b("future", "The concert <u>will</u> start at 7:00 p.m. (밑줄 친 조동사의 의미는?)", ["예정", "요청", "허가"], 0,
  "저녁 7시에 시작할 것이라는 미래 <b>예정</b>을 나타내요.")
# request (6)
b("request", "(소금 좀 건네주시겠어요?) ____ you pass me the salt?", ["Could", "May", "Are"], 0,
  "상대에게 정중히 부탁하는 요청 표현은 <b>Could</b> you ~?예요.")
b("request", "(여기서 잠깐 기다려 주시겠어요?) ____ you wait here for a moment?", ["Would", "May", "Are"], 0,
  "will보다 정중한 요청(~해 주시겠어요?)은 <b>Would</b> you ~?예요.")
b("request", "(그 가방 좀 들어줄래?) ____ you carry that bag for me?", ["Can", "May", "Are"], 0,
  "상대에게 부탁하는 요청 표현은 <b>Can</b> you ~?예요.")
b("request", "(내일 나에게 전화해 줄래?) ____ you call me tomorrow?", ["Will", "May", "Does"], 0,
  "상대에게 부탁할 때 <b>Will</b> you ~?를 써요.")
b("request", "<u>Would</u> you speak a little more slowly? (밑줄 친 조동사의 의미는?)", ["요청", "능력", "추측"], 0,
  "Would you + 동사원형 ~?은 정중한 <b>요청</b>(~해 주시겠어요?)이에요.")
b("request", "(불 좀 꺼 주시겠어요?) 알맞은 문장은?",
  ["Could you turn off the light?", "May you turn off the light?", "Could you turning off the light?"], 0,
  "요청은 Could you + 동사원형으로 써요(May you ❌, turning ❌) → <b>Could you turn off the light?</b>")

save(sys.argv[1], "2-1", "중학영문법 클리어 2 · Chapter 2 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 2 Unit 1: can, may, will",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"능력 · 허가 · 추측 · 예정 · 요청 중 무엇인지, 시제가 현재·과거·미래인지\"</b>를 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 조동사 + 동사원형 (두 개 연속 불가: will can ❌ → will be able to ⭕) · "
     "can 능력(= be able to · 과거 could / was·were able to) · can/may 허가(~해도 좋다) · "
     "may/might 추측(~일지도 모른다 · 부정 may not) · will 예정(~할 것이다 · 부정 won't) · "
     "Can/Could/Will/Would you ~? 요청")
