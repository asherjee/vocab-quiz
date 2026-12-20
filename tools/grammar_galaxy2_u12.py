# Galaxy Grammar 2 Unit 12 (Linking Verbs and Adjectives) → content/grammar/galaxy2-u12.json
# 책 문제 추출본과 원본 p.54~55 대조. 실전 20 = A5 + B5 + C6 + D4
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "be": "be동사 뒤의 형용사는 주어의 상태를 설명",
    "feel": "feel + 형용사 = ~하게 느껴지다",
    "look": "look + 형용사 = ~하게 보이다",
    "smell": "smell + 형용사 = ~한 냄새가 나다",
    "sound": "sound + 형용사 = ~하게 들리다",
    "taste": "taste + 형용사 = ~한 맛이 나다",
    "linking": "연결동사는 주어와 주어를 설명하는 형용사를 연결",
    "action": "동작동사는 주어가 하는 행동을 나타내며 목적어나 부사가 뒤에 옴",
}

steps = [
 {"tag": "1단계 · 학교 발표", "title": "연결동사 + 형용사",
  "html": comic("🏫 핍과 모모가 발표를 준비해요", [
      ("🎤", [(PANDA_Q, "I <b class=\"v\">am</b> nervous.", "l"), (FOX, "Your idea <b class=\"v\">is</b> great!", "r")]),
      ("🌟", [(PANDA, "Now I <b class=\"r\">feel</b> happy!", "l"), (BEAR, "You are ready.", "r")]),
    ]) + look("am nervous, is great, feel happy에서 동사 뒤에는 어떤 말이 왔을까?",
      "nervous, great, happy는 모두 <b>형용사</b>예요. 주어가 어떤 상태인지 설명해요.") + rule(
      "형용사는 사람이나 사물의 모습을 설명해요: a <b>happy</b> boy, a <b>tall</b> tree<br>"
      "<b>연결동사 + 형용사</b>: Momo is happy. · Momo feels happy.<br>연결동사는 주어와 주어의 설명을 이어 줘요."),
  "qs": [q("The sky is ____.", ["blue", "bluely"], 0, "be동사 is 뒤에서 하늘을 설명하는 <b>blue</b>가 와요."),
         q("I feel ____ today.", ["glad", "gladly"], 0, "feel 뒤에서 나의 상태를 설명하는 형용사 <b>glad</b>가 와요.")]},
 {"tag": "2단계 · 옷 가게", "title": "feel · look",
  "html": comic("🧥 곰 아저씨의 옷 가게예요", [
      ("🧣", [(FOX, "This scarf <b class=\"v\">feels</b> soft.", "l"), (PANDA, "It <b class=\"v\">looks</b> nice, too!", "r")]),
      ("👒", [(BEAR, "This hat <b class=\"r\">looks</b> funny.", "l"), (FOX_Q, "Ha! It feels warm.", "r")]),
    ]) + look("손으로 알게 된 soft와 눈으로 알게 된 nice 앞에는 각각 어떤 동사를 썼을까?",
      "만져서 느끼면 <b>feel</b>, 눈으로 보이는 모습이면 <b>look</b>을 써요.", PANDA_T) + rule(
      "<b>feel + 형용사</b> = ~하게 느껴지다: The scarf feels soft.<br>"
      "<b>look + 형용사</b> = ~하게 보이다: The hat looks funny."),
  "qs": [q("The blanket ____ warm.", ["feels", "sounds"], 0, "담요를 만져서 느껴요 → <b>feels</b> warm."),
         q("The new bike ____ cool.", ["looks", "tastes"], 0, "자전거의 보이는 모습 → <b>looks</b> cool.")]},
 {"tag": "3단계 · 간식 시간", "title": "smell · sound · taste",
  "html": comic("🥪 소풍에서 간식을 먹어요", [
      ("🍞", [(FOX, "The bread <b class=\"v\">smells</b> good!", "l"), (PANDA, "It <b class=\"v\">tastes</b> sweet.", "r")]),
      ("🎵", [(BEAR, "The music <b class=\"r\">sounds</b> great.", "l"), (FOX, "What a nice picnic!", "r")]),
    ]) + look("코, 귀, 혀로 알게 된 느낌을 말할 때 어떤 동사를 썼을까?",
      "코로 맡으면 <b>smell</b>, 귀로 들으면 <b>sound</b>, 혀로 맛보면 <b>taste</b>예요.") + rule(
      "<b>smell + 형용사</b> = ~한 냄새가 나다<br><b>sound + 형용사</b> = ~하게 들리다<br>"
      "<b>taste + 형용사</b> = ~한 맛이 나다: smells good · sounds great · tastes sweet"),
  "qs": [q("The song ____ beautiful.", ["sounds", "smells"], 0, "노래는 귀로 들어요 → <b>sounds</b> beautiful."),
         q("The lemon ____ sour.", ["tastes", "looks at"], 0, "레몬의 맛 → <b>tastes</b> sour.")]},
 {"tag": "4단계 · 같은 동사의 두 얼굴", "title": "연결동사 vs. 동작동사",
  "html": comic("🌷 공원에서 꽃을 만났어요", [
      ("🌷", [(PANDA, "The flowers <b class=\"v\">smell</b> nice.", "l"), (FOX, "I <b class=\"r\">smell</b> the flowers.", "r")]),
      ("🍰", [(BEAR, "The cake <b class=\"v\">tastes</b> good.", "l"), (FOX_Q, "Can I <b class=\"r\">taste</b> the cake?", "r")]),
    ]) + look("smell nice와 smell the flowers에서 smell의 일이 어떻게 다를까?",
      "smell nice는 꽃을 <b>설명</b>해서 연결동사예요. smell the flowers는 핍이 냄새를 <b>맡는 행동</b>이라 동작동사예요.", FOX_T) + rule(
      "<b>연결동사 + 형용사</b>: The flowers smell <b>nice</b>. (꽃의 상태)<br>"
      "<b>동작동사 + 목적어/부사</b>: I smell <b>the flowers</b>. · She sings <b>happily</b>.<br>"
      "feel, look, smell, taste도 문장에 따라 연결동사와 동작동사 둘 다 될 수 있어요."),
  "qs": [q("The puppy smelled the socks. — smelled는?", ["Linking verb", "Action verb"], 1, "강아지가 양말 냄새를 <b>맡는 행동</b> → Action verb."),
         q("The socks smelled bad. — smelled는?", ["Linking verb", "Action verb"], 0, "bad가 양말의 상태를 설명해요 → <b>Linking verb</b>.")]},
]

