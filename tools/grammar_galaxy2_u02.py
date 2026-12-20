# Galaxy Grammar 2 Unit 2 (Is there any cheese? — Some/Any, A lot of/Many/Much) → content/grammar/galaxy2-u02.json
# 책 문제 추출본(out.json)을 기준으로 작성. 실전 20 = A4 + B4 + C7 + D5
# A 는 그림 보고 T/F 쓰기라 그림 없이는 못 풀어서, 책 문장 그대로 두고 is/are·some/any 고르기로 바꿨다.
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "some": "some + 긍정문 (여러 개·셀 수 없는 것), 권할 때도 some",
    "any": "any + 부정문·질문",
    "thereis": "There is + 하나·셀 수 없는 것 / There are + 여러 개",
    "many": "many + 셀 수 있는 것(여러 개)",
    "much": "much + 셀 수 없는 것 (부정문·질문에서만)",
    "alotof": "a lot of (= lots of) + 둘 다 OK, 긍정문에서도",
    "short": "Is there ~? → there is/isn't · Are there ~? → there are/aren't",
}

steps = [
 {"tag": "1단계 · 소풍 도시락", "title": "some · any",
  "html": comic("🧺 핍과 모모가 소풍 도시락을 싸요", [
      ("🥪🍨", [(FOX, "There are <b class=\"v\">some</b> sandwiches!", "l"), (PANDA, "And there is <b class=\"v\">some</b> ice cream!", "r")]),
      ("🍪❓", [(PANDA_Q, "Oh no! There aren't <b class=\"r\">any</b> cookies.", "l"), (FOX_T, "Is there <b class=\"r\">any</b> milk?", "r")]),
    ]) + look("some 은 언제, any 는 언제 썼을까?",
      "\"있다!\"고 말할 때(긍정문)는 <b>some</b>. \"없다\"(부정문)나 \"있어?\"(질문)일 때는 <b>any</b> 를 썼어요.") + rule(
      "<b>some</b> + 긍정문: There are some sandwiches. · There is some ice cream.<br>"
      "<b>any</b> + 부정문·질문: There aren't any sandwiches. · Is there any ice cream?<br>"
      "권할 때는 some: Please have some tea.<br>some·any 뒤에는 여러 개(sandwiches)나 셀 수 없는 것(ice cream)"),
  "qs": [q("There are ____ apples in the bag.", ["some", "any"], 0, "\"있다\"(긍정문) → <b>some</b>."),
         q("There isn't ____ milk.", ["some", "any"], 1, "isn't(부정문) → <b>any</b>.")]},
 {"tag": "2단계 · 곰 아저씨 가게", "title": "There is / There are",
  "html": comic("🏪 곰 아저씨 가게에 장을 보러 갔어요", [
      ("🧀", [(FOX, "<b class=\"v\">Is there</b> any cheese?", "l"), (BEAR, "No, <b class=\"v\">there isn't</b>. Sorry!", "r")]),
      ("🍎🍎🍎", [(PANDA, "<b class=\"r\">Are there</b> any apples?", "l"), (BEAR, "Yes, <b class=\"r\">there are</b>!", "r")]),
    ]) + look("cheese 는 Is there, apples 는 Are there. 왜 다를까? 대답은 어떻게 했지?",
      "치즈는 <b>셀 수 없는 것</b>, 사과는 <b>여러 개</b>예요. Is there 로 물으면 there is / there isn't, "
      "Are there 로 물으면 there are / there aren't 로 대답해요.") + rule(
      "하나·셀 수 없는 것 → <b>There is</b> (There's) · There isn't · Is there ~?<br>"
      "여러 개 → <b>There are</b> · There aren't · Are there ~?<br>"
      "대답: Yes, there is. / No, there isn't. · Yes, there are. / No, there aren't."),
  "qs": [q("There ____ two dogs in the park.", ["is", "are"], 1, "two dogs(여러 마리) → There <b>are</b>."),
         q("Q: Is there any milk? A: No, there ____.", ["isn't", "aren't"], 0, "Is there 로 물었으니 No, there <b>isn't</b>.")]},
 {"tag": "3단계 · 생일 파티 준비", "title": "many · much",
  "html": comic("🎂 모모의 생일 파티를 준비해요", [
      ("🎈🎈🎈", [(FOX, "There are <b class=\"v\">many</b> balloons!", "l"), (PANDA, "Are there <b class=\"v\">many</b> cups?", "r")]),
      ("🧃", [(PANDA_T, "Oh, there isn't <b class=\"r\">much</b> juice.", "l"), (BEAR, "Don't worry! I have some juice.", "r")]),
    ]) + look("풍선·컵은 many, 주스는 much. 왜 다를까?",
      "풍선과 컵은 <b>하나, 둘 셀 수 있어요</b>. 주스는 <b>셀 수 없어요</b>. 그리고 much 는 \"없다\"(부정문)나 \"있어?\"(질문)에서만 썼어요.") + rule(
      "셀 수 있는 것(여러 개) → <b>many</b>: There are many balloons. · Are there many cups?<br>"
      "셀 수 없는 것 → <b>much</b>: There isn't much juice. · Is there much milk?<br>"
      "much 는 부정문·질문에서만! (There is much juice ❌)"),
  "qs": [q("There are ____ kids at the party.", ["many", "much"], 0, "kids(여러 명, 셀 수 있음) → <b>many</b>."),
         q("There isn't ____ cake.", ["many", "much"], 1, "cake(케이크 양)는 셀 수 없고 부정문 → <b>much</b>.")]},
 {"tag": "4단계 · 시장 구경", "title": "a lot of",
  "html": comic("🍅 곰 아저씨와 시장에 갔어요", [
      ("🍅🍅🍅🍅", [(FOX_Q, "Wow! There are <b class=\"v\">a lot of</b> tomatoes!", "l"), (BEAR, "Yes! And there's <b class=\"v\">a lot of</b> cheese, too.", "r")]),
      ("🥛", [(PANDA, "Is there <b class=\"r\">a lot of</b> milk?", "l"), (BEAR, "No, there isn't. Sorry!", "r")]),
    ]) + look("tomatoes(여러 개)에도, cheese(셀 수 없는 것)에도 a lot of. many·much 와 뭐가 다를까?",
      "a lot of 는 <b>둘 다</b> 쓸 수 있어요! \"있다\"(긍정문)에도, \"없다\"·\"있어?\"에도 다 써요. <b>lots of</b> 도 같은 뜻이에요.", PANDA_T) + rule(
      "<b>a lot of</b> (= lots of) + 여러 개·셀 수 없는 것 모두 OK<br>"
      "There are a lot of tomatoes. · There's a lot of cheese. · Is there a lot of milk?<br>"
      "긍정문에서 셀 수 없는 것이 많으면 much 대신 <b>a lot of</b>: There's a lot of cheese. (There's much cheese ❌)"),
  "qs": [q("There's ____ milk in the fridge.", ["much", "a lot of"], 1, "긍정문 + 셀 수 없는 milk → <b>a lot of</b>."),
         q("There are ____ birds in the tree.", ["a lot of", "much"], 0, "birds(여러 마리) → much ❌, <b>a lot of</b> ⭕")]},
]

