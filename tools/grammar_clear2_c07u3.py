# 중학영문법 클리어 2 Chapter 7 Unit 3 (재귀대명사) → content/grammar/clear2-c07u3.json
# 실전 20 = K2 + A5 + B5 + C4 + M3 + E1 (연습문제 19개 + 책 설명 예문 1개)
import sys
from grammar_lib import (
    q, comic, look, rule, Bank, save,
    FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T, BEAR_T,
)

CONCEPTS = {
    "form": "재귀대명사 형태·인칭 일치 (-self / -selves)",
    "obj": "목적어 용법 (주어 = 목적어 → 재귀대명사)",
    "other": "목적격 vs 재귀대명사 (주어 ≠ 목적어 → 일반 목적격)",
    "verbs": "자주 쓰이는 동사 (cut · burn · hurt · dress oneself)",
    "emph": "강조 용법 (강조하는 말 뒤 또는 문장 맨 뒤)",
    "omit": "생략 구분 (강조 = 생략 가능 / 목적어 = 생략 불가)",
    "bytalk": "관용 표현 ① by oneself (혼자서) · talk to oneself (혼잣말하다)",
    "enjoy": "관용 표현 ② enjoy oneself · help oneself to · make oneself at home",
}

steps = [
 {"tag": "1단계 · 동아리 첫 모임", "title": "재귀대명사의 형태와 인칭 일치",
  "html": comic("🎬 곰 아저씨 선생님과 영화 동아리 첫 모임", [
      ("👋", [
          (BEAR, "Welcome, everyone! Please introduce <b class=\"v\">yourselves</b>.", "l"),
          (FOX, "Hi! I'm Pip. I should push <b class=\"v\">myself</b> this term.", "r"),
      ]),
      ("📸", [
          (PANDA, "Look at that poster! Minho drew it <b class=\"v\">himself</b>.", "l"),
          (FOX_Q, "Wait, is it <b class=\"r\">himself</b>, not hisself?", "r"),
      ]),
      ("💡", [
          (BEAR, "Right! And for 'they', we say <b class=\"v\">themselves</b>, not theirselves.", "l"),
          (PANDA, "Got it! And 'we' becomes <b class=\"v\">ourselves</b>.", "r"),
      ]),
    ]) + look("myself·ourselves는 소유격에 붙고, himself·themselves는 목적격에 붙네? 단수·복수 차이는?",
      "1·2인칭은 <b>소유격</b>(my, your, our)에, 3인칭은 <b>목적격</b>(him, her, it, them)에 붙어요. "
      "단수는 <b>-self</b>, 복수는 <b>-selves</b>를 써요. 특히 you는 한 명이면 <b>yourself</b>, 여러 명이면 <b>yourselves</b>로 달라져요.", PANDA_T) + rule(
      "재귀대명사 = 인칭대명사의 소유격·목적격 + <b>-self / -selves</b> (‘~ 자신’)<br>"
      "<b>단수 (-self)</b>: I → myself · you → yourself · he → himself · she → herself · it → itself<br>"
      "<b>복수 (-selves)</b>: we → ourselves · you → yourselves · they → themselves<br>"
      "주의: hisself ❌ → <b>himself</b> · theirselves ❌ → <b>themselves</b>"),
  "qs": [
      q("The students prepared the stage ____.", ["themselves", "theirselves", "themself"], 0,
        "복수 3인칭(they)은 목적격 them + -selves → <b>themselves</b>."),
      q("Boys and girls, please take care of ____.", ["yourself", "yourselves"], 1,
        "Boys and girls(여러 명)를 가리키는 you의 복수형은 <b>yourselves</b>."),
  ]},
 {"tag": "2단계 · 조리 실습실", "title": "목적어 용법과 자주 쓰이는 동사",
  "html": comic("🍳 가정 시간, 모모와 핍이 요리를 연습해요", [
      ("🤝", [
          (FOX, "Momo, let me introduce <b class=\"r\">him</b>. This is my cousin.", "l"),
          (PANDA, "Hi! I already introduced <b class=\"v\">myself</b> to the new teacher.", "r"),
      ]),
      ("🔪", [
          (FOX_Q, "Ouch! I almost <b class=\"v\">cut myself</b> with the knife!", "l"),
          (BEAR_Q, "Be careful! Don't <b class=\"v\">burn yourself</b> on the hot pan either.", "r"),
      ]),
      ("🩹", [
          (PANDA, "My little brother can <b class=\"v\">dress himself</b> now, so he helps me cook.", "l"),
          (BEAR, "Good! Just make sure he doesn't <b class=\"v\">hurt himself</b>.", "r"),
      ]),
    ]) + look("introduce him과 introduce myself는 왜 목적어 형태가 다를까?",
      "주어와 목적어가 <b>다른 대상</b>이면 일반 목적격(him)을, 주어와 목적어가 <b>같은 대상</b>이면 재귀대명사(myself)를 써요. "
      "cut·burn·hurt·dress처럼 동작이 자기 자신에게 돌아오는 동사와 자주 함께 쓰여요.", FOX_T) + rule(
      "<b>목적어 용법</b>: 주어 = 목적어일 때 동사·전치사의 목적어로 재귀대명사 사용<br>"
      "Peter introduced <b>him</b>. (Peter ≠ him) vs. Peter introduced <b>himself</b>. (Peter = himself)<br>"
      "<b>자주 쓰이는 동사</b>: cut oneself (베다) · burn oneself (데다, 화상을 입다) · hurt oneself (다치다) · dress oneself (옷을 입다)"),
  "qs": [
      q("I looked at ____ in the mirror before the presentation.", ["me", "myself"], 1,
        "주어(I)와 전치사 at의 목적어가 같은 대상이므로 <b>myself</b>."),
      q("I met Minji at the library and invited ____ to my study group.", ["her", "herself"], 0,
        "주어(I)와 목적어(Minji)가 다른 대상이므로 일반 목적격 <b>her</b>."),
  ]},
 {"tag": "3단계 · 학교 축제 준비", "title": "강조 용법과 생략 구분",
  "html": comic("🎸 동아리 축제 부스를 직접 만들어요", [
      ("🛠️", [
          (PANDA, "Pip <b class=\"v\">himself</b> built this wooden sign!", "l"),
          (FOX, "Yeah, I painted the poster <b class=\"v\">myself</b>, too.", "r"),
      ]),
      ("🌟", [
          (PANDA_Q, "Wait, we can meet the director <b class=\"v\">himself</b> after the show?", "l"),
          (BEAR, "Yes! He <b class=\"v\">himself</b> promised to visit our club.", "r"),
      ]),
      ("✂️", [
          (FOX_T, "If we drop <b class=\"v\">myself</b> from 'I painted the poster myself', it still works!", "l"),
          (BEAR, "Right! But in 'He hurt <b class=\"r\">himself</b>', you can't drop it.", "r"),
      ]),
    ]) + look("어떤 재귀대명사는 생략해도 문장이 완전하고, 어떤 건 생략하면 어색해질까?",
      "주어나 목적어를 강조하는 <b>강조 용법</b>은 빼도 문장이 완전하므로 <b>생략할 수 있어요</b>. "
      "반면 동사나 전치사의 <b>목적어</b>로 쓰인 재귀대명사는 필수 성분이라 <b>생략할 수 없어요</b>.", BEAR_T) + rule(
      "<b>강조 용법</b>: 강조하는 말(주어·목적어) <b>바로 뒤</b>나 <b>문장 맨 뒤</b>에 오며, <b>생략 가능</b><br>"
      "Emma <b>herself</b> made the cookies. = Emma made the cookies <b>herself</b>. (주어 강조)<br>"
      "I wanted to meet the actor <b>himself</b>. (목적어 강조)<br>"
      "<b>비교 point</b>: Tom talked to <b>himself</b>. (목적어 · 생략 불가 ❌) vs. Tom made the chair <b>himself</b>. (강조 · 생략 가능 ⭕)"),
  "qs": [
      q("(그녀는 직접 그 웹툰을 그렸다.) She drew the webtoon ____.", ["herself", "itself", "her"], 0,
        "주어 She를 강조하는 재귀대명사 <b>herself</b>가 문장 맨 뒤에 와요."),
      q("[himself 생략 가능 여부] Tom talked to himself during the exam. → ____", ["생략 가능 (O)", "생략 불가 (×)"], 1,
        "전치사 to의 목적어로 쓰인 재귀대명사이므로 <b>생략 불가 (×)</b>."),
  ]},
 {"tag": "4단계 · 시험 끝난 주말", "title": "재귀대명사를 포함한 관용 표현",
  "html": comic("🧁 시험이 끝나고 곰 아저씨네 카페에 놀러 갔어요", [
      ("🏡", [
          (BEAR, "Welcome! Please <b class=\"v\">make yourselves at home</b>.", "l"),
          (BEAR, "And <b class=\"v\">help yourselves to</b> these fresh scones!", "l"),
      ]),
      ("🧳", [
          (PANDA, "Thanks! Next weekend I'm going to Busan <b class=\"v\">by myself</b>.", "l"),
          (FOX_Q, "Really? Don't <b class=\"r\">talk to yourself</b> on the train!", "r"),
      ]),
      ("🎉", [
          (PANDA, "Haha, don't worry. I'll <b class=\"v\">enjoy myself</b> at the beach!", "l"),
      ]),
    ]) + look("by oneself, enjoy oneself, help oneself to에서 oneself는 그대로 쓰면 될까?",
      "아니요! <b>oneself</b>는 자리 표시일 뿐이고, 실제 문장에서는 주어에 맞춰 "
      "<b>myself, yourself, ourselves, themselves</b> 등으로 꼭 바꿔 써야 해요.", FOX_T) + rule(
      "<b>by oneself</b> = 홀로, 혼자서 (Mia decided to go on a trip <b>by herself</b>.)<br>"
      "<b>enjoy oneself</b> = 즐거운 시간을 보내다 (We <b>enjoyed ourselves</b> at the concert.)<br>"
      "<b>help oneself to ~</b> = ~을 마음껏 먹다 (<b>Help yourself to</b> these cookies.)<br>"
      "<b>talk to oneself</b> = 혼잣말하다 (I was just <b>talking to myself</b>.)<br>"
      "<b>make oneself at home</b> = 편히 지내다 (<b>Make yourself at home</b>.)"),
  "qs": [
      q("(우리는 축제에서 즐거운 시간을 보냈다.) We ____ at the festival.", ["enjoyed ourselves", "enjoyed us", "enjoyed myself"], 0,
        "주어 We에 맞춰 enjoy oneself → <b>enjoyed ourselves</b>."),
      q("(이 주스 마음껏 마셔.) ____ to this juice.", ["Help yourself", "Help you", "Make yourself"], 0,
        "'~을 마음껏 먹다/마시다'는 <b>Help yourself</b> to ~."),
  ]},
]

