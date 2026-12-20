# 중학영문법 클리어 2 Chapter 7 Unit 1 (부정대명사 I (one, another, other)) → content/grammar/clear2-c07u1.json
# 실전 20 = K2 + A5 + B4 + C3 + M1 + E5 (책 0=K 2문제, A 5문제, B 4문제, C 3문제, 30초 완성 map=M 1문제, 개념 예문=E 5문제)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "one": "one = 앞에서 말한 것과 같은 종류의 단수 하나",
    "ones": "ones = 앞에서 말한 것과 같은 종류의 복수 여러 개",
    "it": "it / them = 앞에서 말한 바로 그 동일한 대상",
    "two": "둘 중 하나와 나머지 하나: one ~, the other ...",
    "three": "셋 중 순서대로: one ~, another ..., the other ...",
    "another": "another = 여러 개 중 또 다른 하나 (another + 단수명사)",
    "others": "some ~, others ... = 몇몇은 ~, 다른 몇몇은 ...",
    "theothers": "some ~, the others ... = 몇몇은 ~, 나머지 모두는 ...",
}

steps = [
 {"tag": "1단계 · 방과 후 교실", "title": "one / ones vs. it / them",
  "html": comic("🎧 방과 후 교실에서 핍과 모모가 이야기를 나눠요", [
      ("🖊️", [(FOX_Q, "I lost my pen! I need to buy a new <b class=\"v\">one</b>.", "l"),
              (PANDA, "Wait, is this your pen? I found <b class=\"r\">it</b> under your desk.", "r")]),
      ("👟", [(FOX, "Thanks! By the way, my gym shoes are too small now. I should get new <b class=\"v\">ones</b>.", "l"),
              (PANDA, "I bought blue shoes yesterday. I'm wearing <b class=\"r\">them</b> today!", "r")]),
    ]) + look("같은 물건 얘기인데 왜 어떤 때는 one/ones, 어떤 때는 it/them을 썼을까?",
      "<b>one / ones</b>는 앞에서 언급된 것과 <b>같은 종류의 불특정한 대상</b>(새 펜 하나, 새 운동화)을 가리켜요. "
      "반면 <b>it / them</b>은 앞에서 말한 <b>바로 그 동일한 대상</b>(내 잃어버린 펜, 어제 산 바로 그 신발)을 가리킵니다.") + rule(
      "<b>one</b> (단수) / <b>ones</b> (복수) = 앞의 명사와 <b>같은 종류</b>의 사물·사람 (a new one, new ones)<br>"
      "<b>it</b> (단수) / <b>them</b> (복수) = 앞에서 언급된 <b>바로 그 동일한</b> 대상<br>"
      "※ <b>it</b> 앞에는 a나 형용사를 붙일 수 없어요. (a new it ❌ → a new one ⭕)"),
  "qs": [q("I left my umbrella on the bus. I have to buy a new ____.", ["one", "it", "ones"], 0,
           "두고 내린 우산과 같은 종류의 새 우산(단수) 하나를 사는 것이므로 <b>one</b>을 씁니다."),
         q("I borrowed a history book from the library, and I finished ____ last night.", ["one", "it", "them"], 1,
           "도서관에서 빌린 바로 그 역사책(단수)을 다 읽은 것이므로 <b>it</b>을 씁니다.")]},
 {"tag": "2단계 · 동아리 간식 시간", "title": "one · another · the other",
  "html": comic("🧁 동아리 모임에서 곰 아저씨가 간식을 나눠 줘요", [
      ("🧃", [(BEAR, "I have two drinks left. <b class=\"v\">One</b> is orange juice, and <b class=\"r\">the other</b> is apple juice.", "l"),
              (FOX, "I'll take the orange one!", "r")]),
      ("🍩", [(BEAR, "And there are three donuts. <b class=\"v\">One</b> is plain, <b class=\"v\">another</b> is chocolate, and <b class=\"r\">the other</b> is green tea.", "l"),
              (PANDA_Q, "Green tea donut? Save <b class=\"r\">the other</b> for me!", "r")]),
    ]) + look("둘일 때와 셋일 때, 마지막에 남는 하나를 부르는 말이 어떻게 같을까?",
      "둘이든 셋이든 <b>정해진 범위에서 마지막으로 딱 하나 남은 것</b>은 항상 <b>the other</b>예요. "
      "셋일 때 가운데 '또 다른 하나'만 <b>another</b>를 씁니다.", PANDA_T) + rule(
      "정해진 범위 안에서 대상을 <b>하나씩</b> 가리킬 때:<br>"
      "• <b>둘 중에서</b>: <b>one</b> (하나) — <b>the other</b> (나머지 남은 하나)<br>"
      "• <b>셋 중에서</b>: <b>one</b> (하나) — <b>another</b> (또 다른 하나) — <b>the other</b> (나머지 남은 하나)"),
  "qs": [q("She has two cousins. One lives in Seoul, and ____ lives in Busan.", ["another", "the other", "other"], 1,
           "사촌 둘 중 한 명은 one, 나머지 남은 한 명은 <b>the other</b>입니다."),
         q("There are three clubs I like. One is art, ____ is coding, and the other is music.", ["another", "other", "the other"], 0,
           "셋 중 첫 번째는 one, 두 번째(또 다른 하나)는 <b>another</b>, 마지막 남은 하나는 the other입니다.")]},
 {"tag": "3단계 · 체육대회와 동아리 투표", "title": "some · others · the others",
  "html": comic("⚽ 체육대회 준비 시간에 핍과 모모가 친구들을 살펴봐요", [
      ("🏃", [(FOX, "There are so many students on the field. <b class=\"v\">Some</b> are running, and <b class=\"v\">others</b> are stretching.", "l"),
              (PANDA, "Right, and a few are just cheering!", "r")]),
      ("🗳️", [(BEAR, "Our club has ten members. <b class=\"v\">Some</b> chose camping, and <b class=\"r\">the others</b> chose a movie night.", "l"),
              (FOX_Q, "So everyone picked one of the two!", "r")]),
    ]) + look("others와 the others에는 'the' 한 글자 차이뿐인데 뜻이 어떻게 다를까?",
      "<b>others</b>는 정해지지 않은 범위에서 <b>다른 몇몇</b>(그 밖에도 더 남을 수 있음)을 뜻해요. "
      "<b>the others</b>는 정해진 전체에서 일부를 뺀 <b>나머지 모두</b>를 뜻합니다.") + rule(
      "여러 대상을 <b>묶어서</b> 가리킬 때 (복수 동사와 함께 사용):<br>"
      "• <b>some ~, others ...</b> = 몇몇은 ~, <b>다른 몇몇은</b> ...<br>"
      "• <b>some ~, the others ...</b> = 몇몇은 ~, <b>나머지 모두는</b> ..."),
  "qs": [q("Some students study in the library, and ____ study at home.", ["another", "others", "the other"], 1,
           "불특정한 학생들 중 '몇몇은 ~, 다른 몇몇은 ...'은 Some ~, <b>others</b> ...입니다."),
         q("(우리 반에 학생이 20명 있다. 몇 명은 버스를 타고, 나머지는 모두 걸어간다.) There are 20 students in my class. Some take the bus, and ____ walk.",
           ["others", "the other", "the others"], 2,
           "정해진 20명 중 '나머지 모두'(복수)를 가리키므로 <b>the others</b>를 씁니다.")]},
 {"tag": "4단계 · 옷가게 쇼핑", "title": "비교 포인트: another vs. the other",
  "html": comic("🧥 주말에 핍과 모모가 옷가게에서 후드티를 골라요", [
      ("👕", [(FOX_T, "Hmm, this hoodie is too big. Do you have <b class=\"v\">another</b> size?", "l"),
              (BEAR, "Sure! Here is a medium size. Or I can show you <b class=\"v\">another</b>.", "r")]),
      ("🎒", [(PANDA, "Look at these two backpacks. One is black, and <b class=\"r\">the other</b> is gray.", "l"),
              (FOX, "Aha! Out of many hoodies it's <b class=\"v\">another</b>, and for the last one of two bags it's <b class=\"r\">the other</b>!", "r")]),
    ]) + look("후드티에는 another, 가방에는 the other를 쓴 이유가 뭘까?",
      "가게에 여러 벌이 있을 때 그중 <b>또 다른 하나</b>는 <b>another</b>예요(<b>another + 단수명사</b>도 가능!). "
      "반면 가방 <b>둘 중 나머지 딱 하나</b>는 정해져 있으므로 <b>the other</b>를 씁니다.", PANDA_T) + rule(
      "<b>another</b> = 여러 대상 중 <b>또 다른 하나</b> (단독 사용 또는 <b>another + 단수명사</b>)<br>"
      "  예) Can you show me <b>another</b>? / The director made <b>another movie</b>.<br>"
      "<b>the other</b> = 둘 또는 정해진 범위에서 <b>나머지 남은 하나</b><br>"
      "  예) I have two bags. One was made in Italy, and <b>the other</b> was made in France."),
  "qs": [q("This cafe is too crowded. Let's find ____ place.", ["another", "the other", "others"], 0,
           "여러 장소 중 '또 다른 한 곳'이고 뒤에 단수명사 place가 오므로 <b>another</b>를 씁니다."),
         q("I have two jackets. One is too thin, and ____ is too heavy.", ["another", "the other", "other"], 1,
           "재킷 둘 중 나머지 남은 하나이므로 <b>the other</b>입니다.")]},
]

