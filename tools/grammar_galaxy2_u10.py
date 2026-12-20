# Galaxy Grammar 2 Unit 10 (Simple Past II, 책 p.46~47) → content/grammar/galaxy2-u10.json
# 추출본과 책 원본 두 쪽 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "irregular": "불규칙동사는 -ed가 아닌 특별한 과거형을 씀",
    "negative": "과거 부정문은 didn't + 동사원형",
    "question": "과거 의문문은 Did + 주어 + 동사원형",
    "pastpair": "불규칙동사의 동사원형과 과거형 짝 익히기",
    "sameform": "cut·hit·hurt·put·read는 과거형도 모양이 같음",
}

steps = [
 {"tag": "1단계 · 미술 시간", "title": "특별한 과거형",
  "html": comic("🎨 핍과 모모가 작품을 만들었어요", [
      ("🖼️", [(FOX, "I <b class=\"v\">drew</b> a fox yesterday!", "l"), (PANDA, "I <b class=\"v\">made</b> a bowl!", "r")]),
      ("🍎", [(PANDA, "Then I <b class=\"r\">ate</b> an apple.", "l"), (FOX_Q, "Drawed? Maked? Eated?", "r")]),
    ]) + look("drawed, maked, eated가 아니라 drew, made, ate라고 했어요. 왜일까?",
      "이 동사들은 -ed를 붙이지 않고 <b>모양이 특별하게 바뀌는 불규칙동사</b>예요. 과거형을 하나씩 짝으로 익혀요.") + rule(
      "불규칙동사의 과거형은 <b>-ed 규칙을 따르지 않아요</b>.<br>draw → <b>drew</b> · make → <b>made</b> · eat → <b>ate</b> · go → <b>went</b>"),
  "qs": [q("We ____ to the zoo yesterday.", ["go", "went"], 1, "yesterday(어제)의 go → <b>went</b>."),
         q("Mina ____ a cake last night.", ["made", "maked"], 0, "make의 불규칙 과거형은 <b>made</b>.")]},
 {"tag": "2단계 · 사라진 쿠키", "title": "didn't + 동사원형",
  "html": comic("🍪 쿠키 접시가 비었어요", [
      ("🍽️", [(BEAR_Q, "Who ate the cookies?", "l"), (FOX, "I <b class=\"v\">didn't eat</b> them!", "r")]),
      ("🐼", [(PANDA_Q, "I <b class=\"r\">didn't take</b> them!", "l"), (BEAR, "Hmm...", "r")]),
    ]) + look("ate와 took 대신 didn't eat, didn't take라고 했어요. didn't 뒤에서 무엇이 달라졌을까?",
      "didn't가 이미 <b>과거</b>를 나타내요. 그래서 뒤 동사는 과거형이 아니라 <b>동사원형</b>으로 돌아가요.", PANDA_T) + rule(
      "과거 부정문 → 주어 + <b>did not/didn't + 동사원형</b><br>I didn't eat it. · She didn't bring it.<br>didn't ate / didn't brought ❌"),
  "qs": [q("He didn't ____ his bag.", ["find", "found"], 0, "didn't 뒤에는 동사원형 <b>find</b>."),
         q("We ____ know the answer.", ["did not", "not did"], 0, "과거 부정은 <b>did not + 동사원형</b>.")]},
 {"tag": "3단계 · 어제 한 일", "title": "Did로 묻기",
  "html": comic("🏫 곰 아저씨가 어제 일을 물어요", [
      ("📚", [(BEAR, "<b class=\"v\">Did</b> you <b class=\"v\">read</b> a book?", "l"), (FOX, "Yes, I did.", "r")]),
      ("⚽", [(BEAR, "What <b class=\"r\">did</b> Momo <b class=\"r\">do</b>?", "l"), (PANDA, "I played soccer!", "r")]),
    ]) + look("Did you read와 What did Momo do에서 did 뒤 동사는 어떤 모양일까?",
      "의문문의 did가 과거를 맡아요. 주어 뒤에는 <b>동사원형</b> read, do가 와요.") + rule(
      "예/아니요 질문 → <b>Did + 주어 + 동사원형?</b><br>묻는 말 질문 → What/Where/When + <b>did + 주어 + 동사원형?</b><br>Did she bring it? (Did she brought it? ❌)"),
  "qs": [q("Did Ben ____ the ball?", ["catch", "caught"], 0, "Did 뒤에는 동사원형 <b>catch</b>."),
         q("What did you ____ at lunch?", ["eat", "ate"], 0, "did 뒤에는 동사원형 <b>eat</b>.")]},
 {"tag": "4단계 · 동사 카드 게임", "title": "과거형 짝 외우기",
  "html": comic("🃏 불규칙동사 짝을 찾아요", [
      ("🔔", [(FOX, "Ring and... <b class=\"v\">rang</b>!", "l"), (PANDA, "Sing and <b class=\"v\">sang</b>!", "r")]),
      ("✂️", [(FOX_Q, "Cut and... cut?", "l"), (BEAR, "Right! Some stay the <b class=\"r\">same</b>.", "r")]),
    ]) + look("rang, sang처럼 바뀌는 동사도 있고 cut처럼 그대로인 동사도 있어요. 어떤 것들을 그대로 쓸까?",
      "<b>cut, hit, hurt, put, read</b>는 과거형도 철자가 같아요. read는 철자는 같지만 과거에는 ‘레드’라고 읽어요.", FOX_T) + rule(
      "바뀌는 짝: ring–<b>rang</b> · sing–<b>sang</b> · speak–<b>spoke</b> · win–<b>won</b><br>그대로인 짝: cut–<b>cut</b> · hit–<b>hit</b> · hurt–<b>hurt</b> · put–<b>put</b> · read–<b>read</b>"),
  "qs": [q("The past form of win is ____.", ["won", "win"], 0, "win의 과거형은 <b>won</b>."),
         q("Yesterday, the shoes ____ my feet.", ["hurt", "hurted"], 0, "hurt의 과거형도 <b>hurt</b>.")]},
]

