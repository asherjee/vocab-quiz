# 중학영문법 클리어 2 Chapter 1 Unit 4 (현재완료의 쓰임) → content/grammar/clear2-c01u4.json
# 실전 20 = K2 + A4 + B3 + C3 + M4 + E4
import sys
from grammar_lib import q, comic, look, rule, Bank, save, FOX, PANDA, BEAR, FOX_Q, FOX_T, PANDA_T, BEAR_T

CONCEPTS = {
    "cont": "계속: 과거부터 지금까지 계속 (for / since)",
    "forsince": "for + 기간 (~동안) vs. since + 시작 시점 (~이래로)",
    "exp": "경험: ~한 적이 있다 (ever / never / once / before)",
    "comp": "완료: 막·이미 ~했다 / 아직 못 했다 (just / already / yet)",
    "result": "결과: 과거 일의 결과가 현재까지 이어짐 (lost / sold / moved)",
    "beengone": "have been to (가 본 적이 있다·경험) vs. have gone to (가 버렸다·결과)",
}

steps = [
    {
        "tag": "1단계 · 동아리 활동",
        "title": "계속 · for와 since",
        "html": comic("🎸 동아리방에서 핍과 모모가 이야기를 나눠요", [
            ("🎸", [
                (FOX, 'I <b class="v">have played</b> the guitar <b class="r">for</b> three years.', "l"),
                (PANDA, 'Wow! I <b class="v">have known</b> you <b class="r">since</b> 2023, and I didn\'t know that!', "r"),
            ]),
            ("📚", [
                (BEAR, "Momo, how long have you studied Spanish?", "l"),
                (PANDA, 'I <b class="v">have studied</b> Spanish <b class="r">since</b> last year.', "r"),
            ]),
        ]) + look(
            "for 뒤에는 three years, since 뒤에는 2023·last year가 왔어요. 둘의 차이는 무엇일까요?",
            "<b>for</b> 뒤에는 '3년' 같은 <b>기간(얼마 동안)</b>, <b>since</b> 뒤에는 '2023년·작년' 같은 <b>시작 시점(언제부터)</b>이 와요. "
            "둘 다 과거부터 현재까지 이어지는 <b>계속</b> 용법의 핵심 단서예요.",
            FOX_T,
        ) + rule(
            "<b>계속 용법</b> (계속 ~해 왔다): 과거에 시작된 상태나 동작이 현재까지 계속될 때 써요.<br>"
            "<b>for + 기간</b>: for two hours, for five years, for a long time<br>"
            "<b>since + 시작 시점</b>: since 2020, since last year, since elementary school"
        ),
        "qs": [
            q("He has lived in Busan ____ 2021.", ["for", "since"], 1, "2021은 시작 시점이므로 <b>since</b>를 써요."),
            q("We have known each other ____ a long time.", ["for", "since"], 0, "a long time(오랜 시간)은 기간이므로 <b>for</b>를 써요."),
        ],
    },
    {
        "tag": "2단계 · 점심시간 여행 토크",
        "title": "경험 · ever / never / once / before",
        "html": comic("🌮 학교 식당에서 여행과 음식 이야기를 해요", [
            ("🌮", [
                (PANDA, 'Have you <b class="r">ever</b> <b class="v">tried</b> Mexican food?', "l"),
                (FOX_T, 'No, I <b class="v">have</b> <b class="r">never</b> <b class="v">tried</b> it.', "r"),
            ]),
            ("✈️", [
                (BEAR, 'I <b class="v">have been</b> to Jeju-do <b class="r">before</b>. The food there was great!', "l"),
                (PANDA, 'Really? I <b class="v">have visited</b> Jeju-do <b class="r">once</b>, too.', "r"),
            ]),
        ]) + look(
            "ever, never, before, once가 들어간 문장은 모두 어떤 뜻일까요?",
            "모두 과거부터 지금까지 <b>'~한 적이 있다 / 없다'</b>라는 <b>경험</b>을 나타내요. "
            "의문문에는 <b>ever</b>, 부정에는 <b>never</b>를 have/has와 과거분사 사이에 써요.",
            PANDA_T,
        ) + rule(
            "<b>경험 용법</b> (~한 적이 있다): 과거부터 현재까지의 경험을 말해요.<br>"
            "함께 쓰는 표현: <b>ever</b>(지금까지), <b>never</b>(한 번도 ~않은), <b>once / twice</b>(한 번 / 두 번), <b>before</b>(전에)<br>"
            "예: Have you <b>ever</b> tried Mexican food? / He has <b>never</b> lost a game."
        ),
        "qs": [
            q("Have you ____ climbed Mt. Halla?", ["ever", "yet"], 0, "경험을 묻는 의문문에는 <b>ever</b>(지금까지)를 써요."),
            q("She has ____ seen a real dolphin before.", ["never", "since"], 0, "'한 번도 본 적이 없다'는 경험의 부정이므로 <b>never</b>가 알맞아요."),
        ],
    },
    {
        "tag": "3단계 · 시험 전날",
        "title": "완료 · just / already / yet",
        "html": comic("📝 시험 전날 핍과 모모가 숙제를 확인해요", [
            ("📖", [
                (PANDA, "Did you finish the science report?", "l"),
                (FOX, 'Yes! I <b class="v">have</b> <b class="r">already</b> <b class="v">finished</b> it.', "r"),
            ]),
            ("⏰", [
                (FOX_Q, 'What about the math homework? Have you done it <b class="r">yet</b>?', "l"),
                (PANDA_T, 'No, I <b class="v">haven\'t finished</b> it <b class="r">yet</b>.', "r"),
            ]),
            ("🔔", [
                (BEAR, 'Good job! The study room <b class="v">has</b> <b class="r">just</b> <b class="v">opened</b>.', "l"),
            ]),
        ]) + look(
            "already·just와 yet은 각각 어떤 문장, 어느 자리에 쓰였나요?",
            "<b>already(이미)</b>와 <b>just(방금)</b>는 긍정문에서 have/has 뒤에 쓰고, "
            "<b>yet(아직 / 벌써)</b>은 <b>부정문이나 의문문</b>의 문장 끝에 써요.",
            FOX_T,
        ) + rule(
            "<b>완료 용법</b> (막·이미 ~했다 / 아직 못 했다): 과거에 시작한 일이 현재 시점에 끝났는지 나타내요.<br>"
            "함께 쓰는 표현: <b>just</b>(방금), <b>already</b>(이미), <b>yet</b>(부정문: 아직 / 의문문: 벌써)<br>"
            "예: We have <b>just</b> arrived here. / I have not read the book <b>yet</b>."
        ),
        "qs": [
            q("I haven't packed my bag ____.", ["already", "yet"], 1, "부정문에서 '아직'을 뜻하는 부사는 문장 끝의 <b>yet</b>이에요."),
            q("The train has ____ left the station.", ["just", "since"], 0, "'방금 떠났다'는 완료 용법이므로 <b>just</b>가 알맞아요."),
        ],
    },
    {
        "tag": "4단계 · 사라진 지갑과 모모",
        "title": "결과 · have been to vs. have gone to",
        "html": comic("🗺️ 곰 아저씨 가게 앞에서 핍이 당황하고 있어요", [
            ("😱", [
                (FOX_Q, 'Oh no! I <b class="v">have lost</b> my wallet!', "l"),
                (BEAR, "So you don't have it right now? Let's look for it.", "r"),
            ]),
            ("✈️", [
                (FOX, "Where is Momo? Did she go home?", "l"),
                (BEAR, 'No, she <b class="r">has gone to</b> Busan. She isn\'t here now. (I <b class="v">have been to</b> Busan twice!)', "r"),
            ]),
        ]) + look(
            "has gone to Busan과 have been to Busan은 뜻이 어떻게 다를까요?",
            "<b>have/has gone to</b>는 '~에 가 버려서 지금 여기 없다'(<b>결과</b>)이고, "
            "<b>have/has been to</b>는 '~에 가 본 적이 있다'(<b>경험</b>)라는 뜻이에요. "
            "그래서 <b>I / You</b> 주어에는 보통 gone to를 쓰지 않아요.",
            BEAR_T,
        ) + rule(
            "<b>결과 용법</b> (~했다, 그 결과 현재 …하다): 과거 일의 결과가 현재 상태까지 이어져요.<br>"
            "예: I have lost my watch. (지금 시계가 없다) / My brother has sold his bike. (지금 자전거가 없다)<br>"
            "<b>비교 point</b> · <b>have been to</b> = ~에 가 본 적이 있다(경험) vs. <b>have gone to</b> = ~에 가 버렸다(결과, 지금 여기 없음)"
        ),
        "qs": [
            q("Where is Minho? — He ____ to the library.", ["has been", "has gone"], 1, "지금 여기 없고 도서관에 가 버린 상태(결과)이므로 <b>has gone</b>을 써요."),
            q("I ____ to London twice before.", ["have been", "have gone"], 0, "'두 번 가 본 적이 있다'는 경험이므로 <b>have been</b>을 써요."),
        ],
    },
]

