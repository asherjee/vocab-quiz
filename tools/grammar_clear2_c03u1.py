# 중학영문법 클리어 2 Chapter 3 Unit 1 (to부정사의 명사적 용법) → content/grammar/clear2-c03u1.json
# 실전 20 = K3 + A4 + B4 + C3 + M4 + E2
import sys
from grammar_lib import (
    q, comic, look, rule, Bank, save,
    FOX, PANDA, BEAR, FOX_Q, FOX_T, PANDA_T, BEAR_T,
)

CONCEPTS = {
    "subj": "주어 역할 (~하는 것은) · 단수 취급",
    "it": "가주어 It ~ 진주어 to부정사 (It은 해석 X)",
    "obj": "목적어 역할 (want·hope·decide·plan + to부정사)",
    "neg": "to부정사의 부정 (not to + 동사원형)",
    "comp": "보어 역할 (be동사 + to부정사 = ~하는 것이다)",
    "wh": "의문사 + to부정사 (what·how·when·where, why ❌)",
    "should": "의문사 + to부정사 = 의문사 + 주어 + should + 동사원형",
}

steps = [
 {
  "tag": "1단계 · 동아리 홍보",
  "title": "주어 역할과 가주어 It",
  "html": comic("🎨 핍과 모모가 학교 동아리 포스터를 만들어요", [
      ("📌", [
          (FOX, '<b class="v">To learn</b> new skills <b class="r">is</b> exciting!', "l"),
          (PANDA, 'Nice! <b class="v">To visit</b> new places <b class="r">is</b> fun, too.', "r"),
      ]),
      ("💡", [
          (BEAR, 'Great, but the subject is long. Try "<b class="v">It</b> is fun <b class="v">to visit</b> new places."', "l"),
          (FOX_Q, 'Oh! So "<b class="v">It</b>" doesn\'t mean "그것"?', "r"),
      ]),
    ]) + look(
      "\"To visit new places is fun.\"에서 places가 복수인데 왜 동사가 is일까? 또 가주어 It은 어떻게 해석할까?",
      "<b>to부정사 주어</b>('새로운 곳을 방문하는 것은')는 항상 <b>단수 취급</b>해서 동사를 <b>is</b>로 써요. "
      "주어가 길면 맨 앞에 <b>가주어 It</b>을 두고 진주어(to부정사)를 뒤로 보내며, 가주어 It은 <b>'그것'으로 해석하지 않아요</b>.",
      FOX_T,
    ) + rule(
      "<b>주어 역할 (~하는 것은)</b>: to + 동사원형이 주어 자리 → <b>항상 단수 취급</b><br>"
      "To ride a bike <b>is</b> exciting. / To visit new places <b>is</b> fun.<br>"
      "<b>가주어 It ~ 진주어 to부정사</b>: To fly a kite is fun. = <b>It</b> is fun <b>to fly</b> a kite.<br>"
      "시험 point: 가주어 <b>It</b>은 형식적인 주어이므로 '그것'으로 해석하지 않는다."
    ),
  "qs": [
      q("To read English books ____ helpful.", ["is", "are"], 0, "to부정사 주어는 항상 <b>단수 취급</b> → <b>is</b>."),
      q("(그 산을 등반하는 것은 쉽지 않다.) ____ is not easy to climb the mountain.",
        ["It", "That", "There"], 0, "to부정사 진주어를 대신하는 가주어는 <b>It</b>."),
  ],
 },
 {
  "tag": "2단계 · 중간고사 계획",
  "title": "목적어 역할과 to부정사의 부정",
  "html": comic("📚 핍과 모모가 시험 공부 계획을 세워요", [
      ("📝", [
          (PANDA, 'I plan <b class="v">to study</b> in the library today.', "l"),
          (FOX, 'Good! I want <b class="v">to finish</b> my math homework.', "r"),
      ]),
      ("🎮", [
          (FOX_Q, 'Should we play a game during our break?', "l"),
          (PANDA_T, 'No! I decided <b class="r">not to play</b> games before the test.', "r"),
      ]),
    ]) + look(
      "plan, want, decide 뒤에는 어떤 형태가 왔고, 부정할 때 not은 어디에 붙었을까?",
      "<b>want, hope, decide, plan</b> 같은 동사는 <b>to부정사</b>를 목적어('~하는 것을')로 취해요. "
      "to부정사를 부정할 때는 반드시 <b>to 바로 앞</b>에 not을 붙여 <b>not to + 동사원형</b>으로 써요.",
      PANDA_T,
    ) + rule(
      "<b>목적어 역할 (~하는 것을)</b>: <b>want, hope, decide, plan</b> + to + 동사원형<br>"
      "I want <b>to eat</b> chocolate. / He plans <b>to study</b> abroad.<br>"
      "<b>to부정사의 부정</b>: <b>not + to + 동사원형</b> (to not ❌)<br>"
      "He decided <b>not to go</b> there."
    ),
  "qs": [
      q("We plan ____ a science museum this Saturday.", ["to visit", "visit"], 0,
        "plan은 목적어로 <b>to부정사</b>를 취하는 동사 → <b>to visit</b>."),
      q("(그는 늦지 않기로 결심했다.) He decided ____ late.", ["not to be", "to not be"], 0,
        "to부정사의 부정은 <b>not + to + 동사원형</b> → <b>not to be</b>."),
  ],
 },
 {
  "tag": "3단계 · 진로 상담",
  "title": "보어 역할과 쓰임 구분",
  "html": comic("🎬 진로 시간에 곰 아저씨와 장래 희망을 나눠요", [
      ("🌟", [
          (BEAR, "What is your dream, Pip?", "l"),
          (FOX, 'My dream is <b class="v">to become</b> a film director.', "r"),
      ]),
      ("🎵", [
          (PANDA, 'My goal is <b class="v">to pass</b> the music audition!', "l"),
          (BEAR, 'Great! After "<b class="r">is</b>", the to-infinitive explains the subject.', "r"),
      ]),
    ]) + look(
      "\"I want to be a singer.\"의 to be와 \"My dream is to be a singer.\"의 to be는 역할이 어떻게 다를까?",
      "want 뒤의 to be는 '~하는 것을'에 해당하는 <b>목적어</b>예요. "
      "반면 <b>be동사(is)</b> 뒤에서 주어(My dream)가 무엇인지 설명하면 '~하는 것(이다)'에 해당하는 <b>보어</b>예요.",
      BEAR_T,
    ) + rule(
      "<b>보어 역할 (~하는 것이다)</b>: 주로 <b>be동사 뒤</b>에서 주어의 내용을 보충 설명 (주어 = to부정사)<br>"
      "My goal is <b>to pass</b> the exam. / His hope is <b>to become</b> an actor.<br>"
      "<b>명사적 용법 3가지 구분</b>: 주어(~하는 것은) · 목적어(~하는 것을) · 보어(~하는 것이다)"
    ),
  "qs": [
      q("Her job is ____ math to middle school students.", ["to teach", "teach"], 0,
        "be동사(is) 뒤에서 주어를 설명하는 보어 → <b>to teach</b>."),
      q("My plan is [to join] the school band. ([ ] 안의 역할은?)", ["주어", "목적어", "보어"], 2,
        "be동사(is) 뒤에서 주어(My plan)의 내용을 설명하므로 <b>보어</b>."),
  ],
 },
 {
  "tag": "4단계 · 수학여행 준비",
  "title": "의문사 + to부정사",
  "html": comic("🎒 핍과 모모가 수학여행 짐을 싸요", [
      ("🧳", [
          (FOX_T, 'I don\'t know <b class="v">what to pack</b> for the trip.', "l"),
          (PANDA, 'Ask Mr. Bear! He knows <b class="v">where to go</b> and <b class="v">when to leave</b>.', "r"),
      ]),
      ("🗺️", [
          (BEAR, 'Let me show you <b class="v">how to pack</b> light. That means "<b class="r">how you should pack</b>"!', "l"),
          (FOX_Q, 'Can we say "<b class="r">why to go</b>" too?', "r"),
          (BEAR, 'No! Never use "<b class="r">why + to</b>"!', "l"),
      ]),
    ]) + look(
      "what·how·when·where + to부정사는 각각 어떤 뜻이고, 절로 바꾸면 어떤 조동사가 들어갈까?",
      "<b>what</b>(무엇을), <b>how</b>(어떻게), <b>when</b>(언제), <b>where</b>(어디에) + to부정사로 쓰고, "
      "<b>의문사 + 주어 + should + 동사원형</b>으로 바꿔 쓸 수 있어요. 단, <b>why + to부정사</b>는 쓰지 않아요!",
      PANDA_T,
    ) + rule(
      "<b>의문사 + to부정사</b> (문장에서 주어·목적어·보어 역할):<br>"
      "<b>how</b> to(어떻게 ~할지) · <b>when</b> to(언제 ~할지) · <b>what</b> to(무엇을 ~할지) · <b>where</b> to(어디에(서) ~할지)<br>"
      "<b>전환</b>: 의문사 + to부정사 = <b>의문사 + 주어 + should + 동사원형</b><br>"
      "I don't know <b>what to say</b>. = I don't know <b>what I should say</b>.<br>"
      "주의: <b>why + to부정사</b>는 쓰지 않는다! (why to go ❌)"
    ),
  "qs": [
      q("(이 앱을 어떻게 사용할지 알려 줘.) Please tell me ____ this app.",
        ["how to use", "what to use", "why to use"], 0, "'어떻게 ~할지' → <b>how to use</b>."),
      q("I don't know what I should wear. = I don't know ____.",
        ["what to wear", "to wear what", "how to wear"], 0,
        "「의문사 + 주어 + should + 동사원형」 → <b>what to wear</b>."),
  ],
 },
]

