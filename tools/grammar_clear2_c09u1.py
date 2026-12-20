# 중학영문법 클리어 2 Chapter 9 Unit 1 (감각동사, 수여동사) → content/grammar/clear2-c09u1.json
# 실전 20 = K3 + A4 + B3 + C4 + M4 + E2 (책 연습문제 18 + 책 설명 예문 2)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "senseverb": "감각동사 5종 (look·sound·smell·taste·feel)의 뜻과 쓰임",
    "senseadj": "감각동사 + 형용사 보어 (부사 불가)",
    "senselike": "감각동사 + like + 명사 (명사 앞에는 like)",
    "dative": "수여동사 4형식 어순 (동사 + 간접목적어 + 직접목적어, 전치사 없음)",
    "dativeto": "수여동사 3형식 전환 + to (give·send·show·tell·teach·lend·bring)",
    "dativefor": "수여동사 3형식 전환 + for (buy·make·cook·get)",
}

steps = [
    {"tag": "1단계 · 학교 급식과 동아리", "title": "감각동사 + 형용사",
     "html": comic("🍱 점심시간, 급식실과 동아리방에서", [
         ("🍲", [(FOX, "The soup <b class=\"v\">smells</b> <b class=\"r\">good</b>! And it <b class=\"v\">tastes</b> <b class=\"r\">sweet</b>.", "l"),
                 (PANDA, "You <b class=\"v\">look</b> <b class=\"r\">happy</b> today. Any good news?", "r")]),
         ("🎸", [(FOX, "Our band club has a concert next week!", "l"),
                 (PANDA_Q, "That <b class=\"v\">sounds</b> <b class=\"r\">interesting</b>! Aren't you nervous?", "r")]),
         ("😮‍💨", [(BEAR, "After practice, I always <b class=\"v\">feel</b> <b class=\"r\">tired</b> — never tiredly!", "l"),
                  (FOX_Q, "Aha! <b class=\"v\">feel</b> <b class=\"r\">tired</b>! 보어 자리에 부사(-ly)는 안 되는구나!", "r")]),
     ]) + look("smells good, sounds interesting, feel tired — 감각동사 뒤에 온 말들의 품사는 무엇일까?",
               "모두 주어를 설명하는 <b>형용사</b>(보어)예요. 우리말로는 '흥미롭게, 피곤하게'처럼 부사처럼 해석되지만, 영어 보어 자리에는 <b>부사(-ly)가 올 수 없어요</b>.", FOX_T) + rule(
         "<b>감각동사 + 형용사(보어)</b> — 부사 ❌<br>"
         "• <b>look</b> (~해 보이다): You look happy.<br>"
         "• <b>sound</b> (~하게 들리다): That sounds interesting.<br>"
         "• <b>smell</b> (~한 냄새가 나다): The soup smells good.<br>"
         "• <b>taste</b> (~한 맛이 나다): It tastes sweet.<br>"
         "• <b>feel</b> (~하게 느끼다): I feel tired. (tiredly ❌)"),
     "qs": [q("The pasta smells ____.", ["delicious", "deliciously"], 0, "감각동사 smell 뒤에는 부사가 아니라 형용사 보어가 와요 → <b>delicious</b>."),
            q("(그 계획은 멋지게 들린다.) That plan ____ great.", ["sounds", "tastes", "smells"], 0, "'~하게 들리다'는 감각동사 sound를 써요 (3인칭 단수 → <b>sounds</b>).")]},
    {"tag": "2단계 · 학교 축제 베이커리", "title": "감각동사 + like + 명사",
     "html": comic("🎂 학교 축제에서 요리 동아리 부스를 구경해요", [
         ("🎄", [(PANDA, "Wow, that cake <b class=\"v\">looks</b> <b class=\"r\">delicious</b>!", "l"),
                 (FOX_Q, "And it <b class=\"v\">looks like</b> <b class=\"r\">a Christmas tree</b>!", "r")]),
         ("🍗", [(BEAR, "Try this snack! It <b class=\"v\">tastes like</b> <b class=\"r\">chicken</b>.", "l"),
                 (PANDA, "명사 앞에는 꼭 <b class=\"v\">like</b>를 붙여야 하는군요!", "r")]),
     ]) + look("looks delicious 에는 like가 없고, looks like a Christmas tree 에는 like가 있어요. 무슨 차이일까?",
               "delicious는 <b>형용사</b>라서 감각동사 뒤에 바로 오지만, a Christmas tree와 chicken은 <b>명사</b>라서 전치사 <b>like</b>가 꼭 필요해요.", PANDA_T) + rule(
         "<b>감각동사 + 형용사</b>: The cake looks delicious. (like delicious ❌)<br>"
         "<b>감각동사 + like + 명사</b>: The cake looks <b>like</b> a Christmas tree. (looks a Christmas tree ❌)"),
     "qs": [q("This cloud ____ a dolphin.", ["looks", "looks like"], 1, "a dolphin은 명사이므로 감각동사 뒤에 전치사 like를 붙여야 해요 → <b>looks like</b>."),
            q("Your new jacket looks ____.", ["warm", "like warm"], 0, "warm은 형용사이므로 like 없이 바로 써요 → <b>warm</b>.")]},
    {"tag": "3단계 · 시험 전날 스터디", "title": "수여동사 (4형식 어순)",
     "html": comic("📚 시험을 앞두고 친구들과 노트를 나눠 봐요", [
         ("📓", [(FOX, "Momo, can you lend <b class=\"v\">me</b> <b class=\"r\">your science notes</b>?", "l"),
                 (PANDA, "Sure! I'll also send <b class=\"v\">you</b> <b class=\"r\">the review quiz</b>.", "r")]),
         ("🧑‍🏫", [(BEAR, "Good teamwork! I'll teach <b class=\"v\">you</b> <b class=\"r\">two easy tips</b>.", "l"),
                  (FOX, "Thanks! You always tell <b class=\"v\">us</b> <b class=\"r\">helpful things</b>.", "r")]),
     ]) + look("lend me your science notes, teach you two easy tips — 동사 뒤에 목적어가 몇 개, 어떤 순서로 왔을까?",
               "목적어가 <b>2개</b> 와요. 먼저 <b>간접목적어(~에게)</b>가 오고, 그다음에 <b>직접목적어(~을/를)</b>가 와요. 이 어순에서는 전치사(to/for)를 쓰지 않아요.", FOX_T) + rule(
         "<b>수여동사 (4형식)</b> = '~에게 …을 (해) 주다'<br>"
         "<b>주어 + 수여동사 + 간접목적어(~에게) + 직접목적어(~을/를)</b><br>"
         "• Lucy sent <b>me</b> <b>flowers</b>. (to me flowers ❌)<br>"
         "• My uncle made <b>me</b> <b>a chair</b>. (a chair me ❌)"),
     "qs": [q("She sent ____ last week.", ["me a message", "a message me"], 0, "수여동사 4형식은 '간접목적어(~에게) + 직접목적어(~을)' 순서예요 → <b>me a message</b>."),
            q("He showed ____.", ["us his new bike", "to us his new bike"], 0, "4형식 어순(간접목적어+직접목적어)에서는 전치사를 쓰지 않아요 → <b>us his new bike</b>.")]},
    {"tag": "4단계 · 모모의 생일 준비", "title": "수여동사 3형식 전환 (to / for)",
     "html": comic("🎁 모모 생일 파티를 준비해요", [
         ("🚴", [(FOX, "Paul lent his bike <b class=\"v\">to</b> me, so I got here fast!", "l"),
                 (BEAR, "Great! I'll show the party plan <b class=\"v\">to</b> you first.", "r")]),
         ("🍪", [(BEAR, "I made cookies <b class=\"r\">for</b> Momo, and I bought a card <b class=\"r\">for</b> her.", "l"),
                 (FOX_Q, "잠깐—lend와 show는 <b class=\"v\">to</b>인데, make와 buy는 왜 <b class=\"r\">for</b>예요?", "r")]),
         ("💡", [(BEAR, "직접목적어를 앞으로 빼면 동사에 따라 전치사가 달라져요. 정성을 들여 해 주는 동사는 <b class=\"r\">for</b>를 써요!", "l")]),
     ]) + look("전치사 to를 쓰는 동사와 for를 쓰는 동사는 어떻게 구분할까?",
               "상대에게 <b>전달·건네주기</b>(give, send, show, tell, teach, lend, bring)는 <b>to</b>, 누군가를 위해 <b>사거나 만들어 주기</b>(buy, make, cook, get)는 <b>for</b>를 써요.", PANDA_T) + rule(
         "<b>4형식 → 3형식 전환</b>: 주어 + 동사 + <b>직접목적어 + 전치사(to/for) + 간접목적어</b><br>"
         "• <b>to</b>를 쓰는 동사: <b>give, send, show, tell, teach, lend, bring</b><br>"
         "  Paul lent his bike <b>to</b> me. / He showed his pictures <b>to</b> me.<br>"
         "• <b>for</b>를 쓰는 동사: <b>buy, make, cook, get</b><br>"
         "  She made cookies <b>for</b> us."),
     "qs": [q("My friend lent his umbrella ____ me.", ["to", "for"], 0, "lend는 3형식 전환 시 전치사 <b>to</b>를 써요."),
            q("Dad bought a new backpack ____ me.", ["to", "for"], 1, "buy는 3형식 전환 시 전치사 <b>for</b>를 써요.")]},
]