USES = ["계속", "경험", "완료", "결과"]
final = [
    # K 개념 우선 확인 (2)
    q(
        "I have learned Chinese for two years. → 뜻: ____",
        ["2년 전에 중국어를 배웠다", "2년 동안 중국어를 배워 왔다"],
        1,
        "have + 과거분사와 <b>for two years</b>(기간)가 함께 쓰여 '2년 동안 계속 배워 왔다'(계속)를 뜻해요. → <b>2년 동안 중국어를 배워 왔다</b>",
        "1-4-K1 for two years",
        "cont",
    ),
    q(
        "She has lost her ring. → 뜻: ____",
        ["반지를 잃어버려서 지금 없다", "반지를 잃어버렸다가 찾았다"],
        0,
        "현재완료(has lost)의 결과 용법은 과거에 잃어버려 지금 반지가 없는 상태를 나타내요. → <b>반지를 잃어버려서 지금 없다</b>",
        "1-4-K2 has lost",
        "result",
    ),
    # A 현재완료의 쓰임 고르기 (4)
    q(
        "The little girl has just stopped crying. (현재완료의 쓰임: ____)",
        USES,
        2,
        "<b>just</b>(방금)와 함께 쓰여 방금 울음을 그쳤다는 뜻이므로 <b>완료</b> 용법이에요.",
        "1-4-A1 just stopped",
        "comp",
    ),
    q(
        "I have never been late for school. (현재완료의 쓰임: ____)",
        USES,
        1,
        "<b>never</b>(한 번도 ~하지 않은)와 함께 쓰여 지각한 적이 없다는 뜻이므로 <b>경험</b> 용법이에요.",
        "1-4-A2 never been",
        "exp",
    ),
    q(
        "We have been friends since elementary school. (현재완료의 쓰임: ____)",
        USES,
        0,
        "<b>since</b>(~ 이래로)와 함께 쓰여 지금까지 계속 친구라는 뜻이므로 <b>계속</b> 용법이에요.",
        "1-4-A3 since",
        "cont",
    ),
    q(
        "Mina has moved to another city. (현재완료의 쓰임: ____)",
        USES,
        3,
        "다른 도시로 이사해서 지금 이곳에 없다는 현재 상태를 나타내므로 <b>결과</b> 용법이에요.",
        "1-4-A4 has moved",
        "result",
    ),
    # B 괄호 안에서 고르기 (3)
    q(
        "She has taught math ____ five years.",
        ["for", "since"],
        0,
        "five years(5년)는 기간을 나타내는 말이므로 <b>for</b>를 써요.",
        "1-4-B1 for five years",
        "forsince",
    ),
    q(
        "He hasn't finished the work ____.",
        ["already", "yet"],
        1,
        "부정문에서 '아직'을 뜻할 때는 문장 끝에 <b>yet</b>을 써요.",
        "1-4-B2 yet",
        "comp",
    ),
    q(
        "Amy has ____ to Hawaii once.",
        ["been", "gone"],
        0,
        "<b>once</b>(한 번)와 함께 쓰여 가 본 적이 있다는 경험을 나타내므로 <b>been</b>을 써요.",
        "1-4-B3 been to",
        "beengone",
    ),
    # C 두 문장을 현재완료 한 문장으로 전환 (3)
    q(
        "두 문장을 현재완료 한 문장으로 바꾼 것은? — My dad went to New York. He is not here now.",
        [
            "My dad has gone to New York.",
            "My dad has been to New York.",
            "My dad have gone to New York.",
            "My dad has went to New York.",
        ],
        0,
        "뉴욕에 가 버려서 지금 여기 없는 결과 용법은 <b>has gone to</b>로 써요. → <b>My dad has gone to New York.</b>",
        "1-4-C1 has gone",
        "beengone",
    ),
    q(
        "두 문장을 현재완료 한 문장으로 바꾼 것은? — Jacob started to work for the company three years ago. He still works there.",
        [
            "Jacob has worked for the company since three years.",
            "Jacob has worked for the company for three years.",
            "Jacob have worked for the company for three years.",
            "Jacob worked for the company for three years ago.",
        ],
        1,
        "3년 전부터 지금까지 계속 일하고 있으므로 <b>has worked</b>와 기간 앞 <b>for</b>를 써요. → <b>Jacob has worked for the company for three years.</b>",
        "1-4-C2 has worked",
        "cont",
    ),
    q(
        "두 문장을 현재완료 한 문장으로 바꾼 것은? — I watched the movie two months ago. I watched the movie again yesterday.",
        [
            "I has watched the movie twice.",
            "I have watch the movie twice.",
            "I have watched the movie twice.",
            "I have watched the movie since twice.",
        ],
        2,
        "두 번 본 경험은 have + 과거분사(watched)와 <b>twice</b>로 나타내요. → <b>I have watched the movie twice.</b>",
        "1-4-C3 watched twice",
        "exp",
    ),
    # M 30초 완성 map (4)
    q(
        "(한 시간 동안 눈이 왔다.) It has snowed ____ an hour.",
        ["for", "since", "yet"],
        0,
        "an hour(한 시간)는 기간을 나타내므로 <b>for</b>를 써요.",
        "1-4-M1 for an hour",
        "forsince",
    ),
    q(
        "I have never seen a penguin. → 나는 펭귄을 ____.",
        ["계속 보고 있다", "본 적이 없다", "방금 보았다", "보러 가 버렸다"],
        1,
        "<b>have never + 과거분사</b>는 '~한 적이 없다'라는 경험의 부정이에요. → <b>본 적이 없다</b>",
        "1-4-M2 never seen",
        "exp",
    ),
    q(
        "(그는 이미 그 소식을 들었다.) ____",
        [
            "He has already heard the news.",
            "He have already heard the news.",
            "He has already hear the news.",
            "He has yet heard the news.",
        ],
        0,
        "주어 He에 <b>has</b>, 완료 부사 <b>already</b>, hear의 과거분사 <b>heard</b>를 써요. → <b>He has already heard the news.</b>",
        "1-4-M3 already heard",
        "comp",
    ),
    q(
        "(그녀는 런던에 가 본 적이 있다.) She ____ to London.",
        ["has been", "has gone", "have been", "have gone"],
        0,
        "'~에 가 본 적이 있다'(경험)는 <b>have/has been to</b>이고 주어가 She이므로 <b>has been</b>이 맞아요.",
        "1-4-M4 has been",
        "beengone",
    ),
    # E 책 설명 예문 보충 (4)
    q(
        "(나는 2010년부터 스페인어를 공부해 왔다.) I have studied Spanish ____ 2010.",
        ["for", "since", "just"],
        1,
        "2010은 시작 시점이므로 <b>since</b>를 써요.",
        "1-4-E1 since 2010",
        "forsince",
    ),
    q(
        "(너는 지금까지 멕시코 음식을 먹어 본 적이 있니?) Have you ____ tried Mexican food?",
        ["ever", "since", "for"],
        0,
        "경험을 묻는 의문문에서 '지금까지'는 <b>ever</b>를 써요.",
        "1-4-E2 ever tried",
        "exp",
    ),
    q(
        "(나는 아직 그 책을 읽지 않았다.) ____",
        [
            "I have not read the book yet.",
            "I have not read the book already.",
            "I have read not the book yet.",
            "I has not read the book yet.",
        ],
        0,
        "현재완료 부정문은 <b>have not + 과거분사</b>이고 '아직'은 문장 끝에 <b>yet</b>을 써요. → <b>I have not read the book yet.</b>",
        "1-4-E3 not read yet",
        "comp",
    ),
    q(
        "My brother has sold his bike. → 이 문장이 나타내는 현재 상태는?",
        [
            "지금 자전거를 가지고 있지 않다",
            "지금까지 계속 자전거를 팔고 있다",
            "전에 자전거를 판 적이 있다",
            "방금 새 자전거를 샀다",
        ],
        0,
        "결과 용법(has sold)은 과거에 자전거를 팔아서 <b>지금 자전거가 없는 상태</b>를 나타내요. → <b>지금 자전거를 가지고 있지 않다</b>",
        "1-4-E4 has sold",
        "result",
    ),
]