ROLES = ["주어", "목적어", "보어"]
final = [
 # K 개념 우선 확인 (책 섹션 0)
 q("(나는 너와 함께 가기를 원한다.) 옳은 문장은?",
   ["I want go with you.", "I want to go with you."], 1,
   "want는 목적어로 to부정사를 취하므로 <b>I want to go with you.</b>가 맞아요.",
   "3-1-K1 want to go", "obj"),
 q("(내 직업은 영어를 가르치는 것이다.) 옳은 문장은?",
   ["My job is teach English.", "My job is to teach English."], 1,
   "be동사(is) 뒤에서 주어를 설명하는 보어는 to부정사로 쓰므로 <b>My job is to teach English.</b>가 맞아요.",
   "3-1-K2 is to teach", "comp"),
 q("(무엇을 해야 할지 모르겠다.) 옳은 문장은?",
   ["I don't know what to do.", "I don't know to do what."], 0,
   "「의문사 + to부정사」 어순이므로 <b>I don't know what to do.</b>가 맞아요.",
   "3-1-K3 what to do", "wh"),
 # A 밑줄 친 to부정사의 역할
 q("It is hard [to get up early]. ([ ] 안의 to부정사 역할은?)", ROLES, 0,
   "It은 가주어이고 to get up early가 문장의 진짜 주어(진주어)이므로 <b>주어</b> 역할이에요.",
   "3-1-A1 to get up", "it"),
 q("His dream is [to become a movie star]. ([ ] 안의 to부정사 역할은?)", ROLES, 2,
   "be동사(is) 뒤에서 주어(His dream)의 내용을 보충 설명하므로 <b>보어</b> 역할이에요.",
   "3-1-A2 to become", "comp"),
 q("We hope [to see him again]. ([ ] 안의 to부정사 역할은?)", ROLES, 1,
   "동사 hope 뒤에서 '~하는 것을'에 해당하므로 <b>목적어</b> 역할이에요.",
   "3-1-A3 to see", "obj"),
 q("[To go there alone] is very dangerous. ([ ] 안의 to부정사 역할은?)", ROLES, 0,
   "동사 is 앞에서 '거기에 혼자 가는 것은'이라는 <b>주어</b> 역할을 해요.",
   "3-1-A4 To go there", "subj"),
 # B 두 문장의 의미가 같도록 바꾸기
 q("To watch sci-fi movies is interesting. 과 뜻이 같은 문장은?",
   ["It is interesting to watch sci-fi movies.",
    "That is interesting to watch sci-fi movies.",
    "It is interesting watch sci-fi movies.",
    "It are interesting to watch sci-fi movies."], 0,
   "긴 to부정사 주어는 가주어 It으로 바꾸고 진주어를 뒤에 둬요 → <b>It is interesting to watch sci-fi movies.</b>",
   "3-1-B1 It is interesting", "it"),
 q("To live without water is impossible. 과 뜻이 같은 문장은?",
   ["This is impossible to live without water.",
    "It is impossible to live without water.",
    "It is impossible to living without water.",
    "It is impossible live without water."], 1,
   "가주어 It + be동사 + 형용사 + 진주어 to부정사 → <b>It is impossible to live without water.</b>",
   "3-1-B2 It is impossible", "it"),
 q("I can't decide what I should buy. 와 뜻이 같은 문장은?",
   ["I can't decide what to buy.",
    "I can't decide what buying.",
    "I can't decide to buy what.",
    "I can't decide what should buy."], 0,
   "「의문사 + 주어 + should + 동사원형」은 「의문사 + to부정사」로 바꿔요 → <b>I can't decide what to buy.</b>",
   "3-1-B3 what to buy", "should"),
 q("Tom doesn't know how he should fix the car. 와 뜻이 같은 문장은?",
   ["Tom doesn't know how fix the car.",
    "Tom doesn't know how to fixing the car.",
    "Tom doesn't know how to fix the car.",
    "Tom doesn't know what to fix the car."], 2,
   "how he should fix → <b>how to fix</b>로 바꿔요 → <b>Tom doesn't know how to fix the car.</b>",
   "3-1-B4 how to fix", "should"),
 # C 우리말과 일치하도록 문장 완성
 q("(그녀의 꿈은 전 세계를 여행하는 것이다.) Her dream ____ around the world.",
   ["is travel", "is to travel", "to travel", "be to travel"], 1,
   "주어 Her dream(3인칭 단수)에 be동사 is + 보어 to travel → <b>is to travel</b>.",
   "3-1-C1 is to travel", "comp"),
 q("(우리는 어디에서 살지 선택할 필요가 있다.) We need to ____.",
   ["choose to where live", "choose where live", "choose where to live", "choose what to live"], 2,
   "'어디에서 살지'는 where + to부정사 → <b>choose where to live</b>.",
   "3-1-C2 choose where to live", "wh"),
 q("(그는 수업에 빠지지 않기로 결심했다.) He ____ class.",
   ["decided not to miss", "decided to not miss", "not decided to miss", "decided don't to miss"], 0,
   "결심했다(decided) + to부정사의 부정(not to + 동사원형) → <b>decided not to miss</b>.",
   "3-1-C3 decided not to miss", "neg"),
 # M 30초 완성 map
 q("It is fun to play games. 의 알맞은 해석은? (____ 재미있다.)",
   ["게임을 하는 것은", "그것은 게임을 하는 것이", "게임을 하는 것을", "게임을 하기 위해"], 0,
   "가주어 It은 해석하지 않고 진주어 to play games를 주어로 해석해요 → <b>게임을 하는 것은</b>.",
   "3-1-M1 It is fun", "it"),
 q("I want to buy new shoes. 의 알맞은 해석은? (나는 ____ 원한다.)",
   ["새 신발을 사는 것은", "새 신발을 사는 것을", "새 신발을 사는 것이다"], 1,
   "to buy new shoes가 동사 want의 목적어이므로 <b>새 신발을 사는 것을</b>로 해석해요.",
   "3-1-M2 want to buy", "obj"),
 q("Her dream is to be a singer. 의 알맞은 해석은? (그녀의 꿈은 ____이다.)",
   ["가수가 되기 위해", "가수가 되어서", "가수가 되는 것"], 2,
   "be동사(is) 뒤의 보어 역할이므로 <b>가수가 되는 것</b>(이다)로 해석해요.",
   "3-1-M3 is to be", "comp"),
 q("He showed me how I should do it. = He showed me ____ it.",
   ["what to do", "how to do", "how do", "to how do"], 1,
   "how I should do는 「의문사 + to부정사」인 <b>how to do</b>로 바꿔 쓸 수 있어요.",
   "3-1-M4 how to do", "should"),
 # E 책 설명 예문 보충
 q("(새로운 곳을 방문하는 것은 재미있다.) To visit new places ____ fun.",
   ["is", "are", "be"], 0,
   "places가 복수여도 주어는 to부정사(To visit ~)이므로 항상 단수 취급 → <b>is</b>.",
   "3-1-E1 To visit is", "subj"),
 q("(그는 거기에 가지 않기로 결심했다.) He decided ____ there.",
   ["to not go", "not to go", "doesn't to go"], 1,
   "to부정사의 부정은 to 바로 앞에 not을 붙여 <b>not to go</b>로 써요.",
   "3-1-E2 not to go", "neg"),
]

