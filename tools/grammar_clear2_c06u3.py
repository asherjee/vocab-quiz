# 중학영문법 클리어 2 Chapter 6 Unit 3 (주의해야 할 수동태) → content/grammar/clear2-c06u3.json
# 실전 20 = K2(개념 우선 확인) + A4 + B4 + C4 + M5(30초 완성 map) + E1(책 설명 예문)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "verbphrase": "동사구의 수동태 (동사만 be+p.p., 뒤의 전치사·부사는 그대로)",
    "verbphraseby": "동사구 + by 행위자 (전치사·부사를 빼지 않고 by와 연이어 쓰기)",
    "intransitive": "수동태 불가 ① 목적어 없는 자동사 (appear, disappear, happen, arrive 등)",
    "stative": "수동태 불가 ② 상태·소유 타동사 (have, resemble, become, fit 등)",
    "prepwith": "be + p.p. + with (filled / satisfied / covered / pleased with)",
    "prepinat": "be interested in (~에 관심) · be surprised at (~에 놀라다)",
    "prepofabout": "be tired of (~에 싫증) · be worried about (~에 대해 걱정)",
}

steps = [
 {"tag": "1단계 · 동아리 회의", "title": "동사구의 수동태",
  "html": comic("📋 학교 동아리 축제 준비 회의 중이에요", [
      ("🗓️", [(FOX, "Our club meeting <b class=\"v\">was put off</b> until Friday.", "l"), (PANDA_Q, "Really? Why? Is the teacher busy?", "r")]),
      ("🐶", [(BEAR, "The dogs at the shelter <b class=\"v\">are looked after</b> by volunteers.", "l"), (PANDA, "And Mr. Kim <b class=\"r\">is looked up to by</b> all the students!", "r")]),
    ]) + look("put off, look after, look up to 가 수동태로 바뀔 때 뒤의 off, after, up to 는 어떻게 됐을까?",
      "<b>하나도 빠지지 않고 그대로 남았어요!</b> 동사구는 전체를 하나의 동사처럼 취급해 동사만 <b>be + p.p.</b>로 바꾸고, 뒤의 부사·전치사는 그대로 붙입니다. 행위자 <b>by + 목적격</b>이 바로 뒤따르면 <code>looked up to by</code>처럼 전치사가 연이어 올 수도 있어요.") + rule(
      "<b>동사구의 수동태</b>: 동사만 <b>be + p.p.</b>로 바꾸고 뒤의 전치사·부사는 그대로 유지<br>"
      "• look up to → <b>be looked up to (by ~)</b> (~에게 존경받다)<br>"
      "• look after / take care of → <b>be looked after / be taken care of (by ~)</b> (~에게 돌보아지다)<br>"
      "• put off → <b>be put off</b> (미뤄지다) · laugh at → <b>be laughed at by</b> (~에게 놀림받다)<br>"
      "⚠️ <b>시험 포인트</b>: by 앞에서 전치사를 빼먹지 않도록 주의! (was taken care by ❌ → <b>was taken care of by</b> ⭕)"),
  "qs": [q("The sports day will ____ because of the rain.", ["be put off", "be put"], 0, "동사구 put off 의 <b>off</b>를 빼면 안 됩니다 → <b>be put off</b>."),
         q("The puppy was ____ my older brother.", ["taken care by", "taken care of by"], 1, "동사구 take care of 뒤에 행위자 by가 바로 이어집니다 → <b>taken care of by</b>.")]},
 {"tag": "2단계 · 과학실과 복도", "title": "수동태 불가 ① 자동사",
  "html": comic("🧪 쉬는 시간, 창밖을 보며 이야기를 나눠요", [
      ("🌈", [(FOX, "Look outside! A rainbow suddenly <b class=\"v\">appeared</b>!", "l"), (PANDA_Q, "Wait, shouldn't we say 'was appeared'?", "r")]),
      ("⚡", [(BEAR, "No! Accidents can <b class=\"v\">happen</b> anywhere, and we never say '<b class=\"r\">be happened</b>'.", "l"), (PANDA, "Aha! Those verbs don't have an object, so no passive!", "r")]),
    ]) + look("우리말로 '나타났다', '일어날 수 있다'를 영어로 쓸 때 왜 was appeared, be happened 는 틀릴까?",
      "수동태는 능동태의 <b>목적어</b>가 주어로 나오는 문장입니다. <b>appear, happen, arrive</b> 같은 <b>자동사</b>는 목적어가 없기 때문에 수동태로 만들 수 없어요.", PANDA_T) + rule(
      "<b>수동태 불가 ① 목적어가 없는 자동사</b> (능동태로만 사용)<br>"
      "• <b>appear</b> (나타나다) · <b>disappear</b> (사라지다) · <b>happen</b> (일어나다)<br>"
      "• <b>seem</b> (~인 것 같다) · <b>arrive</b> (도착하다) · <b>consist</b> (구성되다)<br>"
      "예: A rainbow <b>appeared</b>. (was appeared ❌) / Accidents can <b>happen</b>. (can be happened ❌)"),
  "qs": [q("My eraser suddenly ____ from my desk.", ["disappeared", "was disappeared"], 0, "disappear는 목적어가 없는 자동사이므로 수동태 불가 → <b>disappeared</b>."),
         q("The train will ____ at the station at 7:00.", ["be arrived", "arrive"], 1, "arrive는 자동사이므로 수동태로 쓰지 않습니다 → <b>arrive</b>.")]},
 {"tag": "3단계 · 사진첩 구경", "title": "수동태 불가 ② 상태·소유 타동사",
  "html": comic("📷 점심시간에 사진첩과 카메라를 구경해요", [
      ("📸", [(FOX, "I <b class=\"v\">have</b> a vintage camera from my dad.", "l"), (PANDA_T, "It has an object, so can I say 'It <b class=\"r\">is had</b> by you'?", "r")]),
      ("👟", [(BEAR, "Nope! Verbs like <b class=\"v\">have</b>, <b class=\"v\">resemble</b>, and <b class=\"v\">fit</b> aren't used in the passive.", "l"), (FOX, "Right! You <b class=\"v\">resemble</b> your mom, and those shoes <b class=\"v\">fit</b> you well.", "r")]),
    ]) + look("have, resemble, fit 은 뒤에 목적어가 있는데도 왜 수동태로 쓰지 않을까?",
      "대상에 동작을 가하는 동사가 아니라 <b>소유나 상태</b>를 나타내는 타동사이기 때문이에요. '~을 가지고 있다 / 닮았다 / 잘 맞다'는 수동태로 바꾸지 않고 능동태로만 씁니다.", FOX_T) + rule(
      "<b>수동태 불가 ② 상태·소유를 나타내는 타동사</b> (목적어가 있어도 수동태 불가)<br>"
      "• <b>have</b> (가지다) · <b>possess</b> (소유하다) · <b>resemble</b> (닮다)<br>"
      "• <b>become</b> (~이 되다) · <b>fit</b> (크기가 잘 맞다)<br>"
      "예: I <b>have</b> an old camera. (is had ❌) / Paul <b>resembles</b> his father. (is resembled ❌)"),
  "qs": [q("Jimin ____ his older sister a lot.", ["resembles", "is resembled by"], 0, "resemble(닮다)은 상태 타동사로 수동태 불가 → <b>resembles</b>."),
         q("This jacket ____ me perfectly.", ["is fitted by", "fits"], 1, "fit(잘 맞다)은 상태 타동사로 수동태로 쓰지 않습니다 → <b>fits</b>.")]},
 {"tag": "4단계 · 시험 뒤 여행 계획", "title": "by 이외의 전치사를 쓰는 수동태",
  "html": comic("🏔️ 중간고사가 끝나고 여행 이야기를 나눠요", [
      ("📝", [(PANDA, "Before the exam, I was <b class=\"r\">worried about</b> math and <b class=\"r\">tired of</b> studying.", "l"), (FOX, "Me too! Now I'm <b class=\"v\">satisfied with</b> my score!", "r")]),
      ("❄️", [(BEAR, "Great job! Look—the mountain is <b class=\"v\">covered with</b> snow.", "l"), (FOX_Q, "Whoa! I'm <b class=\"r\">surprised at</b> the view and <b class=\"r\">interested in</b> hiking now!", "r")]),
    ]) + look("worried, tired, satisfied, covered, surprised, interested 뒤에 by 대신 어떤 전치사가 왔을까?",
      "수동태라고 항상 by를 쓰는 게 아니라, <b>감정이나 상태를 나타내는 수동태 표현</b>은 동사마다 짝이 되는 전치사(<b>with, of, about, in, at</b>)가 정해져 있어요.") + rule(
      "<b>by 이외의 전치사를 쓰는 수동태 표현 (필수 8개)</b><br>"
      "• <b>with</b>: be <b>filled with</b> (~으로 가득 차다) · be <b>satisfied with</b> (~에 만족하다) · be <b>covered with</b> (~으로 덮여 있다) · be <b>pleased with</b> (~에 기뻐하다)<br>"
      "• <b>of / about</b>: be <b>tired of</b> (~에 싫증이 나다) · be <b>worried about</b> (~에 대해 걱정하다)<br>"
      "• <b>in / at</b>: be <b>interested in</b> (~에 관심이 있다) · be <b>surprised at(by)</b> (~에 놀라다)"),
  "qs": [q("The classroom was filled ____ loud laughter.", ["with", "by"], 0, "~으로 가득 차다 = <b>be filled with</b>."),
         q("Minho is interested ____ making short videos.", ["at", "in"], 1, "~에 관심이 있다 = <b>be interested in</b>.")]},
]

