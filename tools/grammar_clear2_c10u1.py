# 중학영문법 클리어 2 Chapter 10 Unit 1 (시간·이유·조건의 접속사) → content/grammar/clear2-c10u1.json
# 실전 20 = K2 + A4 + B4 + C4 + M5 + E1
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, PANDA_Q, FOX_T, PANDA_T

CONCEPTS = {
    "time": "시간 접속사 when·while·until·before·after·as",
    "reason": "이유·결과 접속사 because·since·as (~때문에) / so (그래서)",
    "becauseof": "접속사 because(+주어·동사) vs 전치사구 because of(+명사구)",
    "sothat": "so + 형용사/부사 + that + 절 (매우 ~해서 …하다)",
    "if": "조건 접속사 if (만약 ~하면)",
    "unless": "조건 접속사 unless = if ~ not (not 중복 금지)",
    "though": "양보 접속사 though·although·even though (비록 ~이지만)",
    "tense": "시간·조건 부사절의 시제 (미래 대신 현재시제)",
}

steps = [
    {
        "tag": "1단계 · 시험 기간 하루",
        "title": "시간을 나타내는 접속사",
        "html": comic("📚 핍과 모모가 시험 공부를 해요", [
            ("🕛", [
                (FOX, '<b class="v">When</b> I checked my phone, it was already midnight.', "l"),
                (PANDA, 'I listened to music <b class="v">while</b> I was studying.', "r"),
            ]),
            ("☕", [
                (BEAR, 'Review your notes <b class="v">before</b> you take the test, and rest <b class="v">after</b> it ends.', "l"),
                (FOX_T, 'Let\'s stay here <b class="r">until</b> we finish this chapter.', "r"),
            ]),
            ("📈", [
                (PANDA, '<b class="r">As</b> the exam got closer, we became more focused!', "l"),
            ]),
        ]) + look(
            "when, while, until, before, after, as 뒤에는 모두 어떤 형태가 왔을까?",
            "모두 <b>접속사</b>라서 뒤에 <b>주어 + 동사</b>(절)가 와요. 문맥에 맞게 때(when), 동안(while), ~할 때까지(until), 전/후(before/after), ~하면서(as)를 골라요.",
            FOX_T,
        ) + rule(
            "<b>when</b> ~할 때 · <b>while</b> ~하는 동안 · <b>until</b> ~할 때까지<br>"
            "<b>before</b> ~하기 전에 · <b>after</b> ~한 후에 · <b>as</b> ~할 때, ~하면서<br>"
            "접속사절이 문장 앞에 오면 콤마(,)로 주절과 구분해요: <b>When</b> I looked outside, it was snowing."
        ),
        "qs": [
            q("She listened to podcasts ____ she was walking to school.", ["while", "before"], 0,
              "등교하는 <b>동안</b> 팟캐스트를 들었다는 뜻이므로 <b>while</b>."),
            q("Check your answers carefully ____ you hand in the test.", ["before", "after"], 0,
              "시험지를 내기 <b>전에</b> 답을 확인하라는 뜻이므로 <b>before</b>."),
        ],
    },
    {
        "tag": "2단계 · 비 오는 날 동아리실",
        "title": "이유·결과의 접속사 & because of",
        "html": comic("☔ 비가 쏟아져 동아리실에 모였어요", [
            ("🌧️", [
                (FOX_Q, 'I missed the bus <b class="v">because</b> I left school late.', "l"),
                (PANDA, '<b class="v">Since</b> it\'s raining hard, let\'s wait inside.', "r"),
            ]),
            ("🏀", [
                (BEAR, 'The match was canceled <b class="r">because of</b> the heavy rain, <b class="v">so</b> we\'ll practice indoors.', "l"),
            ]),
            ("💨", [
                (FOX, 'The wind was <b class="r">so</b> strong <b class="r">that</b> I couldn\'t open my umbrella!', "l"),
                (PANDA_Q, 'Good thing you made it here safely!', "r"),
            ]),
        ]) + look(
            "because 뒤와 because of 뒤는 어떻게 다르고, so 와 so ~ that 은 무슨 차이일까?",
            "<b>because</b> 뒤에는 <b>주어 + 동사</b>(I left ...), <b>because of</b> 뒤에는 <b>명사(구)</b>(the heavy rain)가 와요. <b>so</b>는 '그래서', <b>so + 형용사/부사 + that</b>은 '매우 ~해서 …하다'예요.",
            PANDA_T,
        ) + rule(
            "이유: <b>because / since / as</b> + 주어 + 동사 (~이기 때문에, ~이므로)<br>"
            "주의: <b>because of</b> + 명사(구) (전치사구이므로 뒤에 주어·동사 ❌)<br>"
            "결과: <b>so</b> (그래서) · <b>so + 형용사/부사 + that + 주어 + 동사</b> (너무 ~해서 …하다)"
        ),
        "qs": [
            q("The picnic was canceled ____ the bad weather.", ["because", "because of"], 1,
              "뒤에 the bad weather(명사구)가 오므로 전치사구 <b>because of</b>."),
            q("The math problem was ____ difficult that nobody solved it.", ["so", "because"], 0,
              "<b>so + 형용사 + that</b>(너무 ~해서 …하다) 구문이므로 <b>so</b>."),
        ],
    },
    {
        "tag": "3단계 · 수학여행 준비",
        "title": "조건·양보의 접속사",
        "html": comic("🎒 수학여행 짐을 싸며 이야기해요", [
            ("🚌", [
                (PANDA, '<b class="v">If</b> you pack light, walking around will be much easier.', "l"),
                (FOX_T, '<b class="r">Unless</b> we leave by 8:00, we\'ll miss the school bus!', "r"),
            ]),
            ("🌦️", [
                (BEAR, '<b class="v">Although</b> the forecast says it might rain, the trip will still go on.', "l"),
                (FOX, 'I\'m excited <b class="v">even though</b> I have to wake up early!', "r"),
            ]),
        ]) + look(
            "Unless you don't leave 처럼 쓰면 왜 틀릴까? 또 if 와 although 는 어떻게 다를까?",
            "<b>unless</b> 자체가 <b>if ~ not</b>(~하지 않으면)이라는 부정 뜻이라서 <b>not을 함께 쓰면 이중 부정</b>이 돼요. <b>if</b>는 조건(~하면), <b>though/although/even though</b>는 반대되는 사실(비록 ~이지만)을 연결해요.",
            FOX_T,
        ) + rule(
            "<b>if</b> (만약) ~하면 · <b>unless</b> (만약) ~하지 않으면 (= if ~ not)<br>"
            "⚠️ <b>unless</b> 절에는 <b>not 금지</b>! (Unless you don't have a ticket ❌ → Unless you have a ticket ⭕)<br>"
            "<b>though / although / even though</b> = 비록 ~이지만, ~에도 불구하고"
        ),
        "qs": [
            q("____ you finish your report today, you can't join the club tomorrow.", ["If", "Unless"], 1,
              "'오늘 보고서를 끝내지 않으면'이라는 부정 조건이므로 <b>Unless</b>."),
            q("____ he practiced only for a week, he played the song well.", ["Although", "Because"], 0,
              "'일주일밖에 연습하지 않았지만 잘 연주했다'는 양보 관계이므로 <b>Although</b>."),
        ],
    },
    {
        "tag": "4단계 · 내일 발표 약속",
        "title": "시험 point: 시간·조건 부사절의 시제",
        "html": comic("🎤 내일 발표 자료를 준비해요", [
            ("💻", [
                (FOX, '<b class="v">When</b> I <b class="r">finish</b> my slides tonight, I will send them to you.', "l"),
                (PANDA_Q, 'Tonight is the future! Why didn\'t you say "will finish"?', "r"),
            ]),
            ("💡", [
                (BEAR, 'Good question! <b class="v">If</b> it <b class="r">rains</b> tomorrow, we will stay inside. No "will" after <b class="v">when</b> or <b class="v">if</b>!', "l"),
                (PANDA, 'Aha! So we wait <b class="v">until</b> he <b class="r">gets</b> here, not "will get"!', "r"),
            ]),
        ]) + look(
            "미래의 일인데도 when 절과 if 절에 will을 쓰지 않는 규칙은 무엇일까?",
            "<b>시간·조건 부사절</b>(when, while, before, after, until, if, unless)에서는 <b>미래시제(will) 대신 현재시제</b>를 써요. 주절에는 그대로 미래시제(will)를 써요.",
            PANDA_T,
        ) + rule(
            "<b>시간·조건 부사절</b>에서는 미래시제 대신 <b>현재시제</b> 사용!<br>"
            "When I <b>come</b> back, I will call you. (will come ❌)<br>"
            "If it <b>rains</b> tomorrow, the event will be canceled. (will rain ❌)<br>"
            "※ 주어가 3인칭 단수(he, she, it)이면 현재시제 동사에 <b>-s/-es</b>를 꼭 붙여요!"
        ),
        "qs": [
            q("I will text you when the train ____.", ["arrives", "will arrive"], 0,
              "when이 이끄는 시간 부사절에서는 미래 대신 현재시제(3인칭 단수) → <b>arrives</b>."),
            q("If it ____ sunny tomorrow, we will ride our bikes.", ["is", "will be"], 0,
              "if가 이끄는 조건 부사절에서는 미래 대신 현재시제 → <b>is</b>."),
        ],
    },
]

