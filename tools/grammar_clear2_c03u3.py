# 중학영문법 클리어 2 Chapter 3 Unit 3 (to부정사의 의미상 주어, to부정사 구문, 책 p.044) → content/grammar/clear2-c03u3.json
# 책 내용 추출: out.json (설명 페이지 p.044만 존재, 연습문제 페이지 없음). 실전 20 = E20 (책 설명 예문·규칙 기반)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "forsubj": "for + 목적격: 일반 형용사 뒤 to부정사의 의미상 주어",
    "ofsubj": "of + 목적격: 사람 성격·성향 형용사(kind, nice, rude 등) 뒤 의미상 주어",
    "objcase": "의미상 주어는 목적격 (for him / of her — 주격·소유격 불가)",
    "tooto": "too + 형용사/부사 + to부정사 = 너무 ~해서 …할 수 없다",
    "toosothat": "too ~ to ↔ so ~ that + 주어 + can't / couldn't (시제 일치)",
    "enoughorder": "형용사/부사 + enough + to부정사 (enough는 형용사·부사 뒤에 위치)",
    "enoughsothat": "enough to ↔ so ~ that + 주어 + can / could (의미상 주어 → that절 주어)",
}

steps = [
    {"tag": "1단계 · 시험이 끝난 교실", "title": "to부정사의 의미상 주어 (for / of + 목적격)",
     "html": comic("📝 수학 시험이 끝나고 교실에서 이야기해요", [
         ("🧮", [(FOX, 'It was easy <b class="v">for him</b> to solve the math problem.', "l"),
                 (PANDA_Q, 'Really? It was hard <b class="v">for me</b> to finish it on time.', "r")]),
         ("🤝", [(BEAR, 'It was <b class="r">kind of you</b> to share your notes, Momo.', "l"),
                 (PANDA, 'Thanks! It was <b class="r">nice of Pip</b> to help me study, too.', "r")]),
     ]) + look("for him, for me에는 for를 썼는데, kind of you, nice of Pip에는 왜 of를 썼을까?",
               "to부정사의 행위 주체(<b>의미상 주어</b>)는 보통 <b>for + 목적격</b>으로 씁니다. "
               "하지만 <b>kind, nice, rude, wise</b>처럼 <b>사람의 성격·성향</b>을 나타내는 형용사 뒤에서는 <b>of + 목적격</b>을 써요.", FOX_T) + rule(
         "<b>일반 형용사 + for + 목적격 + to부정사</b>: easy, hard, important, dangerous 등<br>"
         "예) It was easy <b>for him</b> to solve the problem. (for he ❌)<br>"
         "<b>성격·성향 형용사 + of + 목적격 + to부정사</b>: kind, nice, rude, polite, foolish, honest, wise, careful 등<br>"
         "예) It was nice <b>of you</b> to help us."),
     "qs": [q("It is important ____ to keep the promise.", ["for him", "of him", "for he"], 0,
              "important는 일반 형용사이고, for 뒤에는 목적격이 와야 하므로 <b>for him</b>."),
            q("It was polite ____ to hold the door for the teacher.", ["for her", "of her", "of she"], 1,
              "polite(예의 바른)는 사람의 성향을 나타내는 형용사이므로 <b>of her</b>.")]},

    {"tag": "2단계 · 동아리 축제 준비", "title": "too + 형용사/부사 + to부정사",
     "html": comic("🎸 학교 축제 동아리 연습으로 눈코 뜰 새 없어요", [
         ("📱", [(PANDA, "Why didn't you answer my call yesterday?", "l"),
                 (FOX_Q, 'Sorry! I was <b class="v">too</b> busy <b class="v">to</b> call you back.', "r")]),
         ("😅", [(BEAR, 'So you were <b class="r">so</b> busy <b class="r">that</b> you <b class="r">couldn\'t</b> call her back.', "l"),
                 (FOX, 'Right! Today I\'m <b class="v">too</b> tired <b class="v">to</b> practice more.', "r")]),
     ]) + look("too busy to call에는 not이 없는데 왜 부정 뜻이 될까? 또 that절에는 왜 couldn't를 썼을까?",
               "<b>too</b> 자체에 '너무 지나치게'라는 의미가 있어 <b>too ~ to</b>는 '너무 ~해서 …할 수 없다'는 부정이 됩니다. "
               "<b>so ~ that</b>절로 바꿀 때는 앞 문장의 시제에 맞춰 현재면 <b>can't</b>, 과거(was)면 <b>couldn't</b>를 씁니다.", PANDA_T) + rule(
         "<b>too + 형용사/부사 + to부정사</b> = 너무 ~해서 …할 수 없다<br>"
         "= <b>so + 형용사/부사 + that + 주어 + can't / couldn't + 동사원형</b><br>"
         "현재: I'm <b>too</b> busy <b>to</b> call him back. = I'm <b>so</b> busy <b>that</b> I <b>can't</b> call him back.<br>"
         "과거: I was <b>too</b> busy <b>to</b> wash the dishes. = I was <b>so</b> busy <b>that</b> I <b>couldn't</b> wash the dishes."),
     "qs": [q("The coffee is ____ hot to drink right now.", ["too", "so", "enough"], 0,
              "'너무 뜨거워서 마실 수 없다'는 부정 의미 → <b>too</b> + 형용사 + to부정사."),
            q("She was too nervous to speak. = She was so nervous that she ____ speak.", ["can't", "couldn't", "could"], 1,
              "앞 문장이 과거시제(was)이므로 that절에는 <b>couldn't</b>를 씁니다.")]},

    {"tag": "3단계 · 체육대회 준비", "title": "형용사/부사 + enough + to부정사 (어순 주의)",
     "html": comic("🏃 체육대회 장비를 옮기며 준비해요", [
         ("📦", [(PANDA, "This box looks heavy. Can you move it?", "l"),
                 (FOX, 'No problem! I\'m <b class="v">strong enough</b> to carry it alone.', "r")]),
         ("⏰", [(BEAR, 'You arrived <b class="v">early enough</b> to set up the booth!', "l"),
                 (PANDA_T, 'Never say <b class="r">enough strong</b> or <b class="r">enough early</b>, right?', "r")]),
     ]) + look("strong enough, early enough에서 enough의 위치는 어디일까? too와 무엇이 다를까?",
               "<b>too</b>는 형용사·부사 <b>앞</b>(too strong)에 오지만, 부사 <b>enough</b>는 수식하는 형용사·부사 <b>뒤</b>(strong enough)에 와야 해요. 시험 단골 어순입니다!", FOX_T) + rule(
         "<b>형용사/부사 + enough + to부정사</b> = ~할 만큼 충분히 …한/하게<br>"
         "⚠️ 어순 주의: strong <b>enough</b> (⭕) / <b>enough</b> strong (❌)<br>"
         "= <b>so + 형용사/부사 + that + 주어 + can / could + 동사원형</b><br>"
         "예) He is rich <b>enough to</b> buy the car. = He is <b>so</b> rich <b>that</b> he <b>can</b> buy the car."),
     "qs": [q("Minho is ____ to join the school basketball team.", ["tall enough", "enough tall", "too tall"], 0,
              "부사 enough는 형용사 뒤에 위치하므로 <b>tall enough</b>."),
            q("He is rich enough to buy the car. = He is so rich that he ____ buy the car.", ["can", "can't", "could"], 0,
              "현재시제 긍정 의미의 enough to는 <b>so ~ that + 주어 + can</b>으로 바꿉니다.")]},

    {"tag": "4단계 · 여름 방학 여행", "title": "의미상 주어가 있는 구문의 that절 전환",
     "html": comic("🏖️ 여름 방학 여행 계획을 세워요", [
         ("🏊", [(FOX, 'It is warm enough <b class="v">for us</b> to go swimming!', "l"),
                 (PANDA, 'So it is <b class="r">so</b> warm <b class="r">that we can</b> go swimming!', "r")]),
         ("🎒", [(BEAR, 'Careful! The bag was too heavy <b class="v">for her</b> to lift.', "l"),
                 (PANDA_Q, 'Then the bag was <b class="r">so</b> heavy <b class="r">that she couldn\'t</b> lift it!', "r")]),
     ]) + look("It is warm enough for us to go swimming.을 that절로 바꿀 때, that 뒤의 주어가 왜 it이 아니라 we일까?",
               "수영하러 가는 주체가 의미상 주어 <b>for us</b>이기 때문이에요. that절로 전환할 때는 <b>의미상 주어를 주격(we, she 등)으로 바꿔 that절의 주어</b>로 씁니다.", PANDA_T) + rule(
         "<b>의미상 주어가 있는 구문 → so ~ that절 전환</b><br>"
         "의미상 주어(for + 목적격)가 <b>that절의 주어(주격)</b>가 됩니다.<br>"
         "• It is warm enough <b>for us</b> to go swimming. → It is so warm that <b>we</b> can go swimming.<br>"
         "• The bag was too heavy <b>for her</b> to lift. → The bag was so heavy that <b>she</b> couldn't lift it."),
     "qs": [q("It is warm enough for us to go swimming. = It is so warm that ____ go swimming.", ["we can", "it can", "us can"], 0,
              "의미상 주어 for us가 that절의 주어가 되므로 주격 <b>we can</b>."),
            q("The room is big enough ____ to stay together.", ["for us", "of us", "for we"], 0,
              "big은 일반 형용사이고 for 뒤에는 목적격이 와야 하므로 <b>for us</b>.")]},
]

