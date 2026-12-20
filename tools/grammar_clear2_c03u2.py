# 중학영문법 클리어 2 Chapter 3 Unit 2 (to부정사의 형용사적·부사적 용법) → content/grammar/clear2-c03u2.json
# 실전 20 = K2 + A5 + B3 + C4 + M5 + E1
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T

CONCEPTS = {
    "adj": "명사 + to부정사 (~할, ~하는)",
    "thing": "-thing/-one/-body + 형용사 + to부정사",
    "prep": "명사 + to부정사 + 전치사 (to live in 등)",
    "purpose": "부사적 용법(목적): ~하기 위해 (in order to)",
    "emotion": "부사적 용법(감정의 원인): ~해서, ~하여",
    "result": "부사적 용법(결과): (…해서) ~하다",
    "judge": "부사적 용법(판단의 근거): ~하다니",
}

steps = [
 {"tag": "1단계 · 시험 기간 카페", "title": "명사 + to부정사 / -thing + 형용사 + to부정사",
  "html": comic("📚 시험 공부를 하러 스터디 카페에 왔어요", [
      ("📖", [(FOX, 'I have a lot of homework <b class="v">to do</b> today.', "l"),
              (PANDA, 'Me too! Let\'s get <b class="v">something to drink</b> first.', "r")]),
      ("🧊", [(BEAR, 'Welcome! Do you want <b class="r">something cold to drink</b>?', "l"),
              (FOX_Q, "Yes, please! Wait—not 'cold something'?", "r")]),
    ]) + look("homework to do 와 something cold to drink 에서 to부정사와 형용사의 위치는?",
      "to부정사가 명사를 수식할 때는 <b>명사 뒤</b>에 와요. 특히 -thing, -one, -body 로 끝나는 대명사를 형용사와 to부정사가 함께 수식할 때는 <b>대명사 + 형용사 + to부정사</b> 순서로 써요.") + rule(
      "<b>형용사적 용법 (~할, ~하는)</b>: 명사·대명사 뒤에서 수식<br>"
      "① <b>명사 + to부정사</b>: a book to read(읽을 책), something to drink(마실 무언가)<br>"
      "② <b>-thing/-one/-body + 형용사 + to부정사</b>: something cold to drink(마실 차가운 무언가)"),
  "qs": [q("(나는 읽을 책이 한 권 있다.) I have ____.", ["a book to read", "to read a book"], 0,
           "to부정사가 명사를 수식할 때는 <b>명사 + to부정사</b> 순서예요: <b>a book to read</b>."),
         q("(마실 뜨거운 무언가 좀 줄래?) Can I have ____?",
           ["hot something to drink", "something hot to drink", "something to drink hot"], 1,
           "-thing 대명사는 <b>대명사 + 형용사 + to부정사</b> 순서예요: <b>something hot to drink</b>.")]},
 {"tag": "2단계 · 동아리방 꾸미기", "title": "명사 + to부정사 + 전치사",
  "html": comic("🪑 핍, 모모, 곰 아저씨가 새 동아리방을 정리해요", [
      ("✏️", [(PANDA, 'We need a chair <b class="r">to sit on</b>.', "l"),
              (FOX, 'And I need a pen <b class="r">to write with</b>!', "r")]),
      ("💬", [(BEAR, 'You also have a good friend <b class="r">to talk to</b> right here.', "l"),
              (FOX_T, "sit on, write with, talk to... Why do we need those words at the end?", "r")]),
    ]) + look("a chair to sit 이 아니라 왜 a chair to sit on 일까?",
      "수식받는 명사를 동사 뒤로 옮겨 보면 알 수 있어요. sit a chair(❌)가 아니라 <b>sit on</b> a chair(⭕), write a pen(❌)이 아니라 <b>write with</b> a pen(⭕)이므로 전치사를 꼭 남겨야 해요.") + rule(
      "<b>명사 + to부정사 + 전치사</b>: 수식받는 명사가 전치사의 목적어일 때 전치사 필수!<br>"
      "• a chair to sit <b>on</b> (← sit on a chair) · a house to live <b>in</b> (← live in a house)<br>"
      "• a pen to write <b>with</b> (← write with a pen) · a friend to play <b>with</b> / talk <b>to</b><br>"
      "• a hotel to stay <b>in</b> (← stay in a hotel)"),
  "qs": [q("(그는 살 집을 샀다.) He bought a house ____.", ["to live", "to live in"], 1,
           "live in a house(집 안에서 살다)이므로 전치사 in이 필요해요: <b>to live in</b>."),
         q("(나는 함께 놀 친구가 필요하다.) I need a friend ____.", ["to play", "to play with"], 1,
           "play with a friend(친구와 놀다)이므로 전치사 with를 꼭 써요: <b>to play with</b>.")]},
 {"tag": "3단계 · 수학여행과 깜짝 소식", "title": "부사적 용법: 목적 · 감정의 원인",
  "html": comic("✈️ 수학여행 계획을 짜다 반가운 소식을 들었어요", [
      ("🏝️", [(FOX, 'I saved money <b class="v">to visit</b> Jeju Island.', "l"),
              (BEAR, 'You can also say <b class="v">in order to</b> visit Jeju Island!', "r")]),
      ("🎉", [(PANDA, "Guess what? Our club won first prize!", "l"),
              (FOX_Q, 'Really? I\'m so happy <b class="r">to hear</b> the news!', "r")]),
    ]) + look("to visit Jeju Island 와 happy to hear the news 는 해석이 어떻게 다를까?",
      "앞 문장은 동사(saved)를 꾸며 <b>~하기 위해(목적)</b>, 뒤 문장은 감정 형용사(happy)를 꾸며 <b>~해서(감정의 원인)</b>로 해석돼요.") + rule(
      "<b>부사적 용법 ① 목적 (~하기 위해)</b>: He went to America <b>to learn</b> English.<br>"
      "• 목적을 분명히 하려면 <b>in order to + 동사원형</b> 사용 가능<br>"
      "<b>부사적 용법 ② 감정의 원인 (~해서)</b>: happy, sad, surprised, shocked, glad 등 뒤<br>"
      "• We were surprised <b>to hear</b> the news. (그 소식을 듣고 놀랐다)"),
  "qs": [q("(나는 그 쇼를 보기 위해 TV를 켰다.) I turned on the TV ____ the show.", ["to watch", "watching"], 0,
           "‘~하기 위해’(목적)는 부사적 용법 <b>to부정사</b>로 써요: <b>to watch</b>."),
         q("I'm glad to see you again. 에서 to see you again 의 해석은?",
           ["너를 다시 만나기 위해", "너를 다시 만나서"], 1,
           "감정 형용사 glad 뒤의 to부정사는 <b>감정의 원인(~해서)</b>: <b>너를 다시 만나서</b>.")]},
 {"tag": "4단계 · 선배 이야기와 수학 만점", "title": "부사적 용법: 결과 · 판단의 근거",
  "html": comic("🎤 동아리 선배와 시험 이야기를 나눠요", [
      ("🌟", [(BEAR, 'Our club\'s first member grew up <b class="v">to be</b> a famous singer.', "l"),
              (PANDA_Q, 'Wow! And my great-grandfather lived <b class="v">to be</b> 100 years old!', "r")]),
      ("💯", [(FOX, "Momo got 100 on the math test!", "l"),
              (BEAR, 'She must be smart <b class="r">to get</b> a perfect score.', "r")]),
    ]) + look("grew up to be ~ 와 must be smart to get ~ 은 목적(~하기 위해)으로 해석하면 어색해요. 뜻이 뭘까?",
      "grew up to be 는 ‘자라서 ~가 되었다’라는 <b>결과</b>, must be smart to get 은 ‘만점을 받다니 똑똑한 게 틀림없다’라는 <b>판단의 근거</b>예요.") + rule(
      "<b>부사적 용법 ③ 결과 ((…해서) ~하다)</b>: grow up to be(자라서 ~가 되다), live to be(살아서 ~세가 되다)<br>"
      "• The girl grew up <b>to be</b> a famous singer.<br>"
      "<b>부사적 용법 ④ 판단의 근거 (~하다니)</b>: must be, smart, silly, kind, careless 등 뒤<br>"
      "• You are silly <b>to believe</b> the rumor. (그 소문을 믿다니 너는 어리석구나)"),
  "qs": [q("He lived to be 90 years old. 의 알맞은 해석은?",
           ["그는 90세가 되기 위해 살았다.", "그는 90세까지 살았다."], 1,
           "live to be 는 <b>부사적 용법(결과)</b>으로 ‘~세까지 살다’라는 뜻이에요."),
         q("You are very kind to carry my bag. 에서 to carry my bag 의 뜻은?",
           ["내 가방을 들어 주다니", "내 가방을 들어 주기 위해"], 0,
           "성격·판단 형용사 kind 뒤에서 <b>판단의 근거(~하다니)</b>를 나타내요: <b>내 가방을 들어 주다니</b>.")]},
]

