# 중학영문법 클리어 2 Chapter 1 Unit 3 (현재완료의 개념) → content/grammar/clear2-c01u3.json
# 실전 20 = K2 + A5 + B5 + C3 + M2 + E3
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "meaning": "현재완료의 의미: 과거 일이 현재까지 이어짐 (for/since 등과 함께)",
    "havehas": "주어에 따른 have / has (3인칭 단수 주어 → has)",
    "pp": "과거분사(p.p.): have/has 뒤에 과거형이 아니라 p.p.",
    "neg": "현재완료 부정문: have/has + not(never) + p.p. (haven't / hasn't)",
    "ques": "현재완료 의문문과 대답: Have/Has + 주어 + p.p. ~? / Yes, ~ have(has).",
    "pasttime": "특정 과거 시점(yesterday, last ~, ~ ago, in 연도) → 과거시제만 가능",
    "when": "의문사 When은 특정 과거 시점을 물어 과거시제만 가능 (현재완료 불가)",
}

steps = [
    {"tag": "1단계 · 밴드부 연습실", "title": "현재완료의 의미와 have/has + p.p.",
     "html": comic("🎸 학교 밴드부 연습실에서 핍과 모모가 대화해요", [
         ("🚲", [
             (FOX_Q, 'Oh no! I <b class="v">have lost</b> my bicycle.', "l"),
             (PANDA_Q, "Really? So you still don't have it?", "r"),
         ]),
         ("🎸", [
             (BEAR, 'Cheer up, Pip. Momo <b class="v">has played</b> the guitar for three years, right?', "l"),
             (PANDA, 'Yes! I <b class="v">have known</b> Pip since elementary school, too.', "r"),
         ]),
     ]) + look(
         '"I lost my bicycle."과 "I have lost my bicycle."은 현재 상황에 어떤 차이가 있을까?',
         "<b>과거시제(lost)</b>는 과거에 잃어버렸다는 사실만 말해 지금 찾았는지 알 수 없어요. "
         "반면 <b>현재완료(have lost)</b>는 과거에 일어난 일이 <b>현재까지 이어져</b> 지금도 없는 상태임을 나타내요. "
         "주어가 3인칭 단수(Momo)면 <b>has</b>를 쓰고, 뒤에는 과거형이 아니라 <b>과거분사(p.p.)</b>인 known을 써요.",
         FOX_T,
     ) + rule(
         "<b>현재완료 형태</b>: <b>have / has + 과거분사(p.p.)</b> (주어가 3인칭 단수면 <b>has</b>)<br>"
         "<b>현재완료 의미</b>: 과거에 일어난 일이 현재까지 계속되거나 영향을 미칠 때 사용 (for + 기간, since + 시점 등)<br>"
         "<b>불규칙 과거분사 주의</b>: know–knew–<b>known</b>, write–wrote–<b>written</b>, see–saw–<b>seen</b>, eat–ate–<b>eaten</b>"
     ),
     "qs": [
         q("She ____ played the violin for five years.", ["have", "has"], 1,
           "주어가 3인칭 단수(She)이므로 <b>has</b> + p.p. 형태를 써요."),
         q("We have ____ each other since middle school.", ["knew", "known"], 1,
           "have 뒤에는 과거형(knew)이 아니라 과거분사(p.p.) <b>known</b>이 와야 해요."),
     ]},
    {"tag": "2단계 · 시험 끝난 날", "title": "과거시제 vs. 현재완료",
     "html": comic("🎬 시험이 끝나고 핍과 모모가 주말 이야기를 나눠요", [
         ("🍿", [
             (FOX, 'I <b class="v">watched</b> a great movie <b class="r">yesterday</b>!', "l"),
             (PANDA, 'Nice! I <b class="v">went</b> to Busan with my family <b class="r">last weekend</b>.', "r"),
         ]),
         ("⚠️", [
             (FOX_T, 'Wait... can I say "I have watched it <b class="r">yesterday</b>"?', "l"),
             (BEAR, 'No! <b class="r">yesterday</b>, <b class="r">last ~</b>, <b class="r">~ ago</b>는 과거시제랑만 써야 해요.', "r"),
         ]),
     ]) + look(
         "왜 yesterday, last weekend, two years ago, in 2017 같은 표현은 현재완료와 함께 쓸 수 없을까?",
         "이런 표현들은 이미 끝난 <b>특정 과거 시점</b>만 딱 짚어 말해요. "
         "현재완료는 과거와 <b>현재를 연결</b>하는 시제이기 때문에, 특정 과거 시점 표현이 있으면 반드시 <b>과거시제</b>를 써야 해요.",
         PANDA_T,
     ) + rule(
         "<b>특정 과거 시점 표현 → 과거시제만 가능 (현재완료 ❌)</b><br>"
         "yesterday, last night/week/month/year, ~ ago, in + 과거 연도(in 2017 등)<br>"
         "I <b>made</b> dinner yesterday. (○) / I have made dinner yesterday. (×)<br>"
         "He <b>lived</b> in London last year. (과거) vs. He <b>has lived</b> in London for a year. (현재까지 계속)"
     ),
     "qs": [
         q("Minho ____ to Seoul three days ago.", ["moved", "has moved"], 0,
           "three days ago는 특정 과거 시점이므로 과거시제 <b>moved</b>를 써요."),
         q("It ____ for two hours, and it is still raining.", ["rained", "has rained"], 1,
           "2시간 전부터 지금까지 계속 비가 오고 있으므로 현재완료 <b>has rained</b>를 써요."),
     ]},
    {"tag": "3단계 · 기말고사 전날", "title": "현재완료 부정문과 never 위치",
     "html": comic("📚 시험 전날 도서관에서 공부해요", [
         ("📝", [
             (PANDA_Q, 'I <b class="v">haven\'t finished</b> my science report yet!', "l"),
             (FOX, 'Don\'t worry. It <b class="v">hasn\'t rained</b> since morning, so we can study longer.', "r"),
         ]),
         ("🍜", [
             (BEAR, "Take a break and try this spicy noodle!", "l"),
             (PANDA, 'Thanks! I <b class="v">have</b> <b class="r">never</b> <b class="v">eaten</b> it before.', "r"),
         ]),
     ]) + look(
         "현재완료 부정문에서 not과 never는 어느 위치에 들어갈까?",
         "일반동사처럼 don't/didn't를 쓰지 않고, <b>have / has 바로 뒤</b>에 not 또는 never를 넣어요. "
         '즉 <b>have/has + not(never) + p.p.</b> 어순이며, "never has eaten"처럼 have/has 앞에 쓰면 틀려요.',
         FOX_T,
     ) + rule(
         "<b>현재완료 부정문</b>: <b>have / has + not(never) + p.p.</b><br>"
         "<b>줄임말</b>: have not → <b>haven't</b> · has not → <b>hasn't</b><br>"
         "<b>어순 주의</b>: She <b>has never eaten</b> Thai food. (○) / She never has eaten Thai food. (×)"
     ),
     "qs": [
         q("Jiho ____ finished his math homework yet.", ["doesn't", "hasn't"], 1,
           "현재완료 부정문은 have/has + not + p.p. 형태이므로 3인칭 단수 <b>hasn't</b>를 써요."),
         q("다음 중 어법상 옳은 문장은?",
           ["He never has visited Jeju-do.", "He has never visited Jeju-do."], 1,
           "never는 have/has와 p.p. 사이에 와요 → <b>He has never visited Jeju-do.</b>"),
     ]},
    {"tag": "4단계 · 개학날 여행 토크", "title": "현재완료 의문문 vs. When 의문문",
     "html": comic("✈️ 방학이 끝나고 교실에서 여행 이야기를 나눠요", [
         ("🗺️", [
             (FOX, '<b class="v">Have</b> you ever <b class="v">been</b> to Busan?', "l"),
             (PANDA, 'Yes, I <b class="v">have</b>! I went there with my club.', "r"),
         ]),
         ("📅", [
             (FOX, '<b class="r">When did</b> you <b class="r">go</b> there?', "l"),
             (BEAR, 'Good! <b class="r">When</b>은 특정 과거 시점을 물으니 "When have you gone"은 안 돼요.', "r"),
         ]),
     ]) + look(
         "현재완료 의문문은 어떻게 만들고 대답하며, 왜 When과는 함께 쓸 수 없을까?",
         "현재완료 의문문은 <b>Have/Has + 주어 + p.p. ~?</b>로 만들고, 대답도 <b>Yes, 주어 have/has. / No, 주어 haven't/hasn't.</b>로 해요. "
         "하지만 의문사 <b>When</b>은 '정확히 언제(특정 과거 시점)'인지 묻기 때문에 현재완료가 아니라 <b>When did + 주어 + 동사원형 ~?</b>을 써야 해요.",
         PANDA_T,
     ) + rule(
         "<b>현재완료 의문문</b>: <b>Have / Has + 주어 + (ever) + p.p. ~?</b><br>"
         "<b>대답</b>: <b>Yes, 주어 have/has.</b> / <b>No, 주어 haven't/hasn't.</b><br>"
         "<b>When 의문문</b>: 특정 과거 시점을 묻기 때문에 <b>과거시제만 가능</b><br>"
         "When <b>did</b> you make dinner? (○) / When have you made dinner? (×)"
     ),
     "qs": [
         q("A: Have you seen Minji lately?  B: No, I ____.", ["didn't", "haven't"], 1,
           "Have you ~?로 물었으므로 부정 대답도 <b>No, I haven't.</b>로 해요."),
         q("____ you buy that new backpack?", ["When did", "When have"], 0,
           "의문사 When은 특정 과거 시점을 묻기 때문에 과거시제 <b>When did</b>를 써요."),
     ]},
]

