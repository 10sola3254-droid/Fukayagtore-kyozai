# 東京成徳大深谷 数学 くわしい解説 v3（2022〜2025 が公開中）元ファイル

- 本文・図・確認問題・答え：`y2022.py`〜`y2026.py`（`Prob(番号, 見出し, 種類, 問題, 最初に注目すること, 解き方, 答え, 確認問題, 確認問題の答え, …)`）。
- 部品・CSS・ページ詰め：`engine.py`、図：`figs.py`、印刷：`print.js`（Playwright＋Chrome）。
- 準備：このフォルダで `npm install`（KaTeX）。Node 22、Playwright（NODE_PATH=/opt/node22/lib/node_modules）、/usr/bin/google-chrome、BIZ UDPゴシック（~/.fonts）。
- 作り方：`python3 y2024.py` → `out/tokyoseitoku-2024-sugaku-kaisetsu-v3.pdf`
- 2026-12-05 に、2022〜2025 の作り直しPDFが Gトレ公開中の `-v3.pdf` と全ページの文字で一致することを確認済み。
- **2026年度は Gトレ公開中が `-v4.pdf`（別の作業で作ったもの）で、その元ファイルはここにない。** `y2026.py` は古い v3 のもの。2026年度を直すときは v4 の元ファイルを探すこと。
- ページ詰めはブラウザで高さを測るので、Chrome やフォントの版が違うと改ページが少しずれることがある。作り直したら変わったページを必ず確かめる。