final = [
    # K (섹션 0: 개념 우선 확인)
    q("(슬퍼 보이다) ____", ["look sad", "look sadly"], 0,
      "감각동사 look 뒤 보어 자리에는 부사가 아니라 형용사가 와요 → <b>look sad</b>.", "9-1-K1 look sad", "senseadj"),
    q("(그에게 사진을 보여주다) ____", ["show him a photo", "show to him a photo"], 0,
      "수여동사 4형식(간접목적어+직접목적어)에서는 간접목적어 앞에 전치사를 쓰지 않아요 → <b>show him a photo</b>.", "9-1-K2 show him", "dative"),
    q("(나에게 피자를 만들어 주다) ____", ["make pizza to me", "make pizza for me"], 1,
      "make는 3형식으로 쓸 때 간접목적어 앞에 전치사 for를 써요 → <b>make pizza for me</b>.", "9-1-K3 make for", "dativefor"),
    # A (괄호 안에서 알맞은 것 고르기)
    q("The milk smelled ____.", ["bad", "badly"], 0,
      "감각동사 smell 뒤에는 주어를 설명하는 형용사 보어가 와요 → <b>bad</b>.", "9-1-A1 smelled bad", "senseadj"),
    q("It ____ chicken.", ["tastes", "tastes like"], 1,
      "chicken은 명사이므로 감각동사 뒤에 전치사 like를 붙여야 해요 → <b>tastes like</b>.", "9-1-A2 tastes like", "senselike"),
    q("Please give ____.", ["me some water", "some water me"], 0,
      "수여동사 4형식은 '간접목적어(~에게) + 직접목적어(~을)' 순서예요 → <b>me some water</b>.", "9-1-A3 give me", "dative"),
    q("Paul didn't tell the truth ____ me.", ["to", "for"], 0,
      "tell은 3형식 전환 시 간접목적어 앞에 전치사 <b>to</b>를 써요.", "9-1-A4 tell to", "dativeto"),
    # B (문장 전환: 4형식 → 3형식)
    q("She cooked us spaghetti yesterday. → ____",
      ["She cooked spaghetti for us yesterday.", "She cooked spaghetti to us yesterday.", "She cooked us for spaghetti yesterday."], 0,
      "cook은 3형식으로 바꿀 때 직접목적어 뒤에 <b>for</b> + 간접목적어를 써요 → <b>She cooked spaghetti for us yesterday.</b>", "9-1-B1 cooked for", "dativefor"),
    q("Dave lent me his English textbook. → ____",
      ["Dave lent his English textbook for me.", "Dave lent his English textbook to me.", "Dave lent me to his English textbook."], 1,
      "lend는 3형식으로 바꿀 때 직접목적어 뒤에 <b>to</b> + 간접목적어를 써요 → <b>Dave lent his English textbook to me.</b>", "9-1-B2 lent to", "dativeto"),
    q("The teacher told us an interesting story. → ____",
      ["The teacher told an interesting story to us.", "The teacher told an interesting story for us.", "The teacher told to us an interesting story."], 0,
      "tell은 3형식으로 바꿀 때 직접목적어 뒤에 <b>to</b> + 간접목적어를 써요 → <b>The teacher told an interesting story to us.</b>", "9-1-B3 told to", "dativeto"),
    # C (우리말과 일치하도록 문장 완성)
    q("(나는 춥다고 느껴서 코트를 입었다.) I put on the coat as I ____.",
      ["felt cold", "felt coldly", "looked cold", "feel cold"], 0,
      "'춥다고 느끼다'는 감각동사 feel + 형용사 cold이고 과거 시제이므로 <b>felt cold</b>가 맞아요.", "9-1-C1 felt cold", "senseverb"),
    q("(박 선생님은 우리에게 음악을 가르치신다.) Mr. Park ____.",
      ["teaches music us", "teaches us music", "teaches to us music", "teach us music"], 1,
      "4형식은 '동사 + 간접목적어(us) + 직접목적어(music)' 순서이고 3인칭 단수 현재이므로 <b>teaches us music</b>.", "9-1-C2 teaches us", "dative"),
    q("(그 노래는 나에게 슬프게 들린다.) The song ____ to me.",
      ["sounds sadly", "looks sad", "sounds sad", "sound sad"], 2,
      "'~하게 들리다'는 감각동사 sound + 형용사 보어이고 주어가 3인칭 단수이므로 <b>sounds sad</b>.", "9-1-C3 sounds sad", "senseverb"),
    q("(나는 엄마에게 꽃을 좀 사 드렸다.) I ____ my mother.",
      ["bought some flowers to", "bought some flowers for", "bought for some flowers", "buy some flowers for"], 1,
      "buy는 3형식 전환 시 전치사 for를 쓰고 과거 시제이므로 <b>bought some flowers for</b>.", "9-1-C4 bought for", "dativefor"),
    # M (30초 완성 map)
    q("(그녀는 화가 나 보인다.) She looks ____.", ["angry", "angrily"], 0,
      "감각동사 look 뒤에는 부사가 아니라 형용사 보어를 써요 → <b>angry</b>.", "9-1-M1 looks angry", "senseadj"),
    q("(그는 산타클로스처럼 보인다.) He ____ Santa Claus.", ["looks", "looks like", "look like"], 1,
      "Santa Claus는 명사이므로 감각동사 뒤에 전치사 like를 붙여 <b>looks like</b>라고 써요.", "9-1-M2 looks like", "senselike"),
    q("(Kate는 나에게 초콜릿을 주었다.) Kate gave ____.", ["chocolate me", "me chocolate", "to me chocolate"], 1,
      "수여동사 4형식은 '간접목적어(me) + 직접목적어(chocolate)' 순서예요 → <b>me chocolate</b>.", "9-1-M3 gave me", "dative"),
    q("(Kate는 나에게 초콜릿을 주었다.) Kate gave chocolate ____.", ["for me", "me", "to me"], 2,
      "give는 3형식으로 바꿀 때 직접목적어 뒤에 <b>to</b> + 간접목적어를 써요 → <b>to me</b>.", "9-1-M4 gave to", "dativeto"),
    # E (책 설명 예문)
    q("(그 수프는 좋은 냄새가 난다.) The soup ____ good.", ["smells", "sounds", "feels"], 0,
      "'~한 냄새가 나다'는 감각동사 smell을 써요 (3인칭 단수 → <b>smells</b>).", "9-1-E1 smells good", "senseverb"),
    q("(그 케이크는 크리스마스트리처럼 보인다.) The cake ____ a Christmas tree.", ["looks", "looks like", "look like"], 1,
      "a Christmas tree는 명사이므로 감각동사 뒤에 전치사 like를 붙여 <b>looks like</b>라고 써요.", "9-1-E2 looks like tree", "senselike"),
]