DBOX = ["a woman at the door.", "many people in our family.", "much bread. We need to buy some.",
        "homework tonight. I can't watch TV.", "tall buildings?", "oil?"]
final = [
 # A 그림 보고 T/F → 책 문장 그대로 고르기로
 q("There ____ a blue chair in the room.", ["is", "are"], 0, "a blue chair(의자 하나) → There <b>is</b>.", "2-A1 is a chair", "thereis"),
 q("There aren't ____ trees on the street.", ["some", "any"], 1, "aren't(부정문) → <b>any</b>.", "2-A2 any trees", "any"),
 q("There are ____ fish in the tank.", ["some", "any"], 0, "\"있다\"(긍정문) → <b>some</b>. (fish 는 여러 마리여도 fish)", "2-A3 some fish", "some"),
 q("There ____ any plates on the shelves.", ["isn't", "aren't"], 1, "plates(접시 여러 개) + 부정 → There <b>aren't</b>.", "2-A4 aren't plates", "thereis"),
 # B 고르기 (some / any / a)
 q("____ students are talking.", ["Some", "Any", "A"], 0, "students(여러 명) + 긍정문 → <b>Some</b>. (A 는 하나일 때만)", "2-B1 some students", "some"),
 q("Please have ____ tea.", ["some", "any", "a"], 0, "권할 때는 <b>some</b>. tea 는 셀 수 없어서 a 는 안 돼요.", "2-B2 some tea", "some"),
 q("There isn't ____ meat.", ["some", "any", "a"], 1, "isn't(부정문) → <b>any</b>. meat 는 셀 수 없어서 a 는 안 돼요.", "2-B3 any meat", "any"),
 q("Are there ____ red crayons?", ["some", "any", "a"], 1, "질문 → <b>any</b>. crayons 는 여러 개라 a 는 안 돼요.", "2-B4 any crayons", "any"),
 # C 고르기
 q("There are ____ girls in my class.", ["many", "much"], 0, "girls(여러 명, 셀 수 있음) → <b>many</b>.", "2-C1 many girls", "many"),
 q("There's ____ money in the bank.", ["many", "a lot of"], 1, "money 는 셀 수 없어요 → many ❌, <b>a lot of</b> ⭕", "2-C2 a lot of money", "alotof"),
 q("There isn't ____ time.", ["many", "much"], 1, "time 은 셀 수 없고 부정문 → <b>much</b>.", "2-C3 much time", "much"),
 q("There aren't ____ supermarkets here.", ["many", "much"], 0, "supermarkets(여러 개, 셀 수 있음) → <b>many</b>.", "2-C4 many supermarkets", "many"),
 q("Is there ____ water in the glass?", ["many", "much"], 1, "water 는 셀 수 없고 질문 → <b>much</b>.", "2-C6 much water", "much"),
 q("Q: Is there much soup? A: Yes, there ____.", ["is", "are"], 0, "Is there 로 물었으니 Yes, there <b>is</b>.", "2-C7 there is", "short"),
 q("Q: Are there a lot of mistakes? A: No, there ____.", ["isn't", "aren't"], 1, "Are there 로 물었으니 No, there <b>aren't</b>.", "2-C8 there aren't", "short"),
 # D 짝 맞추기
 q("There's ____", [DBOX[0], DBOX[1], DBOX[4]], 0, "There's(There is) + 하나 → <b>a woman at the door.</b>", "2-D1 a woman", "thereis"),
 q("There isn't ____", [DBOX[1], DBOX[2], DBOX[4]], 1, "There isn't + 셀 수 없는 bread → <b>much bread.</b>", "2-D3 much bread", "much"),
 q("I have lots of ____", [DBOX[0], DBOX[3], DBOX[2]], 1, "lots of 는 셀 수 없는 homework 에도 OK → <b>homework tonight.</b>", "2-D4 lots of homework", "alotof"),
 q("Is there a lot of ____", [DBOX[4], DBOX[1], DBOX[5]], 2, "Is there + 셀 수 없는 것 → a lot of <b>oil?</b> (buildings 는 Are there)", "2-D5 a lot of oil", "alotof"),
 q("Are there many ____", [DBOX[5], DBOX[4], DBOX[0]], 1, "Are there many + 여러 개 → <b>tall buildings?</b>", "2-D6 many buildings", "many"),
]

