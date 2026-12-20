# 중학영문법 클리어 2 Chapter 1 Unit 2 (현재진행형, 과거진행형) → content/grammar/clear2-c01u2.json
# 책 내용 추출본(c01u2/out.json) 기반 작성. 실전 20 = K3 + A5 + B5 + C4 + M3
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "presprog": "현재진행형 (am/are/is + -ing): 지금 진행 중인 동작·가까운 미래 계획",
    "habit": "현재시제 vs 현재진행형: 반복·습관·일반적 사실은 현재시제",
    "pastprog": "과거진행형 (was/were + -ing): 과거 특정 시점에 진행 중이던 동작",
    "stative": "진행형 불가 상태동사 (소유·지각·감정·인식)",
    "have": "have 구분: 소유는 진행형 불가 / '먹다'는 진행형 가능",
    "begoing": "be going to 구분: + 장소(가는 중이다) vs + 동사원형(~할 것이다)",
}

steps = [
 {"tag": "1단계 · 동아리 방과 방과 후 계획", "title": "현재진행형 (am / are / is + -ing)",
  "html": comic("🎸 방과 후 밴드 동아리 연습실", [
      ("📱", [(PANDA, "Where are you? We practice every Friday!", "l"),
              (FOX, "Sorry! I <b class=\"v\">am studying</b> in the library now.", "r")]),
      ("🌧️", [(PANDA_Q, "It <b class=\"v\">is raining</b> outside now. Bring an umbrella!", "l"),
               (FOX, "Got it! And Minho <b class=\"r\">is coming</b> to our club next week.", "r")]),
      ("🎬", [(PANDA, "Nice! What <b class=\"r\">are</b> you <b class=\"r\">doing</b> tonight?", "l"),
              (FOX, "I<b class=\"r\">'m going</b> to the movies with my sister.", "r")]),
    ]) + look("practice every Friday(현재시제)와 am studying now(현재진행형)는 어떻게 다르고, is coming next week는 왜 현재진행형을 썼을까?",
      "<b>every Friday</b>처럼 반복되는 습관은 현재시제, <b>now</b>처럼 지금 진행 중인 동작은 현재진행형(<b>am/are/is + -ing</b>)을 써요. "
      "또 <b>next week·tonight</b> 같은 미래 표현과 함께 쓰면 <b>가까운 미래의 계획</b>도 나타낼 수 있어요.", FOX_T) + rule(
      "<b>현재진행형</b>: <b>am / are / is + 동사원형-ing</b><br>"
      "• 지금 진행 중인 동작·상황: It <b>is raining</b> now in Seoul. / Some people <b>are surfing</b> at the beach.<br>"
      "• 가까운 미래의 계획: He <b>is coming</b> next week. / What <b>are</b> you <b>doing</b> tonight?<br>"
      "• 비교 — 반복·습관은 현재시제: I <b>study</b> English every day. ↔ I <b>am studying</b> English now."),
  "qs": [q("Look! The bus ____ right now.", ["comes", "is coming"], 1,
           "Look!과 right now로 보아 지금 진행 중인 동작이므로 현재진행형 <b>is coming</b>을 써요."),
         q("He ____ his friends tonight.", ["is meeting", "met"], 0,
           "tonight처럼 가까운 미래의 계획은 현재진행형 <b>is meeting</b>으로 나타낼 수 있어요.")]},
 {"tag": "2단계 · 어젯밤 연락이 안 된 이유", "title": "과거진행형 (was / were + -ing)",
  "html": comic("📞 등굣길, 어젯밤 통화 이야기", [
      ("📱", [(FOX, "I called you at 9 p.m. yesterday. What <b class=\"v\">were</b> you <b class=\"v\">doing</b>?", "l"),
              (PANDA_Q, "Sorry! I <b class=\"v\">was taking</b> a shower at that time.", "r")]),
      ("🏫", [(BEAR, "When I saw Momo at the library earlier, she <b class=\"r\">was reading</b> a history book.", "l"),
              (PANDA, "Yes, I studied hard for the exam last night!", "r")]),
    ]) + look("studied(과거시제)와 was taking / was reading(과거진행형)은 언제 구분해서 쓸까?",
      "단순히 과거에 있었던 사실(<b>last night</b> 등)은 과거시제를 쓰고, <b>at 9 p.m. yesterday·at that time·when I saw ~</b>처럼 "
      "과거의 <b>특정 시점에 진행 중이던 동작</b>은 과거진행형(<b>was/were + -ing</b>)을 써요.", PANDA_T) + rule(
      "<b>과거진행형</b>: <b>was / were + 동사원형-ing</b> (단수 주어 was / you·복수 주어 were)<br>"
      "• 과거 특정 시점의 진행 동작: What <b>were</b> you <b>doing</b> at 9 p.m. yesterday?<br>"
      "• when절과 함께: When I saw Bill, he <b>was talking</b> on the phone.<br>"
      "• 비교 — 과거 사실은 과거시제: I <b>took</b> a shower last night. ↔ I <b>was taking</b> a shower at that time."),
  "qs": [q("What ____ at 8 p.m. yesterday?", ["were you doing", "are you doing"], 0,
           "at 8 p.m. yesterday(과거의 특정 시점)이므로 과거진행형 <b>were you doing</b>이 맞아요."),
         q("When I entered the classroom, my friends ____ about the trip.", ["are talking", "were talking"], 1,
           "When I entered(과거 시점)에 진행 중이던 동작이고 복수 주어(my friends)이므로 <b>were talking</b>을 써요.")]},
 {"tag": "3단계 · 진행형으로 못 쓰는 동사와 have", "title": "상태동사 vs 동작동사",
  "html": comic("🍜 학교 앞 분식집 점심시간", [
      ("🥢", [(BEAR, "I <b class=\"v\">am having</b> ramen right now. Want some?", "l"),
              (FOX, "Yes, please! I <b class=\"r\">have</b> two extra spoons here.", "r")]),
      ("😋", [(PANDA, "It smells great! I <b class=\"r\">love</b> spicy food.", "l"),
              (FOX_T, "Wait—why 'I <b class=\"r\">have</b>' and 'I <b class=\"r\">love</b>', not 'am having' or 'am loving'?", "r")]),
      ("💡", [(BEAR, "I <b class=\"r\">know</b> why! Owning things and feelings are states, not actions.", "l")]),
    ]) + look("같은 have인데 'am having ramen'은 되고 'I have two extra spoons'는 왜 진행형으로 안 썼을까?",
      "진행형은 <b>동작</b>을 나타내는 동사에만 쓸 수 있어요. <b>have</b>가 '먹다' 뜻일 때는 동작이라 진행형(<b>am having</b>)이 가능하지만, "
      "'가지고 있다(소유)' 뜻일 때는 상태라서 진행형으로 쓰지 않아요.", FOX_T) + rule(
      "<b>진행형으로 쓸 수 없는 상태동사</b> (동작이 아닌 상태를 나타냄)<br>"
      "• <b>소유</b>: have, belong 등 · <b>지각</b>: see, hear, smell, sound, taste 등<br>"
      "• <b>감정</b>: like, hate, love 등 · <b>인식</b>: know, understand, believe 등<br>"
      "• <b>have 주의</b>: 소유는 진행형 ❌ (He <b>has</b> a lot of money.) / '먹다'는 진행형 ⭕ (He <b>is having</b> lunch now.)"),
  "qs": [q("I ____ the answer to this math problem.", ["know", "am knowing"], 0,
           "know는 인식을 나타내는 상태동사이므로 진행형 대신 <b>know</b>를 써요."),
         q("My family ____ dinner at a restaurant right now.", ["has", "is having"], 1,
           "여기서 have는 '먹다'라는 동작을 뜻하므로 현재진행형 <b>is having</b>을 쓸 수 있어요.")]},
 {"tag": "4단계 · be going to 헷갈리지 않기", "title": "현재진행형 vs 미래",
  "html": comic("📚 주말 아침, 서점 앞길", [
      ("🚶", [(PANDA, "Hi, Pip! Where are you going?", "l"),
              (FOX, "I<b class=\"v\">'m going to</b> the bookstore now.", "r")]),
      ("📖", [(PANDA_Q, "Oh, what are you going to do there?", "l"),
              (FOX, "I<b class=\"r\">'m going to</b> buy a new comic book!", "r")]),
    ]) + look("둘 다 I'm going to로 시작하는데, 뜻이 왜 다를까?",
      "<b>to 뒤에 무엇이 오는지</b> 확인하세요! <b>to + 장소(명사)</b>면 '~에 가는 중이다'(현재진행형), "
      "<b>to + 동사원형</b>이면 '~할 것이다'(미래)예요.", PANDA_T) + rule(
      "<b>be going to 구분하기</b><br>"
      "• <b>be going to + 장소(명사)</b> = ~에 가는 중이다 <b>〈현재진행형〉</b><br>"
      "&nbsp;&nbsp;I'm going to <b>the market</b> now. (나는 지금 시장에 가는 중이다.)<br>"
      "• <b>be going to + 동사원형</b> = ~할 것이다 <b>〈미래〉</b><br>"
      "&nbsp;&nbsp;I'm going to <b>buy</b> some vegetables. (나는 야채를 살 것이다.)"),
  "qs": [q("She is going to the library now. → ____",
           ["그녀는 지금 도서관에 가는 중이다.", "그녀는 지금 도서관에 갈 것이다."], 0,
           "to 뒤에 장소(the library)가 왔으므로 현재진행형 '<b>그녀는 지금 도서관에 가는 중이다.</b>'가 맞아요."),
         q("We are going to visit our science teacher. → ____",
           ["우리는 과학 선생님을 방문하는 중이다.", "우리는 과학 선생님을 방문할 것이다."], 1,
           "to 뒤에 동사원형(visit)이 왔으므로 미래 표현 '<b>우리는 과학 선생님을 방문할 것이다.</b>'가 맞아요.")]},
]

