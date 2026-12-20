# 중학영문법 클리어 2 Chapter 8 Unit 2 (다양한 비교 표현) → content/grammar/clear2-c08u2.json
# 실전 20 = K3 + A4 + B4 + C4 + M4 + E1 (개념 우선 확인 3, A 4, B 4, C 4, 30초 완성 map 4, 시험 point 1)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "multas": "배수사 + as + 원급 + as (~의 몇 배만큼 …한)",
    "multcomp": "배수사 + 비교급 + than (~보다 몇 배 더 …한)",
    "compand": "비교급 + and + 비교급 (점점 더 ~한)",
    "moreand": "more and more + 원급 (긴 형용사·부사는 more만 반복)",
    "thethe": "The + 비교급 ~, the + 비교급 … (~할수록 더 …하다)",
    "oneof": "one of the + 최상급 + 복수명사 (the + 최상급 쓰기)",
    "oneofpl": "one of the + 최상급 + 복수명사 (반드시 복수명사)",
}

steps = [
 {"tag": "1단계 · 백팩 비교", "title": "배수 비교 표현",
  "html": comic("🎒 핍과 모모가 새 백팩과 교과서를 비교해요", [
      ("🎒", [(FOX, "Whoa, your backpack is <b class=\"v\">twice as big as</b> mine!", "l"),
              (PANDA, "Yeah, I packed extra books for our club meeting.", "r")]),
      ("📚", [(FOX_Q, "This science book is <b class=\"r\">three times thicker than</b> my notebook!", "l"),
              (BEAR, "Careful! That bag looks really heavy.", "r")]),
    ]) + look("배수사(twice, three times)는 as ~ as 와 비교급 than 앞에서 어디에 놓일까?",
      "항상 <b>맨 앞</b>에 와요. <b>배수사 + as + 원급 + as</b>, <b>배수사 + 비교급 + than</b> 어순이에요. "
      "as twice big as (❌)처럼 as 뒤에 넣으면 틀려요.", FOX_T) + rule(
      "<b>배수사 + as + 원급 + as</b> = ~의 몇 배만큼 …한/하게<br>"
      "예: My bag is <b>twice as big as</b> yours. / Eagles can see <b>four times as far as</b> we can.<br>"
      "<b>배수사 + 비교급 + than</b> = ~보다 몇 배 더 …한/하게<br>"
      "예: This book is <b>three times thicker than</b> that one.<br>"
      "※ 배수사: twice(2배), three times(3배), 10 times(10배) — ‘~ times’에서 <b>times</b>를 빠뜨리지 않아요."),
  "qs": [q("My room is ____ as large as my sister's.", ["twice", "two"], 0,
           "‘두 배’ 배수사는 <b>twice</b>. 「배수사 + as + 원급 + as」 → <b>twice</b> as large as."),
         q("This bridge is ____ longer than that one.", ["three times", "three"], 0,
           "‘세 배 더 긴’은 배수사(<b>three times</b>) + 비교급 + than.")]},
 {"tag": "2단계 · 시험 준비", "title": "비교급 + and + 비교급",
  "html": comic("📝 중간고사가 다가오는 교실이에요", [
      ("📈", [(PANDA, "Your math score is getting <b class=\"v\">better and better</b>!", "l"),
              (FOX, "Thanks! Still, the problems are getting <b class=\"v\">harder and harder</b>.", "r")]),
      ("🎧", [(BEAR, "This study playlist is becoming <b class=\"r\">more and more popular</b> in our school.", "l"),
              (PANDA_Q, "Wait — why not 'popularer and popularer'?", "r")]),
    ]) + look("better and better 와 more and more popular 는 왜 형태가 다를까?",
      "짧은 형용사·부사는 <b>비교급 + and + 비교급</b>으로 쓰지만, popular처럼 비교급이 <b>more + 원급</b>인 말은 "
      "<b>more and more + 원급</b>으로 써요.", PANDA_T) + rule(
      "<b>비교급 + and + 비교급</b> = 점점 더 ~한/하게<br>"
      "예: Your English is getting <b>better and better</b>. / The weather became <b>warmer and warmer</b>.<br>"
      "<b>more and more + 원급</b> (비교급이 more + 원급인 경우)<br>"
      "예: K-pop stars are getting <b>more and more popular</b>. (more and popular ❌)"),
  "qs": [q("The days are getting ____ in spring.", ["warmer and warmer", "warm and warm"], 0,
           "‘점점 더 따뜻해지다’는 「비교급 + and + 비교급」 → <b>warmer and warmer</b>."),
         q("The science project became ____.", ["more and more interesting", "more and interesting"], 0,
           "interesting의 비교급은 more interesting이므로 <b>more and more interesting</b>.")]},
 {"tag": "3단계 · 동아리 캠프", "title": "The + 비교급 ~, the + 비교급 …",
  "html": comic("⛰️ 주말 동아리 체험 학습을 떠나요", [
      ("🚌", [(BEAR, "<b class=\"v\">The sooner</b> we leave, <b class=\"v\">the earlier</b> we'll get there.", "l"),
              (FOX, "Got it! Let's get on the bus now.", "r")]),
      ("🌬️", [(PANDA_Q, "Brrr! <b class=\"r\">The higher</b> we climb, <b class=\"r\">the colder</b> the air becomes.", "l"),
              (FOX, "Good thing we brought jackets!", "r")]),
    ]) + look("The sooner we leave, the earlier we'll get there. 에서 'the + 비교급' 뒤의 어순은?",
      "<b>the + 비교급 + 주어 + 동사</b> 어순이에요. 양쪽 모두 <b>the + 비교급</b>을 써야 하고, "
      "원급이나 최상급을 넣으면 틀려요.", FOX_T) + rule(
      "<b>The + 비교급 + 주어 + 동사, the + 비교급 + 주어 + 동사</b> = ~하면 할수록 더 …하다<br>"
      "예: <b>The higher</b> we climb, <b>the colder</b> the air becomes.<br>"
      "예: <b>The more</b> you know, <b>the better</b> you can understand.<br>"
      "※ 불규칙 비교급 주의: good/well → <b>better</b>, bad → <b>worse</b>, much/many → <b>more</b>, little → <b>less</b>"),
  "qs": [q("The more you practice, ____ you will play the guitar.", ["the better", "the best"], 0,
           "「The + 비교급 ~, the + 비교급 …」 구문이므로 최상급이 아닌 비교급 <b>the better</b>."),
         q("____ we wait, the more nervous I feel.", ["The longer", "The long"], 0,
           "the 뒤에는 원급이 아니라 비교급이 와야 해요 → <b>The longer</b>.")]},
 {"tag": "4단계 · 여행지 추천", "title": "one of the + 최상급 + 복수명사",
  "html": comic("🌍 방학 여행지와 학교 동아리 이야기를 나눠요", [
      ("⚽", [(FOX, "Kevin is <b class=\"v\">one of the best</b> <b class=\"r\">players</b> on our soccer team.", "l"),
              (PANDA, "Totally! He scored three goals last week.", "r")]),
      ("✈️", [(BEAR, "Barcelona is <b class=\"v\">one of the most beautiful</b> <b class=\"r\">cities</b> in Europe.", "l"),
              (PANDA_Q, "Wait — Kevin is one person, so why 'players' with an -s?", "r"),
              (BEAR, "Because it means 'one out of the best players' — always a plural noun!", "l")]),
    ]) + look("한 사람(Kevin)이나 한 도시(Barcelona)를 말하는데 왜 players, cities처럼 복수명사를 쓸까?",
      "‘가장 ~한 <b>…들 중 하나</b>’라는 뜻이기 때문이에요. 여러 명(개) 중에서 하나를 고르는 표현이라 "
      "최상급 뒤에 반드시 <b>복수명사</b>가 와요.", PANDA_T) + rule(
      "<b>one of the + 최상급 + 복수명사</b> = 가장 ~한 …들 중 하나<br>"
      "예: Niagara Falls is <b>one of the tallest waterfalls</b> in the world.<br>"
      "예: Barcelona is <b>one of the most beautiful cities</b> in Europe.<br>"
      "※ 시험 포인트: 최상급 형태(the + -est / the most + 원급)와 <b>복수명사(-s/-es/-ies)</b>를 함께 확인하세요."),
  "qs": [q("Jeju Island is one of the ____ places in Korea.", ["most famous", "more famous"], 0,
           "one of the 뒤에는 최상급이 와요 → <b>most famous</b>."),
         q("This is one of the oldest ____ in the city.", ["bridges", "bridge"], 0,
           "「one of the + 최상급 + 복수명사」 → 복수명사 <b>bridges</b>.")]},
]

