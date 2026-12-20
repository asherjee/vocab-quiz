# 중학영문법 클리어 2 Chapter 7 Unit 2 (부정대명사 II (each, every, both, all, some, any)) → content/grammar/clear2-c07u2.json
# 실전 20 = K3 + A4 + B4 + C4 + M5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, PANDA_T

CONCEPTS = {
    "each": "each (+ 단수명사 / of + 복수명사) = 각각의 → 단수 취급",
    "every": "every + 단수명사 = 모든 → 항상 단수 취급",
    "both": "both = 둘 다 → 항상 복수 취급",
    "allpl": "all (of) + 복수명사 = 모든 → 복수 취급",
    "allsg": "all (of) + 단수(셀 수 없는)명사 = 모든 → 단수 취급",
    "ofpron": "both of / all of + 대명사 (of 생략 불가)",
    "some": "some = 긍정문·권유 의문문 (약간의)",
    "any": "any = 부정문·일반 의문문 (약간의)",
}

steps = [
 {"tag": "1단계 · 수학여행 준비", "title": "each · every (항상 단수 취급)",
  "html": comic("🎒 동아리 수학여행을 준비해요", [
      ("🧴", [(BEAR, "<b class=\"v\">Each</b> student gets a bottle of water.", "l"),
              (FOX, "Great! <b class=\"v\">Each of</b> the bags <b class=\"r\">has</b> a name tag, too.", "r")]),
      ("📋", [(BEAR, "<b class=\"v\">Every</b> student <b class=\"r\">has</b> to arrive by 8:00.", "l"),
              (PANDA_Q, "Wait—<b class=\"v\">each of</b> the bags <b class=\"r\">has</b>? Not have?", "r")]),
    ]) + look("each of the bags 뒤에 복수명사 bags가 왔는데도 왜 단수동사 has를 썼을까?",
      "<b>each</b>(각각의)와 <b>every</b>(모든)는 하나하나를 따로 가리키므로 <b>항상 단수 취급</b>해요. 「each of + 복수명사」도 주어가 each여서 단수동사를 씁니다.") + rule(
      "<b>each</b>(각각의) + 단수명사 + <b>단수동사</b>: Each person <b>was</b> given a bottle of water.<br>"
      "<b>each of</b> + the/소유격 + 복수명사 + <b>단수동사</b>: Each of the students <b>has</b> a different goal.<br>"
      "<b>every</b>(모든) + 단수명사 + <b>단수동사</b>: Every employee <b>has</b> to attend the meeting."),
  "qs": [q("Each of the players ____ a different number.", ["has", "have"], 0, "「each of + 복수명사」는 단수 취급 → <b>has</b>."),
         q("Every ____ in our class likes music.", ["student", "students"], 0, "every 뒤에는 항상 단수명사 → <b>student</b>.")]},
 {"tag": "2단계 · 축제 부스 준비", "title": "both · all (수 일치와 of + 대명사)",
  "html": comic("🏫 방과 후 축제 부스를 꾸며요", [
      ("🪟", [(FOX, "<b class=\"v\">Both</b> windows <b class=\"r\">are</b> open, and <b class=\"v\">all</b> the chairs <b class=\"r\">are</b> ready.", "l"),
              (PANDA, "Nice! <b class=\"v\">All of</b> the juice <b class=\"r\">is</b> in the cooler.", "r")]),
      ("📸", [(BEAR, "Great job! <b class=\"v\">Both of</b> you <b class=\"r\">are</b> so helpful.", "l"),
              (FOX_Q, "Wait—why is it \"all of the juice <b class=\"r\">is</b>\"?", "r")]),
    ]) + look("all 뒤에 are가 올 때와 is가 올 때는 어떻게 다를까? 또 Both of you에서 of를 뺄 수 있을까?",
      "<b>all</b>은 뒤에 오는 명사에 따라 달라져요. <b>복수명사</b>(chairs)면 복수 취급(are), <b>단수·셀 수 없는 명사</b>(juice)면 단수 취급(is). 또 대명사(us, you, them) 앞에서는 <b>of를 생략할 수 없어요</b>.") + rule(
      "<b>both</b>(둘 다) → <b>항상 복수 취급</b>: Both windows <b>are</b> broken. / Both (of) my parents <b>are</b> teachers.<br>"
      "<b>all (of) + 복수명사</b> → <b>복수 취급</b>: All (of) my friends <b>have</b> smartphones.<br>"
      "<b>all (of) + 단수명사</b> → <b>단수 취급</b>: All (of) the money <b>was</b> stolen last night.<br>"
      "<b>both of / all of + 대명사</b> → <b>of 생략 불가</b>: All <b>of</b> us were surprised. (All us ❌)"),
  "qs": [q("All the money in the box ____ gone.", ["was", "were"], 0, "money는 셀 수 없는 단수명사 → 단수동사 <b>was</b>."),
         q("____ were excited about the school trip.", ["All us", "All of us"], 1, "대명사 us 앞에서는 of 생략 불가 → <b>All of us</b>.")]},
 {"tag": "3단계 · 중간고사 스터디", "title": "비교 Point: every vs. all",
  "html": comic("📚 시험 전 스터디 모임을 해요", [
      ("👔", [(PANDA, "<b class=\"v\">Every</b> student <b class=\"r\">wears</b> a uniform on exam day.", "l"),
              (FOX, "Right. <b class=\"v\">All</b> the students <b class=\"r\">wear</b> uniforms then.", "r")]),
      ("📝", [(PANDA_T, "They have a similar meaning, so why is one <b class=\"r\">wears</b> and the other <b class=\"r\">wear</b>?", "l"),
              (BEAR, "<b class=\"v\">Every</b> always takes a singular noun, while <b class=\"v\">all</b> takes a plural or uncountable noun.", "r")]),
    ]) + look("every와 all은 둘 다 '모든'이라는 뜻인데, 뒤에 오는 명사와 동사 형태가 어떻게 다를까?",
      "<b>every</b> 뒤에는 반드시 <b>단수명사 + 단수동사</b>가 와요. <b>all</b> 뒤에는 <b>복수명사 + 복수동사</b>(또는 단수명사 + 단수동사)가 오며, all the students처럼 the를 함께 쓸 수 있어요.") + rule(
      "<b>every</b> + 단수명사 + <b>단수동사</b>: Every student <b>wears</b> a school uniform.<br>"
      "<b>all</b> (the) + 복수명사 + <b>복수동사</b>: All the students <b>wear</b> school uniforms.<br>"
      "※ every 뒤에는 복수명사나 the를 바로 쓰지 않아요 (every students ❌, every the student ❌)."),
  "qs": [q("Every club member ____ a notebook.", ["bring", "brings"], 1, "every + 단수명사는 단수 취급 → <b>brings</b>."),
         q("All the books on the desk ____ mine.", ["is", "are"], 1, "all + 복수명사(books)는 복수 취급 → <b>are</b>.")]},
 {"tag": "4단계 · 동아리 간식 시간", "title": "some · any",
  "html": comic("🍪 동아리 활동 후 곰 아저씨 가게에 들러요", [
      ("🥨", [(FOX, "I bought <b class=\"v\">some</b> snacks, but I don't have <b class=\"r\">any</b> drinks.", "l"),
              (PANDA, "Do you have <b class=\"r\">any</b> cold drinks?", "r")]),
      ("🧋", [(BEAR, "Sure! Would you like <b class=\"v\">some</b> iced tea, too?", "l"),
              (PANDA_Q, "That's a question, so why <b class=\"v\">some</b> instead of <b class=\"r\">any</b>?", "r")]),
      ("😊", [(BEAR, "Use <b class=\"v\">some</b> when you offer something politely! Would you like <b class=\"v\">some</b>?", "l"),
              (FOX, "Yes, I'd like <b class=\"v\">some</b>!", "r")]),
    ]) + look("똑같은 의문문인데 \"Do you have any...?\"에는 any를, \"Would you like some...?\"에는 some을 쓴 이유는 무엇일까?",
      "단순히 있는지 묻는 <b>일반 의문문</b>에는 <b>any</b>를 쓰지만, 상대에게 <b>권유·제안</b>하는 의문문(Would you like ~?)에는 <b>some</b>을 써요.") + rule(
      "<b>some</b>(약간의) → <b>긍정문 · 권유 의문문</b>: I bought <b>some</b> bread. / Would you like <b>some</b> ice cream?<br>"
      "<b>any</b>(약간의) → <b>부정문 · 일반 의문문</b>: I don't have <b>any</b> money. / Do you have <b>any</b> questions?<br>"
      "※ 명사 없이 단독 대명사로도 써요: Yes, I'd like <b>some</b>. / No, I don't have <b>any</b>."),
  "qs": [q("I don't have ____ homework today.", ["some", "any"], 1, "부정문(don't have) → <b>any</b>."),
         q("Would you like ____ orange juice?", ["some", "any"], 0, "권유하는 의문문(Would you like ~?) → <b>some</b>.")]},
]

