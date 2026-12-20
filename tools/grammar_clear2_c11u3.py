# 중학영문법 클리어 2 Chapter 11 Unit 3 (관계대명사 what, 관계대명사의 생략) → content/grammar/clear2-c11u3.json
# 책 문제 추출: out.json 대조. 실전 20 = K2 + A5 + B5 + C4 + M4
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "whatrole": "관계대명사 what = ~하는 것 (선행사 포함, 주어·목적어·보어)",
    "whatvs": "선행사 유무 구별 (선행사 있으면 that·who·which, 없으면 what)",
    "whatcomp": "what(관계대명사 vs 의문사) · that(관계대명사 vs 접속사) 구별",
    "omitobj": "목적격 관계대명사 who(m)·which·that 생략",
    "omitbe": "「주격 관계대명사 + be동사」 생략 (뒤에 현재분사·과거분사)",
    "noomit": "생략 불가 (단독 주격 관계대명사 · 관계대명사 what)",
}

steps = [
 {
  "tag": "1단계 · 동아리 축제 준비",
  "title": "관계대명사 what (~하는 것)",
  "html": comic("🎒 핍과 모모가 동아리 부스 물품을 챙겨요", [
      ("📦", [
          (FOX, "This is <b class=\"v\">the thing that</b> I need for our club booth.", "l"),
          (PANDA, "You can just say, \"This is <b class=\"r\">what</b> I need!\"", "r"),
      ]),
      ("📋", [
          (BEAR, "<b class=\"r\">What</b> we need first is a big poster.", "l"),
          (FOX_Q, "Wait—can I say \"the thing what we need\"?", "r"),
          (BEAR, "No! <b class=\"r\">What</b> already includes the noun.", "l"),
      ]),
  ]) + look(
      "\"the thing that I need\"와 \"what I need\"는 무엇이 같고, 왜 \"the thing what\"은 틀릴까?",
      "<b>what</b>은 선행사 <b>the thing(s)</b>과 관계대명사 <b>that(which)</b>을 하나로 합친 말이에요. "
      "이미 선행사를 포함하고 있으므로 what 앞에 선행사를 따로 쓰면 중복되어 틀립니다.",
      FOX_T,
  ) + rule(
      "<b>관계대명사 what</b> = the thing(s) that(which) → <b>‘~하는 것’</b><br>"
      "선행사를 포함하므로 <b>what 앞에는 선행사를 쓰지 않는다</b> (Swimming is the thing what I enjoy. ❌)<br>"
      "what절은 명사절로 문장에서 <b>주어·목적어·보어</b> 역할을 한다 (주어일 때는 보통 <b>단수</b> 취급)<br>"
      "• 주어: <b>What I need</b> is this book. · 목적어: I didn't hear <b>what he said</b>. · 보어: This is <b>what we did</b>."
  ),
  "qs": [
      q("____ I want to buy is a new backpack.", ["What", "That"], 0,
        "앞에 선행사가 없고 buy의 목적어가 빠진 불완전한 절이므로 주어 역할의 관계대명사 <b>What</b>이 알맞아요."),
      q("Music is ____ I enjoy most after school.", ["the thing what", "what"], 1,
        "what은 선행사를 이미 포함하므로 앞에 the thing을 쓰지 않고 <b>what</b>만 씁니다."),
  ],
 },
 {
  "tag": "2단계 · 시험 끝난 교실",
  "title": "what과 that의 쓰임 구별하기",
  "html": comic("📝 시험이 끝난 뒤 교실에서 이야기해요", [
      ("📄", [
          (PANDA, "I heard <b class=\"v\">that</b> the math test was really hard.", "l"),
          (FOX, "Yes, but <b class=\"r\">what</b> worried me most was the last question.", "r"),
      ]),
      ("💬", [
          (BEAR, "<b class=\"v\">What</b> are you two talking about?", "l"),
          (PANDA, "We're talking about the test <b class=\"v\">that</b> we just finished!", "r"),
      ]),
  ]) + look(
      "말풍선 속 what 두 개와 that 두 개는 각각 어떻게 다를까?",
      "<b>what</b>: 관계대명사(<b>~하는 것</b>, 선행사 없음 + 불완전한 절) vs 의문사(<b>무엇</b>).<br>"
      "<b>that</b>: 관계대명사(<b>선행사 있음</b> + 불완전한 절) vs 접속사(<b>선행사 없음</b> + 완전한 절).",
      PANDA_T,
  ) + rule(
      "<b>① 관계대명사 what</b> (~하는 것): That is not <b>what</b> I did. (선행사 ❌, 뒤 불완전)<br>"
      "<b>② 의문사 what</b> (무엇): <b>What</b> are you doing?<br>"
      "<b>③ 관계대명사 that</b> (~하는): I carried a box <b>that</b> had books in it. (선행사 ⭕, 뒤 불완전)<br>"
      "<b>④ 접속사 that</b> (~라는 것): I know <b>that</b> he lied to me. (선행사 ❌, 뒤 완전)"
  ),
  "qs": [
      q("I know ____ she passed the audition.", ["that", "what"], 0,
        "뒤의 she passed the audition이 주어·동사·목적어를 갖춘 완전한 절이므로 접속사 <b>that</b>을 씁니다."),
      q("This is the camera ____ my uncle gave me.", ["what", "that"], 1,
        "앞에 선행사 the camera가 있으므로 what이 아니라 관계대명사 <b>that</b>이 알맞아요."),
  ],
 },
 {
  "tag": "3단계 · 학교 도서관",
  "title": "목적격 관계대명사의 생략",
  "html": comic("📚 도서관에서 좋아하는 책과 작가 이야기를 해요", [
      ("📖", [
          (FOX, "I'm reading the novel <b class=\"v\">(that)</b> you recommended yesterday.", "l"),
          (PANDA, "Nice! I also met the writer <b class=\"v\">(who)</b> I admire most.", "r"),
      ]),
      ("🤔", [
          (FOX_T, "Can I drop <b class=\"r\">who</b> in \"a writer <b class=\"r\">who</b> writes mysteries\" too?", "l"),
          (BEAR, "No! There's a verb right after <b class=\"r\">who</b>, so don't drop it.", "r"),
      ]),
  ]) + look(
      "\"the novel that you recommended\"의 that은 뺄 수 있는데, \"a writer who writes mysteries\"의 who는 왜 못 뺄까?",
      "첫 문장은 that 뒤에 <b>주어+동사(you recommended)</b>가 이어지는 <b>목적격</b> 관계대명사라서 생략할 수 있어요. "
      "반면 두 번째 문장은 who 뒤에 바로 일반동사(<b>writes</b>)가 오는 <b>주격</b>이므로 단독으로 생략할 수 없어요.",
      FOX_T,
  ) + rule(
      "<b>목적격 관계대명사 who(m), which, that</b>은 생략할 수 있다.<br>"
      "• I'm wearing the hat <b>(that / which)</b> I bought yesterday. · I saw the actor <b>(who(m) / that)</b> I like most.<br>"
      "<b>생략 불가 ①</b> 단독 주격 관계대명사 (뒤에 일반동사가 바로 올 때): a friend <b>who</b> lives in New York (생략 ❌)<br>"
      "<b>생략 불가 ②</b> 관계대명사 <b>what</b>: This is <b>what</b> I'm interested in. (생략 ❌)"
  ),
  "qs": [
      q("The movie which we watched last weekend was great. (생략할 수 있는 부분은?)",
        ["which", "which we", "생략할 수 있는 부분 없음"], 0,
        "which 뒤에 주어+동사(we watched)가 이어지는 목적격 관계대명사이므로 <b>which</b>를 생략할 수 있어요."),
      q("I have a cousin who speaks three languages. (생략할 수 있는 부분은?)",
        ["who", "who speaks", "생략할 수 있는 부분 없음"], 2,
        "who 뒤에 일반동사 speaks가 바로 오는 주격 관계대명사이므로 <b>생략할 수 없습니다</b>."),
  ],
 },
 {
  "tag": "4단계 · 수학여행 사진",
  "title": "「주격 관계대명사 + be동사」의 생략",
  "html": comic("📸 수학여행에서 찍은 사진을 함께 봐요", [
      ("🚩", [
          (PANDA, "The student <b class=\"v\">(who is)</b> holding the flag is our class president.", "l"),
          (FOX, "And look at that old bridge <b class=\"r\">(which was)</b> built 100 years ago!", "r"),
      ]),
      ("💡", [
          (BEAR, "Drop both the pronoun and <b>be</b> together before <b class=\"v\">-ing</b> or <b class=\"r\">p.p.</b>", "l"),
          (PANDA_Q, "So \"holding the flag\" and \"built 100 years ago\" modify the nouns directly!", "r"),
      ]),
  ]) + look(
      "주격 관계대명사만 빼지 않고, 왜 뒤에 있는 be동사까지 꼭 함께 빼야 할까?",
      "주격 관계대명사만 빼면 한 문장에 본동사가 두 개(is holding ... is)가 되어 문법이 틀려요. "
      "<b>「주격 관계대명사 + be동사」를 한 세트로</b> 생략해야 분사(구)가 앞의 명사를 자연스럽게 수식합니다.",
      PANDA_T,
  ) + rule(
      "<b>「주격 관계대명사 + be동사」</b>는 뒤에 <b>현재분사(-ing)</b>나 <b>과거분사(p.p.)</b>가 올 때 <b>함께 생략</b>할 수 있다.<br>"
      "• 현재분사(-ing, 능동·진행): The woman <b>(who is)</b> waiting for me is my mom.<br>"
      "• 과거분사(p.p., 수동·완료): I'm reading a novel <b>(which was)</b> written in English.<br>"
      "⚠️ 주격 관계대명사만 단독 생략하거나(who ❌) be동사만 생략하면(is ❌) 틀린다."
  ),
  "qs": [
      q("Look at the boys ____ soccer on the field.", ["playing", "who playing", "are playing"], 0,
        "who are가 함께 생략되어 현재분사 <b>playing</b>이 the boys를 수식합니다."),
      q("This is a song ____ by a famous Korean singer.", ["writing", "written", "which written"], 1,
        "노래가 ‘쓰인’ 수동 의미이고 which was가 생략된 형태이므로 과거분사 <b>written</b>이 알맞아요."),
  ],
 },
]