final = [
    # K 개념 우선 확인 (섹션 0)
    q("Please wait here <u>until I come back</u>. (밑줄 친 부분의 알맞은 해석은?)",
      ["내가 돌아오기 때문에", "내가 돌아올 때까지"], 1,
      "시간 접속사 <b>until</b>은 '~할 때까지'라는 뜻이므로 <b>내가 돌아올 때까지</b>.",
      "10-1-K1 until", "time"),
    q("<u>If it stops raining</u>, let's go on a picnic. (밑줄 친 부분의 알맞은 해석은?)",
      ["비오는 것이 멈추면", "비오는 것이 멈추지 않으면"], 0,
      "조건 접속사 <b>if</b>는 '(만약) ~하면'이라는 뜻이므로 <b>비오는 것이 멈추면</b>.",
      "10-1-K2 if", "if"),
    # A 괄호 안에서 알맞은 것 고르기
    q("I set the table ____ Dad was cooking pasta.",
      ["while", "unless"], 0,
      "'아빠가 파스타를 요리하는 동안'이라는 동시 상황의 시간이므로 <b>while</b>.",
      "10-1-A1 while", "time"),
    q("Emily couldn't call you ____ she was very busy.",
      ["until", "because"], 1,
      "전화하지 못한 이유('매우 바빴기 때문에')를 나타내므로 <b>because</b>.",
      "10-1-A2 because", "reason"),
    q("It was so hot ____ I couldn't do anything.",
      ["as", "that"], 1,
      "<b>so + 형용사 + that</b>(매우 ~해서 …하다) 구문이므로 <b>that</b>.",
      "10-1-A3 so that", "sothat"),
    q("Steve got good grades ____ he didn't study hard.",
      ["if", "even though"], 1,
      "'열심히 공부하지 않았음에도 불구하고' 좋은 성적을 받았다는 양보 관계이므로 <b>even though</b>.",
      "10-1-A4 even though", "though"),
    # B 밑줄 친 부분을 어법에 맞게 고쳐 쓰기
    q("(밑줄을 어법에 맞게 고친 문장은?) If you <u>will call</u> her, she will be pleased.",
      [
          "If you call her, she will be pleased.",
          "If you will call her, she is pleased.",
          "If you called her, she will be pleased.",
          "If you calls her, she will be pleased.",
      ], 0,
      "조건 부사절(if절)에서는 미래 대신 현재시제를 쓰므로 <b>If you call her, she will be pleased.</b>",
      "10-1-B1 if present", "tense"),
    q("(밑줄을 어법에 맞게 고친 문장은?) Jack didn't come <u>because of</u> he was sick.",
      [
          "Jack didn't come because of his sick.",
          "Jack didn't come because he was sick.",
          "Jack didn't come because of was sick.",
      ], 1,
      "뒤에 주어+동사(he was sick)가 오므로 전치사구 because of 대신 접속사 <b>because</b>를 써요.",
      "10-1-B2 because", "becauseof"),
    q("(밑줄을 어법에 맞게 고친 문장은?) Unless you <u>don't leave</u> now, you'll be late for the meeting.",
      [
          "Unless you didn't leave now, you'll be late for the meeting.",
          "Unless you not leave now, you'll be late for the meeting.",
          "Unless you leave now, you'll be late for the meeting.",
          "Unless you will leave now, you'll be late for the meeting.",
      ], 2,
      "unless에는 이미 부정(not)이 포함되어 있으므로 not을 빼고 <b>Unless you leave now, you'll be late for the meeting.</b>",
      "10-1-B3 unless", "unless"),
    q("(밑줄을 어법에 맞게 고친 문장은?) She'll study abroad after she <u>will graduate</u> from high school.",
      [
          "She'll study abroad after she graduate from high school.",
          "She'll study abroad after she graduates from high school.",
          "She studies abroad after she will graduate from high school.",
          "She'll study abroad after she graduating from high school.",
      ], 1,
      "시간 부사절(after절)에서는 미래 대신 현재시제를 쓰고 주어가 3인칭 단수(she)이므로 <b>graduates</b>.",
      "10-1-B4 after present", "tense"),
    # C 보기의 접속사와 괄호 안의 말로 문장 완성
    q("(두통이 있을 때 이 약을 먹어.) Take this medicine ____ a headache.",
      [
          "Take this medicine when you have a headache.",
          "Take this medicine when you will have a headache.",
          "Take this medicine when have a headache.",
          "Take this medicine unless you have a headache.",
      ], 0,
      "'~할 때'는 접속사 <b>when</b> + 주어·현재동사(you have) → <b>Take this medicine when you have a headache.</b>",
      "10-1-C1 when", "time"),
    q("(비밀번호를 잊어버려서 나는 그 파일을 열 수 없었다.) I couldn't open the file ____ the password.",
      [
          "I couldn't open the file since I forget the password.",
          "I couldn't open the file since I forgot the password.",
          "I couldn't open the file although I forgot the password.",
          "I couldn't open the file since forgot the password.",
      ], 1,
      "이유 접속사 <b>since</b>(~때문에)와 과거시제(I forgot)를 써서 <b>I couldn't open the file since I forgot the password.</b>",
      "10-1-C2 since", "reason"),
    q("(비록 나는 피곤했지만 잠을 잘 수 없었다.) ____, I couldn't sleep.",
      [
          "Although I tired, I couldn't sleep.",
          "Although I am tired, I couldn't sleep.",
          "Although I was tired, I couldn't sleep.",
          "Since I was tired, I couldn't sleep.",
      ], 2,
      "양보 접속사 <b>Although</b> 뒤에 주어+be동사 과거형(I was tired)을 써서 <b>Although I was tired, I couldn't sleep.</b>",
      "10-1-C3 although", "though"),
    q("(네가 바쁘지 않으면 쇼핑하러 가자.) ____, let's go shopping.",
      [
          "Unless you aren't busy, let's go shopping.",
          "Unless you busy, let's go shopping.",
          "Unless you are busy, let's go shopping.",
          "When you are busy, let's go shopping.",
      ], 2,
      "'~하지 않으면'은 <b>Unless</b>(not 중복 금지) + 주어·be동사(you are busy) → <b>Unless you are busy, let's go shopping.</b>",
      "10-1-C4 unless", "unless"),
    # M 30초 완성 map
    q("I'll call you when I ____ there.",
      ["get", "will get"], 0,
      "when이 이끄는 시간 부사절에서는 미래 대신 현재시제를 쓰므로 <b>get</b>.",
      "10-1-M1 when present", "tense"),
    q("I wore a coat ____ it was cold outside.",
      ["so", "because"], 1,
      "코트를 입은 이유('밖이 추웠기 때문에')가 뒤에 오므로 <b>because</b>.",
      "10-1-M2 because", "reason"),
    q("He is ____ short that he can't ride the roller coaster.",
      ["so", "as"], 0,
      "<b>so + 형용사 + that</b>(너무 ~해서 …하다) 구문이므로 <b>so</b>.",
      "10-1-M3 so that", "sothat"),
    q("If you don't hurry, you'll be late. = ____ you hurry, you'll be late.",
      ["If", "Unless", "Although"], 1,
      "<b>if ~ not</b>(~하지 않으면)은 한 단어 접속사 <b>Unless</b>로 바꿀 수 있어요.",
      "10-1-M4 unless", "unless"),
    q("____ she is a millionaire, she lives in a small house.",
      ["If", "Although"], 1,
      "'백만장자이지만 작은 집에 산다'는 양보 관계이므로 <b>Although</b>.",
      "10-1-M5 although", "though"),
    # E 책 설명 예문 보충
    q("All flights were canceled ____ the hurricane.",
      ["because", "because of", "so"], 1,
      "뒤에 the hurricane(명사구)이 오므로 접속사 because가 아니라 전치사구 <b>because of</b>.",
      "10-1-E1 because of", "becauseof"),
]

