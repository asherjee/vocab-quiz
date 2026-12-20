# 중학영문법 클리어 2 Chapter 11 Unit 4 (관계부사) → content/grammar/clear2-c11u4.json
# 실전 20 = K3 + A3 + B4 + C3 + M4 + E3 (책 연습문제 17 + 책 설명 예문 3)
import sys
from grammar_lib import (
    q, comic, look, rule, Bank, save,
    FOX, PANDA, BEAR, FOX_Q, PANDA_Q, BEAR_Q, FOX_T, PANDA_T,
)

CONCEPTS = {
    "when": "시간 관계부사 when (선행사: the day·the year·the time 등)",
    "where": "장소 관계부사 where (선행사: the place·the city·the house 등)",
    "why": "이유 관계부사 why (선행사: the reason)",
    "how": "방법 관계부사 how (the way 없이 단독으로 사용)",
    "wayhow": "the way와 how는 함께 쓰지 않음 (둘 중 하나만 사용)",
    "vspro": "관계대명사(주어·목적어 자리) vs. 관계부사(부사구 자리)",
}

steps = [
    {
        "tag": "1단계 · 수학여행 사진",
        "title": "관계부사 when · where",
        "html": comic("📸 핍과 모모가 수학여행 사진을 보며 이야기해요", [
            ("🌊", [
                (FOX, 'I will never forget the summer <b class="v">when</b> we went to Jeju-do.', "l"),
                (PANDA, 'Me too! Remember the day <b class="v">when</b> it rained all afternoon?', "r"),
            ]),
            ("☕", [
                (BEAR, 'Look! This is the cafe <b class="r">where</b> we had lunch.', "l"),
                (FOX, 'Oh, and that is the town <b class="r">where</b> my cousin lives!', "r"),
            ]),
            ("💡", [
                (PANDA_T, 'So "My cousin lives in the town" becomes "the town <b class="r">where</b> my cousin lives"!', "l"),
            ]),
        ]) + look(
            "the summer·the day 뒤엔 when, the cafe·the town 뒤엔 where를 썼어요. 어떤 기준일까?",
            "앞에 오는 명사(선행사)가 <b>시간</b>이면 <b>when</b>, <b>장소</b>면 <b>where</b>를 써요. "
            "관계부사는 「접속사 + 부사(구)」 역할을 하므로 뒤 문장의 in the town 같은 부사구를 대신하면서 선행사를 수식해요."
        ) + rule(
            "<b>관계부사</b> = 「접속사 + 부사」 역할, 앞의 명사(선행사)를 수식<br>"
            "This is the city. + She was born in the city. → This is the city <b>where</b> she was born.<br>"
            "<b>when</b> (시간): 선행사 the time, the day, the year, the summer 등<br>"
            "<b>where</b> (장소): 선행사 the place, the city, the house, the school 등"
        ),
        "qs": [
            q("I remember the day ____ we first met.", ["when", "where"], 0, "선행사 the day(시간) → <b>when</b>."),
            q("This is the park ____ we played badminton.", ["when", "where"], 1, "선행사 the park(장소) → <b>where</b>."),
        ],
    },
    {
        "tag": "2단계 · 동아리 연습 지각",
        "title": "이유 관계부사 why",
        "html": comic("🎸 방과 후 밴드 동아리 연습실에 모모가 늦었어요", [
            ("⏰", [
                (FOX_Q, 'Momo, you are late! Tell us the reason <b class="v">why</b> you missed the bus.', "l"),
                (PANDA_T, 'I didn\'t know the reason <b class="v">why</b> the bus stopped early.', "r"),
            ]),
            ("🚌", [
                (BEAR, "Was there heavy traffic on the main road?", "l"),
                (PANDA, 'Yes! That\'s the reason <b class="v">why</b> I walked all the way here.', "r"),
            ]),
        ]) + look(
            "the reason 뒤에 어떤 관계부사가 왔고, 뒤 문장의 어순은 어떻게 될까?",
            "이유를 나타내는 선행사 <b>the reason</b> 뒤에는 관계부사 <b>why</b>를 써요. "
            "의문문처럼 동사가 먼저 나오지 않고, 항상 <b>the reason why + 주어 + 동사</b> 어순으로 써요.",
            PANDA_T,
        ) + rule(
            "<b>why</b> (이유): 선행사 <b>the reason</b> 뒤에 쓰임<br>"
            "어순: <b>the reason why + 주어 + 동사</b> (~하는 이유)<br>"
            "예) She told me the reason <b>why</b> she was angry."
        ),
        "qs": [
            q("Do you know the reason ____ he was absent today?", ["why", "where"], 0, "선행사 the reason(이유) → <b>why</b>."),
            q("(그녀는 나에게 그가 늦은 이유를 말해 주었다.) She told me ____.",
              ["the reason why he was late", "the reason where he was late", "the reason why was he late"],
              0, "이유 선행사 <b>the reason why + 주어 + 동사</b> 어순 → <b>the reason why he was late</b>."),
        ],
    },
    {
        "tag": "3단계 · 시험 공부 비법",
        "title": "방법 관계부사 how와 the way",
        "html": comic("📚 중간고사 전날, 핍이 모모에게 공부법을 물어요", [
            ("📝", [
                (FOX, 'Momo, you did great! Tell me <b class="v">how</b> you study for tests.', "l"),
                (PANDA, 'Sure! I\'ll show you <b class="v">the way</b> I organize my notes.', "r"),
            ]),
            ("🚫", [
                (FOX_Q, 'Can I say "Tell me <b class="r">the way how</b> you study"?', "l"),
                (BEAR_Q, 'No! Never put <b class="r">the way</b> and <b class="r">how</b> together!', "r"),
            ]),
            ("👌", [
                (BEAR, 'Use only one: "<b class="v">how</b> you study" or "<b class="v">the way</b> you study."', "l"),
            ]),
        ]) + look(
            "when·where·why는 선행사와 나란히 쓰는데, how만 다른 규칙은 무엇일까?",
            "방법을 나타내는 선행사 <b>the way</b>와 관계부사 <b>how</b>는 <b>절대 함께 쓸 수 없어요</b>. "
            "둘 중 <b>하나만</b> 골라 써야 어법상 맞는 문장이에요!"
        ) + rule(
            "<b>how</b> (방법): 선행사 <b>the way</b>와 <b>함께 쓰지 않음</b><br>"
            "I'll tell you <b>how</b> I study Chinese. (○)<br>"
            "I'll tell you <b>the way</b> I study Chinese. (○)<br>"
            "I'll tell you <s>the way how</s> I study Chinese. (×)"
        ),
        "qs": [
            q("I like ____ he solves math problems.", ["how", "the way how"], 0,
              "the way와 how는 함께 쓸 수 없으므로 <b>how</b>만 씁니다."),
            q("(너에게 내가 기타를 치는 방법을 보여 줄게.) 어법상 올바른 문장은?",
              ["I'll show you the way how I play the guitar.",
               "I'll show you the way I play the guitar.",
               "I'll show you how the way I play the guitar."],
              1, "the way와 how 중 하나만 써야 합니다 → <b>I'll show you the way I play the guitar.</b>"),
        ],
    },
    {
        "tag": "4단계 · 파리 여행 버킷리스트",
        "title": "관계대명사 vs. 관계부사",
        "html": comic("🗼 도서관에서 여행 책을 보며 핍과 모모가 비교해요", [
            ("🗺️", [
                (FOX, 'I like the city <b class="v">which</b> has the Eiffel Tower!', "l"),
                (PANDA, 'And Paris is the city <b class="r">where</b> my aunt lives.', "r"),
            ]),
            ("🤔", [
                (FOX_T, 'Both follow "the city"! Why <b class="v">which</b> in one and <b class="r">where</b> in the other?', "l"),
                (BEAR, '"___ has the Eiffel Tower" misses a subject (<b class="v">which</b>), while "my aunt lives" only misses a place adverb (<b class="r">where</b>).', "r"),
            ]),
        ]) + look(
            "선행사가 똑같이 the city인데, 언제 which를 쓰고 언제 where를 쓸까?",
            "선행사만 보지 말고 <b>관계사 뒤 문장</b>을 확인하세요! "
            "뒤 문장에 <b>주어·목적어(명사)</b>가 빠져 있으면 <b>관계대명사(which)</b>, "
            "뒤 문장이 완전하고 <b>부사구(in the city)</b> 자리면 <b>관계부사(where)</b>를 써요."
        ) + rule(
            "<b>관계대명사 vs. 관계부사</b> — 관계사절 안의 역할로 구분!<br>"
            "• <b>관계대명사 (which/that)</b>: 뒤 문장에 <b>주어 또는 목적어(명사)</b>가 비어 있음<br>"
            "&nbsp;&nbsp;I like the city <b>which</b> [has the Eiffel Tower]. (주어 없음)<br>"
            "• <b>관계부사 (where/when 등)</b>: 뒤 문장이 <b>완전</b>하고 관계사가 <b>부사구</b> 역할<br>"
            "&nbsp;&nbsp;I like the city <b>where</b> [I live]. (I live <i>in the city</i>)"
        ),
        "qs": [
            q("This is the cafe ____ sells great cookies.", ["which", "where"], 0,
              "뒤 동사 sells의 <b>주어</b>가 빠져 있으므로 관계대명사 <b>which</b>."),
            q("This is the cafe ____ we often study together.", ["which", "where"], 1,
              "뒤 문장(we often study together)이 완전하고 장소 부사구 자리이므로 관계부사 <b>where</b>."),
        ],
    },
]