final = [
 # K (개념 우선 확인, 책 섹션 0)
 q("I like <u>the story that I read</u> on the Internet. (밑줄 친 부분의 옳은 해석은?)",
   ["내가 읽은 것", "내가 읽은 그 이야기"], 1,
   "선행사 the story를 관계대명사 that절이 수식하므로 <b>내가 읽은 그 이야기</b>로 해석합니다.",
   "11-3-K1 story that", "whatvs"),
 q("That's exactly <u>what I want</u>. (밑줄 친 부분의 옳은 해석은?)",
   ["내가 원하는 것", "내가 무엇을 원하는지"], 0,
   "선행사를 포함한 관계대명사 what은 ‘~하는 것’을 뜻하므로 <b>내가 원하는 것</b>이 알맞아요.",
   "11-3-K2 what I want", "whatcomp"),
 # A (괄호 안에서 알맞은 것 고르기)
 q("____ you heard is not true.", ["That", "What"], 1,
   "선행사가 없고 heard의 목적어가 빠진 불완전한 절이므로 주어 역할의 관계대명사 <b>What</b>이 정답이에요.",
   "11-3-A1 what heard", "whatrole"),
 q("The earrings ____ she is wearing are mine.", ["that", "what"], 0,
   "앞에 선행사 The earrings가 있으므로 what은 쓸 수 없고 목적격 관계대명사 <b>that</b>이 맞아요.",
   "11-3-A2 earrings that", "whatvs"),
 q("He gave me some lotion ____ is good for dry skin.", ["that", "what"], 0,
   "앞에 선행사 some lotion이 있으므로 주격 관계대명사 <b>that</b>을 써야 합니다.",
   "11-3-A3 lotion that", "whatvs"),
 q("I want to know ____ he said about me.", ["that", "what"], 1,
   "선행사가 없고 said의 목적어가 빠진 불완전한 절이므로 접속사 that이 아니라 관계대명사 <b>what</b>이 알맞아요.",
   "11-3-A4 know what", "whatcomp"),
 q("Look at the couple ____ are walking down the street.", ["who", "what"], 0,
   "앞에 사람 선행사 the couple이 있으므로 주격 관계대명사 <b>who</b>가 정답이에요.",
   "11-3-A5 couple who", "whatvs"),
 # B (생략 가능한 부분 고르기)
 q("This is what I'm interested in. (생략할 수 있는 부분은?)",
   ["what", "in", "생략할 수 있는 부분 없음"], 2,
   "관계대명사 what은 선행사를 포함하므로 생략할 수 없어요. → <b>생략할 수 있는 부분 없음</b>.",
   "11-3-B1 no omit what", "noomit"),
 q("She really liked the present that I made for her. (생략할 수 있는 부분은?)",
   ["that", "that I", "the present", "생략할 수 있는 부분 없음"], 0,
   "made의 목적어 역할을 하는 목적격 관계대명사 <b>that</b>은 생략할 수 있어요.",
   "11-3-B2 omit that", "omitobj"),
 q("Billy has a friend who lives in New York. (생략할 수 있는 부분은?)",
   ["who", "who lives", "생략할 수 있는 부분 없음"], 2,
   "who 뒤에 일반동사 lives가 바로 오는 주격 관계대명사는 단독 생략 불가 → <b>생략할 수 있는 부분 없음</b>.",
   "11-3-B3 no omit who", "noomit"),
 q("I'm reading the magazine which I bought yesterday. (생략할 수 있는 부분은?)",
   ["which I", "which", "the magazine", "생략할 수 있는 부분 없음"], 1,
   "bought의 목적어 역할을 하는 목적격 관계대명사 <b>which</b>는 생략할 수 있어요.",
   "11-3-B4 omit which", "omitobj"),
 q("The boy who is playing the drums is my brother. (생략할 수 있는 부분은?)",
   ["who", "who is", "is playing", "생략할 수 있는 부분 없음"], 1,
   "뒤에 현재분사 playing이 오므로 「주격 관계대명사 + be동사」인 <b>who is</b>를 함께 생략할 수 있어요.",
   "11-3-B5 omit who is", "omitbe"),
 # C (우리말과 일치하도록 바르게 배열한 문장 고르기)
 q("(검은색 재킷을 입고 있는 여자아이가 내 여동생이야.) 바르게 배열한 문장은?",
   ["The girl who wearing a black jacket is my sister.",
    "The girl wearing a black jacket is my sister.",
    "The girl is wearing a black jacket my sister.",
    "The wearing a black jacket girl is my sister."], 1,
   "who is가 생략되어 현재분사구 wearing a black jacket이 The girl을 뒤에서 수식 → <b>The girl wearing a black jacket is my sister.</b>",
   "11-3-C1 girl wearing", "omitbe"),
 q("(Paul은 이탈리아에서 산 지갑을 잃어버렸다.) 바르게 배열한 문장은?",
   ["Paul lost the wallet he bought in Italy.",
    "Paul lost the wallet what he bought in Italy.",
    "Paul lost he bought the wallet in Italy.",
    "Paul bought the wallet he lost in Italy."], 0,
   "선행사 the wallet 뒤에 목적격 관계대명사 that(which)이 생략된 형태 → <b>Paul lost the wallet he bought in Italy.</b>",
   "11-3-C2 wallet bought", "omitobj"),
 q("(나는 프랑스어로 쓰인 오래된 책을 한 권 발견했다.) 바르게 배열한 문장은?",
   ["I found an old book which written in French.",
    "I found an old book writing in French.",
    "I found an old book written in French.",
    "I found written an old book in French."], 2,
   "which was가 생략되고 수동 의미의 과거분사구 written in French가 명사를 수식 → <b>I found an old book written in French.</b>",
   "11-3-C3 book written", "omitbe"),
 q("(내가 먹고 싶은 것은 피자 한 조각이다.) 바르게 배열한 문장은?",
   ["That I want to eat is a piece of pizza.",
    "The thing what I want to eat is a piece of pizza.",
    "What do I want to eat is a piece of pizza.",
    "What I want to eat is a piece of pizza."], 3,
   "관계대명사 what절이 주어 역할(선행사 없음, 평서문 어순) → <b>What I want to eat is a piece of pizza.</b>",
   "11-3-C4 what eat", "whatrole"),
 # M (30초 완성 map)
 q("(이것이 내가 사고 싶은 차이다.) This is the car ____ I want to buy.",
   ["that", "what"], 0,
   "앞에 선행사 the car가 있으므로 목적격 관계대명사 <b>that</b>을 씁니다.",
   "11-3-M1 car that", "whatvs"),
 q("(이것이 내가 사고 싶은 것이다.) This is ____ I want to buy.",
   ["that", "what"], 1,
   "선행사가 없고 보어 자리에서 ‘~하는 것’을 뜻하므로 관계대명사 <b>what</b>이 알맞아요.",
   "11-3-M2 what buy", "whatrole"),
 q("Do you know the girl who is talking with Paul? (생략할 수 있는 부분은?)",
   ["who", "is talking", "who is", "생략할 수 있는 부분 없음"], 2,
   "현재분사 talking 앞의 「주격 관계대명사 + be동사」인 <b>who is</b>를 함께 생략할 수 있어요.",
   "11-3-M3 omit who is", "omitbe"),
 q("The movie that we saw last night was boring. (생략할 수 있는 부분은?)",
   ["that we", "that", "was", "생략할 수 있는 부분 없음"], 1,
   "saw의 목적어 역할을 하는 목적격 관계대명사 <b>that</b>은 생략할 수 있어요.",
   "11-3-M4 omit that", "omitobj"),
]

