# 영어 단어 시험

가족이 집에서 영어 단어를 연습하는 작은 사이트입니다. 시험이 끝나면 결과가 보호자 메일로 도착합니다.

## 주소

사이트가 켜지면 GitHub Pages 주소로 열 수 있습니다.

## 새 회차 추가

1. 회차 폴더에 `words.json`과 `icons/`가 있어야 합니다.
2. 사이트 폴더에서 아래처럼 실행합니다.

```bash
python3 build.py --from /workspace/vocab/day35 --slug day35 \
  --heading "DAY 35 Title" --short-label "DAY 35" --topic "Title" \
  --name-mode select --names Joy
```

이름을 직접 쓰는 회차(예: Unit)는 `--name-mode text`를 씁니다.

3. 이미 등록된 회차만 다시 만들 때는:

```bash
python3 build.py
```

4. 바뀐 파일을 `main` 브랜치에 올리면 GitHub Pages가 갱신됩니다.

## 아이콘

아이콘은 [Twemoji](https://github.com/jdecked/twemoji) (CC-BY 4.0)를 사용합니다.