REL4 = ["when", "where", "why", "how"]

final = [
    # 0(K) 개념 우선 확인: 옳은 관계부사 고르기
    q("the day ____", ["when", "where"], 0, "선행사 the day는 시간을 나타내므로 <b>when</b>.", "11-4-K1 the day", "when"),
    q("the reason ____", ["how", "why"], 1, "선행사 the reason은 이유를 나타내므로 <b>why</b>.", "11-4-K2 the reason", "why"),
    q("the house ____", ["how", "where"], 1, "선행사 the house는 장소를 나타내므로 <b>where</b>.", "11-4-K3 the house", "where"),
    # A 괄호 안에서 알맞은 것 고르기
    q("Do you know the hotel ____ he is staying?", ["when", "where"], 1,
      "선행사 the hotel(장소) + 뒤 문장 완전(at the hotel 자리) → <b>where</b>.", "11-4-A1 hotel", "where"),
    q("He never told us the reason ____ he had to leave.", ["where", "why"], 1,
      "선행사 the reason(이유) → <b>why</b>.", "11-4-A2 reason", "why"),
    q("We remember the day ____ we won the game.", ["when", "how"], 0,
      "선행사 the day(시간) → <b>when</b>.", "11-4-A3 day", "when"),
    # B 우리말과 일치하도록 빈칸에 알맞은 관계부사 고르기
    q("(너는 나에게 네가 결석한 이유를 말해야만 한다.) You should tell me the reason ____ you were absent.",
      REL4, 2, "선행사 the reason(이유)을 수식하는 관계부사 → <b>why</b>.", "11-4-B1 reason", "why"),
    q("(나는 내가 은하수를 봤던 밤을 잊을 수 없을 것이다.) I will never forget the night ____ I saw the Milky Way.",
      REL4, 0, "선행사 the night(시간)을 수식하는 관계부사 → <b>when</b>.", "11-4-B2 night", "when"),
    q("(그의 고향은 내가 자란 마을에서 멀지 않다.) His hometown is not far from the town ____ I grew up.",
      REL4, 1, "선행사 the town(장소)을 수식하는 관계부사 → <b>where</b>.", "11-4-B3 town", "where"),
    q("(너에게 내가 이 수학 문제를 푼 방법을 가르쳐 줄게.) I will teach you ____ I solved this math problem.",
      REL4, 3, "방법을 나타내며 선행사 the way가 없으므로 <b>how</b>.", "11-4-B4 how", "how"),
    # C 우리말과 일치하도록 바르게 배열한 문장 고르기
    q("(나는 그가 나에게 말하는 방식을 좋아하지 않는다.) 바르게 배열한 문장은?",
      ["I don't like how talks he to me.",
       "I don't like how he talks to me.",
       "I don't like the way how he talks to me.",
       "I don't like he how talks to me."],
      1, "방법은 <b>how + 주어 + 동사</b> 어순(the way와 함께 불가) → <b>I don't like how he talks to me.</b>",
      "11-4-C1 how", "how"),
    q("(나는 우리가 자전거를 타곤 했던 그 공원을 좋아한다.) 바르게 배열한 문장은?",
      ["I like the park where used to we ride our bikes.",
       "I like the park which we used to ride our bikes.",
       "I like the park where we used to ride our bikes.",
       "I like the park we where used to ride our bikes."],
      2, "장소 선행사 the park + <b>where + 주어 + 동사</b> → <b>I like the park where we used to ride our bikes.</b>",
      "11-4-C2 where", "where"),
    q("(그는 한국이 월드컵을 개최했던 해에 태어났다.) 바르게 배열한 문장은?",
      ["He was born in the year when Korea hosted the World Cup.",
       "He was born in the year when hosted Korea the World Cup.",
       "He was born in the year where Korea hosted the World Cup.",
       "He was born in the year which Korea hosted the World Cup."],
      0, "시간 선행사 the year + <b>when + 주어 + 동사</b> → <b>He was born in the year when Korea hosted the World Cup.</b>",
      "11-4-C3 when", "when"),
    # M 30초 완성 map
    q("Do you remember the date ____ we saw the musical?", REL4, 0,
      "선행사 the date는 시간을 나타내므로 <b>when</b>.", "11-4-M1 date", "when"),
    q("This cafe is the place ____ I first met him.", REL4, 1,
      "선행사 the place는 장소를 나타내므로 <b>where</b>.", "11-4-M2 place", "where"),
    q("I don't know the reason ____ she is depressed.", REL4, 2,
      "선행사 the reason은 이유를 나타내므로 <b>why</b>.", "11-4-M3 reason", "why"),
    q("어법상 맞으면 ○, 틀리면 ×를 고르세요: Please tell me the way how you made it.", ["○", "×"], 1,
      "the way와 how는 함께 쓸 수 없으므로 <b>×</b>. (the way 또는 how 중 하나만 사용)", "11-4-M4 way how", "wayhow"),
    # E 책 설명 예문 보충 (관계대명사 vs. 관계부사, the way / how)
    q("I like the city ____ has the Eiffel Tower.", ["which", "where"], 0,
      "뒤 동사 has의 <b>주어</b>가 빠져 있으므로 관계대명사 <b>which</b>.", "11-4-E1 which", "vspro"),
    q("I like the city ____ I live.", ["which", "where"], 1,
      "뒤 문장 I live가 완전하고 장소 부사구(in the city) 자리이므로 관계부사 <b>where</b>.", "11-4-E2 where", "vspro"),
    q("(나는 내가 중국어를 공부하는 방법을 너에게 말해 줄게.) 어법상 올바른 문장은?",
      ["I'll tell you the way how I study Chinese.",
       "I'll tell you the way I study Chinese.",
       "I'll tell you how the way I study Chinese.",
       "I'll tell you why I study Chinese."],
      1, "the way와 how는 함께 쓰지 않고 둘 중 하나만 씁니다 → <b>I'll tell you the way I study Chinese.</b>",
      "11-4-E3 the way", "wayhow"),
]

