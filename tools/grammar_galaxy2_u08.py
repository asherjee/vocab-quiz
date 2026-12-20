# Galaxy Grammar 2 Unit 8 (Future, 책 p.38~39) → content/grammar/galaxy2-u08.json
# 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T

CONCEPTS = {
    "will": "will + 동사원형으로 미래 말하기",
    "goingto": "am/is/are going to + 동사원형으로 미래 말하기",
    "willneg": "will not (= won't) + 동사원형으로 미래 부정하기",
    "goingneg": "am/is/are not going to + 동사원형으로 미래 부정하기",
    "future": "will/be going to와 미래 시간 표현으로 미래 문장 알아보기",
    "willq": "Will + 주어 + 동사원형 ...?",
    "goingq": "Am/Are/Is + 주어 + going to + 동사원형 ...?",
    "willans": "Will 질문에는 will/won't로 짧게 대답하기",
    "goingans": "be going to 질문에는 am/is/are로 짧게 대답하기",
}

steps = [
 {"tag": "1단계 · 소풍 약속", "title": "will / be going to",
  "html": comic("🧺 핍과 모모가 소풍을 준비해요", [
      ("☀️", [(PANDA, "We're <b class=\"v\">going to</b> have a picnic tomorrow!", "l"), (FOX, "Great! <b class=\"r\">I'll</b> bring juice.", "r")]),
      ("🥪", [(PANDA, "Momo <b class=\"v\">is going to</b> make sandwiches.", "l"), (BEAR, "I <b class=\"r\">will</b> bring a big mat.", "r")]),
    ]) + look("will 뒤와 going to 뒤에는 동사가 어떤 모습으로 올까?",
      "둘 다 <b>동사원형</b>이 와요. will bring, going to have처럼 동사에 -s나 to를 더 붙이지 않아요.") + rule(
      "<b>will + 동사원형</b>: I will help. (= I'll help.)<br>"
      "<b>am/is/are going to + 동사원형</b>: I am / He is / They are going to help.<br>"
      "tomorrow, next month, later 같은 말은 미래를 알려 줘요."),
  "qs": [q("She ____ going to make a cake.", ["is", "are"], 0, "She와 짝인 be동사는 <b>is</b>."),
         q("We will ____ soccer tomorrow.", ["play", "to play"], 0, "will 뒤에는 <b>동사원형 play</b>가 와요.")]},
 {"tag": "2단계 · 비 오는 날", "title": "will not / not going to",
  "html": comic("🌧️ 소풍 날에 비가 와요", [
      ("☔", [(FOX_Q, "Oh no! We <b class=\"v\">won't</b> play outside.", "l"), (PANDA_Q, "I <b class=\"r\">am not going to</b> ride my bike.", "r")]),
      ("🏠", [(BEAR, "The rain <b class=\"v\">will not</b> stop soon.", "l"), (FOX, "Then we are <b class=\"r\">not going to</b> get wet!", "r")]),
    ]) + look("won't와 not going to는 문장에서 무엇을 뜻할까?",
      "앞으로 그 일을 <b>하지 않을 것</b>이라는 뜻이에요. won't는 will not을 줄인 말이에요.", FOX_T) + rule(
      "<b>will not (= won't) + 동사원형</b>: He won't come.<br>"
      "<b>am/is/are + not going to + 동사원형</b>: They are not going to come.<br>not은 be동사 바로 뒤에 놓아요."),
  "qs": [q("The test ____ be hard.", ["won't", "isn't"], 0, "뒤에 be가 있으므로 <b>won't be</b>가 맞아요."),
         q("They ____ going to stay home.", ["aren't", "isn't"], 0, "They와 짝인 부정형은 <b>aren't</b>.")]},
 {"tag": "3단계 · 놀이터 계획", "title": "미래의 Yes/No 질문",
  "html": comic("🛝 비가 그치고 놀이터에 가요", [
      ("⚽", [(FOX, "<b class=\"v\">Will you play</b> soccer later?", "l"), (PANDA, "Sure!", "r")]),
      ("🎠", [(PANDA, "<b class=\"r\">Is Pip going to ride</b> this?", "l"), (FOX_Q, "It looks fast!", "r")]),
    ]) + look("평서문의 you will, Pip is는 질문에서 어떤 순서로 바뀌었을까?",
      "질문에서는 <b>Will</b>이나 <b>Am/Are/Is</b>가 주어보다 앞으로 가요.") + rule(
      "<b>Will + 주어 + 동사원형 ...?</b>: Will you study tonight?<br>"
      "<b>Am/Are/Is + 주어 + going to + 동사원형 ...?</b>: Is he going to study tonight?"),
  "qs": [q("____ she help us later?", ["Will", "Is"], 0, "뒤에 동사원형 help가 바로 오므로 <b>Will</b>."),
         q("____ they going to swim?", ["Are", "Will"], 0, "they going to 앞에는 <b>Are</b>가 와요.")]},
 {"tag": "4단계 · 곰 아저씨의 질문", "title": "Yes/No 짧은 대답",
  "html": comic("🏪 곰 아저씨가 내일 계획을 물어요", [
      ("🧹", [(BEAR, "<b class=\"v\">Will</b> you help me tomorrow?", "l"), (FOX, "Yes, I <b class=\"v\">will</b>.", "r")]),
      ("📦", [(BEAR, "<b class=\"r\">Are</b> you going to move these boxes?", "l"), (PANDA, "No, I <b class=\"r\">am not</b>.", "r")]),
    ]) + look("질문에 나온 Will과 Are는 짧은 대답에서 어떻게 쓰였을까?",
      "질문의 첫 말을 그대로 맞춰요. Will 질문에는 will/won't, be going to 질문에는 am/is/are를 써요.") + rule(
      "Will she come? → Yes, she <b>will</b>. / No, she <b>won't</b>.<br>"
      "Are they going to come? → Yes, they <b>are</b>. / No, they <b>aren't</b>."),
  "qs": [q("Will Tom join us? — Yes, he ____.", ["will", "is"], 0, "Will 질문에는 <b>will</b>로 대답해요."),
         q("Is Mina going to sing? — No, she ____.", ["won't", "isn't"], 1, "Is ... going to 질문에는 <b>isn't</b>로 대답해요.")]},
]

