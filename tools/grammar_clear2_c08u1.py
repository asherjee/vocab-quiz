# 중학영문법 클리어 2 Chapter 8 Unit 1 (원급, 비교급, 최상급) → content/grammar/clear2-c08u1.json
# 실전 20 = K3 + A5 + B5 + C4 + M3 (0 개념 우선 확인 3, A 5, B 5, C 4, 30초 완성 map 3)
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "asas": "원급 비교: as + 형용사/부사 원급 + as (~만큼 …한/하게)",
    "notas": "원급 부정: not as[so] + 원급 + as (~만큼 …하지 않은)",
    "comp": "비교급 비교: -er + than (~보다 더 …한/하게)",
    "more": "긴 단어 비교: more + 원급 + than / the most + 원급",
    "emph": "비교급 강조: much · even · far · a lot + 비교급 (very 불가)",
    "super": "최상급 비교: the + 최상급 + in(장소·집단) / of(복수명사)",
    "irreg": "불규칙 변화: good/well–better–best, bad–worse–worst, many/much–more–most, little–less–least",
}

steps = [
    {
        "tag": "1단계 · 체육 대회 준비",
        "title": "원급 비교: as ~ as / not as[so] ~ as",
        "html": comic("🏃 운동장에서 체육 대회를 준비하는 핍과 모모", [
            ("⏱️", [
                (FOX, 'Minho can run <b class="v">as fast as</b> our club captain!', "l"),
                (PANDA, 'Really? Is he <b class="v">as tall as</b> the captain, too?', "r"),
            ]),
            ("👟", [
                (FOX, 'No, he is <b class="r">not as tall as</b> the captain.', "l"),
                (PANDA_Q, 'My new shoes are <b class="r">not so comfortable as</b> my old ones.', "r"),
            ]),
        ]) + look(
            "as ~ as 사이에는 왜 faster나 taller가 아니라 원급을 쓸까?",
            "<b>원급 비교</b>는 두 대상의 정도가 같거나(~만큼 …한) 그에 미치지 못함을 나타내요. "
            "그래서 as와 as 사이에는 비교급(-er)이 아니라 <b>형용사·부사의 원급</b>을 그대로 써요. "
            "부정문에서는 앞의 as 대신 <b>so</b>를 쓸 수도 있어요.",
            FOX_T,
        ) + rule(
            "<b>as + 형용사/부사 원급 + as</b> = ~만큼 …한/하게<br>"
            "예: Paul is as tall as Justin. / He can run as fast as I can.<br>"
            "<b>not as[so] + 원급 + as</b> = ~만큼 …하지 않은/않게<br>"
            "예: My new shoes are not as[so] comfortable as my old ones."
        ),
        "qs": [
            q("My bag is as ____ as yours.", ["big", "bigger"], 0, "<b>as ~ as</b> 사이에는 형용사의 원급을 쓰므로 <b>big</b>이 맞아요."),
            q("(이 영화는 그 책만큼 재미있지 않다.) This movie is ____ the book.", ["not as interesting as", "as not interesting as"], 0, "원급 비교의 부정은 <b>not as[so] + 원급 + as</b> 순서로 써요."),
        ],
    },
    {
        "tag": "2단계 · 새 노트북 고르기",
        "title": "비교급 + than · 비교급 강조",
        "html": comic("💻 곰 아저씨 가게에서 노트북을 비교하는 핍과 모모", [
            ("🖥️", [
                (BEAR, 'This laptop is <b class="v">thinner than</b> that one.', "l"),
                (PANDA, 'And it is <b class="v">more popular than</b> the old model.', "r"),
            ]),
            ("💸", [
                (FOX_Q, 'Wait—it is <b class="r">much</b> more expensive than that one!', "l"),
                (BEAR, 'Yes, but the battery lasts <b class="r">far</b> longer than before.', "r"),
            ]),
        ]) + look(
            "very expensive는 맞는데, 왜 very more expensive는 틀릴까?",
            "<b>very</b>는 형용사·부사의 <b>원급</b>만 강조할 수 있어요. "
            "비교급 앞에서 ‘훨씬 더’를 나타낼 때는 <b>much, even, far, a lot</b> 등을 써야 해요.",
            PANDA_T,
        ) + rule(
            "<b>비교급 + than</b> = ~보다 더 …한/하게 (짧은 단어: -er / 긴 단어: more + 원급)<br>"
            "예: thinner than that one / She sang more beautifully than I did.<br>"
            "<b>비교급 강조 (훨씬 더)</b>: <b>much · even · far · a lot</b> + 비교급 (<b>very ❌</b>)<br>"
            "시험 point: very expensive (⭕) / very more expensive (❌) → <b>much</b> more expensive (⭕)"
        ),
        "qs": [
            q("Today is ____ colder than yesterday.", ["very", "much"], 1, "비교급 colder 앞에는 very를 쓸 수 없고 <b>much</b>로 강조해요."),
            q("She sang ____ than I did.", ["more beautifully", "most beautifully"], 0, "뒤에 <b>than</b>이 있으므로 비교급 <b>more beautifully</b>가 맞아요."),
        ],
    },
    {
        "tag": "3단계 · 학교 축제 결과",
        "title": "최상급: the + 최상급 + in / of",
        "html": comic("🏆 축제 인기 부스 결과를 보는 핍, 모모, 곰 아저씨", [
            ("🎉", [
                (PANDA, 'Our quiz booth was <b class="v">the most popular</b> <b class="r">in</b> our school!', "l"),
                (FOX, 'And Jimin is <b class="v">the smartest</b> student <b class="r">in</b> my class.', "r"),
            ]),
            ("🍰", [
                (BEAR, 'Try this cake. It is <b class="v">the smallest</b> (one) <b class="r">of</b> the three!', "l"),
                (FOX_Q, 'Wait—why <b class="r">in</b> our school, but <b class="r">of</b> the three?', "r"),
            ]),
        ]) + look(
            "최상급 뒤에서 in과 of는 어떤 기준으로 구분할까?",
            "<b>장소나 단수 집단</b>(~ 안에서: in the world, in my class) 앞에는 <b>in</b>을, "
            "<b>복수명사나 수</b>(~ 중에서: of the three, of the stars) 앞에는 <b>of</b>를 써요. "
            "형용사 최상급 뒤의 반복되는 명사는 생략할 수 있어요.",
            FOX_T,
        ) + rule(
            "<b>the + 최상급</b> = 가장 ~한/하게 (짧은 단어: -est / 긴 단어: most + 원급)<br>"
            "<b>in + 장소·집단</b>(~ 안에서): Mt. Everest is the highest mountain in the world.<br>"
            "<b>of + 복수명사</b>(~ 중에서): This color is the most popular (one) of the three.<br>"
            "※ 형용사 최상급 뒤의 의미가 반복되는 명사는 생략 가능"
        ),
        "qs": [
            q("Mt. Everest is ____ mountain in the world.", ["highest", "the highest"], 1, "최상급 앞에는 <b>the</b>를 붙여 <b>the highest</b>로 써요."),
            q("This color is the most popular ____ the three.", ["in", "of"], 1, "뒤에 복수 대상(the three)이 오므로 ‘~ 중에서’라는 뜻의 <b>of</b>를 써요."),
        ],
    },
    {
        "tag": "4단계 · 중간고사 뒤풀이",
        "title": "불규칙 비교급과 최상급",
        "html": comic("📝 시험 후 동아리실에서 이야기하는 핍, 모모, 곰 아저씨", [
            ("📊", [
                (FOX, 'My math score is <b class="v">better</b> than last time, and science is the <b class="v">best</b>!', "l"),
                (PANDA_Q, 'My cold got <b class="r">worse</b> today. It is the <b class="r">worst</b> day ever.', "r"),
            ]),
            ("☕", [
                (BEAR, 'You need <b class="v">more</b> sleep and <b class="r">less</b> stress than before.', "l"),
                (PANDA, 'Right. I will spend the <b class="r">least</b> time on my phone tonight.', "r"),
            ]),
        ]) + look(
            "gooder, badder, littler라고 하지 않고 왜 모양이 완전히 바뀔까?",
            "자주 쓰이는 4가지 표현(<b>good/well, bad/ill, many/much, little</b>)은 -er/-est 규칙을 따르지 않는 "
            "<b>불규칙 변화</b>를 해요. 원급–비교급–최상급을 한 세트로 외워 두어야 해요.",
            PANDA_T,
        ) + rule(
            "<b>불규칙 비교급 · 최상급</b><br>"
            "• <b>good / well</b> → <b>better</b> → <b>best</b> (좋은 / 잘)<br>"
            "• <b>bad / ill</b> → <b>worse</b> → <b>worst</b> (나쁜 / 아픈)<br>"
            "• <b>many / much</b> → <b>more</b> → <b>most</b> (많은)<br>"
            "• <b>little</b> → <b>less</b> → <b>least</b> (적은)"
        ),
        "qs": [
            q("The weather today is ____ than yesterday.", ["badder", "worse"], 1, "bad의 비교급은 불규칙 변화인 <b>worse</b>예요."),
            q("He drank ____ water than I did.", ["less", "littler"], 0, "little(적은)의 비교급은 불규칙 변화인 <b>less</b>예요."),
        ],
    },
]