OMIT = ["생략 가능 (O)", "생략 불가 (×)"]
final = [
 # K (개념 우선 확인 0)
 q("(나는 나 자신을 사랑한다.) ____", ["I love me.", "I love myself."], 1,
   "주어(I)와 목적어가 같은 대상이므로 재귀대명사 <b>myself</b>를 써요.", "7-3-K1 I love myself", "obj"),
 q("(그는 직접 그 컴퓨터를 고쳤다.) ____", ["He fixed the computer itself.", "He fixed the computer himself."], 1,
   "주어 He가 '직접' 고쳤다는 강조이므로 <b>himself</b>를 써요. (itself는 사물 강조)", "7-3-K2 fixed himself", "emph"),
 # A 괄호 안에서 알맞은 것 고르기
 q("I wrote a letter to ____.", ["me", "myself"], 1,
   "주어(I)와 전치사 to의 목적어가 같은 대상이므로 <b>myself</b>.", "7-3-A1 letter to myself", "obj"),
 q("I want to introduce ____ to everyone.", ["him", "himself"], 0,
   "주어(I)와 소개하는 대상(그)이 다르므로 일반 목적격 <b>him</b>.", "7-3-A2 introduce him", "other"),
 q("Help ____ to these cookies.", ["you", "yourself"], 1,
   "관용 표현 help oneself to(~을 마음껏 먹다) → 명령문 주어 you에 맞춰 <b>yourself</b>.", "7-3-A3 help yourself", "enjoy"),
 q("I was just talking to ____.", ["me", "myself"], 1,
   "관용 표현 talk to oneself(혼잣말하다) → 주어 I에 맞춰 <b>myself</b>.", "7-3-A4 talking to myself", "bytalk"),
 q("We should protect ____ from the virus.", ["ourselves", "yourselves"], 0,
   "주어가 We(우리)이므로 복수 1인칭 재귀대명사 <b>ourselves</b>.", "7-3-A5 protect ourselves", "form"),
 # B 생략 가능(O) / 생략 불가(×)
 q("[yourself 생략 가능 여부] You yourself should apologize to her. → ____", OMIT, 0,
   "주어 You를 강조하는 강조 용법이므로 <b>생략 가능 (O)</b>.", "7-3-B1 You yourself", "omit"),
 q("[himself 생략 가능 여부] He hurt himself while playing football. → ____", OMIT, 1,
   "동사 hurt의 목적어로 쓰인 재귀대명사이므로 <b>생략 불가 (×)</b>.", "7-3-B2 hurt himself", "omit"),
 q("[yourself 생략 가능 여부] Please come in and make yourself at home. → ____", OMIT, 1,
   "관용 표현(make oneself at home)에서 동사 make의 목적어이므로 <b>생략 불가 (×)</b>.", "7-3-B3 make yourself", "omit"),
 q("[herself 생략 가능 여부] My sister made my birthday cake herself. → ____", OMIT, 0,
   "문장 맨 뒤에서 주어 My sister를 강조하는 용법이므로 <b>생략 가능 (O)</b>.", "7-3-B4 cake herself", "omit"),
 q("[itself 생략 가능 여부] The movie itself was interesting. → ____", OMIT, 0,
   "주어 The movie를 강조하는 강조 용법이므로 <b>생략 가능 (O)</b>.", "7-3-B5 movie itself", "omit"),
 # C 우리말과 일치하도록 문장 완성
 q("(너는 혼자서 그곳에 가면 안 된다.) You shouldn't go there ____.",
   ["by yourself", "by you", "to yourself", "at yourself"], 0,
   "'혼자서'는 by oneself → 주어 You(단수)에 맞춰 <b>by yourself</b>.", "7-3-C1 by yourself", "bytalk"),
 q("(그는 난로를 만져서 데었다.) He touched the stove and ____.",
   ["burned himself", "burned him", "burned hisself", "burn himself"], 0,
   "'데다'는 burn oneself, 과거시제 touched와 나란히 <b>burned himself</b>. (hisself ❌)", "7-3-C2 burned himself", "verbs"),
 q("(그 아이들은 놀이공원에서 즐거운 시간을 보냈다.) The children ____ at the amusement park.",
   ["enjoyed themselves", "enjoyed themself", "enjoyed theirselves", "enjoyed them"], 0,
   "'즐거운 시간을 보내다'는 enjoy oneself → 복수 주어 The children에 맞춰 <b>enjoyed themselves</b>.", "7-3-C3 enjoyed themselves", "enjoy"),
 q("(Jane, 우리 집에 온 것을 환영합니다. 편하게 지내세요.) Welcome to my house, Jane. Please ____.",
   ["make yourself at home", "make you at home", "make yourselves at home", "help yourself at home"], 0,
   "'편히 지내다'는 make oneself at home → Jane 한 사람이므로 <b>make yourself at home</b>.", "7-3-C4 make yourself", "enjoy"),
 # M (30초 완성 map)
 q("I looked at ____ in the mirror.", ["me", "myself"], 1,
   "주어(I)와 전치사 at의 목적어가 같은 대상이므로 <b>myself</b>.", "7-3-M1 looked at myself", "obj"),
 q("Kate ____ fixed the camera.", ["itself", "herself"], 1,
   "주어 Kate(여성 단수)를 강조하므로 <b>herself</b>.", "7-3-M2 Kate herself", "emph"),
 q("(그 남자는 혼자 산다.) The man lives by ____.", ["him", "himself"], 1,
   "'혼자서'는 by oneself → 주어 The man에 맞춰 <b>himself</b>.", "7-3-M3 lives by himself", "bytalk"),
 # E (책 설명 예문 보충 — 목적어 강조)
 q("(나는 그 배우 본인을 만나고 싶었다.) I wanted to meet the actor ____.",
   ["himself", "myself", "itself", "him"], 0,
   "목적어 the actor(그 배우 본인)를 바로 뒤에서 강조하므로 <b>himself</b>.", "7-3-E1 the actor himself", "emph"),
]