final = [
 # A 미래 문장 확인하기
 q("미래 이야기일까? Our team will lose the game.", ["미래 ✓", "미래 아님"], 0, "<b>will lose</b>가 미래를 나타내므로 ✓ 해요.", "8-A1 will lose", "will"),
 q("미래 이야기일까? Lee is going to arrive late.", ["미래 ✓", "미래 아님"], 0, "<b>is going to arrive</b>가 미래를 나타내므로 ✓ 해요.", "8-A2 going to arrive", "goingto"),
 q("미래 이야기일까? We go to the park on Saturdays.", ["미래 ✓", "미래 아님"], 1, "토요일마다 하는 일을 나타내는 현재 문장이므로 <b>No check</b>.", "8-A3 Saturdays", "future"),
 q("미래 이야기일까? You're walking too fast!", ["미래 ✓", "미래 아님"], 1, "지금 걷고 있는 일을 나타내므로 미래가 아니에요: <b>No check</b>.", "8-A5 walking", "future"),
 q("미래 이야기일까? I'm not going to sleep late tomorrow.", ["미래 ✓", "미래 아님"], 0, "<b>am not going to sleep</b>이 미래의 부정을 나타내므로 ✓ 해요.", "8-A6 not going", "goingneg"),
 # B 알맞은 말 고르기
 q("The rain will ____ soon.", ["stop", "to stop"], 0, "will 뒤에는 동사원형 <b>stop</b>이 와요.", "8-B1 stop", "will"),
 q("The stores ____ going to be open on Saturday.", ["aren't", "isn't"], 0, "The stores는 여러 곳이므로 <b>aren't</b> going to.", "8-B2 aren't", "goingneg"),
 q("I'm going ____ an artist.", ["become", "to become"], 1, "be going <b>to become</b> 순서로 써요.", "8-B3 to become", "goingto"),
 q("The test ____ be easy.", ["won't", "isn't"], 0, "will not의 줄임말 <b>won't</b> 뒤에 be를 써요.", "8-B4 won't", "willneg"),
 q("Q: What do you want to drink? A: Hmm, ____ have water.", ["I'll", "I'll be"], 0, "will 뒤에는 have가 바로 와요: <b>I'll</b> have water.", "8-B6 I'll", "will"),
 # C 미래 Yes/No 질문
 q("____ you going to sit here?", ["Will", "Are"], 1, "be going to 질문은 <b>Are</b> you going to ...?", "8-C1 Are", "goingq"),
 q("____ it snow next month?", ["Will", "Is"], 0, "동사원형 snow가 바로 오므로 <b>Will</b> it snow ...?", "8-C2 Will", "willq"),
 q("____ be the winner?", ["Will he", "He will"], 0, "질문은 Will이 주어 앞에 와요: <b>Will he</b> be ...?", "8-C3 Will he", "willq"),
 q("____ going to choose a class leader?", ["They are", "Are they"], 1, "질문은 Are가 주어 앞에 와요: <b>Are they</b> going to ...?", "8-C4 Are they", "goingq"),
 q("____ Gia going to study in the library?", ["Is", "Are"], 0, "Gia는 한 명이므로 <b>Is</b> Gia going to ...?", "8-C5 Is", "goingq"),
 # D 질문과 알맞은 대답 짝짓기
 q("Will Marie join you?", ["Yes, she will.", "Yes, it is.", "Yes, they are."], 0, "Marie는 she, Will 질문에는 will: <b>Yes, she will.</b>", "8-D1 she will", "willans"),
 q("Is the club going to meet today?", ["Yes, they will.", "Yes, it is.", "Yes, I am."], 1, "the club은 it, Is 질문에는 is: <b>Yes, it is.</b>", "8-D2 it is", "goingans"),
 q("Will your parents go to Paris?", ["Yes, they are.", "Yes, she will.", "Yes, they will."], 2, "your parents는 they, Will 질문에는 will: <b>Yes, they will.</b>", "8-D3 they will", "willans"),
 q("Are they going to sleep?", ["Yes, they are.", "Yes, they will.", "No, it won't."], 0, "Are they 질문에는 are: <b>Yes, they are.</b>", "8-D4 they are", "goingans"),
 q("Will the bus stop here?", ["Yes, it is.", "No, it won't.", "Yes, they will."], 1, "the bus는 it, Will의 부정 대답은 won't: <b>No, it won't.</b>", "8-D5 it won't", "willans"),
]

