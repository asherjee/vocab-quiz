# 중학영문법 클리어 2 Chapter 6 Unit 2 (수동태의 여러 가지 형태) → content/grammar/clear2-c06u2.json
# 실전 20 = K2 + A4 + B3 + C4 + M3 + E4
import sys
from grammar_lib import (
    q, comic, look, rule, Bank, save,
    FOX, PANDA, BEAR, PANDA_Q, FOX_T, PANDA_T, BEAR_T,
)

CONCEPTS = {
    "neg": "수동태 부정문: be동사 + not + p.p. (didn't ❌)",
    "ynq": "수동태 의문문: Be동사 + 주어 + p.p. ~?",
    "whq": "의문사가 있는 수동태 의문문: 의문사 + be동사 + 주어 + p.p. ~?",
    "agree": "수동태 be동사 수·시제 일치 (is/are · was/were)",
    "modal": "조동사가 있는 수동태: 조동사 + be + p.p. (be 빠뜨림 주의)",
    "modalneg": "조동사 수동태 부정문: 조동사 + not + be + p.p.",
}

steps = [
 {
  "tag": "1단계 · 미술관 현장학습",
  "title": "수동태의 부정문",
  "html": comic("🖼️ 핍과 모모가 미술관 현장학습에 왔어요", [
      ("🎨", [
          (FOX, "Look! This painting <b class=\"v\">was not painted</b> by Picasso.", "l"),
          (PANDA_Q, "Really? I thought it was his work!", "r"),
      ]),
      ("🎟️", [
          (BEAR, "Also, these tickets <b class=\"r\">aren't sold</b> online. You can buy them here.", "l"),
          (PANDA, "Good thing we came early!", "r"),
      ]),
  ]) + look(
      "수동태를 부정할 때 didn't painted 가 아니라 was not painted 라고 쓴 이유는?",
      "수동태에는 <b>be동사</b>가 들어 있으므로 be동사 부정문처럼 <b>be동사 바로 뒤에 not</b>을 붙여요. 뒤의 동사는 그대로 <b>과거분사(p.p.)</b>를 씁니다.",
      FOX_T,
  ) + rule(
      "<b>수동태 부정문</b> = 주어 + <b>be동사 + not + p.p.</b><br>"
      "줄임말: isn't / aren't / wasn't / weren't + p.p. (didn't + p.p. ❌)<br>"
      "예: Rome <b>was not built</b> in a day. / These pictures <b>were not painted</b> by Picasso."
  ),
  "qs": [
      q("This bridge ____ built in 1990.", ["was not", "did not"], 0,
        "수동태 부정문은 <b>be동사 + not + p.p.</b> → <b>was not</b> built."),
      q("These posters ____ made by our club.", ["weren't", "wasn't"], 0,
        "주어 These posters가 복수이므로 복수 be동사 부정 → <b>weren't</b> made."),
  ],
 },
 {
  "tag": "2단계 · 사진 동아리 전시회",
  "title": "수동태의 의문문",
  "html": comic("📷 핍과 모모가 사진 동아리 전시회를 구경해요", [
      ("📸", [
          (PANDA, "<b class=\"v\">Were</b> these photos <b class=\"v\">taken</b> by you, Pip?", "l"),
          (FOX, "Yes, they were! I took them in Busan.", "r"),
      ]),
      ("🖼️", [
          (BEAR, "Nice shot! <b class=\"r\">Was</b> this photo <b class=\"r\">edited</b> on a computer?", "l"),
          (FOX, "No, it wasn't!", "r"),
      ]),
  ]) + look(
      "Did these photos taken...? 이 아니라 Were these photos taken...? 으로 물은 이유는?",
      "수동태는 be동사 문장이므로 <b>be동사를 주어 앞으로</b> 빼면 의문문이 됩니다. 주어의 <b>수(단수/복수)와 시제</b>에 맞춰 Is/Are/Was/Were를 골라요.",
      PANDA_T,
  ) + rule(
      "<b>수동태 의문문</b> = <b>Be동사 + 주어 + p.p. ~?</b><br>"
      "대답: Yes, 주어 + be동사. / No, 주어 + be동사 + not.<br>"
      "단수 주어 → Is / Was · 복수 주어 → Are / Were (Did + 주어 + p.p. ❌)"
  ),
  "qs": [
      q("____ this novel written by a Korean writer?", ["Was", "Did"], 0,
        "과거분사 written이 쓰인 수동태 의문문 → <b>Was</b>."),
      q("____ the invitations sent yesterday?", ["Was", "Were"], 1,
        "주어 the invitations가 복수이므로 복수 과거 be동사 → <b>Were</b>."),
  ],
 },
 {
  "tag": "3단계 · 과학 체험 교실",
  "title": "의문사가 있는 수동태 의문문",
  "html": comic("🧪 곰 아저씨와 과학 체험 교실에서 이야기해요", [
      ("🧀", [
          (FOX_T, "<b class=\"v\">How is</b> cheese <b class=\"v\">made</b>?", "l"),
          (BEAR, "It's made from milk. Let's check the steps together.", "r"),
      ]),
      ("🪟", [
          (PANDA_Q, "Wait—<b class=\"r\">why was</b> the lab window <b class=\"r\">opened</b>?", "l"),
          (BEAR, "I opened it for fresh air.", "r"),
      ]),
  ]) + look(
      "When, How, Why 같은 의문사가 들어가면 문장 어순은 어떻게 되나요?",
      "<b>의문사</b>를 맨 앞에 두고, 그 뒤에 그대로 <b>be동사 + 주어 + p.p.</b> 순서로 이어 붙이면 됩니다.",
      FOX_T,
  ) + rule(
      "<b>의문사가 있는 수동태 의문문</b> = <b>의문사 + be동사 + 주어 + p.p. ~?</b><br>"
      "예: <b>When were</b> these photos <b>taken</b> by Lucy?<br>"
      "<b>How is</b> cheese <b>made</b>? / <b>Why was</b> the window <b>opened</b>?"
  ),
  "qs": [
      q("When ____ this school built?", ["did", "was"], 1,
        "의문사 뒤에는 <b>be동사 + 주어 + p.p.</b> → When <b>was</b> this school built?"),
      q("(그 영화는 어디에서 촬영되었니?) ____", [
          "Where was the movie filmed?",
          "Where did the movie filmed?",
          "Where the movie was filmed?",
      ], 0, "어순은 <b>의문사(Where) + be동사(was) + 주어 + p.p.(filmed)</b> → <b>Where was the movie filmed?</b>"),
  ],
 },
 {
  "tag": "4단계 · 학교 환경 캠페인",
  "title": "조동사가 있는 수동태",
  "html": comic("♻️ 핍, 모모, 곰 아저씨가 환경 캠페인을 준비해요", [
      ("🧴", [
          (BEAR, "Plastic bottles <b class=\"v\">can be recycled</b>. Put them in this bin.", "l"),
          (FOX, "Got it! The rules <b class=\"v\">must be followed</b> by everyone.", "r"),
      ]),
      ("⚠️", [
          (PANDA, "And food waste <b class=\"r\">should not be thrown</b> in the recycling bin!", "l"),
          (BEAR, "Right! Never drop <b class=\"v\">be</b> before the past participle.", "r"),
      ]),
  ]) + look(
      "can recycled 나 should not thrown 이 틀린 이유는 무엇일까요?",
      "조동사 뒤에는 반드시 <b>동사원형</b>이 와야 하므로 수동태의 be동사를 원형 <b>be</b>로 꼭 써야 해요. 시험에서 <b>be를 빠뜨리는 실수</b>가 가장 많습니다!",
      BEAR_T,
  ) + rule(
      "<b>조동사가 있는 수동태</b> = <b>조동사 + be + p.p.</b> (can / will / must / should / may)<br>"
      "<b>조동사 수동태 부정문</b> = <b>조동사 + not + be + p.p.</b><br>"
      "시험 point: be 빠뜨림 주의! (can recycled ❌ → <b>can be recycled</b> ⭕)"
  ),
  "qs": [
      q("This report ____ by Friday.", ["must be finished", "must finished"], 0,
        "조동사 수동태는 <b>조동사 + be + p.p.</b> → <b>must be finished</b>."),
      q("Cameras ____ inside the gallery.", ["may not used", "may not be used"], 1,
        "조동사 수동태 부정문은 <b>조동사 + not + be + p.p.</b> → <b>may not be used</b>."),
  ],
 },
]