B = Bank("9-1")
b = B.add
# senseverb (7)
b("senseverb", "(네 아이디어는 멋지게 들린다.) Your idea ____ wonderful.", ["sounds", "tastes", "smells"], 0,
  "'~하게 들리다'는 감각동사 <b>sounds</b>를 써요.")
b("senseverb", "(이 빵은 정말 신선한 냄새가 난다.) This bread ____ really fresh.", ["smells", "sounds", "feels"], 0,
  "'~한 냄새가 나다'는 감각동사 <b>smells</b>를 써요.")
b("senseverb", "(이 레몬차는 아주 시큼한 맛이 난다.) This lemon tea ____ very sour.", ["looks", "tastes", "sounds"], 1,
  "'~한 맛이 나다'는 감각동사 <b>tastes</b>를 써요.")
b("senseverb", "(이 담요는 아주 부드럽게 느껴진다.) This blanket ____ very soft.", ["sounds", "tastes", "feels"], 2,
  "'~하게 느껴지다'는 감각동사 <b>feels</b>를 써요.")
b("senseverb", "(그녀는 오늘 아주 건강해 보인다.) She ____ very healthy today.", ["looks", "smells", "tastes"], 0,
  "'~해 보이다'는 감각동사 <b>looks</b>를 써요.")
b("senseverb", "(오래 달린 뒤에 나는 목이 마르다고 느꼈다.) After the long run, I ____ thirsty.", ["sounded", "felt", "smelled"], 1,
  "'~하게 느끼다'의 과거형은 <b>felt</b>예요.")