final = [
    # K 개념 우선 확인 (2)
    q("(나는 작년에 그 영화를 봤다.) 다음 중 옳은 문장은?",
      ["I watched the movie last year.", "I have watched the movie last year."], 0,
      "last year는 특정 과거 시점 표현이므로 현재완료가 아니라 과거시제 <b>watched</b>를 써요.",
      "1-3-K1 last year", "pasttime"),
    q("(3일 동안 비가 오고 있다.) 다음 중 옳은 문장은?",
      ["It rained for three days.", "It has rained for three days."], 1,
      "3일 전부터 지금까지 계속 비가 오고 있으므로 현재완료 <b>has rained</b>가 맞아요.",
      "1-3-K2 for three days", "meaning"),
    # A 알맞은 것 고르기 (5)
    q("They ____ the house two years ago.", ["built", "have built"], 0,
      "two years ago(2년 전)는 특정 과거 시점이므로 과거시제 <b>built</b>를 써요.",
      "1-3-A1 two years ago", "pasttime"),
    q("We have ____ each other for a long time.", ["knew", "known"], 1,
      "현재완료는 have + 과거분사(p.p.)이므로 know의 과거분사 <b>known</b>이 와야 해요.",
      "1-3-A2 known", "pp"),
    q("She ____ played the piano since 2020.", ["have", "has"], 1,
      "주어가 3인칭 단수(She)이므로 <b>has</b>를 써요.",
      "1-3-A3 has", "havehas"),
    q("I ____ Daniel at the soccer stadium in 2017.", ["met", "have met"], 0,
      "in 2017은 특정 과거 시점이므로 과거시제 <b>met</b>를 써요.",
      "1-3-A4 in 2017", "pasttime"),
    q("When ____ to Jeju-do?", ["did you go", "have you gone"], 0,
      "의문사 When은 특정 과거 시점을 묻기 때문에 현재완료가 아니라 과거시제 <b>did you go</b>를 써요.",
      "1-3-A5 When", "when"),
    # B 어법에 맞게 고치기 / 옳으면 ○ (5)
    q("다음 문장을 어법에 맞게 바르게 고친 것은? 「Jake has won the lottery last month.」",
      ["Jake have won the lottery last month.",
       "Jake won the lottery last month.",
       "Jake has win the lottery last month.",
       "고칠 필요 없음 (옳은 문장)"], 1,
      "last month는 특정 과거 시점이므로 현재완료 has won을 과거시제 <b>won</b>으로 고쳐야 해요.",
      "1-3-B1 last month", "pasttime"),
    q("다음 문장을 어법에 맞게 바르게 고친 것은? 「Alex used this iPad for three years. He is still using it.」",
      ["Alex have used this iPad for three years. He is still using it.",
       "Alex has use this iPad for three years. He is still using it.",
       "Alex has used this iPad for three years. He is still using it.",
       "고칠 필요 없음 (옳은 문장)"], 2,
      "3년 전부터 지금까지 계속(still) 쓰고 있으므로 3인칭 단수 현재완료 <b>has used</b>로 고쳐야 해요.",
      "1-3-B2 still using", "meaning"),
    q("다음 문장을 어법상 바르게 판단한 것은? 「I ate hamburgers with my friends yesterday.」",
      ["I have eaten hamburgers with my friends yesterday.",
       "I has eaten hamburgers with my friends yesterday.",
       "I have ate hamburgers with my friends yesterday.",
       "고칠 필요 없음 (옳은 문장)"], 3,
      "yesterday는 특정 과거 시점이고 과거시제 <b>ate</b>를 썼으므로 어법상 <b>옳은 문장</b>이에요.",
      "1-3-B3 yesterday", "pasttime"),
    q("다음 문장을 어법에 맞게 바르게 고친 것은? 「Did you ever played chess?」",
      ["Have you ever played chess?",
       "Has you ever played chess?",
       "Did you have played chess?",
       "고칠 필요 없음 (옳은 문장)"], 0,
      "경험을 묻는 현재완료 의문문은 Have/Has + 주어 + p.p. 형태이므로 <b>Have you ever played chess?</b>가 맞아요.",
      "1-3-B4 Have you ever", "ques"),
    q("다음 문장을 어법에 맞게 바르게 고친 것은? 「She has eaten never Thai food before.」",
      ["She have never eaten Thai food before.",
       "She has never eaten Thai food before.",
       "She has never ate Thai food before.",
       "고칠 필요 없음 (옳은 문장)"], 1,
      "현재완료 부정문에서 never는 have/has와 p.p. 사이에 오므로 <b>She has never eaten</b>이 맞아요.",
      "1-3-B5 has never eaten", "neg"),
    # C 우리말에 맞게 문장 완성 (3)
    q("(나는 지난 주말에 그 박물관을 방문했다.) I ____ the museum last weekend.",
      ["have visited", "visited", "has visited", "have visit"], 1,
      "last weekend는 특정 과거 시점이므로 과거시제 <b>visited</b>를 써요.",
      "1-3-C1 visited", "pasttime"),
    q("(그 작가는 3년 동안 그 소설을 써 왔다.) The author ____ the novel for three years.",
      ["wrote", "have written", "has written", "has wrote"], 2,
      "3년 전부터 지금까지 써 왔으므로 현재완료이고, 주어가 3인칭 단수(The author)라 <b>has written</b>을 써요.",
      "1-3-C2 has written", "pp"),
    q("(그녀는 어제 이후로 나에게 전화하지 않고 있다.) She ____ me since yesterday.",
      ["didn't call", "have not called", "not has called", "has not called"], 3,
      "since yesterday(어제 이후로 쭉)이므로 3인칭 단수 현재완료 부정문 <b>has not called</b>를 써요.",
      "1-3-C3 has not called", "neg"),
    # M 30초 완성 map (2)
    q("I ____ tennis last Friday.", ["played", "have played"], 0,
      "last Friday는 특정 과거 시점이므로 과거시제 <b>played</b>를 써요.",
      "1-3-M1 last Friday", "pasttime"),
    q("I ____ tennis for three years. I still play every weekend.", ["played", "have played"], 1,
      "3년 전부터 지금까지 계속(still) 치고 있으므로 현재완료 <b>have played</b>를 써요.",
      "1-3-M2 for an hour", "meaning"),
    # E 책 설명 예문 보충 (3)
    q("A: Have you seen her lately?  B: Yes, I ____.", ["did", "have", "am", "has"], 1,
      "현재완료 의문문(Have you ~?)에는 <b>Yes, I have.</b>로 대답해요.",
      "1-3-E1 seen lately", "ques"),
    q("(두 달 동안 비가 오지 않고 있다.) It ____ rained for two months.",
      ["haven't", "didn't", "hasn't", "isn't"], 2,
      "주어가 It(3인칭 단수)이고 현재완료 부정문이므로 has not의 줄임말 <b>hasn't</b>를 써요.",
      "1-3-E2 hasn't rained", "neg"),
    q("다음 중 어법상 옳은 문장은?",
      ["When have you made dinner?",
       "When have you make dinner?",
       "When did you made dinner?",
       "When did you make dinner?"], 3,
      "의문사 When은 특정 과거 시점을 묻기 때문에 과거시제 <b>When did you make dinner?</b>가 맞아요.",
      "1-3-E3 When did", "when"),
]

