# 중학영문법 클리어 2 Chapter 4 Unit 1 (동명사의 역할) → content/grammar/clear2-c04u1.json
# 실전 20 = K2 + A5 + B4 + C4 + M5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "subj": "주어 역할: 문장 맨 앞 ~하는 것은",
    "subjverb": "동명사 주어 = 단수 취급 (단수 동사 is/makes 등)",
    "vobj": "동사의 목적어 역할: ~하는 것을 (enjoy·finish·like + -ing)",
    "pobj": "전치사의 목적어 역할: 전치사(for·of·about 등) + -ing",
    "comp": "보어 역할: be동사 뒤에서 ~하는 것(이다)",
    "keepfeel": "동사 관용 구문: keep / feel like / can't help + -ing",
    "busyworth": "시간·상태 구문: spend + 시간/돈 / be busy / be worth + -ing",
    "toing": "전치사 to 구문: look forward to / be used to + -ing",
}

steps = [
 {"tag": "1단계 · 동아리 쉬는 시간", "title": "주어 역할 + 단수 취급",
  "html": comic("📸 동아리 방에서 취미와 공부를 이야기하는 핍과 모모", [
      ("📷", [(FOX, "<b class=\"v\">Taking pictures</b> <b class=\"r\">is</b> my favorite hobby.", "l"),
              (PANDA, "Nice! <b class=\"v\">Editing videos</b> <b class=\"r\">is</b> fun, too.", "r")]),
      ("📚", [(FOX, "How is your foreign language club going?", "l"),
              (PANDA_T, "<b class=\"v\">Learning foreign languages</b> <b class=\"r\">is</b> not easy, though.", "r")]),
    ]) + look("Taking pictures, Learning foreign languages 뒤에 왜 are 가 아니라 is 가 왔을까?",
      "<b>동명사(동사원형 + -ing)</b>는 문장에서 명사처럼 <b>주어(~하는 것은)</b> 역할을 해요. "
      "뒤에 복수 명사(pictures, languages)가 따라와도 동명사 주어 전체를 <b>단수 취급</b>하므로 단수 동사 <b>is</b> 를 써요.") + rule(
      "<b>동명사 = 동사원형 + -ing</b> (문장에서 명사처럼 주어·목적어·보어 역할)<br>"
      "<b>주어 역할(~하는 것은)</b>: <b>Surfing</b> is fun. / <b>Learning foreign languages</b> is not easy.<br>"
      "동명사 주어는 항상 <b>단수 취급</b> → 단수 동사(<b>is / was / makes</b> 등)와 짝!"),
  "qs": [q("Playing board games ____ fun with friends.", ["is", "are"], 0, "동명사 주어(Playing board games)는 단수 취급 → <b>is</b>."),
         q("[Reading webtoons] is my favorite way to relax. (대괄호 부분의 역할은?)", ["주어", "목적어", "보어"], 0,
           "문장 맨 앞에서 '~하는 것은'을 나타내므로 <b>주어</b>예요.")]},
 {"tag": "2단계 · 시험 전날 카페", "title": "동사·전치사의 목적어 역할",
  "html": comic("☕ 시험 공부를 마치고 계획을 세우는 핍과 모모", [
      ("📖", [(PANDA, "I just finished <b class=\"v\">studying</b> math. Now I enjoy <b class=\"v\">reading</b> mysteries!", "l"),
              (FOX, "Thank you <b class=\"r\">for inviting</b> me to study together.", "r")]),
      ("🎢", [(FOX, "Let's go to the amusement park after exams!", "l"),
              (PANDA_Q, "Sounds fun, but I'm afraid <b class=\"r\">of riding</b> roller coasters...", "r")]),
    ]) + look("finish·enjoy 뒤와 전치사 for·of 뒤에는 어떤 형태가 왔을까?",
      "둘 다 <b>동명사(-ing)</b>가 와서 <b>목적어(~하는 것을)</b> 역할을 해요. "
      "특히 <b>전치사(for, of, about, in 등) 뒤</b>에는 동사원형이나 to부정사가 아니라 반드시 <b>동명사</b>를 써요.", PANDA_T) + rule(
      "<b>동사의 목적어(~하는 것을)</b>: enjoy / finish / like + <b>-ing</b> (He enjoys <b>reading</b> mysteries.)<br>"
      "<b>전치사의 목적어</b>: 전치사(for, of, about 등) + <b>-ing</b><br>"
      "Thank you <b>for inviting</b> me. / I'm afraid <b>of riding</b> roller coasters. (for invite ❌, about to take ❌)"),
  "qs": [q("My brother enjoys ____ soccer videos.", ["watch", "watching", "to watch"], 1,
           "동사 enjoy 는 동명사를 목적어로 써요 → <b>watching</b>."),
         q("Thank you for ____ me with my science report.", ["help", "to help", "helping"], 2,
           "전치사 for 뒤에는 동명사 → <b>helping</b>.")]},
 {"tag": "3단계 · 진로 상담 시간", "title": "보어 역할 (~하는 것)",
  "html": comic("🏫 곰 아저씨와 취미·직업을 이야기하는 시간", [
      ("🚲", [(BEAR, "What is your hobby, Pip?", "l"),
              (FOX, "My hobby is <b class=\"v\">riding</b> my bike around the park.", "r")]),
      ("📐", [(PANDA, "What does your sister do?", "l"),
              (BEAR, "Her job is <b class=\"v\">teaching</b> math at a middle school.", "r")]),
      ("🤔", [(FOX_T, "Wait! 'My hobby is <b class=\"v\">riding</b>' and 'He is <b class=\"r\">riding</b>' look the same!", "l"),
              (BEAR, "Different roles! Here, <b class=\"v\">riding</b> works like a noun and explains 'my hobby'.", "r")]),
    ]) + look("My hobby is riding my bike. 와 He is riding his bike. 는 -ing 의 뜻이 어떻게 다를까?",
      "주어가 <b>My hobby(취미)</b>일 때 <b>riding</b>은 '타는 것'으로 주어를 설명하는 <b>동명사(보어)</b>예요. "
      "반면 주어가 <b>He(사람)</b>일 때 <b>is riding</b>은 '타고 있는 중이다'라는 <b>진행형(현재분사)</b>이에요.", FOX_T) + rule(
      "<b>보어 역할(~하는 것[이다])</b>: 주어 + be동사 + <b>동명사(-ing)</b> (주어 = ~하는 것)<br>"
      "My hobby is <b>riding</b> my bike. (내 취미는 자전거를 타는 것이다)<br>"
      "Her job is <b>teaching</b> math. (그녀의 직업은 수학을 가르치는 것이다)"),
  "qs": [q("His dream is ____ a webtoon artist.", ["become", "becoming", "became"], 1,
           "be동사 뒤에서 주어(His dream)를 설명하는 보어 → 동명사 <b>becoming</b>."),
         q("My goal this year is [speaking English fluently]. (대괄호 부분의 뜻과 역할은?)",
           ["영어를 유창하게 말하는 것 (보어)", "영어를 유창하게 말하는 중인 (진행형)"], 0,
           "주어(My goal) = ~하는 것 → 동명사 <b>보어</b>예요.")]},
 {"tag": "4단계 · 수학여행 전날", "title": "자주 쓰는 동명사 구문",
  "html": comic("🎒 수학여행 전날, 준비로 바쁜 핍과 모모", [
      ("📝", [(PANDA, "I'm <b class=\"v\">busy packing</b> my bag. I <b class=\"v\">spent</b> two hours <b class=\"v\">choosing</b> clothes!", "l"),
              (FOX, "Haha, I <b class=\"v\">feel like eating</b> snacks already.", "r")]),
      ("🏛️", [(BEAR, "The science museum is <b class=\"v\">worth visiting</b>. You'll <b class=\"v\">keep taking</b> photos!", "l"),
              (FOX_Q, "I'm really <b class=\"r\">looking forward to going</b> there!", "r")]),
      ("💡", [(PANDA_T, "Wait, why '<b class=\"r\">to going</b>', not 'to go'?", "l"),
              (BEAR, "Here, <b>to</b> is a preposition! Use <b class=\"r\">-ing</b> after <b>look forward to</b> and <b>be used to</b>.", "r")]),
    ]) + look("look forward to going, be used to waking up 에서 to 뒤에 왜 동사원형이 아니라 -ing 가 올까?",
      "이 구문들의 <b>to</b> 는 to부정사의 to 가 아니라 <b>전치사 to</b> 이기 때문이에요. 전치사 뒤에는 명사나 <b>동명사(-ing)</b>가 와야 해요.", PANDA_T) + rule(
      "<b>동사·형용사 구문 + -ing</b><br>"
      "• <b>keep -ing</b> 계속 ~하다 · <b>feel like -ing</b> ~하고 싶다 · <b>can't help -ing</b> ~하지 않을 수 없다<br>"
      "• <b>be busy -ing</b> ~하느라 바쁘다 · <b>be worth -ing</b> ~할 가치가 있다 · <b>spend + 시간/돈 + -ing</b> ~하는 데 쓰다<br>"
      "<b>전치사 to + -ing 주의!</b><br>"
      "• <b>look forward to -ing</b> ~하기를 고대하다 · <b>be used to -ing</b> ~하는 데 익숙하다"),
  "qs": [q("I'm looking forward to ____ my friends in Busan.", ["meet", "meeting", "met"], 1,
           "look forward to 의 to 는 전치사 → <b>meeting</b>."),
         q("She spent three hours ____ for the history exam.", ["study", "to study", "studying"], 2,
           "spend + 시간 + <b>-ing</b> → <b>studying</b>.")]},
]

