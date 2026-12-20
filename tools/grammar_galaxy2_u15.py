# Galaxy Grammar 2 Unit 15 (Prepositions of Time, 책 p.65~66) → content/grammar/galaxy2-u15.json
# 책 문제 추출: Codex CLI (2026-12-20), Claude 가 책 쪽과 대조. 실전 20 = A5 + B5 + C6 + D4
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "at": "at + 시각·noon·night",
    "on": "on + 요일·날짜 (Friday afternoon 도 on)",
    "in": "in + 달·계절·연도·아침/오후/저녁",
    "fromto": "from A to B = A부터 B까지",
    "beforeafter": "before = ~전에 / after = ~후에",
    "during": "during + 일·행사 (~하는 동안)",
    "for": "for + 시간 길이 (three hours 동안)",
    "until": "until = ~까지 계속",
    "inlater": "in + 시간 = 지금부터 ~후에 (in two hours)",
}

steps = [
 {"tag": "1단계 · 소풍 약속", "title": "at · on · in",
  "html": comic("🧺 핍과 모모가 소풍 약속을 해요", [
      ("📅", [(FOX, "Let's go on a picnic <b class=\"v\">on</b> Saturday!", "l"), (PANDA, "Good! <b class=\"v\">At</b> 10:00?", "r")]),
      ("🌞", [(FOX, "OK! See you <b class=\"v\">in</b> the morning!", "l"), (PANDA_Q, "Wait, it's cold <b class=\"v\">in</b> December!", "r")]),
    ]) + look("10:00 은 at, Saturday 는 on, December 는 in. 무슨 차이일까?",
      "<b>시간이 짧을수록</b> at, 하루 단위면 on, <b>길면</b> in 이에요. 10:00(딱 한 시각) → 토요일(하루) → 12월(한 달)") + rule(
      "<b>at</b> + 시각: at 3:00, at noon, at night<br><b>on</b> + 요일·날짜: on Tuesday, on May 8, on Friday afternoon<br>"
      "<b>in</b> + 달·계절·연도·아침/오후/저녁: in July, in the winter, in 2014, in the morning"),
  "qs": [q("I have soccer practice ____ Monday.", ["on", "in"], 0, "Monday(요일) → <b>on</b>."),
         q("It's hot ____ August.", ["at", "in"], 1, "August(달) → <b>in</b>.")]},
 {"tag": "2단계 · 곰 아저씨 가게", "title": "from ~ to ~ / until",
  "html": comic("🏪 곰 아저씨 가게가 문을 열어요", [
      ("🕘➡️🕕", [(BEAR, "My shop is open <b class=\"v\">from</b> 9:00 <b class=\"v\">to</b> 6:00.", "l"), (FOX, "Every day?", "r")]),
      ("🎮", [(FOX, "Can I play here <b class=\"r\">until</b> 6:00?", "l"), (BEAR, "Sure! Play <b class=\"r\">until</b> I close.", "r")]),
    ]) + look("from 9:00 to 6:00 과 until 6:00 은 뭐가 다를까?",
      "from ~ to ~ 는 <b>시작과 끝</b>을 둘 다 말해요. until 은 <b>끝나는 때</b>만 말하고, 그때까지 <b>계속</b> 한다는 뜻이에요.") + rule(
      "<b>from</b> A <b>to</b> B = A부터 B까지: from June to September<br><b>until</b> = ~까지 계속: Please stay until 3:00."),
  "qs": [q("The library is open ____ 9:00 to 5:00.", ["from", "at"], 0, "시작과 끝 → <b>from</b> 9:00 to 5:00."),
         q("Let's play ____ lunchtime.", ["until", "on"], 0, "점심때까지 <b>계속</b> 놀자 → <b>until</b>.")]},
 {"tag": "3단계 · 학교 연극", "title": "before · after · during",
  "html": comic("🎭 핍과 모모가 연극을 해요", [
      ("📖", [(PANDA, "Let's practice <b class=\"v\">before</b> the show!", "l"), (FOX, "Good idea!", "r")]),
      ("📵", [(BEAR, "Don't use your phone <b class=\"r\">during</b> the show.", "l"), (FOX_Q, "OK!", "r")]),
      ("🎉", [(PANDA, "Good luck! I'll see you <b class=\"v\">after</b> the show!", "l")]),
    ]) + look("연극 전, 연극하는 동안, 연극 끝나고. 각각 어떤 말을 썼을까?",
      "연극 <b>전</b> → before, 연극<b>하는 동안</b> → during, 연극 <b>끝나고</b> → after") + rule(
      "<b>before</b> = ~전에 · <b>after</b> = ~후에 · <b>during</b> + 일·행사 = ~하는 동안<br>"
      "during the movie, during class, during the holidays"),
  "qs": [q("Wash your hands ____ dinner.", ["before", "during"], 0, "밥 먹기 <b>전에</b> 손 씻기 → <b>before</b>."),
         q("Don't talk ____ the test.", ["after", "during"], 1, "시험 <b>보는 동안</b> → <b>during</b>.")]},
 {"tag": "4단계 · 기다리는 시간", "title": "for · in",
  "html": comic("⏰ 공연을 기다려요", [
      ("🕒🕓🕔", [(FOX, "We talked <b class=\"v\">for</b> three hours!", "l"), (PANDA, "That's long!", "r")]),
      ("⏳", [(BEAR, "The show starts <b class=\"r\">in</b> five minutes!", "l"), (PANDA_Q, "Five minutes? Let's hurry!", "r")]),
    ]) + look("during three hours, after five minutes 라고 하면 왜 틀릴까?",
      "three hours 처럼 <b>숫자로 된 시간 길이</b>는 for. \"지금부터 5분 뒤\"는 in five minutes 라고 해요.", FOX_T) + rule(
      "<b>for</b> + 시간 길이: for three hours, for two days (during three hours ❌)<br>"
      "<b>in</b> + 시간 = 지금부터 ~후에: in five minutes, in an hour (after two hours ❌)"),
  "qs": [q("I waited ____ twenty minutes.", ["for", "during"], 0, "twenty minutes(시간 길이) → <b>for</b>."),
         q("The bus will come ____ ten minutes.", ["in", "after"], 0, "지금부터 10분 뒤 → <b>in</b> ten minutes.")]},
]