final = [
    # 0(K) 개념 우선 확인: 옳은 표현 고르기
    q("(어제만큼 더운) ____", ["as hot as yesterday", "as hotter as yesterday"], 0,
      "원급 비교는 <b>as + 원급 + as</b>이므로 비교급 hotter가 아니라 <b>as hot as yesterday</b>가 맞아요.",
      "8-1-K1 as hot as", "asas"),
    q("(너보다 나이가 더 많은) ____", ["old than you", "older than you"], 1,
      "‘~보다 더 …한’은 <b>비교급 + than</b>으로 쓰므로 <b>older than you</b>가 맞아요.",
      "8-1-K2 older than", "comp"),
    q("(가장 쉬운 방법) ____", ["the easier way", "the easiest way"], 1,
      "‘가장 ~한’은 <b>the + 최상급</b>으로 쓰므로 <b>the easiest way</b>가 맞아요.",
      "8-1-K3 easiest", "super"),
    # A 괄호 안에서 알맞은 것 고르기
    q("This watch is ____ expensive than that one.", ["more", "most"], 0,
      "뒤에 <b>than</b>이 있고 expensive는 긴 단어이므로 비교급 <b>more</b>가 맞아요.",
      "8-1-A1 more expensive", "more"),
    q("Sally is the ____ in our family.", ["younger", "youngest"], 1,
      "<b>the</b>와 범위 표현 <b>in our family</b>가 함께 쓰였으므로 최상급 <b>youngest</b>가 맞아요.",
      "8-1-A2 youngest", "super"),
    q("I can swim as ____ as Peter.", ["well", "better"], 0,
      "<b>as ~ as</b> 사이에는 원급을 쓰므로 better의 원급인 부사 <b>well</b>이 맞아요.",
      "8-1-A3 as well as", "asas"),
    q("Dogs can hear ____ better than humans.", ["very", "far"], 1,
      "비교급 <b>better</b>는 very로 강조할 수 없고 much, even, <b>far</b>, a lot 등으로 강조해요.",
      "8-1-A4 far better", "emph"),
    q("I'm ____ in science than English.", ["interested", "more interested"], 1,
      "뒤에 <b>than</b>이 있고 interested는 긴 단어이므로 비교급 <b>more interested</b>가 맞아요.",
      "8-1-A5 more interested", "more"),
    # B 밑줄 친 부분을 어법에 맞게 고쳐 쓰기
    q("바르게 고친 문장을 고르세요. (원문: The white carpet is softer as the black one.)",
      [
          "The white carpet is softer than the black one.",
          "The white carpet is softer as the black one.",
          "The white carpet is more softer than the black one.",
          "The white carpet is soft than the black one.",
      ],
      0, "비교급 softer 뒤에는 as가 아니라 <b>than</b>을 써야 하므로 <b>softer than</b>이 맞아요.",
      "8-1-B1 softer than", "comp"),
    q("바르게 고친 문장을 고르세요. (원문: Billy is the quieter student in my class.)",
      [
          "Billy is the quieter student in my class.",
          "Billy is the quietest student in my class.",
          "Billy is most quietest student in my class.",
          "Billy is quietest student of my class.",
      ],
      1, "<b>the</b>와 범위 표현 <b>in my class</b>가 있으므로 최상급 <b>the quietest</b>로 고쳐야 해요.",
      "8-1-B2 the quietest", "super"),
    q("바르게 고친 문장을 고르세요. (원문: Today's situation is bad than yesterday's.)",
      [
          "Today's situation is badder than yesterday's.",
          "Today's situation is worst than yesterday's.",
          "Today's situation is worse than yesterday's.",
          "Today's situation is more bad than yesterday's.",
      ],
      2, "bad의 비교급은 불규칙 변화인 <b>worse</b>이므로 <b>worse than</b>으로 고쳐야 해요.",
      "8-1-B3 worse than", "irreg"),
    q("바르게 고친 문장을 고르세요. (원문: Victoria is as more brave as her brother.)",
      [
          "Victoria is as braver as her brother.",
          "Victoria is as brave as her brother.",
          "Victoria is as brave than her brother.",
          "Victoria is more brave as her brother.",
      ],
      1, "원급 비교 <b>as ~ as</b> 사이에는 원급만 쓰므로 more를 빼고 <b>as brave as</b>로 고쳐야 해요.",
      "8-1-B4 as brave as", "asas"),
    q("바르게 고친 문장을 고르세요. (원문: Julia can run very faster than I can.)",
      [
          "Julia can run very faster than I can.",
          "Julia can run more faster than I can.",
          "Julia can run very fast than I can.",
          "Julia can run much faster than I can.",
      ],
      3, "비교급 faster 앞에는 very를 쓸 수 없으므로 <b>much faster</b>(even/far/a lot도 가능)로 고쳐야 해요.",
      "8-1-B5 much faster", "emph"),
    # C 우리말과 일치하도록 문장 완성하기
    q("(Olivia는 그녀의 언니만큼 마르지 않았다.) Olivia is ____ her sister.",
      ["not as thin as", "as not thin as", "not as thinner as", "not thin as"],
      0, "원급 비교의 부정은 <b>not as[so] + 원급 + as</b> 순서로 쓰므로 <b>not as thin as</b>가 맞아요.",
      "8-1-C1 not as thin as", "notas"),
    q("(태양은 달보다 훨씬 더 밝다.) The sun is ____ the moon.",
      ["very brighter than", "much brighter than", "much bright than", "more brighter than"],
      1, "‘훨씬 더 ~한’은 <b>much + 비교급 + than</b>으로 쓰므로 <b>much brighter than</b>이 맞아요.",
      "8-1-C2 much brighter than", "emph"),
    q("(나는 너보다 더 적은 돈을 썼어.) I spent ____ you.",
      ["littler money than", "least money than", "less money than", "more little money than"],
      2, "little(적은)의 비교급은 불규칙 변화인 <b>less</b>이므로 <b>less money than</b>이 맞아요.",
      "8-1-C3 less money than", "irreg"),
    q("(치즈케이크는 그 식당에서 가장 인기 있는 디저트이다.) Cheesecake is ____ in the restaurant.",
      ["the popularest dessert", "most popular dessert", "the more popular dessert", "the most popular dessert"],
      3, "popular는 긴 단어이고 최상급 앞에는 <b>the</b>를 붙이므로 <b>the most popular dessert</b>가 맞아요.",
      "8-1-C4 the most popular dessert", "more"),
    # M 30초 완성 map
    q("(그는 그의 아빠만큼 키가 크다.) He is ____ his father.",
      ["as tall as", "as taller as", "tall as"],
      0, "‘~만큼 …한’은 <b>as + 원급 + as</b>로 쓰므로 <b>as tall as</b>가 맞아요.",
      "8-1-M1 as tall as", "asas"),
    q("(그는 그의 아빠보다 키가 더 크다.) He is ____ his father.",
      ["tall than", "taller than", "more taller than"],
      1, "‘~보다 더 …한’은 <b>비교급 + than</b>으로 쓰므로 <b>taller than</b>이 맞아요.",
      "8-1-M2 taller than", "comp"),
    q("(그는 가족 중에서 가장 키가 크다.) He is ____ in his family.",
      ["most tall", "the taller", "the tallest"],
      2, "‘가장 ~한’은 <b>the + 최상급</b>으로 쓰므로 <b>the tallest</b>가 맞아요.",
      "8-1-M3 the tallest", "super"),
]