final = [
 # K 개념 우선 확인 (2)
 q("(나는 마실 무언가를 샀다.) 어법에 맞는 문장은?",
   ["I bought something to drink.", "I bought to drink something."], 0,
   "to부정사가 대명사 something을 수식할 때는 뒤에 써요: <b>I bought something to drink.</b>",
   "3-2-K1 something to drink", "adj"),
 q("(그는 버스를 잡기 위해 달렸다.) 우리말에 맞는 문장은?",
   ["He ran to catch the bus.", "He caught the bus to run."], 0,
   "‘버스를 잡기 위해’(목적)가 to부정사로 와야 해요: <b>He ran to catch the bus.</b>",
   "3-2-K2 to catch", "purpose"),
 # A 보기에서 골라 to부정사로 완성하기 (5)
 q("I'm hungry. I need to buy something ____.", ["to eat", "to hear", "to be", "to see"], 0,
   "배가 고프므로 ‘먹을 무언가’(형용사적 용법) → <b>to eat</b>.",
   "3-2-A1 to eat", "adj"),
 q("Picasso lived ____ 92.", ["to eat", "to buy", "to hear", "to be"], 3,
   "live to be + 나이 = ‘~세까지 살다’(부사적 용법·결과) → <b>to be</b>.",
   "3-2-A2 to be", "result"),
 q("He bought a ticket ____ the musical.", ["to eat", "to buy", "to be", "to see"], 3,
   "‘뮤지컬을 보기 위해’(부사적 용법·목적) → <b>to see</b>.",
   "3-2-A3 to see", "purpose"),
 q("We were shocked ____ the news.", ["to eat", "to buy", "to hear", "to be"], 2,
   "감정 형용사 shocked 뒤에서 ‘그 소식을 듣고’(감정의 원인) → <b>to hear</b>.",
   "3-2-A4 to hear", "emotion"),
 q("I don't have enough money ____ it.", ["to eat", "to buy", "to hear", "to be"], 1,
   "‘그것을 살 충분한 돈’(명사 money를 수식하는 형용사적 용법) → <b>to buy</b>.",
   "3-2-A5 to buy", "adj"),
 # B 어법에 맞게 고쳐 쓰기 (3)
 q("어법에 맞게 고친 문장은? (원문: I need a pen to write on.)",
   ["I need a pen to write with.", "I need a pen to write on.",
    "I need a pen to write.", "I need a pen write with."], 0,
   "펜으로 쓰다 = write with a pen이므로 전치사 with가 필요해요: <b>I need a pen to write with.</b>",
   "3-2-B1 write with", "prep"),
 q("어법에 맞게 고친 문장은? (원문: Is there fun anything to do?)",
   ["Is there fun anything to do?", "Is there anything fun to do?",
    "Is there anything to do fun?", "Is there to do anything fun?"], 1,
   "-thing 대명사는 「대명사 + 형용사 + to부정사」 순서예요: <b>Is there anything fun to do?</b>",
   "3-2-B2 anything fun", "thing"),
 q("어법에 맞게 고친 문장은? (원문: We are looking for a bench to sit.)",
   ["We are looking for a bench to sit.", "We are looking for a bench to sit with.",
    "We are looking for a bench to sit on.", "We are looking for a bench sit on."], 2,
   "벤치 위에 앉다 = sit on a bench이므로 전치사 on을 붙여요: <b>We are looking for a bench to sit on.</b>",
   "3-2-B3 sit on", "prep"),
 # C 우리말과 일치하도록 문장 완성하기 (4)
 q("(우리는 그 콘서트에 가서 행복했다.) We were ____ to the concert.",
   ["happy to go", "to go happy", "happy go", "happily to go"], 0,
   "감정 형용사 happy + to부정사(감정의 원인) → <b>happy to go</b>.",
   "3-2-C1 happy to go", "emotion"),
 q("(너는 이야기할 누군가가 필요하다.) You need ____.",
   ["someone to talk", "someone to talk to", "to talk someone", "someone talk to"], 1,
   "talk to someone(누군가에게 말하다)이므로 전치사 to를 뒤에 써요: <b>someone to talk to</b>.",
   "3-2-C2 talk to", "prep"),
 q("(나는 그녀의 생일을 축하하기 위해 케이크를 만들었다.) I made a cake ____.",
   ["celebrate her birthday", "for celebrate her birthday",
    "to celebrate her birthday", "celebrated her birthday"], 2,
   "‘~하기 위해’(목적)는 to + 동사원형 → <b>to celebrate her birthday</b>.",
   "3-2-C3 to celebrate", "purpose"),
 q("(그 소년은 자라서 훌륭한 축구 선수가 되었다.) The boy grew up ____.",
   ["be a great soccer player", "to be a great soccer player",
    "for be a great soccer player", "being a great soccer player"], 1,
   "grow up to be ~ = ‘자라서 ~가 되다’(부사적 용법·결과) → <b>to be a great soccer player</b>.",
   "3-2-C4 grew up to be", "result"),
 # M 30초 완성 map (5)
 q("(나는 해야 할 일이 있다.) I have ____.", ["work to do", "to do work"], 0,
   "명사 work를 to부정사가 뒤에서 수식해요(형용사적 용법) → <b>work to do</b>.",
   "3-2-M1 work to do", "adj"),
 q("(우리는 살 집을 구입했다.) We bought a house ____.", ["to live", "to live in"], 1,
   "live in a house(집에 살다)이므로 전치사 in이 필요해요 → <b>to live in</b>.",
   "3-2-M2 to live in", "prep"),
 q("I studied hard to be a doctor. 에서 to be a doctor 의 뜻은?",
   ["의사가 되기 위해", "의사가 되다니"], 0,
   "열심히 공부한 목적을 나타내므로 부사적 용법(목적) → <b>의사가 되기 위해</b>.",
   "3-2-M3 to be a doctor", "purpose"),
 q("I was sad to hear the news. 에서 to hear the news 의 뜻은?",
   ["그 소식을 듣기 위해", "그 소식을 들어서"], 1,
   "감정 형용사 sad 뒤에서 슬픈 원인을 나타내요(감정의 원인) → <b>그 소식을 들어서</b>.",
   "3-2-M4 to hear the news", "emotion"),
 q("You are very kind to help me. 에서 to help me 의 뜻은?",
   ["나를 도와주다니", "나를 도와주기 위해"], 0,
   "성격을 판단하는 형용사 kind 뒤에서 근거를 나타내요(판단의 근거) → <b>나를 도와주다니</b>.",
   "3-2-M5 to help me", "judge"),
 # E 책 설명 예문 보충 (1)
 q("(그들은 마실 차가운 무언가가 필요하다.) They need ____.",
   ["something cold to drink", "cold something to drink",
    "something to drink cold", "to drink cold something"], 0,
   "-thing 대명사는 「대명사 + 형용사 + to부정사」 순서로 써요 → <b>something cold to drink</b>.",
   "3-2-E1 something cold", "thing"),
]