ROLES = ["주어", "목적어", "보어"]
final = [
 # K 개념 우선 확인 (책 섹션 0): 밑줄 친 부분의 옳은 해석 고르기
 q("I finished [reading the book]. (대괄호 부분의 옳은 해석은?)",
   ["그 책을 읽는 중에", "그 책을 읽는 것을"], 1,
   "동사 finished 의 목적어 역할 동명사 → <b>그 책을 읽는 것을</b>.", "4-1-K1 reading", "vobj"),
 q("My hobby is [watching movies]. (대괄호 부분의 옳은 해석은?)",
   ["영화를 보는 중인", "영화를 보는 것"], 1,
   "be동사 뒤에서 주어(My hobby)를 설명하는 보어 역할 동명사 → <b>영화를 보는 것</b>.", "4-1-K2 watching", "comp"),
 # A 밑줄 친 동명사의 역할 고르기
 q("She likes [playing computer games]. (동명사의 역할은?)", ROLES, 1,
   "동사 likes 뒤에서 '~하는 것을'을 나타내므로 <b>목적어</b>예요.", "4-1-A1 playing", "vobj"),
 q("[Mastering a language] is difficult. (동명사의 역할은?)", ROLES, 0,
   "문장 맨 앞에서 동사 is 의 주체('~하는 것은')이므로 <b>주어</b>예요.", "4-1-A2 Mastering", "subj"),
 q("My little sister is afraid of [sleeping alone]. (동명사의 역할은?)", ROLES, 1,
   "전치사 of 뒤에서 쓰인 전치사의 <b>목적어</b>예요.", "4-1-A3 sleeping", "pobj"),
 q("Her job is [counseling students at school]. (동명사의 역할은?)", ROLES, 2,
   "be동사 뒤에서 주어(Her job)의 내용을 보충 설명하므로 <b>보어</b>예요.", "4-1-A4 counseling", "comp"),
 q("[Drinking too much soda] is bad for your teeth. (동명사의 역할은?)", ROLES, 0,
   "동사 is 앞에서 '~하는 것은'을 나타내므로 <b>주어</b>예요.", "4-1-A5 Drinking", "subj"),
 # B 어법상 틀린 부분을 찾아 바르게 고치기
 q("어법상 틀린 부분을 바르게 고친 문장은? 「Thank you for invite me to your party.」",
   ["Thank you for inviting me to your party.",
    "Thank you for to invite me to your party.",
    "Thank you for invited me to your party.",
    "Thank you of inviting me to your party."], 0,
   "전치사 for 뒤에는 동명사가 와야 해요 → <b>for inviting</b>.", "4-1-B1 for inviting", "pobj"),
 q("어법상 틀린 부분을 바르게 고친 문장은? 「Riding roller coasters are really exciting.」",
   ["Ride roller coasters is really exciting.",
    "Riding roller coasters is really exciting.",
    "Riding roller coasters are really excited.",
    "To riding roller coasters is really exciting."], 1,
   "동명사 주어(Riding roller coasters)는 단수 취급 → <b>is</b>.", "4-1-B2 Riding is", "subjverb"),
 q("어법상 틀린 부분을 바르게 고친 문장은? 「I'm worried about to take the math test.」",
   ["I'm worried about take the math test.",
    "I'm worried about took the math test.",
    "I'm worried about taking the math test.",
    "I'm worried to taking the math test."], 2,
   "전치사 about 뒤에는 to부정사가 아니라 동명사 → <b>about taking</b>.", "4-1-B3 about taking", "pobj"),
 q("어법상 틀린 부분을 바르게 고친 문장은? 「I'm looking forward to hear from you soon.」",
   ["I'm looking forward hearing from you soon.",
    "I'm looking forward to heard from you soon.",
    "I'm look forward to hearing from you soon.",
    "I'm looking forward to hearing from you soon."], 3,
   "look forward to 의 to 는 전치사이므로 동명사 → <b>to hearing</b>.", "4-1-B4 look forward to", "toing"),
 # C 우리말과 일치하도록 문장 완성하기
 q("(그는 컴퓨터를 고치는 데 두 시간을 보냈다.) He ____ his computer.",
   ["spent two hours fixing",
    "spent two hours to fix",
    "spend two hours fixing",
    "spent two hours fix"], 0,
   "과거 시제 + spend + 시간 + -ing → <b>spent two hours fixing</b>.", "4-1-C1 spend fixing", "busyworth"),
 q("(나는 새로운 사람들을 만나는 데 익숙하다.) I ____ new people.",
   ["am used to meet",
    "am used to meeting",
    "used to meeting",
    "am used meeting"], 1,
   "be used to -ing(~하는 데 익숙하다) → <b>am used to meeting</b>.", "4-1-C2 be used to", "toing"),
 q("(이 책은 여러 번 읽을 가치가 있다.) This book ____ several times.",
   ["is worth read",
    "is worth to read",
    "is worth reading",
    "worth reading"], 2,
   "be worth -ing(~할 가치가 있다) → <b>is worth reading</b>.", "4-1-C3 be worth", "busyworth"),
 q("(누군가가 계속해서 문을 두드렸다.) Someone ____ at the door.",
   ["kept knocking",
    "kept to knock",
    "keeps knocking",
    "kept knock"], 0,
   "과거 시제 + keep -ing(계속 ~하다) → <b>kept knocking</b>.", "4-1-C4 keep knocking", "keepfeel"),
 # M 30초 완성 map
 q("Making sandwiches ____ easy.", ["is", "are"], 0,
   "동명사 주어(Making sandwiches)는 단수 취급 → <b>is</b>.", "4-1-M1 Making is", "subjverb"),
 q("She enjoys ____ horror movies.", ["watching", "to watch"], 0,
   "동사 enjoy 는 동명사를 목적어로 써요 → <b>watching</b>.", "4-1-M2 enjoys watching", "vobj"),
 q("My hobby is ____ my drone.", ["fly", "flying"], 1,
   "be동사 뒤에서 주어(My hobby)를 설명하는 보어 → <b>flying</b>.", "4-1-M3 hobby is flying", "comp"),
 q("I don't feel like ____ out.", ["going", "to go"], 0,
   "feel like -ing(~하고 싶다) → <b>going</b>.", "4-1-M4 feel like", "keepfeel"),
 q("I can't help ____ in love with her.", ["fall", "falling"], 1,
   "can't help -ing(~하지 않을 수 없다) → <b>falling</b>.", "4-1-M5 can't help", "keepfeel"),
]