final = [
 # 0 (K) 개념 우선 확인 — 옳은 해석 고르기 (3)
 q("It was raining. → ____", ["비가 오는 중이다.", "비가 오는 중이었다."], 1,
   "<b>was + -ing</b>는 과거진행형이므로 '<b>비가 오는 중이었다.</b>'가 맞아요.", "1-2-K1 was raining", "pastprog"),
 q("I'm going to the park now. → ____", ["나는 지금 공원에 갈 것이다.", "나는 지금 공원에 가는 중이다."], 1,
   "be going to 뒤에 장소(the park)가 왔으므로 현재진행형 '<b>나는 지금 공원에 가는 중이다.</b>'가 맞아요.", "1-2-K2 going to", "begoing"),
 q("He is having pizza. → ____", ["그는 피자를 가지고 있다.", "그는 피자를 먹고 있다."], 1,
   "have가 진행형(<b>is having</b>)으로 쓰이면 소유가 아니라 '먹다' 뜻이므로 '<b>그는 피자를 먹고 있다.</b>'가 맞아요.", "1-2-K3 having pizza", "have"),
 # A 괄호 안에서 알맞은 것 고르기 (5)
 q("I ____ you.", ["believe", "am believing"], 0,
   "believe는 인식을 나타내는 상태동사로 진행형을 쓰지 않으므로 <b>believe</b>가 맞아요.", "1-2-A1 believe", "stative"),
 q("The students ____ a math test now.", ["take", "are taking"], 1,
   "now(지금 진행 중)와 복수 주어(The students)에 맞춰 현재진행형 <b>are taking</b>을 써요.", "1-2-A2 are taking", "presprog"),
 q("He ____ his email every morning.", ["checks", "is checking"], 0,
   "every morning처럼 반복되는 습관은 현재시제 <b>checks</b>를 써요.", "1-2-A3 checks", "habit"),
 q("My little sister ____ spiders.", ["hates", "is hating"], 0,
   "hate는 감정을 나타내는 상태동사이므로 진행형 대신 현재시제 <b>hates</b>를 써요.", "1-2-A4 hates", "stative"),
 q("Jenny ____ her homework when I called.", ["does", "was doing"], 1,
   "when I called(과거의 특정 시점)에 진행 중이던 동작이므로 과거진행형 <b>was doing</b>이 맞아요.", "1-2-A5 was doing", "pastprog"),
 # B 어법에 맞게 고쳐 쓰기 (5)
 q("어법에 맞게 고친 문장은? (원문: I am having three sisters.) ____",
   ["I have three sisters.", "I am having three sisters.", "I has three sisters.", "I was having three sisters."], 0,
   "세 명의 여동생이 있다는 소유 상태는 진행형으로 쓸 수 없으므로 <b>I have three sisters.</b>로 고쳐요.", "1-2-B1 have", "have"),
 q("어법에 맞게 고친 문장은? (원문: What were you reading now?) ____",
   ["What were you reading now?", "What are you reading now?", "What is you reading now?", "What do you reading now?"], 1,
   "now가 있으므로 과거진행형 were를 현재진행형 are로 바꿔 <b>What are you reading now?</b>라고 써요.", "1-2-B2 are reading", "presprog"),
 q("어법에 맞게 고친 문장은? (원문: We are understanding your situation.) ____",
   ["We are understanding your situation.", "We were understanding your situation.",
    "We understand your situation.", "We understands your situation."], 2,
   "understand는 인식 상태동사로 진행형을 쓰지 않으므로 <b>We understand your situation.</b>으로 고쳐요.", "1-2-B3 understand", "stative"),
 q("어법에 맞게 고친 문장은? (원문: It is snowing a lot in winter.) ____",
   ["It is snowing a lot in winter.", "It snow a lot in winter.",
    "It snows a lot in winter.", "It was snowing a lot in winter."], 2,
   "겨울마다 반복되는 일반적인 사실(in winter)은 현재시제로 쓰므로 <b>It snows a lot in winter.</b>가 맞아요.", "1-2-B4 snows", "habit"),
 q("어법에 맞게 고친 문장은? (원문: She is sleeping when we arrived home.) ____",
   ["She is sleeping when we arrived home.", "She were sleeping when we arrived home.",
    "She was sleeping when we arrived home.", "She sleeps when we arrived home."], 2,
   "when we arrived home(과거 시점)에 진행 중이던 동작이므로 과거진행형 <b>She was sleeping when we arrived home.</b>으로 고쳐요.", "1-2-B5 was sleeping", "pastprog"),
 # C 우리말과 일치하도록 문장 완성하기 (4)
 q("(우리는 지금 야구 경기장에 가고 있다.) We ____ to the baseball stadium now.",
   ["are going", "is going", "were going", "go"], 0,
   "복수 주어 We와 now(지금 진행 중)에 맞춰 현재진행형 <b>are going</b>을 써요.", "1-2-C1 are going", "presprog"),
 q("(두 소년이 K-pop 음악에 맞춰 춤을 추고 있었다.) Two boys ____ to K-pop music.",
   ["was dancing", "were dancing", "are dancing", "were danceing"], 1,
   "복수 주어(Two boys)의 과거진행형이고 dance는 e를 빼고 -ing를 붙이므로 <b>were dancing</b>이 맞아요.", "1-2-C2 were dancing", "pastprog"),
 q("(나는 영자 신문을 읽고 있다.) I ____ an English newspaper.",
   ["am reading", "was reading", "is reading", "read"], 0,
   "주어 I의 현재진행형('읽고 있다')이므로 <b>am reading</b>을 써요.", "1-2-C3 am reading", "presprog"),
 q("(Jack은 그때 수영장에서 수영을 하고 있었다.) Jack ____ in the pool at that time.",
   ["is swimming", "were swimming", "was swiming", "was swimming"], 3,
   "단수 주어 Jack의 과거진행형이고 swim은 m을 한 번 더 써서 -ing를 붙이므로 <b>was swimming</b>이 맞아요.", "1-2-C4 was swimming", "pastprog"),
 # M 30초 완성 map (3)
 q("I ____ my bike every day.", ["ride", "am riding"], 0,
   "every day처럼 매일 반복되는 습관은 현재시제 <b>ride</b>를 써요.", "1-2-M1 ride", "habit"),
 q("(내가 들어왔을 때 그는 TV를 보고 있었다.) He ____ TV when I came in.", ["watched", "was watching"], 1,
   "내가 들어왔을 때(when I came in) 이미 TV를 보고 있던 중이었으므로 과거진행형 <b>was watching</b>이 맞아요.", "1-2-M2 was watching", "pastprog"),
 q("We ____ a plan.", ["have", "are having"], 0,
   "계획을 '가지고 있다'는 소유 상태이므로 진행형 대신 <b>have</b>를 써요.", "1-2-M3 have", "have"),
]