B = Bank("11-3")
b = B.add
# whatrole (8)
b("whatrole", "____ she gave me was a handwritten card.", ["What", "That", "Which"], 0,
  "선행사가 없고 gave의 직접목적어가 빠진 불완전한 절이므로 주어 역할의 <b>What</b>이 알맞아요.")
b("whatrole", "Please show me ____ you drew in art class.", ["what", "that", "who"], 0,
  "선행사가 없고 drew의 목적어가 빠진 절을 이끄는 목적어 자리이므로 <b>what</b>이 정답이에요.")
b("whatrole", "This notebook is ____ I lost at school yesterday.", ["what", "that", "which"], 0,
  "선행사 없이 보어 자리에서 ‘~하는 것’을 뜻하므로 관계대명사 <b>what</b>을 씁니다.")
b("whatrole", "____ makes me happy is listening to music.", ["What", "That", "Which"], 0,
  "선행사가 없고 makes의 주어가 빠진 절을 이끌며 ‘~하는 것’을 뜻하므로 <b>What</b>이 알맞아요.")
b("whatrole", "I couldn't believe ____ happened at the game.", ["what", "that", "which"], 0,
  "선행사 없이 happened의 주어 역할을 겸하며 ‘일어난 것’을 뜻하므로 <b>what</b>이 정답이에요.")
