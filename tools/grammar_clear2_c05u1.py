# 중학영문법 클리어 2 Chapter 5 Unit 1 (현재분사와 과거분사) → content/grammar/clear2-c05u1.json
# 실전 20 = K3 + A5 + B5 + C3 + M2 + E2
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "prespre": "현재분사 명사 앞 수식 — 능동·진행(~하는, ~하고 있는)",
    "pastpre": "과거분사 명사 앞 수식 — 수동·완료(~된, ~한)",
    "prespost": "현재분사 명사 뒤 수식 — 명사 + V-ing + 수식어구",
    "pastpost": "과거분사 명사 뒤 수식 — 명사 + p.p. + 수식어구",
    "emoing": "감정 현재분사(-ing) — 감정을 일으키는 대상 (exciting, boring 등)",
    "emoed": "감정 과거분사(-ed) — 감정을 느끼는 대상 (excited, bored 등)",
    "vsgerund": "현재분사 vs. 동명사 — 수식·진행(분사)과 용도·보어(동명사) 구별",
}

steps = [
 {"tag": "1단계 · 가을 캠핑", "title": "현재분사(-ing)와 과거분사(p.p.)",
  "html": comic("🏕️ 동아리 캠핑에서 밤하늘과 숲을 구경해요", [
      ("🌟", [(FOX, 'Look at the <b class="v">shining</b> star in the sky!', "l"),
              (PANDA, 'Wow, and look at the <b class="r">fallen</b> leaves on the ground.', "r")]),
      ("⛺", [(BEAR, 'We also found a <b class="r">hidden</b> trail near the camp.', "l"),
              (FOX_Q, 'Wait—why is it <b class="v">shining</b> star, not shined star?', "r")]),
    ]) + look("shining star에는 -ing를, fallen leaves와 hidden trail에는 과거분사를 썼어요. 기준이 뭘까요?",
      "별은 스스로 <b>빛나고 있는(능동·진행)</b> 상태라 현재분사(-ing), 낙엽과 길은 이미 <b>떨어진·숨겨진(완료·수동)</b> 상태라 과거분사(p.p.)를 써요.", FOX_T) + rule(
      "분사는 동사에 -ing나 -ed(불규칙 p.p.)를 붙여 <b>형용사처럼</b> 쓰는 말이에요.<br>"
      "<b>현재분사(동사원형+-ing)</b>: 능동(~하는)·진행(~하고 있는) → a crying girl, surprising news<br>"
      "<b>과거분사(동사원형+-ed / 불규칙)</b>: 수동(~된)·완료(~한) → surprised people, fallen leaves, hidden treasure"),
  "qs": [q("Look at the ____ star in the night sky.", ["shining", "shined"], 0, "별이 스스로 빛나고 있는(능동·진행) 모습이므로 현재분사 <b>shining</b>을 써요."),
         q("Don't touch the ____ glass on the floor.", ["breaking", "broken"], 1, "바닥에 이미 깨진(수동·완료) 유리이므로 과거분사 <b>broken</b>을 써요.")]},
 {"tag": "2단계 · 학교 축제", "title": "분사의 위치와 역할 (명사 수식 · 보어)",
  "html": comic("🎸 학교 축제 무대를 구경해요", [
      ("🕺", [(PANDA, 'Look at that <b class="v">dancing</b> boy on the poster!', "l"),
              (FOX, 'And do you know the girl <b class="v">playing the guitar</b> on stage?', "r")]),
      ("🪟", [(BEAR, 'By the way, we fixed the window <b class="r">broken by a baseball</b>.', "l"),
              (PANDA_Q, 'The festival was <b class="v">exciting</b>! Wait, why did some participles go after the noun?', "r")]),
    ]) + look("dancing boy는 명사 앞에 왔는데, playing the guitar와 broken by a baseball은 왜 명사 뒤에 왔을까요?",
      "분사 <b>혼자만</b> 쓰이면 명사 앞(dancing boy), 목적어나 전치사구 같은 <b>수식어구가 붙어 길어지면</b> 명사 뒤에서 수식해요. 또 be동사 뒤에서 주어를 보충 설명하는 <b>보어</b>(The movie was exciting.)로도 쓰여요.", PANDA_T) + rule(
      "<b>(1) 명사 수식</b><br>"
      "• 분사 단독 → 명사 <b>앞</b>: a <b>dancing</b> boy, a <b>broken</b> window<br>"
      "• 분사 + 수식어구 → 명사 <b>뒤</b>: a girl <b>playing the guitar</b>, a window <b>broken by a baseball</b><br>"
      "<b>(2) 보어</b>: 주어나 목적어를 보충 설명 → The movie was <b>exciting</b>."),
  "qs": [q("Who is the boy ____ a blue jacket?", ["wearing", "worn"], 0, "소년이 재킷을 직접 입고 있고(능동) 수식어구(a blue jacket)가 따르므로 명사 뒤에 <b>wearing</b>을 써요."),
         q("This is a letter ____ by my cousin.", ["writing", "written"], 1, "편지가 사촌에 의해 쓰인(수동) 것이므로 과거분사 <b>written</b>을 명사 뒤에 써요.")]},
 {"tag": "3단계 · 영화 감상평", "title": "감정을 나타내는 분사",
  "html": comic("🎬 시험이 끝나고 영화를 보고 나왔어요", [
      ("🍿", [(FOX, 'The action movie was so <b class="v">exciting</b>! I was really <b class="r">excited</b>.', "l"),
              (PANDA, 'Really? The story was a bit <b class="v">boring</b>, so I felt <b class="r">bored</b>.', "r")]),
      ("😮", [(BEAR, 'What about the ending? Wasn\'t it <b class="v">surprising</b>?', "l"),
              (PANDA_Q, 'Oh, I was totally <b class="r">surprised</b> by that twist!', "r")]),
    ]) + look("같은 감정 동사인데 movie·story·ending에는 -ing를, I에는 -ed를 썼어요. 어떤 기준일까요?",
      "감정을 <b>일으키는 대상</b>에는 현재분사(-ing), 그 감정을 <b>느끼는 대상</b>에는 과거분사(-ed)를 써요.", FOX_T) + rule(
      "<b>감정 현재분사(-ing)</b> = 감정을 일으키는 (~한) · <b>감정 과거분사(-ed)</b> = 감정을 느끼는 (~해진)<br>"
      "• interesting / interested · surprising / surprised · exciting / excited · boring / bored<br>"
      "• shocking / shocked · satisfying / satisfied · amazing / amazed · pleasing / pleased<br>"
      "예: His speech was <b>boring</b>. / You look <b>bored</b>. / She is <b>interested</b> in science."),
  "qs": [q("The test result was ____.", ["surprising", "surprised"], 0, "시험 결과(result)가 놀라움을 일으키는 대상이므로 현재분사 <b>surprising</b>을 써요."),
         q("My sister is very ____ in space science.", ["interesting", "interested"], 1, "주어(My sister)가 흥미를 느끼는 것이므로 과거분사 <b>interested</b>를 써요.")]},
 {"tag": "4단계 · 동아리 방", "title": "현재분사 vs. 동명사",
  "html": comic("🎒 캠핑 짐을 싸며 취미 이야기를 나눠요", [
      ("😴", [(FOX, 'Shh! Look at that <b class="v">sleeping</b> cat near my <b class="r">sleeping</b> bag.', "l"),
              (PANDA_Q, 'Hold on! Both say "sleeping", but a bag can\'t sleep!', "r")]),
      ("🏃", [(BEAR, 'Right! Compare: He is <b class="v">running</b>. vs. His hobby is <b class="r">running</b>.', "l"),
              (PANDA, 'Aha! One is an action in progress, and the other means "달리기"!', "r")]),
    ]) + look("같은 -ing인데 sleeping cat / sleeping bag과 He is running / His hobby is running은 어떻게 다를까요?",
      "<b>현재분사</b>는 명사의 상태(~하고 있는)나 진행형(be + -ing)을 나타내고, <b>동명사</b>는 명사의 용도(~하기 위한)나 '~하는 것'을 뜻하는 명사 보어로 쓰여요.", PANDA_T) + rule(
      "둘 다 「동사원형+-ing」로 형태는 같지만 쓰임이 달라요.<br>"
      "<b>① 명사 앞</b>: 현재분사 = 명사 수식(a <b>sleeping</b> cat 잠자는 고양이) vs. 동명사 = 용도·목적(a <b>sleeping</b> bag 잠자기 위한 침낭)<br>"
      "<b>② be동사 뒤</b>: 현재분사 = 진행형(He is <b>running</b>. 달리고 있다) vs. 동명사 = 보어(His hobby is <b>running</b>. 달리기이다)"),
  "qs": [q('다음 중 "swimming"이 동명사(명사의 용도)로 쓰인 것은?', ["a swimming boy", "a swimming pool", "a swimming duck"], 1,
           "<b>a swimming pool</b>(수영장)은 수영하기 위한 장소(= a pool for swimming)로 용도를 설명하는 동명사예요."),
         q('다음 중 "baking"이 현재분사(진행형)로 쓰인 문장은?', ["Her dream is baking.", "My hobby is baking.", "She is baking cookies."], 2,
           '<b>She is baking cookies.</b>는 "쿠키를 굽고 있다"는 진행형이므로 현재분사예요. 나머지는 "~하는 것"의 동명사 보어예요.')]},
]

