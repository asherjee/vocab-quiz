# 영어 단어 시험

가족이 집에서 영어 단어를 연습하는 작은 사이트입니다. 시험을 내면 크레딧이 **바로** 계산되어 결과 화면과 아이 홈에 반영되고, 보호자는 관리 페이지에서 보너스·차감·사용과 날마다의 생활 크레딧을 기록합니다.

## 주소

- 처음 화면: https://vocab.asherjee.workers.dev/
- Joy: https://vocab.asherjee.workers.dev/joy/ · Ian: https://vocab.asherjee.workers.dev/ian/
- 크레딧: https://vocab.asherjee.workers.dev/credits.html
- 보호자 관리: https://vocab-admin.asherjee.workers.dev/admin (이메일 코드 로그인, 허용된 보호자만) — 탭: 단어시험 · 생활 크레딧 · 일별 기록
- 예전 주소(https://asherjee.github.io/vocab-quiz/…)는 같은 경로의 새 주소로 넘어갑니다. 저장소 루트의 HTML 은 그 안내 페이지예요.

## 구조

| 부분 | 위치 | 하는 일 |
|---|---|---|
| 사이트 | `web/` 템플릿 → `python3 build.py` → `dist/` (git 제외) → Worker `vocab` 가 정적 파일로 서빙 | 시험·연습·외우기 화면. 결과를 같은 주소의 API 로 보내고 받은 크레딧을 보여 줌 |
| 크레딧 규칙 | `engine/credit.js` | 규칙 하나를 Worker 와 브라우저가 같이 씀 |
| API + 장부 | `worker/` (Cloudflare Worker `vocab` + 관리용 `vocab-admin`, D1 `vocab-ledger`) | 제출 검증·크레딧 기록·상태 조회·관리 페이지. 배포는 `worker/DEPLOY.md` |
| 생활 크레딧 항목 | `content/rounds.json` 의 `life` | 항목 추가·점수 변경은 여기서 고치고 두 Worker 다시 배포 |
| 원본 | `content/rounds.json`, `content/words/`, `content/icons/` | 아이·회차·단어·아이콘 |

공개 사이트는 잔액·오늘 획득·회차별 가능 여부만 받습니다. 점수·오답 이력은 관리 페이지에서만 봅니다.

## 새 회차 추가

회차 폴더에 `words.json`과 `icons/`가 있어야 합니다.

```bash
python3 build.py add --from ~/vocab/day36 --slug day36 --kid Joy \
  --heading "DAY 36 Title" --short-label "DAY 36" --topic "Title"
```

`--released YYYY-MM-DD`를 주면 그날부터 보입니다(기본: 오늘). 그다음 `cd worker && npm run deploy && npm run deploy:admin` 으로 사이트와 API 를 함께 올립니다(빌드 포함). `main` 에 push 하면 예전 주소 안내 페이지도 맞춰집니다.

이미 있는 회차만 다시 만들 때는 `python3 build.py`.

발음 파일: 새 회차를 넣은 뒤 배포 전에 맥의 Kokoro(Heart 목소리, 전용 환경 ~/.local/share/vocab-kokoro-tts)로 새 단어의 발음을 만듭니다(이미 있는 단어는 건너뜀, 한 단어 0.1초쯤). 파일이 없는 단어는 기기 목소리로 읽습니다.

```bash
~/.local/share/vocab-kokoro-tts/venv/bin/python tools/make_audio.py
```

`--only word1,word2` 로 특정 단어만 다시 만들 수 있어요.

## 조이 Word Wise 4 (2026-12-26)

`python3 tools/wordwise4.py` 가 `tools/wordwise4.json`(책 사진 추출)과 `tools/wordwise4_extra.json`(그림·어원 풀이)으로 `ww4-dayNN` 단어·아이콘·회차를 만든다. DAY 1 = 2026-12-28, 매주 월·수 17:00, 5일마다 숙어·연어. DAY 18(104쪽)·DAY 23(134쪽)은 사진이 빠져 등록하지 않았다: 사진을 받으면 json 에 넣고 `SKIP` 에서 뺀다. `call ~ names` 처럼 ~ 가 있는 표현은 ~ 없이 써도 정답이고, 발음도 ~ 를 빼고 만든다.

## 원더스 단어 (사용자 결정 2026-12-16)

이안이 원더스 단어는 어디에 나오든(새 시험·연습·오늘의 복습·도전 복습) **예문 빈칸에 단어 고르기(보기 4개) 70% + 한글 뜻 고르기(보기 4개) 30%** 로 낸다. 쓰기·듣고 쓰기는 없음.

- 새 원더스 회차의 slug 는 `wonders` 로 시작한다(`wonders2` …). `build.py add` 가 `"format": "wonders"` 를 자동으로 넣고, 빠져 있으면 빌드가 멈춘다.
- 모든 단어에 예문(`example: {en, ko, answer}`)과 품사(`part-of-speech`)가 필요하다.
- 출제 코드: `web/app.js` 의 `wondersFormat`·`assignByRound`. 다른 회차 단어와 섞이면 원더스 단어에만 적용된다.

## 문법 회차 (2026-12-17)

`content/rounds.json` 에 `"kind": "grammar"` 로 넣고 내용은 `content/grammar/<slug>.json`(steps: 설명+확인 문제, final: 실전 문제, 각 실전 문제 `id`)에 둔다. 페이지는 `web/grammar.html` → `quizzes/<slug>.html`.

- 설명 단계 확인 문제는 점수에 안 들어가고, 실전 문제를 처음 다 풀면 신규 시험으로 제출(80%, 5/7/8, 하루 한도·다음 날 두 번째 기회 같음). 틀린 문제는 실전 문제 `id` 로 기록된다.
- 오늘의 복습·도전 복습·관리 페이지 복습 지정에는 나오지 않는다(`vocabRounds`).
- 첫 회차: Joy 가정법(grammar-if, 중학영문법 클리어 LEVEL 2 Ch.12, 12/18 공개).

### 문법 구역 (2026-12-20, Ian Galaxy Grammar 2부터)

- 아이 화면에 ✏️ 문법 탭(문법 회차가 있는 아이만). 단어와 **따로 하루 2번**(새 문법 + 오늘의 문법 복습) 크레딧(`RULES.grammarCap`, 기록에 `track: "grammar"`). 주간 5일 보너스는 단어 복습만 센다.
- 순서: Galaxy Grammar 2 Unit 16 → 15 → 14 … (학원에서 최근 배운 것부터). 목·일요일에 한 단원씩.
- 단원 JSON: `steps`(만화 장면 → 🔍 찾아봐 → 🔑 비밀 규칙 → 확인 문제), `final`(**책 연습문제**, 각 `id`·개념 `c`), `bank`(**복습용 새 예문**, 책 예문 수준, `id`·`c`), `concepts`, `finalIntro`. 생성 스크립트 예: `tools/grammar_galaxy2_u16.py`.
- 만화 캐릭터: 핍(토끼)·모모(고양이)·곰 아저씨(흰 곰), 표정 happy/surprised/thinking → `content/grammar/chars/<이름>-<표정>.webp` (happy 는 사용자 제공 그림, 놀람·고민은 agy CLI(Gemini) 생성, 배경 제거 후 256px).
- 오늘의 문법 복습(`grammarReviewPart`, 라벨 "오늘의 문법 복습", kind `grammar_review`, **80%** 4/5/6): 어제까지 본 단원에서 하루 15문제(복습 단원 3개 이상이면 20문제, `grammarReviewSizeBig`) = 책 문제(final) 30%(5) + 새 예문(bank) 70%(10) (`RULES.grammarBookShare`, 2026-12-20). 최근 14일 틀린 개념 먼저(개념당 2, 절반까지) → 최근 단원 → 예전 단원 5문제. 페이지 `<kid>/grammar-review.html`(같은 `web/grammar.html` 템플릿, `review: true`). 서버가 그날 문제 id·수를 검증(`GBANK`).
- PDF 에서 단원 내용 뽑기는 Codex CLI 에 맡기고(`codex_slot` 락) 결과를 확인해서 쓴다.
- Joy 중학영문법 클리어 2 (2026-12-21): 같은 형식, **중학교 수준**. 챕터 11 → 1 (챕터 안은 Unit 1 부터), 목·일 공개(11-1 은 12/21). slug `clear2-cCCuU`, 스크립트 `tools/grammar_clear2_cCCuU.py`, 문제 id `"<챕터>-<유닛>-<섹션><번호> ..."`(K 개념 우선 확인, M 30초 완성 map, E 책 설명 예문). 추출 Codex(gpt-6.2-sol low), 단원 생성·보기 검사 agy(gemini-4-neon-high), Claude 검토. 스캔본에 연습문제 쪽이 없는 9-2, 3-3 은 실전 문제를 책 설명 예문으로 만들었다.
- Joy 는 2027-01-03 공개분부터 **소단원 2개를 30문제 시험 하나로** 합친다(사용자 결정 2027-01-01, 소단원당 책 문제 15개를 번갈아, 통과 24/30). `python3 tools/grammar_pairs.py` 가 단원 JSON 으로 합친 JSON(`clear2-cAAuB-cCCuD.json`)과 rounds.json 회차를 다시 만든다. 목·일, 마지막은 2/14 의 1-4(짝이 없어 혼자 20문제).

## 크레딧 규칙

- 처음 보는 시험: 1차 점수 80%(내림) 이상이면 5 크레딧, 만점 +3, 하나만 틀리면 +2.
- 새 시험 두 번째 기회(`retakeInfo`, 2026-12-10 이후 처음 본 회차부터): 처음 본 **다음 날 하루만** 한 번 더 볼 수 있고 1차 점수와 상관없이 그 구역의 복습과 똑같이 4/5/6 을 준다(단어 90%, 문법 80% 기준, kind "retake", 사용자 결정 2026-12-25. 그 전 기록은 1차와의 차액). 같은 날 다시 보면 반복(0). 다음 날에 새 회차가 이미 공개돼 있으면 기회 없이 바로 복습으로 간다. 기회 날에는 그 회차를 오늘의 복습·도전 복습에서 빼고 그 앞 회차로 복습한다(사용자 결정 2026-12-11). 1차 만점이면 없음. 하루 한도 1칸을 쓴다.
- 보상표 `REWARDS`(engine/credit.js): 새 시험 5/7/8(80%), 오늘의 복습 4/5/6(90%), 도전 복습 4/5/6(80%). (통과/하나 틀림/만점)
- 도전 복습(복습 B): 25문제(`challengeSize`, 2026-12-27). 최근 14일(오늘 제외) 틀린 단어를 많이 틀린 순으로 먼저, 나머지는 오늘의 복습에 없는 예전 회차를 날마다 돌아가며. 7개(`challengePick`)는 📝 예문 빈칸에 알맞은 단어 고르기(뜻 없음, 보기 4개, 💡 힌트 버튼을 누르면 문장 해석, 감점 없음), 나머지 18개는 6개씩 📝 예문 빈칸 쓰기(단어 파일의 `example`)·🔊 듣고 쓰기·한→영 쓰기. 고르기 보기는 같은 회차에서 뽑되 `content/also.json`(그 문장에 넣어도 말이 되는 단어, 회차마다 agy 로 만들고 확인)에 있는 단어는 뺀다. 이 파일에 없는 회차·단어는 고르기로 나오지 않는다. 하루 2개 한도와 따로 하루 1번, 주간 복습 일수에는 안 셈.
- 오늘의 복습: 90%(내림) 이상이면 같은 보상. 매일 한 회차 전부(Joy 30문제, Ian 25문제)이고, 요일별 계획(`content/rounds.json` kids[].review.plan, 일~토)으로 정합니다.
  - `latest` 어제까지 공개된 최신 회차, `previous` 그 앞 회차, `old` 그보다 예전 회차 중 가장 오래전에 복습한 것.
  - Joy(학원 월·수): 월~목 최신, 금 직전, 토·일 예전. Ian: 월·목 예전, 나머지 최신. Ian 새 Unit 은 매주 월요일 17:00(Unit 17~25 예약, Unit 25 = 2027-02-08).
  - 새 회차는 학원 시험 날 17:00 공개(kids[].release_time, 회차별 release_time 으로 덮어쓰기). 그날 복습에는 넣지 않습니다. 관리 페이지에서 그날 복습 회차를 직접 정하거나 회차별로 나눌 수 있어요.
- 이미 본 시험은 연습(크레딧 없음). 같은 회차는 하루 첫 제출만 셉니다. 하루 크레딧 시험은 두 개까지.
- 사용: 게임·유투브·용돈 중 선택(spend_kind). 5 크레딧 = 500원 또는 10분. 게임과 유투브는 따로 각각 하루 30분까지(사용자 결정 2026-12-11), 잔액 밑으로 못 씀.
- 용돈(현금) 사용: 70% 현금 / 30% 저금통 + 저금액의 50% 아빠 보탬(RULES.saveRate/saveMatch). 목표 3만원(saveGoal), 관리 페이지 "통장에 저금함"(save_reset)으로 비움. 용돈 기록을 취소하면 저금도 빠짐.
- 누적 획득 300마다 보석 상자(시험 크레딧 + 생활 항목 중 `box: true` 인 학원 시험 통과 5/1개 틀림 8/만점 10)(Joy: 다이소/올리브영 5천원권, Ian: 포켓몬 카드 3팩, `content/rounds.json` 의 `boxes`).
- 이름 TEST 는 기록하지 않습니다.

## 아이콘

아이콘은 외우기 페이지에만 넣고 시험(공식·연습·복습) 화면에는 넣지 않습니다. 아이콘은 [Twemoji](https://github.com/jdecked/twemoji) (CC-BY 4.0).

## 테스트와 로컬 확인

```bash
node --test engine/*.test.mjs                 # 크레딧 규칙
python3 -m unittest discover -s tests        # 사이트 생성물
cd worker && npm install && npm test         # API·관리 (로컬 workerd + D1)
```

로컬에서 직접 보기:

```bash
cd worker && npx wrangler d1 migrations apply vocab-ledger-dev --env dev --local
npm run gen && npx wrangler dev --env dev --port 8787   # 사이트 http://localhost:8787/joy/ · 관리 http://localhost:8787/admin (로그인 없이)
```

로컬(localhost)에서는 결과 메일을 보내지 않습니다.

인쇄물(카드·시험지·답안지)은 `tools/make_printables.py`, 오프라인 단일 파일 퀴즈는 `tools/make_quiz.py`.

## 시험 결과 메일 (꺼 둠, 사용자 결정 2026-12-27)

`content/rounds.json` 의 `"exam_mail": false` 로 시험마다 오던 메일을 보내지 않는다(밀린 메일도 지움). 다시 켜려면 `true` 로 바꾸고 배포한다. 시험 기록은 서버(D1)에 남고 관리 페이지에서 본다. 아래 주간 요약 메일은 계속 보낸다.

## 요약 메일 (주 1회, 사용자 결정 2026-12-27)

매주 **월요일 07:00 KST** 에 지난주(월~일)의 아이별 크레딧·본 시험·통과 못 한 시험·복습 통과 일수·5일 보너스·자주 틀린 단어·승인 안 한 생활 체크를 보냅니다(`buildWeekly`, vocab Worker 의 cron `0 22 * * SUN`). 생활 체크를 승인할 때 가던 메일은 없앴습니다.
발송은 부모 구글 계정의 Apps Script 웹앱(`tools/mail_relay.gs`)이 맡고, 받는 사람도 그 스크립트에만 적습니다.
Worker 쪽 설정은 secret 두 개(`MAIL_HOOK_URL`, `MAIL_HOOK_SECRET`)이며 vocab·vocab-admin 양쪽에 넣습니다.
관리 페이지 "일별 기록" 탭에서 오늘·지난주 요약의 미리보기와 즉시 발송도 할 수 있습니다.
