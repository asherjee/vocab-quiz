# 중학영문법 클리어 2 Chapter 4 Unit 2 (동명사와 to부정사) → content/grammar/clear2-c04u2.json
# 실전 20 = K3 + A4 + B5 + C4 + M4
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, FOX_T, PANDA_T

CONCEPTS = {
    "gerund": "동명사만 목적어로 취하는 동사 (enjoy, finish, mind 등 + -ing)",
    "toinf": "to부정사만 목적어로 취하는 동사 (want, hope, decide 등 + to부정사)",
    "both": "둘 다 가능·의미 같음 (like, love, hate, begin, start, continue)",
    "remember": "remember + -ing (과거에 했던 것) / + to부정사 (앞으로 할 것)",
    "forget": "forget + -ing (과거에 했던 것) / + to부정사 (앞으로 할 것)",
    "try": "try + -ing (시험 삼아 해 보다) / + to부정사 (~하려고 노력하다)",
    "stop": "stop + -ing (~하는 것을 멈추다) / + to부정사 (~하기 위해 멈추다)",
}

steps = [
 {"tag": "1단계 · 방과 후 동아리실", "title": "동명사만 목적어로 취하는 동사",
  "html": comic("🎸 방과 후 동아리실에서 연습해요", [
      ("📝", [(FOX, "I finally <b class=\"v\">finished doing</b> my homework!", "l"),
              (PANDA, "Nice! Do you <b class=\"v\">mind opening</b> the window?", "r")]),
      ("🎸", [(FOX, "Sure! Let's <b class=\"v\">practice playing</b> the guitar now.", "l"),
              (BEAR, "Don't <b class=\"r\">give up practicing</b> before the festival!", "r")]),
    ]) + look("finish, mind, practice, give up 뒤에 온 목적어는 모두 어떤 형태일까?",
      "모두 <b>동사원형+-ing(동명사)</b>예요. 이런 동사들은 뒤에 to부정사를 목적어로 쓸 수 없어요.", FOX_T) + rule(
      "<b>동명사(-ing)만 목적어로 취하는 동사</b><br>"
      "<b>enjoy</b>(즐기다), <b>finish</b>(끝내다), <b>stop</b>(멈추다), <b>practice</b>(연습하다), "
      "<b>mind</b>(꺼리다), <b>avoid</b>(피하다), <b>quit</b>(그만두다), <b>give up</b>(포기하다) + <b>동명사</b><br>"
      "예: My dad <b>gave up smoking</b> last year. (to smoke ❌)"),
  "qs": [q("Do you mind ____ the window?", ["opening", "to open"], 0, "mind는 동명사만 목적어로 취해요 → <b>opening</b>."),
         q("She avoided ____ about the test.", ["to talk", "talking"], 1, "avoid는 동명사만 목적어로 취해요 → <b>talking</b>.")]},
 {"tag": "2단계 · 방학 계획 세우기", "title": "to부정사만 목적어로 취하는 동사",
  "html": comic("✈️ 쉬는 시간에 방학 계획을 세워요", [
      ("🗺️", [(PANDA, "I <b class=\"v\">plan to travel</b> to Jeju during winter break.", "l"),
              (FOX, "Cool! I <b class=\"v\">want to visit</b> a science museum.", "r")]),
      ("🤝", [(PANDA, "I also <b class=\"v\">decided to study</b> harder this semester.", "l"),
              (FOX_Q, "Really? We <b class=\"r\">promised to help</b> each other!", "r")]),
    ]) + look("plan, want, decide, promise 뒤에는 왜 모두 to부정사가 왔을까?",
      "앞으로 하려는 <b>바람·계획·결정·약속</b>을 나타내는 동사는 뒤에 <b>to+동사원형(to부정사)</b>을 목적어로 취하는 경우가 많아요.", PANDA_T) + rule(
      "<b>to부정사만 목적어로 취하는 동사</b><br>"
      "<b>want</b>(원하다), <b>hope</b>(바라다), <b>expect</b>(기대하다), <b>plan</b>(계획하다), "
      "<b>promise</b>(약속하다), <b>agree</b>(동의하다), <b>decide</b>(결정하다), <b>manage</b>(간신히 ~하다) + <b>to부정사</b><br>"
      "예: We didn't <b>expect to win</b> the game. (winning ❌)"),
  "qs": [q("He planned ____ around the world.", ["traveling", "to travel"], 1, "plan은 to부정사만 목적어로 취해요 → <b>to travel</b>."),
         q("We managed ____ the project on time.", ["to finish", "finishing"], 0, "manage는 to부정사만 목적어로 취해요 → <b>to finish</b>.")]},
 {"tag": "3단계 · 시험 전날 도서관", "title": "둘 다 가능: 의미 같음 vs. remember · forget",
  "html": comic("📚 시험 전날 도서관 앞에서 만나요", [
      ("🎧", [(FOX, "I <b class=\"v\">like listening</b> to music while studying. You <b class=\"v\">like to listen</b> too, right?", "l"),
              (PANDA, "Yep! Either way means the same thing.", "r")]),
      ("🗓️", [(BEAR, "<b class=\"r\">Remember to bring</b> your ID tomorrow! Don't <b class=\"r\">forget to bring</b> a pencil.", "l"),
              (FOX_Q, "Got it! I <b class=\"v\">remember borrowing</b> a pencil from you last time.", "r")]),
    ]) + look("Remember to bring과 remember borrowing은 시간 방향이 어떻게 다를까?",
      "<b>to부정사</b>는 아직 안 한 <b>앞으로 할 일(미래)</b>, <b>동명사(-ing)</b>는 이미 한 <b>과거의 일</b>이에요. "
      "반면 like·love·hate·begin·start·continue는 둘 다 써도 의미가 같아요.", FOX_T) + rule(
      "<b>① 둘 다 가능 · 의미 차이 없음</b><br>"
      "<b>like, love, hate, begin, start, continue</b> + 동명사 / to부정사<br>"
      "<b>② 둘 다 가능 · 의미 차이 있음 (remember / forget)</b><br>"
      "remember / forget + <b>-ing</b> = (과거에) ~했던 것을 기억하다 / 잊다<br>"
      "remember / forget + <b>to부정사</b> = (앞으로) ~할 것을 기억하다 / 잊다"),
  "qs": [q("(오후 3시에 그녀를 만날 것을 기억해.) Remember ____ her at 3 p.m.", ["meeting", "to meet"], 1,
           "앞으로 할 일을 기억하다 → remember + to부정사: <b>to meet</b>."),
         q("(그는 나와 거기에 갔던 것을 잊었다.) He forgot ____ there with me.", ["going", "to go"], 0,
           "과거에 이미 갔던 일을 잊다 → forget + -ing: <b>going</b>.")]},
 {"tag": "4단계 · 체육 시간 운동장", "title": "뜻이 달라지는 try · stop",
  "html": comic("🏃 체육 시간 후 운동장에 모였어요", [
      ("💪", [(FOX, "I <b class=\"v\">tried to run</b> faster, but it was really hard.", "l"),
              (PANDA, "Why don't you <b class=\"r\">try stretching</b> before running?", "r")]),
      ("💧", [(BEAR, "Hey, <b class=\"v\">stop talking</b> and line up!", "l"),
              (FOX_Q, "Wait, Momo <b class=\"r\">stopped to drink</b> some water!", "r")]),
    ]) + look("try to run vs. try stretching, stop talking vs. stop to drink는 뜻이 어떻게 다를까?",
      "<b>try + to부정사</b>는 애써 노력하는 것, <b>try + -ing</b>는 시험 삼아 한번 해 보는 거예요. "
      "<b>stop + -ing</b>는 하던 일을 멈추는 것이고, <b>stop + to부정사</b>는 '~하기 위해 멈추다'예요.", PANDA_T) + rule(
      "<b>try + -ing</b> = (시험 삼아, 한번) ~해 보다 · <b>try + to부정사</b> = ~하려고 노력하다(애쓰다)<br>"
      "<b>stop + -ing</b> = ~하는 것을 멈추다 (동명사가 목적어)<br>"
      "<b>stop + to부정사</b> = ~하기 위해 멈추다 (to부정사의 부사적 용법·목적)"),
  "qs": [q("(한번 이 새 앱을 써 봐.) Try ____ this new app.", ["using", "to use"], 0,
           "시험 삼아 한번 해 보다 → try + -ing: <b>using</b>."),
         q("(그녀는 전화로 말하기 위해 멈췄다.) She stopped ____ on the phone.", ["talking", "to talk"], 1,
           "'~하기 위해 멈추다' → stop + to부정사: <b>to talk</b>.")]},
]