final = [
 # K 개념 우선 확인 (섹션 0)
 q("(모든 사람) ____", ["some people", "every person"], 1, "‘모든 사람’은 단수 취급하는 every 뒤에 단수명사를 써서 <b>every person</b>.", "7-2-K1 every person", "every"),
 q("(내 남동생들 둘 다) ____", ["all my brothers", "both my brothers"], 1, "‘둘 다’를 뜻할 때는 all이 아니라 <b>both my brothers</b>.", "7-2-K2 both brothers", "both"),
 q("(우리 모두) ____", ["all us", "all of us"], 1, "all 뒤에 대명사(us)가 올 때는 of를 생략할 수 없으므로 <b>all of us</b>.", "7-2-K3 all of us", "ofpron"),
 # A 괄호 안에서 알맞은 것 고르기
 q("Please read each ____ carefully.", ["sentence", "sentences"], 0, "each 뒤에는 단수명사가 오므로 <b>sentence</b>.", "7-2-A1 sentence", "each"),
 q("I'd like to have ____ chocolate.", ["any", "some"], 1, "긍정문에서 ‘약간의’를 뜻할 때는 <b>some</b>.", "7-2-A2 some", "some"),
 q("All the people in this town ____ shocked by the accident.", ["was", "were"], 1, "all 뒤에 복수명사(people)가 왔으므로 복수동사 <b>were</b>.", "7-2-A3 were", "allpl"),
 q("I have a cat and a dog. ____ of them are cute.", ["Both", "Each"], 0, "둘(cat and dog)을 가리키고 복수동사(are)가 왔으므로 <b>Both</b>.", "7-2-A4 Both", "both"),
 # B 보기에서 골라 쓰기
 q("____ the windows are open.", ["All", "Each", "Some", "Any"], 0, "「all + the + 복수명사」로 복수동사(are)와 어울리는 <b>All</b>.", "7-2-B1 All", "allpl"),
 q("____ person has a different opinion.", ["Each", "All", "Both"], 0, "단수명사(person)와 단수동사(has) 앞에 와서 ‘각각의’를 뜻하는 <b>Each</b>.", "7-2-B2 Each", "each"),
 q("I don't have ____ plans for this weekend.", ["some", "any", "each"], 1, "부정문(don't have)에서 ‘약간의, 어떤’을 뜻할 때는 <b>any</b>.", "7-2-B3 any", "any"),
 q("I bought ____ new clothes for the trip.", ["some", "any", "each"], 0, "긍정문에서 복수명사(clothes) 앞에 ‘약간의’를 뜻할 때는 <b>some</b>.", "7-2-B4 some", "some"),
 # C 우리말과 일치하도록 문장 완성하기
 q("(우리 둘 다 라면을 좋아한다.) ____",
   ["Both of us like instant noodles.", "Both us like instant noodles.", "Both of us likes instant noodles.", "Each of us like instant noodles."],
   0, "대명사 us 앞에는 of를 생략할 수 없고 both는 복수 취급하므로 <b>Both of us like instant noodles.</b>", "7-2-C1 Both of us", "ofpron"),
 q("(이 방의 모든 식물은 햇빛을 필요로 한다.) ____",
   ["Every plants in this room need sunlight.", "Every plant in this room needs sunlight.", "Every plant in this room need sunlight.", "All plant in this room needs sunlight."],
   1, "every 뒤에는 단수명사(plant)와 단수동사(needs)가 오므로 <b>Every plant in this room needs sunlight.</b>", "7-2-C2 Every plant", "every"),
 q("(각 방에는 두 개의 침대와 한 개의 화장실이 있다.) ____",
   ["Each rooms have two beds and one bathroom.", "Each room have two beds and one bathroom.", "Each room has two beds and one bathroom.", "Both room has two beds and one bathroom."],
   2, "each 뒤에는 단수명사(room)와 단수동사(has)를 쓰므로 <b>Each room has two beds and one bathroom.</b>", "7-2-C3 Each room", "each"),
 q("(가게의 모든 과일은 신선하다.) ____",
   ["All the fruit in the store are fresh.", "Every the fruit in the store is fresh.", "All the fruit in the store is fresh.", "Both the fruit in the store is fresh."],
   2, "all 뒤에 셀 수 없는 단수명사(the fruit)가 왔으므로 단수동사 is를 쓴 <b>All the fruit in the store is fresh.</b>", "7-2-C4 All the fruit", "allsg"),
 # M 30초 완성 map
 q("Each book ____ 10 dollars.", ["is", "are"], 0, "each + 단수명사는 단수 취급하므로 <b>is</b>.", "7-2-M1 is", "each"),
 q("I know every ____ in our school.", ["student", "students"], 0, "every 뒤에는 항상 단수명사가 오므로 <b>student</b>.", "7-2-M2 student", "every"),
 q("All the food ____ delicious.", ["was", "were"], 0, "all 뒤에 셀 수 없는 단수명사(food)가 왔으므로 단수동사 <b>was</b>.", "7-2-M3 was", "allsg"),
 q("Both of them ____ action movies.", ["likes", "like"], 1, "both는 항상 복수 취급하므로 복수동사 <b>like</b>.", "7-2-M4 like", "both"),
 q("I don't have ____ problems.", ["some", "any"], 1, "부정문(don't have)에서는 <b>any</b>.", "7-2-M6 any", "any"),
]

