#!/usr/bin/env python3
import subprocess
import random
import time
import sys
import re

INTERVAL_MINUTES = 1
EN_VOICE = "Samantha"
EN_RATE = 140  # 英語の読み上げ速度 (語/分、デフォルト約175)
JA_VOICE = "Kyoko"

def has_japanese(text):
    return bool(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', text))

def speak(text):
    # 日本語と英語を交互に正しい音声で読み上げる
    # 例: "apple りんご" → "apple"はEN_VOICE、"りんご"はJA_VOICEで読む
    segments = re.split(r'([\u3040-\u30ff\u4e00-\u9fff]+)', text)
    for segment in segments:
        segment = segment.strip()
        if not segment:
            continue
        if has_japanese(segment):
            subprocess.run(["say", "-v", JA_VOICE, segment])
        else:
            subprocess.run(["say", "-v", EN_VOICE, "-r", str(EN_RATE), segment])

def load_lines(filepath):
    with open(filepath, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def main():
    if len(sys.argv) < 2:
        print(f"使い方: python3 {sys.argv[0]} <テキストファイル>")
        sys.exit(1)

    lines = load_lines(sys.argv[1])
    print(f"{len(lines)} 行を読み込みました。{INTERVAL_MINUTES} 分ごとに読み上げます。終了: Ctrl+C")

    while True:
        line = random.choice(lines)
        print("\033[2J\033[H", end="")  # 画面クリア
        print(f"▶ {line}")
        speak(line)
        time.sleep(INTERVAL_MINUTES * 60)

if __name__ == "__main__":
    main()