B = Bank("3-2")
b = B.add
# adj (7)
b("adj", "(나는 이번 주말에 끝낼 숙제가 많다.) I have a lot of homework ____ this weekend.",
  ["to finish", "finishing", "finish"], 0,
  "명사 homework를 뒤에서 수식하는 형용사적 용법 → <b>to finish</b>.")
b("adj", "(그녀는 오늘 오후에 보낼 이메일이 세 통 있다.) She has three emails ____ this afternoon.",
  ["sending", "to send", "send"], 1,
  "‘보낼 이메일’은 「명사 + to부정사」 → <b>to send</b>.")
b("adj", "(우리는 지금 그 영화를 볼 시간이 없다.) We don't have time ____ the movie now.",
  ["to watch", "watch", "watched"], 0,
  "‘볼 시간’은 「명사 time + to부정사」 → <b>to watch</b>.")
b("adj", "(우리는 부산에서 방문할 장소가 많다.) We have many places ____ in Busan.",
  ["visit", "to visit", "visiting"], 1,
  "‘방문할 장소’는 「명사 places + to부정사」 → <b>to visit</b>.")
b("adj", "(그는 오늘 밤에 공부할 단어가 많다.) He has many words ____ tonight.",
  ["to study", "studied", "study"], 0,
  "‘공부할 단어’는 「명사 words + to부정사」 → <b>to study</b>.")