B = Bank("8-1")
b = B.add
# asas (7)
b("asas", "This backpack is as ____ as that suitcase.", ["heavy", "heavier", "heaviest"], 0, "<b>as ~ as</b> 사이에는 형용사 원급을 쓰므로 <b>heavy</b>가 맞아요.")
b("asas", "Jina speaks English as ____ as her sister.", ["more clearly", "clearly", "most clearly"], 1, "<b>as ~ as</b> 사이에는 부사 원급을 쓰므로 <b>clearly</b>가 맞아요.")
b("asas", "My room is ____ my brother's room.", ["as clean as", "as cleaner as", "clean as"], 0, "‘~만큼 …한’은 <b>as + 원급 + as</b>이므로 <b>as clean as</b>가 맞아요.")
b("asas", "Our team practiced as ____ as the other team.", ["harder", "hard", "hardest"], 1, "<b>as ~ as</b> 사이에는 부사 원급 <b>hard</b>를 써야 해요.")
b("asas", "This smartphone is as ____ as a tablet.", ["more useful", "most useful", "useful"], 2, "긴 형용사도 <b>as ~ as</b> 사이에는 원급 <b>useful</b>을 그대로 써요.")
b("asas", "Kevin can jump as ____ as his older brother.", ["high", "higher", "highest"], 0, "<b>as ~ as</b> 사이에는 원급을 쓰므로 <b>high</b>가 맞아요.")
b("asas", "The train moves as ____ as a sports car.", ["faster", "fast", "fastest"], 1, "<b>as ~ as</b> 사이에는 부사 원급 <b>fast</b>를 써야 해요.")