B = Bank("3-1")
b = B.add
# subj (6)
b("subj", "To learn foreign languages ____ very useful.",
  ["is", "are", "be"], 0,
  "languages가 복수여도 주어는 to부정사(To learn ~)이므로 단수 취급 → <b>is</b>.")
b("subj", "(규칙적으로 운동하는 것은 건강에 좋다.) ____ regularly is good for your health.",
  ["To exercise", "Exercise", "Exercised"], 0,
  "문장의 주어('~하는 것은') 자리에는 to부정사를 써요 → <b>To exercise</b>.")
b("subj", "To make true friends ____ time and effort.",
  ["take", "takes", "are taking"], 1,
  "to부정사 주어는 항상 단수 취급하므로 동사에 -s를 붙여요 → <b>takes</b>.")
b("subj", "(매일 일기를 쓰는 것은 쉽다.) ____ in a diary every day is easy.",
  ["Write", "To write", "Writes"], 1,
  "주어('쓰는 것은') 역할을 하려면 동사원형 앞에 to를 붙여요 → <b>To write</b>.")
b("subj", "To solve these math problems ____ not simple.",
  ["is", "are", "were"], 0,
  "problems가 복수여도 진짜 주어는 to부정사(To solve ~)이므로 단수 동사 <b>is</b>.")