b("whatrole", "What I want for my birthday ____ a new bike.", ["is", "are"], 0,
  "관계대명사 what절이 주어일 때는 보통 단수 취급하므로 <b>is</b>를 씁니다.")
b("whatrole", "She didn't understand ____ the teacher explained.", ["what", "that", "which"], 0,
  "선행사가 없고 explained의 목적어가 빠진 불완전한 절이므로 <b>what</b>이 알맞아요.")
b("whatrole", "____ we need now is a short break.", ["What", "That", "Which"], 0,
  "선행사가 없고 need의 목적어가 빠진 절이 문장의 주어 역할을 하므로 <b>What</b>이 정답이에요.")
# whatvs (8)
b("whatvs", "I remember the song ____ we sang at the festival.", ["that", "what"], 0,
  "앞에 선행사 the song이 있으므로 what은 쓸 수 없고 <b>that</b>이 알맞아요.")
b("whatvs", "She is the coach ____ trained our basketball team.", ["who", "what"], 0,
  "앞에 사람 선행사 the coach가 있으므로 주격 관계대명사 <b>who</b>를 씁니다.")
b("whatvs", "Cooking is ____ I enjoy on weekends.", ["what", "the thing what", "which"], 0,
  "what은 선행사를 이미 포함하므로 the thing what은 틀리고 <b>what</b>만 씁니다.")