b("adj", "(우리는 아직 답할 질문이 몇 개 있다.) We still have some questions ____.",
  ["answer", "answering", "to answer"], 2,
  "‘답할 질문’은 「명사 questions + to부정사」 → <b>to answer</b>.")
b("adj", "(나는 기차에서 읽을 잡지를 샀다.) I bought ____ on the train.",
  ["a magazine to read", "to read a magazine"], 0,
  "‘읽을 잡지’는 명사 뒤에 to부정사가 와요: <b>a magazine to read</b>.")
# thing (6)
b("thing", "(나는 먹을 달콤한 무언가를 원한다.) I want ____.",
  ["something sweet to eat", "sweet something to eat", "something to eat sweet"], 0,
  "-thing 대명사는 「대명사 + 형용사 + to부정사」 순서예요: <b>something sweet to eat</b>.")
b("thing", "(오늘 밤 TV에 볼 흥미로운 것이 있니?) Is there ____ on TV tonight?",
  ["interesting anything to watch", "anything interesting to watch", "anything to watch interesting"], 1,
  "anything 뒤에서 형용사가 먼저, to부정사가 뒤에 와요: <b>anything interesting to watch</b>.")
b("thing", "(우리 동아리에는 도울 친절한 누군가가 필요하다.) Our club needs ____.",
  ["kind someone to help", "someone to help kind", "someone kind to help"], 2,
  "-one 대명사도 「대명사 + 형용사 + to부정사」 순서예요: <b>someone kind to help</b>.")