b("subj", "[To keep a promise] is very important. ([ ] 안의 to부정사 역할은?)",
  ROLES, 0,
  "동사 is 앞에서 '약속을 지키는 것은'이라는 <b>주어</b> 역할을 해요.")
# it (7)
b("it", "(밤늦게 혼자 걷는 것은 안전하지 않다.) ____ is not safe to walk alone late at night.",
  ["It", "That", "There"], 0,
  "뒤의 진주어(to walk ~)를 대신하는 가주어는 <b>It</b>을 써요.")
b("it", 'It is polite ____ "thank you" to others.',
  ["say", "to say", "said"], 1,
  "가주어 It에 이어지는 진주어는 to부정사 형태로 써요 → <b>to say</b>.")
b("it", "To remember everyone's name is difficult. 와 뜻이 같은 문장은?",
  ["It is difficult to remember everyone's name.",
   "This is difficult to remember everyone's name.",
   "It is difficult remember everyone's name."], 0,
  "긴 to부정사 주어를 뒤로 보내고 주어 자리에 가주어 <b>It</b>을 써요 → <b>It is difficult to remember everyone's name.</b>")
b("it", "It is healthy ____ breakfast every morning.",
  ["eat", "to eat", "ate"], 1,
  "가주어 It + be동사 + 형용사 + 진주어 <b>to eat</b>.")