B = Bank("1-2")
b = B.add
# presprog (8: 진행 중 5 + 가까운 미래 계획 3)
b("presprog", "Look! The kids ____ soccer on the playground.", ["play", "are playing"], 1,
  "Look!으로 지금 진행 중인 동작을 나타내므로 현재진행형 <b>are playing</b>을 써요.")
b("presprog", "Be quiet! The baby ____ in the room now.", ["is sleeping", "sleeps"], 0,
  "now(지금 진행 중)와 단수 주어(The baby)에 맞춰 <b>is sleeping</b>을 써요.")
b("presprog", "What ____ you doing in the kitchen right now?", ["are", "were", "do"], 0,
  "right now(지금) 진행 중인 동작을 묻는 의문문이므로 <b>are</b>가 맞아요.")
b("presprog", "Minji ____ a letter to her cousin now.", ["writes", "is writing", "is writeing"], 1,
  "now가 있으므로 현재진행형이고 write는 e를 빼고 -ing를 붙여 <b>is writing</b>을 써요.")
b("presprog", "The dogs ____ across the grass right now.", ["is running", "are runing", "are running"], 2,
  "복수 주어(The dogs)이고 run은 n을 한 번 더 써서 -ing를 붙이므로 <b>are running</b>이 맞아요.")
b("presprog", "My aunt ____ from Jeju tomorrow.", ["is arriving", "arrived"], 0,
  "tomorrow처럼 가까운 미래의 계획은 현재진행형 <b>is arriving</b>으로 나타낼 수 있어요.")
