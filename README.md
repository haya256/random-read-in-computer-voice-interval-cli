# random-read-in-computer-voice-interval-cli

テキストファイルの中からランダムに1行を選び、一定間隔でコンピューターの声で読み上げるCLIツールです。
英単語・例文・フレーズなどを音声で繰り返し聞くことで、ながら学習に活用できます。

## 動作環境

- macOS（`say` コマンドを使用）
- Python 3

## 使い方

```bash
python3 voice-read.py <テキストファイル>
```

例：

```bash
python3 voice-read.py userdata/words.txt
```

- ランダムに1行選ばれ、読み上げられます
- 読み上げのたびに画面がクリアされ、現在の行のみ表示されます
- `Ctrl+C` で終了します

## テキストファイルの形式

1行1フレーズで記述します。英語・日本語・混在のいずれも対応しています。

```
apple りんご
banana バナナ
This is a pen.
おはようございます
```

英語部分と日本語部分はそれぞれ別の音声で読み上げられます。

## カスタマイズ

`voice-read.py` の先頭にある定数を直接編集して調整できます。

```python
INTERVAL_MINUTES = 1    # 読み上げ間隔（分）
EN_VOICE = "Samantha"   # 英語の音声
EN_RATE = 140           # 英語の読み上げ速度（語/分、デフォルト約175）
JA_VOICE = "Kyoko"      # 日本語の音声
```

利用可能な音声の一覧は以下のコマンドで確認できます：

```bash
say -v '?'
```

## userdata/ ディレクトリ

学習用のテキストファイルは `userdata/` フォルダに置くことを推奨します。
このフォルダは `.gitignore` により git 管理対象外となっているため、個人データが誤ってコミットされることがありません。

## ライセンス

MIT License © 2026 haya2_