b("it", "It is important to save energy. 의 알맞은 해석은?",
  ["에너지를 절약하는 것은 중요하다.",
   "그것은 에너지를 절약하기 위해 중요하다.",
   "에너지를 절약하는 것을 중요하다."], 0,
  "가주어 It은 '그것'으로 해석하지 않고 진주어를 주어로 해석해요 → <b>에너지를 절약하는 것은 중요하다.</b>")
b("it", "(새 단어를 복습하는 것은 도움이 된다.) ____ is helpful to review new words.",
  ["This", "It", "There"], 1,
  "to부정사 진주어를 대신하는 가주어 자리는 항상 <b>It</b>.")
b("it", "It is exciting [to travel by train]. ([ ] 안의 to부정사 역할은?)",
  ROLES, 0,
  "It은 가주어이고 to travel by train이 진짜 주어이므로 <b>주어</b> 역할이에요.")
# obj (7)
b("obj", "She wants ____ a volunteer at the animal shelter.",
  ["become", "to become", "becoming"], 1,
  "want는 목적어로 to부정사를 취해요 → <b>to become</b>.")
b("obj", "We decided ____ our classroom after school.",
  ["to clean", "clean", "cleaning"], 0,
  "decide는 to부정사를 목적어로 써요 → <b>to clean</b>.")