final = [
 # K 개념 우선 확인 (책 섹션 0)
 q("(세 배만큼 빠른) ____", ["three times as fast as", "as three times fast as"], 0,
   "배수 비교는 「배수사 + as + 원급 + as」 어순 → <b>three times as fast as</b>.",
   "8-2-K1 three times", "multas"),
 q("(점점 더 더워지다) ____", ["get hot and hot", "get hotter and hotter"], 1,
   "‘점점 더 ~해지다’는 「비교급 + and + 비교급」 → <b>get hotter and hotter</b>.",
   "8-2-K2 hotter and hotter", "compand"),
 q("(가장 오래된 노래들 중 하나) ____", ["one of the old songs", "one of the oldest songs"], 1,
   "「one of the + 최상급 + 복수명사」 → old의 최상급 <b>one of the oldest songs</b>.",
   "8-2-K3 oldest songs", "oneof"),
 # A 괄호 안에서 알맞은 것 고르기
 q("The dog is ____ heavier than the cat.", ["five", "five times"], 1,
   "‘다섯 배 더 무거운’은 배수사 <b>five times</b> + 비교급 + than.",
   "8-2-A1 five times", "multcomp"),
 q("The situation is getting ____ and worse.", ["bad", "worse"], 1,
   "「비교급 + and + 비교급」이므로 bad의 비교급 <b>worse</b> and worse.",
   "8-2-A2 worse", "compand"),
 q("The less you walk, the ____ your muscles become.", ["weaker", "weakest"], 0,
   "「The + 비교급 ~, the + 비교급 …」 구문이므로 최상급이 아닌 비교급 <b>weaker</b>.",
   "8-2-A3 weaker", "thethe"),
 q("Lotte World Tower is one of the ____ buildings in the world.", ["most tall", "tallest"], 1,
   "「one of the + 최상급 + 복수명사」이므로 <b>tallest</b>.",
   "8-2-A4 tallest", "oneof"),
 # B 어법에 맞게 고쳐 쓰기
 q("어법에 맞게 고쳐 쓰면? (원문: The little you sleep, the more tired you feel.) ____",
   ["The less you sleep, the more tired you feel.",
    "The least you sleep, the more tired you feel.",
    "The littler you sleep, the more tired you feel.",
    "Less you sleep, the more tired you feel."], 0,
   "「The + 비교급 ~, the + 비교급 …」 구문이고 little의 비교급은 less → <b>The less you sleep, the more tired you feel.</b>",
   "8-2-B1 The less", "thethe"),
 q("어법에 맞게 고쳐 쓰면? (원문: Chris is one of the best player on our basketball team.) ____",
   ["Chris is one of the better player on our basketball team.",
    "Chris is one of the best players on our basketball team.",
    "Chris is one of best players on our basketball team.",
    "Chris is one of the most good players on our basketball team."], 1,
   "「one of the + 최상급 + 복수명사」이므로 player → <b>players</b>.",
   "8-2-B2 best players", "oneofpl"),
 q("어법에 맞게 고쳐 쓰면? (원문: This car is as ten times expensive as my car.) ____",
   ["This car is ten times as expensive as my car.",
    "This car is ten as expensive as my car.",
    "This car is ten times more expensive as my car.",
    "This car is as expensive ten times as my car."], 0,
   "배수사는 as 앞에 와야 해요 → 「배수사 + as + 원급 + as」: <b>This car is ten times as expensive as my car.</b>",
   "8-2-B3 ten times as", "multas"),
 q("어법에 맞게 고쳐 쓰면? (원문: Online shopping is getting more and popular these days.) ____",
   ["Online shopping is getting popular and popular these days.",
    "Online shopping is getting more and more popular these days.",
    "Online shopping is getting more popular and popular these days.",
    "Online shopping is getting most and most popular these days."], 1,
   "비교급이 more + 원급인 경우 「more and more + 원급」 → <b>more and more popular</b>.",
   "8-2-B4 more and more", "moreand"),
 # C 우리말과 일치하도록 문장 완성하기
 q("(나는 점점 더 편안해졌다.) ____",
   ["I got comfortable and comfortable.",
    "I got more and comfortable.",
    "I got more and more comfortable.",
    "I got most and most comfortable."], 2,
   "comfortable의 비교급은 more comfortable이므로 「more and more + 원급」 → <b>I got more and more comfortable.</b>",
   "8-2-C1 comfortable", "moreand"),
 q("(네가 더 열심히 공부할수록 너의 점수는 더 좋아질 것이다.) ____",
   ["The harder you study, the better your score will be.",
    "The hard you study, the good your score will be.",
    "Harder you study, better your score will be.",
    "The hardest you study, the best your score will be."], 0,
   "「The + 비교급 + 주어 + 동사, the + 비교급 + 주어 + 동사」 → hard→harder, good→better: <b>The harder you study, the better your score will be.</b>",
   "8-2-C2 The harder", "thethe"),
 q("(캐나다는 인도의 세 배만큼 크다.) ____",
   ["Canada is as three times large as India.",
    "Canada is three times as larger as India.",
    "Canada is three times as large as India.",
    "Canada is three as large as India."], 2,
   "「배수사 + as + 원급 + as」 어순과 원급(large) 유지 → <b>Canada is three times as large as India.</b>",
   "8-2-C3 three times as", "multas"),
 q("(그는 한국에서 가장 유명한 가수들 중 한 명이다.) ____",
   ["He is one of the most famous singer in Korea.",
    "He is one of the most famous singers in Korea.",
    "He is one of the more famous singers in Korea.",
    "He is one of most famous singers in Korea."], 1,
   "「one of the + 최상급 + 복수명사」 → <b>He is one of the most famous singers in Korea.</b>",
   "8-2-C4 most famous singers", "oneof"),
 # M 30초 완성 map
 q("(같은 뜻이 되도록) Your room is four times as large as mine. = Your room is ____ than mine.",
   ["four times larger", "four times large", "four larger", "larger four times"], 0,
   "「배수사 + as + 원급 + as」 = 「배수사 + 비교급 + than」 → <b>four times larger</b> than mine.",
   "8-2-M1 four times larger", "multcomp"),
 q("(그 구멍은 점점 더 커졌다.) The hole became ____.",
   ["bigger and bigger", "big and big", "more and more big", "biggest and biggest"], 0,
   "big의 비교급은 bigger. 「비교급 + and + 비교급」 → <b>bigger and bigger</b>.",
   "8-2-M2a bigger and bigger", "compand"),
 q("(네가 더 많이 읽을수록, 너는 더 많은 것을 알게 될 것이다.) ____ you read, the more things you will know.",
   ["The much", "The more", "More", "The most"], 1,
   "「The + 비교급 ~, the + 비교급 …」 구문이고 much의 비교급은 more → <b>The more</b>.",
   "8-2-M2b The more", "thethe"),
 q("(그것은 세계에서 가장 긴 동굴들 중 하나이다.) It is one of the ____ in the world.",
   ["longest cave", "longer caves", "longest caves", "most long caves"], 2,
   "「one of the + 최상급 + 복수명사」 → 최상급 longest + 복수명사 caves → <b>longest caves</b>.",
   "8-2-M3 longest caves", "oneofpl"),
 # E 책 설명 시험 point
 q("Justin is one of the most popular ____ in the world.",
   ["singer", "singers"], 1,
   "「one of the + 최상급 + 복수명사」이므로 단수(singer)가 아니라 복수명사 <b>singers</b>.",
   "8-2-E1 singers", "oneofpl"),
]

