# 東京農業大学第三高校 数学 くわしい解説（2023〜2026）

- `n{年}_{回}.py` が1冊ぶんの中身（問題・答え・ステップ・図）。共通部品は `lib.py` / `common.py` / `figs.py` / `nl.py`。
- 作り方：`./mk.sh n2024_1 out.pdf`（HTML＋KaTeX＋SVG → Chrome で PDF）。node_modules（puppeteer-core, katex, @fontsource/biz-udpgothic）は /home/claude/build に置く前提。
- Gトレ：`public/materials/nousan-{年}-{回}-sugaku-kaisetsu.pdf`（過去問/数学 の同じ単元に「数学 くわしい解説（…）」として登録。問題用紙と［問題｜解説］で切りかえ）。