B = Bank("1-3")
b = B.add
# meaning (7)
b("meaning", "(그녀는 5년째 대구에 살고 있다.) She ____ in Daegu for five years.", ["lived", "has lived"], 1,
  "5년 전부터 지금까지 계속 살고 있으므로 현재완료 <b>has lived</b>를 써요.")
b("meaning", "(지민이는 지갑을 잃어버려 지금도 못 찾았다.) Jimin ____ his wallet.", ["lost", "has lost"], 1,
  "과거에 잃어버린 상태가 지금까지 이어지므로 현재완료 <b>has lost</b>를 써요.")
b("meaning", "We ____ best friends since 2021.", ["were", "have been"], 1,
  "since 2021(2021년 이래로 지금까지)이므로 현재완료 <b>have been</b>을 써요.")
b("meaning", "Minseo ____ at this restaurant for two years. She still works there.", ["worked", "has worked"], 1,
  "2년 전부터 지금도 계속(still) 일하고 있으므로 현재완료 <b>has worked</b>를 써요.")
b("meaning", "My brother ____ this bike for four years. He still rides it every day.", ["has had", "had"], 0,
  "4년 전부터 지금까지 계속(still) 가지고 있으므로 현재완료 <b>has had</b>를 써요.")
b("meaning", "They ____ English since elementary school.", ["studied", "have studied"], 1,
  "since(초등학생 때부터 지금까지)와 함께 쓰므로 현재완료 <b>have studied</b>를 써요.")