final = [
    # E 책 설명 예문·규칙 기반 (연습문제 페이지 없음 → E1~E20)
    q("(그가 그 문제를 푸는 것은 쉬웠다.) It was easy ____ him to solve the problem.",
      ["for", "of", "to"], 0,
      "easy는 사람의 성격이 아닌 일반 형용사이므로 의미상 주어 앞에 <b>for</b>를 씁니다.",
      "3-3-E1 for him", "forsubj"),
    q("It was nice ____ you to help us.",
      ["for", "of", "to"], 1,
      "nice(친절한)는 사람의 성격을 나타내는 형용사이므로 <b>of</b>를 씁니다.",
      "3-3-E2 of you", "ofsubj"),
    q("(내가 이 책을 하루 만에 읽는 것은 어렵다.) It is difficult ____ to read this book in a day.",
      ["for I", "for me", "of me", "for my"], 1,
      "일반 형용사(difficult) 뒤의 의미상 주어는 「for + 목적격」이므로 <b>for me</b>.",
      "3-3-E3 for me case", "objcase"),
    q("(그는 너무 빨리 말해서 내가 이해할 수 없다.) He speaks ____ fast for me to understand.",
      ["too", "so", "enough"], 0,
      "부사(fast) 앞에서도 '너무 ~해서 …할 수 없다'는 <b>too</b> + 부사 + to부정사.",
      "3-3-E4 too fast", "tooto"),
    q("I'm too busy to call him back.과 같은 뜻이 되도록 빈칸을 채우면? → I'm so busy that I ____ call him back.",
      ["can", "can't", "couldn't"], 1,
      "현재시제(I'm)의 too ~ to 구문은 「so ~ that + 주어 + <b>can't</b>」로 바꿉니다.",
      "3-3-E5 so busy can't", "toosothat"),
    q("I was too busy to wash the dishes.를 같은 뜻의 문장으로 바르게 바꾼 것은?",
      ["I was so busy that I can't wash the dishes.",
       "I was so busy that I couldn't wash the dishes.",
       "I was too busy that I couldn't wash the dishes.",
       "I was so busy that I could wash the dishes."], 1,
      "과거시제(was)의 too ~ to 구문은 <b>so ~ that + 주어 + couldn't</b>로 전환합니다.",
      "3-3-E6 was too busy", "toosothat"),
    q("(이 물은 마실 만큼 충분히 깨끗하다.) This water is ____ to drink.",
      ["clean enough", "enough clean", "too clean"], 0,
      "부사 enough는 수식하는 형용사 뒤에 오므로 <b>clean enough</b>.",
      "3-3-E7 clean enough", "enoughorder"),
    q("He is rich enough to buy the car.와 같은 뜻이 되도록 빈칸을 채우면? → He is so rich that he ____ buy the car.",
      ["can", "can't", "couldn't"], 0,
      "현재시제 「형용사 + enough + to부정사」는 「so ~ that + 주어 + <b>can</b>」으로 바꿉니다.",
      "3-3-E8 so rich can", "enoughsothat"),
    q("It is dangerous ____ children to swim in this river.",
      ["for", "of", "with"], 0,
      "dangerous(위험한)는 사람의 성격이 아닌 일반 형용사이므로 <b>for</b>를 씁니다.",
      "3-3-E9 dangerous for", "forsubj"),
    q("It is warm enough for us to go swimming.을 that절로 바르게 전환한 것은?",
      ["It is so warm that it can go swimming.",
       "It is so warm that us can go swimming.",
       "It is so warm that we can go swimming.",
       "It is so warm that we can't go swimming."], 2,
      "의미상 주어 for us가 that절의 주어(<b>we</b>)가 되어 <b>It is so warm that we can go swimming.</b>",
      "3-3-E10 so warm that we", "enoughsothat"),
    q("Jack is ____ to carry it alone.",
      ["strong enough", "enough strong"], 0,
      "시험 point! enough는 수식하는 형용사 뒤에 위치해야 하므로 <b>strong enough</b>.",
      "3-3-E11 strong enough", "enoughorder"),
    q("It was very kind ____ her to show me the way.",
      ["for", "of", "to"], 1,
      "kind(친절한)는 사람의 성격을 나타내는 형용사이므로 <b>of</b>를 씁니다.",
      "3-3-E12 kind of", "ofsubj"),
    q("It was rude ____ him to leave without saying goodbye.",
      ["for", "of", "at"], 1,
      "rude(무례한)는 사람의 성향을 나타내는 형용사이므로 <b>of</b>를 씁니다.",
      "3-3-E13 rude of", "ofsubj"),
    q("(그녀가 그의 조언을 따른 것은 현명했다.) It was wise ____ to follow his advice.",
      ["of she", "of her", "for her", "of hers"], 1,
      "wise는 사람의 성향 형용사이고 of 뒤에는 목적격이 와야 하므로 <b>of her</b>.",
      "3-3-E14 wise of her", "objcase"),
    q("It is hard ____ students to get up early in winter.",
      ["for", "of", "by"], 0,
      "hard(어려운)는 일반 형용사이므로 의미상 주어 앞에 <b>for</b>를 씁니다.",
      "3-3-E15 hard for", "forsubj"),
    q("(그는 너무 피곤해서 숙제를 끝낼 수 없었다.) He was ____ to finish his homework.",
      ["too tired", "tired enough", "so tired"], 0,
      "'너무 피곤해서 ~할 수 없었다'는 부정 의미이므로 <b>too tired</b> to finish.",
      "3-3-E16 too tired", "tooto"),
    q("(그 상자는 너무 무거워서 들 수 없다.) The box is ____ heavy to lift.",
      ["too", "enough", "very"], 0,
      "'너무 ~해서 …할 수 없다'는 「<b>too</b> + 형용사 + to부정사」로 표현합니다.",
      "3-3-E17 too heavy", "tooto"),
    q("My sister is so young that she can't watch this movie.와 같은 뜻의 문장은?",
      ["My sister is too young to watch this movie.",
       "My sister is young enough to watch this movie.",
       "My sister is enough young to watch this movie.",
       "My sister is too young not to watch this movie."], 0,
      "「so ~ that + 주어 + can't」는 「<b>too ~ to부정사</b>」로 바꿉니다. (not을 넣지 않음)",
      "3-3-E18 so young that", "toosothat"),
    q("(그녀는 그 기차를 탈 만큼 충분히 빨리 달렸다.) She ran ____ to catch the train.",
      ["enough fast", "fast enough", "too fast"], 1,
      "enough는 부사(fast)를 꾸밀 때도 뒤에 위치하므로 <b>fast enough</b>.",
      "3-3-E19 fast enough", "enoughorder"),
    q("She was smart enough to solve the puzzle.를 that절로 바르게 전환한 것은?",
      ["She was so smart that she can solve the puzzle.",
       "She was so smart that she could solve the puzzle.",
       "She was so smart that she couldn't solve the puzzle.",
       "She was too smart that she could solve the puzzle."], 1,
      "과거시제(was)의 enough to 구문은 「so ~ that + 주어 + <b>could</b>」로 전환합니다.",
      "3-3-E20 enough to could", "enoughsothat"),
]