B = Bank(8)
b = B.add
# will + 동사원형
b("will", "I will ____ you after school.", ["call", "to call"], 0, "will 뒤에는 동사원형 <b>call</b>.")
b("will", "She'll ____ her grandma tomorrow.", ["visit", "visits"], 0, "She'll = She will, 뒤에는 동사원형 <b>visit</b>.")
b("will", "We will ____ a new game later.", ["play", "played"], 0, "will 뒤에는 동사원형 <b>play</b>.")
b("will", "Dad ____ cook dinner tonight.", ["will", "will be"], 0, "동사원형 cook 앞에는 <b>will</b>.")
b("will", "The baby will ____ soon.", ["wake up", "wakes up"], 0, "will 뒤에는 동사원형 <b>wake up</b>.")
# be going to + 동사원형
b("goingto", "I ____ going to clean my room.", ["am", "is"], 0, "I와 짝인 be동사는 <b>am</b>.")
b("goingto", "Leo is going to ____ a kite.", ["fly", "flies"], 0, "going to 뒤에는 동사원형 <b>fly</b>.")
b("goingto", "We ____ going to watch a movie.", ["are", "is"], 0, "We와 짝인 be동사는 <b>are</b>.")
b("goingto", "Mom is going ____ cookies.", ["bake", "to bake"], 1, "be going <b>to bake</b> 순서로 써요.")
b("goingto", "They are going to ____ lunch outside.", ["eat", "eating"], 0, "going to 뒤에는 동사원형 <b>eat</b>.")
# will not / won't
b("willneg", "I ____ forget your birthday.", ["won't", "isn't"], 0, "미래의 부정은 <b>won't</b> forget.")
b("willneg", "The bus will ____ come early.", ["not", "isn't"], 0, "will 뒤에 <b>not</b>을 놓아 부정해요.")
b("willneg", "He won't ____ late tomorrow.", ["be", "is"], 0, "won't 뒤에는 동사원형 <b>be</b>.")
b("willneg", "We ____ lose the key again.", ["won't", "aren't"], 0, "동사원형 lose 앞의 미래 부정은 <b>won't</b>.")
b("willneg", "It will not ____ tonight.", ["rain", "rains"], 0, "will not 뒤에는 동사원형 <b>rain</b>.")
# be not going to
b("goingneg", "She ____ going to buy that bag.", ["isn't", "aren't"], 0, "She와 짝인 부정형은 <b>isn't</b>.")
b("goingneg", "We are ____ going to stay long.", ["not", "no"], 0, "be동사 뒤에 <b>not</b>을 놓아요.")
b("goingneg", "I ____ not going to take the bus.", ["am", "is"], 0, "I am not going to ...가 맞아요: <b>am</b>.")
b("goingneg", "The boys ____ going to play outside.", ["aren't", "isn't"], 0, "The boys는 여러 명이므로 <b>aren't</b>.")
b("goingneg", "Ben is not going to ____ TV.", ["watch", "watches"], 0, "going to 뒤에는 동사원형 <b>watch</b>.")
# 미래 시간 표현
b("future", "We will go camping ____.", ["next weekend", "last weekend"], 0, "미래에는 <b>next weekend</b>가 어울려요.")
b("future", "Mina is going to call me ____.", ["tomorrow", "yesterday"], 0, "미래에는 <b>tomorrow</b>가 어울려요.")
b("future", "I'll finish the book ____.", ["later", "last night"], 0, "미래를 나타내는 말은 <b>later</b>.")
b("future", "They will move to Seoul ____.", ["next month", "last month"], 0, "미래에는 <b>next month</b>가 어울려요.")
# Will 질문
b("willq", "____ you open the window?", ["Will", "Are"], 0, "동사원형 open이 바로 오므로 <b>Will</b>.")
b("willq", "Will Amy ____ us later?", ["join", "joins"], 0, "Will 질문에서도 동사원형 <b>join</b>.")
b("willq", "____ the dog bark at me?", ["Will", "Is"], 0, "동사원형 bark가 바로 오므로 <b>Will</b>.")
b("willq", "____ come to the party?", ["Will he", "He will"], 0, "질문은 Will이 주어 앞에 와요: <b>Will he</b>.")
b("willq", "Will it ____ cold tonight?", ["be", "is"], 0, "Will 뒤에는 동사원형 <b>be</b>.")
# be going to 질문
b("goingq", "____ you going to make pizza?", ["Are", "Will"], 0, "you going to 앞에는 <b>Are</b>.")
b("goingq", "____ he going to take a shower?", ["Is", "Are"], 0, "he와 짝인 be동사는 <b>Is</b>.")
b("goingq", "____ I going to meet your teacher?", ["Am", "Is"], 0, "I와 짝인 be동사는 <b>Am</b>.")
b("goingq", "____ going to visit the zoo?", ["Are they", "They are"], 0, "질문은 Are가 주어 앞에 와요: <b>Are they</b>.")
b("goingq", "Is Sue going to ____ tennis?", ["play", "plays"], 0, "going to 뒤에는 동사원형 <b>play</b>.")
# Will 질문의 짧은 대답
b("willans", "Will Jack help you? — Yes, he ____.", ["will", "is"], 0, "Will 질문에는 <b>will</b>로 대답해요.")
b("willans", "Will the cat come back? — No, it ____.", ["won't", "isn't"], 0, "Will의 부정 대답은 <b>won't</b>.")
b("willans", "Will your friends wait? — Yes, they ____.", ["will", "are"], 0, "Will 질문에는 <b>will</b>로 대답해요.")
b("willans", "Will I need a coat? — No, you ____.", ["won't", "aren't"], 0, "Will의 부정 대답은 <b>won't</b>.")
b("willans", "Will Mom drive us? — Yes, she ____.", ["will", "does"], 0, "Will 질문에는 <b>will</b>로 대답해요.")
# be going to 질문의 짧은 대답
b("goingans", "Is Jina going to dance? — Yes, she ____.", ["is", "will"], 0, "Is ... going to 질문에는 <b>is</b>로 대답해요.")
b("goingans", "Are the kids going to run? — No, they ____.", ["aren't", "won't"], 0, "Are ... going to 질문의 부정 대답은 <b>aren't</b>.")
b("goingans", "Are you going to read this? — Yes, I ____.", ["am", "will"], 0, "Are you going to 질문에는 <b>am</b>으로 대답해요.")
b("goingans", "Is the movie going to start? — No, it ____.", ["isn't", "won't"], 0, "Is ... going to 질문의 부정 대답은 <b>isn't</b>.")
b("goingans", "Are we going to leave now? — Yes, we ____.", ["are", "will"], 0, "Are ... going to 질문에는 <b>are</b>로 대답해요.")

save(sys.argv[1], 8, "Galaxy Grammar 2 · Unit 8",
     "grammer galaxy2.pdf (Google Drive) Unit 8: Future",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"미래 문장인가? will인가? be going to인가? 질문인가? 짧은 대답인가?\"</b>를 살펴보세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 미래는 will + 동사원형 또는 am/is/are going to + 동사원형 · 부정은 won't 또는 be not going to · "
     "질문은 Will/Am/Are/Is가 주어 앞으로 · 짧은 대답은 질문에 나온 will 또는 be동사를 맞춰 쓰기")