final = [
 # A 알맞은 연결동사 고르기
 q("The music ____ great.", ["tastes", "sounds"], 1, "음악은 귀로 들어요 → <b>sounds</b> great.", "12-A1 sounds", "sound"),
 q("The soup ____ delicious.", ["feels", "tastes"], 1, "수프의 맛을 말해요 → <b>tastes</b> delicious.", "12-A2 tastes", "taste"),
 q("The rose ____ sweet.", ["smells", "feels"], 0, "장미의 냄새를 말해요 → <b>smells</b> sweet.", "12-A3 smells", "smell"),
 q("This pillow ____ soft.", ["feels", "sounds"], 0, "베개의 촉감을 말해요 → <b>feels</b> soft.", "12-A4 feels", "feel"),
 q("The earth ____ round.", ["feels", "is"], 1, "지구가 둥글다는 사실은 be동사 <b>is</b>로 연결해요.", "12-A6 is round", "be"),
 # B 문장 짝 맞추기 + 알맞은 형용사
 q("Let’s watch this movie. → ____", ["The movie looks exciting.", "It smells bad.", "You sound so tired."], 0, "보자고 권할 만큼 영화가 재미있어 보여요 → The movie looks <b>exciting</b>.", "12-B1 exciting", "look"),
 q("Don’t drink the milk. → ____", ["I felt so lucky.", "It smells bad.", "It looks interesting."], 1, "마시면 안 되는 우유는 냄새가 나빠요 → It smells <b>bad</b>.", "12-B2 smells bad", "smell"),
 q("I can’t eat any more. → ____", ["The soup tastes salty.", "The movie looks exciting.", "I felt so lucky."], 0, "수프 맛이 너무 짜요 → The soup tastes <b>salty</b>.", "12-B3 tastes salty", "taste"),
 q("I passed the exam. → ____", ["You sound so tired.", "It smells bad.", "I felt so lucky."], 2, "시험에 합격해서 운이 좋다고 느꼈어요 → I felt so <b>lucky</b>.", "12-B4 felt lucky", "feel"),
 q("Are you OK? → ____", ["You sound so tired.", "The soup tastes delicious.", "It looks interesting."], 0, "목소리가 아주 피곤하게 들려요 → You sound so <b>tired</b>.", "12-B5 sounds tired", "sound"),
 # C 연결동사와 동작동사 구별
 q("The puppy smelled the socks. — smelled는?", ["Linking verb", "Action verb"], 1, "강아지가 양말 냄새를 맡는 <b>행동</b> → Action verb.", "12-C1 smelled socks", "action"),
 q("The pasta looked delicious. — looked는?", ["Linking verb", "Action verb"], 0, "delicious가 파스타를 설명해요 → <b>Linking verb</b>.", "12-C2 looked delicious", "linking"),
 q("The dirty socks smelled bad. — smelled는?", ["Linking verb", "Action verb"], 0, "bad가 양말을 설명해요 → <b>Linking verb</b>.", "12-C3 smelled bad", "linking"),
 q("I tasted my mom’s coffee. — tasted는?", ["Linking verb", "Action verb"], 1, "내가 커피 맛을 보는 <b>행동</b> → Action verb.", "12-C4 tasted coffee", "action"),
 q("The hungry kid looked at the pasta. — looked는?", ["Linking verb", "Action verb"], 1, "looked at은 파스타를 바라본 <b>행동</b> → Action verb.", "12-C5 looked at", "action"),
 q("The coffee tasted sweet. — tasted는?", ["Linking verb", "Action verb"], 0, "sweet가 커피의 맛을 설명해요 → <b>Linking verb</b>.", "12-C6 tasted sweet", "linking"),
 # D 그림과 단어 상자로 빈칸 완성
 # D1~D3 은 그림을 봐야 답이 하나로 정해져서 빼고 A5·A7·B6 으로 대신함 (D4 Pet the dog 은 답이 하나라 남김)
 q("My brother ____ nice today.", ["sounds", "looks"], 1, "오늘 보기에 멋져 보여요 → <b>looks</b> nice.", "12-A5 looks nice", "look"),
 q("The new bicycle ____ expensive.", ["looks", "feels"], 0, "보기에 비싸 보여요 → <b>looks</b> expensive.", "12-A7 looks expensive", "look"),
 q("Let's visit the new museum. → ____", ["The movie looks exciting.", "It looks interesting.", "It smells bad."], 1, "새 박물관은 <b>재미있어 보여요</b> → It looks interesting.", "12-B6 looks interesting", "look"),
 q("Pet ____. It feels ____.", ["the pancakes; delicious", "the dog; soft", "the noodles; great"], 1, "개를 쓰다듬으니 부드러워요 → <b>the dog; soft</b>.", "12-D4 dog", "feel"),
]