B = Bank("3-3")
b = B.add
# forsubj (6)
b("forsubj", "It is necessary ____ students to wear a helmet on a bike.", ["for", "of"], 0,
  "necessary(필요한)는 일반 형용사이므로 의미상 주어 앞에 <b>for</b>.")
b("forsubj", "It was impossible ____ me to finish the puzzle in five minutes.", ["of", "for"], 1,
  "impossible(불가능한)는 일반 형용사이므로 <b>for</b> me.")
b("forsubj", "It is fun ____ kids to build a snowman in winter.", ["for", "of", "to"], 0,
  "fun(재미있는)은 사람의 성격이 아닌 일반 형용사이므로 <b>for</b> kids.")
b("forsubj", "It is safe ____ people to cross the street at the green light.", ["of", "for"], 1,
  "safe(안전한)는 일반 형용사이므로 <b>for</b> people.")
b("forsubj", "It was exciting ____ us to watch the baseball game at the stadium.", ["for", "of"], 0,
  "exciting(신나는)은 사람의 성격이 아닌 일반 형용사이므로 <b>for</b> us.")
b("forsubj", "It is useful ____ beginners to keep an English diary.", ["of", "for", "with"], 1,
  "useful(유용한)는 일반 형용사이므로 <b>for</b> beginners.")