b("meaning", "(그는 10년 동안 이 학교에서 영어를 가르쳐 왔다.) He ____ English at this school for ten years.",
  ["has taught", "taught"], 0,
  "10년 전부터 지금까지 계속 가르쳐 왔으므로 현재완료 <b>has taught</b>를 써요.")
# havehas (6)
b("havehas", "My sister ____ lived in Jeju for three years.", ["have", "has"], 1,
  "주어 My sister는 3인칭 단수이므로 <b>has</b>를 써요.")
b("havehas", "Tom and I ____ known each other since 2022.", ["have", "has"], 0,
  "주어 Tom and I는 복수이므로 <b>have</b>를 써요.")
b("havehas", "The train ____ just arrived at the station.", ["have", "has"], 1,
  "주어 The train은 3인칭 단수이므로 <b>has</b>를 써요.")
b("havehas", "You ____ grown a lot since last summer.", ["have", "has"], 0,
  "주어가 You일 때는 <b>have</b>를 써요.")
b("havehas", "My parents ____ worked at that hospital for ten years.", ["have", "has"], 0,
  "주어 My parents는 복수이므로 <b>have</b>를 써요.")
b("havehas", "This cafe ____ been open since 2018.", ["have", "has"], 1,
  "주어 This cafe는 3인칭 단수이므로 <b>has</b>를 써요.")