BBOX = ["one", "another", "others", "the other"]
final = [
 # 0 (K) 개념 우선 확인
 q("There are two cars. The red ____ is hers.", ["it", "one", "ones"], 1,
   "앞에 나온 car(단수)와 같은 종류이면서 형용사 red의 수식을 받으므로 <b>one</b>을 씁니다. (it 앞에는 red를 못 써요)", "7-1-K1 one", "one"),
 q("I have two pets. One is a cat, and ____ is a dog.", ["another", "other", "the other"], 2,
   "둘 중 하나는 one, 나머지 남은 하나는 <b>the other</b>입니다.", "7-1-K2 the other", "two"),
 # A 괄호 안에서 알맞은 것 고르기
 q("My sneakers are too old. I need new ____.", ["one", "ones"], 1,
   "앞의 sneakers가 복수이므로 같은 종류의 새 운동화는 <b>ones</b>로 받습니다.", "7-1-A1 ones", "ones"),
 q("My uncle bought me a smartwatch. I love ____.", ["one", "it"], 1,
   "삼촌이 사 주신 바로 그 스마트워치(단수)를 가리키므로 <b>it</b>을 씁니다.", "7-1-A2 it", "it"),
 q("Some enjoy outdoor activities, but ____ don't.", ["others", "another"], 0,
   "불특정한 여러 사람 중 '몇몇은 ~, 다른 몇몇은 ...'은 Some ~, <b>others</b> ...로 씁니다.", "7-1-A3 others", "others"),
 q("One of the twins is a girl, and ____ is a boy.", ["another", "the other"], 1,
   "쌍둥이(둘) 중 한 명은 one, 나머지 한 명은 <b>the other</b>입니다.", "7-1-A4 the other", "two"),
 q("There are three rooms in my house. One is my parents', ____ is my brother's, and the other is mine.", ["other", "another"], 1,
   "셋 중 하나는 one, 또 다른 하나는 <b>another</b>, 나머지 하나는 the other입니다.", "7-1-A5 another", "three"),
 # B 〈보기〉에서 골라 쓰기
 q("(이 색은 마음에 안 들어요. 다른 것 하나를 보여 주실래요?) I don't like this color. Can you show me ____?", BBOX, 1,
   "이 색이 마음에 안 들어 여러 색 중 '또 다른 하나'를 보여 달라는 뜻이므로 <b>another</b>입니다.", "7-1-B1 another", "another"),
 q("A: Is there a bank near here?  B: Yes, there's ____ around the corner.", BBOX, 0,
   "앞에서 말한 a bank와 같은 종류(은행 하나)를 받으므로 <b>one</b>을 씁니다.", "7-1-B2 one", "one"),
 q("She can speak two languages. One is French, and ____ is Japanese.", BBOX, 3,
   "두 언어 중 하나는 one, 나머지 하나는 <b>the other</b>입니다.", "7-1-B3 the other", "two"),
 q("Some like action movies, and ____ like horror movies.", BBOX, 2,
   "Some ~, <b>others</b> ... = 몇몇은 ~, 다른 몇몇은 ... (복수 동사 like와 호응)", "7-1-B4 others", "others"),
 # C 우리말에 맞게 문장 완성하기
 q("(그 감독은 작년에 또 다른 영화를 만들었다.) 알맞은 문장은?",
   ["The director made another movie last year.",
    "The director made other movie last year.",
    "The director made another movies last year.",
    "The director made the other movie last year."], 0,
   "'또 다른 영화'는 <b>another + 단수명사</b>로 써서 <b>made another movie</b>가 맞습니다.", "7-1-C1 another movie", "another"),
 q("(내 자전거가 고장 났다. 나는 새것을 하나 사고 싶다.) 알맞은 문장은?",
   ["My bike is broken. I want to buy new one.",
    "My bike is broken. I want to buy a new it.",
    "My bike is broken. I want to buy new ones.",
    "My bike is broken. I want to buy a new one."], 3,
   "단수 bike와 같은 종류의 새것 하나는 관사 a를 붙여 <b>a new one</b>으로 씁니다.", "7-1-C2 a new one", "one"),
 q("(나는 많은 책을 가지고 있다. 몇 권은 만화책이고, 나머지는 모두 소설이다.) 알맞은 문장은?",
   ["I have many books. Some are comic books, and others are novels.",
    "I have many books. Some are comic books, and the other are novels.",
    "I have many books. Some are comic books, and the others are novels.",
    "I have many books. Some are comic books, and the others is novel."], 2,
   "정해진 책들 중 '나머지 모두'는 복수 <b>the others</b>를 쓰고 복수 동사 are를 맞춥니다.", "7-1-C3 the others", "theothers"),
 # M 30초 완성 map
 q("My glasses are broken. I need new ____.", ["one", "ones"], 1,
   "glasses는 복수형이므로 같은 종류의 새 안경은 <b>ones</b>로 받습니다.", "7-1-M1 ones", "ones"),
 # E 책 개념 설명 예문
 q("I lost my phone, but I found ____ under my bed.", ["it", "one", "them"], 0,
   "잃어버렸던 바로 그 휴대폰(단수)을 찾은 것이므로 <b>it</b>을 씁니다.", "7-1-E1 it", "it"),
 q("I bought new sunglasses. I'm wearing ____ today.", ["ones", "it", "them"], 2,
   "새로 산 바로 그 선글라스(복수 sunglasses)를 쓰고 있으므로 <b>them</b>을 씁니다.", "7-1-E2 them", "it"),
 q("There are three flavors. One is vanilla, ____ is chocolate, and the other is strawberry.", ["another", "other", "the other"], 0,
   "셋 중 하나는 one, 또 다른 하나는 <b>another</b>, 마지막 남은 하나는 the other입니다.", "7-1-E3 another", "three"),
 q("(몇 송이는 빨간색이고, 나머지는 모두 흰색이다.) There are eight roses in the vase. Some are red, and ____ are white.",
   ["others", "the others", "the other"], 1,
   "꽃병 속 장미 8송이 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.", "7-1-E4 the others", "theothers"),
 q("I don't like the design of this bag. Can you show me ____?", ["another", "the other"], 0,
   "여러 가방 중 '또 다른 하나'를 보여 달라는 뜻이므로 <b>another</b>를 씁니다.", "7-1-E5 another", "another"),
]

