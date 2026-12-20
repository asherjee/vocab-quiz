# Galaxy Grammar 2 Unit 3 (Pronouns, 책 p.18~19) → content/grammar/galaxy2-u03.json
# 책 문제 추출: Codex CLI (2026-12-20), Claude 가 책 쪽과 대조. 실전 20 = A6 + B5 + C4 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "subject": "주어(누가?) 자리 → I · you · he · she · it · we · they",
    "object": "동사 뒤(누구를?) 자리 → me · you · him · her · it · us · them",
    "possadj": "my · your · his · her · its · our · their + 명사 (my ball)",
    "posspron": "mine · yours · his · hers · ours · theirs = ~의 것 (혼자 씀)",
    "name": "이름 + 's = 그 사람의 것 (Ryan's shirt → Ryan's)",
    "one": "하나 → this · that (+ is)",
    "many": "여러 개 → these · those (+ are)",
    "nearfar": "가까이 this · these / 멀리 that · those",
}

steps = [
 {"tag": "1단계 · 새 선생님", "title": "I · me / she · her",
  "html": comic("🏫 교실에 새 선생님이 오셨어요", [
      ("👩‍🏫", [(FOX_Q, "Who is <b class=\"v\">she</b>?", "l"), (PANDA, "<b class=\"v\">She</b>'s our new teacher. We like <b class=\"r\">her</b>!", "r")]),
      ("🤝", [(FOX, "<b class=\"v\">I</b> like her too! Does she know <b class=\"r\">me</b>?", "l"), (PANDA, "Yes! She saw <b class=\"r\">us</b>.", "r")]),
    ]) + look("She 는 문장 맨 앞, her 는 like 뒤에 있어요. 왜 다를까?",
      "문장의 <b>주인공(누가?)</b> 자리에는 she, I, we 를 써요. 동사 <b>뒤(누구를?)</b> 자리에는 her, me, us 를 써요.") + rule(
      "주어(누가?): <b>I · you · he · she · it · we · they</b><br>"
      "목적어(누구를?): <b>me · you · him · her · it · us · them</b><br>She knows me. / We know her."),
  "qs": [q("Tom is my friend. ____ is kind.", ["He", "Him"], 0, "문장 맨 앞 주어 자리 → <b>He</b>."),
         q("Where's Mom? I can't see ____.", ["she", "her"], 1, "see 뒤(누구를?) 자리 → <b>her</b>.")]},
 {"tag": "2단계 · 놀이터 공", "title": "my · mine · 이름's",
  "html": comic("⚽ 놀이터에 공이 두 개 있어요", [
      ("⚽", [(PANDA, "Is this <b class=\"v\">your</b> ball?", "l"), (FOX_T, "No. <b class=\"v\">My</b> ball is red.", "r")]),
      ("🔴", [(FOX, "Look! This red ball is <b class=\"r\">mine</b>!", "l")]),
      ("🔵", [(BEAR, "The blue ball is <b class=\"r\">Momo's</b>.", "l"), (PANDA_Q, "Yes! It's <b class=\"r\">mine</b>!", "r")]),
    ]) + look("my ball 과 mine. mine 뒤에는 왜 ball 이 없을까?",
      "my 뒤에는 <b>물건 이름</b>이 꼭 와요(my ball). mine 은 '<b>내 것</b>'이라는 뜻이라 혼자 써요. 이름도 <b>'s</b> 를 붙이면 혼자 쓸 수 있어요(Momo's).") + rule(
      "<b>my · your · his · her · its · our · their</b> + 명사: my ball, their bags<br>"
      "<b>mine · yours · his · hers · ours · theirs</b> = ~의 것 (혼자): It's mine.<br>"
      "이름 + <b>'s</b>: It's Ryan's shirt. → It's Ryan's."),
  "qs": [q("This is ____ bag.", ["my", "mine"], 0, "뒤에 bag(물건 이름)이 있어요 → <b>my</b> bag."),
         q("The pencil is ____.", ["her", "hers"], 1, "뒤에 물건 이름이 없어요. 그녀의 것 → <b>hers</b>.")]},
 {"tag": "3단계 · 곰 아저씨 빵 가게", "title": "this · these",
  "html": comic("🏪 곰 아저씨 빵 가게에 갔어요", [
      ("🍞", [(BEAR, "<b class=\"v\">This</b> bread <b class=\"v\">is</b> fresh.", "l"), (FOX, "Yum!", "r")]),
      ("🍪🍪🍪", [(BEAR, "<b class=\"r\">These</b> cookies <b class=\"r\">are</b> fresh too.", "l"), (PANDA, "I want <b class=\"r\">these</b>!", "r")]),
    ]) + look("빵은 this, 쿠키는 these. 무엇이 다를까?",
      "빵은 <b>하나</b>, 쿠키는 <b>여러 개</b>예요. 하나면 this + is, 여러 개면 these + are 를 써요.") + rule(
      "하나: <b>this · that</b> + is — This is my friend. / This boy is my friend.<br>"
      "여러 개: <b>these · those</b> + are — These are fresh. / These apples are fresh."),
  "qs": [q("____ is my pencil.", ["This", "These"], 0, "연필 하나 + is → <b>This</b>."),
         q("____ shoes are new.", ["This", "These"], 1, "shoes(여러 개) + are → <b>These</b>.")]},
 {"tag": "4단계 · 공원 소풍", "title": "this · that · these · those",
  "html": comic("🧺 공원으로 소풍을 갔어요", [
      ("🥪🍇", [(FOX, "<b class=\"v\">This</b> is my sandwich.", "l"), (PANDA, "<b class=\"v\">These</b> are my grapes.", "r")]),
      ("🌈🐦🐦", [(PANDA_Q, "Look! <b class=\"r\">That</b> is a rainbow!", "l"), (FOX, "And <b class=\"r\">those</b> are birds!", "r")]),
    ]) + look("샌드위치는 this, 무지개는 that. 무엇이 다를까?",
      "샌드위치는 내 손에 있어요(<b>가까이</b>). 무지개는 하늘에 있어요(<b>멀리</b>). 가까우면 this/these, 멀면 that/those 예요.", PANDA_T) + rule(
      "가까이: <b>this</b>(하나) · <b>these</b>(여러 개)<br>"
      "멀리: <b>that</b>(하나) · <b>those</b>(여러 개)<br>That girl is my sister. / Those lights are stars."),
  "qs": [q("Look at the moon up there! ____ is big.", ["This", "That"], 1, "달은 하늘 <b>멀리</b> 있어요 → <b>That</b>."),
         q("I have two apples in my hand. ____ are red.", ["These", "Those"], 0, "내 손에 있는(<b>가까이</b>) 여러 개 → <b>These</b>.")]},
]