b("whatvs", "He lost the umbrella ____ he borrowed from me.", ["which", "what"], 0,
  "앞에 사물 선행사 the umbrella가 있으므로 목적격 관계대명사 <b>which</b>가 알맞아요.")
b("whatvs", "Thank you for the advice ____ you gave me.", ["that", "what"], 0,
  "앞에 선행사 the advice가 있으므로 what 대신 관계대명사 <b>that</b>을 씁니다.")
b("whatvs", "That bakery makes bread ____ smells wonderful.", ["which", "what"], 0,
  "앞에 사물 선행사 bread가 있으므로 주격 관계대명사 <b>which</b>가 정답이에요.")
b("whatvs", "Let's choose a movie ____ everyone can enjoy.", ["that", "what"], 0,
  "앞에 선행사 a movie가 있으므로 what이 아니라 관계대명사 <b>that</b>을 씁니다.")
b("whatvs", "This is the picture ____ I took in Jeju.", ["that", "what"], 0,
  "앞에 선행사 the picture가 있으므로 관계대명사 <b>that</b>이 알맞아요.")
# whatcomp (7)
b("whatcomp", "I think ____ this museum is very interesting.", ["that", "what"], 0,
  "뒤의 this museum is very interesting이 완전한 절이므로 접속사 <b>that</b>을 씁니다.")