final = [
 # K(0) 개념 우선 확인: 옳은 표현 고르기
 q("(춤추는 것을 연습하다) ____", ["practice dancing", "practice to dance"], 0,
   "practice는 동명사만 목적어로 취해요 → <b>practice dancing</b>.", "4-2-K1 practice", "gerund"),
 q("(돕기로 약속하다) ____", ["promise helping", "promise to help"], 1,
   "promise는 to부정사만 목적어로 취해요 → <b>promise to help</b>.", "4-2-K2 promise", "toinf"),
 q("(방문했던 것을 기억하다) ____", ["remember visiting", "remember to visit"], 0,
   "과거에 '~했던 것'을 기억하다 → remember + -ing: <b>remember visiting</b>.", "4-2-K3 remember", "remember"),
 # A 괄호 안에서 알맞은 것 고르기
 q("My mom enjoys ____ cookies.", ["baking", "to bake"], 0,
   "enjoy는 동명사만 목적어로 취해요 → <b>baking</b>.", "4-2-A1 enjoy", "gerund"),
 q("Daniel decided ____ his job.", ["quitting", "to quit"], 1,
   "decide는 to부정사만 목적어로 취해요 → <b>to quit</b>.", "4-2-A2 decide", "toinf"),
 q("I finished ____ my room.", ["cleaning", "to clean"], 0,
   "finish는 동명사만 목적어로 취해요 → <b>cleaning</b>.", "4-2-A3 finish", "gerund"),
 q("We agreed ____ again on Friday.", ["meeting", "to meet"], 1,
   "agree는 to부정사만 목적어로 취해요 → <b>to meet</b>.", "4-2-A4 agree", "toinf"),
 # B 적절한 형태로 문장 완성
 q("I hope ____ backpacking in Europe.", ["going", "to go", "go"], 1,
   "hope는 to부정사만 목적어로 취해요 → <b>to go</b>.", "4-2-B1 hope", "toinf"),
 q("Suddenly, Olivia began ____.", ["crying만 가능", "to cry만 가능", "crying, to cry 둘 다 가능"], 2,
   "begin은 의미 차이 없이 동명사·to부정사 둘 다 목적어로 쓸 수 있어요 → <b>crying, to cry 둘 다 가능</b>.", "4-2-B2 begin", "both"),
 q("I don't mind ____ for you here.", ["waiting", "to wait", "wait"], 0,
   "mind는 동명사만 목적어로 취해요 → <b>waiting</b>.", "4-2-B3 mind", "gerund"),
 q("They continued ____ board games.", ["playing, to play 둘 다 가능", "playing만 가능", "to play만 가능"], 0,
   "continue는 의미 차이 없이 동명사·to부정사 둘 다 목적어로 쓸 수 있어요 → <b>playing, to play 둘 다 가능</b>.", "4-2-B4 continue", "both"),
 q("Do you remember ____ in this river last summer?", ["to swim", "swimming", "swim"], 1,
   "last summer(과거)에 수영했던 일을 기억하는 것이므로 remember + -ing → <b>swimming</b>.", "4-2-B5 remember", "remember"),
 # C 우리말과 일치하도록 문장 완성
 q("(그녀는 꽃에 물 주는 것을 잊어버렸다.) She ____ the flowers.", ["forgot to water", "forgot watering", "forgot water"], 0,
   "해야 할 일을 잊어 물을 주지 않은 것 → forget + to부정사: <b>forgot to water</b>.", "4-2-C1 forget", "forget"),
 q("(나는 그 문을 열려고 노력했지만, 열 수 없었다.) I ____ the door, but I couldn't.", ["tried opening", "tried to open", "tried open"], 1,
   "'~하려고 노력하다(애쓰다)' → try + to부정사: <b>tried to open</b>.", "4-2-C2 try", "try"),
 q("(나는 어렸을 때 파리에 살았던 것을 기억한다.) I ____ in Paris when I was young.", ["remember to live", "remember living", "remember live"], 1,
   "과거에 살았던 일을 기억하다 → remember + -ing: <b>remember living</b>.", "4-2-C3 remember", "remember"),
 q("(나는 패스트푸드 먹는 것을 중단했다.) I ____ fast food.", ["stopped eating", "stopped to eat", "stopped eat"], 0,
   "'~하는 것을 멈추다(중단하다)' → stop + -ing: <b>stopped eating</b>. (stopped to eat은 먹기 위해 멈췄다)", "4-2-C4 stop", "stop"),
 # M 30초 완성 map
 q("He finished ____ the work.", ["to do", "doing"], 1,
   "finish는 동명사만 목적어로 취해요 → <b>doing</b>.", "4-2-M1 finish", "gerund"),
 q("I want ____ the book.", ["to read", "reading"], 0,
   "want는 to부정사만 목적어로 취해요 → <b>to read</b>.", "4-2-M2 want", "toinf"),
 q("(불을 끄는 것을 잊지 마세요.) Don't forget ____ off the light.", ["turning", "to turn", "turn"], 1,
   "앞으로 해야 할 일을 잊지 말라는 뜻 → forget + to부정사: <b>to turn</b>.", "4-2-M3 forget", "forget"),
 q("(지난주에 그녀를 만났던 것을 기억하니?) Do you remember ____ her last week?", ["meeting", "to meet", "meet"], 0,
   "지난주(과거)에 만났던 일을 기억하는 것 → remember + -ing: <b>meeting</b>.", "4-2-M4 remember", "remember"),
]