B = Bank("10-1")
b = B.add
# time (7)
b("time", "Turn off the lights ____ you leave the classroom.", ["before", "until", "while"], 0,
  "교실을 나가기 <b>전에</b> 불을 끄라는 뜻이므로 <b>before</b>.")
b("time", "Someone knocked on the door ____ I was taking a shower.", ["while", "until", "unless"], 0,
  "샤워를 하는 <b>동안</b> 누가 문을 두드렸다는 뜻이므로 <b>while</b>.")
b("time", "____ I opened the window, fresh air came into the room.", ["When", "Until", "Unless"], 0,
  "창문을 열었을 <b>때</b> 신선한 공기가 들어왔으므로 <b>When</b>.")
b("time", "We stayed at the library ____ it closed at 9:00.", ["until", "because", "unless"], 0,
  "9시에 문을 닫을 <b>때까지</b> 도서관에 있었으므로 <b>until</b>.")
b("time", "(축제가 끝난 후에 우리는 공원을 청소했다.) We cleaned up the park ____ the festival ended.", ["after", "before", "while"], 0,
  "축제가 끝난 <b>후에</b> 공원을 청소했으므로 <b>after</b>.")
b("time", "____ time went by, the puppy grew much bigger.", ["As", "Until", "Unless"], 0,
  "'시간이 흐르면서'라는 변화를 나타내므로 <b>As</b>.")