final = [
 # K 개념 우선 확인 (2)
 q("(그 경기는 취소되지 않았다.) 옳은 문장을 고르세요.",
   ["The game did not cancel.", "The game was not canceled."], 1,
   "경기가 취소되는 대상이므로 수동태 부정문 <b>be동사 + not + p.p.</b> → <b>The game was not canceled.</b>",
   "6-2-K1 canceled", "neg"),
 q("(약속은 지켜져야만 한다.) 옳은 문장을 고르세요.",
   ["Promises should kept.", "Promises should be kept."], 1,
   "조동사가 있는 수동태는 <b>조동사 + be + p.p.</b>(be 빠뜨림 주의) → <b>Promises should be kept.</b>",
   "6-2-K2 promises", "modal"),
 # A 괄호 안에서 알맞은 것 고르기 (4)
 q("When ____ the cake baked?", ["did", "was"], 1,
   "과거분사 baked가 쓰인 수동태 의문문이므로 의문사 뒤에 be동사 → <b>was</b>.",
   "6-2-A1 cake", "whq"),
 q("____ the movie ticket bought by him?", ["Was", "Were"], 0,
   "주어 the movie ticket이 단수이므로 단수 과거 be동사 → <b>Was</b>.",
   "6-2-A2 ticket", "agree"),
 q("The classroom ____ every day.", ["should cleaned", "should be cleaned"], 1,
   "조동사가 있는 수동태는 <b>조동사 + be + p.p.</b> → <b>should be cleaned</b>.",
   "6-2-A3 classroom", "modal"),
 q("The essay ____ written by Paul.", ["didn't", "wasn't"], 1,
   "과거분사 written이 쓰인 수동태 부정문은 be동사 + not → <b>wasn't</b>.",
   "6-2-A4 essay", "neg"),
 # B 수동태로 바꿔 쓰기 (줄임말) (3)
 q("수동태로 바꾼 문장(줄임말): I didn't make the chocolate. → ____", [
     "The chocolate didn't made by me.",
     "The chocolate wasn't made by me.",
     "The chocolate weren't made by me.",
     "The chocolate wasn't make by me.",
 ], 1, "단수 주어의 과거 수동태 부정문은 <b>wasn't + p.p.(made)</b> → <b>The chocolate wasn't made by me.</b>",
   "6-2-B1 chocolate", "neg"),
 q("수동태로 바꾼 문장: Did you write the report? → ____", [
     "Was the report written by you?",
     "Did the report written by you?",
     "Were the report written by you?",
     "Was the report wrote by you?",
 ], 0, "단수 주어의 과거 수동태 의문문은 <b>Was + 주어 + p.p.(written)</b> → <b>Was the report written by you?</b>",
   "6-2-B2 report", "ynq"),
 q("수동태로 바꾼 문장(줄임말): People should not break the law. → ____", [
     "The law shouldn't broken.",
     "The law didn't be broken.",
     "The law shouldn't be broken.",
     "The law shouldn't be broke.",
 ], 2, "조동사 수동태 부정문은 <b>조동사 + not + be + p.p.(broken)</b> → <b>The law shouldn't be broken.</b>",
   "6-2-B3 law", "modalneg"),
 # C 우리말과 일치하도록 문장 완성하기 (4)
 q("(네 자전거는 Jack이 고칠 수 있어.) Your bike ____ by Jack.", [
     "can fixed",
     "can be fixed",
     "is can fixed",
     "can be fix",
 ], 1, "조동사 can이 있는 수동태는 <b>can + be + p.p.(fixed)</b> → <b>can be fixed</b>.",
   "6-2-C1 bike", "modal"),
 q("(그 도둑은 경찰에게 잡혔니?) ____", [
     "Did the thief caught by the police?",
     "Was the thief catch by the police?",
     "Was the thief caught by the police?",
     "Were the thief caught by the police?",
 ], 2, "단수 주어의 과거 수동태 의문문은 <b>Was + 주어 + p.p.(caught)</b> → <b>Was the thief caught by the police?</b>",
   "6-2-C2 thief", "ynq"),
 q("(그 옷은 차가운 물에서 세탁되어야 한다.) The clothes ____ in cold water.", [
     "must washed",
     "must be wash",
     "are must washed",
     "must be washed",
 ], 3, "조동사 must가 있는 수동태는 <b>must + be + p.p.(washed)</b> → <b>must be washed</b>.",
   "6-2-C3 clothes", "modal"),
 q("(텔레비전은 언제 발명되었나요?) ____", [
     "When did the television invented?",
     "When was the television invented?",
     "When the television was invented?",
     "When was invented the television?",
 ], 1, "의문사가 있는 수동태 의문문은 <b>의문사 + be동사 + 주어 + p.p.</b> → <b>When was the television invented?</b>",
   "6-2-C4 television", "whq"),
 # M 30초 완성 map (3)
 q("수동태로 바꾼 문장: Tom didn't break the window. → The window ____ by Tom.", [
     "was not broken",
     "did not broken",
     "was not broke",
     "were not broken",
 ], 0, "단수 주어의 과거 수동태 부정문은 <b>was not + p.p.(broken)</b> → <b>was not broken</b>.",
   "6-2-M1 window", "neg"),
 q("수동태로 바꾼 문장: Did Tom break the window? → ____ by Tom?", [
     "Did the window broken",
     "Was the window broke",
     "Was the window broken",
     "Were the window broken",
 ], 2, "과거 수동태 의문문은 <b>Was + 주어 + p.p.(broken)</b> → <b>Was the window broken</b>.",
   "6-2-M2 windowq", "ynq"),
 q("Milk ____ in the refrigerator.", ["should kept", "should be kept"], 1,
   "조동사가 있는 수동태는 <b>조동사 + be + p.p.</b> → <b>should be kept</b>.",
   "6-2-M3 milk", "modal"),
 # E 책 설명 예문 (4)
 q("(치즈는 어떻게 만들어지니?) ____", [
     "How does cheese made?",
     "How cheese is made?",
     "How is cheese made?",
     "How is cheese make?",
 ], 2, "의문사가 있는 수동태 의문문은 <b>의문사 + be동사 + 주어 + p.p.</b> → <b>How is cheese made?</b>",
   "6-2-E1 cheese", "whq"),
 q("The tickets ____ sold on the website.", ["isn't", "aren't", "don't"], 1,
   "주어 The tickets가 복수인 수동태 부정문이므로 복수 be동사 → <b>aren't</b>.",
   "6-2-E2 tickets", "agree"),
 q("____ these photos taken by Lucy?", ["Was", "Were", "Did"], 1,
   "주어 these photos가 복수인 과거 수동태 의문문이므로 복수 be동사 → <b>Were</b>.",
   "6-2-E3 photos", "agree"),
 q("This opportunity ____.", [
     "should not missed",
     "not should be missed",
     "should not be missed",
     "does not be missed",
 ], 2, "조동사 수동태 부정문은 <b>조동사 + not + be + p.p.</b> → <b>should not be missed</b>.",
   "6-2-E4 opportunity", "modalneg"),
]