B = Bank("4-1")
b = B.add
# subj (5)
b("subj", "____ early is good for your health.", ["Wake up", "Waking up", "Woke up"], 1,
  "문장 맨 앞에서 주어(~하는 것은) 역할 → 동명사 <b>Waking up</b>.")
b("subj", "____ a diary in English helps your writing.", ["Keeping", "Keep", "Kept"], 0,
  "주어 자리에는 동사원형이 아니라 동명사 <b>Keeping</b>.")
b("subj", "____ enough water every day is important.", ["Drink", "Drank", "Drinking"], 2,
  "문장의 주어(~하는 것은) → 동명사 <b>Drinking</b>.")
b("subj", "[Listening to music] helps me focus. (대괄호 부분의 역할은?)", ROLES, 0,
  "동사 helps 앞에서 '~하는 것은'을 나타내므로 <b>주어</b>예요.")
b("subj", "[Solving math puzzles] is fun for him. (대괄호 부분의 역할은?)", ["목적어", "주어", "보어"], 1,
  "동사 is 앞에서 '~하는 것은'을 나타내므로 <b>주어</b>예요.")
# subjverb (5)
b("subjverb", "Collecting old coins ____ his hobby.", ["is", "are"], 0,
  "동명사 주어(Collecting old coins)는 단수 취급 → <b>is</b>.")