B = Bank("8-2")
b = B.add
# multas (6)
b("multas", "This watermelon is ____ as heavy as that melon.", ["twice", "two"], 0,
  "‘두 배’ 배수사는 <b>twice</b>. 「배수사 + as + 원급 + as」 → <b>twice</b> as heavy as.")
b("multas", "A cheetah can run ____ a human.", ["as three times fast as", "three times as fast as", "three times as faster as"], 1,
  "「배수사 + as + 원급 + as」 어순과 원급(fast) 유지 → <b>three times as fast as</b>.")
b("multas", "The new gym is ____ as the old one.", ["twice as wide", "twice as wider", "as twice wide"], 0,
  "as ~ as 사이에는 원급(wide)을 쓰고 배수사를 맨 앞에 → <b>twice as wide</b> as.")
b("multas", "My brother eats ____ as I do.", ["two as much", "twice as much", "as twice much"], 1,
  "‘두 배만큼 많이’는 <b>twice as much</b> as.")
b("multas", "This jacket costs ____ as that shirt.", ["four times as much", "four as much", "as four times much"], 0,
  "‘네 배’는 four times. 배수사는 as 앞에 → <b>four times as much</b> as.")
b("multas", "The blue whale is ten times as ____ as a bus.", ["long", "longer", "longest"], 0,
  "「배수사 + as + 원급 + as」이므로 원급 <b>long</b>.")