B = Bank("6-2")
b = B.add
# neg (8)
b("neg", "This classroom ____ used on weekends.", ["isn't", "doesn't"], 0,
  "수동태 부정문은 <b>be동사 + not + p.p.</b> → <b>isn't</b> used.")
b("neg", "The letter ____ sent yesterday.", ["didn't", "wasn't"], 1,
  "과거분사 sent가 쓰인 수동태 부정문이므로 <b>wasn't</b>.")
b("neg", "These cookies ____ baked by my sister.", ["weren't", "didn't"], 0,
  "수동태 부정문은 didn't가 아니라 be동사 + not → <b>weren't</b>.")
b("neg", "My wallet ____ found in the gym.", ["did not", "was not"], 1,
  "수동태 부정문은 <b>be동사 + not + p.p.</b> → <b>was not</b> found.")
b("neg", "English ____ spoken in every country.", ["doesn't", "isn't"], 1,
  "과거분사 spoken 앞에는 be동사 부정 → <b>isn't</b>.")
b("neg", "The stadium ____ finished last month.", ["wasn't", "didn't"], 0,
  "수동태 부정문은 <b>wasn't + p.p.(finished)</b> → <b>wasn't</b>.")
b("neg", "The school trip ____ delayed because of the rain.", ["did not", "was not"], 1,
  "수학여행이 연기되는 대상이므로 수동태 부정문 → <b>was not</b> delayed.")
