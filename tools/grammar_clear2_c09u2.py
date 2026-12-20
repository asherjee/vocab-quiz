# 중학영문법 클리어 2 Chapter 9 Unit 2 (목적격보어가 필요한 동사) → content/grammar/clear2-c09u2.json
# 연습문제 쪽이 누락되어 책 설명 예문·핵심 동사 기반 문제로 구성. 실전 20 = E20 (책 예문 12 + 책 제시 동사 활용 8)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, FOX_T

CONCEPTS = {
    "noun": "명사 목적격보어 (make·call·name·elect + 목적어 + 명사)",
    "adj": "형용사 목적격보어 (make·keep·find + 목적어 + 형용사, 부사 불가)",
    "toinf": "to부정사 목적격보어 (want·tell·advise·allow·expect·ask + 목적어 + to부정사)",
    "causative": "사역동사 형태 (make·have·let + 목적어 + 동사원형)",
    "causmean": "사역동사 의미 구별 (make 시키다 / have 하게 하다 / let 허락하다)",
    "percbase": "지각동사 + 동사원형 (see·watch·hear·feel + 목적어 + 동사원형)",
    "percing": "지각동사 + 현재분사 (진행 중인 동작 강조, to부정사 불가)",
}

steps = [
 {"tag": "1단계 · 동아리 선거와 청소", "title": "명사 · 형용사 목적격보어",
  "html": comic("🗳️ 핍이 동아리 회장으로 뽑히고 동아리방을 정리해요", [
      ("🏆", [(PANDA, "We elected Pip <b class=\"v\">president</b> of our club!", "l"),
              (FOX, "Thanks! Everyone calls me <b class=\"v\">Captain Pip</b> now.", "r")]),
      ("🧹", [(BEAR, "Let's keep the club room <b class=\"r\">clean</b>.", "l"),
              (PANDA, "Good idea! A neat room makes us <b class=\"r\">happy</b>.", "r")]),
    ]) + look("목적어(Pip, me, the club room, us) 뒤에 온 president와 clean은 각각 어떤 품사이고, 누구를 설명할까?",
      "<b>president</b>는 <b>명사</b>(Pip = 회장), <b>clean</b>은 <b>형용사</b>(동아리방의 상태 = 깨끗한)예요. "
      "둘 다 목적어의 정체나 상태를 보충 설명하는 <b>목적격보어</b>예요.") + rule(
      "<b>「주어 + 동사 + 목적어 + 목적격보어」</b> 어순으로 목적어의 성질·상태·동작을 보충 설명해요.<br>"
      "<b>명사 보어</b>: make, call, name, elect + 목적어 + 명사 (I called the cat <b>Coco</b>.)<br>"
      "<b>형용사 보어</b>: make, keep, find + 목적어 + 형용사 (She keeps her room <b>tidy</b>. / tidily ❌)"),
  "qs": [q("She keeps her desk ____.", ["clean", "cleanly"], 0, "keep + 목적어 + 형용사(목적격보어) → <b>clean</b>. (부사 불가)"),
         q("(그들은 그를 회장으로 뽑았다.) They ____ him president.", ["wanted", "elected"], 1, "‘~을 …로 뽑다’는 <b>elected</b> + 목적어 + 명사예요.")]},
 {"tag": "2단계 · 중간고사 준비", "title": "to부정사 목적격보어",
  "html": comic("📚 시험을 앞두고 곰 아저씨가 조언을 해 줘요", [
      ("😟", [(FOX_T, "I'm nervous about the math test.", "l"),
              (BEAR, "I advise you <b class=\"v\">to review</b> your notes first.", "r")]),
      ("📝", [(PANDA, "Our teacher told us <b class=\"v\">to solve</b> ten problems.", "l"),
              (FOX, "She also expects us <b class=\"v\">to do</b> our best!", "r")]),
      ("☕", [(BEAR, "Don't worry. I want you <b class=\"r\">to take</b> a short break, too.", "l")]),
    ]) + look("advise, tell, expect, want 뒤에 목적어가 오고, 그다음 동사 형태는 모두 어떻게 생겼을까?",
      "모두 <b>to + 동사원형(to부정사)</b> 형태예요. 목적어에게 앞으로 ~하라고 말·부탁·조언·기대할 때 쓰는 동사들은 "
      "목적격보어로 <b>to부정사</b>를 써요.") + rule(
      "<b>want, tell, advise, allow, expect, ask</b> + 목적어 + <b>to부정사</b><br>"
      "예: They told me <b>to cheer up</b>. / The doctor advised me <b>to rest</b>.<br>"
      "동사원형(cheer up ❌)이나 현재분사(cheering up ❌)를 쓰지 않도록 주의해요."),
  "qs": [q("My mom wants me ____ a doctor.", ["to become", "become"], 0, "want + 목적어 + to부정사 → <b>to become</b>."),
         q("The teacher told us ____ quiet in the library.", ["stay", "to stay"], 1, "tell + 목적어 + to부정사 → <b>to stay</b>.")]},
 {"tag": "3단계 · 학교 축제 준비", "title": "사역동사 (make · have · let)",
  "html": comic("🎸 축제 공연을 준비하며 연습실에 모였어요", [
      ("🎵", [(FOX, "Mr. Bear <b class=\"v\">let</b> us <b class=\"r\">use</b> the music room!", "l"),
              (PANDA, "Awesome! He <b class=\"v\">had</b> me <b class=\"r\">check</b> the speakers.", "r")]),
      ("🎤", [(FOX_Q, "The rehearsal <b class=\"v\">made</b> me <b class=\"r\">feel</b> nervous.", "l"),
              (PANDA, "Don't worry! Our song will <b class=\"v\">make</b> everyone <b class=\"r\">smile</b>.", "r")]),
    ]) + look("let, have, make 뒤의 목적격보어(use, check, feel, smile)는 to부정사 동사들과 어떻게 다를까?",
      "앞에 <b>to가 없는 동사원형</b>이에요. 사역동사(make, have, let)는 목적격보어로 반드시 <b>동사원형</b>을 써요.") + rule(
      "<b>사역동사 (make, have, let) + 목적어 + 동사원형</b> (to부정사 ❌)<br>"
      "• <b>make</b>: ~하게 시키다·만들다 (The movie made him <b>cry</b>.)<br>"
      "• <b>have</b>: ~하게 하다 (The teacher had us <b>solve</b> the problem.)<br>"
      "• <b>let</b>: ~하게 허락하다 (Mom let me <b>play</b> games.)"),
  "qs": [q("The cold weather made us ____ warm coats.", ["wear", "to wear"], 0, "사역동사 make + 목적어 + 동사원형 → <b>wear</b>."),
         q("(엄마는 내가 영화를 보게 허락하셨다.) Mom ____ me watch a movie.", ["told", "let"], 1, "‘~하게 허락하다’ 뜻의 사역동사는 <b>let</b>이에요.")]},
 {"tag": "4단계 · 축제 무대 구경", "title": "지각동사 (see · watch · hear · feel)",
  "html": comic("🎉 드디어 학교 축제 본 무대가 시작됐어요", [
      ("🎶", [(PANDA, "I <b class=\"v\">heard</b> someone <b class=\"r\">sing</b> in the hall!", "l"),
              (FOX_Q, "Look! I <b class=\"v\">saw</b> him <b class=\"r\">playing</b> the guitar on stage!", "r")]),
      ("🕺", [(BEAR, "We <b class=\"v\">watched</b> the team <b class=\"r\">dancing</b> together.", "l"),
              (PANDA, "I could <b class=\"v\">feel</b> the floor <b class=\"r\">shake</b>!", "r")]),
    ]) + look("hear, see, watch, feel 뒤에 동사원형(sing, shake)도 오고 -ing(playing, dancing)도 왔어요. 차이는 뭘까?",
      "지각동사 뒤에는 <b>동사원형</b>과 <b>현재분사(-ing)</b> 둘 다 쓸 수 있어요. "
      "<b>동작이 진행 중임</b>을 강조할 때 <b>-ing</b>를 써요. 단, <b>to부정사</b>는 절대 쓸 수 없어요!", FOX_T) + rule(
      "<b>지각동사 (see, watch, hear, feel) + 목적어 + 동사원형 / 현재분사(-ing)</b><br>"
      "• 기본(동사원형): I heard someone <b>sing</b>. / We saw him <b>play</b> football.<br>"
      "• 진행 중인 동작 강조: He watched her <b>dancing</b> on the stage.<br>"
      "• 시험 함정: 지각동사 + 목적어 + <b>to부정사 ❌</b> (saw someone to wave ❌)"),
  "qs": [q("I heard a bird ____ outside the window.", ["sing", "to sing"], 0, "지각동사 hear + 목적어 + 동사원형 → <b>sing</b>. (to부정사 불가)"),
         q("(진행 강조) We watched the kids ____ in the yard.", ["to play", "playing"], 1, "지각동사 뒤 진행 중인 동작 강조 → <b>playing</b>.")]},
]