b("thing", "(그는 나에게 읽을 새로운 무언가를 주었다.) He gave me ____.",
  ["something new to read", "new something to read", "something to read new"], 0,
  "something은 형용사와 to부정사가 뒤에서 순서대로 수식해요: <b>something new to read</b>.")
b("thing", "(파티에 입을 특별한 무언가를 샀니?) Did you buy ____ for the party?",
  ["special anything to wear", "anything special to wear", "anything to wear special"], 1,
  "anything + 형용사(special) + to부정사(to wear) → <b>anything special to wear</b>.")
b("thing", "(우리는 우리를 도울 힘센 누군가를 찾고 있다.) We are looking for ____ us.",
  ["strong somebody to help", "somebody to help strong", "somebody strong to help"], 2,
  "-body 대명사도 「대명사 + 형용사 + to부정사」 순서예요: <b>somebody strong to help</b>.")
# prep (7)
b("prep", "(메모할 종이 좀 줄래?) Could you give me some paper ____?",
  ["to write", "to write on", "to write with"], 1,
  "종이 위에 쓰다 = write on paper이므로 전치사 on이 필요해요: <b>to write on</b>.")
b("prep", "(그 가족은 살 큰 아파트를 찾았다.) The family found a big apartment ____.",
  ["to live in", "to live", "to live on"], 0,
  "live in an apartment(아파트에 살다)이므로 전치사 in을 붙여요: <b>to live in</b>.")
b("prep", "(나는 들을 좋은 음악이 필요하다.) I need some good music ____.",
  ["to listen", "to listen in", "to listen to"], 2,
  "listen to music(음악을 듣다)이므로 전치사 to가 꼭 필요해요: <b>to listen to</b>.")
b("prep", "(나는 이야기할 친절한 선생님이 계신다.) I have a kind teacher ____.",
  ["to talk", "to talk to", "to talk on"], 1,
  "talk to a teacher(선생님께 말하다)이므로 전치사 to를 붙여요: <b>to talk to</b>.")
b("prep", "(우리 강아지는 가지고 놀 장난감이 많다.) My dog has many toys ____.",
  ["to play with", "to play", "to play on"], 0,
  "play with toys(장난감을 가지고 놀다)이므로 전치사 with가 필요해요: <b>to play with</b>.")