B = Bank(12)
b = B.add
# be + adjective
b("be", "The sky is ____ today.", ["clear", "clearly"], 0, "is 뒤에서 하늘을 설명하는 형용사 <b>clear</b>가 와요.")
b("be", "My hands are ____.", ["cold", "coldly"], 0, "are 뒤에서 손의 상태를 설명해요 → <b>cold</b>.")
b("be", "The little cat is ____.", ["cute", "cutely"], 0, "is 뒤에서 고양이를 설명하는 형용사 <b>cute</b>가 와요.")
b("be", "We are ____ now.", ["ready", "readily"], 0, "are 뒤에서 우리의 상태를 설명해요 → <b>ready</b>.")
# feel + adjective
b("feel", "This towel feels ____.", ["soft", "softly"], 0, "feel 뒤에는 촉감을 설명하는 형용사 <b>soft</b>가 와요.")
b("feel", "The water feels ____.", ["cold", "coldly"], 0, "물의 느낌을 설명해요 → feels <b>cold</b>.")
b("feel", "I feel ____ after the game.", ["tired", "tiredly"], 0, "나의 상태를 설명하는 형용사 <b>tired</b>가 와요.")
b("feel", "The puppy's fur feels ____.", ["smooth", "smoothly"], 0, "털의 촉감을 설명해요 → feels <b>smooth</b>.")
b("feel", "Mina felt ____ about the test.", ["nervous", "nervously"], 0, "felt 뒤에서 Mina의 상태를 설명해요 → <b>nervous</b>.")
# look + adjective
b("look", "Your new hat looks ____.", ["nice", "nicely"], 0, "모자의 보이는 모습을 설명해요 → looks <b>nice</b>.")
b("look", "The clouds look ____.", ["dark", "darkly"], 0, "구름의 보이는 모습을 설명해요 → look <b>dark</b>.")
b("look", "That cake looks ____.", ["delicious", "deliciously"], 0, "케이크가 맛있어 보여요 → looks <b>delicious</b>.")
b("look", "The baby looks ____.", ["sleepy", "sleepily"], 0, "아기의 상태를 설명하는 형용사 <b>sleepy</b>가 와요.")
b("look", "These shoes look ____.", ["new", "newly"], 0, "신발의 모습을 설명해요 → look <b>new</b>.")
b("look", "Dad looks ____ today.", ["happy", "happily"], 0, "Dad의 표정을 설명해요 → looks <b>happy</b>.")
b("look", "The old house looks ____.", ["scary", "scarily"], 0, "집이 무섭게 보여요 → looks <b>scary</b>.")
# smell + adjective
b("smell", "The cookies smell ____.", ["good", "well"], 0, "쿠키의 냄새를 설명하는 형용사 <b>good</b>가 와요.")
b("smell", "This soap smells ____.", ["sweet", "sweetly"], 0, "비누에서 달콤한 냄새가 나요 → smells <b>sweet</b>.")
b("smell", "The trash smells ____.", ["bad", "badly"], 0, "쓰레기의 냄새를 설명해요 → smells <b>bad</b>.")
b("smell", "The flowers smell ____.", ["nice", "nicely"], 0, "꽃의 냄새를 설명하는 형용사 <b>nice</b>가 와요.")
b("smell", "The bread smells ____.", ["fresh", "freshly"], 0, "빵의 냄새를 설명해요 → smells <b>fresh</b>.")
b("smell", "These socks smell ____.", ["terrible", "terribly"], 0, "양말의 냄새를 설명하는 형용사 <b>terrible</b>이 와요.")
# sound + adjective
b("sound", "The song sounds ____.", ["beautiful", "beautifully"], 0, "노래가 어떻게 들리는지 설명해요 → sounds <b>beautiful</b>.")
b("sound", "Your plan sounds ____.", ["great", "greatly"], 0, "계획이 아주 좋게 들려요 → sounds <b>great</b>.")
b("sound", "The baby sounds ____.", ["hungry", "hungrily"], 0, "아기의 상태를 설명해요 → sounds <b>hungry</b>.")
b("sound", "That story sounds ____.", ["funny", "funnily"], 0, "이야기가 재미있게 들려요 → sounds <b>funny</b>.")
b("sound", "You sound ____ today.", ["tired", "tiredly"], 0, "목소리로 알게 된 상태 → sound <b>tired</b>.")
# taste + adjective
b("taste", "The apple tastes ____.", ["sweet", "sweetly"], 0, "사과의 맛을 설명해요 → tastes <b>sweet</b>.")
b("taste", "This lemon tastes ____.", ["sour", "sourly"], 0, "레몬의 맛을 설명하는 형용사 <b>sour</b>가 와요.")
b("taste", "The soup tastes ____.", ["salty", "saltily"], 0, "수프의 맛을 설명해요 → tastes <b>salty</b>.")
b("taste", "The milk tastes ____.", ["strange", "strangely"], 0, "우유의 맛을 설명하는 형용사 <b>strange</b>가 와요.")
b("taste", "These grapes taste ____.", ["good", "well"], 0, "포도의 맛을 설명하는 형용사 <b>good</b>가 와요.")
b("taste", "The candy tastes ____.", ["delicious", "deliciously"], 0, "사탕의 맛을 설명해요 → tastes <b>delicious</b>.")
# linking verb
b("linking", "The bread smells fresh. — smells는?", ["Linking verb", "Action verb"], 0, "fresh가 빵을 설명해요 → <b>Linking verb</b>.")
b("linking", "The ice feels cold. — feels는?", ["Linking verb", "Action verb"], 0, "cold가 얼음을 설명해요 → <b>Linking verb</b>.")
b("linking", "The music sounds soft. — sounds는?", ["Linking verb", "Action verb"], 0, "soft가 음악을 설명해요 → <b>Linking verb</b>.")
b("linking", "The lemon tastes sour. — tastes는?", ["Linking verb", "Action verb"], 0, "sour가 레몬을 설명해요 → <b>Linking verb</b>.")
b("linking", "The boy looks sleepy. — looks는?", ["Linking verb", "Action verb"], 0, "sleepy가 소년의 상태를 설명해요 → <b>Linking verb</b>.")
# action verb
b("action", "Jina looked at the map. — looked는?", ["Linking verb", "Action verb"], 1, "지도를 바라본 <b>행동</b> → Action verb.")
b("action", "I smelled the flower. — smelled는?", ["Linking verb", "Action verb"], 1, "꽃 냄새를 맡은 <b>행동</b> → Action verb.")
b("action", "Ben tasted the soup. — tasted는?", ["Linking verb", "Action verb"], 1, "수프 맛을 본 <b>행동</b> → Action verb.")
b("action", "She sings ____.", ["happy", "happily"], 1, "sings는 행동이므로 어떻게 노래하는지 부사 <b>happily</b>가 설명해요.")
b("action", "The puppy ran ____.", ["quick", "quickly"], 1, "ran은 행동이므로 부사 <b>quickly</b>가 설명해요.")
b("action", "Momo opened ____.", ["the box", "excited"], 0, "opened는 행동이고, 무엇을 열었는지 목적어 <b>the box</b>가 와요.")

save(sys.argv[1], 12, "Galaxy Grammar 2 · Unit 12",
     "grammer galaxy2.pdf (Google Drive) Unit 12: Linking Verbs and Adjectives",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 동사가 주어의 상태를 <b>이어 주는지</b>, 주어가 하는 <b>행동</b>인지 살펴보세요. 연결동사 뒤에는 주어를 설명하는 형용사가 와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · be, feel, look, smell, sound, taste 뒤의 형용사는 주어를 설명해요 · "
     "연결동사 + 형용사 · 동작동사 + 목적어/부사 · 같은 feel, look, smell, taste도 문장에 따라 두 역할을 할 수 있어요")
