# Galaxy Grammar 2 Unit 5 (Simple Present) → content/grammar/galaxy2-u05.json
# 책 문제 추출본과 원본 이미지 대조. 실전 20 = A5 + B4 + C5 + D6
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "base": "I·you·we·they 뒤에는 동사원형",
    "thirds": "he·she·it 뒤의 일반동사에는 -s",
    "dont": "I·you·we·they 부정문은 don't + 동사원형",
    "doesnt": "he·she·it 부정문은 doesn't + 동사원형",
    "doq": "Do + I·you·we·they + 동사원형?",
    "doesq": "Does + he·she·it + 동사원형?",
    "es": "-s·-ch·-sh·-z·-x로 끝나면 -es",
    "y": "자음 + y는 y를 i로 바꾸고 -es, 모음 + y는 -s",
    "irregular": "do→does, go→goes, have→has",
}

steps = [
 {"tag": "1단계 · 등교하는 아침", "title": "누가 매일 할까?",
  "html": comic("🏫 핍과 모모가 학교에 가요", [
      ("🎒", [(FOX, "I <b class=\"v\">walk</b> to school every day.", "l"), (PANDA, "We <b class=\"v\">walk</b> together!", "r")]),
      ("🚌", [(BEAR, "Momo <b class=\"r\">takes</b> the bus on rainy days.", "l"), (PANDA_Q, "Yes, she <b class=\"r\">takes</b> it then.", "r")]),
    ]) + look("I와 We 뒤에는 walk, Momo와 she 뒤에는 takes. 무엇이 달라졌을까?",
      "<b>한 명</b>을 가리키는 he, she, it 뒤에서는 동사 끝에 <b>-s</b>가 붙어요.") + rule(
      "<b>I / You / We / They + 동사원형</b>: We walk.<br><b>He / She / It + 동사-s</b>: She walks.<br>현재시제는 사실, 습관, 반복하는 일을 말해요."),
  "qs": [q("They ____ soccer after school.", ["play", "plays"], 0, "They 뒤에는 동사원형 <b>play</b>."),
         q("My brother ____ milk every morning.", ["drink", "drinks"], 1, "My brother는 he 한 명 → <b>drinks</b>.")]},
 {"tag": "2단계 · 간식 고르기", "title": "하지 않아요",
  "html": comic("🍎 간식 시간이에요", [
      ("🍪", [(FOX, "We <b class=\"v\">don't eat</b> cookies every day.", "l"), (PANDA, "We eat fruit!", "r")]),
      ("🥕", [(BEAR, "Pip <b class=\"r\">doesn't like</b> carrots.", "l"), (FOX_Q, "But I like apples!", "r")]),
    ]) + look("don't eat과 doesn't like에서 eat, like에 -s가 붙지 않은 까닭은?",
      "don't와 doesn't가 앞에서 주어를 알려 주기 때문에 뒤의 동사는 늘 <b>원래 모습</b>을 써요.", PANDA_T) + rule(
      "<b>I / You / We / They don't + 동사원형</b><br><b>He / She / It doesn't + 동사원형</b><br>doesn't 뒤에는 likes가 아니라 <b>like</b>!"),
  "qs": [q("I ____ watch TV in the morning.", ["don't", "doesn't"], 0, "I 부정문 → <b>don't</b> watch."),
         q("She doesn't ____ computer games.", ["play", "plays"], 0, "doesn't 뒤에는 동사원형 <b>play</b>.")]},
 {"tag": "3단계 · 교실 질문", "title": "Do? Does?",
  "html": comic("🧑‍🏫 곰 아저씨가 물어봐요", [
      ("📚", [(BEAR, "<b class=\"v\">Do</b> you read every day?", "l"), (FOX, "Yes, I <b class=\"v\">do</b>.", "r")]),
      ("🎨", [(BEAR, "<b class=\"r\">Does</b> Momo draw well?", "l"), (PANDA, "Yes, she <b class=\"r\">does</b>!", "r")]),
    ]) + look("you에는 Do, Momo에는 Does를 썼어요. 짧게 대답할 때는 어떤 말을 썼을까?",
      "Do로 물으면 do / don't, Does로 물으면 does / doesn't로 짧게 대답해요.") + rule(
      "<b>Do + I / you / we / they + 동사원형?</b><br><b>Does + he / she / it + 동사원형?</b><br>Does she <b>draw</b>? (draws ❌) → Yes, she <b>does</b>."),
  "qs": [q("____ they live here?", ["Do", "Does"], 0, "they 질문 → <b>Do</b> they live?"),
         q("Does he ____ a bus?", ["drive", "drives"], 0, "Does 뒤에는 동사원형 <b>drive</b>.")]},
 {"tag": "4단계 · 동사 변신소", "title": "-s · -es · -ies",
  "html": comic("🛠️ 곰 아저씨의 동사 변신소", [
      ("📺", [(BEAR, "watch becomes <b class=\"v\">watches</b>.", "l"), (FOX, "Add <b class=\"v\">-es</b>!", "r")]),
      ("📖", [(BEAR, "study becomes <b class=\"r\">studies</b>.", "l"), (PANDA_Q, "But play becomes <b class=\"r\">plays</b>!", "r")]),
      ("✨", [(BEAR, "And have becomes <b class=\"v\">has</b>.", "l")]),
    ]) + look("watches, studies, plays, has는 각각 어떻게 변했을까?",
      "끝 글자에 따라 -s, -es, -ies를 골라요. have처럼 특별히 변하는 말도 있어요.", FOX_T) + rule(
      "대부분 <b>-s</b>: make→makes<br><b>-s, -ch, -sh, -z, -x</b>로 끝나면 -es: wash→washes<br>"
      "<b>자음 + y</b>: y→i + es: carry→carries · <b>모음 + y</b>: play→plays<br>특별한 말: do→<b>does</b>, go→<b>goes</b>, have→<b>has</b>"),
  "qs": [q("She ____ TV after dinner.", ["watchs", "watches"], 1, "watch는 -ch로 끝나서 <b>watches</b>."),
         q("Tom ____ English every day.", ["studys", "studies"], 1, "study는 자음 + y → <b>studies</b>.")]},
]