# notas (6)
b("notas", "(이 문제는 저 문제만큼 어렵지 않다.) This question is ____ that one.", ["not as difficult as", "as not difficult as", "not as more difficult as"], 0, "원급 비교 부정은 <b>not as + 원급 + as</b> 순서로 써요.")
b("notas", "(이번 주는 지난주만큼 춥지 않다.) This week is ____ last week.", ["not so colder as", "not so cold as", "so not cold as"], 1, "부정문에서는 <b>not so + 원급 + as</b>를 쓸 수 있으므로 <b>not so cold as</b>가 맞아요.")
b("notas", "(그 카페는 도서관만큼 조용하지 않다.) The cafe is ____ the library.", ["not quiet as", "not as quieter as", "not as quiet as"], 2, "원급 비교 부정은 <b>not as + 원급 + as</b>이므로 <b>not as quiet as</b>가 맞아요.")
b("notas", "(내 자전거는 네 것만큼 빠르지 않다.) My bike is ____ yours.", ["not as fast as", "not as faster as", "as not fast as"], 0, "<b>not as + 원급 + as</b> 사이에 원급 fast를 써서 <b>not as fast as</b>가 맞아요.")
b("notas", "(이 재킷은 내 코트만큼 따뜻하지 않다.) This jacket is ____ my coat.", ["not warmer as", "not so warm as", "not so warmest as"], 1, "부정문에서 ‘~만큼 …하지 않은’은 <b>not so + 원급 + as</b>이므로 <b>not so warm as</b>가 맞아요.")
b("notas", "(그는 예전만큼 일찍 일어나지 않는다.) He does ____ before.", ["not wake up as earlier as", "not wake up early as", "not wake up as early as"], 2, "부정문에서도 <b>as + 원급 + as</b>를 쓰므로 <b>not wake up as early as</b>가 맞아요.")