b("neg", "Those songs ____ written by our band.", ["didn't", "weren't"], 1,
  "복수 주어 Those songs의 과거 수동태 부정문 → <b>weren't</b> written.")
# ynq (7)
b("ynq", "____ this poster designed by Mina?", ["Was", "Did"], 0,
  "과거분사 designed가 쓰인 수동태 의문문 → <b>Was</b>.")
b("ynq", "____ rice grown in this region?", ["Does", "Is"], 1,
  "현재 수동태 의문문은 <b>Be동사 + 주어 + p.p.</b> → <b>Is</b>.")
b("ynq", "____ the lost dog found near the park?", ["Did", "Was"], 1,
  "과거분사 found가 쓰인 수동태 의문문 → <b>Was</b>.")
b("ynq", "____ these uniforms made in Korea?", ["Were", "Did"], 0,
  "수동태 의문문은 Did가 아니라 be동사로 시작 → <b>Were</b>.")
b("ynq", "____ the package delivered this morning?", ["Did", "Was"], 1,
  "택배가 배달되었는지 묻는 수동태 의문문 → <b>Was</b>.")
b("ynq", "____ all the students invited to the festival?", ["Were", "Did"], 0,
  "학생들이 초대받았는지 묻는 수동태 의문문 → <b>Were</b>.")