B = Bank("7-1")
b = B.add
# one (5)
b("one", "I forgot my ruler. Can I borrow ____?", ["one", "it", "ones"], 0,
  "특정 내 자가 아니라 같은 종류의 자 하나를 빌리는 것이므로 <b>one</b>을 씁니다.")
b("one", "This notebook is full. I need to buy a new ____.", ["one", "it", "ones"], 0,
  "단수 notebook과 같은 종류의 새것 하나는 a new <b>one</b>으로 씁니다.")
b("one", "A: Is there a bakery near your school?  B: Yes, there's ____ across the street.", ["one", "it", "another"], 0,
  "앞에서 말한 a bakery(불특정 빵집 하나)를 받으므로 <b>one</b>을 씁니다.")
b("one", "Look at those two water bottles. The blue ____ is mine.", ["one", "it", "ones"], 0,
  "단수 water bottle을 받으며 형용사 blue의 수식을 받으므로 <b>one</b>을 씁니다.")
b("one", "I don't have a dictionary, so I want to get ____ soon.", ["one", "it", "ones"], 0,
  "특정한 사전이 아니라 사전 한 권(같은 종류 단수)을 의미하므로 <b>one</b>을 씁니다.")
# ones (5)
b("ones", "My old gloves are too small. I should buy bigger ____.", ["ones", "one", "it"], 0,
  "gloves가 복수이므로 같은 종류의 더 큰 장갑은 bigger <b>ones</b>로 받습니다.")
