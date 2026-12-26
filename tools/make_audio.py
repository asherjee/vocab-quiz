"""단어 발음 파일 만들기 (Kokoro-82M, af_heart 목소리) → content/audio/<key>.m4a

맥의 Kokoro 전용 환경으로 실행한다 (mlx-audio + misaki, 뉴스용 Qwen 환경과 따로):
  ~/.local/share/vocab-kokoro-tts/venv/bin/python tools/make_audio.py
(2026-12-12 사용자 결정: Qwen Aiden → Kokoro Heart. 영어 발음 기호를 거쳐 읽어서 발음이 더 정확함)
이미 있는 파일은 건너뛴다. 다시 만들려면 --force 또는 --only 단어,단어.
파일 이름(key)은 web/quiz.html, web/study.html 의 audioKey() 와 같은 규칙.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
WORDS = ROOT / "content" / "words"
AUDIO = ROOT / "content" / "audio"
MODEL = "mlx-community/Kokoro-82M-bf16"
VOICE = "af_heart"
SPEED = 0.9


def audio_key(text):
    return re.sub(r"[^a-z0-9]+", "-", text.strip().lower()).strip("-")


def all_words():
    seen = {}
    for f in sorted(WORDS.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        for w in data if isinstance(data, list) else data.get("words", []):
            text = str(w.get("english", "")).strip()
            if text and audio_key(text):
                seen.setdefault(audio_key(text), re.sub(r"\s*~\s*", " ", text))  # call ~ names → call names
    return seen


def trim(a, rate):
    """앞뒤 무음을 잘라 내고 0.15초씩 여유를 둔다. h·f·s 같은 약한 첫소리가 잘리지 않게 기준을 낮게."""
    loud = np.flatnonzero(np.abs(a) > 0.006)
    if not loud.size:
        return a[:0]
    pad = int(rate * 0.15)
    return a[max(0, loud[0] - pad): loud[-1] + pad]


def ok_length(seconds, text):
    # 한 단어는 대략 글자 수에 비례. 너무 짧거나(잘림) 너무 길면(잡음·반복) 다시 만든다.
    longest = 1.5 + 0.12 * len(text)
    return 0.25 <= seconds <= longest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="이미 있는 파일도 다시 만든다")
    ap.add_argument("--only", default="", help="쉼표로 나눈 단어만 만든다")
    args = ap.parse_args()

    words = all_words()
    if args.only:
        want = {audio_key(w) for w in args.only.split(",")}
        words = {k: v for k, v in words.items() if k in want}
    todo = {k: v for k, v in words.items() if args.force or args.only or not (AUDIO / f"{k}.m4a").exists()}
    print(f"단어 {len(words)}개 중 만들 것 {len(todo)}개")
    if not todo:
        return 0

    from mlx_audio.tts.utils import load_model
    model = load_model(MODEL)
    rate = int(getattr(model, "sample_rate", 24000))
    AUDIO.mkdir(parents=True, exist_ok=True)
    failed = []
    started = time.monotonic()
    with tempfile.TemporaryDirectory() as tmp:
        for i, (key, text) in enumerate(sorted(todo.items()), 1):
            best = None
            for attempt in range(4):
                res = model.generate(text=text, voice=VOICE, speed=SPEED, lang_code="a")
                a = np.concatenate([np.asarray(r.audio, dtype=np.float32).reshape(-1) for r in res])
                a = trim(a, rate) if np.isfinite(a).all() else a[:0]
                secs = a.size / rate
                if ok_length(secs, text):
                    best = a
                    break
            if best is None:
                failed.append(text)
                print(f"  실패: {text} (길이 {secs:.2f}초)")
                continue
            wav = Path(tmp) / f"{key}.wav"
            with wave.open(str(wav), "wb") as o:
                o.setparams((1, 2, rate, 0, "NONE", "not compressed"))
                o.writeframes((np.clip(best, -1, 1) * 32767).astype("<i2").tobytes())
            subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", "-b", "48000", str(wav),
                            str(AUDIO / f"{key}.m4a")], check=True)
            if i % 25 == 0 or i == len(todo):
                print(f"  {i}/{len(todo)} · {time.monotonic() - started:.0f}초")
    if failed:
        print("다시 확인할 단어:", ", ".join(failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