b("prep", "(우리는 머물 깨끗한 방을 예약했다.) We booked a clean room ____.",
  ["to stay", "to stay with", "to stay in"], 2,
  "stay in a room(방에 머물다)이므로 전치사 in을 써요: <b>to stay in</b>.")
b("prep", "(그녀는 앉을 푹신한 소파를 샀다.) She bought a soft sofa ____.",
  ["to sit", "to sit on", "to sit with"], 1,
  "sit on a sofa(소파 위에 앉다)이므로 전치사 on이 필요해요: <b>to sit on</b>.")
# purpose (7)
b("purpose", "(나는 일찍 일어나기 위해 알람을 맞췄다.) I set my alarm ____ up early.",
  ["to wake", "wake", "waking"], 0,
  "‘일어나기 위해’(목적)는 to + 동사원형 → <b>to wake</b>.")
b("purpose", "(그녀는 시험에 합격하기 위해 매일 공부했다.) She studied every day ____ the exam.",
  ["pass", "to pass", "passed"], 1,
  "‘합격하기 위해’(목적)는 부사적 용법 to부정사 → <b>to pass</b>.")
b("purpose", "(그는 건강을 유지하기 위해 아침마다 조깅한다.) He jogs every morning ____ stay healthy.",
  ["in order", "in order to", "order to"], 1,
  "목적의 의미를 분명히 나타낼 때 <b>in order to</b> + 동사원형을 써요.")
b("purpose", "(우리는 첫 기차를 타기 위해 일찍 출발했다.) We left early ____ catch the first train.",
  ["in order to", "for to", "in order"], 0,
  "‘~하기 위해’를 강조할 때는 to 대신 <b>in order to</b>를 쓸 수 있어요.")
b("purpose", "(엄마는 신선한 과일을 사기 위해 시장에 가셨다.) Mom went to the market ____ fresh fruit.",
  ["buy", "buying", "to buy"], 2,
  "‘사기 위해’(목적)는 to부정사로 나타내요 → <b>to buy</b>.")
b("purpose", "I went to the library to borrow a history book. 에서 to borrow 의 뜻은?",
  ["빌리기 위해", "빌려서", "빌리다니"], 0,
  "도서관에 간 목적이므로 부사적 용법(목적) → <b>빌리기 위해</b>.")
b("purpose", "(그는 친구를 만나기 위해 역으로 걸어갔다.) He walked to the station ____ his friend.",
  ["met", "to meet", "meet"], 1,
  "‘만나기 위해’(목적)는 부사적 용법 to부정사 → <b>to meet</b>.")
# emotion (6)
b("emotion", "(그녀는 상을 받아서 매우 기뻤다.) She was very glad ____ the prize.",
  ["to win", "win", "won"], 0,
  "감정 형용사 glad 뒤에서 기쁜 원인을 나타내요(감정의 원인) → <b>to win</b>.")
b("emotion", "(우리는 그 경기에서 져서 슬펐다.) We were sad ____ the game.",
  ["lose", "to lose", "lost"], 1,
  "감정 형용사 sad + to부정사(감정의 원인: ‘져서’) → <b>to lose</b>.")
b("emotion", "(너의 사고 소식을 들어서 유감이다.) I'm sorry ____ about your accident.",
  ["hear", "heard", "to hear"], 2,
  "감정 형용사 sorry 뒤의 to부정사는 감정의 원인(‘들어서’) → <b>to hear</b>.")
b("emotion", "My brother was excited to join the basketball team. 에서 to join 의 뜻은?",
  ["가입해서", "가입하기 위해", "가입하다니"], 0,
  "감정 형용사 excited 뒤에서 신난 원인을 나타내요 → <b>가입해서</b>.")
b("emotion", "(나는 4월에 눈을 보고 놀랐다.) I was surprised ____ snow in April.",
  ["saw", "to see", "see"], 1,
  "감정 형용사 surprised + to부정사(감정의 원인: ‘보고’) → <b>to see</b>.")
b("emotion", "She was pleased to get a letter from her cousin. 에서 to get 의 뜻은?",
  ["받기 위해", "받아서", "받다니"], 1,
  "감정 형용사 pleased(기쁜) 뒤에서 기쁜 원인을 나타내요 → <b>받아서</b>.")