final = [
 # K 개념 우선 확인 (3)
 q("(깨진 유리) ____", ["breaking glass", "broken glass"], 1,
   "유리가 깨진(수동·완료) 상태이므로 과거분사 <b>broken glass</b>를 써요.", "5-1-K1 broken", "pastpre"),
 q("(Amy와 이야기하고 있는 남자아이) ____", ["a boy talking with Amy", "a boy talked with Amy"], 0,
   "남자아이가 직접 이야기하고 있는(능동·진행) 관계이므로 현재분사 <b>a boy talking with Amy</b>가 맞아요.", "5-1-K2 talking", "prespost"),
 q("(충격적인 사건) ____", ["a shocking event", "a shocked event"], 0,
   "사건이 충격을 일으키는 대상이므로 현재분사 <b>a shocking event</b>를 써요.", "5-1-K3 shocking", "emoing"),
 # A 괄호 안에서 고르기 (5)
 q("I want to eat ____ chicken.", ["frying", "fried"], 1,
   "닭고기가 튀겨진(수동) 것이므로 과거분사 <b>fried</b>를 써요.", "5-1-A1 fried", "pastpre"),
 q("Do you know the ____ girl?", ["crying", "cried"], 0,
   "소녀가 직접 울고 있는(능동·진행) 상태이므로 현재분사 <b>crying</b>을 써요.", "5-1-A2 crying", "prespre"),
 q("We're ____ to see him again.", ["pleasing", "pleased"], 1,
   "주어(We)가 기쁜 감정을 느끼는 것이므로 과거분사 <b>pleased</b>를 써요.", "5-1-A3 pleased", "emoed"),
 q("It's important to have a ____ job.", ["satisfying", "satisfied"], 0,
   "직업(job)이 만족감을 주는 대상이므로 현재분사 <b>satisfying</b>을 써요.", "5-1-A4 satisfying", "emoing"),
 q("The ring ____ under the bed was mine.", ["finding", "found"], 1,
   "반지가 침대 밑에서 발견된(수동) 것이므로 과거분사 <b>found</b>를 써요.", "5-1-A5 found", "pastpost"),
 # B 괄호 안의 말을 이용하여 완성하기 (5)
 q("That was a really ____ story.", ["amaze", "amazing", "amazed"], 1,
   "이야기(story)가 놀라움을 일으키는 대상이므로 현재분사 <b>amazing</b>을 써요.", "5-1-B1 amazing", "emoing"),
 q("I bought a bag ____ in Italy.", ["making", "made", "make"], 1,
   "가방이 이탈리아에서 만들어진(수동) 것이므로 과거분사 <b>made</b>를 써요.", "5-1-B2 made", "pastpost"),
 q("She was ____ to hear the news.", ["shock", "shocking", "shocked"], 2,
   "주어(She)가 소식을 듣고 충격을 받은 것이므로 과거분사 <b>shocked</b>를 써요.", "5-1-B3 shocked", "emoed"),
 q("He likes the picture ____ by his daughter.", ["drawing", "drew", "drawn"], 2,
   "그림이 딸에 의해 그려진(수동) 것이므로 draw의 과거분사 <b>drawn</b>을 써요.", "5-1-B4 drawn", "pastpost"),
 q("The cat ____ on the sofa is so cute.", ["sleeping", "slept", "sleep"], 0,
   "고양이가 소파에서 직접 자고 있는(능동·진행) 상태이므로 현재분사 <b>sleeping</b>을 써요.", "5-1-B5 sleeping", "prespost"),
 # C 우리말과 일치하도록 완성하기 (3)
 q("(James는 그의 잃어버린 강아지를 찾고 있다.)",
   ["James is looking for his losing puppy.",
    "James is looking for his lost puppy.",
    "James is looking for his puppy lost.",
    "James is looking for his lose puppy."], 1,
   "잃어버린(수동·완료) 강아지는 과거분사 단독 수식이므로 명사 앞에 써서 <b>his lost puppy</b>예요.", "5-1-C1 lost puppy", "pastpre"),
 q("(나는 영어로 쓰인 편지 한 통을 발견했다.)",
   ["I found a written in English letter.",
    "I found a letter writing in English.",
    "I found a letter written in English.",
    "I found a letter wrote in English."], 2,
   "수식어구(in English)가 붙은 과거분사는 명사 뒤에서 수식하므로 <b>a letter written in English</b>가 맞아요.", "5-1-C2 written letter", "pastpost"),
 q("(나는 무대에서 드럼을 치고 있는 그 남자를 안다.)",
   ["I know the man playing the drums on the stage.",
    "I know the man played the drums on the stage.",
    "I know the playing the drums man on the stage.",
    "I know the man play the drums on the stage."], 0,
   "남자가 직접 드럼을 치고 있고(능동) 수식어구가 따르므로 명사 뒤에 <b>playing</b>을 써요.", "5-1-C3 playing drums", "prespost"),
 # M 30초 완성 map (2)
 q("singing birds → ____ 새들", ["노래를 부르고 있는", "노래가 불린", "노래를 끝마친"], 0,
   "현재분사 <b>singing</b>은 능동·진행(~하고 있는)의 뜻이므로 <b>노래를 부르고 있는</b> 새들이에요.", "5-1-M1 singing", "prespre"),
 q("We were ____ to watch the movie. / The game was ____.",
   ["exciting / excited", "excited / exciting", "excited / excited", "exciting / exciting"], 1,
   "We는 감정을 느끼므로 <b>excited</b>, The game은 신남을 일으키므로 <b>exciting</b>을 써요.", "5-1-M3 excited exciting", "emoed"),
 # E 비교 point 책 예문 (2)
 q('다음 중 "sleeping"이 동명사(명사의 용도·목적)로 쓰인 것은?',
   ["a sleeping cat", "a sleeping bag", "a sleeping dog"], 1,
   "<b>a sleeping bag</b>(침낭)은 잠자기 위한 가방(= a bag for sleeping)으로 용도를 나타내는 동명사예요. 나머지는 명사를 수식하는 현재분사예요.",
   "5-1-E1 sleeping", "vsgerund"),
 q('다음 중 "running"이 동명사(보어, ~하는 것)로 쓰인 문장은?',
   ["He is running.", "Look at the running boy.", "His hobby is running."], 2,
   '<b>His hobby is running.</b>(그의 취미는 달리기이다)의 running은 "~하는 것"을 뜻하는 동명사 보어예요. 나머지는 진행형·명사 수식의 현재분사예요.',
   "5-1-E2 running", "vsgerund"),
]