B = Bank("4-2")
b = B.add
# gerund (8)
b("gerund", "Minho enjoys ____ soccer with his classmates.", ["playing", "to play", "play"], 0,
  "enjoy는 동명사만 목적어로 취해요 → <b>playing</b>.")
b("gerund", "Did you finish ____ the science report?", ["to write", "writing", "write"], 1,
  "finish는 동명사만 목적어로 취해요 → <b>writing</b>.")
b("gerund", "Jisu practices ____ the violin every afternoon.", ["to play", "play", "playing"], 2,
  "practice는 동명사만 목적어로 취해요 → <b>playing</b>.")
b("gerund", "Do you mind ____ down the TV volume?", ["turning", "to turn", "turn"], 0,
  "mind는 동명사만 목적어로 취해요 → <b>turning</b>.")
b("gerund", "He avoided ____ my question during the meeting.", ["to answer", "answering", "answer"], 1,
  "avoid는 동명사만 목적어로 취해요 → <b>answering</b>.")
b("gerund", "My brother quit ____ snacks late at night.", ["eating", "to eat", "eat"], 0,
  "quit는 동명사만 목적어로 취해요 → <b>eating</b>.")
b("gerund", "She never gave up ____ for the art contest.", ["to prepare", "prepare", "preparing"], 2,
  "give up은 동명사만 목적어로 취해요 → <b>preparing</b>.")