ABOX = ["of", "with", "in", "at"]
final = [
 # 개념 우선 확인 (0 → K)
 q("(그는 친구들의 놀림을 받았다.) 옳은 문장은?",
   ["He was laughed at his friends.", "He was laughed at by his friends."], 1,
   "동사구 laugh at 의 수동태 뒤에 행위자 by가 이어져야 합니다 → <b>He was laughed at by his friends.</b>",
   "6-3-K1 laughed at by", "verbphraseby"),
 q("(그 정원은 꽃으로 가득 차 있다.) 옳은 문장은?",
   ["The garden is filled by flowers.", "The garden is filled with flowers."], 1,
   "~으로 가득 차다는 by 대신 with를 씁니다 → <b>The garden is filled with flowers.</b>",
   "6-3-K2 filled with", "prepwith"),
 # A 알맞은 전치사 고르기
 q("Emily is interested ____ K-pop.", ABOX, 2, "~에 흥미가(관심이) 있다 = <b>be interested in</b>.", "6-3-A1 interested in", "prepinat"),
 q("I was surprised ____ his behavior.", ABOX, 3, "~에 놀라다 = <b>be surprised at</b>.", "6-3-A2 surprised at", "prepinat"),
 q("I am tired ____ eating salad every day.", ABOX, 0, "~에 싫증이 나다 = <b>be tired of</b>.", "6-3-A3 tired of", "prepofabout"),
 q("They were pleased ____ his success.", ["of", "with", "in", "on"], 1, "~에 기뻐하다 = <b>be pleased with</b>.", "6-3-A4 pleased with", "prepwith"),
 # B 어법에 맞게 고치기
 q("어법에 맞게 고친 문장은? (원문: A rabbit was run over a car.)",
   ["A rabbit was run over by a car.", "A rabbit was run over a car.", "A rabbit was run by a car.", "A rabbit ran over by a car."], 0,
   "동사구 run over 뒤에 행위자 by가 필요합니다 → <b>A rabbit was run over by a car.</b>",
   "6-3-B1 run over by", "verbphraseby"),
 q("어법에 맞게 고친 문장은? (원문: He brought up by his grandmother.)",
   ["He brought up by his grandmother.", "He was brought up by his grandmother.", "He was brought by his grandmother.", "He was bring up by his grandmother."], 1,
   "할머니에 의해 길러졌다는 과거 수동태(be+p.p.)가 필요합니다 → <b>He was brought up by his grandmother.</b>",
   "6-3-B2 brought up", "verbphrase"),
 q("어법에 맞게 고친 문장은? (원문: The singer was appeared on the stage.)",
   ["The singer was appeared on the stage.", "The singer is appeared on the stage.", "The singer appeared on the stage.", "The singer appeared by the stage."], 2,
   "appear는 목적어가 없는 자동사로 수동태 불가 → <b>The singer appeared on the stage.</b>",
   "6-3-B3 appeared", "intransitive"),
 q("어법에 맞게 고친 문장은? (원문: Many good things can be happened to us.)",
   ["Many good things can be happened to us.", "Many good things can happen to us.", "Many good things can happened to us.", "Many good things are happened to us."], 1,
   "happen은 자동사로 수동태 불가, 조동사 can 뒤에는 동사원형 → <b>Many good things can happen to us.</b>",
   "6-3-B4 can happen", "intransitive"),
 # C 우리말에 맞게 문장 완성하기
 q("(그녀는 수학 시험에 대해 걱정한다.) She ____ the math test.",
   ["is worried about", "is worried of", "is worried in", "was worried about"], 0,
   "현재시제 + ~에 대해 걱정하다(be worried about) → <b>is worried about</b>.",
   "6-3-C1 worried about", "prepofabout"),
 q("(그 오래된 가구는 먼지로 덮여 있었다.) The old furniture ____ dust.",
   ["is covered with", "was covered with", "was covered of", "were covered with"], 1,
   "과거시제 + 불가산 단수 주어(furniture) + be covered with → <b>was covered with</b>.",
   "6-3-C2 covered with", "prepwith"),
 q("(우리의 여행은 미뤄질 것이다.) Our trip ____.",
   ["will put off", "will be put", "will be put off", "will be putted off"], 2,
   "조동사 수동태(will be p.p.) + 동사구 put off(put의 과거분사는 put) → <b>will be put off</b>.",
   "6-3-C3 will be put off", "verbphrase"),
 q("(그 고양이는 내 여동생에 의해 돌보아졌다.) The cat ____ my sister.",
   ["was taken care by", "was taken care of", "took care of by", "was taken care of by"], 3,
   "과거 수동태 + 동사구 take care of + 행위자 by → <b>was taken care of by</b>.",
   "6-3-C4 taken care of by", "verbphraseby"),
 # 30초 완성 map (M)
 q("He ____ by everyone.", ["looked up to", "was looked up to"], 1,
   "뒤에 by everyone이 있으므로 수동태(존경받았다) → <b>was looked up to</b>.",
   "6-3-M1 looked up to", "verbphrase"),
 q("The cat ____ on the roof.", ["appeared", "was appeared"], 0,
   "appear는 목적어가 없는 자동사이므로 수동태 불가 → <b>appeared</b>.",
   "6-3-M2 appeared", "intransitive"),
 q("I ____ my parents.", ["don't resemble", "am not resembled with"], 0,
   "resemble(닮다)은 상태 타동사로 수동태 불가 → <b>don't resemble</b>.",
   "6-3-M3 resemble", "stative"),
 q("I'm tired ____ cold weather.", ["of", "with", "at"], 0,
   "~에 싫증이 나다 = <b>be tired of</b>.",
   "6-3-M4 tired of", "prepofabout"),
 q("We're satisfied ____ the results.", ["of", "with", "in"], 1,
   "~에 만족하다 = <b>be satisfied with</b>.",
   "6-3-M5 satisfied with", "prepwith"),
 # 책 설명 예문 보충 (E)
 q("(나는 오래된 카메라를 가지고 있다.) 어법에 맞는 문장은?",
   ["I have an old camera.", "An old camera is had by me.", "An old camera was had by me."], 0,
   "have(가지다)는 소유를 나타내는 타동사로 수동태 불가 → <b>I have an old camera.</b>",
   "6-3-E1 have", "stative"),
]

