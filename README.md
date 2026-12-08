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

## 크레딧 장부

결과는 메일로 온 뒤, 보호자가 `ledger.py`로 기록하고 사용합니다.

```bash
python3 ledger.py record --round "DAY 33" --name Joy \
  --first-score 22 --total 30 --attempts 2 \
  --date "2000-01-02 09:00" --session-id "<session_id>" --message-id "<email-id>"

python3 ledger.py spend --name Joy --game-min 20
python3 ledger.py spend --name Ian --won 1000
python3 ledger.py adjust --name Joy --credits 5 --note "수동 조정"
python3 ledger.py show
python3 ledger.py show --name Joy
python3 ledger.py --push record ...    # 기록 후 ledger.json 커밋/푸시
python3 ledger.py push                 # 이미 저장된 ledger.json만 푸시
python3 ledger.py selftest
```

이름 TEST는 무시합니다.

## 아이콘

아이콘은 [Twemoji](https://github.com/jdecked/twemoji) (CC-BY 4.0)를 사용합니다.