b("gerund", "We really enjoyed ____ photos at the park.", ["to take", "taking", "take"], 1,
  "enjoy는 동명사만 목적어로 취해요 → <b>taking</b>.")
# toinf (8)
b("toinf", "Sora wants ____ a fashion designer someday.", ["becoming", "to become", "become"], 1,
  "want는 to부정사만 목적어로 취해요 → <b>to become</b>.")
b("toinf", "I hope ____ my cousins in Busan next month.", ["to visit", "visiting", "visit"], 0,
  "hope는 to부정사만 목적어로 취해요 → <b>to visit</b>.")
b("toinf", "We didn't expect ____ snow in April.", ["seeing", "see", "to see"], 2,
  "expect는 to부정사만 목적어로 취해요 → <b>to see</b>.")
b("toinf", "My family plans ____ camping this weekend.", ["to go", "going", "go"], 0,
  "plan은 to부정사만 목적어로 취해요 → <b>to go</b>.")
b("toinf", "He promised ____ the library book by Friday.", ["returning", "to return", "return"], 1,
  "promise는 to부정사만 목적어로 취해요 → <b>to return</b>.")
b("toinf", "My parents agreed ____ a new desk for me.", ["buying", "buy", "to buy"], 2,
  "agree는 to부정사만 목적어로 취해요 → <b>to buy</b>.")
b("toinf", "Yuna decided ____ the school band.", ["to join", "joining", "join"], 0,
  "decide는 to부정사만 목적어로 취해요 → <b>to join</b>.")
b("toinf", "We managed ____ the last subway train.", ["catching", "to catch", "catch"], 1,
  "manage는 to부정사만 목적어로 취해요 → <b>to catch</b>.")