B = Bank("6-3")
b = B.add
# verbphrase (7)
b("verbphrase", "The outdoor concert will ____ because of the heavy snow.", ["be put off", "be put", "put off"], 0,
  "동사구 put off(미루다)는 off를 그대로 유지합니다 → <b>be put off</b>.")
b("verbphrase", "The baseball game ____ until next Tuesday.", ["put off", "was put off", "was putted off"], 1,
  "경기가 미뤄졌다는 과거 수동태(put-put-put) → <b>was put off</b>.")
b("verbphrase", "The twins ____ well in that warm home.", ["brought up", "were brought up", "were bring up"], 1,
  "bring up(기르다)의 과거 수동태 → <b>were brought up</b>.")
b("verbphrase", "The sick puppies ____ carefully at the animal clinic.", ["are looked after", "looked after", "are looked"], 0,
  "look after(돌보다)의 수동태는 after를 빼지 않습니다 → <b>are looked after</b>.")
b("verbphrase", "The lights must ____ before you leave the classroom.", ["turn off", "be turned", "be turned off"], 2,
  "동사구 turn off(끄다)의 조동사 수동태 → <b>be turned off</b>.")
b("verbphrase", "The classroom plants ____ every morning.", ["take care of", "are taken care of", "are taken care"], 1,
  "take care of(돌보다)의 수동태는 of까지 유지합니다 → <b>are taken care of</b>.")