B = Bank("11-4")
b = B.add
# when (8)
b("when", "I remember the summer ____ we went camping together.", ["when", "where"], 0,
  "선행사 the summer(시간) → <b>when</b>.")
b("when", "Sunday is the day ____ my family eats out.", ["where", "when"], 1,
  "선행사 the day(시간) → <b>when</b>.")
b("when", "2012 is the year ____ our family moved to Seoul.", ["when", "why", "where"], 0,
  "선행사 the year(시간) → <b>when</b>.")
b("when", "I'll never forget the moment ____ our team scored a goal.", ["where", "when", "how"], 1,
  "선행사 the moment(시간) → <b>when</b>.")
b("when", "Do you remember the time ____ we got lost in Busan?", ["why", "how", "when"], 2,
  "선행사 the time(시간) → <b>when</b>.")
b("when", "Autumn is the season ____ the leaves turn red.", ["when", "where"], 0,
  "선행사 the season(시간) → <b>when</b>.")
b("when", "We talked about the afternoon ____ we watched the baseball game.", ["where", "when", "why"], 1,
  "선행사 the afternoon(시간) → <b>when</b>.")
b("when", "(그녀는 내가 처음 자전거를 탔던 날을 기억한다.) She remembers the day ____.",
  ["when I first rode a bike", "where I first rode a bike", "when first I rode a bike"], 0,
  "시간 선행사 the day + <b>when + 주어 + 동사</b> → <b>when I first rode a bike</b>.")
