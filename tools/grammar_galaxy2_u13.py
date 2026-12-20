# Galaxy Grammar 2 Unit 13 (Comparatives and Superlatives) → content/grammar/galaxy2-u13.json
# 책 문제 추출본과 원본 p.58~59 대조. 실전 20 = A5 + B6 + C6 + D3
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "compare": "비교급은 두 사람·사물을 비교하고 than을 붙여요",
    "super": "최상급은 셋 이상에서 으뜸을 나타내고 the를 붙여요",
    "short": "짧은 형용사에는 -er / -est를 붙여요",
    "e": "-e로 끝나면 -r / -st만 붙여요",
    "double": "모음 + 자음으로 끝나면 끝 자음을 한 번 더 써요",
    "y": "-y로 끝나면 y를 i로 바꾸고 -er / -est를 붙여요",
    "long": "긴 형용사는 more / the most를 앞에 붙여요",
}

steps = [
 {"tag": "1단계 · 운동장 달리기", "title": "둘을 비교해요",
  "html": comic("🏃 핍과 모모가 달리기 시합을 해요", [
      ("🏁", [(FOX, "I'm <b class=\"v\">faster than</b> Momo!", "l"), (PANDA_Q, "Just a little!", "r")]),
      ("🎨", [(PANDA, "My kite is <b class=\"r\">more beautiful than</b> yours.", "l"), (FOX_T, "Wow, it is!", "r")]),
    ]) + look("faster 뒤와 more beautiful 뒤에 똑같이 나온 말은 무엇일까?",
      "두 사람이나 두 물건을 비교할 때는 비교급 뒤에 <b>than(~보다)</b>을 써요.") + rule(
      "두 대상을 비교하면 <b>비교급 + than</b><br>짧은 말: fast → fast<b>er</b> · 긴 말: beautiful → <b>more</b> beautiful"),
  "qs": [q("A train is ____ than a bike.", ["faster", "the fastest"], 0, "기차와 자전거, 둘을 비교해요 → <b>faster</b> than."),
         q("This game is ____ difficult than that game.", ["more", "most"], 0, "둘을 비교하는 긴 형용사 → <b>more</b> difficult than.")]},
 {"tag": "2단계 · 곰 아저씨 가게", "title": "-er · -est 붙이기",
  "html": comic("🏪 곰 아저씨가 크기가 다른 상자를 보여 줘요", [
      ("📦📦", [(BEAR, "This box is <b class=\"v\">taller</b>.", "l"), (FOX, "Tall plus -er!", "r")]),
      ("🧁", [(BEAR, "This is the <b class=\"r\">nicest</b> cake.", "l"), (PANDA, "Nice plus -st!", "r")]),
    ]) + look("tall에는 -er를 붙였지만 nice에는 왜 -st만 붙였을까?",
      "보통 짧은 형용사는 -er/-est를 붙여요. 이미 <b>e로 끝나면</b> r/st만 붙여요.", PANDA_T) + rule(
      "보통 짧은 형용사: tall → tall<b>er</b> → the tall<b>est</b><br>e로 끝나는 말: nice → nice<b>r</b> → the nice<b>st</b>"),
  "qs": [q("small → ____", ["smaller", "smallier"], 0, "짧은 형용사 small + -er → <b>smaller</b>."),
         q("large → ____", ["the largest", "the largeest"], 0, "e로 끝나므로 -st만 붙여 <b>the largest</b>.")]},
 {"tag": "3단계 · 비 오는 날", "title": "자음 두 번 · y를 i로",
  "html": comic("🌧️ 비 오는 날 옷을 골라요", [
      ("☔", [(FOX, "Today is <b class=\"v\">wetter</b> than yesterday.", "l"), (PANDA_Q, "Wet has two t's!", "r")]),
      ("🎒", [(PANDA, "This bag is <b class=\"r\">heavier</b> than mine.", "l"), (FOX, "Heavy changes y to i!", "r")]),
    ]) + look("wet은 t가 두 개가 되고, heavy는 y가 사라졌어요. 각각 어떻게 바뀌었을까?",
      "짧은 말이 <b>모음 + 자음</b>으로 끝나면 끝 자음을 한 번 더 써요. <b>자음 + y</b>로 끝나면 y를 i로 바꿔요.") + rule(
      "모음 + 자음: hot → hot<b>ter</b> → the hot<b>test</b><br>-y: happy → happ<b>ier</b> → the happ<b>iest</b>"),
  "qs": [q("big → ____", ["bigger", "biger"], 0, "i(모음) + g(자음)로 끝나서 g를 한 번 더 써요 → <b>bigger</b>."),
         q("funny → ____", ["the funniest", "the funnyest"], 0, "y를 i로 바꾸고 -est → <b>the funniest</b>.")]},
 {"tag": "4단계 · 반려동물 대회", "title": "셋 이상에서 으뜸",
  "html": comic("🏆 반려동물 세 마리가 대회에 나왔어요", [
      ("🐕🐈🐇", [(BEAR, "The rabbit is <b class=\"v\">the smallest</b>.", "l"), (FOX, "It is number one in small!", "r")]),
      ("🎀", [(PANDA, "The cat is <b class=\"r\">the most beautiful</b>.", "l"), (BEAR, "Here is the prize!", "r")]),
    ]) + look("두 문장에 모두 맨 앞에 붙은 낱말은 무엇일까?",
      "셋 이상에서 가장 ~한 것을 말하는 최상급 앞에는 <b>the</b>를 붙여요.", FOX_T) + rule(
      "셋 이상에서 으뜸 → <b>the + 최상급</b><br>짧은 말: the small<b>est</b> · 긴 말: <b>the most</b> beautiful"),
  "qs": [q("Of the three dogs, Max is ____.", ["the strongest", "stronger"], 0, "세 마리 중 가장 힘이 세요 → <b>the strongest</b>."),
         q("This is ____ exciting ride in the park.", ["the most", "more"], 0, "공원에서 가장 신나는 놀이기구 → <b>the most</b> exciting.")]},
]