# multcomp (6)
b("multcomp", "My phone is ____ lighter than my tablet.", ["three", "three times"], 1,
  "‘세 배 더 가벼운’은 배수사 <b>three times</b> + 비교급 + than.")
b("multcomp", "This movie is three times ____ than the first one.", ["longer", "long", "longest"], 0,
  "뒤에 than이 있으므로 「배수사 + 비교급 + than」 → <b>longer</b>.")
b("multcomp", "The train is ____ as fast as the local bus.", ["two", "twice"], 1,
  "‘두 배만큼 빠른’은 <b>twice</b> as fast as.")
b("multcomp", "That tower is ____ than our school building.", ["five times taller", "five times tall", "taller five times"], 0,
  "「배수사 + 비교급 + than」 어순 → <b>five times taller</b> than.")
b("multcomp", "This battery lasts three times ____ than the old one.", ["long", "longer", "as long"], 1,
  "뒤에 than이 있으므로 비교급 <b>longer</b>.")
b("multcomp", "His suitcase is ____ heavier than mine.", ["four times", "four", "as four times"], 0,
  "‘네 배 더 무거운’은 배수사 <b>four times</b> + 비교급 + than.")
# compand (7)
b("compand", "The sky grew ____ after sunset.", ["dark and dark", "darker and darker"], 1,
  "‘점점 더 어두워지다’는 「비교급 + and + 비교급」 → <b>darker and darker</b>.")