final = [
 # 책 설명 예문 기반 (E1 ~ E12)
 q("(나는 그 고양이를 Coco라고 불렀다.) I called ____.", ["the cat Coco", "Coco the cat", "the cat to Coco"], 0,
   "call + 목적어(the cat) + 명사 목적격보어(Coco) 어순 → <b>the cat Coco</b>.", "9-2-E1 call noun", "noun"),
 q("(그녀는 방을 깔끔하게 유지한다.) She keeps her room ____.", ["tidily", "tidy", "to tidy"], 1,
   "keep + 목적어 + 형용사(목적격보어). 부사(tidily)가 아닌 형용사 <b>tidy</b>를 써요.", "9-2-E2 keep tidy", "adj"),
 q("(그들은 나에게 힘내라고 말했다.) They told me ____.", ["cheer up", "cheering up", "to cheer up"], 2,
   "tell은 목적격보어로 to부정사를 써요 → <b>to cheer up</b>.", "9-2-E3 told to", "toinf"),
 q("(그 비는 우리를 집에 머물게 했다.) The rain made us ____ home.", ["stay", "to stay", "stayed"], 0,
   "사역동사 make + 목적어 + 동사원형 → <b>stay</b>.", "9-2-E4 made stay", "causative"),
 q("(그 영화는 그를 울게 했다.) The movie ____ him cry.", ["let", "made", "asked"], 1,
   "‘~하게 만들다’라는 원인·결과를 나타내는 사역동사는 <b>made</b>예요.", "9-2-E5 movie made", "causmean"),
 q("(선생님은 우리에게 그 문제를 풀게 했다.) The teacher ____ us solve the problem.", ["told", "let", "had"], 2,
   "‘~하게 하다’ 의미의 사역동사는 <b>had</b>예요. (let은 ‘허락하다’, told는 to solve 필요)", "9-2-E6 had solve", "causmean"),
 q("(엄마는 내가 게임을 하게 허락했다.) Mom ____ me play games.", ["let", "made", "had"], 0,
   "‘~하게 허락하다’라는 의미의 사역동사는 <b>let</b>이에요.", "9-2-E7 let play", "causmean"),
 q("Mom made me ____ English.", ["to study", "study", "studying"], 1,
   "사역동사 make 뒤의 목적격보어는 동사원형 → <b>study</b>. (to부정사 불가)", "9-2-E8 made study", "causative"),
 q("(나는 누군가가 노래하는 것을 들었다.) I heard someone ____.", ["to sing", "sing", "sang"], 1,
   "지각동사 hear + 목적어 + 동사원형(또는 -ing) → <b>sing</b>. (to부정사·과거형 불가)", "9-2-E9 heard sing", "percbase"),
 q("(우리는 그가 축구하는 것을 보았다.) We saw him ____ football.", ["play", "to play", "played"], 0,
   "지각동사 see + 목적어 + 동사원형 → <b>play</b>. (to부정사 불가)", "9-2-E10 saw play", "percbase"),
 q("(그는 그녀가 무대에서 춤추고 있는 것을 지켜보았다.) He watched her ____ on the stage.", ["to dance", "danced", "dancing"], 2,
   "지각동사 watch 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>dancing</b>.", "9-2-E11 watched dancing", "percing"),
 q("(나는 누군가가 나에게 손을 흔들고 있는 것을 보았다.) I saw someone ____ to me.", ["to wave", "waving", "waved"], 1,
   "지각동사 see 뒤에 진행 강조 시 현재분사 <b>waving</b>을 써요. (to부정사 불가)", "9-2-E12 saw waving", "percing"),
 # 책 제시 핵심 동사 활용 (E13 ~ E20)
 q("(우리는 민수를 반장으로 뽑았다.) ____",
   ["We elected Minsu class president.", "We elected class president Minsu.", "We elected Minsu to class president."], 0,
   "elect + 목적어(Minsu) + 명사 목적격보어(class president) → <b>We elected Minsu class president.</b>", "9-2-E13 elect noun", "noun"),
 q("(나는 그 과학 문제가 쉽다는 것을 알았다.) I found the science problem ____.", ["easily", "easy", "to easy"], 1,
   "find + 목적어 + 형용사(목적격보어). 부사(easily)가 아닌 형용사 <b>easy</b>를 써요.", "9-2-E14 find easy", "adj"),
 q("(그 소식은 나를 매우 행복하게 만들었다.) ____",
   ["The news made me very happily.", "The news made me very happy.", "The news made very happy me."], 1,
   "make + 목적어(me) + 형용사(very happy) 어순이며 부사(happily)는 불가 → <b>The news made me very happy.</b>", "9-2-E15 make happy", "adj"),
 q("(의사는 나에게 물을 많이 마시라고 조언했다.) The doctor advised me ____ a lot of water.", ["drink", "drinking", "to drink"], 2,
   "advise + 목적어 + to부정사 → <b>to drink</b>.", "9-2-E16 advise to", "toinf"),
 q("(선생님은 우리가 사전 쓰는 것을 허락하셨다.) ____",
   ["The teacher allowed us use a dictionary.", "The teacher allowed us to use a dictionary.", "The teacher allowed us using a dictionary."], 1,
   "allow는 목적격보어로 to부정사를 써요 → <b>The teacher allowed us to use a dictionary.</b>", "9-2-E17 allow to", "toinf"),
 q("(나는 내 동생에게 바닥을 청소하게 했다.) ____",
   ["I had my brother to clean the floor.", "I had my brother cleans the floor.", "I had my brother clean the floor."], 2,
   "사역동사 have + 목적어 + 동사원형 → <b>I had my brother clean the floor.</b>", "9-2-E18 have clean", "causative"),
 q("(나는 땅이 흔들리는 것을 느꼈다.) I felt the ground ____.", ["to shake", "shook", "shake"], 2,
   "지각동사 feel + 목적어 + 동사원형 → <b>shake</b>. (to부정사·과거형 불가)", "9-2-E19 feel shake", "percbase"),
 q("(나는 밖에서 비가 내리고 있는 소리를 들었다.) ____",
   ["I heard the rain falling outside.", "I heard the rain to fall outside.", "I heard the rain fell outside."], 0,
   "지각동사 hear 뒤에 진행 중인 동작 강조 시 현재분사(-ing) → <b>I heard the rain falling outside.</b>", "9-2-E20 hear falling", "percing"),
]

