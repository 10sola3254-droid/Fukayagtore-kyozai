# 2026国語くわしい解説 r7 の作り方（ひろの修正依頼 2026-12-05）

- 1問ごとに「問題 → 聞かれていること → 本文（入試問題と同じ文字の大きさ・マーカーつき） → 答え・ステップ → 選択肢の判定・語句」。
- 本文は問題PDF（materials/nyushi-2026-kokugo-mondai-c2.pdf、文字データあり・90度回転）から切り出し、
  spec.py の言葉を exam.py で文字位置からさがして、黄＝根拠・赤枠＝傍線・タグ（根拠① など）を重ねる。
  1ページに入らないときは上下を少しけずる（キャプションに「上下を少し省略」）。
- 大問ごとに横向きページで本文全体（原寸）に全問題の根拠を色分け（問1青・問2緑・問3オレンジ・問4むらさき）。
- 古文は kobun.py（原文／現代語訳を1文ずつ、赤い／で対応、覚えたい古文単語つき）。
- 解説の文・図は版4（commit 6ead77c の -r4.pdf）からベクターで切り出し。大問5（作文）はのぞいた。

    git show 6ead77c:public/materials/nyushi-2026-kokugo-kaisetsu-r4.pdf > k4.pdf
    python3 kobun.py kobun.pdf
    python3 build7.py k4.pdf out.pdf kobun.pdf

フォントは BIZ UDPゴシックの全文字版（google/fonts の ofl/bizudpgothic の ttf、FONTDIR で場所を指定）。exam.py の EX に問題PDFのパス。
