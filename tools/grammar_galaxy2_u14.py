# Galaxy Grammar 2 Unit 14 (Adverbs, 책 p.62~63) → content/grammar/galaxy2-u14.json
# 책 문제 추출본과 원본 쪽을 대조. 실전 20 = A5 + B5 + C5 + D5
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T

CONCEPTS = {
    "ly": "형용사 + -ly로 방법을 나타내는 부사 만들기 (happy → happily)",
    "same": "fast·hard·high·far는 형용사와 부사 모양이 같음",
    "well": "good의 부사형은 well",
    "mannerplace": "동작이 어떻게 일어나는지 말하는 부사는 보통 동사 뒤에 씀",
    "degree": "almost·nearly·so·very·really·too는 꾸미는 형용사·부사 앞에 씀",
    "timechoice": "시제와 뜻에 맞는 시간 부사·표현 고르기",
    "timeplace": "시간 부사는 보통 문장 맨 앞이나 맨 뒤에 씀",
    "earlylate": "early·late는 문장 맨 뒤에 씀",
    "just": "just는 일반동사 바로 앞에 씀",
}

steps = [
 {"tag": "1단계 · 미술 시간", "title": "-ly · 같은 모양 · well",
  "html": comic("🎨 핍과 모모가 그림을 그려요", [
      ("🖌️", [(FOX, "I paint <b class=\"v\">carefully</b>.", "l"), (PANDA, "I paint <b class=\"v\">fast</b>!", "r")]),
      ("🖼️", [(BEAR, "You both paint <b class=\"r\">well</b>!", "l"), (FOX_Q, "Good becomes well?", "r")]),
    ]) + look("careful은 carefully가 되는데 fast는 왜 fastly가 아닐까?", 
      "보통 형용사에 <b>-ly</b>를 붙이지만, fast·hard·high·far는 <b>모양이 그대로</b>예요. good만 특별히 <b>well</b>이 돼요.") + rule(
      "보통: careful → careful<b>ly</b>, quiet → quiet<b>ly</b><br>y로 끝나면: happy → happ<b>ily</b><br>"
      "모양이 같음: <b>fast, hard, high, far</b> · 특별한 모양: good → <b>well</b>"),
  "qs": [q("The baby sleeps ____.", ["quiet", "quietly"], 1, "어떻게 자는지 꾸며 주므로 <b>quietly</b>."),
         q("Momo can run ____.", ["fast", "fastly"], 0, "fast는 부사도 모양이 같은 <b>fast</b>.")]},
 {"tag": "2단계 · 운동회 연습", "title": "방법 부사와 정도 부사의 자리",
  "html": comic("🏃 운동회 달리기를 연습해요", [
      ("🏁", [(FOX, "Momo runs <b class=\"v\">quickly</b>!", "l"), (PANDA, "Pip jumps <b class=\"v\">high</b>!", "r")]),
      ("😮", [(BEAR, "You are <b class=\"r\">really</b> fast!", "l"), (PANDA_Q, "Am I <b class=\"r\">too</b> fast?", "r")]),
    ]) + look("quickly와 high는 동사 뒤, really와 too는 fast 앞에 있어요. 무엇을 꾸밀까?", 
      "quickly와 high는 <b>동작</b>을 꾸며요. really와 too는 fast가 <b>얼마나</b> 빠른지 알려 줘요.", PANDA_T) + rule(
      "동작을 꾸미는 부사 → 보통 <b>동사 뒤</b>: runs quickly, jumps high<br>"
      "정도를 나타내는 부사 → 꾸미는 말 <b>앞</b>: almost ready, very wide, really beautifully, too big"),
  "qs": [q("The bird is flying ____.", ["high", "highly"], 0, "새가 높이 나는 모습 → flying <b>high</b>."),
         q("Which is correct? ____", ["The box is heavy very.", "The box is very heavy."], 1, "정도 부사 very는 꾸미는 형용사 앞 → <b>very</b> heavy.")]},
 {"tag": "3단계 · 소풍 달력", "title": "시간을 나타내는 말",
  "html": comic("🗓️ 핍과 모모가 소풍을 계획해요", [
      ("🌧️", [(FOX, "<b class=\"v\">Yesterday</b> it rained.", "l"), (PANDA, "It is sunny <b class=\"v\">now</b>!", "r")]),
      ("🧺", [(FOX, "<b class=\"r\">Tomorrow</b> we'll have a picnic.", "l"), (BEAR, "I'll see you <b class=\"r\">tomorrow</b>!", "r")]),
    ]) + look("Yesterday와 Tomorrow는 문장 앞에도, 뒤에도 있어요. 가운데에는 왜 없을까?", 
      "언제 일어나는지 말하는 시간 부사는 보통 <b>문장 맨 앞이나 맨 뒤</b>에 와요. 동사 시제와 뜻도 맞아야 해요.") + rule(
      "앞·뒤 모두 가능: <b>then, now, today, tonight, soon, later, yesterday, tomorrow</b><br>"
      "긴 표현도 같아요: <b>last year, next week, a week ago</b><br>과거: last·ago · 미래: next·later"),
  "qs": [q("____ we'll visit the zoo.", ["Next week", "A week ago"], 0, "will visit은 미래 → <b>Next week</b>."),
         q("I saw him two days ____.", ["next", "ago"], 1, "saw는 과거이고 '이틀 전' → two days <b>ago</b>.")]},
 {"tag": "4단계 · 아침 등교", "title": "early · late · just",
  "html": comic("🏫 학교에 도착했어요", [
      ("⏰", [(FOX, "I came <b class=\"v\">early</b>.", "l"), (PANDA_Q, "I woke up <b class=\"v\">late</b>!", "r")]),
      ("🔔", [(PANDA, "Did class start?", "l"), (BEAR, "The bell <b class=\"r\">just</b> rang.", "r")]),
    ]) + look("early와 late는 어디에 있고, just는 어디에 있을까?", 
      "early와 late는 <b>문장 맨 뒤</b>에 있어요. just는 방금 한 일을 나타내며 <b>일반동사 바로 앞</b>에 있어요.", FOX_T) + rule(
      "<b>early·late</b> → 문장 맨 뒤: Please come early. / I woke up late.<br>"
      "<b>just</b> → 일반동사 바로 앞: I just ate. / The bell just rang."),
  "qs": [q("Which is correct? ____", ["The bus came late.", "The bus late came."], 0, "late는 문장 맨 뒤 → came <b>late</b>."),
         q("Which is correct? ____", ["Mina just called me.", "Mina called me just."], 0, "just는 일반동사 called 바로 앞 → Mina <b>just</b> called.")]},
]