b("ones", "These scissors don't cut well. Let's buy new ____.", ["ones", "one", "them"], 0,
  "scissors는 복수형이고 새 가위를 사는 것이므로 new <b>ones</b>를 씁니다.")
b("ones", "I like sweet apples more than sour ____.", ["ones", "one", "them"], 0,
  "앞의 복수 명사 apples와 같은 종류를 받으므로 sour <b>ones</b>입니다.")
b("ones", "Those black socks have holes in them. Do you have clean ____?", ["ones", "one", "it"], 0,
  "socks가 복수이므로 깨끗한 양말은 clean <b>ones</b>로 받습니다.")
b("ones", "There are many T-shirts on the shelf. The white ____ are on sale.", ["ones", "one", "them"], 0,
  "복수 T-shirts를 받으며 The white의 수식을 받으므로 <b>ones</b>를 씁니다.")
# it / them (6)
b("it", "My dad gave me a watch for my birthday. I wear ____ every day.", ["it", "one", "them"], 0,
  "아빠가 주신 바로 그 시계(단수)를 가리키므로 <b>it</b>을 씁니다.")
b("it", "I made a paper plane, and my little brother broke ____.", ["it", "one", "ones"], 0,
  "내가 만든 바로 그 종이비행기(단수)이므로 <b>it</b>을 씁니다.")