b("obj", "He hopes ____ the basketball match tomorrow.",
  ["win", "winning", "to win"], 2,
  "hope + to부정사('~하기를 바라다') → <b>to win</b>.")
b("obj", "They plan ____ a school festival next month.",
  ["hold", "to hold", "holding"], 1,
  "plan은 목적어로 to부정사를 취해요 → <b>to hold</b>.")
b("obj", "You need ____ your umbrella today.",
  ["to bring", "bring", "brought"], 0,
  "need 뒤에서 '~할 필요가 있다'는 뜻의 목적어는 to부정사로 써요 → <b>to bring</b>.")
b("obj", "Minho plans [to bake cookies] for his sister. ([ ] 안의 to부정사 역할은?)",
  ROLES, 1,
  "동사 plans 뒤에서 '쿠키를 굽는 것을'에 해당하므로 <b>목적어</b> 역할이에요.")
b("obj", "(나는 스페인어를 배우기를 원한다.) I want ____ Spanish.",
  ["learn", "learning", "to learn"], 2,
  "want 뒤의 목적어('배우기를')는 to부정사로 써요 → <b>to learn</b>.")
# neg (6)
b("neg", "(나는 그 비밀을 말하지 않기로 약속했다.) I promised ____ the secret.",
  ["not to tell", "to not tell", "no to tell"], 0,
  "to부정사의 부정은 to 바로 앞에 not을 써요 → <b>not to tell</b>.")
b("neg", "(그녀는 패스트푸드를 먹지 않기로 결심했다.) She decided ____ fast food.",
  ["to not eat", "not to eat", "don't to eat"], 1,
  "to부정사 부정은 「not + to + 동사원형」 어순 → <b>not to eat</b>.")
b("neg", "(우리는 그 버스를 놓치지 않기를 바란다.) We hope ____ the bus.",
  ["not to miss", "to not miss", "not missing"], 0,
  "hope의 목적어 to부정사를 부정할 때는 to 앞에 not → <b>not to miss</b>.")
b("neg", "(그는 밤에 커피를 마시지 않으려고 계획한다.) He plans ____ coffee at night.",
  ["to not drink", "doesn't to drink", "not to drink"], 2,
  "to부정사의 부정은 <b>not to drink</b>로 써요.")
b("neg", "(똑같은 실수를 하지 않는 것이 중요하다.) It is important ____ the same mistake.",
  ["not to make", "to not make", "not make"], 0,
  "진주어 to부정사의 부정도 to 바로 앞에 not → <b>not to make</b>.")
b("neg", "(수업 중에 휴대폰을 보지 않기로 결심했다.) I decided ____ my phone in class.",
  ["to not check", "not to check", "didn't to check"], 1,
  "to부정사 부정은 「not + to + 동사원형」 → <b>not to check</b>.")
# comp (6)
b("comp", "My wish is ____ a famous scientist.",
  ["become", "to become", "became"], 1,
  "be동사(is) 뒤에서 주어(My wish)를 설명하는 보어는 to부정사로 써요 → <b>to become</b>.")
b("comp", "His plan is ____ Jeju Island this summer.",
  ["to visit", "visit", "visited"], 0,
  "주어(His plan) = '제주도를 방문하는 것'이므로 보어 자리에 <b>to visit</b>.")
b("comp", "Our goal is ____ ten books this year.",
  ["read", "reads", "to read"], 2,
  "be동사 뒤 보어('열 권을 읽는 것이다') → <b>to read</b>.")
b("comp", "Her hobby is [to take nature photos]. ([ ] 안의 to부정사 역할은?)",
  ROLES, 2,
  "be동사(is) 뒤에서 주어(Her hobby)가 무엇인지 설명하므로 <b>보어</b> 역할이에요.")
b("comp", "(내 임무는 화분에 물을 주는 것이다.) My duty is ____ the plants.",
  ["water", "to water", "watered"], 1,
  "be동사 뒤 보어('물을 주는 것이다') → <b>to water</b>.")
b("comp", "The best way is [to practice every day]. ([ ] 안의 to부정사 역할은?)",
  ROLES, 2,
  "be동사(is) 뒤에서 주어(The best way)의 내용을 설명하므로 <b>보어</b> 역할이에요.")
