# 東京成徳深谷 英語「1問ずつ学習」データの作り方（2022〜2025）

2026 は手で書いたデータ（public/study/tokyoseitoku-2026-eigo-data.js）。2022〜2025 はここで作る。

```
python3 conv.py 2025   # → public/study/tokyoseitoku-2025-eigo-data.js
```

- `capture.py`：tools/tokyoseitoku_eigo_r6/yYYYY/d1〜d7.py（くわしい解説の原稿）を読みこみ、部品（prob・ans・ox・steps・chunks・passage など）を取り出す。答え・根拠・○×はくわしい解説と同じになる。
- `conv.py`：アプリの形（window.APP）に組みかえる。本文はスラッシュ訳（sl）、根拠の [[n:…]] は問題ごとの黄色、表は `.ptbl`。
- `extra/yYYYY.py`（手で書く所）
  - `WRITE`：大問5（本番は書く問題）の4択（答えは conv.py が並びをまぜる）
  - `TR`：大問5〜7 の英文のスラッシュ訳（大問5は［上の文, 答えを入れた文］）
  - `TRQ`：大問1〜4 の問題の英文・英語の選択肢のスラッシュ訳（選択肢と一致すればア〜エ、問題文なら「問題」の札が自動でつく）
  - `GRAM`：暗記チェッカーの文法（その年度の大問5〜7の文法を別の例で）
  - `MORE`：文法の「さらに詳しい解説」に図が足りない問題の図（.blk ブロック・.cmp 比較・.vt 表）
- くわしい解説（r6）の原稿を直したら、conv.py をもう一度実行する。データファイルは手で直さない。