# pp (7)
b("pp", "She has ____ three letters to her friend.", ["wrote", "written", "write"], 1,
  "has 뒤에는 과거분사(p.p.)가 와야 해요. write의 과거분사는 <b>written</b>이에요.")
b("pp", "I have ____ that comedy movie twice.", ["saw", "see", "seen"], 2,
  "have 뒤에는 과거분사(p.p.)가 와야 해요. see의 과거분사는 <b>seen</b>이에요.")
b("pp", "Sujin has ____ lunch already.", ["ate", "eaten", "eat"], 1,
  "has 뒤에는 과거분사(p.p.)가 와야 해요. eat의 과거분사는 <b>eaten</b>이에요.")
b("pp", "Oh no, I have ____ my phone screen.", ["broke", "broken", "break"], 1,
  "have 뒤에는 과거분사(p.p.)가 와야 해요. break의 과거분사는 <b>broken</b>이에요.")
b("pp", "They have ____ many photos at the park.", ["took", "take", "taken"], 2,
  "have 뒤에는 과거분사(p.p.)가 와야 해요. take의 과거분사는 <b>taken</b>이에요.")
b("pp", "He has ____ to his cousin in Canada.", ["spoke", "spoken", "speak"], 1,
  "has 뒤에는 과거분사(p.p.)가 와야 해요. speak의 과거분사는 <b>spoken</b>이에요.")