# both (6)
b("both", "Junsu likes ____ comic books after school.", ["reading만 가능", "to read만 가능", "reading, to read 둘 다 가능"], 2,
  "like는 의미 차이 없이 동명사·to부정사 둘 다 쓸 수 있어요 → <b>reading, to read 둘 다 가능</b>.")
b("both", "My sister loves ____ pasta on Sundays.", ["cooking, to cook 둘 다 가능", "cooking만 가능", "to cook만 가능"], 0,
  "love는 의미 차이 없이 동명사·to부정사 둘 다 쓸 수 있어요 → <b>cooking, to cook 둘 다 가능</b>.")
b("both", "I hate ____ in long lines at the cafeteria.", ["waiting만 가능", "waiting, to wait 둘 다 가능", "to wait만 가능"], 1,
  "hate는 의미 차이 없이 동명사·to부정사 둘 다 쓸 수 있어요 → <b>waiting, to wait 둘 다 가능</b>.")
b("both", "The students began ____ quietly before the exam.", ["studying만 가능", "to study만 가능", "studying, to study 둘 다 가능"], 2,
  "begin은 의미 차이 없이 동명사·to부정사 둘 다 쓸 수 있어요 → <b>studying, to study 둘 다 가능</b>.")
b("both", "It suddenly started ____ during our picnic.", ["raining, to rain 둘 다 가능", "raining만 가능", "to rain만 가능"], 0,
  "start는 의미 차이 없이 동명사·to부정사 둘 다 쓸 수 있어요 → <b>raining, to rain 둘 다 가능</b>.")
b("both", "She continued ____ her diary every night.", ["writing만 가능", "writing, to write 둘 다 가능", "to write만 가능"], 1,
  "continue는 의미 차이 없이 동명사·to부정사 둘 다 쓸 수 있어요 → <b>writing, to write 둘 다 가능</b>.")
# remember (6)
b("remember", "(나는 작년에 그 영화를 봤던 것을 기억한다.) I remember ____ that movie last year.", ["to watch", "watching", "watch"], 1,
  "작년(과거)에 봤던 일을 기억하다 → remember + -ing: <b>watching</b>.")
b("remember", "(집을 나서기 전에 문 잠글 것을 기억해.) Remember ____ the door before you leave.", ["to lock", "locking", "lock"], 0,
  "앞으로 해야 할 일을 기억하다 → remember + to부정사: <b>to lock</b>.")
b("remember", "(너는 지난주에 그에게 편지를 보냈던 것을 기억하니?) Do you remember ____ him a letter last week?", ["to send", "send", "sending"], 2,
  "지난주(과거)에 보냈던 일을 기억하다 → remember + -ing: <b>sending</b>.")
b("remember", "(내일 우산을 챙겨 갈 것을 꼭 기억해.) Please remember ____ your umbrella tomorrow.", ["bringing", "to bring", "bring"], 1,
  "내일(미래) 챙겨 갈 것을 기억하다 → remember + to부정사: <b>to bring</b>.")
b("remember", "(할머니는 어릴 적에 그 마을을 방문했던 것을 기억하신다.) Grandma remembers ____ that village as a child.", ["visiting", "to visit", "visit"], 0,
  "과거에 방문했던 일을 기억하다 → remember + -ing: <b>visiting</b>.")
b("remember", "(식사 후에 약 먹을 것을 기억해.) Remember ____ your medicine after meals.", ["taking", "take", "to take"], 2,
  "앞으로 먹어야 할 것을 기억하다 → remember + to부정사: <b>to take</b>.")
# forget (6)
b("forget", "(나는 어제 그에게 돈을 빌려줬던 것을 완전히 잊었다.) I completely forgot ____ him money yesterday.", ["to lend", "lending", "lend"], 1,
  "어제(과거) 이미 빌려줬던 일을 잊다 → forget + -ing: <b>lending</b>.")
b("forget", "(오늘 밤 나에게 문자 보내는 것을 잊지 마.) Don't forget ____ me a message tonight.", ["to send", "sending", "send"], 0,
  "앞으로 보내야 할 것을 잊지 말라는 뜻 → forget + to부정사: <b>to send</b>.")
b("forget", "(그녀는 지난여름에 그 가수를 만났던 것을 잊었다.) She forgot ____ that singer last summer.", ["to meet", "meet", "meeting"], 2,
  "지난여름(과거)에 만났던 일을 잊다 → forget + -ing: <b>meeting</b>.")