b("compand", "Her voice became ____ during the speech.", ["louder and louder", "loud and loud", "more and more loud"], 0,
  "짧은 형용사 loud는 「비교급 + and + 비교급」 → <b>louder and louder</b>.")
b("compand", "The winter wind is getting ____.", ["cold and cold", "colder and colder", "coldest and coldest"], 1,
  "‘점점 더 추워지다’는 「비교급 + and + 비교급」 → <b>colder and colder</b>.")
b("compand", "The line at the cafeteria got ____.", ["longer and longer", "long and long"], 0,
  "‘점점 더 길어지다’는 「비교급 + and + 비교급」 → <b>longer and longer</b>.")
b("compand", "My cooking skills are getting ____.", ["good and good", "better and better", "best and best"], 1,
  "good의 비교급은 better. 「비교급 + and + 비교급」 → <b>better and better</b>.")
b("compand", "The puppy is growing ____ every week.", ["heavier and heavier", "heavy and heavy"], 0,
  "heavy의 비교급은 heavier(y→i+er) → <b>heavier and heavier</b>.")
b("compand", "The traffic got ____ in the heavy rain.", ["bad and bad", "worse and worse", "worst and worst"], 1,
  "bad의 불규칙 비교급은 worse → <b>worse and worse</b>.")
# moreand (6)
b("moreand", "Public buses are becoming ____ in our town.", ["more and more convenient", "more and convenient", "convenient and convenient"], 0,
  "convenient의 비교급은 more convenient이므로 「more and more + 원급」 → <b>more and more convenient</b>.")
b("moreand", "The math test became ____ near the end.", ["more and difficult", "more and more difficult", "most and most difficult"], 1,
  "difficult의 비교급은 more difficult이므로 <b>more and more difficult</b>.")
b("moreand", "She looked ____ before the piano contest.", ["more and more nervous", "nervous and nervous", "more and nervous"], 0,
  "nervous의 비교급은 more nervous이므로 「more and more + 원급」 → <b>more and more nervous</b>.")
b("moreand", "Smartphones are getting ____ every year.", ["more and useful", "more and more useful", "useful and useful"], 1,
  "useful의 비교급은 more useful이므로 <b>more and more useful</b>.")
b("moreand", "The story grew ____ toward the end.", ["more and more exciting", "exciting and exciting", "more and exciting"], 0,
  "exciting의 비교급은 more exciting이므로 <b>more and more exciting</b>.")
b("moreand", "Fresh fruit is getting ____ this winter.", ["more and expensive", "most and most expensive", "more and more expensive"], 2,
  "expensive의 비교급은 more expensive이므로 <b>more and more expensive</b>.")
# thethe (7)
b("thethe", "The faster you run, ____ you will finish the race.", ["the earlier", "the earliest", "the early"], 0,
  "「The + 비교급 ~, the + 비교급 …」 구문이므로 비교급 <b>the earlier</b>.")
b("thethe", "____ you exercise, the stronger your body gets.", ["The much", "The more", "The most"], 1,
  "much의 비교급은 more. 「The + 비교급 ~, the + 비교급 …」 → <b>The more</b>.")