B = Bank("7-3")
b = B.add
# form (6)
b("form", "The boys cleaned the classroom ____.", ["themselves", "theirselves", "themself"], 0,
  "복수 3인칭(they)은 목적격 them + -selves → <b>themselves</b>.")
b("form", "Minho bought ____ a new backpack.", ["hisself", "himself", "itself"], 1,
  "3인칭 단수 남성(he)은 목적격 him + -self → <b>himself</b>. (hisself ❌)")
b("form", "Class, please check your answers ____.", ["yourself", "yourselves"], 1,
  "Class(여러 학생)를 가리키는 복수 you → <b>yourselves</b>.")
b("form", "The phone turned ____ off when the battery was low.", ["itself", "himself", "themselves"], 0,
  "단수 사물(The phone = it)을 받는 재귀대명사는 <b>itself</b>.")
b("form", "Jina and I cooked lunch for ____.", ["myself", "ourselves", "themselves"], 1,
  "Jina and I = we(복수 1인칭) → <b>ourselves</b>.")
b("form", "Sora, you should believe in ____.", ["yourself", "yourselves", "myself"], 0,
  "Sora 한 사람(단수 you)을 가리키므로 <b>yourself</b>.")
# obj (5)
b("obj", "I taught ____ how to play the guitar.", ["me", "myself"], 1,
  "주어(I)와 목적어가 같은 대상이므로 재귀대명사 <b>myself</b>.")