B = Bank("5-1")
b = B.add
# prespre (6)
b("prespre", "The ____ dog woke up everyone in the house.", ["barking", "barked"], 0,
  "개가 직접 짖고 있는(능동·진행) 상태이므로 현재분사 <b>barking</b>을 써요.")
b("prespre", "A ____ clerk greeted us at the door.", ["smiled", "smiling"], 1,
  "직원이 직접 미소 짓고 있는(능동·진행) 모습이므로 현재분사 <b>smiling</b>을 써요.")
b("prespre", "We saw a ____ eagle high above the mountain.", ["flown", "flying"], 1,
  "독수리가 직접 날고 있는(능동·진행) 것이므로 현재분사 <b>flying</b>을 써요.")
b("prespre", "The ____ students cheered for their school team.", ["shouting", "shouted"], 0,
  "학생들이 직접 소리를 지르고 있는(능동·진행) 것이므로 현재분사 <b>shouting</b>을 써요.")
b("prespre", "Don't wake up the ____ puppy on the rug.", ["slept", "sleeping"], 1,
  "강아지가 자고 있는(진행) 상태이므로 현재분사 <b>sleeping</b>을 써요.")
b("prespre", "Everyone clapped for the ____ athlete.", ["winning", "won"], 0,
  "선수가 직접 이긴(능동) 주체이므로 현재분사 <b>winning</b>을 써요.")