# comp (7)
b("comp", "This river is ____ than that lake.", ["deep", "deeper", "deepest"], 1, "뒤에 <b>than</b>이 있으므로 비교급 <b>deeper</b>가 맞아요.")
b("comp", "My desk is wider ____ yours.", ["as", "than", "of"], 1, "비교급 wider 뒤에서 ‘~보다’를 나타낼 때는 <b>than</b>을 써요.")
b("comp", "Summer nights are ____ than winter nights.", ["shorter", "short", "shortest"], 0, "뒤에 <b>than</b>이 있으므로 비교급 <b>shorter</b>가 맞아요.")
b("comp", "The subway arrived ____ than the bus.", ["early", "earliest", "earlier"], 2, "뒤에 <b>than</b>이 있으므로 early의 비교급 <b>earlier</b>가 맞아요.")
b("comp", "This box is ____ than the green one.", ["heavy", "heavier", "more heavier"], 1, "heavy의 비교급은 y를 i로 고치고 -er을 붙여 <b>heavier</b>로 써요.")
b("comp", "Your handwriting is ____ than mine.", ["neater", "neat", "neatest"], 0, "뒤에 <b>than</b>이 있으므로 비교급 <b>neater</b>가 맞아요.")
b("comp", "This winter is ____ than last winter.", ["cold", "more colder", "colder"], 2, "cold의 비교급은 <b>colder</b>이며 more를 중복해서 붙이지 않아요.")