b("presprog", "We ____ for Busan early tomorrow morning.", ["are leaving", "left"], 0,
  "tomorrow morning처럼 가까운 미래의 계획은 현재진행형 <b>are leaving</b>으로 나타낼 수 있어요.")
b("presprog", "Sora ____ her grandparents next Sunday.", ["visited", "is visiting"], 1,
  "next Sunday(가까운 미래의 계획)는 현재진행형 <b>is visiting</b>으로 나타낼 수 있어요.")
# habit (7)
b("habit", "My dad ____ coffee every morning.", ["drinks", "is drinking"], 0,
  "every morning처럼 반복되는 습관은 현재시제 <b>drinks</b>를 써요.")
b("habit", "We ____ to the library every Saturday.", ["are going", "go"], 1,
  "every Saturday(매주 반복되는 습관)에는 현재시제 <b>go</b>를 써요.")
b("habit", "The museum ____ at 9 a.m. every day.", ["is opening", "opens"], 1,
  "매일 반복되는 일정(every day)은 현재시제 <b>opens</b>를 써요.")
b("habit", "It ____ a lot in July in Korea.", ["is raining", "rains"], 1,
  "매년 7월에 반복되는 계절적 사실은 현재시제 <b>rains</b>를 써요.")
b("habit", "Yuna usually ____ the subway to school.", ["takes", "is taking"], 0,
  "usually처럼 평소의 습관을 말할 때는 현재시제 <b>takes</b>를 써요.")