b("ynq", "수동태 의문문으로 옳은 것은?", [
    "Was the email sent by Jason?",
    "Did the email sent by Jason?",
    "Was the email send by Jason?",
], 0, "수동태 의문문은 <b>Be동사 + 주어 + p.p.(sent)</b> → <b>Was the email sent by Jason?</b>")
# whq (7)
b("whq", "When ____ this temple built?", ["did", "was"], 1,
  "의문사가 있는 수동태 의문문은 <b>의문사 + be동사 + 주어 + p.p.</b> → <b>was</b>.")
b("whq", "Where ____ these apples grown?", ["are", "do"], 0,
  "현재 수동태 의문문이므로 의문사 뒤에 be동사 → <b>are</b>.")
b("whq", "How ____ paper made from trees?", ["does", "is"], 1,
  "수동태 의문문은 does가 아니라 be동사 → <b>is</b>.")
b("whq", "Why ____ the statue moved to the museum?", ["was", "did"], 0,
  "과거분사 moved가 쓰인 수동태 의문문 → <b>was</b>.")
b("whq", "When ____ the first smartphone invented?", ["did", "was"], 1,
  "과거 수동태 의문문은 <b>When + was + 주어 + p.p.</b> → <b>was</b>.")
b("whq", "(이 그림은 어디에서 발견되었니?) ____", [
    "Where this painting was found?",
    "Where was this painting found?",
    "Where did this painting found?",
], 1, "어순은 <b>의문사(Where) + be동사(was) + 주어 + p.p.(found)</b> → <b>Where was this painting found?</b>")
b("whq", "(이 주스는 어떻게 만들어지니?) ____", [
    "How is this juice made?",
    "How does this juice made?",
    "How this juice is made?",
], 0, "어순은 <b>의문사(How) + be동사(is) + 주어 + p.p.(made)</b> → <b>How is this juice made?</b>")
# agree (7)
b("agree", "____ these chairs painted by the students?", ["Was", "Were"], 1,
  "주어 these chairs가 복수이므로 복수 과거 be동사 → <b>Were</b>.")
b("agree", "____ the broken desk fixed yesterday?", ["Was", "Were"], 0,
  "주어 the broken desk가 단수이므로 단수 과거 be동사 → <b>Was</b>.")
b("agree", "The windows ____ cleaned last week.", ["wasn't", "weren't"], 1,
  "주어 The windows가 복수이므로 복수 과거 be동사 → <b>weren't</b>.")
b("agree", "This snack ____ sold at our school store.", ["isn't", "aren't"], 0,
  "주어 This snack이 단수이므로 단수 현재 be동사 → <b>isn't</b>.")
b("agree", "When ____ those bridges built?", ["was", "were"], 1,
  "주어 those bridges가 복수이므로 복수 과거 be동사 → <b>were</b>.")
b("agree", "____ fresh vegetables delivered here every morning?", ["Is", "Are"], 1,
  "주어 fresh vegetables가 복수이므로 복수 현재 be동사 → <b>Are</b>.")
b("agree", "The museum guide ____ written in English.", ["isn't", "aren't"], 0,
  "주어 The museum guide가 단수이므로 단수 현재 be동사 → <b>isn't</b>.")