# ofsubj (7)
b("ofsubj", "It was foolish ____ him to believe the fake news.", ["for", "of"], 1,
  "foolish(어리석은)는 사람의 성향을 나타내는 형용사이므로 <b>of</b> him.")
b("ofsubj", "It is honest ____ you to tell the truth right away.", ["of", "for"], 0,
  "honest(정직한)는 사람의 성격을 나타내는 형용사이므로 <b>of</b> you.")
b("ofsubj", "It was careful ____ Minji to check her answers twice.", ["for", "of", "to"], 1,
  "careful(신중한)은 사람의 성향을 나타내는 형용사이므로 <b>of</b> Minji.")
b("ofsubj", "It was brave ____ the boy to save the lost puppy.", ["of", "for"], 0,
  "brave(용감한)는 사람의 성격을 나타내는 형용사이므로 <b>of</b> the boy.")
b("ofsubj", "It was polite ____ him to greet his teacher this morning.", ["for", "of"], 1,
  "polite(예의 바른)는 사람의 성향을 나타내는 형용사이므로 <b>of</b> him.")
b("ofsubj", "It was clever ____ her to fix the broken desk by herself.", ["of", "for"], 0,
  "clever(영리한)는 사람의 성격을 나타내는 형용사이므로 <b>of</b> her.")