b("obj", "We were very proud of ____ after the concert.", ["us", "ourselves"], 1,
  "주어(We)와 전치사 of의 목적어가 같은 대상이므로 <b>ourselves</b>.")
b("obj", "(지수는 사진 속 자기 자신을 보며 웃었다.) Jisu smiled at ____ in the photo.", ["her", "herself"], 1,
  "주어(Jisu)와 목적어가 같은 대상(자기 자신)이므로 <b>herself</b>.")
b("obj", "You should not blame ____ for the small mistake.", ["you", "yourself"], 1,
  "주어(You)와 목적어가 같은 대상이므로 <b>yourself</b>.")
b("obj", "(민수는 팀 프로젝트 전에 자기소개를 했다.) Minsu introduced ____ before the team project.", ["him", "himself"], 1,
  "주어(Minsu)와 목적어가 같은 대상이므로 <b>himself</b>.")
# other (5)
b("other", "I saw ____ at the subway station yesterday.", ["him", "himself"], 0,
  "주어(I)와 목적어(그)가 다른 대상이므로 일반 목적격 <b>him</b>.")
b("other", "My aunt sent ____ a birthday postcard from Jeju.", ["me", "myself"], 0,
  "주어(My aunt)와 목적어(나)가 다른 대상이므로 일반 목적격 <b>me</b>.")