b("time", "Don't send text messages ____ you are riding a bike.", ["while", "until", "after"], 0,
  "자전거를 타는 <b>동안</b> 문자를 보내지 말라는 뜻이므로 <b>while</b>.")
# reason (6)
b("reason", "I stayed home ____ I had a high fever.", ["because", "so", "although"], 0,
  "집에 머문 이유('열이 높았기 때문에')를 나타내므로 <b>because</b>.")
b("reason", "____ it was very late, we decided to take a taxi.", ["Since", "Until", "Unless"], 0,
  "'매우 늦었기 때문에' 택시를 타기로 했다는 이유이므로 <b>Since</b>.")
b("reason", "My bike broke down, ____ I had to walk to school.", ["so", "because", "although"], 0,
  "자전거가 고장 나서 <b>그래서</b> 걸어가야 했다는 결과이므로 <b>so</b>.")
b("reason", "She missed the morning class ____ she overslept.", ["as", "so", "until"], 0,
  "수업에 빠진 이유('늦잠을 잤기 때문에')를 나타내므로 <b>as</b>.")
b("reason", "The tickets were sold out, ____ we watched a movie at home.", ["so", "because", "since"], 0,
  "표가 매진되어 <b>그래서</b> 집에서 영화를 봤다는 결과이므로 <b>so</b>.")