b("subjverb", "Playing video games for hours ____ your eyes tired.", ["make", "makes"], 1,
  "동명사 주어(Playing video games...)는 3인칭 단수 → <b>makes</b>.")
b("subjverb", "Memorizing English words ____ time.", ["takes", "take"], 0,
  "동명사 주어(Memorizing English words)는 단수 취급 → <b>takes</b>.")
b("subjverb", "Walking dogs in the morning ____ a great way to exercise.", ["are", "is"], 1,
  "뒤에 복수 명사 dogs가 있어도 동명사 주어 전체는 단수 → <b>is</b>.")
b("subjverb", "Writing short stories ____ me happy.", ["makes", "make"], 0,
  "동명사 주어(Writing short stories)는 단수 취급 → <b>makes</b>.")
# vobj (6)
b("vobj", "Minji enjoys ____ comics after school.", ["to read", "reading", "read"], 1,
  "동사 enjoy 는 동명사를 목적어로 써요 → <b>reading</b>.")
b("vobj", "Did you finish ____ your science project?", ["doing", "to do", "do"], 0,
  "동사 finish 는 동명사를 목적어로 써요 → <b>doing</b>.")
b("vobj", "I don't like ____ for the bus in the rain.", ["wait", "waited", "waiting"], 2,
  "동사 like 의 목적어 자리 → 동명사 <b>waiting</b>.")