b("habit", "They ____ basketball after school on Wednesdays.", ["play", "are playing"], 0,
  "on Wednesdays(수요일마다 반복되는 습관)에는 현재시제 <b>play</b>를 써요.")
b("habit", "My brother always ____ his hands before meals.", ["is washing", "washes"], 1,
  "always와 함께 쓰여 평소 습관을 나타내므로 현재시제 <b>washes</b>가 맞아요.")
# pastprog (8)
b("pastprog", "I ____ a comic book at 10 p.m. last night.", ["am reading", "was reading"], 1,
  "at 10 p.m. last night(과거의 특정 시점)이므로 과거진행형 <b>was reading</b>을 써요.")
b("pastprog", "The students ____ the classroom at that time.", ["was cleaning", "were cleaning", "are cleaning"], 1,
  "at that time(과거 시점)이고 주어가 복수(The students)이므로 <b>were cleaning</b>이 맞아요.")
b("pastprog", "When the bell rang, Mina ____ on the board.", ["writes", "is writing", "was writing"], 2,
  "When the bell rang(과거 시점)에 진행 중이던 동작이므로 과거진행형 <b>was writing</b>을 써요.")
b("pastprog", "What ____ you doing when the rain started?", ["were", "was", "are"], 0,
  "과거 시점(when the rain started)에 주어 you의 과거진행형이므로 <b>were</b>를 써요.")