b("verbphrase", "That brave firefighter ____ all over the country.", ["is looked up to", "looks up to", "is look up to"], 0,
  "look up to(존경하다)의 수동태는 up to를 그대로 씁니다 → <b>is looked up to</b>.")
# verbphraseby (6)
b("verbphraseby", "Minji's strange hat ____ some boys.", ["was laughed at by", "was laughed at", "was laughed by"], 0,
  "동사구 laugh at 뒤에 행위자 by가 연이어 옵니다 → <b>was laughed at by</b>.")
b("verbphraseby", "The stray kitten ____ our neighbors.", ["was taken care by", "was taken care of by", "took care of by"], 1,
  "take care of 뒤에 by를 붙여 전치사가 연이어 나옵니다 → <b>was taken care of by</b>.")
b("verbphraseby", "The dropped bag ____ a bus on the street.", ["was run by", "ran over by", "was run over by"], 2,
  "동사구 run over 뒤에 행위자 by가 필요합니다 → <b>was run over by</b>.")
b("verbphraseby", "The little boy ____ his older sister while Mom was out.", ["was looked after by", "was looked after", "looked after by"], 0,
  "look after 뒤에 행위자 by를 붙여 씁니다 → <b>was looked after by</b>.")
b("verbphraseby", "(박 박사님은 많은 젊은 과학자들에게 존경받는다.) Dr. Park ____ many young scientists.", ["is looked up by", "is looked up to by", "looks up to by"], 1,
  "동사구 look up to 뒤에 행위자 by를 연이어 씁니다 → <b>is looked up to by</b>.")