final = [
 # A 알맞은 대명사 고르기
 q("Julia isn't at home. ____ is at school.", ["She", "Her"], 0, "문장 맨 앞 주어(누가?) 자리 → <b>She</b>.", "3-A1 She", "subject"),
 q("The grapes are gone. Alan ate ____.", ["they", "them"], 1, "ate 뒤(무엇을?) 자리, 포도 여러 개 → <b>them</b>.", "3-A2 them", "object"),
 q("Let's ask the teacher. She'll help ____.", ["us", "we"], 0, "help 뒤(누구를?) 자리 → <b>us</b>.", "3-A3 us", "object"),
 q("I can't find my phone! I lost ____.", ["it", "them"], 0, "phone 은 하나, lost 뒤 → <b>it</b>.", "3-A4 it", "object"),
 q("My friend is having a party, but ____ am not going.", ["I", "me"], 0, "am 앞 주어(누가?) 자리 → <b>I</b>.", "3-A5 I", "subject"),
 q("Where's Dad in this picture? I don't see ____.", ["her", "him"], 1, "Dad 는 남자, see 뒤 → <b>him</b>.", "3-A6 him", "object"),
 # B 밑줄 친 말을 소유대명사로 (쓰기 → 고르기)
 q("Our classroom is loud. Their classroom is quiet. → ____ is quiet.", ["Their", "Theirs", "They"], 1, "그들의 교실 = 그들의 것 → <b>Theirs</b>. (뒤에 classroom 이 없어요)", "3-B1 Theirs", "posspron"),
 q("His shoes are dirty. Her shoes are clean. → ____ are clean.", ["Her", "Hers", "She"], 1, "그녀의 신발 = 그녀의 것 → <b>Hers</b>.", "3-B2 Hers", "posspron"),
 q("Your birthday is in May. My birthday is in April. → ____ is in April.", ["My", "Mine", "Me"], 1, "내 생일 = 내 것 → <b>Mine</b>.", "3-B3 Mine", "posspron"),
 q("Julia's lunch is hot. Mario's lunch is cold. → ____ is cold.", ["Mario", "Mario's"], 1, "이름은 <b>'s</b> 만 붙이면 '그 사람의 것' → <b>Mario's</b>.", "3-B4 Mario's", "name"),
 q("Your class has ten people. Our class has fifteen. → ____ has fifteen.", ["Our", "Ours", "Us"], 1, "우리 반 = 우리의 것 → <b>Ours</b>.", "3-B5 Ours", "posspron"),
 # C 알맞은 말 고르기
 q("____ is Nora. She's a new student.", ["This", "These"], 0, "Nora 한 명 + is → <b>This</b>.", "3-C1 This", "one"),
 q("____ are cute jeans!", ["Those", "That"], 0, "jeans 는 여럿으로 써요 + are → <b>Those</b>.", "3-C2 Those", "many"),
 q("We need new scissors. ____ are broken.", ["This", "These"], 1, "scissors 는 여럿으로 써요 + are → <b>These</b>.", "3-C3 These", "many"),
 q("My parents aren't here. ____ are Jeffrey's parents.", ["This", "Those"], 1, "부모님 두 분(여러 명) + are → <b>Those</b>.", "3-C5 Those", "many"),
 # D 그림 보고 고르기 (그림 대신 괄호 설명)
 q("(🛫 저 멀리 하늘의 비행기) ____ plane is landing.", ["This", "That"], 1, "비행기가 <b>멀리</b> 있어요 → <b>That</b> plane.", "3-D1 That plane", "nearfar"),
 q("(👓 내가 쓰고 있는 안경) Are ____ glasses too big for me?", ["these", "those"], 0, "내 얼굴에 있는(<b>가까이</b>) 안경 → <b>these</b> glasses.", "3-D2 these glasses", "nearfar"),
 q("(🍕 지금 앉아 있는 식당) We like ____ restaurant.", ["this", "that"], 0, "지금 <b>여기</b> 있는 식당 → <b>this</b> restaurant.", "3-D3 this restaurant", "nearfar"),
 q("(🏛️ 멀리 보이는 건물들) ____ buildings look pretty.", ["These", "Those"], 1, "건물들이 <b>멀리</b> 있어요 → <b>Those</b> buildings.", "3-D4 Those buildings", "nearfar"),
 q("(🎨 지금 내가 그리는 그림) I'm drawing. Do you like ____ picture?", ["this", "that"], 0, "내 앞에 있는(<b>가까이</b>) 그림 → <b>this</b> picture.", "3-D5 this picture", "nearfar"),
]