final = [
 # A 알맞은 말 고르기
 q("We ____ the answer.", ["not did know", "did not know"], 1, "과거 부정은 <b>did not know</b> 순서예요.", "10-A1 did not know", "negative"),
 q("Dennis ____ his arm two years ago.", ["breaks", "broke"], 1, "two years ago는 과거이고, break의 과거형은 <b>broke</b>.", "10-A2 broke", "irregular"),
 q("The dog didn’t ____ all its food.", ["eat", "ate"], 0, "didn't 뒤에는 동사원형 <b>eat</b>.", "10-A3 eat", "negative"),
 q("Ann ____ send an email last week.", ["doesn’t", "didn’t"], 1, "last week는 과거이므로 <b>didn't</b> send.", "10-A4 didn't", "negative"),
 q("Did ____ her book?", ["she bring", "bring she"], 0, "Did + 주어 + 동사원형 순서 → <b>Did she bring</b>.", "10-A5 she bring", "question"),
 # B 알맞은 문장 고르기
 q("Choose the correct sentence: ____", ["Did Marie get an A?", "Did Marie got an A?"], 0, "Did 뒤에는 동사원형 <b>get</b>.", "10-B1 get", "question"),
 q("Choose the correct sentence: ____", ["I didn’t leave early last night.", "I don’t leave early last night."], 0, "last night의 부정은 <b>I didn't leave early last night.</b>", "10-B2 didn't leave", "negative"),
 q("Choose the correct sentence: ____", ["Did you ate dinner?", "Did you eat dinner?"], 1, "Did 뒤에는 동사원형 <b>eat</b>.", "10-B3 eat", "question"),
 q("Choose the correct sentence: ____", ["He feels fine yesterday.", "He felt fine yesterday."], 1, "yesterday의 feel은 과거형 <b>felt</b>.", "10-B4 felt", "irregular"),
 q("Choose the correct sentence: ____", ["I find my bag in his room this morning.", "I found my bag in his room this morning."], 1, "과거의 find는 <b>found</b>.", "10-B5 found", "irregular"),
 # C 잘못된 동사원형–과거형 짝 고르기
 q("Cross out the incorrect pair: ____", ["sing – sang", "shoot – shot", "fly – flied", "say – said"], 2, "fly의 과거형은 flew이므로 <b>fly – flied</b>가 틀린 짝이에요.", "10-C1 fly flied", "pastpair"),
 q("Cross out the incorrect pair: ____", ["choose – chosen", "sell – sold", "send – sent", "forget – forgot"], 0, "choose의 과거형은 chose이므로 <b>choose – chosen</b>이 틀린 짝이에요.", "10-C2 choose chosen", "pastpair"),
 q("Cross out the incorrect pair: ____", ["ring – rang", "lend – lent", "speak – speaked", "wake – woke"], 2, "speak의 과거형은 spoke이므로 <b>speak – speaked</b>가 틀린 짝이에요.", "10-C3 speak speaked", "pastpair"),
 q("Cross out the incorrect pair: ____", ["cut – cut", "put – put", "hit – hit", "win – win"], 3, "win의 과거형은 won이므로 <b>win – win</b>이 틀린 짝이에요.", "10-C4 win win", "sameform"),
 q("Cross out the incorrect pair: ____", ["hear – heart", "spend – spent", "teach – taught", "lose – lost"], 0, "hear의 과거형은 heard이므로 <b>hear – heart</b>가 틀린 짝이에요.", "10-C6 hear heart", "pastpair"),
 # D 알맞은 말 고르기
 q("Those shoes ____ my feet.", ["hurt", "hurted"], 0, "hurt의 과거형도 모양이 같은 <b>hurt</b>.", "10-D1 hurt", "sameform"),
 q("The girl always ____ “please” and “thank you.”", ["sayed", "said"], 1, "say의 불규칙 과거형은 <b>said</b>.", "10-D2 said", "irregular"),
 q("Hank didn’t ____ his toothbrush.", ["bring", "brought"], 0, "didn't 뒤에는 동사원형 <b>bring</b>.", "10-D3 bring", "negative"),
 q("Did he ____ you about the meeting?", ["tell", "told"], 0, "Did 뒤에는 동사원형 <b>tell</b>.", "10-D4 tell", "question"),
 q("Kayla didn’t ____ any water.", ["drank", "drink"], 1, "didn't 뒤에는 동사원형 <b>drink</b>.", "10-D5 drink", "negative"),
]