b("other", "The math teacher helped ____ with the hard problem.", ["us", "ourselves"], 0,
  "주어(The math teacher)와 목적어(우리)가 다른 대상이므로 <b>us</b>.")
b("other", "Can you wake ____ up at 7:00 tomorrow morning?", ["me", "myself"], 0,
  "주어(you)와 목적어(나)가 다른 대상이므로 일반 목적격 <b>me</b>.")
b("other", "Hana baked some muffins and shared ____ with her friends.", ["them", "themselves"], 0,
  "주어(Hana)와 목적어(muffins)가 다른 대상이므로 일반 목적격 <b>them</b>.")
# verbs (6)
b("verbs", "(나는 종이에 손을 베었다.) I ____ on a piece of paper.", ["cut myself", "cut me", "cutted myself"], 0,
  "'베다'는 cut oneself (과거형도 cut) → <b>cut myself</b>.")
b("verbs", "(수진은 뜨거운 수프에 데었다.) Sujin ____ with the hot soup.", ["burned her", "burned herself", "burned itself"], 1,
  "'데다'는 burn oneself → 주어 Sujin에 맞춰 <b>burned herself</b>.")
b("verbs", "(그는 농구를 하다가 다쳤다.) He ____ while playing basketball.", ["hurt him", "hurt hisself", "hurt himself"], 2,
  "'다치다'는 hurt oneself → 주어 He에 맞춰 <b>hurt himself</b>.")
