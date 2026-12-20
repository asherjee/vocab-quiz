# 중학영문법 클리어 2 Chapter 6 Unit 1 (수동태의 기본 개념) → content/grammar/clear2-c06u1.json
# 실전 20 = K2 + A4 + B4 + C3 + M4 + E3
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "voice": "능동태(주어가 행위함) vs 수동태(행위를 받음·당함)",
    "pp": "수동태 형태 be + p.p. (불규칙 과거분사 주의)",
    "byagent": "행위자 표시: by + 목적격 (by him / by her)",
    "omitby": "by + 목적격 생략 (일반인·불명확·상황 중심)",
    "present": "현재시제 수동태: am / are / is + p.p.",
    "past": "과거시제 수동태: was / were + p.p.",
    "future": "미래시제 수동태: will be + p.p.",
}

steps = [
 {"tag": "1단계 · 연극반 대본 연습", "title": "능동태 vs 수동태 (be + p.p.)",
  "html": comic("🎭 연극반에서 대본을 연습해요", [
      ("📖", [(FOX, "In this play, Romeo <b class=\"v\">loves</b> Juliet.", "l"),
              (PANDA, "So Juliet <b class=\"r\">is loved</b> by Romeo!", "r")]),
      ("🎬", [(BEAR, "Good! Now make \"the window\" the subject.", "l"),
              (FOX_T, "Tom broke it → The window <b class=\"r\">was broken</b> by Tom!", "r")]),
    ]) + look("loves 와 is loved, broke 와 was broken 은 주어의 역할이 어떻게 다를까?",
      "<b>능동태</b>(loves, broke)는 주어가 행동을 직접 하고, <b>수동태</b>(is loved, was broken)는 주어가 행동을 받거나 당해요. "
      "능동태의 목적어가 수동태의 주어가 되며, 동사는 <b>be동사 + 과거분사(p.p.)</b>로 바뀌어요.") + rule(
      "<b>능동태</b>: 주어가 행위를 직접 함 → Romeo <b>loves</b> Juliet.<br>"
      "<b>수동태</b>: 주어가 행위를 받음·당함 → <b>be동사 + p.p.</b> (Juliet <b>is loved</b> by Romeo.)<br>"
      "※ 불규칙 과거분사(p.p.) 주의: break–broke–<b>broken</b>, take–took–<b>taken</b>, sing–sang–<b>sung</b>, write–wrote–<b>written</b>"),
  "qs": [q("Many teenagers ____ this novel.", ["read", "are read"], 0, "주어 Many teenagers가 소설을 직접 읽으므로 능동태 <b>read</b>."),
         q("This novel ____ by many teenagers.", ["reads", "is read"], 1, "주어 This novel은 읽히는 대상(수동)이므로 <b>is read</b>.")]},
 {"tag": "2단계 · 학교 미술 전시회", "title": "행위자 by + 목적격",
  "html": comic("🎨 미술 전시회에서 작품을 감상해요", [
      ("🖼️", [(FOX, "Who drew this picture? It's amazing!", "l"),
              (PANDA, "She drew it. It was drawn <b class=\"v\">by her</b>.", "r")]),
      ("💡", [(BEAR, "Right! The light bulb was invented <b class=\"v\">by Thomas Edison</b>.", "l"),
              (FOX_Q, "Not \"by she\" — it's \"<b class=\"r\">by her</b>\"!", "r")]),
    ]) + look("She drew the picture 를 수동태로 바꿀 때 왜 by she 가 아니라 by her 를 쓸까?",
      "전치사 <b>by</b> 뒤에는 반드시 <b>목적격</b>을 써야 해요. 주격 she → 목적격 <b>her</b>, he → <b>him</b>, they → <b>them</b>으로 바꿔요.", PANDA_T) + rule(
      "수동태에서 행위자는 동사 뒤에 <b>by + 목적격</b>으로 나타내요.<br>"
      "She drew the picture. → The picture was drawn <b>by her</b>.<br>"
      "인칭대명사 목적격: I → <b>me</b>, he → <b>him</b>, she → <b>her</b>, we → <b>us</b>, they → <b>them</b>"),
  "qs": [q("He wrote the report. → The report was written ____.", ["by he", "by him"], 1, "전치사 by 뒤에는 목적격을 쓰므로 <b>by him</b>."),
         q("She took the picture. → The picture was taken ____.", ["by her", "by she"], 0, "전치사 by 뒤에는 목적격을 쓰므로 <b>by her</b>.")]},
 {"tag": "3단계 · 학교 신문 취재", "title": "by + 목적격 생략",
  "html": comic("📰 동아리 방에서 학교 신문 기사를 써요", [
      ("🌍", [(PANDA, "English <b class=\"v\">is spoken</b> all over the world.", "l"),
              (FOX_T, "Wait, where did \"by people\" go?", "r")]),
      ("🚲", [(BEAR, "We drop it when the doer is general, unknown, or less important.", "l"),
              (PANDA_Q, "Like \"My bike <b class=\"r\">was stolen</b> yesterday\"! We don't know who took it!", "r")]),
    ]) + look("English is spoken all over the world 나 My bike was stolen yesterday 에 왜 by + 목적격이 없을까?",
      "행위자가 <b>막연한 일반인</b>(people)이거나 <b>분명하지 않을 때</b>(someone), 또는 행위자보다 <b>상황·결과가 더 중요할 때</b>는 by + 목적격을 생략해요.") + rule(
      "<b>by + 목적격</b>을 생략할 수 있는 3가지 경우:<br>"
      "① 행위자가 막연한 일반인: English is spoken all over the world. (by people 생략)<br>"
      "② 행위자가 분명하지 않음: My bike was stolen yesterday. (by someone 생략)<br>"
      "③ 행위자보다 상황이 더 중요: Five people were killed in the accident."),
  "qs": [q("My bike was stolen yesterday. 에서 by + 목적격이 생략된 이유는?",
           ["행위자가 분명하지 않아서", "주어가 복수라서"], 0, "누가 훔쳤는지 알 수 없어 <b>행위자가 분명하지 않아서</b> 생략했어요."),
         q("(일반인 행위자 생략) People speak Spanish in Mexico. → ____",
           ["Spanish is spoken in Mexico.", "Spanish speaks in Mexico."], 0, "일반인(by people)을 생략하고 현재 수동태 <b>Spanish is spoken in Mexico.</b>")]},
 {"tag": "4단계 · 학교 축제 준비 회의", "title": "수동태의 시제 (현재·과거·미래)",
  "html": comic("🎪 학교 축제 준비 상황을 점검해요", [
      ("🧹", [(BEAR, "The kitchen <b class=\"v\">is cleaned</b> every day.", "l"),
              (PANDA, "And the movie <b class=\"v\">was released</b> yesterday!", "r")]),
      ("🎉", [(FOX, "What about the school festival?", "l"),
              (BEAR, "The festival <b class=\"r\">will be held</b> next month!", "r")]),
    ]) + look("is cleaned, was released, will be held 에서 시제에 따라 바뀌는 부분은 어디일까?",
      "과거분사(p.p.)는 그대로 두고 <b>be동사</b>만 시제와 주어의 수에 맞춰 바꿔요. 현재는 <b>am/are/is</b>, 과거는 <b>was/were</b>, 미래는 <b>will be</b>예요.", FOX_T) + rule(
      "① <b>현재시제</b>: <b>am / are / is + p.p.</b> (Computers are used everywhere.)<br>"
      "② <b>과거시제</b>: <b>was / were + p.p.</b> (All flights were canceled because of the storm.)<br>"
      "③ <b>미래시제</b>: <b>will be + p.p.</b> (The fence will be painted by my dad.)"),
  "qs": [q("All flights ____ because of the storm yesterday.", ["were canceled", "will be canceled"], 0,
           "yesterday(과거) + 복수 주어 → 과거 수동태 <b>were canceled</b>."),
         q("The fence ____ by my dad tomorrow.", ["will painted", "will be painted"], 1,
           "미래 수동태는 will be + p.p. → <b>will be painted</b>.")]},
]