b("ofsubj", "It was kind ____ your dad to drive us to the station.", ["for", "of"], 1,
  "kind(친절한)는 사람의 성격을 나타내는 형용사이므로 <b>of</b> your dad.")
# objcase (6)
b("objcase", "It was easy ____ to learn how to ride a skateboard.", ["for he", "for him", "for his"], 1,
  "전치사 for 뒤에는 목적격이 와야 하므로 <b>for him</b>.")
b("objcase", "It was nice ____ to bring snacks for the whole class.", ["of they", "of their", "of them"], 2,
  "nice 뒤에는 「of + 목적격」이 와야 하므로 <b>of them</b>.")
b("objcase", "It is important ____ to sleep eight hours every night.", ["for we", "for us", "for our"], 1,
  "important 뒤에는 「for + 목적격」이 와야 하므로 <b>for us</b>.")
b("objcase", "It was careless ____ to forget the umbrella on a rainy day.", ["of her", "of she", "of hers"], 0,
  "careless(부주의한) 뒤에는 「of + 목적격」이므로 <b>of her</b>.")
b("objcase", "It is hard ____ to wake up before six on weekends.", ["for I", "for my", "for me"], 2,
  "전치사 for 뒤에는 목적격이 와야 하므로 <b>for me</b>.")
b("objcase", "(그가 그 노래를 부르는 것은 어렵지 않았다.) It wasn't hard ____ that song.",
  ["for him to sing", "to sing for him", "for he to sing"], 0,
  "의미상 주어(for + 목적격)는 to부정사 바로 앞에 오므로 <b>for him to sing</b>.")
