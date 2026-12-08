# 영어 단어 시험

가족이 집에서 영어 단어를 연습하는 작은 사이트입니다. 시험이 끝나면 결과가 보호자 메일로 도착하고, 크레딧이 쌓입니다.

## 주소

- 처음 화면: https://asherjee.github.io/vocab-quiz/
- Joy: https://asherjee.github.io/vocab-quiz/joy/
- Ian: https://asherjee.github.io/vocab-quiz/ian/
- 크레딧: https://asherjee.github.io/vocab-quiz/credits.html

## 새 회차 추가

1. 회차 폴더에 `words.json`과 `icons/`가 있어야 합니다.
2. 사이트 폴더에서 아래처럼 실행합니다. `--kid`로 누구의 시험인지 정합니다.

```bash
python3 build.py --from /workspace/vocab/day35 --slug day35 \
  --heading "DAY 35 Title" --short-label "DAY 35" --topic "Title" \
  --kid Joy
```

Ian의 회차는 `--kid Ian`을 씁니다.

3. 이미 등록된 회차만 다시 만들 때는:

```bash
python3 build.py
```

4. 바뀐 파일을 `main` 브랜치에 올리면 GitHub Pages가 갱신됩니다.

## 연습하기와 시험보기

아이별 회차 화면에서 **연습하기** 또는 **시험보기**를 바로 고를 수 있습니다. 연습은 시험과 같은 회차의 단어를 쓰고 채점하지만, 결과를 전송하거나 크레딧에 반영하지 않습니다. 두 모드 모두 시작할 때마다 문항 순서를 섞고, 선택형 문항이 있으면 보기 순서도 섞습니다. 틀린 단어만 다시 풀 수 있습니다.

## 외우기

각 회차마다 아이 페이지에서 **✨ 외우기**로 플래시카드를 볼 수 있어요. 앞면은 아이콘과 한글, 뒷면은 영어이고 소리 듣기도 됩니다. 주소는 `<아이>/<회차>/study.html` 입니다 (예: `ian/unit15/study.html`). 외우기 페이지는 크레딧을 주지 않고 결과 메일도 보내지 않아요.

## 크레딧 장부

공개 사이트는 성적·오답·크레딧 장부를 제공하지 않습니다. 보호자만 접근하는 장부를 사이트 폴더 밖에 보관하고 `ledger.py`로 관리합니다. 기본 장부는 `~/.vocab-quiz-private/ledger.json`입니다. 기존 기록을 먼저 비공개로 보존한 뒤 전환하세요. 기존 집계에서 `--push`를 제거하고 이전 복사본이 공개 장부를 다시 올리지 않게 중지하세요.

```bash
python3 ledger.py record --round "DAY 33" --name Joy \
  --first-score 22 --total 30 --attempts 2 \
  --date "2000-01-02 09:00" --session-id "<session_id>" --message-id "<email-id>"

python3 ledger.py record ... --wrong-words "example, sample"   # 1차에서 틀린 단어(메일의 wrong_words_first)
python3 ledger.py plan --name Joy [--date 2026-12-08]       # 오늘의 복습 단어 확인
python3 ledger.py spend --name Joy --game-min 20
python3 ledger.py spend --name Ian --won 1000
python3 ledger.py adjust --name Joy --credits 5 --note "수동 조정"
python3 ledger.py show
python3 ledger.py show --name Joy
python3 ledger.py selftest
```

이름 TEST는 무시합니다.

크레딧 화면에는 보석 아이콘이 있고, 누적 획득(earn+bonus, 사용분은 빼지 않음)이 300단위(300, 600, …)를 넘을 때마다 보석 상자가 열려요. 상자 선물은 크레딧을 쓰지 않으며, 조이는 다이소 또는 올리브영 5천원권, 이안은 포켓몬 카드 확장팩 3팩입니다(설정은 `rounds.json`의 `boxes`). `ledger.py record`의 RESULT에 `lifetime_earned`, `milestone_reached`, `milestones_reached`, `milestone_reward`가 들어갑니다. 전달 후 `python3 ledger.py box-given --name Ian --milestone 300`으로 기록합니다.


## 복습 규칙

공개 사이트에서는 기록 기반 복습과 크레딧 조회가 중지되어 있습니다. 비공개 장부에서 기존 계산 규칙은 유지됩니다.

- "오늘의 복습"(`/joy/review.html`, `/ian/review.html`)은 이전에 본 시험이 있을 때 열립니다. `studied`로 표시한 회차는 표시한 당일부터 복습에 들어갑니다. 중심 회차는 그날 이전 기록(그리고 당일 `studied` 표시) 기준, 마지막 시도가 가장 오래된 시험(같으면 마지막 1차 점수가 낮은 것, 그다음 오래된 시험)이고, 그 회차 단어에 다른 회차 단어가 섞입니다(약 20문제, 회차가 하나면 그 회차 전부). 90% 기준(내림, 예: 25문제면 22개 이상)이면 5 크레딧, 만점이면 +3, 하나만 틀리면 +2 보너스입니다.
- 처음 보는 시험은 80% 기준(내림, 예: 22문제면 17개 이상)이면 5 크레딧, 만점이면 +3, 하나만 틀리면 +2 보너스입니다. 이미 본 다른 회차를 다시 보면 연습입니다. 하루 보상은 두 개까지입니다.
- 오늘의 복습 단어는 하루 동안 고정입니다(그날 이전 기록만 사용). 화면(`credit_js.py`)과 `ledger.py`는 같은 알고리즘이며 `test_ledger.py`가 node로 비교합니다.

## 아이콘

**아이콘은 암기 단어장(카드·외우기 페이지)에만 넣어요. 시험지(PDF·답안지)와 HTML 시험·복습·재시험 화면에는 이미지나 아이콘을 넣지 않아요** (`build.py` `render_quiz`가 퀴즈 데이터에서 `icon`을 제거하고, `make_printables.py`의 `make_test`와 `make_quiz.py`도 아이콘을 쓰지 않아요).

아이콘은 [Twemoji](https://github.com/jdecked/twemoji) (CC-BY 4.0)를 사용합니다.

## 바로 기록 (Google Apps Script)

제출 결과는 메일(Web3Forms) 백업과 함께, 배포된 Apps Script 웹 앱으로 스프레드시트 `단어시험 결과 기록`에 바로 저장할 수 있습니다. 배포 방법은 `apps_script/DEPLOY.md`를 보세요. `rounds.json`의 `apps_script_url`이 비어 있으면 사이트는 웹 앱을 호출하지 않습니다.

허용 회차와 단어 목록은 빌드할 때 `results-config.json`으로 사이트에 올라갑니다. Apps Script가 이 파일을 읽기 때문에, 한 번 배포한 뒤에는 새 회차를 올려도 스크립트를 다시 배포할 필요가 없습니다.
