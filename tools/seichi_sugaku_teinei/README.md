# 正智深谷高校 数学 とてもていねいな解説

- 「くわしい解説」（r5）とは別の、解き方をまだ知らない生徒向けの解説（先生の指示：2026-12-09、農三の「とてもていねいな解説」と同じ形）。
- 1 問 = 問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ（1 つずつ・図） → 答え（マークのしかた） → ここで間違える。
- 部品は tools/nousan_sugaku_teinei/tl.py・tools/nousan_sugaku/（common.py・lib.py）をそのまま使う（ts.py が読みこむ）。
  図は正智のくわしい解説 r4/r5（ブランチ seichi-sugaku-r5）の fig4.py・fig5.py・fig6.py と img/（問題の図）をここにコピーして使う。
- 作り方：`./mk.sh ts2026_1 out.pdf`（/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic）
  → public/materials/seichi-年-回-sugaku-teinei.pdf → `python3 tools/compress_pdfs.py` → `python3 daimon.py ../../public/materials/xxx.pdf`（大問の地図、keep 付き）。
- Gトレ：フォルダ「正智深谷高校/年度/くわしい解説/数学」、細かい単元「とてもていねいな解説（はじめての人向け・1行ずつ表と図で）」。
  問題（別フォルダ）・くわしい解説と［問題｜解説｜やさしい解説］で切りかわる。


## 作成ずみ（2026-12-09）

ts2026_1・ts2026_2・ts2025_1・ts2025_2・ts2024_1・ts2024_2・ts2023_1・ts2023_2 の8セット。`./mk.sh ts2024_1 /tmp/ts2024_1.pdf` で作り直せる。
さいころ2回の和の表は ts.py の `sum_tbl(ok)`。