b("vobj", "He enjoys ____ photos of the night sky.", ["taking", "to take", "take"], 0,
  "동사 enjoy 뒤에는 동명사 → <b>taking</b>.")
b("vobj", "She finished ____ the email ten minutes ago.", ["write", "to write", "writing"], 2,
  "동사 finish 뒤에는 동명사 → <b>writing</b>.")
b("vobj", "They enjoy [playing basketball] on weekends. (대괄호 부분의 역할은?)", ROLES, 1,
  "동사 enjoy 뒤에서 '~하는 것을'을 나타내므로 <b>목적어</b>예요.")
# pobj (6)
b("pobj", "Thanks for ____ me your umbrella.", ["lending", "lend", "to lend"], 0,
  "전치사 for 뒤에는 동명사 → <b>lending</b>.")
b("pobj", "He is afraid of ____ in front of the class.", ["speak", "speaking", "to speak"], 1,
  "전치사 of 뒤에는 동명사 → <b>speaking</b>.")
b("pobj", "We talked about ____ a study group.", ["start", "to start", "starting"], 2,
  "전치사 about 뒤에는 동명사 → <b>starting</b>.")
b("pobj", "Jina is good at ____ cartoons.", ["drawing", "draw", "to draw"], 0,
  "전치사 at 뒤에는 동명사 → <b>drawing</b>.")
b("pobj", "He left the room without ____ goodbye.", ["say", "saying", "to say"], 1,
  "전치사 without 뒤에는 동명사 → <b>saying</b>.")
b("pobj", "She is interested in [baking bread]. (대괄호 부분의 역할은?)", ["주어", "보어", "목적어"], 2,
  "전치사 in 뒤에서 쓰인 전치사의 <b>목적어</b>예요.")
# comp (5)
b("comp", "My dream is ____ around the world.", ["travel", "traveling", "traveled"], 1,
  "주어(My dream)를 설명하는 보어 자리 → 동명사 <b>traveling</b>.")
b("comp", "His job is ____ sick animals.", ["helping", "help", "helped"], 0,
  "be동사 뒤에서 주어(His job)를 설명하는 보어 → <b>helping</b>.")
b("comp", "Her favorite activity is ____ cookies.", ["bake", "baked", "baking"], 2,
  "주어(Her favorite activity) = 쿠키 굽는 것 → 보어 <b>baking</b>.")
b("comp", "My plan is [saving money] for a new bike. (대괄호 부분의 역할은?)", ROLES, 2,
  "be동사 뒤에서 주어(My plan)의 내용을 설명하므로 <b>보어</b>예요.")
