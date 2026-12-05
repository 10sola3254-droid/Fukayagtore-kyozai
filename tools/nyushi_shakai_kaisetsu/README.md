# 公立入試 社会 くわしい解説（改善版）生成ツール

2024・2025・2026年度 埼玉県公立入試 社会の「くわしい解説」（改善プロンプト版：1問1ページ・問題の要点・資料の見方・解答・間違えやすい点・自力で確認）を作る。

- 生成：`python3 build.py 2026`（a26.py の問題データ → /tmp/w/out2026.pdf）。WeasyPrint＋PyMuPDF。
- フォント：BIZ UDPゴシック（npm `@fontsource/biz-udpgothic` の woff2 を ttf に変換して /tmp/fonts に置く。core.py の FONT）。
- 図：元の問題PDF（public/materials/nyushi-20XX-shakai-mondai-c.pdf）から座標で切り出す（`F(ページ, y0, y1, 幅mm)`）。座標確認は preview.py / sheet.py。
- 各問題の `body` は ('h',見出し) ('p',文) ('t',表) ('flow',[...]) ('fig',...) の並び。`[事]`＝資料の事実、`[推]`＝知識で考える、のタグになる。