b("whatcomp", "She told me ____ she couldn't join the club.", ["that", "what"], 0,
  "뒤의 she couldn't join the club이 완전한 절이므로 접속사 <b>that</b>이 알맞아요.")
b("whatcomp", "He forgot ____ he put in his locker.", ["what", "that"], 0,
  "put의 목적어가 빠진 불완전한 절이므로 접속사 that이 아니라 관계대명사 <b>what</b>이 정답이에요.")
b("whatcomp", "<u>What</u> did you eat for lunch today? (밑줄 친 What의 쓰임은?)",
  ["의문사 (무엇)", "관계대명사 (~하는 것)"], 0,
  "‘오늘 점심으로 무엇을 먹었니?’라고 묻는 의문문이므로 <b>의문사 (무엇)</b>입니다.")
b("whatcomp", "That is <u>what</u> I ordered online. (밑줄 친 what의 쓰임은?)",
  ["관계대명사 (~하는 것)", "의문사 (무엇)"], 0,
  "‘저것이 내가 온라인으로 주문한 것이다’라는 뜻이므로 <b>관계대명사 (~하는 것)</b>입니다.")
b("whatcomp", "We know <u>that</u> Mina won first prize. (밑줄 친 that의 쓰임은?)",
  ["접속사 (~라는 것)", "관계대명사 (~하는)"], 0,
  "앞에 선행사가 없고 뒤의 Mina won first prize가 완전한 절이므로 <b>접속사 (~라는 것)</b>입니다.")