final = [
 # A 알맞은 말을 골라 참인 문장 만들기
 q("Winter is ____ than summer.", ["hotter", "colder"], 1, "겨울은 여름보다 더 추워요 → <b>colder</b>.", "13-A1 colder", "compare"),
 q("Bikes are usually ____ than cars.", ["cheaper", "more expensive"], 0, "자전거는 보통 자동차보다 더 싸요 → <b>cheaper</b>.", "13-A2 cheaper", "compare"),
 q("An ocean is ____ than a lake.", ["smaller", "bigger"], 1, "바다는 호수보다 더 커요 → <b>bigger</b>.", "13-A3 bigger", "double"),
 q("Rabbits are ____ than spiders.", ["cuter", "uglier"], 0, "토끼는 거미보다 더 귀여워요 → <b>cuter</b>.", "13-A5 cuter", "e"),
 q("Lunch is ____ than dinner.", ["later", "earlier"], 1, "점심은 저녁보다 더 일러요 → <b>earlier</b>.", "13-A6 earlier", "y"),
 # B 비교급 쓰기
 q("safe → ____", ["safeer", "safer"], 1, "e로 끝나므로 -r만 붙여 <b>safer</b>.", "13-B1 safer", "e"),
 q("clean → ____", ["cleaner", "more clean"], 0, "짧은 형용사 clean + -er → <b>cleaner</b>.", "13-B2 cleaner", "short"),
 q("funny → ____", ["funnyer", "funnier"], 1, "y를 i로 바꾸고 -er → <b>funnier</b>.", "13-B4 funnier", "y"),
 q("delicious → ____", ["deliciouser", "more delicious"], 1, "긴 형용사 앞에 more → <b>more delicious</b>.", "13-B5 more delicious", "long"),
 q("fat → ____", ["fater", "fatter"], 1, "끝 자음 t를 한 번 더 써서 <b>fatter</b>.", "13-B7 fatter", "double"),
 q("exciting → ____", ["excitinger", "more exciting"], 1, "긴 형용사 앞에 more → <b>more exciting</b>.", "13-B9 more exciting", "long"),
 # C 최상급 쓰기
 q("dark → ____", ["the darkest", "the darkist"], 0, "짧은 형용사 dark + -est → <b>the darkest</b>.", "13-C1 darkest", "short"),
 q("delicious → ____", ["the deliciousest", "the most delicious"], 1, "긴 형용사 앞에 the most → <b>the most delicious</b>.", "13-C3 most delicious", "long"),
 q("pretty → ____", ["the prettyest", "the prettiest"], 1, "y를 i로 바꾸고 -est → <b>the prettiest</b>.", "13-C4 prettiest", "y"),
 q("fat → ____", ["the fatest", "the fattest"], 1, "끝 자음 t를 한 번 더 써서 <b>the fattest</b>.", "13-C5 fattest", "double"),
 q("rainy → ____", ["the rainiest", "the rainyest"], 0, "y를 i로 바꾸고 -est → <b>the rainiest</b>.", "13-C8 rainiest", "y"),
 q("afraid → ____", ["the afraidest", "the most afraid"], 1, "afraid 앞에 the most → <b>the most afraid</b>.", "13-C10 most afraid", "long"),
 # D 사진을 보고 최상급 질문에 답하기
 # D(그림 보고 고르기)는 그림이 없으면 풀 수 없어 빼고 A4·B12·C6 으로 대신함
 q("Horses are ____ than people.", ["faster", "slower"], 0, "말이 사람보다 <b>빨라요</b> → <b>faster</b>.", "13-A4 faster", "compare"),
 q("thirsty → ____", ["thirstyer", "thirstier"], 1, "y를 i로 바꾸고 -er → <b>thirstier</b>.", "13-B12 thirstier", "y"),
 q("interesting → ____", ["the interestingest", "the most interesting"], 1, "긴 형용사 앞에 the most → <b>the most interesting</b>.", "13-C6 most interesting", "long"),
]