# pastpre (6)
b("pastpre", "Please put the ____ eggs in a bowl.", ["boiling", "boiled"], 1,
  "삶아진(수동·완료) 달걀이므로 과거분사 <b>boiled</b>를 써요.")
b("pastpre", "My uncle works at a ____ car shop.", ["using", "used"], 1,
  "이미 사용된(수동) 중고차를 뜻하므로 과거분사 <b>used</b>를 써요.")
b("pastpre", "She swept the ____ leaves off the stairs.", ["fallen", "falling"], 0,
  "계단에 이미 떨어져 쌓인(완료) 낙엽을 쓸어내는 것이므로 과거분사 <b>fallen</b>을 써요.")
b("pastpre", "He fixed the ____ chair with glue.", ["breaking", "broken"], 1,
  "이미 부서진(수동·완료) 의자를 고친 것이므로 과거분사 <b>broken</b>을 써요.")
b("pastpre", "Mom served ____ bread with butter for breakfast.", ["baked", "baking"], 0,
  "빵이 구워진(수동) 것이므로 과거분사 <b>baked</b>를 써요.")
b("pastpre", "The police returned the ____ bike to its owner.", ["stealing", "stolen"], 1,
  "자전거가 도난당한(수동) 것이므로 steal의 과거분사 <b>stolen</b>을 써요.")