B = Bank("9-2")
b = B.add
# noun (6)
b("noun", "(우리는 그 강아지를 Lucky라고 이름 지었다.) We named ____.", ["the puppy Lucky", "Lucky the puppy", "the puppy to Lucky"], 0,
  "name + 목적어(the puppy) + 명사 목적격보어(Lucky) 어순 → <b>the puppy Lucky</b>.")
b("noun", "(그녀의 친구들은 그녀를 천재라고 부른다.) Her friends call ____.", ["a genius her", "her a genius", "her to a genius"], 1,
  "call + 목적어(her) + 명사 목적격보어(a genius) → <b>her a genius</b>.")
b("noun", "(우리 반은 지호를 팀 주장으로 뽑았다.) Our class elected ____.", ["team captain Jiho", "Jiho to team captain", "Jiho team captain"], 2,
  "elect + 목적어(Jiho) + 명사 목적격보어(team captain) → <b>Jiho team captain</b>.")
b("noun", "(그 노래는 그를 유명한 가수로 만들었다.) The song made him ____.", ["a famous singer", "famously", "to a famous singer"], 0,
  "make + 목적어 + 명사 목적격보어 → <b>a famous singer</b>.")
b("noun", "(사람들은 그 도시를 ‘빛의 도시’라고 부른다.) People ____ the city 'the City of Light'.", ["keep", "call", "want"], 1,
  "‘~을 …라고 부르다’는 <b>call</b> + 목적어 + 명사예요.")