B = Bank(10)
b = B.add
# 불규칙동사의 과거 긍정문
b("irregular", "I ____ a bird yesterday.", ["see", "saw"], 1, "yesterday의 see → <b>saw</b>.")
b("irregular", "Dad ____ home late last night.", ["came", "come"], 0, "last night의 come → <b>came</b>.")
b("irregular", "We ____ pizza for dinner yesterday.", ["ate", "eated"], 0, "eat의 불규칙 과거형은 <b>ate</b>.")
b("irregular", "Mina ____ a blue dress last Sunday.", ["wore", "weared"], 0, "wear의 불규칙 과거형은 <b>wore</b>.")
b("irregular", "My team ____ the game yesterday.", ["won", "winned"], 0, "win의 불규칙 과거형은 <b>won</b>.")
b("irregular", "Ben ____ a letter last week.", ["wrote", "writed"], 0, "write의 불규칙 과거형은 <b>wrote</b>.")
b("irregular", "The baby ____ on the floor.", ["sat", "sitted"], 0, "sit의 불규칙 과거형은 <b>sat</b>.")
b("irregular", "I ____ my teacher at the store yesterday.", ["met", "meet"], 0, "yesterday의 meet → <b>met</b>.")
b("irregular", "She ____ me a small gift.", ["gave", "gived"], 0, "give의 불규칙 과거형은 <b>gave</b>.")
# didn't + 동사원형
b("negative", "I didn't ____ my keys.", ["find", "found"], 0, "didn't 뒤에는 동사원형 <b>find</b>.")
b("negative", "Tom didn't ____ breakfast.", ["ate", "eat"], 1, "didn't 뒤에는 동사원형 <b>eat</b>.")
b("negative", "We didn't ____ to school yesterday.", ["went", "go"], 1, "didn't 뒤에는 동사원형 <b>go</b>.")
b("negative", "Amy ____ see the movie last night.", ["doesn't", "didn't"], 1, "last night는 과거 → <b>didn't</b> see.")
b("negative", "He did not ____ the window.", ["broke", "break"], 1, "did not 뒤에는 동사원형 <b>break</b>.")
b("negative", "The bird didn't ____ away.", ["flew", "fly"], 1, "didn't 뒤에는 동사원형 <b>fly</b>.")
b("negative", "They ____ know my name.", ["not did", "did not"], 1, "과거 부정은 <b>did not + 동사원형</b>.")
b("negative", "Jina didn't ____ her lunch.", ["bring", "brought"], 0, "didn't 뒤에는 동사원형 <b>bring</b>.")
b("negative", "Dad didn't ____ the old bike.", ["sell", "sold"], 0, "didn't 뒤에는 동사원형 <b>sell</b>.")
# Did 의문문과 묻는 말 의문문
b("question", "Did you ____ the song?", ["heard", "hear"], 1, "Did 뒤에는 동사원형 <b>hear</b>.")
b("question", "Did she ____ a new bag?", ["bought", "buy"], 1, "Did 뒤에는 동사원형 <b>buy</b>.")
b("question", "Did ____ the bus?", ["he catch", "catch he"], 0, "Did + 주어 + 동사원형 → <b>Did he catch</b>.")
b("question", "____ they swim yesterday?", ["Did", "Do"], 0, "yesterday의 과거 질문은 <b>Did</b>.")
b("question", "What did Momo ____?", ["made", "make"], 1, "did 뒤에는 동사원형 <b>make</b>.")
b("question", "Where did you ____ the book?", ["put", "putted"], 0, "did 뒤에는 동사원형 <b>put</b>.")
b("question", "When did the class ____?", ["began", "begin"], 1, "did 뒤에는 동사원형 <b>begin</b>.")
b("question", "What ____ Pip draw yesterday?", ["did", "does"], 0, "yesterday의 과거 질문이므로 What <b>did</b> Pip draw?")
b("question", "Did the dog ____ the ball?", ["caught", "catch"], 1, "Did 뒤에는 동사원형 <b>catch</b>.")
# 불규칙 과거형 짝
b("pastpair", "The past form of go is ____.", ["went", "goed"], 0, "go의 과거형은 <b>went</b>.")
b("pastpair", "Choose the correct pair: ____", ["sleep – slept", "sleep – sleeped"], 0, "sleep의 과거형은 <b>slept</b>.")
b("pastpair", "Choose the correct pair: ____", ["teach – teached", "teach – taught"], 1, "teach의 과거형은 <b>taught</b>.")
b("pastpair", "The past form of speak is ____.", ["spoke", "speaked"], 0, "speak의 과거형은 <b>spoke</b>.")
b("pastpair", "Choose the correct pair: ____", ["buy – bought", "buy – buyed"], 0, "buy의 과거형은 <b>bought</b>.")
b("pastpair", "The past form of drink is ____.", ["drank", "drinked"], 0, "drink의 과거형은 <b>drank</b>.")
b("pastpair", "Choose the correct pair: ____", ["leave – left", "leave – leaved"], 0, "leave의 과거형은 <b>left</b>.")
b("pastpair", "The past form of know is ____.", ["knowed", "knew"], 1, "know의 과거형은 <b>knew</b>.")
b("pastpair", "Choose the correct pair: ____", ["throw – threw", "throw – throwed"], 0, "throw의 과거형은 <b>threw</b>.")
# 과거형도 모양이 같은 동사
b("sameform", "Yesterday, I ____ the paper.", ["cut", "cutted"], 0, "cut의 과거형도 <b>cut</b>.")
b("sameform", "The ball ____ the wall.", ["hit", "hitted"], 0, "hit의 과거형도 <b>hit</b>.")
b("sameform", "Mom ____ the cups on the table.", ["put", "putted"], 0, "put의 과거형도 <b>put</b>.")
b("sameform", "I ____ a funny book last night.", ["readed", "read"], 1, "read의 과거형도 철자는 <b>read</b>예요.")
b("sameform", "My new shoes ____ my toes yesterday.", ["hurt", "hurted"], 0, "hurt의 과거형도 <b>hurt</b>.")
b("sameform", "Choose the correct pair: ____", ["hit – hitted", "hit – hit"], 1, "hit의 과거형도 <b>hit</b>.")
b("sameform", "Choose the correct pair: ____", ["put – put", "put – putted"], 0, "put의 과거형도 <b>put</b>.")
b("sameform", "The past form of cut is ____.", ["cut", "cutted"], 0, "cut의 과거형도 <b>cut</b>.")

save(sys.argv[1], 10, "Galaxy Grammar 2 · Unit 10",
     "grammer galaxy2.pdf (Google Drive) Unit 10: Simple Past II",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"과거형을 바로 써야 해? did/didn't 뒤라 동사원형을 써야 해? 모양이 그대로인 동사야?\"</b>를 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 불규칙 과거형은 -ed 대신 특별한 모양 · 과거 부정은 didn't + 동사원형 · "
     "과거 질문은 Did + 주어 + 동사원형 · cut·hit·hurt·put·read는 과거에도 같은 모양")