b("it", "Jenny lent me her favorite comic book, so I must return ____ tomorrow.", ["it", "one", "them"], 0,
  "제니가 빌려준 바로 그 만화책(단수)이므로 <b>it</b>을 씁니다.")
b("it", "I left my keys on the table, and Mom put ____ in my bag.", ["them", "ones", "it"], 0,
  "식탁에 둔 바로 그 열쇠들(복수 keys)을 가리키므로 <b>them</b>을 씁니다.")
b("it", "My friend baked cookies for me. I shared ____ with my family.", ["them", "ones", "it"], 0,
  "친구가 구워 준 바로 그 쿠키들(복수 cookies)이므로 <b>them</b>을 씁니다.")
b("it", "I washed my jeans yesterday, and I'm wearing ____ today.", ["them", "ones", "it"], 0,
  "어제 빤 바로 그 청바지(복수 jeans)를 입고 있으므로 <b>them</b>을 씁니다.")
# two (5)
b("two", "I have two older brothers. One is a doctor, and ____ is a teacher.", ["the other", "another", "other"], 0,
  "둘 중 한 명은 one, 나머지 한 명은 <b>the other</b>입니다.")
b("two", "He bought two concert tickets. One is for him, and ____ is for his sister.", ["the other", "another", "others"], 0,
  "표 두 장 중 하나는 one, 나머지 하나는 <b>the other</b>입니다.")