b("noun", "(그들은 아기의 이름을 민지라고 지었다.) They ____ their baby Minji.", ["told", "found", "named"], 2,
  "‘~에게 …라고 이름 짓다’는 <b>named</b> + 목적어 + 명사예요.")
# adj (6)
b("adj", "(이 코트는 겨울에 너를 따뜻하게 유지해 줄 거야.) This coat will keep you ____ in winter.", ["warm", "warmly", "warmth"], 0,
  "keep + 목적어 + 형용사(목적격보어). 부사(warmly)가 아닌 형용사 <b>warm</b>을 써요.")
b("adj", "(나는 그 책이 흥미롭다는 것을 알게 되었다.) I found the book ____.", ["interestingly", "interesting", "interest"], 1,
  "find + 목적어 + 형용사(목적격보어) → <b>interesting</b>.")
b("adj", "(좋은 음악은 나를 차분하게 만든다.) Good music makes me ____.", ["calmly", "to calm", "calm"], 2,
  "make + 목적어 + 형용사(목적격보어). 부사(calmly)는 쓸 수 없어요 → <b>calm</b>.")
b("adj", "(우유를 냉장고에 넣어 차갑게 보관해라.) Keep the milk ____ in the fridge.", ["cold", "coldly", "to cold"], 0,
  "keep + 목적어 + 형용사(목적격보어) → <b>cold</b>.")