b("whatcomp", "I visited a park <u>that</u> has a huge lake. (밑줄 친 that의 쓰임은?)",
  ["관계대명사 (~하는)", "접속사 (~라는 것)"], 0,
  "앞에 선행사 a park가 있고 뒤에 동사 has가 이어지므로 <b>관계대명사 (~하는)</b>입니다.")
# omitobj (7)
b("omitobj", "The pasta which my dad cooked was delicious. (생략할 수 있는 부분은?)",
  ["which", "which my dad", "생략할 수 있는 부분 없음"], 0,
  "cooked의 목적어 역할을 하는 목적격 관계대명사 <b>which</b>는 생략할 수 있어요.")
b("omitobj", "She is the friend whom I met at summer camp. (생략할 수 있는 부분은?)",
  ["whom", "whom I", "생략할 수 있는 부분 없음"], 0,
  "met의 목적어 역할을 하는 목적격 관계대명사 <b>whom</b>은 생략할 수 있어요.")
b("omitobj", "The jacket that he wore yesterday looked warm. (생략할 수 있는 부분은?)",
  ["that", "that he", "생략할 수 있는 부분 없음"], 0,
  "wore의 목적어 역할을 하는 목적격 관계대명사 <b>that</b>은 생략할 수 있어요.")
b("omitobj", "Here is the key which you were looking for. (생략할 수 있는 부분은?)",
  ["which", "which you", "생략할 수 있는 부분 없음"], 0,
  "전치사 for의 목적어 역할을 하는 목적격 관계대명사 <b>which</b>는 생략할 수 있어요.")
b("omitobj", "Do you remember the teacher who we saw at the mall? (생략할 수 있는 부분은?)",
  ["who", "who we", "생략할 수 있는 부분 없음"], 0,
  "saw의 목적어 역할을 하는 목적격 관계대명사 <b>who</b>는 생략할 수 있어요.")
b("omitobj", "(내가 어제 빌린 책은 정말 재미있었다.) 목적격 관계대명사를 생략한 바른 문장은?",
  ["The book I borrowed yesterday was really fun.",
   "The book what I borrowed yesterday was really fun.",
   "The book borrowed I yesterday was really fun."], 0,
  "선행사 The book 뒤에 목적격 관계대명사를 생략하고 주어+동사 어순으로 연결 → <b>The book I borrowed yesterday was really fun.</b>")
b("omitobj", "(그녀가 찍은 사진들이 벽에 걸려 있다.) 목적격 관계대명사를 생략한 바른 문장은?",
  ["The photos she took are on the wall.",
   "The photos what she took are on the wall.",
   "The photos took she are on the wall."], 0,
  "선행사 The photos 뒤에 목적격 관계대명사를 생략한 바른 어순 → <b>The photos she took are on the wall.</b>")
# omitbe (8)
b("omitbe", "The girl who is singing on stage is my classmate. (생략할 수 있는 부분은?)",
  ["who is", "who", "is singing"], 0,
  "현재분사 singing 앞의 「주격 관계대명사 + be동사」인 <b>who is</b>를 함께 생략할 수 있어요.")
b("omitbe", "Look at the dog which is sleeping under the bench. (생략할 수 있는 부분은?)",
  ["which is", "which", "is sleeping"], 0,
  "현재분사 sleeping 앞의 「주격 관계대명사 + be동사」인 <b>which is</b>를 함께 생략할 수 있어요.")
b("omitbe", "The letters which were sent from Japan arrived today. (생략할 수 있는 부분은?)",
  ["which were", "which", "were sent"], 0,
  "과거분사 sent 앞의 「주격 관계대명사 + be동사」인 <b>which were</b>를 함께 생략할 수 있어요.")
b("omitbe", "We ate cookies that were baked by my aunt. (생략할 수 있는 부분은?)",
  ["that were", "that", "were baked"], 0,
  "과거분사 baked 앞의 「주격 관계대명사 + be동사」인 <b>that were</b>를 함께 생략할 수 있어요.")