ABOX = ["in", "on", "at", "from"]
final = [
 # A 알맞은 칸에 쓰기 (in / on / at / from)
 q("____ 7:35 p.m.", ABOX, 2, "시각 → <b>at</b> 7:35 p.m.", "15-A1 7:35", "at"),
 q("____ Saturday evening", ABOX, 1, "요일 + 저녁도 <b>on</b>: on Saturday evening.", "15-A6 Saturday evening", "on"),
 q("____ July 3rd", ABOX, 1, "날짜 → <b>on</b> July 3rd.", "15-A8 July 3rd", "on"),
 q("____ 1999", ABOX, 0, "연도 → <b>in</b> 1999.", "15-A9 1999", "in"),
 q("____ night", ABOX, 2, "night 는 <b>at</b> night. (in the evening 과 다르게 외워요)", "15-A10 night", "at"),
 # B 고르기
 q("Our vacation is ____ August 10th to August 17th.", ["from", "on"], 0, "시작과 끝 → <b>from</b> ~ to ~.", "15-B2 from", "fromto"),
 q("Will you please call me ____ Thursday morning?", ["to", "on"], 1, "요일 + 아침 → <b>on</b> Thursday morning.", "15-B3 on Thursday", "on"),
 q("I'll be 30 years old ____ 2035.", ["on", "in"], 1, "연도 → <b>in</b> 2035.", "15-B4 in 2035", "in"),
 q("The last bus came ____ 11:30.", ["on", "at"], 1, "시각 → <b>at</b> 11:30.", "15-B6 at 11:30", "at"),
 q("No one is home ____ the afternoon.", ["on", "in"], 1, "오후 → <b>in</b> the afternoon.", "15-B7 in the afternoon", "in"),
 # C 고르기
 q("Wash your hands ____ lunch.", ["before", "until"], 0, "점심 먹기 <b>전에</b> → <b>before</b>.", "15-C1 before", "beforeafter"),
 q("The plane will arrive ____ an hour.", ["after", "in"], 1, "지금부터 한 시간 뒤 → <b>in</b> an hour.", "15-C2 in an hour", "inlater"),
 q("Mom was tired ____ her long workday.", ["after", "for"], 0, "긴 일이 <b>끝난 후</b> → <b>after</b>.", "15-C3 after", "beforeafter"),
 q("The store is open ____ 10:00 p.m.", ["for", "until"], 1, "밤 10시<b>까지 계속</b> → <b>until</b>.", "15-C4 until", "until"),
 q("Grandma lived with us ____ two months.", ["for", "during"], 0, "two months(시간 길이) → <b>for</b>.", "15-C5 for", "for"),
 q("We don't have to study ____ the holidays.", ["in", "during"], 1, "방학<b>인 동안</b> → <b>during</b> the holidays.", "15-C7 during", "during"),
 # D 짝 맞추기
 q("Don't use your phone ____", ["during the movie.", "for two days.", "in an hour."], 0, "영화 <b>보는 동안</b> → during the movie.", "15-D1 during the movie", "during"),
 q("The big storm will last ____", ["before class.", "for two days.", "during the movie."], 1, "이틀 <b>동안</b>(시간 길이) → for two days.", "15-D2 for two days", "for"),
 q("You have to finish your homework ____", ["before class.", "for two days.", "until 11 a.m. last Sunday."], 0, "수업 <b>전에</b> 끝내야 해요 → before class.", "15-D3 before class", "beforeafter"),
 q("She slept ____", ["before class.", "until 11 a.m. last Sunday.", "during the movie."], 1, "11시<b>까지 계속</b> 잤어요 → until 11 a.m. last Sunday.", "15-D5 until 11", "until"),
]