B = Bank(3)
b = B.add
# subject
b("subject", "Tom is my brother. ____ is nice.", ["He", "Him"], 0, "문장 맨 앞 주어 자리 → <b>He</b>.")
b("subject", "Mina is my sister. ____ sings well.", ["She", "Her"], 0, "문장 맨 앞 주어 자리 → <b>She</b>.")
b("subject", "____ like pizza.", ["I", "Me"], 0, "주어(누가?) 자리 → <b>I</b>.")
b("subject", "Ann and Ben are here. ____ are happy.", ["They", "Them"], 0, "두 사람, 주어 자리 → <b>They</b>.")
b("subject", "Dad and I go to the park. ____ play soccer.", ["We", "Us"], 0, "아빠와 나 = 우리, 주어 자리 → <b>We</b>.")
b("subject", "My cat is black. ____ is cute.", ["It", "Them"], 0, "고양이 한 마리, 주어 자리 → <b>It</b>.")
# object
b("object", "I'm here! Can you see ____?", ["me", "I"], 0, "see 뒤(누구를?) 자리 → <b>me</b>.")
b("object", "Sam is sad. Let's help ____.", ["him", "he"], 0, "help 뒤(누구를?) 자리 → <b>him</b>.")
b("object", "Where is Grandma? I can't find ____.", ["her", "she"], 0, "find 뒤(누구를?) 자리 → <b>her</b>.")
b("object", "These cookies are good. I like ____.", ["them", "they"], 0, "like 뒤, 쿠키 여러 개 → <b>them</b>.")
b("object", "We are lost. Can you help ____?", ["us", "we"], 0, "help 뒤(누구를?) 자리 → <b>us</b>.")
b("object", "I have a new toy. I love ____.", ["it", "they"], 0, "장난감 하나, love 뒤 → <b>it</b>.")
# possadj
b("possadj", "I have a bike. ____ bike is red.", ["My", "Mine"], 0, "뒤에 bike(물건 이름)가 있어요 → <b>My</b> bike.")
b("possadj", "Tom has a dog. ____ dog is big.", ["His", "He"], 0, "Tom 의 개 → <b>His</b> dog.")
b("possadj", "We love ____ teacher.", ["our", "ours"], 0, "뒤에 teacher 가 있어요 → <b>our</b> teacher.")
b("possadj", "The kids clean ____ room.", ["their", "theirs"], 0, "뒤에 room 이 있어요 → <b>their</b> room.")
b("possadj", "The bird is in ____ nest.", ["its", "it"], 0, "새의 둥지 → <b>its</b> nest.")
# posspron
b("posspron", "This pencil is ____.", ["mine", "my"], 0, "뒤에 물건 이름이 없어요. 내 것 → <b>mine</b>.")
b("posspron", "Is this bag ____, Mina?", ["yours", "your"], 0, "뒤에 물건 이름이 없어요. 너의 것 → <b>yours</b>.")
b("posspron", "The red cap is Sam's. It's ____.", ["his", "him"], 0, "Sam(남자)의 것 → <b>his</b>.")
b("posspron", "That doll is Amy's. It's ____.", ["hers", "her"], 0, "Amy(여자)의 것 → <b>hers</b>.")
b("posspron", "We live here. This house is ____.", ["ours", "our"], 0, "우리의 것 → <b>ours</b>.")
b("posspron", "The kids have balls. The balls are ____.", ["theirs", "their"], 0, "그들의 것 → <b>theirs</b>.")
# name
b("name", "It's Jake's bag. → It's ____.", ["Jake's", "Jake"], 0, "이름 + <b>'s</b> = 그 사람의 것 → <b>Jake's</b>.")
b("name", "Lily has a new hat. The hat is ____.", ["Lily's", "Lily"], 0, "Lily 의 것 → <b>Lily's</b>.")
b("name", "That is ____ cat.", ["Mia's", "Mia"], 0, "Mia 의 고양이 → <b>Mia's</b> cat.")
b("name", "Is this pen ____?", ["Tom's", "Tom"], 0, "Tom 의 것 → <b>Tom's</b>.")
# one
b("one", "____ is my brother.", ["This", "These"], 0, "형(한 명) + is → <b>This</b>.")
b("one", "____ is a big tree.", ["That", "Those"], 0, "나무 하나 + is → <b>That</b>.")
b("one", "____ book is fun.", ["This", "These"], 0, "book(하나) → <b>This</b> book.")
b("one", "____ girl is my friend.", ["That", "Those"], 0, "girl(한 명) → <b>That</b> girl.")
b("one", "Is ____ your cup?", ["this", "these"], 0, "cup(하나) + is → <b>this</b>.")
# many
b("many", "____ are my shoes.", ["These", "This"], 0, "shoes(여러 개) + are → <b>These</b>.")
b("many", "____ are birds.", ["Those", "That"], 0, "birds(여러 마리) + are → <b>Those</b>.")
b("many", "____ apples are sweet.", ["These", "This"], 0, "apples(여러 개) → <b>These</b> apples.")
b("many", "____ boys are my friends.", ["Those", "That"], 0, "boys(여러 명) → <b>Those</b> boys.")
b("many", "Are ____ your socks?", ["these", "this"], 0, "socks(여러 개) + are → <b>these</b>.")
b("many", "____ cookies are for you.", ["These", "This"], 0, "cookies(여러 개) → <b>These</b> cookies.")
# nearfar
b("nearfar", "Look at the bird up there! ____ bird is pretty.", ["That", "This"], 0, "새가 저 위 <b>멀리</b> 있어요 → <b>That</b> bird.")
b("nearfar", "I'm holding a cup. ____ cup is hot.", ["This", "That"], 0, "내 손에 있는(<b>가까이</b>) 컵 → <b>This</b> cup.")
b("nearfar", "Look at the stars in the sky! ____ are pretty.", ["Those", "These"], 0, "하늘의 별들은 <b>멀리</b> 있어요 → <b>Those</b>.")
b("nearfar", "I'm wearing new shoes. ____ shoes are nice.", ["These", "Those"], 0, "내 발에 있는(<b>가까이</b>) 신발 → <b>These</b> shoes.")
b("nearfar", "Come in. ____ is my room.", ["This", "That"], 0, "지금 <b>여기</b> 있는 방 → <b>This</b>.")
b("nearfar", "Do you see the house over there? ____ is my house.", ["That", "This"], 0, "저기(<b>멀리</b>) 있는 집 → <b>That</b>.")

save(sys.argv[1], 3, "Galaxy Grammar 2 · Unit 3",
     "grammer galaxy2.pdf (Google Drive) Unit 3: Pronouns",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"누가? 누구를? 누구 것? 하나? 여러 개? 가까이? 멀리?\"</b> 중 무엇인지 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 주어 I·he·she·we·they / 목적어 me·him·her·us·them · my + 명사, mine 은 혼자 · 이름's = 그 사람 것 · "
     "하나 this·that + is / 여러 개 these·those + are · 가까이 this·these, 멀리 that·those")