b("adj", "(우리는 그 새로운 게임이 매우 재미있다는 것을 알았다.) We found the new game very ____.", ["excitedly", "exciting", "excite"], 1,
  "find + 목적어 + 형용사. 게임의 성질을 설명하므로 형용사 <b>exciting</b>이 맞아요.")
b("adj", "(긴 산책은 그 강아지를 졸리게 만들었다.) The long walk made the dog ____.", ["sleepily", "to sleep", "sleepy"], 2,
  "make + 목적어 + 형용사(상태 설명) → <b>sleepy</b>.")
# toinf (8)
b("toinf", "(나는 네가 내 생일 파티에 오기를 원한다.) I want you ____ to my birthday party.", ["to come", "come", "coming"], 0,
  "want + 목적어 + to부정사 → <b>to come</b>.")
b("toinf", "(아빠는 나에게 일찍 자라고 말씀하셨다.) Dad told me ____ to bed early.", ["go", "to go", "going"], 1,
  "tell + 목적어 + to부정사 → <b>to go</b>.")
b("toinf", "(선생님은 우리에게 매일 영어를 연습하라고 조언하셨다.) The teacher advised us ____ English every day.", ["practice", "practicing", "to practice"], 2,
  "advise + 목적어 + to부정사 → <b>to practice</b>.")
b("toinf", "(부모님은 내가 밤늦게 밖에 머무는 것을 허락하지 않으신다.) My parents don't allow me ____ out late.", ["to stay", "stay", "staying"], 0,
  "allow + 목적어 + to부정사 → <b>to stay</b>.")
b("toinf", "(우리는 우리 팀이 그 경기에서 이길 것이라고 기대한다.) We expect our team ____ the game.", ["win", "to win", "winning"], 1,
  "expect + 목적어 + to부정사 → <b>to win</b>.")
b("toinf", "(수진은 나에게 창문을 닫아 달라고 부탁했다.) Sujin asked me ____ the window.", ["close", "closing", "to close"], 2,
  "ask + 목적어 + to부정사 → <b>to close</b>.")