B = Bank(15)
b = B.add
# at
b("at", "I go to bed ____ 9:30.", ["at", "on"], 0, "시각 → <b>at</b> 9:30.")
b("at", "The movie starts ____ 7:00 p.m.", ["at", "in"], 0, "시각 → <b>at</b> 7:00 p.m.")
b("at", "We eat lunch ____ noon.", ["at", "on"], 0, "noon(낮 12시) → <b>at</b> noon.")
b("at", "Owls hunt ____ night.", ["at", "in"], 0, "night 는 <b>at</b> night.")
b("at", "School starts ____ 8:40.", ["at", "on"], 0, "시각 → <b>at</b> 8:40.")
# on
b("on", "I have a piano lesson ____ Tuesday.", ["on", "in"], 0, "요일 → <b>on</b> Tuesday.")
b("on", "My birthday is ____ May 5th.", ["on", "in"], 0, "날짜 → <b>on</b> May 5th.")
b("on", "We go swimming ____ Sunday afternoon.", ["on", "in"], 0, "요일 + 오후 → <b>on</b> Sunday afternoon.")
b("on", "Let's meet ____ Friday.", ["on", "at"], 0, "요일 → <b>on</b> Friday.")
b("on", "The test is ____ October 2nd.", ["on", "at"], 0, "날짜 → <b>on</b> October 2nd.")
# in
b("in", "It snows a lot ____ the winter.", ["in", "on"], 0, "계절 → <b>in</b> the winter.")
b("in", "I was born ____ 2016.", ["in", "on"], 0, "연도 → <b>in</b> 2016.")
b("in", "School starts ____ March.", ["in", "on"], 0, "달 → <b>in</b> March.")
b("in", "I read books ____ the evening.", ["in", "at"], 0, "저녁 → <b>in</b> the evening.")
b("in", "We go to the beach ____ the summer.", ["in", "at"], 0, "계절 → <b>in</b> the summer.")
b("in", "Dad jogs ____ the morning.", ["in", "on"], 0, "아침 → <b>in</b> the morning.")
# from ~ to ~
b("fromto", "I study ____ 4:00 to 5:00.", ["from", "at"], 0, "시작과 끝 → <b>from</b> 4:00 to 5:00.")
b("fromto", "The museum is open ____ Tuesday to Sunday.", ["from", "on"], 0, "시작과 끝 → <b>from</b> Tuesday to Sunday.")
b("fromto", "We have vacation from July ____ August.", ["to", "on"], 0, "from A <b>to</b> B.")
b("fromto", "The class is ____ 1:00 to 1:40.", ["from", "in"], 0, "시작과 끝 → <b>from</b> 1:00 to 1:40.")
# before / after
b("beforeafter", "Put on your shoes ____ you go outside.", ["before", "during"], 0, "나가기 <b>전에</b> 신발 신기 → <b>before</b>.")
b("beforeafter", "We play soccer ____ school.", ["after", "during"], 0, "학교 <b>끝나고</b> → <b>after</b> school.")
b("beforeafter", "Let's have dessert ____ dinner.", ["after", "until"], 0, "저녁 먹은 <b>후에</b> 디저트 → <b>after</b>.")
b("beforeafter", "I was tired ____ the long game.", ["after", "for"], 0, "긴 경기가 <b>끝난 후</b> → <b>after</b>.")
b("beforeafter", "Do your homework ____ dinner.", ["before", "until"], 0, "저녁 먹기 <b>전에</b> → <b>before</b>.")
b("beforeafter", "We had ice cream ____ the movie.", ["after", "for"], 0, "영화 <b>끝나고</b> → <b>after</b>.")
# during
b("during", "Don't talk ____ the test.", ["during", "for"], 0, "시험 <b>보는 동안</b> → <b>during</b>.")
b("during", "I fell asleep ____ the movie.", ["during", "for"], 0, "영화 <b>보는 동안</b> → <b>during</b>.")
b("during", "Don't eat ____ class.", ["during", "for"], 0, "수업<b>하는 동안</b> → <b>during</b> class.")
b("during", "We visited Grandma ____ the holidays.", ["during", "for"], 0, "방학<b>인 동안</b> → <b>during</b>.")
# for
b("for", "I waited ____ twenty minutes.", ["for", "during"], 0, "twenty minutes(시간 길이) → <b>for</b>.")
b("for", "We stayed in Busan ____ three days.", ["for", "during"], 0, "three days(시간 길이) → <b>for</b>.")
b("for", "She practiced the piano ____ an hour.", ["for", "during"], 0, "an hour(시간 길이) → <b>for</b>.")
b("for", "They talked ____ two hours.", ["for", "during"], 0, "two hours(시간 길이) → <b>for</b>.")
b("for", "Boil the eggs ____ ten minutes.", ["for", "until"], 0, "ten minutes(시간 길이) → <b>for</b>.")
# until
b("until", "I'll wait here ____ 5:00.", ["until", "for"], 0, "5시<b>까지 계속</b> → <b>until</b>.")
b("until", "The pool is open ____ 8:00 p.m.", ["until", "for"], 0, "밤 8시<b>까지 계속</b> → <b>until</b>.")
b("until", "Let's play ____ lunchtime.", ["until", "for"], 0, "점심때<b>까지 계속</b> → <b>until</b>.")
b("until", "He slept ____ noon.", ["until", "for"], 0, "낮 12시<b>까지 계속</b> → <b>until</b>.")
# in (~후에)
b("inlater", "The bus will come ____ ten minutes.", ["in", "after"], 0, "지금부터 10분 뒤 → <b>in</b> ten minutes.")
b("inlater", "Dinner will be ready ____ five minutes.", ["in", "during"], 0, "지금부터 5분 뒤 → <b>in</b> five minutes.")
b("inlater", "I'll be back ____ an hour.", ["in", "until"], 0, "지금부터 한 시간 뒤 → <b>in</b> an hour.")
b("inlater", "The show starts ____ two minutes.", ["in", "for"], 0, "지금부터 2분 뒤 → <b>in</b> two minutes.")
b("inlater", "The train leaves ____ half an hour.", ["in", "on"], 0, "지금부터 30분 뒤 → <b>in</b> half an hour.")

save(sys.argv[1], 15, "Galaxy Grammar 2 · Unit 15",
     "grammer galaxy2.pdf (Google Drive) Unit 15: Prepositions of Time",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. 먼저 <b>\"몇 시? 무슨 요일? 몇 월? 얼마 동안? 언제까지?\"</b> 중 무엇을 말하는지 생각하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 시각 at, 요일·날짜 on, 달·계절·연도·아침 in · from A to B · before 전 / after 후 / during 하는 동안 · "
     "for + 시간 길이 · until 까지 계속 · in five minutes = 5분 뒤")