b("reason", "____ he forgot his wallet, he couldn't buy lunch.", ["Since", "So", "Although"], 0,
  "'지갑을 잊어버렸기 때문에' 점심을 살 수 없었다는 이유이므로 <b>Since</b>.")
# becauseof (5)
b("becauseof", "The soccer game was delayed ____ the heavy snow.", ["because of", "because", "since"], 0,
  "뒤에 the heavy snow(명사구)가 오므로 전치사구 <b>because of</b>.")
b("becauseof", "We couldn't go hiking ____ it was too foggy.", ["because", "because of"], 0,
  "뒤에 주어+동사(it was too foggy)가 오므로 접속사 <b>because</b>.")
b("becauseof", "She was late for school ____ the traffic jam.", ["because of", "because", "as"], 0,
  "뒤에 the traffic jam(명사구)이 오므로 전치사구 <b>because of</b>.")
b("becauseof", "I woke up early ____ the loud noise outside.", ["because of", "because"], 0,
  "뒤에 the loud noise outside(명사구)가 오므로 전치사구 <b>because of</b>.")
b("becauseof", "He didn't join the trip ____ he had a math exam.", ["because", "because of"], 0,
  "뒤에 주어+동사(he had a math exam)가 오므로 접속사 <b>because</b>.")
# sothat (5)
b("sothat", "The box was ____ heavy that I couldn't lift it.", ["so", "as", "because"], 0,
  "<b>so + 형용사 + that</b>(너무 ~해서 …하다) 구문이므로 <b>so</b>.")