B = Bank("1-4")
b = B.add
# cont (7)
b("cont", "We have lived in this town since 2019. (현재완료의 쓰임: ____)", ["계속", "경험", "완료"], 0, "<b>since 2019</b>와 함께 쓰여 2019년부터 지금까지 계속 살고 있다는 <b>계속</b> 용법이에요.")
b("cont", "Jisu has played the violin for six years. → 뜻: ____", ["6년 전에 바이올린을 연주했다", "6년 동안 바이올린을 연주해 왔다"], 1, "현재완료와 <b>for six years</b>가 만나 과거부터 현재까지 이어지는 계속을 뜻해요. → <b>6년 동안 바이올린을 연주해 왔다</b>")
b("cont", "Tom has been sick since Monday. (현재완료의 쓰임: ____)", ["완료", "계속", "결과"], 1, "<b>since Monday</b>(월요일 이래로)와 함께 쓰여 지금까지 계속 아프다는 <b>계속</b> 용법이에요.")
b("cont", "(그들은 2년 동안 같은 동아리에서 활동해 왔다.) They ____ in the same club for two years.", ["have been", "has been", "have be"], 0, "복수 주어 They에는 <b>have</b>를 쓰고 be동사의 과거분사는 <b>been</b>이에요. → <b>have been</b>")
b("cont", "(그는 작년 이후로 그 팀을 응원해 왔다.) He ____ for the team since last year.", ["have cheered", "has cheered", "has cheer"], 1, "3인칭 단수 주어 He에 <b>has + 과거분사(cheered)</b>를 써요. → <b>has cheered</b>")
b("cont", "My aunt has kept a dog for ten years. (현재완료의 쓰임: ____)", ["경험", "결과", "계속"], 2, "<b>for ten years</b>(10년 동안)와 함께 쓰여 10년째 계속 키워 왔다는 <b>계속</b> 용법이에요.")
b("cont", "(나는 초등학교 때부터 수영을 배워 왔다.) I ____ swimming since elementary school.", ["have learned", "has learned", "have learn"], 0, "주어 I에는 <b>have + 과거분사(learned)</b>를 써요. → <b>have learned</b>")
# forsince (8)
b("forsince", "I have studied English ____ four years.", ["for", "since"], 0, "four years(4년)는 기간이므로 <b>for</b>를 써요.")
b("forsince", "She has lived in Daejeon ____ 2018.", ["for", "since"], 1, "2018은 시작 시점이므로 <b>since</b>를 써요.")
b("forsince", "We have waited for the bus ____ thirty minutes.", ["for", "since"], 0, "thirty minutes(30분)는 기간이므로 <b>for</b>를 써요.")
b("forsince", "He has worked at this cafe ____ last month.", ["for", "since"], 1, "last month(지난달)는 시작 시점이므로 <b>since</b>를 써요.")
b("forsince", "It has rained ____ yesterday morning.", ["for", "since"], 1, "yesterday morning(어제 아침)은 시작 시점이므로 <b>since</b>를 써요.")
b("forsince", "They have been best friends ____ ten years.", ["for", "since"], 0, "ten years(10년)는 기간이므로 <b>for</b>를 써요.")
b("forsince", "Mina has had a cold ____ three days.", ["for", "since"], 0, "three days(3일)는 기간이므로 <b>for</b>를 써요.")
b("forsince", "My uncle has taught science ____ March.", ["for", "since"], 1, "March(3월)는 시작 시점이므로 <b>since</b>를 써요.")
# exp (8)
b("exp", "Have you ____ ridden a horse?", ["ever", "yet", "for"], 0, "경험을 묻는 의문문에서 '지금까지'는 <b>ever</b>를 써요.")
b("exp", "I have ____ eaten Thai food before.", ["never", "yet", "for"], 0, "경험의 부정('한 번도 ~해 본 적이 없다')에는 <b>never</b>를 써요.")
b("exp", "She has met the famous singer twice. (현재완료의 쓰임: ____)", ["계속", "경험", "완료"], 1, "<b>twice</b>(두 번)가 쓰여 만난 적이 있다는 뜻이므로 <b>경험</b> 용법이에요.")
b("exp", "We have seen this musical ____.", ["ever", "before", "for"], 1, "'전에 본 적이 있다'는 경험 표현으로 문장 끝에 <b>before</b>를 써요.")
b("exp", "He has never baked a cake. → 뜻: ____", ["그는 케이크를 구운 적이 없다", "그는 방금 케이크를 구웠다"], 0, "<b>have/has never + 과거분사</b>는 '~한 적이 없다'라는 경험의 부정이에요. → <b>그는 케이크를 구운 적이 없다</b>")
b("exp", "(너는 그 박물관을 방문해 본 적이 있니?) ____ you ever visited the museum?", ["Do", "Have", "Are"], 1, "경험을 묻는 현재완료 의문문은 <b>Have + 주어 + ever + 과거분사</b>로 써요. → <b>Have</b>")
b("exp", "Sora has won the gold medal once. (현재완료의 쓰임: ____)", ["경험", "계속", "결과"], 0, "<b>once</b>(한 번)와 함께 쓰여 금메달을 딴 적이 있다는 <b>경험</b> 용법이에요.")
b("exp", "(나는 전에 그 노래를 들어 본 적이 있다.) I ____ heard that song before.", ["has", "have", "am"], 1, "주어가 I이므로 현재완료 경험 표현은 <b>have</b> + 과거분사(heard)로 써요. → <b>have</b>")
# comp (7)
b("comp", "The movie has ____ started.", ["just", "yet", "for"], 0, "긍정문에서 '방금 시작했다'는 완료를 나타낼 때 have/has 뒤에 <b>just</b>를 써요.")
b("comp", "I haven't cleaned my room ____.", ["already", "yet", "just"], 1, "부정문에서 '아직'을 뜻할 때는 문장 끝에 <b>yet</b>을 써요.")
b("comp", "She has ____ finished her lunch.", ["yet", "already", "for"], 1, "긍정문에서 '이미 끝냈다'는 완료를 나타낼 때 <b>already</b>를 써요.")
b("comp", "Have you called your mom ____?", ["just", "yet", "for"], 1, "의문문 문장 끝에서 '벌써 ~했니?'를 물을 때는 <b>yet</b>을 써요.")
b("comp", "They have just arrived at the airport. (현재완료의 쓰임: ____)", ["계속", "경험", "완료"], 2, "<b>just</b>(방금)와 함께 쓰여 방금 공항에 도착했다는 <b>완료</b> 용법이에요.")
b("comp", "Minjun hasn't written the email ____.", ["already", "yet", "ever"], 1, "부정문 문장 끝에서 '아직'을 뜻하는 부사는 <b>yet</b>이에요.")
b("comp", "(우리는 이미 숙제를 끝냈다.) We ____ already finished our homework.", ["have", "has", "are"], 0, "복수 주어 We와 완료 용법은 <b>have</b> + already + 과거분사로 써요. → <b>have</b>")
# result (7)
b("result", "He has broken his smartphone. → 뜻: ____", ["스마트폰이 고장 나서 지금 쓸 수 없다", "스마트폰을 고쳐서 지금 잘 쓴다"], 0, "현재완료 결과 용법(has broken)은 과거에 고장 난 상태가 지금도 이어진다는 뜻이에요. → <b>스마트폰이 고장 나서 지금 쓸 수 없다</b>")
b("result", "She has lost her umbrella. (현재완료의 쓰임: ____)", ["경험", "계속", "결과"], 2, "우산을 잃어버려서 지금 없다는 현재 상태를 나타내므로 <b>결과</b> 용법이에요.")
b("result", "My sister has left for Canada. → 이 문장이 나타내는 현재 상태는?", ["지금 여기에 없다", "캐나다에서 방금 돌아왔다"], 0, "캐나다로 떠나 버려서(결과) <b>지금 여기에 없다</b>는 현재 상태를 나타내요.")
b("result", "Junho has bought a new camera. → 뜻: ____", ["새 카메라를 사서 지금 가지고 있다", "새 카메라를 팔아서 지금 없다"], 0, "결과 용법(has bought)은 카메라를 사서 <b>지금 가지고 있다</b>는 뜻이에요.")
b("result", "They have sold their old car. (현재완료의 쓰임: ____)", ["완료", "결과", "계속"], 1, "오래된 차를 팔아서 지금 그 차가 없다는 현재 상태를 나타내므로 <b>결과</b> 용법이에요.")
b("result", "(민수는 열쇠를 잃어버렸다.) Minsu ____ his key.", ["has lost", "have lost", "has lose"], 0, "3인칭 단수 Minsu에 <b>has</b>, lose의 과거분사 <b>lost</b>를 써요. → <b>has lost</b>")
b("result", "Our teacher has moved to a new house. (현재완료의 쓰임: ____)", ["경험", "결과", "계속"], 1, "새집으로 이사해서 지금 거기 살고 있다는 현재 상태를 나타내므로 <b>결과</b> 용법이에요.")
# beengone (7)
b("beengone", "Have you ever ____ to Australia?", ["been", "gone"], 0, "'가 본 적이 있니?'라고 경험을 물을 때는 <b>been</b> to를 써요.")
b("beengone", "Where is Kevin? — He has ____ to the gym.", ["been", "gone"], 1, "지금 여기 없고 체육관에 가 버린 상태(결과)이므로 <b>gone</b>을 써요.")
b("beengone", "I have ____ to Tokyo three times.", ["been", "gone"], 0, "세 번 가 본 적이 있다는 경험이고 주어가 I이므로 <b>been</b>을 써요.")
b("beengone", "My parents have ____ to Europe. They will be back next week.", ["been", "gone"], 1, "다음 주에 돌아올 예정이라 지금 여기 없는 상태(결과)이므로 <b>gone</b>을 써요.")
b("beengone", "Yuna has gone to the bookstore. → 뜻: ____", ["유나는 서점에 가 본 적이 있다", "유나는 서점에 가 버렸다 (지금 여기 없다)"], 1, "<b>has gone to</b>는 '~에 가 버려서 지금 여기 없다'(결과)라는 뜻이에요. → <b>유나는 서점에 가 버렸다 (지금 여기 없다)</b>")
b("beengone", "David has been to Gyeongju before. → 뜻: ____", ["데이비드는 전에 경주에 가 본 적이 있다", "데이비드는 경주에 가 버려서 지금 여기 없다"], 0, "<b>has been to</b>는 '~에 가 본 적이 있다'(경험)라는 뜻이에요. → <b>데이비드는 전에 경주에 가 본 적이 있다</b>")
b("beengone", "Lisa is not in the classroom. She has ____ to the nurse's office.", ["been", "gone"], 1, "교실에 없고 보건실에 가 버린 상태(결과)이므로 <b>gone</b>을 써요.")

finalIntro = (
    "이제 책 문제를 섞어서 풀어요. 문장 속 단서 부사(<b>for/since · ever/never/once · just/already/yet</b>)와 "
    "<b>have been to vs. have gone to</b>의 차이를 먼저 확인해 보세요. 답을 고르면 바로 해설이 나와요."
)
summary = (
    "⭐ <b>정리</b> · 계속(for+기간 / since+시점) · 경험(ever / never / once / before) · "
    "완료(just / already / 부정·의문 yet) · 결과(과거 일의 결과가 현재까지: lost / sold / moved) · "
    "have been to(가 본 적 있다·경험) vs. have gone to(가 버렸다·결과)"
)

save(
    sys.argv[1],
    "1-4",
    "중학영문법 클리어 2 · Chapter 1 Unit 4",
    "중학영문법클리어2.pdf (Google Drive) Chapter 1 Unit 4: 현재완료의 쓰임",
    CONCEPTS,
    finalIntro,
    steps,
    final,
    B.items,
    summary,
)