B = Bank(2)
b = B.add
# some
b("some", "There are ____ cookies on the plate.", ["some", "any"], 0, "\"있다\"(긍정문) → <b>some</b>.")
b("some", "There is ____ juice in the cup.", ["some", "any"], 0, "\"있다\"(긍정문) → <b>some</b>.")
b("some", "We need ____ eggs.", ["any", "some"], 1, "긍정문 → <b>some</b> eggs.")
b("some", "Please have ____ cake.", ["some", "any"], 0, "권할 때는 <b>some</b>.")
b("some", "____ birds are singing.", ["Some", "Any"], 0, "birds(여러 마리) + 긍정문 → <b>Some</b>.")
b("some", "There is ____ bread on the table.", ["a", "some"], 1, "bread 는 셀 수 없어서 a ❌ → <b>some</b> bread.")
b("some", "I have ____ milk in my bag.", ["some", "any"], 0, "\"있다\"(긍정문) → <b>some</b>.")
# any
b("any", "There aren't ____ apples in the box.", ["some", "any"], 1, "aren't(부정문) → <b>any</b>.")
b("any", "There isn't ____ water in the bottle.", ["any", "some"], 0, "isn't(부정문) → <b>any</b>.")
b("any", "Is there ____ milk?", ["any", "a"], 0, "질문 + 셀 수 없는 milk → <b>any</b>. (a milk ❌)")
b("any", "Are there ____ dogs in the park?", ["a", "any"], 1, "질문 + 여러 마리 dogs → <b>any</b>. (a dogs ❌)")
b("any", "I don't have ____ money.", ["some", "any"], 1, "don't(부정문) → <b>any</b>.")
b("any", "There aren't ____ chairs in the room.", ["any", "some"], 0, "aren't(부정문) → <b>any</b>.")
b("any", "Is there ____ rice?", ["a", "any"], 1, "질문 + 셀 수 없는 rice → <b>any</b>. (a rice ❌)")
# There is / There are
b("thereis", "There ____ a cat on the sofa.", ["is", "are"], 0, "a cat(한 마리) → There <b>is</b>.")
b("thereis", "There ____ three pencils in my bag.", ["is", "are"], 1, "three pencils(여러 개) → There <b>are</b>.")
b("thereis", "There ____ some milk in the glass.", ["is", "are"], 0, "milk 는 셀 수 없어요 → There <b>is</b>.")
b("thereis", "There ____ any cookies in the jar.", ["isn't", "aren't"], 1, "cookies(여러 개) + 부정 → There <b>aren't</b>.")
b("thereis", "____ there any cheese?", ["Is", "Are"], 0, "cheese 는 셀 수 없어요 → <b>Is</b> there ~?")
b("thereis", "____ there any birds in the tree?", ["Is", "Are"], 1, "birds(여러 마리) → <b>Are</b> there ~?")
# many
b("many", "There are ____ toys in my room.", ["many", "much"], 0, "toys(여러 개, 셀 수 있음) → <b>many</b>.")
b("many", "There aren't ____ cars on the street.", ["much", "many"], 1, "cars(여러 대, 셀 수 있음) → <b>many</b>.")
b("many", "Are there ____ kids in the park?", ["many", "much"], 0, "kids(여러 명, 셀 수 있음) → <b>many</b>.")
b("many", "We don't have ____ eggs.", ["much", "many"], 1, "eggs(달걀들, 셀 수 있음) → <b>many</b>.")
b("many", "There are many ____ in the zoo.", ["animal", "animals"], 1, "many 뒤에는 여러 개 → <b>animals</b>.")
b("many", "There aren't ____ books on the shelf.", ["many", "much"], 0, "books(여러 권, 셀 수 있음) → <b>many</b>.")
# much
b("much", "There isn't ____ milk in the fridge.", ["many", "much"], 1, "milk 는 셀 수 없고 부정문 → <b>much</b>.")
b("much", "Is there ____ juice in the bottle?", ["much", "many"], 0, "juice 는 셀 수 없고 질문 → <b>much</b>.")
b("much", "I don't have ____ time.", ["many", "much"], 1, "time 은 셀 수 없고 부정문 → <b>much</b>.")
b("much", "There isn't ____ snow today.", ["much", "many"], 0, "snow(눈)는 셀 수 없고 부정문 → <b>much</b>.")
b("much", "Is there ____ soup in the pot?", ["many", "much"], 1, "soup 는 셀 수 없고 질문 → <b>much</b>.")
b("much", "There isn't much ____ in the cup.", ["water", "waters"], 0, "water 는 셀 수 없어서 -s 를 붙이지 않아요 → much <b>water</b>.")
# a lot of / lots of
b("alotof", "There is ____ cheese on the pizza.", ["much", "a lot of"], 1, "긍정문에는 much 를 안 써요 → <b>a lot of</b> cheese.")
b("alotof", "There are ____ flowers in the garden.", ["a lot of", "much"], 0, "flowers(여러 송이) → much ❌, <b>a lot of</b> ⭕")
b("alotof", "I have ____ homework today.", ["a lot of", "many"], 0, "homework 는 셀 수 없어요 → many ❌, <b>a lot of</b> ⭕")
b("alotof", "There's ____ water in the pool.", ["many", "a lot of"], 1, "water 는 셀 수 없어요 → many ❌, <b>a lot of</b> ⭕")
b("alotof", "She has ____ books.", ["lots of", "much"], 0, "books(여러 권) → much ❌, <b>lots of</b> ⭕")
b("alotof", "We have ____ snow this winter.", ["many", "a lot of"], 1, "snow 는 셀 수 없어요 → many ❌, <b>a lot of</b> ⭕")
# 짧은 대답
b("short", "Q: Is there any milk? A: Yes, there ____.", ["is", "are"], 0, "Is there 로 물었으니 Yes, there <b>is</b>.")
b("short", "Q: Are there any apples? A: No, there ____.", ["isn't", "aren't"], 1, "Are there 로 물었으니 No, there <b>aren't</b>.")
b("short", "Q: Are there many kids? A: Yes, there ____.", ["is", "are"], 1, "Are there 로 물었으니 Yes, there <b>are</b>.")
b("short", "Q: Is there much juice? A: No, there ____.", ["isn't", "aren't"], 0, "Is there 로 물었으니 No, there <b>isn't</b>.")
b("short", "Q: Is there a dog in the house? A: Yes, there ____.", ["is", "are"], 0, "Is there 로 물었으니 Yes, there <b>is</b>.")
b("short", "Q: Are there any eggs? A: ____, there aren't.", ["Yes", "No"], 1, "there aren't(없어요) → <b>No</b>, there aren't.")

save(sys.argv[1], 2, "Galaxy Grammar 2 · Unit 2",
     "grammer galaxy2.pdf (Google Drive) Unit 2: Is there any cheese?",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"있다? 없다·있어? 하나? 여러 개? 셀 수 없는 것?\"</b> 중 무엇인지 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 긍정문 some, 부정문·질문 any (권할 때 some) · 하나·셀 수 없는 것 There is, 여러 개 There are · "
     "여러 개 many, 셀 수 없는 것 much(부정문·질문만) · a lot of 는 둘 다, 긍정문에도 OK · "
     "Is there ~? → there is/isn't, Are there ~? → there are/aren't")