final = [
 # A 알맞은 말 고르기
 q("I love riding my bike ____.", ["fastly", "fast"], 1, "fast는 형용사와 부사 모양이 같아요 → <b>fast</b>.", "14-A1 fast", "same"),
 q("He closed the door ____.", ["angryly", "angrily"], 1, "angry의 y를 i로 바꾸고 -ly → <b>angrily</b>.", "14-A2 angrily", "ly"),
 q("Please answer the question ____.", ["honest", "honestly"], 1, "어떻게 대답하는지 꾸며 주므로 <b>honestly</b>.", "14-A3 honestly", "ly"),
 q("You paint very ____.", ["good", "well"], 1, "paint를 꾸미는 good의 부사형은 <b>well</b>.", "14-A4 well", "well"),
 q("This math problem is ____ difficult.", ["too", "far"], 0, "'너무 어려운'은 <b>too</b> difficult.", "14-A5 too difficult", "degree"),
 # B 잘못 놓인 부사를 뺀 문장 고르기
 q("You so are walking so slowly! → ____", ["You are walking so slowly!", "You so are walking slowly!"], 0, "so는 꾸미는 slowly 앞에 둬요 → walking <b>so slowly</b>.", "14-B1 so slowly", "degree"),
 q("That bird is high flying high. → ____", ["That bird is high flying.", "That bird is flying high."], 1, "동작을 꾸미는 high는 flying 뒤 → flying <b>high</b>.", "14-B2 flying high", "mannerplace"),
 q("He couldn't finish the hamburger. It was too big too. → ____", ["It was too big.", "It was big too."], 0, "too는 꾸미는 big 앞 → <b>too big</b>.", "14-B4 too big", "degree"),
 q("We live near a very wide very river. → ____", ["We live near a very wide river.", "We live near a wide very river."], 0, "very는 꾸미는 wide 앞 → <b>very wide</b> river.", "14-B5 very wide", "degree"),
 q("Michelle dances really beautifully really. → ____", ["Michelle dances beautifully really.", "Michelle dances really beautifully."], 1, "really는 꾸미는 beautifully 앞 → <b>really beautifully</b>.", "14-B6 really beautifully", "degree"),
 # C 시간에 맞는 말 고르기
 q("____ they'll start school.", ["Next month", "A month ago"], 0, "they'll start는 미래 → <b>Next month</b>.", "14-C1 next month", "timechoice"),
 q("What happened ____ Wednesday?", ["last", "next"], 0, "happened는 과거 → <b>last</b> Wednesday.", "14-C2 last Wednesday", "timechoice"),
 q("He left two hours ____.", ["last", "ago"], 1, "'두 시간 전'은 two hours <b>ago</b>.", "14-C4 two hours ago", "timechoice"),
 q("I ____ sent an email.", ["just", "now"], 0, "일반동사 sent 바로 앞에는 <b>just</b>.", "14-C5 just sent", "just"),
 q("____ we'll go to the party.", ["Later", "Late"], 0, "'나중에'는 <b>Later</b>. late는 문장 끝에 써요.", "14-C6 later", "earlylate"),
 # D 잘못 놓인 부사를 뺀 문장 고르기
 q("Hector broke yesterday his arm yesterday. → ____", ["Hector broke his arm yesterday.", "Hector broke yesterday his arm."], 0, "yesterday는 문장 맨 뒤 → <b>Hector broke his arm yesterday.</b>", "14-D1 yesterday", "timeplace"),
 q("Our club meeting late began late. → ____", ["Our club meeting late began.", "Our club meeting began late."], 1, "late는 문장 맨 뒤 → began <b>late</b>.", "14-D2 began late", "earlylate"),
 q("Next week she'll next week have her birthday. → ____", ["Next week she'll have her birthday.", "She'll next week have her birthday."], 0, "next week는 문장 맨 앞 → <b>Next week</b> she'll have her birthday.", "14-D3 next week", "timeplace"),
 q("Tomorrow we have tomorrow art class. → ____", ["Tomorrow we have art class.", "We have tomorrow art class."], 0, "tomorrow는 문장 맨 앞 → <b>Tomorrow</b> we have art class.", "14-D5 tomorrow", "timeplace"),
 q("The girl early came back early. → ____", ["The girl early came back.", "The girl came back early."], 1, "early는 문장 맨 뒤 → came back <b>early</b>.", "14-D7 came back early", "earlylate"),
]