# where (8)
b("where", "This is the bakery ____ my mom buys bread.", ["when", "where"], 1,
  "선행사 the bakery(장소) → <b>where</b>.")
b("where", "That is the gym ____ our basketball club practices.", ["where", "when"], 0,
  "선행사 the gym(장소) → <b>where</b>.")
b("where", "Can you show me the store ____ you bought those sneakers?", ["why", "where", "when"], 1,
  "선행사 the store(장소) → <b>where</b>.")
b("where", "Jeju-do is the island ____ my grandparents live.", ["where", "how", "why"], 0,
  "선행사 the island(장소) → <b>where</b>.")
b("where", "I visited the village ____ my father spent his childhood.", ["when", "why", "where"], 2,
  "선행사 the village(장소) → <b>where</b>.")
b("where", "This is the classroom ____ we took the science test.", ["where", "when"], 0,
  "선행사 the classroom(장소) → <b>where</b>.")
b("where", "Let's go back to the beach ____ we took those photos.", ["how", "where", "when"], 1,
  "선행사 the beach(장소) → <b>where</b>.")
b("where", "(이곳이 우리가 방과 후에 공부하는 도서관이다.) This is the library ____.",
  ["when we study after school", "where we study after school", "where study we after school"], 1,
  "장소 선행사 the library + <b>where + 주어 + 동사</b> → <b>where we study after school</b>.")
