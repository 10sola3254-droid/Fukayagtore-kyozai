# 農三（東京農大三）英語 リスニングページ（音声つき）

- 放送文は未公表。`data/{年}-{回}.txt` に、問題用紙の質問・選択肢と公式の答えに合わせて作った練習用の英文を書く（2026-12-15 ひろ先生の了承）。
- `python3 tools/nousan_listen/build.py all`（1冊なら `2026-1`、ページだけなら `--no-audio`）
  - 出力：`public/listen/nousan-{年}-{回}-eigo.html`、音声 `public/listen/audio/nousan-{年}-{回}-eigo-no{N}.mp3`、絵 `...-no{N}.jpg`
  - 公立の `listen/nyushi-2026-eigo.html` の CSS・JS をそのまま使う。`var P` に `label`（下の音声ボタンの名前：1-1〜1-4、大問2／2 No.1）を入れている。
  - 音声は Kokoro（オフラインAI音声、kokoro-onnx）。モデルの置き場所は build.py の先頭を参照。
- データの書き方：`話者: 英文 || カナ（単語と同じ数） || 和訳 || 語句 || ヒント`。`[ ... ]` が根拠（黄色）、`*語*` が答えの語（赤）。
- 絵の選択肢は `crop_imgs.py` で問題用紙PDFから切り出し → `imgs/`。
- materials.json：各回の「英語 リスニング（音声つき・台本・和訳・根拠マーカー・ヒント）」を とてもていねいな解説 の直後に。