b("pastprog", "Mom ____ dinner when Dad got home.", ["cooks", "was cooking", "is cooking"], 1,
  "when Dad got home(과거 시점)에 진행 중이던 동작이므로 <b>was cooking</b>이 맞아요.")
b("pastprog", "We ____ for the bus at 8 o'clock yesterday morning.", ["were waiting", "was waiting", "are waiting"], 0,
  "어제 아침 8시(과거 특정 시점)에 복수 주어 We가 진행하던 동작이므로 <b>were waiting</b>을 써요.")
b("pastprog", "Jinho ____ on the bench when I passed by.", ["is sitting", "was sitting", "was siting"], 1,
  "과거 시점(when I passed by)의 진행형이고 sit은 t를 한 번 더 써서 <b>was sitting</b>이 맞아요.")
b("pastprog", "My cousins ____ board games at that time.", ["was playing", "were playing", "are playing"], 1,
  "at that time(과거 특정 시점)이고 주어가 복수(My cousins)이므로 <b>were playing</b>이 맞아요.")
# stative (7)
b("stative", "That soup ____ really delicious.", ["smells", "is smelling"], 0,
  "smell(~한 냄새가 나다)은 지각 상태동사이므로 진행형 대신 <b>smells</b>를 써요.")
b("stative", "This red umbrella ____ to my older sister.", ["is belonging", "belongs"], 1,
  "belong(속하다)은 소유를 나타내는 상태동사이므로 <b>belongs</b>를 써요.")
b("stative", "I ____ your story completely.", ["am believing", "believe"], 1,
  "believe(믿다)는 인식 상태동사로 진행형을 쓰지 않으므로 <b>believe</b>가 맞아요.")
b("stative", "Your plan ____ very exciting!", ["sounds", "is sounding"], 0,
  "sound(~하게 들리다)는 지각 상태동사이므로 진행형 대신 <b>sounds</b>를 써요.")
b("stative", "Most students in my class ____ chocolate ice cream.", ["are loving", "love"], 1,
  "love(매우 좋아하다)는 감정 상태동사이므로 진행형 대신 <b>love</b>가 맞아요.")
b("stative", "Now I ____ the main idea of the story.", ["understand", "am understanding"], 0,
  "Now가 있어도 understand는 인식 상태동사이므로 진행형 대신 <b>understand</b>를 써요.")
b("stative", "This orange juice ____ too sweet.", ["is tasting", "tastes"], 1,
  "taste(~한 맛이 나다)는 지각 상태동사이므로 진행형으로 쓰지 않고 <b>tastes</b>를 써요.")
# have (7)
b("have", "Suji ____ two cute puppies at home.", ["has", "is having"], 0,
  "강아지를 '가지고 있다(기르다)'는 소유 상태이므로 진행형 대신 <b>has</b>를 써요.")
b("have", "Look! The boys ____ sandwiches in the cafeteria.", ["has", "are having"], 1,
  "Look!과 함께 쓰여 샌드위치를 '먹는 중'이라는 동작을 나타내므로 <b>are having</b>이 맞아요.")
b("have", "I ____ a brand-new blue backpack.", ["am having", "have"], 1,
  "가방을 '가지고 있다'는 소유 의미이므로 진행형 불가, <b>have</b>가 맞아요.")