final = [
 # A 알맞은 말 고르기
 q("I ____ to school every day.", ["walks", "walk"], 1, "I 뒤에는 동사원형 <b>walk</b>.", "5-A1 walk", "base"),
 q("They ____ TV on Monday evenings.", ["don't watch", "doesn't watch"], 0, "They 부정문 → <b>don't watch</b>.", "5-A4 don't watch", "dont"),
 q("Tina ____ computer games.", ["don't play", "doesn't play"], 1, "Tina는 she 한 명 → <b>doesn't play</b>.", "5-A5 doesn't play", "doesnt"),
 q("Q: ____ she live here? A: Yes, she ____.", ["Is; is", "Does; does", "Is; does", "Does; is"], 1, "she의 일반동사 질문과 대답 → <b>Does; does</b>.", "5-A6 Does does", "doesq"),
 q("Q: Does he ____ a bus? A: No, he ____.", ["drive; isn't", "drive; doesn't", "drives; isn't", "drives; doesn't"], 1, "Does 뒤에는 drive, 짧은 부정 대답은 <b>drive; doesn't</b>.", "5-A7 drive doesn't", "doesq"),
 # B 질문과 그림 답 고르기
 q("Q: ____ she teach math?", ["Do", "Does"], 1, "she 한 명의 일반동사 질문 → <b>Does</b> she teach?", "5-B1 teach math", "doesq"),
 q("Q: Does he ____ to work every day?", ["drive", "drives"], 0, "Does 뒤에는 동사원형 → Does he <b>drive</b>?", "5-B2 drive to work", "doesq"),
 q("Q: Does ____ vegetables?", ["he like", "like he"], 0, "Does + 주어 + 동사원형 → Does <b>he like</b>?", "5-B3 like vegetables", "doesq"),
 q("Q: Do they ____ going to the beach?", ["enjoys", "enjoy"], 1, "Do 뒤에는 동사원형 → Do they <b>enjoy</b>?", "5-B4 enjoy beach", "doq"),
 # C 3인칭 단수형 쓰기
 q("wash → ____", ["washs", "washes"], 1, "-sh로 끝나면 -es → <b>washes</b>.", "5-C2 washes", "es"),
 q("marry → ____", ["marrys", "marries"], 1, "자음 + y는 y를 i로 바꾸고 -es → <b>marries</b>.", "5-C3 marries", "y"),
 q("have → ____", ["haves", "has"], 1, "have의 3인칭 단수형은 <b>has</b>.", "5-C5 has", "irregular"),
 q("shout → ____", ["shouts", "shoutes"], 0, "대부분의 동사처럼 -s → <b>shouts</b>.", "5-C8 shouts", "thirds"),
 q("play → ____", ["plaies", "plays"], 1, "모음 + y는 그대로 -s → <b>plays</b>.", "5-C10 plays", "y"),
 # D 낱말 상자의 동사를 현재시제로 쓰기
 q("My sister ____ my hair every morning.", ["brush", "brushes", "brushs"], 1, "My sister는 she, brush는 -sh로 끝나요 → <b>brushes</b>.", "5-D1 brushes", "es"),
 q("James ____ to a different school now.", ["go", "gos", "goes"], 2, "go의 3인칭 단수형은 <b>goes</b>.", "5-D2 goes", "irregular"),
 q("He ____ short black hair.", ["have", "haves", "has"], 2, "have의 3인칭 단수형은 <b>has</b>.", "5-D3 has", "irregular"),
 q("Mom worries a lot. She never ____.", ["relax", "relaxs", "relaxes"], 2, "relax는 -x로 끝나서 -es → <b>relaxes</b>.", "5-D4 relaxes", "es"),
 q("Helen is a cook. She ____ at a restaurant.", ["work", "works", "workes"], 1, "She 뒤의 일반동사에는 -s → <b>works</b>.", "5-D5 works", "thirds"),
 q("I wash the dishes. Then Eric ____ them.", ["dry", "drys", "dries"], 2, "dry는 자음 + y → <b>dries</b>.", "5-D6 dries", "y"),
]