final = [
 # K(0) 밑줄 친 부분의 옳은 해석 고르기
 q("The actor is loved by many fans. (is loved의 알맞은 해석은?)",
   ["사랑한다", "사랑받는다"], 1,
   "is loved는 현재 수동태(be + p.p.)이므로 <b>사랑받는다</b>.",
   "6-1-K1 is loved", "voice"),
 q("A frog was caught by a boy. (was caught의 알맞은 해석은?)",
   ["잡았다", "잡혔다"], 1,
   "was caught는 과거 수동태(be + p.p.)이므로 <b>잡혔다</b>.",
   "6-1-K2 was caught", "voice"),
 # A 괄호 안에서 알맞은 것 고르기
 q("These cookies ____ yesterday.",
   ["baked", "were baked"], 1,
   "주어 These cookies(복수)는 구워진 대상이고 yesterday(과거)이므로 <b>were baked</b>.",
   "6-1-A1 were baked", "past"),
 q("The photo ____ by a famous photographer.",
   ["took", "was taken"], 1,
   "주어 The photo(단수)는 사진작가에 의해 찍힌 대상이므로 과거 수동태 <b>was taken</b>.",
   "6-1-A2 was taken", "past"),
 q("A lot of tourists ____ the museum every year.",
   ["visit", "are visited"], 0,
   "주어 A lot of tourists가 박물관을 직접 방문하므로 능동태 <b>visit</b>.",
   "6-1-A3 visit", "voice"),
 q("The 34th Olympic Games ____ in Los Angeles.",
   ["will held", "will be held"], 1,
   "미래 수동태는 will be + p.p. 형태이므로 <b>will be held</b>.",
   "6-1-A4 will be held", "future"),
 # B 수동태로 바꿔 쓰기
 q("수동태로 바꾼 문장은? (일반인 행위자 생략) People use the Internet almost every day. → ____",
   ["The Internet is used almost every day.",
    "The Internet are used almost every day.",
    "The Internet was used almost every day.",
    "The Internet is use almost every day."], 0,
   "단수 주어 the Internet + 현재시제 + 일반인(by people) 생략 → <b>The Internet is used almost every day.</b>",
   "6-1-B1 Internet", "omitby"),
 q("수동태로 바꾼 문장은? The teacher respected Emma's opinion. → ____",
   ["Emma's opinion is respected by the teacher.",
    "Emma's opinion was respected by the teacher.",
    "Emma's opinion were respected by the teacher.",
    "Emma's opinion was respect by the teacher."], 1,
   "respected(과거) + 단수 주어 Emma's opinion + by 행위자 → <b>Emma's opinion was respected by the teacher.</b>",
   "6-1-B2 opinion", "past"),
 q("수동태로 바꾼 문장은? Big animals eat small animals. → ____",
   ["Small animals is eaten by big animals.",
    "Small animals are ate by big animals.",
    "Small animals are eaten by big animals.",
    "Small animals were eaten by big animals."], 2,
   "eat(현재) + 복수 주어 Small animals + eat의 p.p.(eaten) → <b>Small animals are eaten by big animals.</b>",
   "6-1-B3 small animals", "present"),
 q("수동태로 바꾼 문장은? He will translate this book. → ____",
   ["This book will translated by him.",
    "This book will be translated by he.",
    "This book is translated by him.",
    "This book will be translated by him."], 3,
   "미래 수동태 will be + p.p.에 행위자는 목적격(by him) → <b>This book will be translated by him.</b>",
   "6-1-B4 translate", "byagent"),
 # C 우리말에 맞게 완성하기
 q("(그 건물은 2002년에 지어졌다.) The building ____ in 2002. [build]",
   ["built", "is built", "was built", "was builded"], 2,
   "in 2002(과거) + 단수 주어 + build의 불규칙 p.p.(built) → <b>was built</b>.",
   "6-1-C1 was built", "pp"),
 q("(그의 새 앨범이 다음 달에 출시될 것이다.) His new album ____ next month. [release]",
   ["will release", "will released", "was released", "will be released"], 3,
   "next month(미래) + 수동태(will be + p.p.) → <b>will be released</b>.",
   "6-1-C2 will be released", "future"),
 q("(그 노래는 전 세계에서 많은 사람들에 의해 불려진다.) The song ____ many people around the world. [sing]",
   ["sings by", "is sang by", "is sung by", "was sung by"], 2,
   "현재 수동태 + sing의 불규칙 p.p.(sung) + 행위자 by → <b>is sung by</b>.",
   "6-1-C3 is sung by", "pp"),
 # M 30초 완성 map
 q("Someone stole my wallet. → My wallet ____ someone.",
   ["stole by", "was stole by", "was stolen by", "were stolen by"], 2,
   "과거 수동태 + steal의 불규칙 p.p.(stolen) + by → <b>was stolen by</b>.",
   "6-1-M1 was stolen by", "pp"),
 q("[현재, love] The song ____ by many people.",
   ["is loved", "are loved", "was loved", "loved"], 0,
   "현재시제 + 단수 주어 The song → <b>is loved</b>.",
   "6-1-M2 is loved", "present"),
 q("[과거, write] These books ____ by Jim.",
   ["was written", "were written", "were wrote", "are written"], 1,
   "과거시제 + 복수 주어 These books + write의 p.p.(written) → <b>were written</b>.",
   "6-1-M3 were written", "past"),
 q("[미래, finish] The work ____ by Amy.",
   ["will finish", "will finished", "is finished", "will be finished"], 3,
   "미래 수동태는 will be + p.p. → <b>will be finished</b>.",
   "6-1-M4 will be finished", "future"),
 # E 책 설명 예문 보충
 q("수동태로 바꾼 문장은? She drew the picture. → ____",
   ["The picture was drawn by she.",
    "The picture was drew by her.",
    "The picture was drawn by her.",
    "The picture is drawn by her."], 2,
   "drew(과거) → was drawn(draw의 p.p.) + 목적격 by her → <b>The picture was drawn by her.</b>",
   "6-1-E1 by her", "byagent"),
 q("(영어는 전 세계에서 사용된다. — 일반인 행위자 생략) English ____ all over the world.",
   ["speaks", "is spoke", "is spoken", "are spoken"], 2,
   "일반인 행위자(by people)는 생략하고, 단수 주어 + speak의 p.p.(spoken) → <b>is spoken</b>.",
   "6-1-E2 is spoken", "omitby"),
 q("(컴퓨터는 모든 곳에서 사용된다.) Computers ____ everywhere.",
   ["use", "is used", "are used", "were used"], 2,
   "현재 사실 + 복수 주어 Computers + 수동태 → <b>are used</b>.",
   "6-1-E3 are used", "present"),
]