b("senseverb", "(네 목소리가 전화기 너머로 피곤하게 들린다.) Your voice ____ tired on the phone.", ["tastes", "smells", "sounds"], 2,
  "목소리가 '~하게 들리다'이므로 <b>sounds</b>가 맞아요.")
# senseadj (8)
b("senseadj", "The students looked ____ before the exam.", ["nervous", "nervously"], 0,
  "감각동사 look 뒤에는 부사가 아니라 형용사 보어가 와요 → <b>nervous</b>.")
b("senseadj", "That music sounds ____.", ["beautifully", "beautiful"], 1,
  "'아름답게 들리다'라고 해석해도 감각동사 뒤에는 형용사를 써요 → <b>beautiful</b>.")
b("senseadj", "These cookies taste ____.", ["great", "greatly"], 0,
  "감각동사 taste 뒤에는 형용사 보어 <b>great</b>를 써요.")
b("senseadj", "The flowers in the garden smell ____.", ["sweetly", "sweet"], 1,
  "감각동사 smell 뒤에는 부사 sweetly가 아니라 형용사 <b>sweet</b>가 와요.")
b("senseadj", "He felt ____ after the bad news.", ["sadly", "sad"], 1,
  "감각동사 feel 뒤에는 형용사 보어 <b>sad</b>를 써요.")