B = Bank(5)
b = B.add
# I / you / we / they + 동사원형
b("base", "We ____ lunch at school.", ["eat", "eats"], 0, "We 뒤에는 동사원형 <b>eat</b>.")
b("base", "I ____ books after dinner.", ["read", "reads"], 0, "I 뒤에는 동사원형 <b>read</b>.")
b("base", "You ____ very fast.", ["runs", "run"], 1, "You 뒤에는 동사원형 <b>run</b>.")
b("base", "They ____ home at 4:00.", ["go", "goes"], 0, "They 뒤에는 동사원형 <b>go</b>.")
b("base", "Pip and Momo ____ together.", ["studies", "study"], 1, "두 명은 they와 같아요 → <b>study</b>.")
# he / she / it + -s
b("thirds", "She ____ a book every night.", ["read", "reads"], 1, "She 뒤의 일반동사에는 -s → <b>reads</b>.")
b("thirds", "Tom ____ soccer after school.", ["play", "plays"], 1, "Tom은 he 한 명 → <b>plays</b>.")
b("thirds", "The bear ____ at the store.", ["works", "work"], 0, "The bear는 he 한 명 → <b>works</b>.")
b("thirds", "My dog ____ on the sofa.", ["sleep", "sleeps"], 1, "My dog는 it 하나 → <b>sleeps</b>.")
b("thirds", "Mom ____ breakfast every day.", ["makes", "make"], 0, "Mom은 she 한 명 → <b>makes</b>.")
# don't + 동사원형
b("dont", "I ____ drink coffee.", ["don't", "doesn't"], 0, "I 부정문 → <b>don't</b> drink.")
b("dont", "We ____ walk to school on rainy days.", ["doesn't", "don't"], 1, "We 부정문 → <b>don't</b> walk.")
b("dont", "They ____ eat meat.", ["don't", "doesn't"], 0, "They 부정문 → <b>don't</b> eat.")
b("dont", "You ____ need a coat today.", ["doesn't", "don't"], 1, "You 부정문 → <b>don't</b> need.")
# doesn't + 동사원형
b("doesnt", "He ____ like milk.", ["don't", "doesn't"], 1, "He 부정문 → <b>doesn't</b> like.")
b("doesnt", "Mina doesn't ____ TV in the morning.", ["watch", "watches"], 0, "doesn't 뒤에는 동사원형 <b>watch</b>.")
b("doesnt", "My cat ____ sleep outside.", ["doesn't", "don't"], 0, "My cat은 it 하나 → <b>doesn't</b> sleep.")
b("doesnt", "Dad doesn't ____ computer games.", ["plays", "play"], 1, "doesn't 뒤에는 동사원형 <b>play</b>.")
b("doesnt", "She ____ live near school.", ["doesn't", "don't"], 0, "She 부정문 → <b>doesn't</b> live.")
# Do 질문
b("doq", "____ you play the piano?", ["Do", "Does"], 0, "you 질문 → <b>Do</b> you play?")
b("doq", "____ they eat lunch here?", ["Does", "Do"], 1, "they 질문 → <b>Do</b> they eat?")
b("doq", "Q: Do we have math today? A: Yes, we ____.", ["do", "does"], 0, "Do로 물었으니 <b>do</b>로 대답해요.")
b("doq", "Q: Do you like carrots? A: No, I ____.", ["doesn't", "don't"], 1, "Do로 물은 부정 대답 → <b>don't</b>.")
# Does 질문
b("doesq", "____ she teach English?", ["Do", "Does"], 1, "she 질문 → <b>Does</b> she teach?")
b("doesq", "Does Ben ____ here?", ["lives", "live"], 1, "Does 뒤에는 동사원형 <b>live</b>.")
b("doesq", "Q: Does he walk to school? A: Yes, he ____.", ["does", "do"], 0, "Does로 물었으니 <b>does</b>로 대답해요.")
b("doesq", "Q: Does your dog swim? A: No, it ____.", ["don't", "doesn't"], 1, "Does로 물은 부정 대답 → <b>doesn't</b>.")
b("doesq", "Does Mom ____ dinner every day?", ["cooks", "cook"], 1, "Does 뒤에는 동사원형 <b>cook</b>.")
# -es
b("es", "He ____ TV after dinner.", ["watchs", "watches"], 1, "watch는 -ch로 끝나서 <b>watches</b>.")
b("es", "She ____ her hands before lunch.", ["washes", "washs"], 0, "wash는 -sh로 끝나서 <b>washes</b>.")
b("es", "Dad ____ my bike.", ["fixs", "fixes"], 1, "fix는 -x로 끝나서 <b>fixes</b>.")
b("es", "The bus ____ our school.", ["passes", "passs"], 0, "pass는 -s로 끝나서 <b>passes</b>.")
b("es", "Mr. Kim ____ math.", ["teachs", "teaches"], 1, "teach는 -ch로 끝나서 <b>teaches</b>.")
b("es", "Mom ____ the box.", ["pushes", "pushs"], 0, "push는 -sh로 끝나서 <b>pushes</b>.")
# 자음 + y / 모음 + y
b("y", "My sister ____ a big bag.", ["carrys", "carries"], 1, "carry는 자음 + y → <b>carries</b>.")
b("y", "Jina ____ English every day.", ["studies", "studys"], 0, "study는 자음 + y → <b>studies</b>.")
b("y", "He ____ to open the door.", ["trys", "tries"], 1, "try는 자음 + y → <b>tries</b>.")
b("y", "Sam ____ baseball on Sundays.", ["plays", "plaies"], 0, "play는 모음 + y라서 -s만 붙여 <b>plays</b>.")
b("y", "She ____ the music.", ["enjoies", "enjoys"], 1, "enjoy는 모음 + y라서 <b>enjoys</b>.")
# 불규칙
b("irregular", "He ____ two brothers.", ["haves", "has"], 1, "have의 3인칭 단수형은 <b>has</b>.")
b("irregular", "Mina ____ to bed at 9:00.", ["goes", "gos"], 0, "go의 3인칭 단수형은 <b>goes</b>.")
b("irregular", "Dad ____ the dishes after dinner.", ["dos", "does"], 1, "do의 3인칭 단수형은 <b>does</b>.")
b("irregular", "My dog ____ a long tail.", ["has", "haves"], 0, "have의 3인칭 단수형은 <b>has</b>.")
b("irregular", "She ____ home after school.", ["gos", "goes"], 1, "go의 3인칭 단수형은 <b>goes</b>.")

save(sys.argv[1], 5, "Galaxy Grammar 2 · Unit 5",
     "grammer galaxy2.pdf (Google Drive) Unit 5: Simple Present",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 주어가 <b>\"I·you·we·they인지, he·she·it인지\"</b> 살펴보세요. 부정문과 질문에서는 don't·doesn't·Do·Does 뒤의 동사원형도 꼭 확인해요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · I·you·we·they + 동사원형 / he·she·it + 동사-s · don't/doesn't + 동사원형 · "
     "Do/Does + 주어 + 동사원형? · 끝이 -s·-ch·-sh·-z·-x면 -es · 자음+y는 -ies · do→does, go→goes, have→has")