# why (7)
b("why", "I don't know the reason ____ he looks so tired.", ["why", "where"], 0,
  "선행사 the reason(이유) → <b>why</b>.")
b("why", "Please explain the reason ____ you changed your mind.", ["how", "why"], 1,
  "선행사 the reason(이유) → <b>why</b>.")
b("why", "That is the reason ____ I enjoy listening to jazz.", ["where", "when", "why"], 2,
  "선행사 the reason(이유) → <b>why</b>.")
b("why", "She asked me the reason ____ I didn't join the trip.", ["why", "how", "when"], 0,
  "선행사 the reason(이유) → <b>why</b>.")
b("why", "Nobody knew the reason ____ the concert was canceled.", ["where", "why", "how"], 1,
  "선행사 the reason(이유) → <b>why</b>.")
b("why", "Could you tell me the reason ____ the shop closed early?", ["when", "why"], 1,
  "선행사 the reason(이유) → <b>why</b>.")
b("why", "(그것이 내가 매일 아침 일찍 일어나는 이유이다.) That is ____.",
  ["the reason why I get up early every morning",
   "the reason how I get up early every morning",
   "the reason why get up I early every morning"], 0,
  "이유 선행사 <b>the reason why + 주어 + 동사</b> → <b>the reason why I get up early every morning</b>.")
# how (7)
b("how", "(그녀는 나에게 자신이 파스타를 만드는 방법을 가르쳐 주었다.) She taught me ____ she makes pasta.",
  ["how", "why", "where"], 0,
  "방법(~하는 방법)을 나타내며 선행사 the way가 없으므로 <b>how</b>.")
b("how", "(나는 그가 자전거를 고친 방법을 이해했다.) I understood ____ he fixed the bike.",
  ["when", "how", "why"], 1,
  "방법을 나타내고 the way가 없으므로 <b>how</b>.")
b("how", "(네가 그렇게 빨리 그림을 그리는 방법을 나에게 보여 줘.) Show me ____ you draw so fast.",
  ["where", "why", "how"], 2,
  "방법을 나타내는 관계부사 → <b>how</b>.")
b("how", "(나는 우리 선생님이 문법을 설명하시는 방식이 좋다.) I like ____ my teacher explains grammar.",
  ["how", "which", "where"], 0,
  "방식을 나타내며 the way가 없으므로 <b>how</b>.")
b("how", "(너는 그 마술사가 그 카드를 숨긴 방법을 아니?) Do you know ____ the magician hid the card?",
  ["where", "how", "when"], 1,
  "방법을 묻고 있으며 the way가 없으므로 <b>how</b>.")
b("how", "(그가 기타를 연주하는 방식은 정말 멋지다.) ____ he plays the guitar is really cool.",
  ["Why", "Where", "How"], 2,
  "'~하는 방식'을 나타내며 the way가 없으므로 <b>How</b>.")
b("how", "(나는 그녀가 동생들을 돌보는 방식을 존경한다.) I admire ____.",
  ["how takes she care of her brothers",
   "how she takes care of her brothers",
   "when she takes care of her brothers"], 1,
  "<b>how + 주어 + 동사</b> 어순 → <b>how she takes care of her brothers</b>.")
# wayhow (7)
b("wayhow", "I love ____ she decorates her room.", ["the way how", "the way", "which"], 1,
  "the way와 how는 함께 쓸 수 없고 둘 중 하나만 씁니다 → <b>the way</b>.")