b("comp", "His hobby is [growing plants]. (대괄호 부분의 옳은 해석은?)",
  ["식물을 기르는 중인", "식물을 기르는 것"], 1,
  "주어가 His hobby 이므로 진행형이 아니라 동명사 보어 <b>식물을 기르는 것</b>이에요.")
# keepfeel (6)
b("keepfeel", "It kept ____ all afternoon.", ["raining", "to rain", "rain"], 0,
  "<b>keep -ing</b>(계속 ~하다) → <b>raining</b>.")
b("keepfeel", "Don't give up—keep ____ until you succeed.", ["try", "trying", "to try"], 1,
  "<b>keep -ing</b>(계속 ~하다) → <b>trying</b>.")
b("keepfeel", "I feel like ____ cold noodles today.", ["eat", "to eat", "eating"], 2,
  "<b>feel like -ing</b>(~하고 싶다) → <b>eating</b>.")
b("keepfeel", "She didn't feel like ____ to anyone.", ["talking", "to talk", "talk"], 0,
  "<b>feel like -ing</b>(~하고 싶다) → <b>talking</b>.")
b("keepfeel", "I couldn't help ____ at his funny joke.", ["laugh", "laughing", "to laugh"], 1,
  "<b>can't help -ing</b>(~하지 않을 수 없다) → <b>laughing</b>.")
b("keepfeel", "She can't help ____ about the final exam.", ["worry", "to worry", "worrying"], 2,
  "<b>can't help -ing</b>(~하지 않을 수 없다) → <b>worrying</b>.")
# busyworth (6)
b("busyworth", "Mom is busy ____ dinner in the kitchen.", ["cooking", "to cook", "cook"], 0,
  "<b>be busy -ing</b>(~하느라 바쁘다) → <b>cooking</b>.")
b("busyworth", "The students were busy ____ for the festival.", ["prepare", "preparing", "to prepare"], 1,
  "<b>be busy -ing</b>(~하느라 바쁘다) → <b>preparing</b>.")
b("busyworth", "That documentary is worth ____.", ["watch", "to watch", "watching"], 2,
  "<b>be worth -ing</b>(~할 가치가 있다) → <b>watching</b>.")
b("busyworth", "This local dish is worth ____.", ["trying", "to try", "try"], 0,
  "<b>be worth -ing</b>(~할 가치가 있다) → <b>trying</b>.")
b("busyworth", "I spent an hour ____ my room.", ["clean", "cleaning", "to clean"], 1,
  "<b>spend + 시간 + -ing</b>(~하는 데 시간을 쓰다) → <b>cleaning</b>.")
b("busyworth", "He spent a lot of money ____ concert tickets.", ["buy", "bought", "buying"], 2,
  "<b>spend + 돈 + -ing</b>(~하는 데 돈을 쓰다) → <b>buying</b>.")
# toing (5)
b("toing", "We are looking forward to ____ Jeju Island.", ["visiting", "visit", "visited"], 0,
  "<b>look forward to -ing</b>의 to 는 전치사 → <b>visiting</b>.")
b("toing", "She looks forward to ____ her pen pal in person.", ["meet", "meeting", "met"], 1,
  "<b>look forward to -ing</b>(~하기를 고대하다) → <b>meeting</b>.")
b("toing", "I'm looking forward to ____ the school soccer club.", ["join", "joined", "joining"], 2,
  "<b>look forward to -ing</b>의 to 는 전치사 → <b>joining</b>.")
b("toing", "He is used to ____ up at 6 a.m.", ["getting", "get", "got"], 0,
  "<b>be used to -ing</b>(~하는 데 익숙하다) → <b>getting</b>.")
b("toing", "The students are used to ____ spicy food.", ["eat", "eating", "ate"], 1,
  "<b>be used to -ing</b>의 to 는 전치사 → <b>eating</b>.")

save(sys.argv[1], "4-1", "중학영문법 클리어 2 · Chapter 4 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 4 Unit 1: 동명사의 역할",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 동명사가 문장에서 <b>주어·목적어·보어</b> 중 어떤 역할인지, "
     "또는 <b>전치사 뒤·동명사 관용 구문</b>인지 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 동명사(V-ing): 주어(단수 취급) / 동사·전치사의 목적어 / 보어(~하는 것) · "
     "keep / feel like / can't help / be busy / be worth / spend+시간·돈 + -ing · "
     "전치사 to 주의: look forward to -ing / be used to -ing")