b("verbs", "(나의 여동생은 이제 스스로 옷을 입을 수 있다.) My little sister can ____ now.", ["dress herself", "dress her", "dress itself"], 0,
  "'옷을 입다'는 dress oneself → 주어 My little sister에 맞춰 <b>dress herself</b>.")
b("verbs", "(조심해, 가위에 베지 않게!) Be careful not to ____ with those scissors.", ["cut you", "cut yourself", "burn yourself"], 1,
  "'가위에 베다'는 cut oneself → 명령문 주어 you에 맞춰 <b>cut yourself</b>.")
b("verbs", "(그들은 빙판길에서 넘어져 다쳤다.) They fell on the icy road and ____.", ["hurt themselves", "hurt them", "hurt theirselves"], 0,
  "'다치다'는 hurt oneself → 복수 주어 They에 맞춰 <b>hurt themselves</b>.")
# emph (5)
b("emph", "(김 선생님께서 직접 그 상을 주셨다.) Mr. Kim ____ gave out the awards.", ["himself", "itself", "him"], 0,
  "주어 Mr. Kim을 바로 뒤에서 강조하므로 <b>himself</b>.")
b("emph", "(우리는 직접 그 텐트를 쳤다.) We put up the tent ____.", ["us", "ourselves", "itself"], 1,
  "주어 We를 문장 맨 뒤에서 강조하므로 <b>ourselves</b>.")
b("emph", "(그 노래 자체는 정말 좋았다.) The song ____ was really great.", ["itself", "himself", "it"], 0,
  "사물 주어 The song을 바로 뒤에서 강조하므로 <b>itself</b>.")
b("emph", "(나는 그 여왕 본인을 보고 싶었다.) I wanted to see the queen ____.", ["herself", "myself", "her"], 0,
  "목적어 the queen(그 여왕 본인)을 바로 뒤에서 강조하므로 <b>herself</b>.")
b("emph", "(너 자신이 먼저 계획을 세워야 해.) You ____ should make a plan first.", ["you", "yourself", "myself"], 1,
  "주어 You를 바로 뒤에서 강조하므로 <b>yourself</b>.")
# omit (6)
b("omit", "[myself 생략 가능 여부] I repaired my bicycle myself. → ____", OMIT, 0,
  "주어 I를 강조하는 강조 용법이므로 <b>생략 가능 (O)</b>.")
b("omit", "[herself 생략 가능 여부] Yuna cut herself while chopping onions. → ____", OMIT, 1,
  "동사 cut의 목적어로 쓰인 재귀대명사이므로 <b>생략 불가 (×)</b>.")
b("omit", "[themselves 생략 가능 여부] The students themselves designed the class T-shirts. → ____", OMIT, 0,
  "주어 The students를 강조하는 강조 용법이므로 <b>생략 가능 (O)</b>.")
b("omit", "[ourselves 생략 가능 여부] We really enjoyed ourselves at the summer camp. → ____", OMIT, 1,
  "관용 표현(enjoy oneself)에서 동사 enjoy의 목적어이므로 <b>생략 불가 (×)</b>.")
b("omit", "[itself 생략 가능 여부] The town itself is small, but the food is famous. → ____", OMIT, 0,
  "주어 The town을 강조하는 강조 용법이므로 <b>생략 가능 (O)</b>.")
b("omit", "[himself 생략 가능 여부] Junho is proud of himself for finishing the race. → ____", OMIT, 1,
  "전치사 of의 목적어로 쓰인 재귀대명사이므로 <b>생략 불가 (×)</b>.")