# tooto (6)
b("tooto", "(그 수프는 너무 짜서 먹을 수 없다.) The soup is ____ salty to eat.", ["too", "so", "enough"], 0,
  "'너무 ~해서 …할 수 없다'는 「<b>too</b> + 형용사 + to부정사」.")
b("tooto", "(나는 너무 졸려서 영화를 끝까지 볼 수 없었다.) I was ____ sleepy to watch the end of the movie.",
  ["enough", "too", "so"], 1,
  "부정 의미('너무 졸려서 볼 수 없었다')는 <b>too</b> sleepy to watch.")
b("tooto", "(그 바지는 너무 작아서 입을 수 없다.) These pants are ____ small for me to wear.",
  ["too", "very", "enough"], 0,
  "'너무 작아서 입을 수 없다'는 <b>too</b> small for me to wear.")
b("tooto", "(그는 너무 늦게 일어나서 버스를 탈 수 없었다.) He got up ____ late to catch the bus.",
  ["so", "too", "enough"], 1,
  "부사(late) 앞에서도 '너무 ~해서 …할 수 없다'는 <b>too</b> late to catch.")
b("tooto", "(그 강은 너무 깊어서 건널 수 없다.) The river is ____ to cross.",
  ["too deep", "deep enough", "so deep"], 0,
  "'너무 깊어서 건널 수 없다'는 부정 의미이므로 <b>too deep</b> to cross.")
b("tooto", "(그녀는 너무 부끄러워서 무대 위에서 노래할 수 없었다.) She was ____ to sing on stage.",
  ["shy enough", "too shy", "so shy"], 1,
  "'너무 부끄러워서 ~할 수 없었다'는 <b>too shy</b> to sing.")
# toosothat (6)
b("toosothat", "I am too full to eat dessert. = I am so full that I ____ eat dessert.",
  ["can't", "couldn't", "can"], 0,
  "현재시제(am)의 too ~ to는 「so ~ that + 주어 + <b>can't</b>」로 바꿉니다.")
b("toosothat", "He was too weak to walk up the stairs. = He was so weak that he ____ walk up the stairs.",
  ["can't", "couldn't", "could"], 1,
  "과거시제(was)의 too ~ to는 「so ~ that + 주어 + <b>couldn't</b>」로 바꿉니다.")
b("toosothat", "The music was too loud for me to study. = The music was so loud that ____ study.",
  ["I couldn't", "I can't", "it couldn't"], 0,
  "의미상 주어 for me → 주어 I, 과거시제(was) → couldn't이므로 <b>I couldn't</b>.")
b("toosothat", "This shirt is too expensive for him to buy. = This shirt is so expensive that ____ buy it.",
  ["he can", "he couldn't", "he can't"], 2,
  "현재시제(is)이고 의미상 주어가 for him이므로 <b>he can't</b>.")
b("toosothat", "She was so tired that she couldn't open her eyes. = She was ____ to open her eyes.",
  ["too tired", "tired enough", "so tired"], 0,
  "「so ~ that + 주어 + couldn't」는 「<b>too ~ to부정사</b>」로 바꿀 수 있습니다.")
b("toosothat", "The weather is so cold that we can't go camping. = The weather is ____ for us to go camping.",
  ["cold enough", "too cold", "so cold"], 1,
  "「so ~ that + we can't」는 「<b>too cold</b> for us to ~」로 전환합니다.")
# enoughorder (6)
b("enoughorder", "(민수는 혼자 여행할 만큼 충분히 나이가 많다.) Minsu is ____ to travel alone.",
  ["enough old", "old enough"], 1,
  "부사 enough는 형용사 뒤에 위치하므로 <b>old enough</b>.")
b("enoughorder", "(이 가방은 노트북을 넣을 만큼 충분히 크다.) This bag is ____ to hold my laptop.",
  ["big enough", "enough big"], 0,
  "형용사 + enough 어순이므로 <b>big enough</b>.")