B = Bank("7-2")
b = B.add
# each (6)
b("each", "Each ____ in the gym has a locker.", ["member", "members"], 0, "each 뒤에는 단수명사 → <b>member</b>.")
b("each", "Each team ____ five players.", ["have", "has"], 1, "each + 단수명사는 단수 취급 → <b>has</b>.")
b("each", "Each of the singers ____ a different song.", ["sings", "sing"], 0, "「each of + 복수명사」도 단수 취급 → <b>sings</b>.")
b("each", "Each of the gifts ____ wrapped in blue paper.", ["were", "was"], 1, "「each of + 복수명사」는 단수 취급 → <b>was</b>.")
b("each", "There are three boxes, and ____ box has a key inside.", ["each", "both", "all"], 0, "단수명사(box)·단수동사(has) 앞에서 ‘각각의’ → <b>each</b>.")
b("each", "Each of the girls ____ good at drawing.", ["is", "are"], 0, "「each of + 복수명사」는 단수 취급 → <b>is</b>.")
# every (6)
b("every", "Every ____ at the camp gets a map.", ["camper", "campers"], 0, "every 뒤에는 항상 단수명사 → <b>camper</b>.")
b("every", "Every bus to the station ____ on time.", ["arrive", "arrives"], 1, "every + 단수명사는 단수 취급 → <b>arrives</b>.")
b("every", "Every classroom on this floor ____ a big window.", ["has", "have"], 0, "every + 단수명사는 단수 취급 → <b>has</b>.")
b("every", "I check ____ message before I leave school.", ["every", "both", "all"], 0, "단수명사(message) 앞에서 ‘모든’ → <b>every</b>.")
b("every", "Every ____ in the museum was interesting.", ["painting", "paintings"], 0, "every 뒤에는 단수명사 → <b>painting</b>.")
b("every", "____ teacher in our school knows Minho.", ["All", "Every", "Both"], 1, "단수명사(teacher)·단수동사(knows) 앞에서 ‘모든’ → <b>Every</b>.")
# both (6)
b("both", "Both ____ in the park are clean.", ["bench", "benches"], 1, "both 뒤에는 복수명사 → <b>benches</b>.")
b("both", "Both of my sisters ____ in Busan.", ["lives", "live"], 1, "both는 항상 복수 취급 → <b>live</b>.")
b("both", "I have two cousins. ____ of them play the guitar.", ["Both", "Each", "Every"], 0, "둘(two cousins)이고 복수동사(play)이므로 <b>Both</b>.")
b("both", "Both movies ____ really funny.", ["was", "were"], 1, "both는 항상 복수 취급 → <b>were</b>.")
b("both", "She held the heavy box with ____ hands.", ["both", "each", "every"], 0, "두 손(복수명사 hands)을 가리키므로 <b>both</b>.")
b("both", "Both of the restaurants ____ open on Sunday.", ["is", "are"], 1, "both는 항상 복수 취급 → <b>are</b>.")
# allpl (5)
b("allpl", "All the bikes outside ____ wet from the rain.", ["is", "are"], 1, "all + 복수명사(bikes)는 복수 취급 → <b>are</b>.")
b("allpl", "All of my classmates ____ excited for the festival.", ["was", "were"], 1, "all of + 복수명사(classmates)는 복수 취급 → <b>were</b>.")
b("allpl", "All the cookies in the jar ____ chocolate chips.", ["has", "have"], 1, "all + 복수명사(cookies)는 복수 취급 → <b>have</b>.")
b("allpl", "____ the desks in the room were clean.", ["All", "Every", "Each"], 0, "「all + the + 복수명사」와 복수동사(were) → <b>All</b>.")
b("allpl", "All of the photos from our trip ____ great.", ["look", "looks"], 0, "all of + 복수명사(photos)는 복수 취급 → <b>look</b>.")
# allsg (5)
b("allsg", "All the water in the bottle ____ cold.", ["is", "are"], 0, "all + 셀 수 없는 단수명사(water)는 단수 취급 → <b>is</b>.")
b("allsg", "All of the snow ____ gone by noon.", ["were", "was"], 1, "all of + 셀 수 없는 단수명사(snow)는 단수 취급 → <b>was</b>.")
b("allsg", "All the homework ____ easy to finish.", ["was", "were"], 0, "all + 셀 수 없는 단수명사(homework)는 단수 취급 → <b>was</b>.")
b("allsg", "All of the milk in the fridge ____ fresh.", ["are", "is"], 1, "all of + 셀 수 없는 단수명사(milk)는 단수 취급 → <b>is</b>.")
b("allsg", "All the music at the concert ____ wonderful.", ["was", "were"], 0, "all + 셀 수 없는 단수명사(music)는 단수 취급 → <b>was</b>.")
# ofpron (5)
b("ofpron", "____ are in the same science club.", ["Both us", "Both of us"], 1, "대명사 us 앞에서는 of 생략 불가 → <b>Both of us</b>.")
b("ofpron", "____ went to the baseball game together.", ["All of them", "All them"], 0, "대명사 them 앞에서는 of 생략 불가 → <b>All of them</b>.")
b("ofpron", "The teacher thanked ____ after the show.", ["all you", "all of you"], 1, "대명사 you 앞에서는 of 생략 불가 → <b>all of you</b>.")
b("ofpron", "My parents love hiking, and I often go with ____.", ["both of them", "both them"], 0, "대명사 them 앞에서는 of 생략 불가 → <b>both of them</b>.")
b("ofpron", "____ enjoy riding bikes by the river.", ["All of us", "All us", "Every of us"], 0, "대명사 us 앞에서 of를 생략할 수 없으므로 <b>All of us</b>.")
# some (6)
b("some", "I made ____ sandwiches for the picnic.", ["any", "some"], 1, "긍정문에서 ‘약간의’ → <b>some</b>.")
b("some", "Would you like ____ warm soup?", ["some", "any"], 0, "권유하는 의문문(Would you like ~?) → <b>some</b>.")
b("some", "There is ____ honey in the kitchen.", ["some", "any"], 0, "긍정문에서 ‘약간의’ → <b>some</b>.")
b("some", "A: Would you like some strawberries?  B: Yes, I'd like ____.", ["any", "some"], 1, "긍정 대답에서 단독 대명사로 쓰이는 <b>some</b>.")
b("some", "Would you like ____ grapes after lunch?", ["any", "some"], 1, "권유하는 의문문(Would you like ~?) → <b>some</b>.")
b("some", "She drew ____ cute cartoons in her notebook.", ["some", "any"], 0, "긍정문에서 ‘약간의’ → <b>some</b>.")
# any (5)
b("any", "We don't have ____ paper left.", ["some", "any"], 1, "부정문(don't have) → <b>any</b>.")
b("any", "Do you have ____ brothers or sisters?", ["some", "any"], 1, "일반 의문문 → <b>any</b>.")
b("any", "There aren't ____ clouds in the sky today.", ["any", "some"], 0, "부정문(aren't) → <b>any</b>.")
b("any", "Is there ____ sugar in this coffee?", ["some", "any"], 1, "일반 의문문 → <b>any</b>.")
b("any", "A: Do you have any erasers?  B: Sorry, I don't have ____.", ["some", "any"], 1, "부정 대답에서 단독 대명사로 쓰이는 <b>any</b>.")

save(sys.argv[1], "7-2", "중학영문법 클리어 2 · Chapter 7 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 7 Unit 2: 부정대명사 II (each, every, both, all, some, any)",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"단수 취급인가 복수 취급인가? 대명사 앞 of가 필요한가? 긍정·권유인가 부정·의문인가?\"</b>를 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · each / every → 항상 단수 취급 (each of + 복수명사도 단수동사) · "
     "both → 항상 복수 취급 · all + 복수명사 → 복수 / all + 단수명사 → 단수 · "
     "both of / all of + 대명사 (of 생략 불가) · some(긍정·권유) / any(부정·의문)")