b("sothat", "She ran so fast ____ nobody could catch her.", ["that", "as", "until"], 0,
  "<b>so + 부사 + that</b>(매우 ~해서 …하다) 구문이므로 <b>that</b>.")
b("sothat", "The soup was ____ hot that I burned my tongue.", ["so", "as", "when"], 0,
  "<b>so + 형용사 + that</b> 구문이므로 <b>so</b>.")
b("sothat", "The movie was so boring ____ I fell asleep in the theater.", ["that", "as", "while"], 0,
  "<b>so + 형용사 + that</b> 구문이므로 <b>that</b>.")
b("sothat", "He spoke ____ quietly that we couldn't hear him.", ["so", "as", "if"], 0,
  "<b>so + 부사 + that</b> 구문이므로 <b>so</b>.")
# if (4)
b("if", "____ you have any questions, please raise your hand.", ["If", "Unless", "Although"], 0,
  "'만약 질문이 있으면' 손을 들라는 조건이므로 <b>If</b>.")
b("if", "We can play basketball outside ____ the weather is nice.", ["if", "unless", "although"], 0,
  "'날씨가 좋으면' 밖에서 농구를 할 수 있다는 조건이므로 <b>if</b>.")
b("if", "____ you press this button, the machine will start.", ["If", "Unless", "Though"], 0,
  "'이 버튼을 누르면' 기계가 작동한다는 조건이므로 <b>If</b>.")
b("if", "You can borrow my umbrella ____ you need one.", ["if", "unless", "although"], 0,
  "'우산이 필요하면' 빌려 가도 된다는 조건이므로 <b>if</b>.")
# unless (6)
b("unless", "____ you study harder, you won't pass the test.", ["Unless", "If", "Because"], 0,
  "'더 열심히 공부하지 않으면' 통과하지 못한다는 부정 조건이므로 <b>Unless</b>.")
b("unless", "You'll catch a cold ____ you wear a warm jacket.", ["unless", "if", "because"], 0,
  "'따뜻한 재킷을 입지 않으면' 감기에 걸린다는 뜻이므로 <b>unless</b>.")
b("unless", "If you don't water the plants, they will die. = ____ you water the plants, they will die.",
  ["Unless", "If", "Although"], 0,
  "<b>if ~ not</b>(~하지 않으면)은 접속사 <b>Unless</b>로 바꿀 수 있어요.")
b("unless", "We will miss the train ____ we leave right now.", ["unless", "if", "since"], 0,
  "'지금 바로 출발하지 않으면' 기차를 놓친다는 뜻이므로 <b>unless</b>.")