b("have", "We ____ breakfast together right now.", ["are having", "have"], 0,
  "right now와 함께 아침을 '먹고 있다'는 동작을 뜻하므로 <b>are having</b>을 써요.")
b("have", "(내가 전화했을 때 그녀는 가족과 저녁을 먹고 있었다.) She ____ dinner with her family when I called.", ["had", "was having"], 1,
  "when I called(과거 시점)에 저녁을 '먹고 있던 중'이므로 <b>was having</b>이 맞아요.")
b("have", "My school ____ a large gym and a big library.", ["is having", "has"], 1,
  "학교가 시설을 '가지고 있다'는 소유 상태이므로 진행형 대신 <b>has</b>를 써요.")
b("have", "They are having noodles now. → ____", ["그들은 지금 국수를 가지고 있다.", "그들은 지금 국수를 먹고 있다."], 1,
  "have가 진행형(<b>are having</b>)으로 쓰이면 '먹다' 뜻이므로 '<b>그들은 지금 국수를 먹고 있다.</b>'가 맞아요.")
# begoing (7)
b("begoing", "I'm going to the subway station now. → ____", ["나는 지금 지하철역에 갈 것이다.", "나는 지금 지하철역에 가는 중이다."], 1,
  "be going to 뒤에 장소(the subway station)가 왔으므로 현재진행형 '<b>나는 지금 지하철역에 가는 중이다.</b>'가 맞아요.")
b("begoing", "He is going to join the tennis club. → ____", ["그는 테니스 동아리에 가입하는 중이다.", "그는 테니스 동아리에 가입할 것이다."], 1,
  "be going to 뒤에 동사원형(join)이 왔으므로 미래 표현 '<b>그는 테니스 동아리에 가입할 것이다.</b>'가 맞아요.")
b("begoing", "We are going to the science museum right now. → ____", ["우리는 지금 과학 박물관에 가는 중이다.", "우리는 지금 과학 박물관에 갈 것이다."], 0,
  "to 뒤에 장소(the science museum)가 왔으므로 현재진행형 '<b>우리는 지금 과학 박물관에 가는 중이다.</b>'로 해석해요.")
b("begoing", "She is going to bake cookies this afternoon. → ____", ["그녀는 오늘 오후에 쿠키를 굽는 중이다.", "그녀는 오늘 오후에 쿠키를 구울 것이다."], 1,
  "to 뒤에 동사원형(bake)이 왔으므로 미래 표현 '<b>그녀는 오늘 오후에 쿠키를 구울 것이다.</b>'가 맞아요.")
b("begoing", "(나는 지금 우체국에 가는 중이다.) I am going ____ now.", ["to the post office", "visit the post office", "to visit the post office"], 0,
  "'~에 가는 중이다'(현재진행형)는 <b>be going to + 장소</b>이므로 <b>to the post office</b>가 맞아요.")
b("begoing", "(그들은 내일 새 영화를 볼 것이다.) They are going ____ a new movie tomorrow.", ["to the watch", "to watch", "watching"], 1,
  "미래 표현('~할 것이다')은 <b>be going to + 동사원형</b>이므로 <b>to watch</b>가 맞아요.")
b("begoing", "다음 중 현재진행형('~에 가는 중이다')으로 쓰인 문장은? ____",
  ["She is going to study art.", "He is going to the gym now.", "We are going to eat out tonight."], 1,
  "to 뒤에 장소(the gym)가 온 <b>He is going to the gym now.</b>가 현재진행형이에요.")

save(sys.argv[1], "1-2", "중학영문법 클리어 2 · Chapter 1 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 1 Unit 2: 현재진행형, 과거진행형",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"지금 진행 중인가? 반복 습관인가? 과거 특정 시점인가? 상태동사인가?\"</b>를 판단하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 현재진행형(am/are/is + -ing): 지금 진행 중·가까운 미래 계획 · 반복·습관은 현재시제 · "
     "과거진행형(was/were + -ing): 과거 특정 시점 진행 · 상태동사(소유·지각·감정·인식)는 진행형 불가 (단, '먹다' have는 가능) · "
     "be going to + 장소(가는 중) vs + 동사원형(~할 것이다)")