# wh (6)
b("wh", "(어디에 가방을 놓아야 할지 모르겠다.) I don't know ____ my bag.",
  ["where to put", "when to put", "what to put"], 0,
  "'어디에 ~할지'는 where + to부정사 → <b>where to put</b>.")
b("wh", "(언제 출발해야 할지 알려 주세요.) Please tell me ____.",
  ["where to leave", "when to leave", "what to leave"], 1,
  "'언제 ~할지'는 when + to부정사 → <b>when to leave</b>.")
b("wh", "(어떻게 이 문제를 풀지 가르쳐 줘.) Show me ____ this problem.",
  ["how to solve", "what to solve", "when to solve"], 0,
  "'어떻게 ~할지'는 how + to부정사 → <b>how to solve</b>.")
b("wh", "(저녁으로 무엇을 요리할지 모르겠다.) I don't know ____ for dinner.",
  ["how to cook", "what to cook", "where to cook"], 1,
  "'무엇을 ~할지'는 what + to부정사 → <b>what to cook</b>.")
b("wh", "다음 중 어법상 틀린 표현은?",
  ["what to eat", "how to swim", "why to study", "where to stay"], 2,
  "what·how·when·where는 to부정사와 함께 쓰지만, <b>why to study</b>처럼 「why + to부정사」는 쓰지 않아요.")
b("wh", "(그는 자전거 타는 법을 배웠다.) He learned ____ a bike.",
  ["how to ride", "to ride how", "why to ride"], 0,
  "'어떻게 ~하는지(타는 법)'는 「의문사 + to부정사」 어순으로 <b>how to ride</b>.")
# should (6)
b("should", "I don't know where I should go. = I don't know ____.",
  ["where to go", "what to go", "where go"], 0,
  "where I should go → 「의문사 + to부정사」인 <b>where to go</b>.")
b("should", "She asked me when she should start. = She asked me ____.",
  ["when start", "when to start", "how to start"], 1,
  "when she should start → <b>when to start</b>.")
b("should", "Tell me what I should bring. 와 뜻이 같은 문장은?",
  ["Tell me what to bring.",
   "Tell me what bringing.",
   "Tell me to bring what."], 0,
  "what I should bring을 「의문사 + to부정사」로 바꾸면 <b>Tell me what to bring.</b>")
b("should", "We didn't know how we should get there. = We didn't know ____ there.",
  ["how get", "what to get", "how to get"], 2,
  "how we should get → <b>how to get</b>.")
b("should", "I'm not sure what to write. 와 뜻이 같은 문장은?",
  ["I'm not sure what I should write.",
   "I'm not sure what should I write.",
   "I'm not sure I what should write."], 0,
  "「의문사 + to부정사」는 「의문사 + 주어 + should + 동사원형」으로 바꿔요 → <b>I'm not sure what I should write.</b>")
b("should", "He told us where to sit. = He told us ____.",
  ["where should we sit", "where we should sit", "where we sit should"], 1,
  "where to sit을 절로 바꾸면 「의문사 + 주어 + should + 동사원형」 어순 → <b>where we should sit</b>.")

save(
    sys.argv[1],
    "3-1",
    "중학영문법 클리어 2 · Chapter 3 Unit 1",
    "중학영문법클리어2.pdf (Google Drive) Chapter 3 Unit 1: to부정사의 명사적 용법",
    CONCEPTS,
    "이제 책 문제를 섞어서 풀어요. 먼저 to부정사가 문장에서 <b>주어·목적어·보어</b> 중 어떤 역할인지, "
    "<b>가주어 It</b>이나 <b>not to</b>, <b>의문사 + to부정사</b> 규칙이 적용되는지 확인해 보세요. 답을 고르면 바로 해설이 나와요.",
    steps,
    final,
    B.items,
    "⭐ <b>정리</b> · to부정사 명사적 용법: 주어(~하는 것은 · 단수 취급) / 가주어 It ~ 진주어 to부정사(It은 해석 X) · "
    "목적어(want·hope·decide·plan + to부정사) · 부정(not to + 동사원형) · 보어(be동사 + to부정사) · "
    "의문사 + to부정사(what·how·when·where, why ❌) = 의문사 + 주어 + should + 동사원형",
)