B = Bank("6-1")
b = B.add
# voice (7)
b("voice", "The cake ____ by my sister.", ["made", "was made"], 1, "케이크는 언니에 의해 만들어진 대상(수동)이므로 <b>was made</b>.")
b("voice", "My brother ____ a new bike last week.", ["bought", "was bought"], 0, "주어 My brother가 자전거를 직접 샀으므로 능동태 <b>bought</b>.")
b("voice", "This bridge ____ by many cars every day.", ["crosses", "is crossed"], 1, "다리는 차들에 의해 건너지는 대상(수동)이므로 <b>is crossed</b>.")
b("voice", "Many students ____ the school library after class.", ["use", "are used"], 0, "주어 Many students가 도서관을 직접 이용하므로 능동태 <b>use</b>.")
b("voice", "The email ____ by the manager this morning.", ["sent", "was sent"], 1, "이메일은 매니저에 의해 보내진 대상(수동)이므로 <b>was sent</b>.")
b("voice", "(김 선생님은 우리 학교에서 영어를 가르치신다.) Mr. Kim ____ English at our school.", ["teaches", "is taught"], 0, "주어 Mr. Kim이 영어를 직접 가르치므로 능동태 <b>teaches</b>.")
b("voice", "The storybook is read by children. (is read의 알맞은 해석은?)", ["읽는다", "읽힌다"], 1, "is read는 현재 수동태(be + p.p.)이므로 <b>읽힌다</b>.")
# pp (7)
b("pp", "This scarf was ____ by my grandmother. [make]", ["make", "made", "maked"], 1, "make의 불규칙 과거분사(p.p.)는 <b>made</b>.")
b("pp", "The message was ____ in pencil. [write]", ["wrote", "written", "writing"], 1, "write–wrote–written이므로 과거분사 <b>written</b>.")
b("pp", "Fresh bread is ____ at that bakery every morning. [sell]", ["sell", "sells", "sold"], 2, "sell의 불규칙 과거분사(p.p.)는 <b>sold</b>.")
b("pp", "The lost puppy was ____ near the park. [find]", ["find", "found", "founded"], 1, "find의 불규칙 과거분사(p.p.)는 <b>found</b>.")
b("pp", "All the apples were ____ by the kids. [eat]", ["ate", "eaten", "eat"], 1, "eat–ate–eaten이므로 과거분사 <b>eaten</b>.")
b("pp", "That old tree was ____ down last winter. [cut]", ["cut", "cutted", "cutting"], 0, "cut–cut–cut(A-A-A형)이므로 과거분사 <b>cut</b>.")
b("pp", "The prize was ____ to the best player. [give]", ["gave", "given", "give"], 1, "give–gave–given이므로 과거분사 <b>given</b>.")
# byagent (6)
b("byagent", "This poster was designed ____.", ["by she", "by her", "her"], 1, "수동태의 행위자는 by + 목적격으로 쓰므로 <b>by her</b>.")
b("byagent", "The dinner was cooked ____.", ["by he", "he", "by him"], 2, "전치사 by 뒤에는 대명사 목적격을 쓰므로 <b>by him</b>.")
b("byagent", "The room will be decorated ____.", ["by they", "by them", "with they"], 1, "they의 목적격은 them이므로 행위자는 <b>by them</b>.")
b("byagent", "The concert tickets were bought ____.", ["by us", "by we", "we"], 0, "we의 목적격은 us이므로 행위자는 <b>by us</b>.")
b("byagent", "The cute dog was saved ____.", ["by I", "by me", "me"], 1, "I의 목적격은 me이므로 행위자는 <b>by me</b>.")
b("byagent", "수동태로 바꾼 문장은? She invited Mina to the party. → ____",
  ["Mina was invited to the party by she.", "Mina was invited to the party by her.", "Mina is invited to the party by her."], 1,
  "과거 수동태 was invited + 목적격 by her → <b>Mina was invited to the party by her.</b>")