b("verbphraseby", "The famous pianist ____ his grandfather.", ["was brought up by", "was brought up", "brought up by"], 0,
  "bring up(기르다) 뒤에 행위자 by를 붙입니다 → <b>was brought up by</b>.")
# intransitive (6)
b("intransitive", "A bright star ____ in the night sky.", ["was appeared", "appeared"], 1,
  "appear(나타나다)는 자동사이므로 수동태 불가 → <b>appeared</b>.")
b("intransitive", "The dark clouds ____ after the wind blew.", ["disappeared", "were disappeared"], 0,
  "disappear(사라지다)는 자동사이므로 수동태 불가 → <b>disappeared</b>.")
b("intransitive", "A big earthquake ____ in that city last year.", ["was happened", "happened"], 1,
  "happen(일어나다)은 자동사이므로 수동태 불가 → <b>happened</b>.")
b("intransitive", "The package ____ at my house this morning.", ["arrived", "was arrived"], 0,
  "arrive(도착하다)는 자동사이므로 수동태 불가 → <b>arrived</b>.")
b("intransitive", "The new math problem ____ very difficult.", ["is seemed", "seems"], 1,
  "seem(~인 것 같다)은 자동사이므로 수동태 불가 → <b>seems</b>.")
b("intransitive", "Our science team ____ of five students.", ["consists", "is consisted"], 0,
  "consist of(~로 구성되다)는 자동사이므로 수동태 불가 → <b>consists</b>.")
# stative (5)
b("stative", "(우리 삼촌은 작은 빵집을 가지고 있다.) 어법에 맞는 문장은?",
  ["My uncle has a small bakery.", "A small bakery is had by my uncle."], 0,
  "have(가지다)는 소유 타동사로 수동태로 쓰지 않습니다 → <b>My uncle has a small bakery.</b>")
b("stative", "Sora ____ her grandmother in many ways.", ["is resembled by", "resembles"], 1,
  "resemble(닮다)은 상태 타동사로 수동태 불가 → <b>resembles</b>.")
b("stative", "These new sneakers ____ me very well.", ["fit", "are fitted by"], 0,
  "fit(잘 맞다)은 상태 타동사로 수동태 불가 → <b>fit</b>.")
b("stative", "(지호는 훌륭한 의사가 되었다.) 어법에 맞는 문장은?",
  ["A great doctor was become by Jiho.", "Jiho became a great doctor."], 1,
  "become(~이 되다)은 상태 변화를 나타내며 수동태 불가 → <b>Jiho became a great doctor.</b>")
b("stative", "(그 박물관은 많은 오래된 그림들을 가지고 있다.) 어법에 맞는 문장은?",
  ["The museum has many old paintings.", "Many old paintings are had by the museum."], 0,
  "have(가지고 있다)는 소유를 나타내는 동사로 수동태로 쓰지 않습니다 → <b>The museum has many old paintings.</b>")