b("enoughorder", "(그녀는 일등을 할 만큼 충분히 열심히 공부했다.) She studied ____ to win first place.",
  ["enough hard", "hard enough"], 1,
  "enough는 부사(hard)를 꾸밀 때도 뒤에 오므로 <b>hard enough</b>.")
b("enoughorder", "(그의 목소리는 뒷줄에서도 들을 만큼 충분히 컸다.) His voice was ____ to hear from the back row.",
  ["loud enough", "enough loud", "too loud"], 0,
  "'충분히 크다'는 형용사 + enough 어순인 <b>loud enough</b>.")
b("enoughorder", "(그는 팀에 들어갈 만큼 충분히 축구를 잘했다.) He played soccer ____ to join the team.",
  ["enough well", "too well", "well enough"], 2,
  "부사(well) + enough 어순이므로 <b>well enough</b>.")
b("enoughorder", "(그 빛은 우리가 책을 읽을 만큼 충분히 밝다.) The light is ____ for us to read.",
  ["bright enough", "enough bright"], 0,
  "형용사(bright) + enough 어순이므로 <b>bright enough</b>.")
# enoughsothat (7)
b("enoughsothat", "Yuna is tall enough to reach the top shelf. = Yuna is so tall that she ____ reach the top shelf.",
  ["can", "can't", "could"], 0,
  "현재시제(is)의 enough to는 「so ~ that + 주어 + <b>can</b>」으로 바꿉니다.")
b("enoughsothat", "He woke up early enough to catch the first bus. = He woke up so early that he ____ catch the first bus.",
  ["can", "could", "couldn't"], 1,
  "과거시제(woke up)의 enough to는 「so ~ that + 주어 + <b>could</b>」로 바꿉니다.")
b("enoughsothat", "The lake is clear enough for us to see the fish. = The lake is so clear that ____ see the fish.",
  ["we can", "it can", "us can"], 0,
  "의미상 주어 for us가 that절의 주어가 되므로 주격 <b>we can</b>.")
b("enoughsothat", "The question was easy enough for her to answer. = The question was so easy that ____ answer it.",
  ["she can", "her could", "she could"], 2,
  "의미상 주어 for her → 주어 she, 과거시제(was) → could이므로 <b>she could</b>.")
b("enoughsothat", "The park is close enough for them to walk there. = The park is so close that ____ walk there.",
  ["they can", "them can", "they could"], 0,
  "의미상 주어 for them → 주어 they, 현재시제(is) → can이므로 <b>they can</b>.")
b("enoughsothat", "Tom is so clever that he can fix the computer. = Tom is ____ to fix the computer.",
  ["too clever", "clever enough", "enough clever"], 1,
  "「so ~ that + 주어 + can」은 「<b>형용사 + enough + to부정사</b>」로 전환합니다.")
b("enoughsothat", "The wind was so strong that we could fly a kite. = The wind was ____ for us to fly a kite.",
  ["too strong", "enough strong", "strong enough"], 2,
  "「so ~ that + we could」는 「<b>strong enough</b> for us to ~」로 바꿉니다.")

save(sys.argv[1], "3-3", "중학영문법 클리어 2 · Chapter 3 Unit 3",
     "중학영문법클리어2.pdf (Google Drive) Chapter 3 Unit 3: to부정사의 의미상 주어, to부정사 구문",
     CONCEPTS,
     "이제 배운 개념을 섞어서 실전 20문제를 풀어 봅니다. 먼저 <b>① 성격 형용사인지 일반 형용사인지(of/for + 목적격), "
     "② 부정(too ~ to)인지 긍정(enough to)인지, ③ 어순(형용사/부사 + enough)과 시제(can't/couldn't, can/could)</b>를 차례로 확인해 보세요.",
     steps, final, B.items,
     "⭐ <b>핵심 정리</b> · 의미상 주어: 일반 형용사 <b>for + 목적격</b> / 성격·성향 형용사(kind, nice, rude, wise 등) <b>of + 목적격</b> · "
     "<b>too + 형/부 + to부정사</b> = so ~ that + 주어 + <b>can't / couldn't</b> · "
     "<b>형/부 + enough + to부정사</b>(어순 주의!) = so ~ that + 주어 + <b>can / could</b> (의미상 주어 → that절 주어)")