# more (6)
b("more", "History is ____ interesting than math to me.", ["more", "most", "much"], 0, "뒤에 <b>than</b>이 있고 interesting은 긴 단어이므로 비교급 <b>more</b>가 맞아요.")
b("more", "This sofa is ____ comfortable than that chair.", ["most", "more", "very"], 1, "뒤에 <b>than</b>이 있으므로 긴 형용사 comfortable의 비교급은 <b>more</b> comfortable이에요.")
b("more", "She solved the puzzle ____ carefully than I did.", ["more", "most", "very"], 0, "부사 carefully(-ly)의 비교급은 앞에 <b>more</b>를 붙여 <b>more</b> carefully로 써요.")
b("more", "This is the ____ exciting game of the year.", ["more", "most", "much"], 1, "앞에 <b>the</b>가 있고 긴 형용사 exciting의 최상급이므로 <b>most</b>가 맞아요.")
b("more", "Health is ____ important than money.", ["importantest", "most important", "more important"], 2, "뒤에 <b>than</b>이 있고 important는 긴 단어이므로 <b>more important</b>가 맞아요.")
b("more", "That museum is the ____ famous place in the city.", ["more", "much", "most"], 2, "<b>the</b>와 범위 표현 <b>in the city</b>가 있으므로 최상급 <b>most</b>가 맞아요.")

# emph (6)
b("emph", "This movie is ____ funnier than the first one.", ["very", "much", "so"], 1, "비교급 funnier는 very나 so로 강조할 수 없고 <b>much</b>로 강조해요.")
b("emph", "Your plan is ____ better than mine.", ["even", "very", "too"], 0, "비교급 better를 ‘훨씬 더’라고 강조할 때는 <b>even</b>을 쓸 수 있어요(very/too 불가).")
b("emph", "The new library is ____ bigger than the old one.", ["very", "many", "far"], 2, "비교급 bigger 앞에는 very나 many가 아니라 <b>far</b>로 강조해요.")
b("emph", "This backpack is ____ lighter than my old one.", ["a lot", "very", "so"], 0, "비교급 lighter를 강조할 때는 <b>a lot</b>을 쓸 수 있어요(very/so 불가).")
b("emph", "This math problem is ____ difficult.", ["much", "very", "far"], 1, "difficult는 비교급이 아니라 <b>원급</b>이므로 <b>very</b>로 강조해야 해요.")
b("emph", "The second exam was ____ more difficult than the first one.", ["very", "much", "so"], 1, "비교급 <b>more difficult</b> 앞에는 very가 아니라 <b>much</b>로 강조해요.")