# omitby (6)
b("omitby", "(프랑스어는 캐나다에서 사용된다. — 일반인 행위자 생략) French ____ in Canada.", ["is spoken", "speaks", "are spoken"], 0, "일반인(by people) 생략 + 단수 주어 + speak의 p.p.(spoken) → <b>is spoken</b>.")
b("omitby", "(내 우산이 어제 도난당했다. — 행위자 불명확) My umbrella ____ yesterday.", ["stole", "was stolen", "were stolen"], 1, "행위자가 불명확해 by someone을 생략하고 과거 수동태 <b>was stolen</b>.")
b("omitby", "(이 도로는 작년에 지어졌다. — 상황 중심) This road ____ last year.", ["built", "is built", "was built"], 2, "상황이 더 중요해 행위자를 생략하고 과거 수동태 <b>was built</b>.")
b("omitby", "(쌀은 아시아에서 많이 재배된다. — 일반인 행위자 생략) Rice ____ a lot in Asia.", ["is grown", "are grown", "grows by"], 0, "일반인 행위자 생략 + 단수 주어 Rice + grow의 p.p.(grown) → <b>is grown</b>.")
b("omitby", "Three houses were destroyed in the fire. 에서 by + 목적격이 생략된 이유는?",
  ["행위자보다 상황·결과가 더 중요해서", "주어가 사람이라서", "미래시제 문장이라서"], 0,
  "화재로 집이 파괴된 <b>상황·결과가 더 중요해서</b> by + 목적격을 생략했다.")