B = Bank(13)
b = B.add
# 비교급: 두 대상을 비교하고 than
b("compare", "My brother is ____ than me.", ["older", "the oldest"], 0, "형과 나, 둘을 비교해요 → <b>older</b> than.")
b("compare", "A bus is ____ than a bike.", ["bigger", "the biggest"], 0, "버스와 자전거, 둘을 비교해요 → <b>bigger</b> than.")
b("compare", "This book is ____ than that book.", ["more interesting", "the most interesting"], 0, "두 책을 비교해요 → <b>more interesting</b> than.")
b("compare", "Today is ____ than yesterday.", ["warmer", "the warmest"], 0, "오늘과 어제, 둘을 비교해요 → <b>warmer</b> than.")
b("compare", "My pencil is longer ____ yours.", ["than", "the"], 0, "비교급 longer 뒤에는 <b>than</b>.")
b("compare", "The blue car is ____ expensive than the red car.", ["more", "most"], 0, "두 자동차를 비교하므로 <b>more</b> expensive than.")
# 최상급: 셋 이상에서 으뜸
b("super", "Of the three boys, Tom is ____.", ["the tallest", "taller"], 0, "세 명 중 가장 키가 커요 → <b>the tallest</b>.")
b("super", "Mina is ____ runner in her class.", ["the fastest", "faster"], 0, "반 전체에서 가장 빨라요 → <b>the fastest</b>.")
b("super", "This is ____ room in the house.", ["the largest", "larger"], 0, "집의 여러 방 중 가장 커요 → <b>the largest</b>.")
b("super", "Which is ____ animal at the zoo?", ["the biggest", "bigger"], 0, "동물원 동물들 중 가장 큰 것 → <b>the biggest</b>.")
b("super", "June is ____ student in our group.", ["the youngest", "younger"], 0, "모둠에서 가장 어려요 → <b>the youngest</b>.")
b("super", "That is ____ tree in the park.", ["the oldest", "older"], 0, "공원의 나무들 중 가장 오래됐어요 → <b>the oldest</b>.")
# 일반적인 짧은 형용사
b("short", "fast → comparative", ["faster", "more fast"], 0, "짧은 형용사 fast + -er → <b>faster</b>.")
b("short", "small → superlative", ["the smallest", "the most small"], 0, "짧은 형용사 small + -est → <b>the smallest</b>.")
b("short", "strong → comparative", ["stronger", "strongger"], 0, "strong + -er → <b>stronger</b>.")
b("short", "cold → superlative", ["the coldest", "the colder"], 0, "최상급은 the + cold + -est → <b>the coldest</b>.")
b("short", "rich → comparative", ["richer", "more rich"], 0, "짧은 형용사 rich + -er → <b>richer</b>.")
b("short", "slow → superlative", ["the slowest", "the most slow"], 0, "짧은 형용사 slow + -est → <b>the slowest</b>.")
b("short", "The yellow rope is ____ than the red rope.", ["longer", "more long"], 0, "짧은 형용사 long + -er → <b>longer</b>.")
# -e로 끝나는 형용사
b("e", "nice → comparative", ["nicer", "niceer"], 0, "e가 있으므로 -r만 붙여 <b>nicer</b>.")
b("e", "large → superlative", ["the largest", "the largeest"], 0, "e가 있으므로 -st만 붙여 <b>the largest</b>.")
b("e", "brave → comparative", ["braver", "braveer"], 0, "e가 있으므로 -r만 붙여 <b>braver</b>.")
b("e", "close → superlative", ["the closest", "the closeest"], 0, "e가 있으므로 -st만 붙여 <b>the closest</b>.")
b("e", "late → comparative", ["later", "lateer"], 0, "e가 있으므로 -r만 붙여 <b>later</b>.")
b("e", "cute → superlative", ["the cutest", "the cuteest"], 0, "e가 있으므로 -st만 붙여 <b>the cutest</b>.")
# 모음 + 자음: 끝 자음을 한 번 더
b("double", "big → comparative", ["biger", "bigger"], 1, "끝 자음 g를 한 번 더 써서 <b>bigger</b>.")
b("double", "hot → superlative", ["the hottest", "the hotest"], 0, "끝 자음 t를 한 번 더 써서 <b>the hottest</b>.")
b("double", "thin → comparative", ["thinner", "thiner"], 0, "끝 자음 n을 한 번 더 써서 <b>thinner</b>.")
b("double", "sad → superlative", ["the sadest", "the saddest"], 1, "끝 자음 d를 한 번 더 써서 <b>the saddest</b>.")
b("double", "wet → comparative", ["wetter", "weter"], 0, "끝 자음 t를 한 번 더 써서 <b>wetter</b>.")
b("double", "fat → superlative", ["the fattest", "the fatest"], 0, "끝 자음 t를 한 번 더 써서 <b>the fattest</b>.")
# -y: y를 i로
b("y", "happy → comparative", ["happyer", "happier"], 1, "y를 i로 바꾸고 -er → <b>happier</b>.")
b("y", "easy → superlative", ["the easiest", "the easyest"], 0, "y를 i로 바꾸고 -est → <b>the easiest</b>.")
b("y", "busy → comparative", ["busier", "busyer"], 0, "y를 i로 바꾸고 -er → <b>busier</b>.")
b("y", "heavy → superlative", ["the heavyest", "the heaviest"], 1, "y를 i로 바꾸고 -est → <b>the heaviest</b>.")
b("y", "dry → comparative", ["drier", "dryier"], 0, "형용사 dry는 y를 i로 바꾸고 -er → <b>drier</b>.")
b("y", "funny → superlative", ["the funniest", "the funnyest"], 0, "y를 i로 바꾸고 -est → <b>the funniest</b>.")
# 긴 형용사: more / the most
b("long", "beautiful → comparative", ["more beautiful", "beautifuler"], 0, "긴 형용사 앞에 more → <b>more beautiful</b>.")
b("long", "difficult → superlative", ["the difficultest", "the most difficult"], 1, "긴 형용사 앞에 the most → <b>the most difficult</b>.")
b("long", "exciting → comparative", ["more exciting", "excitinger"], 0, "긴 형용사 앞에 more → <b>more exciting</b>.")
b("long", "interesting → superlative", ["the most interesting", "the interestingest"], 0, "긴 형용사 앞에 the most → <b>the most interesting</b>.")
b("long", "This chair is ____ comfortable than that one.", ["more", "most"], 0, "둘을 비교하므로 <b>more</b> comfortable than.")
b("long", "It is ____ expensive toy in the shop.", ["the most", "more"], 0, "가게 장난감 중 가장 비싸요 → <b>the most</b> expensive.")
b("long", "afraid → superlative", ["the most afraid", "the afraidest"], 0, "afraid 앞에 the most → <b>the most afraid</b>.")

save(sys.argv[1], 13, "Galaxy Grammar 2 · Unit 13",
     "grammer galaxy2.pdf (Google Drive) Unit 13: Comparatives and Superlatives",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"둘을 비교하는지, 셋 이상에서 으뜸을 찾는지\"</b> 생각하고, 형용사 끝모양도 살펴보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 둘을 비교하면 비교급 + than, 셋 이상에서 으뜸이면 the + 최상급 · 짧은 말은 -er/-est · "
     "-e는 -r/-st · 모음+자음은 끝 자음 한 번 더 · -y는 i로 · 긴 말은 more/the most")