# bytalk (5)
b("bytalk", "(나는 가끔 혼자서 도서관에 간다.) I sometimes go to the library ____.", ["by myself", "to myself", "by me"], 0,
  "'혼자서'는 by oneself → 주어 I에 맞춰 <b>by myself</b>.")
b("bytalk", "(그녀는 수학 문제를 풀며 혼잣말을 했다.) She ____ while solving the math problem.", ["talked by herself", "talked to herself", "talked to her"], 1,
  "'혼잣말하다'는 talk to oneself → 주어 She에 맞춰 <b>talked to herself</b>.")
b("bytalk", "(할아버지는 시골에서 혼자 사신다.) My grandfather lives ____ in the countryside.", ["by him", "to himself", "by himself"], 2,
  "'혼자서'는 by oneself → 주어 My grandfather에 맞춰 <b>by himself</b>.")
b("bytalk", "(왜 거울 앞에서 혼잣말을 하고 있니?) Why are you ____ in front of the mirror?", ["talking to yourself", "talking by yourself", "talking to you"], 0,
  "'혼잣말하다'는 talk to oneself → 주어 you에 맞춰 <b>talking to yourself</b>.")
b("bytalk", "(그들은 혼자 힘으로 그 프로젝트를 끝냈다.) They finished the project ____.", ["by them", "by themselves", "by theirselves"], 1,
  "'혼자서, 홀로'는 by oneself → 복수 주어 They에 맞춰 <b>by themselves</b>.")
# enjoy (6)
b("enjoy", "(너는 어제 생일 파티에서 즐거운 시간을 보냈니?) Did you ____ at the birthday party yesterday?", ["enjoy you", "enjoy yourself", "help yourself"], 1,
  "'즐거운 시간을 보내다'는 enjoy oneself → <b>enjoy yourself</b>.")
b("enjoy", "(우리는 방학 동안 제주도에서 즐거운 시간을 보냈다.) We ____ in Jeju during the vacation.", ["enjoyed ourselves", "enjoyed us", "made ourselves"], 0,
  "'즐거운 시간을 보내다'는 enjoy oneself → 주어 We에 맞춰 <b>enjoyed ourselves</b>.")
b("enjoy", "(여러분, 식탁 위의 과일을 마음껏 드세요.) Please ____ to the fruit on the table, everyone.", ["help yourself", "help yourselves", "make yourselves"], 1,
  "'~을 마음껏 먹다'는 help oneself to → everyone(여러 명)이므로 <b>help yourselves</b>.")
b("enjoy", "(민지야, 이 샌드위치 마음껏 먹어.) Minji, ____ to these sandwiches.", ["help you", "help yourself", "enjoy yourself"], 1,
  "'~을 마음껏 먹다'는 help oneself to → Minji 한 사람이므로 <b>help yourself</b>.")
b("enjoy", "(소파에 앉아서 편히 지내세요.) Sit on the sofa and ____.", ["make yourself at home", "make you at home", "help yourself at home"], 0,
  "'편히 지내다'는 make oneself at home → <b>make yourself at home</b>.")
b("enjoy", "(얘들아, 여기 머무는 동안 편하게 지내.) Kids, please ____ while staying here.", ["make yourself at home", "make yourselves at home", "make you at home"], 1,
  "'편히 지내다'는 make oneself at home → Kids(여러 명)이므로 <b>make yourselves at home</b>.")

save(sys.argv[1], "7-3", "중학영문법 클리어 2 · Chapter 7 Unit 3",
     "중학영문법클리어2.pdf (Google Drive) Chapter 7 Unit 3: 재귀대명사",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. <b>① 주어와 목적어가 같은지</b>, <b>② 생략할 수 있는 강조 용법인지</b>, "
     "<b>③ 자주 쓰이는 관용 표현인지</b> 먼저 떠올려 보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 형태: 소유격/목적격 + -self/-selves (himself·themselves 주의) · "
     "목적어(주어=목적어, 생략 불가 ❌) vs 강조(강조어 뒤/문장 끝, 생략 가능 ⭕) · "
     "동사: cut/burn/hurt/dress oneself · 관용: by oneself / enjoy oneself / help oneself to / talk to oneself / make oneself at home")