# modal (8)
b("modal", "The science project ____ by Monday.", ["must be completed", "must completed"], 0,
  "조동사 must 뒤에는 <b>be + p.p.</b> → <b>must be completed</b>.")
b("modal", "This math problem ____ easily.", ["can solved", "can be solved"], 1,
  "조동사 수동태는 <b>can + be + p.p.(solved)</b> → <b>can be solved</b>.")
b("modal", "Library books ____ on time.", ["should be returned", "should returned"], 0,
  "조동사 should 뒤에는 <b>be + p.p.</b> → <b>should be returned</b>.")
b("modal", "Wild animals ____ by everyone.", ["must protected", "must be protected", "must be protect"], 1,
  "조동사 수동태는 <b>must + be + p.p.(protected)</b> → <b>must be protected</b>.")
b("modal", "The test results ____ tomorrow morning.", ["will announced", "will be announced"], 1,
  "미래 조동사 수동태는 <b>will + be + p.p.</b> → <b>will be announced</b>.")
b("modal", "Empty boxes ____ for art class.", ["can be reused", "can reused"], 0,
  "조동사 can이 있는 수동태는 <b>can + be + p.p.</b> → <b>can be reused</b>.")
b("modal", "Your seat belt ____ during the flight.", ["should worn", "should be worn", "should be wear"], 1,
  "조동사 수동태는 <b>should + be + p.p.(worn)</b> → <b>should be worn</b>.")
b("modal", "The new gym ____ next month.", ["will be opened", "will opened"], 0,
  "조동사 will 뒤에는 <b>be + p.p.</b> → <b>will be opened</b>.")
# modalneg (7)
b("modalneg", "Trash ____ in the park.", ["should not be left", "should not left"], 0,
  "조동사 수동태 부정문은 <b>조동사 + not + be + p.p.</b> → <b>should not be left</b>.")
b("modalneg", "This secret ____ with anyone.", ["must not shared", "must not be shared"], 1,
  "조동사 수동태 부정문은 <b>must not + be + p.p.</b> → <b>must not be shared</b>.")
b("modalneg", "Phones ____ during the exam.", ["may not be used", "may not used", "not may be used"], 0,
  "조동사 수동태 부정문은 <b>may not + be + p.p.</b> → <b>may not be used</b>.")
b("modalneg", "The stars ____ on a cloudy night.", ["can't seen", "can't be seen"], 1,
  "조동사 can't 뒤에는 <b>be + p.p.(seen)</b> → <b>can't be seen</b>.")
b("modalneg", "Safety warnings ____ by anyone.", ["shouldn't ignored", "shouldn't be ignored"], 1,
  "조동사 수동태 부정문은 <b>shouldn't + be + p.p.</b> → <b>shouldn't be ignored</b>.")
b("modalneg", "That heavy box ____ by one person.", ["cannot be lifted", "cannot lifted", "not can be lifted"], 0,
  "조동사 수동태 부정문은 <b>cannot + be + p.p.</b> → <b>cannot be lifted</b>.")
b("modalneg", "The old house ____ next week.", ["won't be painted", "won't painted"], 0,
  "미래 조동사 수동태 부정문은 <b>won't + be + p.p.</b> → <b>won't be painted</b>.")

save(
    sys.argv[1],
    "6-2",
    "중학영문법 클리어 2 · Chapter 6 Unit 2",
    "중학영문법클리어2.pdf (Google Drive) Chapter 6 Unit 2: 수동태의 여러 가지 형태",
    CONCEPTS,
    "이제 책 문제를 섞어서 풀어 보세요. 먼저 <b>\"부정문인지, 의문문인지, 조동사가 있는지\"</b>와 <b>주어의 수·시제</b>를 확인하세요. 답을 고르면 바로 해설이 나옵니다.",
    steps,
    final,
    B.items,
    "⭐ <b>정리</b> · 수동태 부정문 <b>be + not + p.p.</b> · 수동태 의문문 <b>Be + 주어 + p.p. ~?</b> · "
    "의문사 의문문 <b>의문사 + be + 주어 + p.p. ~?</b> · 조동사 수동태 <b>조동사 + (not) + be + p.p.</b> (be 빠뜨림 주의!)",
)