b("pp", "We have ____ this song many times before.", ["sang", "sung", "sing"], 1,
  "have 뒤에는 과거분사(p.p.)가 와야 해요. sing의 과거분사는 <b>sung</b>이에요.")
# neg (6)
b("neg", "I ____ met his younger brother before.", ["haven't", "hasn't", "didn't"], 0,
  "주어가 I이고 뒤에 과거분사 met이 있으므로 현재완료 부정문 <b>haven't</b>를 써요.")
b("neg", "It ____ snowed here since December.", ["haven't", "hasn't", "doesn't"], 1,
  "주어가 It(3인칭 단수)이고 뒤에 과거분사 snowed가 있으므로 <b>hasn't</b>를 써요.")
b("neg", "Mina ____ finished her book report yet.", ["hasn't", "didn't", "haven't"], 0,
  "주어가 3인칭 단수(Mina)이고 현재완료 부정문이므로 <b>hasn't</b>를 써요.")
b("neg", "다음 중 어법상 옳은 문장은?",
  ["I have not never tried sushi.", "I have never tried sushi.", "I have tried never sushi."], 1,
  "never는 have/has와 p.p. 사이에 와요 → <b>I have never tried sushi.</b>")
b("neg", "다음 중 어법상 옳은 문장은?",
  ["He has not read this comic book.", "He not has read this comic book.", "He have not read this comic book."], 0,
  "3인칭 단수 현재완료 부정문은 has + not + p.p. → <b>He has not read this comic book.</b>")
b("neg", "They ____ heard any news from Kevin since Monday.", ["haven't", "hasn't", "aren't"], 0,
  "주어가 They(복수)이고 since Monday가 있으므로 현재완료 부정문 <b>haven't</b>를 써요.")
# ques (6)
b("ques", "____ you ever visited Gyeongju?", ["Have", "Did", "Do"], 0,
  "뒤에 과거분사 visited가 있으므로 현재완료 의문문 <b>Have</b>로 시작해요.")
b("ques", "____ Jiwon finished her piano practice?", ["Have", "Has", "Did"], 1,
  "주어가 3인칭 단수(Jiwon)이고 과거분사 finished가 있으므로 <b>Has</b>로 시작해요.")
b("ques", "A: Have you read this webtoon?  B: Yes, I ____.", ["have", "did", "am"], 0,
  "Have you ~?로 물었으므로 대답은 <b>Yes, I have.</b>예요.")
b("ques", "A: Has your dad arrived home yet?  B: No, he ____.", ["didn't", "haven't", "hasn't"], 2,
  "Has he ~?로 물었으므로 부정 대답은 <b>No, he hasn't.</b>예요.")