b("toinf", "(코치는 선수들에게 경기 전에 몸을 풀라고 말했다.) The coach ____ the players to warm up before the match.", ["told", "made", "let"], 0,
  "목적격보어가 to부정사(to warm up)이므로 <b>told</b>가 맞아요. (made·let은 동사원형)")
b("toinf", "(내 친구는 나에게 그 영화를 보라고 조언했다.) My friend ____ me to watch that movie.", ["had", "advised", "let"], 1,
  "목적격보어가 to부정사(to watch)이므로 <b>advised</b>가 맞아요. (had·let은 동사원형)")
# causative (6)
b("causative", "(엄마는 나에게 내 방을 청소하게 하셨다.) Mom made me ____ my room.", ["clean", "to clean", "cleaned"], 0,
  "사역동사 make + 목적어 + 동사원형 → <b>clean</b>.")
b("causative", "(선생님은 민아에게 그 시를 크게 읽게 하셨다.) The teacher had Mina ____ the poem aloud.", ["to read", "read", "reads"], 1,
  "사역동사 have + 목적어 + 동사원형 → <b>read</b>.")
b("causative", "(형은 내가 자신의 자전거를 빌리게 허락해 주었다.) My brother let me ____ his bike.", ["to borrow", "borrowed", "borrow"], 2,
  "사역동사 let + 목적어 + 동사원형 → <b>borrow</b>.")
b("causative", "(그 춤 동영상은 우리 모두를 웃게 만들었다.) The dance video made all of us ____.", ["laugh", "to laugh", "laughed"], 0,
  "사역동사 make + 목적어 + 동사원형 → <b>laugh</b>.")
b("causative", "(우리 이모는 우리가 거실에서 보드게임을 하게 허락하셨다.) My aunt let us ____ board games in the living room.", ["to play", "play", "playing"], 1,
  "사역동사 let + 목적어 + 동사원형 → <b>play</b>. (to부정사·-ing 불가)")
b("causative", "(아빠는 나에게 저녁 식사 전에 식탁을 차리게 하셨다.) Dad had me ____ the table before dinner.", ["to set", "sets", "set"], 2,
  "사역동사 have + 목적어 + 동사원형 → <b>set</b>.")
# causmean (6)
b("causmean", "(아빠는 내가 주말에 늦잠 자는 것을 허락하셨다.) Dad ____ me sleep late on weekends.", ["let", "made", "had"], 0,
  "‘~하게 허락하다’라는 뜻의 사역동사는 <b>let</b>이에요.")
b("causmean", "(그 슬픈 이야기는 많은 사람들을 울게 했다.) The sad story ____ many people cry.", ["let", "made", "asked"], 1,
  "‘~하게 만들다’라는 원인을 나타내는 사역동사는 <b>made</b>예요.")
b("causmean", "(선생님은 우리에게 짝과 함께 대화 연습을 하게 하셨다.) The teacher ____ us practice the dialogue in pairs.", ["told", "let", "had"], 2,
  "‘~하게 하다’ 뜻의 사역동사 <b>had</b>가 맞아요. (let은 ‘허락하다’, told는 to practice 필요)")
b("causmean", "(도서관 사서는 내가 책을 일주일 더 빌리게 허락해 주었다.) The librarian ____ me keep the book for another week.", ["let", "made", "had"], 0,
  "‘~하게 허락하다’를 뜻하는 사역동사는 <b>let</b>이에요.")
b("causmean", "(그 재미있는 만화는 지민이를 크게 웃게 만들었다.) The funny comic ____ Jimin laugh loudly.", ["let", "made", "wanted"], 1,
  "‘~하게 만들다’라는 의미이고 뒤에 동사원형 laugh가 왔으므로 <b>made</b>가 맞아요.")
b("causmean", "(매니저는 직원에게 회의 자료를 준비하게 했다.) The manager ____ the worker prepare the meeting notes.", ["asked", "let", "had"], 2,
  "뒤에 동사원형 prepare가 왔고 ‘~하게 하다’ 뜻이므로 사역동사 <b>had</b>가 맞아요.")