# result (5)
b("result", "(내 여동생은 자라서 유명한 화가가 되었다.) My sister grew up ____ a famous painter.",
  ["to be", "be", "was"], 0,
  "grow up to be ~ = ‘자라서 ~가 되다’(부사적 용법·결과) → <b>to be</b>.")
b("result", "(우리 할머니는 95세까지 사셨다.) My grandmother lived ____ 95 years old.",
  ["be", "to be", "being"], 1,
  "live to be + 나이 = ‘~세까지 살다’(부사적 용법·결과) → <b>to be</b>.")
b("result", "The puppy grew up to be a big dog. 의 알맞은 해석은?",
  ["그 강아지는 자라서 큰 개가 되었다.", "그 강아지는 큰 개가 되기 위해 자랐다."], 0,
  "grow up to be 는 ‘자라서 ~가 되다’라는 <b>결과</b>를 나타내요.")
b("result", "(그 아기는 자라서 친절한 의사가 되었다.) The baby grew up ____ a kind doctor.",
  ["became", "becoming", "to become"], 2,
  "grow up to become ~ = ‘자라서 ~가 되다’(부사적 용법·결과) → <b>to become</b>.")
b("result", "My uncle lived to be 88. 에서 to be 88 의 뜻은?",
  ["88세가 되기 위해", "88세가 되어서(88세까지)", "88세라니"], 1,
  "live to be 는 ‘살아서 ~세가 되다’라는 부사적 용법(결과) → <b>88세가 되어서(88세까지)</b>.")
# judge (6)
b("judge", "(그 어려운 문제를 풀다니 그녀는 똑똑한 게 틀림없다.) She must be smart ____ the hard problem.",
  ["to solve", "solve", "solved"], 0,
  "must be + 형용사 뒤에서 판단의 근거(‘풀다니’)를 나타내요 → <b>to solve</b>.")
b("judge", "(같은 실수를 또 하다니 나는 부주의했다.) I was careless ____ the same mistake again.",
  ["make", "to make", "made"], 1,
  "판단을 나타내는 형용사 careless 뒤에서 ‘실수를 하다니’(판단의 근거) → <b>to make</b>.")
b("judge", "He must be rich to buy that big boat. 에서 to buy that big boat 의 뜻은?",
  ["그 큰 배를 사다니", "그 큰 배를 사기 위해", "그 큰 배를 사서"], 0,
  "must be rich(부자임이 틀림없다)의 판단 근거를 나타내요 → <b>그 큰 배를 사다니</b>.")
b("judge", "You are foolish to leave your bag open. 에서 to leave your bag open 의 뜻은?",
  ["가방을 열어 두기 위해", "가방을 열어 두다니", "가방을 열어 두어서"], 1,
  "foolish(어리석은)의 판단 근거를 나타내요 → <b>가방을 열어 두다니</b>.")
b("judge", "(나에게 길을 알려 주다니 그는 정말 친절하다.) He is so nice ____ me the way.",
  ["show", "showed", "to show"], 2,
  "성격·판단 형용사 nice 뒤에서 ‘알려 주다니’(판단의 근거) → <b>to show</b>.")
b("judge", "She must be brave to walk home alone at night. 에서 to walk 의 뜻은?",
  ["걷기 위해", "걸어서", "걷다니"], 2,
  "must be brave(용감한 게 틀림없다)의 판단 근거 → <b>걷다니</b>.")

save(sys.argv[1], "3-2", "중학영문법 클리어 2 · Chapter 3 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 3 Unit 2: to부정사의 형용사적·부사적 용법",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 to부정사가 <b>명사를 꾸미는지(형용사적 용법)</b>, "
     "<b>목적·감정의 원인·결과·판단의 근거인지(부사적 용법)</b>를 구분해 보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 형용사적 용법(~할): 명사 + to부정사 / -thing·-one·-body + 형용사 + to부정사 / "
     "명사 + to부정사 + 전치사(sit on, live in, write with, talk to) · "
     "부사적 용법: 목적(~하기 위해, in order to) · 감정의 원인(~해서) · 결과(grow up/live to be) · 판단의 근거(~하다니)")