# prepwith (8)
b("prepwith", "The stadium was filled ____ cheering fans.", ["with", "at", "of"], 0, "~으로 가득 차다 = <b>be filled with</b>.")
b("prepwith", "Her backpack is always filled ____ comic books.", ["at", "with", "by"], 1, "~으로 가득 차다 = <b>be filled with</b>.")
b("prepwith", "Are you satisfied ____ your new smartphone?", ["of", "in", "with"], 2, "~에 만족하다 = <b>be satisfied with</b>.")
b("prepwith", "The coach was satisfied ____ our teamwork today.", ["with", "at", "of"], 0, "~에 만족하다 = <b>be satisfied with</b>.")
b("prepwith", "The quiet street was covered ____ yellow leaves.", ["of", "with", "at"], 1, "~으로 덮여 있다 = <b>be covered with</b>.")
b("prepwith", "The roof of the cabin is covered ____ thick ice.", ["with", "of", "at"], 0, "~으로 덮여 있다 = <b>be covered with</b>.")
b("prepwith", "Mom was pleased ____ the birthday card I made.", ["in", "of", "with"], 2, "~에 기뻐하다 = <b>be pleased with</b>.")
b("prepwith", "The teacher was pleased ____ our science project.", ["of", "with", "in"], 1, "~에 기뻐하다 = <b>be pleased with</b>.")
# prepinat (6)
b("prepinat", "My younger brother is interested ____ space science.", ["in", "with", "of"], 0, "~에 관심이 있다 = <b>be interested in</b>.")
b("prepinat", "Many teenagers are interested ____ webtoons.", ["at", "in", "with"], 1, "~에 관심이 있다 = <b>be interested in</b>.")
b("prepinat", "Yuna is very interested ____ Korean history.", ["of", "with", "in"], 2, "~에 관심이 있다 = <b>be interested in</b>.")
b("prepinat", "Everyone was surprised ____ the sudden rain.", ["at", "with", "of"], 0, "~에 놀라다 = <b>be surprised at</b>.")
b("prepinat", "I was surprised ____ his high jump record.", ["in", "at", "of"], 1, "~에 놀라다 = <b>be surprised at</b>.")
b("prepinat", "We were surprised ____ the price of the concert ticket.", ["with", "in", "at"], 2, "~에 놀라다 = <b>be surprised at</b>.")
# prepofabout (6)
b("prepofabout", "I'm tired ____ waiting for the slow bus every morning.", ["of", "with", "at"], 0, "~에 싫증이 나다 = <b>be tired of</b>.")
b("prepofabout", "He is tired ____ eating instant noodles for dinner.", ["in", "of", "at"], 1, "~에 싫증이 나다 = <b>be tired of</b>.")
b("prepofabout", "She is tired ____ playing the same mobile game.", ["with", "in", "of"], 2, "~에 싫증이 나다 = <b>be tired of</b>.")
b("prepofabout", "My parents are worried ____ my late bedtime.", ["about", "of", "in"], 0, "~에 대해 걱정하다 = <b>be worried about</b>.")
b("prepofabout", "Don't be worried ____ the English speaking test.", ["with", "about", "of"], 1, "~에 대해 걱정하다 = <b>be worried about</b>.")
b("prepofabout", "Hana was worried ____ her sick dog all night.", ["at", "in", "about"], 2, "~에 대해 걱정하다 = <b>be worried about</b>.")

save(sys.argv[1], "6-3", "중학영문법 클리어 2 · Chapter 6 Unit 3",
     "중학영문법클리어2.pdf (Google Drive) Chapter 6 Unit 3: 주의해야 할 수동태",
     CONCEPTS,
     "이제 책 연습문제를 섞어서 풀어 봅니다. <b>동사구의 전치사·부사 유지 여부, 수동태 불가 동사(자동사·상태/소유 타동사), by 이외의 전치사 짝</b>을 먼저 확인하세요. 답을 고르면 바로 해설이 나옵니다.",
     steps, final, B.items,
     "⭐ <b>정리</b> · 동사구 수동태는 동사만 be+p.p. (전치사·부사 유지, by와 연이어 쓰기) · "
     "수동태 불가: 자동사(appear, disappear, happen, arrive, seem, consist) & 상태·소유 타동사(have, resemble, become, possess, fit) · "
     "with(filled·satisfied·covered·pleased) / of(tired) / about(worried) / in(interested) / at(surprised)")