b("thethe", "The warmer the weather gets, ____ people visit the park.", ["the more", "the many", "more"], 0,
  "many의 비교급은 more이고 앞에 the가 필요 → <b>the more</b>.")
b("thethe", "The less sugar you eat, ____ your teeth stay.", ["the healthiest", "the healthier", "healthier"], 1,
  "「The + 비교급 ~, the + 비교급 …」 → the와 비교급을 함께 쓴 <b>the healthier</b>.")
b("thethe", "____ I listen to this song, the more I like it.", ["The more", "More", "The most"], 0,
  "문장 앞에도 「the + 비교급」을 써야 해요 → <b>The more</b>.")
b("thethe", "The earlier you go to bed, ____ you will feel in the morning.", ["the best", "the better", "better"], 1,
  "「The + 비교급 ~, the + 비교급 …」 구문이므로 good의 비교급과 the를 함께 쓴 <b>the better</b>.")
b("thethe", "The ____ we talk, the closer we become.", ["more", "most", "much"], 0,
  "the 뒤에는 비교급이 와야 해요 → much의 비교급 <b>more</b>.")
# oneof (6)
b("oneof", "The Han River is one of ____ rivers in Korea.", ["the longest", "the most long", "longest"], 0,
  "「one of the + 최상급 + 복수명사」 → the와 최상급을 함께 쓴 <b>the longest</b>.")
b("oneof", "Harry Potter is one of the ____ books in our library.", ["popularest", "most popularest", "most popular"], 2,
  "one of the 뒤에는 최상급 → popular의 최상급 <b>most popular</b>.")
b("oneof", "She is one of the ____ students in our class.", ["kindest", "most kind", "kindestest"], 0,
  "「one of the + 최상급 + 복수명사」 → kind의 최상급 <b>kindest</b>.")
b("oneof", "Tokyo is one of ____ cities in Asia.", ["the most big", "the biggest", "biggest"], 1,
  "「one of the + 최상급 + 복수명사」 → <b>the biggest</b>.")
b("oneof", "Math is one of the ____ subjects for me.", ["most difficult", "difficultest", "most difficultest"], 0,
  "one of the 뒤에는 최상급 → <b>most difficult</b>.")
b("oneof", "That café makes one of the ____ cakes in town.", ["goodest", "most good", "best"], 2,
  "good의 최상급은 best. 「one of the + 최상급 + 복수명사」 → <b>best</b>.")
# oneofpl (6)
b("oneofpl", "Namsan Tower is one of the most famous ____ in Seoul.", ["place", "places"], 1,
  "「one of the + 최상급 + 복수명사」 → 복수명사 <b>places</b>.")
b("oneofpl", "He is one of the fastest ____ on our track team.", ["runners", "runner"], 0,
  "‘가장 빠른 달리기 선수들 중 한 명’이므로 복수명사 <b>runners</b>.")
b("oneofpl", "This is one of the funniest ____ of the year.", ["movie", "movies"], 1,
  "「one of the + 최상급 + 복수명사」 → 복수명사 <b>movies</b>.")
b("oneofpl", "English is one of the most useful ____ in the world.", ["languages", "language"], 0,
  "「one of the + 최상급 + 복수명사」 → 복수명사 <b>languages</b>.")
b("oneofpl", "Cinderella is one of the most famous ____ for kids.", ["story", "stories"], 1,
  "「one of the + 최상급 + 복수명사」 → story의 복수형 <b>stories</b>.")
b("oneofpl", "The giraffe is one of the tallest ____ in the zoo.", ["animals", "animal"], 0,
  "「one of the + 최상급 + 복수명사」 → 복수명사 <b>animals</b>.")

save(sys.argv[1], "8-2", "중학영문법 클리어 2 · Chapter 8 Unit 2",
     "중학영문법클리어2.pdf (Google Drive) Chapter 8 Unit 2: 다양한 비교 표현",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>배수 비교, 점점 더(비교급 and 비교급), ~할수록 더(The 비교급, the 비교급), one of the + 최상급 + 복수명사</b> 중 어떤 구문인지 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 배수사 + as + 원급 + as / 배수사 + 비교급 + than · 비교급 + and + 비교급 (긴 말은 more and more + 원급) · "
     "The + 비교급 + 주어 + 동사, the + 비교급 + 주어 + 동사 · one of the + 최상급 + 복수명사")