# prespost (6)
b("prespost", "The girl ____ next to Mina is my cousin.", ["sitting", "sat", "sit"], 0,
  "소녀가 직접 앉아 있는(능동·진행) 상태이고 수식어구가 따르므로 명사 뒤에 <b>sitting</b>을 써요.")
b("prespost", "Do you know the boy ____ a red backpack?", ["carried", "carrying", "carries"], 1,
  "소년이 빨간 배낭을 직접 메고 있는(능동) 관계이므로 현재분사 <b>carrying</b>을 써요.")
b("prespost", "The bus ____ to the airport leaves every ten minutes.", ["gone", "went", "going"], 2,
  "공항으로 가고 있는(능동·진행) 버스이므로 현재분사 <b>going</b>을 써요.")
b("prespost", "The woman ____ coffee at the table is our English teacher.", ["drinking", "drunk", "drank"], 0,
  "여성이 커피를 직접 마시고 있는(능동·진행) 상태이므로 현재분사 <b>drinking</b>을 써요.")
b("prespost", "The birds ____ in the tree sound peaceful.", ["sung", "singing", "sang"], 1,
  "새들이 나무에서 직접 노래하고 있는(능동·진행) 것이므로 명사 뒤에 <b>singing</b>을 써요.")
b("prespost", "(도서관에서 공부하고 있는 학생들은 조용하다.)",
  ["The students studying in the library are quiet.",
   "The students studied in the library are quiet.",
   "The studying in the library students are quiet."], 0,
  "학생들이 직접 공부하고 있고(능동) 수식어구(in the library)가 따르므로 명사 뒤에 <b>studying</b>을 써요.")
