# 農三（東京農業大学第三高校）2026 第1回 数学 類題プリント（大問別）

- 公立入試 数学 類題プリント（`../ruidai_sugaku2024_2025`）と同じ形：A 型の確認（1つの型に2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説。
- `nd1.py`〜`nd4.py` が大問1〜4。共通部品・図は `nc.py`（`../ruidai_sugaku2024_2025/common.py` を使う）。大問1の B は本番と同じく ①〜⑧ の解答群つき。
- 作り方：`python3 mk.py nd1 out.pdf`（/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic と `../nyushi_sugaku2026_r4/render.js`）→ `python3 ../compress_pdfs.py out.pdf`
- 検算：`python3 kenzan.py`（sympy。全問 OK になること）
- モジュール名は d1 などにしない（../ruidai_sugaku2026/d1.py と名前がぶつかる）。
- Gトレ：`public/materials/nousan-2026-1-sugaku-ruidai-{1..4}.pdf`、フォルダ「東京農業大学第三高校/2026年度/類題プリント（大問別）/数学」、単元「2026年度 第1回」。