b("unless", "(어법에 맞는 문장은?) ____, you can't borrow books from the library.",
  ["Unless you have a student ID", "Unless you don't have a student ID", "Unless you will have a student ID"], 0,
  "unless절에는 not과 will을 쓰지 않으므로 <b>Unless you have a student ID</b>.")
b("unless", "(어법에 맞는 문장은?) ____, we can't start the game.",
  ["Unless everyone arrives", "Unless everyone doesn't arrive", "Unless everyone will arrive"], 0,
  "unless절에는 not과 will을 쓰지 않고 현재시제로 쓰므로 <b>Unless everyone arrives</b>.")
# though (5)
b("though", "____ it was very cold, they went swimming in the sea.", ["Although", "Because", "If"], 0,
  "'매우 추웠지만 바다에서 수영했다'는 양보 관계이므로 <b>Although</b>.")
b("though", "He kept running ____ his leg hurt a lot.", ["even though", "because", "if"], 0,
  "'다리가 많이 아팠음에도 불구하고' 계속 달렸으므로 <b>even though</b>.")
b("though", "____ she is young, she speaks three languages well.", ["Though", "Because", "Unless"], 0,
  "'어리지만 3개 국어를 잘한다'는 양보 관계이므로 <b>Though</b>.")
b("though", "They lost the game ____ they tried their best.", ["although", "so", "if"], 0,
  "'최선을 다했지만 경기에 졌다'는 양보 관계이므로 <b>although</b>.")
b("though", "____ the restaurant was small, the food was amazing.", ["Even though", "Because", "Unless"], 0,
  "'식당은 작았지만 음식은 훌륭했다'는 양보 관계이므로 <b>Even though</b>.")
# tense (6)
b("tense", "I'll lend you the book when I ____ reading it.", ["finish", "will finish"], 0,
  "when이 이끄는 시간 부사절에서는 미래 대신 현재시제를 쓰므로 <b>finish</b>.")
b("tense", "If she ____ the contest, she will be very happy.", ["wins", "will win", "win"], 0,
  "if가 이끄는 조건 부사절에서는 미래 대신 현재시제(3인칭 단수) → <b>wins</b>.")
b("tense", "Let's stay in the classroom until the teacher ____.", ["comes", "will come", "come"], 0,
  "until이 이끄는 시간 부사절에서는 미래 대신 현재시제(3인칭 단수) → <b>comes</b>.")
b("tense", "Before he ____ for Busan, we will have a goodbye party.", ["leaves", "will leave", "leave"], 0,
  "before가 이끄는 시간 부사절에서는 미래 대신 현재시제(3인칭 단수) → <b>leaves</b>.")
b("tense", "We will go camping if it ____ too cold this weekend.", ["isn't", "won't be"], 0,
  "if가 이끄는 조건 부사절에서는 미래 대신 현재시제(부정형) → <b>isn't</b>.")
b("tense", "After she ____ dinner, she will do her homework.", ["eats", "will eat", "eat"], 0,
  "after가 이끄는 시간 부사절에서는 미래 대신 현재시제(3인칭 단수) → <b>eats</b>.")

save(
    sys.argv[1],
    "10-1",
    "중학영문법 클리어 2 · Chapter 10 Unit 1",
    "중학영문법클리어2.pdf (Google Drive) Chapter 10 Unit 1: 시간·이유·조건의 접속사",
    CONCEPTS,
    "이제 책 문제를 섞어서 풀어요. 먼저 두 절의 관계가 <b>시간·이유·결과·조건·양보</b> 중 무엇인지 파악하고, <b>because of(+명사구)</b>·<b>unless(not 금지)</b>·<b>시간·조건 부사절 현재시제</b> 함정을 꼭 확인하세요.",
    steps,
    final,
    B.items,
    "⭐ <b>정리</b> · 시간 when/while/until/before/after/as · 이유 because/since/as (+절) vs because of (+명사구) · "
    "결과 so / so ~ that · 조건 if / unless(=if ~ not, not 금지) · 양보 though/although/even though · "
    "시간·조건 부사절은 미래 대신 현재시제!",
)