# pastpost (7)
b("pastpost", "This is a song ____ by a famous band.", ["writing", "wrote", "written"], 2,
  "노래가 밴드에 의해 쓰인(수동) 것이므로 write의 과거분사 <b>written</b>을 써요.")
b("pastpost", "The cookies ____ by my grandmother tasted great.", ["baking", "baked", "bake"], 1,
  "쿠키가 할머니에 의해 구워진(수동) 것이므로 과거분사 <b>baked</b>를 써요.")
b("pastpost", "We visited a temple ____ 500 years ago.", ["built", "building", "build"], 0,
  "절이 500년 전에 지어진(수동) 것이므로 build의 과거분사 <b>built</b>를 써요.")
b("pastpost", "The language ____ in Brazil is Portuguese.", ["speaking", "spoke", "spoken"], 2,
  "언어가 브라질에서 사용되는(수동) 것이므로 speak의 과거분사 <b>spoken</b>을 써요.")
b("pastpost", "I ate the sandwich ____ on the kitchen table.", ["leaving", "left", "leave"], 1,
  "샌드위치가 식탁 위에 남겨진(수동) 것이므로 leave의 과거분사 <b>left</b>를 써요.")
b("pastpost", "The photos ____ during our school trip are on the wall.", ["taking", "took", "taken"], 2,
  "사진이 수학여행 동안 찍힌(수동) 것이므로 take의 과거분사 <b>taken</b>을 써요.")
b("pastpost", "(나는 우리 반이 디자인한 티셔츠를 입었다.) I wore a T-shirt ____.",
  ["designing by our class", "designed by our class", "design by our class"], 1,
  "티셔츠가 우리 반에 의해 디자인된(수동) 것이므로 명사 뒤에 <b>designed by our class</b>를 써요.")
# emoing (6)
b("emoing", "The science museum tour was really ____.", ["interesting", "interested"], 0,
  "박물관 견학이 흥미를 일으키는 대상이므로 현재분사 <b>interesting</b>을 써요.")
b("emoing", "It was ____ to hear that our team won first place.", ["surprised", "surprising"], 1,
  "우리 팀이 1등을 했다는 소식이 놀라움을 일으키므로 현재분사 <b>surprising</b>을 써요.")
b("emoing", "The final soccer match was so ____!", ["exciting", "excited"], 0,
  "결승전이 신남을 일으키는 대상이므로 현재분사 <b>exciting</b>을 써요.")
b("emoing", "The long waiting time at the airport was ____.", ["bored", "boring"], 1,
  "긴 대기 시간이 지루함을 일으키는 대상이므로 현재분사 <b>boring</b>을 써요.")
b("emoing", "The news about the earthquake was ____.", ["shocking", "shocked"], 0,
  "지진 소식이 충격을 일으키는 대상이므로 현재분사 <b>shocking</b>을 써요.")
b("emoing", "We got a ____ result after months of practice.", ["satisfied", "satisfying"], 1,
  "결과(result)가 만족감을 주는 대상이므로 현재분사 <b>satisfying</b>을 써요.")
# emoed (7)
b("emoed", "Jinho is very ____ in Korean history.", ["interesting", "interested"], 1,
  "주어(Jinho)가 흥미를 느끼는 것이므로 과거분사 <b>interested</b>를 써요.")
b("emoed", "Everyone was ____ by the magic trick.", ["amazing", "amazed"], 1,
  "모든 사람(Everyone)이 마술을 보고 놀람을 느낀 것이므로 과거분사 <b>amazed</b>를 써요.")