b("omitbe", "The man ____ next to the door is our science teacher.",
  ["standing", "who standing", "is standing"], 0,
  "who is가 함께 생략되어 현재분사 <b>standing</b>이 The man을 수식합니다.")
b("omitbe", "Students ____ for the bus looked tired.",
  ["waiting", "who waiting", "were waiting"], 0,
  "who were가 함께 생략되어 현재분사 <b>waiting</b>이 Students를 수식합니다.")
b("omitbe", "She showed me a vase ____ in Korea.",
  ["made", "making", "which made"], 0,
  "꽃병이 ‘만들어진’ 수동 의미이고 which was가 생략된 형태이므로 과거분사 <b>made</b>가 알맞아요.")
b("omitbe", "I read an article ____ by a middle school student.",
  ["written", "writing", "that written"], 0,
  "기사가 ‘쓰인’ 수동 의미이고 which(that) was가 생략되었으므로 과거분사 <b>written</b>이 알맞아요.")
# noomit (6)
b("noomit", "I know a boy who plays the violin very well. (생략할 수 있는 부분은?)",
  ["생략할 수 있는 부분 없음", "who", "who plays"], 0,
  "who 뒤에 일반동사 plays가 바로 오는 주격 관계대명사는 단독 생략 불가 → <b>생략할 수 있는 부분 없음</b>.")
b("noomit", "Tell me what you want to do this weekend. (생략할 수 있는 부분은?)",
  ["생략할 수 있는 부분 없음", "what", "what you"], 0,
  "관계대명사 what은 선행사를 포함하므로 생략할 수 없어요. → <b>생략할 수 있는 부분 없음</b>.")
b("noomit", "She bought a phone which has a great camera. (생략할 수 있는 부분은?)",
  ["생략할 수 있는 부분 없음", "which", "which has"], 0,
  "which 뒤에 일반동사 has가 바로 오는 주격 관계대명사는 생략 불가 → <b>생략할 수 있는 부분 없음</b>.")
b("noomit", "What he said made everyone laugh. (생략할 수 있는 부분은?)",
  ["생략할 수 있는 부분 없음", "What", "What he"], 0,
  "주어절을 이끄는 관계대명사 What은 생략할 수 없어요. → <b>생략할 수 있는 부분 없음</b>.")
b("noomit", "We visited a museum that opens at nine. (생략할 수 있는 부분은?)",
  ["생략할 수 있는 부분 없음", "that", "that opens"], 0,
  "that 뒤에 일반동사 opens가 바로 오는 주격 관계대명사는 단독 생략 불가 → <b>생략할 수 있는 부분 없음</b>.")
b("noomit", "다음 중 관계대명사를 생략할 수 없는 문장은?",
  ["I have a friend who runs very fast.",
   "This is the cake that Mina made.",
   "He is the singer whom I like most."], 0,
  "<b>I have a friend who runs very fast.</b>의 who는 뒤에 일반동사가 오는 주격 관계대명사라서 생략할 수 없어요. 나머지는 모두 목적격입니다.")

save(sys.argv[1], "11-3", "중학영문법 클리어 2 · Chapter 11 Unit 3",
     "중학영문법클리어2.pdf (Google Drive) Chapter 11 Unit 3: 관계대명사 what, 관계대명사의 생략",
     CONCEPTS,
     "이제 책 문제를 섞어서 풀어요. <b>① 앞에 선행사가 있는지, ② 뒷절이 완전한지, ③ 목적격이거나 「주격+be동사+분사」인지</b>를 먼저 확인하세요. 답을 고르면 바로 해설이 나와요.",
     steps, final, B.items,
     "⭐ <b>정리</b> · what = ~하는 것 (선행사 ❌, 주어·목적어·보어) · 선행사 있으면 that/who/which · "
     "목적격 관계대명사 생략 ⭕ · 「주격 + be동사」 + 현재분사(-ing)/과거분사(p.p.) 함께 생략 ⭕ · 단독 주격·what은 생략 ❌")