b("wayhow", "Please tell me ____ you made this model plane.", ["how", "the way how", "how the way"], 0,
  "the way와 how는 나란히 쓰지 않으므로 <b>how</b>만 써야 합니다.")
b("wayhow", "Do you know ____ they celebrate New Year's Day?", ["the way how", "how the way", "the way"], 2,
  "the way와 how는 함께 쓰지 않고 둘 중 하나만 씁니다 → <b>the way</b>.")
b("wayhow", "어법상 맞으면 ○, 틀리면 ×를 고르세요: I don't like the way how he answered.", ["○", "×"], 1,
  "the way와 how는 함께 쓸 수 없으므로 <b>×</b>. (the way 또는 how 중 하나만 사용)")
b("wayhow", "어법상 맞으면 ○, 틀리면 ×를 고르세요: She showed us the way she studies English.", ["○", "×"], 0,
  "how 없이 <b>the way</b>만 썼으므로 올바른 문장입니다 → <b>○</b>.")
b("wayhow", "(나는 네가 영어를 연습하는 방식이 마음에 든다.) 어법상 올바른 문장은?",
  ["I like the way how you practice English.",
   "I like how the way you practice English.",
   "I like how you practice English."], 2,
  "the way와 how는 함께 쓸 수 없으므로 <b>I like how you practice English.</b>가 맞습니다.")
b("wayhow", "(그는 우리에게 그 퍼즐을 푼 방법을 말해 주었다.) 어법상 올바른 문장은?",
  ["He told us the way he solved the puzzle.",
   "He told us the way how he solved the puzzle.",
   "He told us way how he solved the puzzle."], 0,
  "the way와 how 중 하나만 써야 합니다 → <b>He told us the way he solved the puzzle.</b>")
# vspro (7)
b("vspro", "This is the museum ____ has many famous paintings.", ["which", "where"], 0,
  "뒤 동사 has의 <b>주어</b>가 빠져 있으므로 관계대명사 <b>which</b>.")
b("vspro", "This is the museum ____ we saw many famous paintings.", ["which", "where"], 1,
  "뒤 문장(we saw many famous paintings)이 완전하고 장소 부사구 자리이므로 관계부사 <b>where</b>.")
b("vspro", "I want to visit the island ____ is famous for its clean beaches.", ["where", "which"], 1,
  "뒤 동사 is의 <b>주어</b>가 비어 있으므로 관계대명사 <b>which</b>.")
b("vspro", "That is the restaurant ____ my uncle opened last month.", ["which", "where"], 0,
  "동사 opened의 <b>목적어</b>가 빠져 있으므로 관계대명사 <b>which</b>.")
b("vspro", "That is the restaurant ____ my uncle works as a chef.", ["which", "where"], 1,
  "뒤 문장(my uncle works as a chef)이 완전하고 장소 부사구 자리이므로 관계부사 <b>where</b>.")
b("vspro", "I will never forget the day ____ changed my life.", ["when", "which"], 1,
  "선행사가 시간(the day)이어도 뒤 동사 changed의 <b>주어</b>가 비어 있으므로 관계대명사 <b>which</b>.")
b("vspro", "I will never forget the day ____ I won first prize.", ["when", "which"], 0,
  "뒤 문장(I won first prize)이 완전하고 시간 부사구 자리이므로 관계부사 <b>when</b>.")

save(
    sys.argv[1],
    "11-4",
    "중학영문법 클리어 2 · Chapter 11 Unit 4",
    "중학영문법클리어2.pdf (Google Drive) Chapter 11 Unit 4: 관계부사",
    CONCEPTS,
    "이제 책 문제를 섞어서 풀어요. 먼저 <b>선행사(시간·장소·이유·방법)</b>를 확인하고, "
    "<b>the way와 how를 함께 쓰지 않았는지</b>, <b>뒤 문장에 주어·목적어가 비어 있는지</b> 따져 보세요. 답을 고르면 바로 해설이 나와요.",
    steps,
    final,
    B.items,
    "⭐ <b>정리</b> · 시간 when / 장소 where / 이유 the reason why / 방법 how(또는 the way, <b>the way how ×</b>) · "
    "뒤 문장에 주어·목적어가 빠지면 <b>관계대명사(which)</b>, 뒤 문장이 완전하고 부사구 자리면 <b>관계부사(where/when)</b>",
)