b("ques", "A: Have they won the basketball game?  B: Yes, they ____.", ["has", "have", "did"], 1,
  "Have they ~?로 물었으므로 <b>Yes, they have.</b>로 대답해요.")
b("ques", "다음 중 어법상 옳은 의문문은?",
  ["Has she ever rode a horse?", "Did she ever ridden a horse?", "Has she ever ridden a horse?"], 2,
  "현재완료 의문문은 Has + 주어 + p.p. → ride의 과거분사는 ridden이므로 <b>Has she ever ridden a horse?</b>가 맞아요.")
# pasttime (7)
b("pasttime", "I ____ a new notebook yesterday.", ["bought", "have bought"], 0,
  "yesterday는 특정 과거 시점이므로 과거시제 <b>bought</b>를 써요.")
b("pasttime", "We ____ a science museum last Saturday.", ["visited", "have visited"], 0,
  "last Saturday는 특정 과거 시점이므로 과거시제 <b>visited</b>를 써요.")
b("pasttime", "My uncle ____ to Canada five years ago.", ["has moved", "moved"], 1,
  "five years ago는 특정 과거 시점이므로 과거시제 <b>moved</b>를 써요.")
b("pasttime", "She ____ first prize in the speech contest in 2022.", ["has won", "won"], 1,
  "in 2022는 특정 과거 시점이므로 과거시제 <b>won</b>을 써요.")
b("pasttime", "He ____ his glasses at school yesterday afternoon.", ["left", "has left"], 0,
  "yesterday afternoon은 특정 과거 시점이므로 과거시제 <b>left</b>를 써요.")
b("pasttime", "They ____ dinner together last night.", ["have had", "had"], 1,
  "last night은 특정 과거 시점이므로 과거시제 <b>had</b>를 써요.")
b("pasttime", "다음 중 어법상 옳은 문장은?",
  ["I have met Sora two days ago.", "I met Sora two days ago.", "I has met Sora two days ago."], 1,
  "two days ago는 특정 과거 시점이라 현재완료와 쓸 수 없어요 → 과거시제 <b>I met Sora two days ago.</b>")
# when (5)
b("when", "When ____ learning the guitar?", ["did you start", "have you started"], 0,
  "의문사 When은 특정 과거 시점을 묻기 때문에 과거시제 <b>did you start</b>를 써요.")
b("when", "When ____ to this town?", ["has she moved", "did she move"], 1,
  "의문사 When은 현재완료와 함께 쓸 수 없으므로 과거시제 <b>did she move</b>를 써요.")
b("when", "When ____ that picture?", ["did he take", "has he taken"], 0,
  "의문사 When은 특정 과거 시점을 묻므로 과거시제 <b>did he take</b>를 써요.")
b("when", "When ____ that bridge?", ["have they built", "did they build"], 1,
  "의문사 When은 현재완료와 쓸 수 없으므로 과거시제 <b>did they build</b>를 써요.")
b("when", "다음 중 어법상 옳은 문장은?",
  ["When have you bought that cap?", "When did you buy that cap?", "When did you bought that cap?"], 1,
  "의문사 When은 과거시제와 함께 쓰고 did 뒤에는 동사원형이 와요 → <b>When did you buy that cap?</b>")

save(sys.argv[1], "1-3", "중학영문법 클리어 2 · Chapter 1 Unit 3",
     "중학영문법클리어2.pdf (Google Drive) Chapter 1 Unit 3: 현재완료의 개념",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 문장에 <b>특정 과거 시점(yesterday, last ~, ~ ago, in 연도, When)</b>이 있는지 확인한 뒤, "
     "현재완료라면 <b>have/has 일치·과거분사(p.p.)·not/never 위치</b>를 점검하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 현재완료 = have/has + p.p. (과거 → 현재 연결) · 3인칭 단수 has · "
     "부정문 have/has + not(never) + p.p. (haven't/hasn't) · 의문문 Have/Has + 주어 + p.p. ~? (Yes, ~ have/has.) · "
     "yesterday / last ~ / ~ ago / in 연도 / When → 과거시제만 가능")