B = Bank(14)
b = B.add
# 형용사 + -ly
b("ly", "The baby smiled ____.", ["happy", "happily"], 1, "어떻게 웃었는지 꾸며 주므로 <b>happily</b>.")
b("ly", "Please speak ____.", ["clear", "clearly"], 1, "어떻게 말하는지 꾸며 주므로 <b>clearly</b>.")
b("ly", "Dad carried the glass ____.", ["careful", "carefully"], 1, "어떻게 옮겼는지 꾸며 주므로 <b>carefully</b>.")
b("ly", "The rain fell ____.", ["heavy", "heavily"], 1, "heavy의 y를 i로 바꾸고 -ly → <b>heavily</b>.")
b("ly", "The class listened ____.", ["quiet", "quietly"], 1, "어떻게 들었는지 꾸며 주므로 <b>quietly</b>.")
# 형용사와 부사 모양이 같음
b("same", "The horse runs ____.", ["fastly", "fast"], 1, "fast는 부사도 모양이 같은 <b>fast</b>.")
b("same", "The plane flew ____ in the sky.", ["highly", "high"], 1, "'높이' 날다 → flew <b>high</b>.")
b("same", "We walked ____ today.", ["far", "farly"], 0, "'멀리' 걸었다 → walked <b>far</b>.")
b("same", "The kids jumped ____.", ["high", "highly"], 0, "'높이' 뛰었다 → jumped <b>high</b>. (highly ❌)")
b("same", "Can your dog run ____?", ["fast", "fastly"], 0, "fast는 -ly를 붙이지 않아요 → <b>fast</b>.")
# good → well
b("well", "Mina swims ____.", ["good", "well"], 1, "swims를 꾸미는 good의 부사형 → <b>well</b>.")
b("well", "Dad cooks ____.", ["well", "good"], 0, "cooks를 꾸미는 말 → <b>well</b>.")
b("well", "Our team played ____.", ["good", "well"], 1, "played를 꾸미는 good의 부사형 → <b>well</b>.")
b("well", "You did ____ on the test.", ["well", "good"], 0, "did를 꾸미는 말 → <b>well</b>.")
# 방법 부사의 자리
b("mannerplace", "Which is correct? ____", ["She closed quietly the window.", "She closed the window quietly."], 1, "방법 부사는 동사와 목적어 뒤 → closed the window <b>quietly</b>.")
b("mannerplace", "Which is correct? ____", ["He answered the question honestly.", "He answered honestly the question."], 0, "방법 부사는 동사와 목적어 뒤 → answered the question <b>honestly</b>.")
b("mannerplace", "Which is correct? ____", ["The boy kicked hard the ball.", "The boy kicked the ball hard."], 1, "방법 부사는 동사와 목적어 뒤 → kicked the ball <b>hard</b>.")
b("mannerplace", "Which is correct? ____", ["Momo opened the box slowly.", "Momo opened slowly the box."], 0, "방법 부사는 동사와 목적어 뒤 → opened the box <b>slowly</b>.")
b("mannerplace", "Which is correct? ____", ["Pip read loudly the story.", "Pip read the story loudly."], 1, "방법 부사는 동사와 목적어 뒤 → read the story <b>loudly</b>.")
# 정도 부사의 자리
b("degree", "Which is correct? ____", ["The soup is very hot.", "The soup is hot very."], 0, "very는 꾸미는 hot 앞 → <b>very</b> hot.")
b("degree", "Which is correct? ____", ["I am ready almost.", "I am almost ready."], 1, "almost는 꾸미는 ready 앞 → <b>almost</b> ready.")
b("degree", "Which is correct? ____", ["The test was really easy.", "The test was easy really."], 0, "really는 꾸미는 easy 앞 → <b>really</b> easy.")
b("degree", "Which is correct? ____", ["The baby walks slowly so.", "The baby walks so slowly."], 1, "so는 꾸미는 slowly 앞 → <b>so</b> slowly.")
b("degree", "Which is correct? ____", ["This bag is too heavy.", "This too bag is heavy."], 0, "too는 꾸미는 heavy 앞 → <b>too</b> heavy.")
# 시간 표현 선택
b("timechoice", "We saw Grandma ____.", ["tomorrow", "yesterday"], 1, "saw는 과거 → <b>yesterday</b>.")
b("timechoice", "The game will start ____.", ["later", "ago"], 0, "will start는 미래 → <b>later</b>.")
b("timechoice", "I am doing my homework ____.", ["now", "ago"], 0, "지금 하는 중 → <b>now</b>.")
b("timechoice", "____ we went to the beach.", ["Next week", "Last week"], 1, "went는 과거 → <b>Last week</b>.")
b("timechoice", "The movie will open ____.", ["next month", "a month ago"], 0, "will open은 미래 → <b>next month</b>.")
# 시간 부사의 자리
b("timeplace", "Which is correct? ____", ["Yesterday I cleaned my room.", "I cleaned yesterday my room."], 0, "yesterday는 문장 맨 앞 → <b>Yesterday</b> I cleaned my room.")
b("timeplace", "Which is correct? ____", ["We will visit tomorrow the zoo.", "We will visit the zoo tomorrow."], 1, "tomorrow는 문장 맨 뒤 → visit the zoo <b>tomorrow</b>.")
b("timeplace", "Which is correct? ____", ["Tonight we will watch a movie.", "We will watch tonight a movie."], 0, "tonight은 문장 맨 앞 → <b>Tonight</b> we will watch a movie.")
b("timeplace", "Which is correct? ____", ["She learned last year English.", "Last year she learned English."], 1, "last year는 문장 맨 앞 → <b>Last year</b> she learned English.")
b("timeplace", "Which is correct? ____", ["I will finish later my work.", "I will finish my work later."], 1, "later는 문장 맨 뒤 → finish my work <b>later</b>.")
# early / late
b("earlylate", "Which is correct? ____", ["Please early come.", "Please come early."], 1, "early는 문장 맨 뒤 → come <b>early</b>.")
b("earlylate", "Which is correct? ____", ["The bus came late.", "The bus late came."], 0, "late는 문장 맨 뒤 → came <b>late</b>.")
b("earlylate", "Which is correct? ____", ["He late woke up.", "He woke up late."], 1, "late는 문장 맨 뒤 → woke up <b>late</b>.")
b("earlylate", "Which is correct? ____", ["We arrived early.", "We early arrived."], 0, "early는 문장 맨 뒤 → arrived <b>early</b>.")
b("earlylate", "Which is correct? ____", ["She early came home.", "She came home early."], 1, "early는 문장 맨 뒤 → came home <b>early</b>.")
# just
b("just", "Which is correct? ____", ["She just washed the dishes.", "She washed the dishes just."], 0, "just는 일반동사 washed 바로 앞 → <b>just washed</b>.")
b("just", "Which is correct? ____", ["Mom left the house just.", "Mom just left the house."], 1, "just는 일반동사 left 바로 앞 → <b>just left</b>.")
b("just", "Which is correct? ____", ["We just saw a rainbow.", "We saw a rainbow just."], 0, "just는 일반동사 saw 바로 앞 → <b>just saw</b>.")
b("just", "Which is correct? ____", ["I found my key just.", "I just found my key."], 1, "just는 일반동사 found 바로 앞 → <b>just found</b>.")
b("just", "Which is correct? ____", ["The dog just ate its food.", "The dog ate its food just."], 0, "just는 일반동사 ate 바로 앞 → <b>just ate</b>.")

save(sys.argv[1], 14, "Galaxy Grammar 2 · Unit 14",
     "grammer galaxy2.pdf (Google Drive) Unit 14: Adverbs",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 부사가 <b>\"어떻게? 얼마나? 언제?\"</b> 중 무엇을 말하는지 살펴보세요. 그다음 알맞은 모양과 자리를 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 보통 형용사 + -ly, fast·hard·high·far는 그대로, good → well · 방법 부사는 보통 동사 뒤 · "
     "almost·so·very·really·too는 꾸미는 말 앞 · 시간 부사는 문장 앞이나 뒤 · early·late는 뒤, just는 일반동사 앞")