b("two", "There are two exits in this building. One is in the front, and ____ is in the back.", ["the other", "another", "the others"], 0,
  "출구 둘 중 하나는 one, 나머지 하나(단수)는 <b>the other</b>입니다.")
b("two", "Minho has two hobbies. One is drawing, and ____ is playing chess.", ["the other", "another", "other"], 0,
  "취미 둘 중 하나는 one, 나머지 하나는 <b>the other</b>입니다.")
b("two", "I held two boxes. One was heavy, and ____ was light.", ["the other", "another", "others"], 0,
  "상자 둘 중 하나는 one, 나머지 하나는 <b>the other</b>입니다.")
# three (6)
b("three", "There are three benches in the park. One is wooden, ____ is metal, and the other is stone.", ["another", "other", "the other"], 0,
  "셋 중 하나는 one, 또 다른 하나는 <b>another</b>, 마지막 하나는 the other입니다.")
b("three", "She has three cats. One is white, another is gray, and ____ is black.", ["the other", "another", "others"], 0,
  "셋 중 마지막에 남은 하나는 <b>the other</b>입니다.")
b("three", "I visited three cities in Korea. ____ is Busan, another is Jeonju, and the other is Gyeongju.", ["One", "Another", "Other"], 0,
  "셋을 하나씩 말할 때 첫 번째는 <b>One</b>으로 시작합니다.")
b("three", "There are three doors in the hall. One leads to the gym, ____ leads to the lab, and the other leads to the library.", ["another", "other", "the others"], 0,
  "셋 중 두 번째(또 다른 하나)는 <b>another</b>입니다.")
b("three", "We ordered three pizzas. One was cheese, another was pepperoni, and ____ was potato.", ["the other", "another", "other"], 0,
  "피자 셋 중 마지막 남은 하나는 <b>the other</b>입니다.")
b("three", "I have three classes in the morning. One is math, ____ is English, and the other is science.", ["another", "the other", "others"], 0,
  "수업 셋 중 첫 번째는 one, 또 다른 하나는 <b>another</b>, 나머지 하나는 the other입니다.")
# another (6)
b("another", "This sandwich is delicious! May I have ____?", ["another", "the other", "others"], 0,
  "하나 더(또 다른 하나) 달라는 뜻이므로 <b>another</b>를 씁니다.")
b("another", "I don't like this seat. Can we move to ____?", ["another", "the other", "other"], 0,
  "여러 좌석 중 '또 다른 하나'로 옮기자는 뜻이므로 <b>another</b>입니다.")
b("another", "This pen doesn't write well. Could you give me ____?", ["another", "the other", "other"], 0,
  "여러 펜 중 '또 다른 하나'를 달라는 뜻이므로 <b>another</b>를 씁니다.")
b("another", "She drew ____ picture for the art show.", ["another", "other", "others"], 0,
  "'또 다른 그림 한 점'으로 뒤에 단수명사 picture가 오므로 <b>another</b>입니다.")
b("another", "We missed the bus, so we had to wait for ____ bus.", ["another", "other", "the others"], 0,
  "뒤에 단수명사 bus가 오고 '또 다른(다음) 버스'를 뜻하므로 <b>another</b>입니다.")