b("senseadj", "You look ____ in that uniform.", ["neat", "neatly"], 0,
  "감각동사 look 뒤 보어 자리에는 형용사 <b>neat</b>가 와요.")
b("senseadj", "Her voice sounded ____ on the stage.", ["calm", "calmly"], 0,
  "감각동사 sound 뒤에는 부사가 올 수 없어요 → 형용사 <b>calm</b>.")
b("senseadj", "The old fish smelled ____.", ["terribly", "terrible"], 1,
  "감각동사 smell 뒤에는 부사가 아니라 형용사 보어가 와요 → <b>terrible</b>.")
# senselike (7)
b("senselike", "That building ____ a giant ship.", ["looks", "looks like"], 1,
  "a giant ship은 명사이므로 전치사 like를 붙여 <b>looks like</b>라고 써요.")
b("senselike", "This perfume ____ fresh roses.", ["smells like", "smells"], 0,
  "fresh roses는 명사이므로 감각동사 뒤에 like가 필요해요 → <b>smells like</b>.")
b("senselike", "The cold wind ____ ice on my face.", ["feels", "feels like"], 1,
  "ice는 명사이므로 전치사 like를 붙여 <b>feels like</b>라고 써요.")
b("senselike", "His story ____ a movie.", ["sounds like", "sounds"], 0,
  "a movie는 명사이므로 감각동사 뒤에 like를 붙여 <b>sounds like</b>라고 해요.")
b("senselike", "This mango candy ____ real fruit.", ["tastes", "tastes like"], 1,
  "real fruit은 명사이므로 <b>tastes like</b>를 써요.")
b("senselike", "Your new shoes look ____.", ["comfortable", "like comfortable"], 0,
  "comfortable은 형용사이므로 like 없이 바로 써요 → <b>comfortable</b>.")
b("senselike", "This soup tastes ____.", ["like salty", "salty"], 1,
  "salty는 형용사이므로 전치사 like를 쓰지 않아요 → <b>salty</b>.")
# dative (7)
b("dative", "My aunt sent ____ from Jeju.", ["me some oranges", "some oranges me", "to me some oranges"], 0,
  "수여동사 4형식은 '간접목적어(~에게) + 직접목적어(~을)' 순서이고 전치사가 없어요 → <b>me some oranges</b>.")
b("dative", "Can you bring ____?", ["the menu me", "me the menu", "to me the menu"], 1,
  "4형식은 '간접목적어(me) + 직접목적어(the menu)' 순서예요 → <b>me the menu</b>.")
b("dative", "Ms. Kim teaches ____ every Tuesday.", ["English us", "to us English", "us English"], 2,
  "4형식에서는 전치사 없이 '간접목적어(us) + 직접목적어(English)' 순으로 써요 → <b>us English</b>.")
b("dative", "Grandpa made ____.", ["me a wooden box", "a wooden box me", "for me a wooden box"], 0,
  "4형식은 전치사 없이 '간접목적어(me) + 직접목적어(a wooden box)' 순서예요 → <b>me a wooden box</b>.")
b("dative", "Jinho showed ____ after the trip.", ["us his photos", "his photos us", "to us his photos"], 0,
  "4형식은 '간접목적어(us) + 직접목적어(his photos)' 순서예요 → <b>us his photos</b>.")