# percbase (6)
b("percbase", "(나는 누군가가 내 이름을 부르는 것을 들었다.) I heard someone ____ my name.", ["call", "to call", "called"], 0,
  "지각동사 hear + 목적어 + 동사원형 → <b>call</b>. (to부정사 불가)")
b("percbase", "(우리는 해가 바다 위로 떠오르는 것을 보았다.) We watched the sun ____ over the sea.", ["to rise", "rise", "rose"], 1,
  "지각동사 watch + 목적어 + 동사원형 → <b>rise</b>.")
b("percbase", "(그녀는 누군가가 자기 어깨를 건드리는 것을 느꼈다.) She felt someone ____ her shoulder.", ["to touch", "touched", "touch"], 2,
  "지각동사 feel + 목적어 + 동사원형 → <b>touch</b>.")
b("percbase", "(나는 민호가 버스에 타는 것을 보았다.) I saw Minho ____ on the bus.", ["get", "to get", "got"], 0,
  "지각동사 see + 목적어 + 동사원형 → <b>get</b>.")
b("percbase", "(우리는 바람이 나무 사이로 부는 것을 느꼈다.) We felt the wind ____ through the trees.", ["to blow", "blow", "blew"], 1,
  "지각동사 feel + 목적어 + 동사원형 → <b>blow</b>.")
b("percbase", "(나는 옆집 개가 크게 짖는 소리를 들었다.) I heard the dog next door ____ loudly.", ["to bark", "barked", "bark"], 2,
  "지각동사 hear + 목적어 + 동사원형 → <b>bark</b>.")
# percing (6)
b("percing", "(나는 아이들이 공원에서 달리고 있는 것을 보았다.) I saw the children ____ in the park.", ["running", "to run", "ran"], 0,
  "지각동사 see 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>running</b>.")
b("percing", "(우리는 그가 부엌에서 요리하고 있는 것을 지켜보았다.) We watched him ____ in the kitchen.", ["to cook", "cooking", "cooked"], 1,
  "지각동사 watch 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>cooking</b>.")
b("percing", "(그녀는 아기가 옆방에서 울고 있는 소리를 들었다.) She heard the baby ____ in the next room.", ["to cry", "cried", "crying"], 2,
  "지각동사 hear 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>crying</b>.")
b("percing", "(나는 내 심장이 빠르게 뛰고 있는 것을 느꼈다.) I felt my heart ____ fast.", ["beating", "to beat", "beats"], 0,
  "지각동사 feel 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>beating</b>.")
b("percing", "(그는 친구들이 코트에서 농구하고 있는 것을 보았다.) He saw his friends ____ basketball on the court.", ["to play", "playing", "played"], 1,
  "지각동사 see 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>playing</b>.")
b("percing", "(우리는 그녀가 교실에서 피아노를 치고 있는 소리를 들었다.) We heard her ____ the piano in the classroom.", ["to play", "played", "playing"], 2,
  "지각동사 hear 뒤에 진행 중인 동작을 강조할 때 현재분사(-ing)를 써요 → <b>playing</b>.")

save(sys.argv[1], "9-2", "중학영문법 클리어 2 · Chapter 9 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 9 Unit 2: 목적격보어가 필요한 동사",
     CONCEPTS,
     "이제 책 설명 예문과 핵심 동사로 만든 20문제를 섞어서 풀어요. 먼저 <b>동사가 무엇인지(명사·형용사 보어 / to부정사 / 사역동사 / 지각동사)</b> 확인한 뒤 목적격보어의 형태를 고르세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 「주어+동사+목적어+목적격보어」 · 명사(make·call·name·elect) · 형용사(make·keep·find, 부사 ❌) · "
     "to부정사(want·tell·advise·allow·expect·ask) · 사역동사(make 시키다 / have 하게 하다 / let 허락하다) + 동사원형 · "
     "지각동사(see·watch·hear·feel) + 동사원형 / 현재분사(-ing, 진행 강조) · 사역·지각동사 뒤 to부정사 ❌")