b("another", "Let's meet on ____ day. I'm busy this Friday.", ["another", "other", "others"], 0,
  "뒤에 단수명사 day가 오고 '또 다른 날'을 뜻하므로 <b>another</b>를 씁니다.")
# others (5)
b("others", "Some people drink coffee in the morning, and ____ drink tea.", ["others", "another", "the other"], 0,
  "불특정한 사람들 중 '몇몇은 ~, 다른 몇몇은 ...'은 Some ~, <b>others</b> ...입니다.")
b("others", "Some birds fly south in winter, while ____ stay here all year.", ["others", "another", "the other"], 0,
  "Some ~, <b>others</b> ... = 몇몇은 ~, 다른 몇몇은 ... (복수 동사 stay와 호응)")
b("others", "Some students prefer math, and ____ prefer art.", ["others", "another", "other"], 0,
  "불특정한 학생들 중 '다른 몇몇'이므로 복수 대명사 <b>others</b>를 씁니다.")
b("others", "Some dogs are very quiet, but ____ bark a lot.", ["others", "another", "the other"], 0,
  "Some ~, <b>others</b> ... = 몇몇은 ~, 다른 몇몇은 ... (복수 동사 bark)")
b("others", "Some people travel by train, and ____ travel by plane.", ["others", "another", "other"], 0,
  "불특정한 여러 사람 중 '다른 몇몇'은 <b>others</b>로 씁니다.")
# theothers (6)
b("theothers", "(상자에 사과가 열 개 있다. 몇 개는 빨갛고, 나머지는 모두 초록색이다.) There are ten apples in the box. Some are red, and ____ are green.",
  ["the others", "others", "the other"], 0,
  "정해진 10개 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.")
b("theothers", "(우리 동아리에 회원이 12명 있다. 몇 명은 기타를 치고, 나머지는 모두 노래를 부른다.) Our club has twelve members. Some play the guitar, and ____ sing.",
  ["the others", "others", "another"], 0,
  "정해진 12명 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.")
b("theothers", "(책상 위에 카드가 여섯 장 있다. 몇 장은 내 것이고, 나머지는 모두 지민이 것이다.) There are six cards on the desk. Some are mine, and ____ are Jimin's.",
  ["the others", "others", "the other"], 0,
  "정해진 6장 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.")
b("theothers", "(여덟 명의 친구가 파티에 왔다. 몇 명은 일찍 떠났고, 나머지는 모두 끝까지 남았다.) Eight friends came to the party. Some left early, and ____ stayed until the end.",
  ["the others", "others", "the other"], 0,
  "정해진 8명 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.")
b("theothers", "(방에 컴퓨터가 다섯 대 있다. 몇 대는 새것이고, 나머지는 모두 오래됐다.) There are five computers in the room. Some are new, and ____ are old.",
  ["the others", "others", "another"], 0,
  "정해진 5대 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.")
b("theothers", "(봉지에 사탕이 열 개 있다. 몇 개는 레몬 맛이고, 나머지는 모두 포도 맛이다.) There are ten candies in the bag. Some are lemon, and ____ are grape.",
  ["the others", "others", "the other"], 0,
  "정해진 10개 중 '나머지 모두'(복수)이므로 <b>the others</b>를 씁니다.")

save(sys.argv[1], "7-1", "중학영문법 클리어 2 · Chapter 7 Unit 1",
     "중학영문법클리어2.pdf (Google Drive) Chapter 7 Unit 1: 부정대명사 I (one, another, other)",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"같은 종류인가, 바로 그 대상인가? 정해진 범위에서 나머지 전부인가?\"</b>를 따져 보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 같은 종류: 단수 one / 복수 ones · 바로 그 대상: 단수 it / 복수 them · "
     "둘 중: one ~, the other · 셋 중: one ~, another ~, the other · "
     "또 다른 하나: another (+ 단수명사) · 몇몇/다른 몇몇: some ~, others · 몇몇/나머지 모두: some ~, the others")