b("omitby", "수동태로 바꾼 문장은? (일반인 행위자 생략) People celebrate Chuseok in Korea. → ____",
  ["Chuseok is celebrated in Korea.", "Chuseok are celebrated in Korea.", "Chuseok was celebrated in Korea."], 0,
  "일반인(by people) 생략 + 현재시제 + 단수 주어 → <b>Chuseok is celebrated in Korea.</b>")
# present (6)
b("present", "The classroom ____ every afternoon.", ["is cleaned", "are cleaned", "cleans"], 0, "every afternoon(현재) + 단수 주어 The classroom → <b>is cleaned</b>.")
b("present", "These flowers ____ by my mom every morning.", ["is watered", "are watered", "are water"], 1, "every morning(현재) + 복수 주어 These flowers → <b>are watered</b>.")
b("present", "I ____ by my classmates as the team leader.", ["am trusted", "is trusted", "are trusted"], 0, "주어 I의 현재 수동태 be동사는 am → <b>am trusted</b>.")
b("present", "This museum ____ by thousands of people every month.", ["visited", "is visited", "are visited"], 1, "every month(현재) + 단수 주어 This museum → <b>is visited</b>.")
b("present", "Korean dramas ____ in many countries today.", ["watch", "is watched", "are watched"], 2, "today(현재) + 복수 주어 Korean dramas → <b>are watched</b>.")
b("present", "Milk ____ in the fridge.", ["is kept", "are kept", "is keep"], 0, "일반적 현재 사실 + 단수 주어 Milk + keep의 p.p.(kept) → <b>is kept</b>.")
# past (6)
b("past", "The stadium ____ in 2018.", ["is built", "was built", "were built"], 1, "in 2018(과거) + 단수 주어 The stadium → <b>was built</b>.")
b("past", "The two letters ____ last Friday.", ["was sent", "were sent", "are sent"], 1, "last Friday(과거) + 복수 주어 The two letters → <b>were sent</b>.")
b("past", "This smartphone ____ by a Korean company in 2020.", ["is made", "was made", "were made"], 1, "in 2020(과거) + 단수 주어 This smartphone → <b>was made</b>.")
b("past", "All the windows ____ yesterday morning.", ["were cleaned", "was cleaned", "are cleaned"], 0, "yesterday morning(과거) + 복수 주어 All the windows → <b>were cleaned</b>.")
b("past", "The famous painting ____ in 1911.", ["was stolen", "were stolen", "is stolen"], 0, "in 1911(과거) + 단수 주어 The famous painting → <b>was stolen</b>.")
b("past", "The students ____ by the principal yesterday.", ["praised", "was praised", "were praised"], 2, "yesterday(과거) + 복수 주어 + by the principal → <b>were praised</b>.")
# future (6)
b("future", "The school trip ____ next Friday.", ["will hold", "will held", "will be held"], 2, "미래 수동태는 will be + p.p. → <b>will be held</b>.")
b("future", "The results ____ on the website tomorrow.", ["will post", "will posted", "will be posted"], 2, "tomorrow(미래) + 수동태(will be + p.p.) → <b>will be posted</b>.")
b("future", "This old gym ____ next year.", ["will rebuild", "will be rebuilt", "will rebuilt"], 1, "미래 수동태는 will be + p.p.(rebuild→rebuilt) → <b>will be rebuilt</b>.")
b("future", "The winner ____ at the end of the show.", ["will be chosen", "will chosen", "will choose"], 0, "우승자는 뽑히는 대상(미래 수동태) → <b>will be chosen</b>.")
b("future", "Your package ____ tomorrow afternoon.", ["will deliver", "will delivered", "will be delivered"], 2, "소포는 배달되는 대상(미래 수동태) → <b>will be delivered</b>.")
b("future", "The bridge ____ by the end of this month.", ["will be fixed", "will fixed", "will fix"], 0, "다리는 수리되는 대상(미래 수동태 will be + p.p.) → <b>will be fixed</b>.")

save(sys.argv[1], "6-1", "중학영문법 클리어 2 · Chapter 6 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 6 Unit 1: 수동태의 기본 개념",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"주어가 행동을 직접 하는가, 당하는가? 시제는 현재·과거·미래 중 무엇인가? by 뒤는 목적격인가?\"</b>를 순서대로 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 능동태(직접 함) vs 수동태(<b>be + p.p.</b>, 받음·당함) · 행위자 <b>by + 목적격</b>(by him/her, 일반인·불명확·상황 중심이면 생략) · "
     "현재 <b>am/are/is + p.p.</b> · 과거 <b>was/were + p.p.</b> · 미래 <b>will be + p.p.</b>")