# super (6)
b("super", "This is ____ building in our town.", ["the tallest", "tallest", "the taller"], 0, "‘가장 ~한’은 <b>the + 최상급</b>으로 쓰므로 <b>the tallest</b>가 맞아요.")
b("super", "Mina is the fastest runner ____ our school.", ["of", "in", "than"], 1, "뒤에 장소·집단(our school)이 올 때는 <b>in</b>을 써요.")
b("super", "This peach is the sweetest ____ the five.", ["in", "than", "of"], 2, "뒤에 복수 대상(the five)이 올 때는 ‘~ 중에서’라는 뜻의 <b>of</b>를 써요.")
b("super", "January is ____ month of the year.", ["the colder", "coldest", "the coldest"], 2, "최상급은 <b>the + 최상급</b> 형태이므로 <b>the coldest</b>가 맞아요.")
b("super", "Which river is ____ in Korea?", ["the longest", "the longer", "the most long"], 0, "범위 표현 <b>in Korea</b>와 함께 ‘가장 긴’을 나타내므로 <b>the longest</b>가 맞아요.")
b("super", "He is the youngest ____ all the players on the team.", ["in", "of", "than"], 1, "뒤에 복수명사(all the players)가 오므로 ‘~ 중에서’라는 뜻의 <b>of</b>가 맞아요.")

# irreg (6)
b("irreg", "My English is ____ now than last year.", ["gooder", "better", "best"], 1, "good의 비교급은 불규칙 변화인 <b>better</b>예요.")
b("irreg", "This is the ____ pizza in our neighborhood.", ["best", "goodest", "better"], 0, "<b>the</b>와 <b>in our neighborhood</b>가 있으므로 good의 최상급 <b>best</b>가 맞아요.")
b("irreg", "The traffic on Friday is ____ than on Monday.", ["badder", "worst", "worse"], 2, "뒤에 <b>than</b>이 있으므로 bad의 비교급 <b>worse</b>가 맞아요.")
b("irreg", "That was the ____ movie of the three.", ["worse", "worst", "baddest"], 1, "<b>the</b>와 <b>of the three</b>가 있으므로 bad의 최상급 <b>worst</b>가 맞아요.")
b("irreg", "She read ____ books than I did this month.", ["more", "most", "manyer"], 0, "뒤에 <b>than</b>이 있으므로 many의 비교급 <b>more</b>가 맞아요.")
b("irreg", "This juice has the ____ sugar of all the drinks.", ["less", "littlest", "least"], 2, "<b>the</b>와 <b>of all the drinks</b>가 있으므로 little의 최상급 <b>least</b>가 맞아요.")

finalIntro = (
    "이제 책 문제를 섞어서 풀어요. 문장에 <b>as ~ as(원급)</b>, <b>than(비교급)</b>, "
    "<b>the + in/of(최상급)</b> 중 어떤 신호가 있는지 먼저 찾고, <b>비교급 강조(very 불가)</b>와 "
    "<b>불규칙 변화</b>도 놓치지 마세요."
)

summary = (
    "⭐ <b>정리</b> · 원급: as + 원급 + as / not as[so] + 원급 + as · "
    "비교급: -er / more + 원급 + than · 비교급 강조: much, even, far, a lot (very ❌) · "
    "최상급: the + -est / most + 원급 + in(장소·집단) / of(복수명사) · "
    "불규칙: good/well–better–best, bad/ill–worse–worst, many/much–more–most, little–less–least"
)

save(
    sys.argv[1],
    "8-1",
    "중학영문법 클리어 2 · Chapter 8 Unit 1",
    "중학영문법클리어2.pdf (Google Drive) Chapter 8 Unit 1: 원급, 비교급, 최상급",
    CONCEPTS,
    finalIntro,
    steps,
    final,
    B.items,
    summary,
)