b("forget", "(민지는 아침에 도시락 챙기는 것을 잊어버렸다.) Minji forgot ____ her lunchbox this morning.", ["packing", "to pack", "pack"], 1,
  "해야 할 일을 잊어 못 챙긴 것 → forget + to부정사: <b>to pack</b>.")
b("forget", "(나는 예전에 이 책을 읽었던 것을 잊고 또 샀다.) I forgot ____ this book before and bought it again.", ["reading", "to read", "read"], 0,
  "예전(과거)에 이미 읽었던 일을 잊다 → forget + -ing: <b>reading</b>.")
b("forget", "(외출할 때 창문 닫는 것을 잊지 마.) Don't forget ____ the window when you go out.", ["closing", "close", "to close"], 2,
  "앞으로 닫아야 할 것을 잊지 말라는 뜻 → forget + to부정사: <b>to close</b>.")
# try (5)
b("try", "(감기가 나으려면 따뜻한 차를 한번 마셔 봐.) Try ____ some warm tea for your cold.", ["drinking", "to drink", "drink"], 0,
  "시험 삼아 한번 해 보다 → try + -ing: <b>drinking</b>.")
b("try", "(그는 무거운 상자를 들어 올리려고 애썼다.) He tried ____ the heavy box.", ["lifting", "to lift", "lift"], 1,
  "'~하려고 노력하다(애쓰다)' → try + to부정사: <b>to lift</b>.")
b("try", "(컴퓨터가 안 되면 한번 다시 켜 봐.) If the computer doesn't work, try ____ it.", ["to restart", "restart", "restarting"], 2,
  "시험 삼아 한번 해 보다 → try + -ing: <b>restarting</b>.")
b("try", "(나는 첫 수업에 제시간에 도착하려고 노력했다.) I tried ____ on time for the first class.", ["to arrive", "arriving", "arrive"], 0,
  "'~하려고 노력하다(애쓰다)' → try + to부정사: <b>to arrive</b>.")
b("try", "(수프가 싱거우면 소금을 조금 넣어 봐.) If the soup is plain, try ____ a little salt.", ["to add", "adding", "add"], 1,
  "시험 삼아 한번 해 보다 → try + -ing: <b>adding</b>.")
# stop (5)
b("stop", "(그녀는 길에서 잠시 쉬기 위해 멈췄다.) She stopped ____ for a few minutes on the road.", ["resting", "to rest", "rest"], 1,
  "'~하기 위해 멈추다' → stop + to부정사: <b>to rest</b>.")
b("stop", "(비가 마침내 내리는 것을 멈췄다.) It finally stopped ____.", ["raining", "to rain", "rain"], 0,
  "'~하는 것을 멈추다' → stop + -ing: <b>raining</b>.")
b("stop", "(우리는 산 정상에서 사진을 찍기 위해 멈췄다.) We stopped ____ pictures at the top of the mountain.", ["taking", "take", "to take"], 2,
  "'~하기 위해 멈추다' → stop + to부정사: <b>to take</b>.")
b("stop", "(수업이 시작되자 학생들은 떠드는 것을 멈췄다.) The students stopped ____ when class began.", ["to chat", "chatting", "chat"], 1,
  "'~하는 것을 멈추다' → stop + -ing: <b>chatting</b>.")
b("stop", "(아빠는 커피를 사기 위해 카페 앞에 멈추셨다.) Dad stopped ____ some coffee at the cafe.", ["to buy", "buying", "buy"], 0,
  "'~하기 위해 멈추다' → stop + to부정사: <b>to buy</b>.")

save(sys.argv[1], "4-2", "중학영문법 클리어 2 · Chapter 4 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 4 Unit 2: 동명사와 to부정사",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>동사 뒤에 동명사만 오는지, to부정사만 오는지, 둘 다 오는지</b>, 그리고 "
     "<b>뜻이 달라지는 동사(remember·forget·try·stop)</b>인지 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 동명사만: enjoy, finish, stop, practice, mind, avoid, quit, give up · "
     "to부정사만: want, hope, expect, plan, promise, agree, decide, manage · "
     "둘 다(의미 같음): like, love, hate, begin, start, continue · "
     "의미 다름: remember/forget(-ing 과거 / to 미래), try(-ing 한번 해 보다 / to 노력하다), "
     "stop(-ing ~하는 것을 멈추다 / to ~하기 위해 멈추다)")