b("dative", "Mom bought ____ for the picnic.", ["some snacks us", "us some snacks", "for us some snacks"], 1,
  "4형식은 '간접목적어(us) + 직접목적어(some snacks)' 순서예요 → <b>us some snacks</b>.")
b("dative", "Please tell ____ before we leave.", ["to me your plan", "your plan me", "me your plan"], 2,
  "4형식은 전치사 없이 '간접목적어(me) + 직접목적어(your plan)' 순으로 써요 → <b>me your plan</b>.")
# dativeto (8)
b("dativeto", "Sora gave a nice gift ____ her brother.", ["to", "for"], 0,
  "give는 3형식 전환 시 간접목적어 앞에 전치사 <b>to</b>를 써요.")
b("dativeto", "I sent a birthday card ____ my cousin.", ["for", "to"], 1,
  "send는 3형식 전환 시 전치사 <b>to</b>를 써요.")
b("dativeto", "He showed his science project ____ the class.", ["to", "for"], 0,
  "show는 3형식 전환 시 전치사 <b>to</b>를 써요.")
b("dativeto", "She told the funny joke ____ her friends.", ["for", "to"], 1,
  "tell은 3형식 전환 시 전치사 <b>to</b>를 써요.")
b("dativeto", "My older sister taught math ____ me.", ["to", "for"], 0,
  "teach는 3형식 전환 시 전치사 <b>to</b>를 써요.")
b("dativeto", "Minho lent his charger ____ me.", ["for", "to"], 1,
  "lend는 3형식 전환 시 전치사 <b>to</b>를 써요.")
b("dativeto", "The waiter gave warm tea ____ us.", ["to", "for"], 0,
  "give는 3형식 전환 시 전치사 <b>to</b>를 써요.")
b("dativeto", "She sent me an email. → ____",
  ["She sent an email for me.", "She sent an email to me.", "She sent to me an email."], 1,
  "send는 3형식으로 바꿀 때 직접목적어 뒤에 <b>to</b> + 간접목적어를 써요 → <b>She sent an email to me.</b>")
# dativefor (7)
b("dativefor", "Dad bought a new desk ____ my sister.", ["to", "for"], 1,
  "buy는 3형식 전환 시 간접목적어 앞에 전치사 <b>for</b>를 써요.")
b("dativefor", "Jiwoo made a paper boat ____ her little brother.", ["for", "to"], 0,
  "make는 3형식 전환 시 전치사 <b>for</b>를 써요.")
b("dativefor", "My uncle cooked curry ____ us.", ["to", "for"], 1,
  "cook은 3형식 전환 시 전치사 <b>for</b>를 써요.")
b("dativefor", "Could you get a glass of water ____ me?", ["for", "to"], 0,
  "get은 3형식 전환 시 전치사 <b>for</b>를 써요.")
b("dativefor", "He bought a warm scarf ____ his grandmother.", ["to", "for"], 1,
  "buy는 3형식 전환 시 전치사 <b>for</b>를 써요.")
b("dativefor", "She made a birthday cake ____ her best friend.", ["for", "to"], 0,
  "make는 3형식 전환 시 전치사 <b>for</b>를 써요.")
b("dativefor", "He cooked us fried rice. → ____",
  ["He cooked fried rice to us.", "He cooked us for fried rice.", "He cooked fried rice for us."], 2,
  "cook은 3형식으로 바꿀 때 직접목적어 뒤에 <b>for</b> + 간접목적어를 써요 → <b>He cooked fried rice for us.</b>")

finalIntro = (
    "이제 책 문제를 섞어서 풀어요. 먼저 <b>감각동사 뒤가 형용사인지 명사(like 필요)인지</b>, "
    "<b>수여동사의 목적어 순서와 전치사(to/for)</b>를 확인하세요. 답을 고르면 바로 해설이 나와요."
)
summary = (
    "⭐ <b>정리</b> · 감각동사(look·sound·smell·taste·feel) + 형용사(부사 ❌) · 감각동사 + like + 명사 · "
    "수여동사 4형식: 동사 + 간접목적어(~에게) + 직접목적어(~을/를) · "
    "3형식 전환: to(give·send·show·tell·teach·lend·bring) / for(buy·make·cook·get)"
)

save(sys.argv[1], "9-1", "중학영문법 클리어 2 · Chapter 9 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 9 Unit 1: 감각동사, 수여동사",
     CONCEPTS, finalIntro, steps, final, B.items, summary)