b("emoed", "The students looked ____ during the long lecture.", ["bored", "boring"], 0,
  "학생들이 긴 강연 동안 지루함을 느끼는 것이므로 과거분사 <b>bored</b>를 써요.")
b("emoed", "My parents were ____ with my test score.", ["pleasing", "pleased"], 1,
  "부모님이 성적에 기쁨을 느끼신 것이므로 과거분사 <b>pleased</b>를 써요.")
b("emoed", "I was ____ about going on the school trip.", ["excited", "exciting"], 0,
  "주어(I)가 수학여행에 대해 신남을 느끼는 것이므로 과거분사 <b>excited</b>를 써요.")
b("emoed", "The customers were ____ with the quick service.", ["satisfying", "satisfied"], 1,
  "손님들이 빠른 서비스에 만족감을 느낀 것이므로 과거분사 <b>satisfied</b>를 써요.")
b("emoed", "We were ____ when we saw the sudden snow in April.", ["surprising", "surprised"], 1,
  "주어(We)가 4월의 갑작스러운 눈에 놀람을 느낀 것이므로 과거분사 <b>surprised</b>를 써요.")
# vsgerund (6)
b("vsgerund", '다음 중 "waiting"이 동명사(명사의 용도·목적)로 쓰인 것은?',
  ["a waiting room", "a waiting passenger", "a waiting student"], 0,
  "<b>a waiting room</b>(대기실)은 기다리기 위한 방(= a room for waiting)으로 용도를 나타내는 동명사예요.")
b("vsgerund", '다음 중 "walking"이 동명사(명사의 용도·목적)로 쓰인 것은?',
  ["a walking man", "a walking stick", "a walking child"], 1,
  "<b>a walking stick</b>(지팡이)은 걷기 위한 막대(= a stick for walking)로 용도를 나타내는 동명사예요.")
b("vsgerund", '다음 중 "singing"이 현재분사(명사 수식)로 쓰인 것은?',
  ["a singing contest", "a singing class", "a singing girl"], 2,
  "<b>a singing girl</b>(노래하고 있는 소녀)은 명사의 동작을 수식하는 현재분사예요. 나머지는 용도를 나타내는 동명사예요.")
b("vsgerund", '다음 중 "drawing"이 동명사(보어, ~하는 것)로 쓰인 문장은?',
  ["She is drawing a map.", "My favorite activity is drawing.", "He is drawing cartoons."], 1,
  '<b>My favorite activity is drawing.</b>(가장 좋아하는 활동은 그림 그리기이다)의 drawing은 "~하는 것"의 동명사 보어예요.')
b("vsgerund", '다음 중 "cooking"이 현재분사(진행형)로 쓰인 문장은?',
  ["His job is cooking.", "Her hobby is cooking.", "Dad is cooking pasta."], 2,
  '<b>Dad is cooking pasta.</b>(아빠는 파스타를 요리하고 계신다)는 진행형이므로 현재분사예요. 나머지는 동명사 보어예요.')
b("vsgerund", '다음 중 "reading"이 동명사(보어, ~하는 것)로 쓰인 문장은?',
  ["The girl is reading a comic.", "Mina's hobby is reading.", "The students are reading quietly."], 1,
  '<b>Mina\'s hobby is reading.</b>(미나의 취미는 독서이다)의 reading은 "~하는 것"을 뜻하는 동명사 보어예요. 나머지는 진행형 현재분사예요.')

save(sys.argv[1], "5-1", "중학영문법 클리어 2 · Chapter 5 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 5 Unit 1: 현재분사와 과거분사",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>① 수식받는 명사와 능동(-ing)/수동(p.p.) 관계인지, ② 감정을 일으키는지(-ing)/느끼는지(-ed), ③ 현재분사인지 동명사인지</b> 따져 보세요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 현재분사(-ing) 능동·진행 / 과거분사(p.p.) 수동·완료 · 단독 수식은 명사 앞, 수식어구 동반 시 명사 뒤 · "
     "감정 유발 -ing / 감정 느낌 -ed · 현재분사(수식·진행) vs. 동명사(용도·~하는 것)")
