# 農三（東京農業大学第三高校）数学 類題プリント（大問別）2023〜2026 全回

- 公立入試 数学 類題プリント（`../ruidai_sugaku2024_2025`）と同じ形：A 型の確認（1つの型に2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説。大問1の B は本番と同じく ①〜⑧ の解答群つき。割り算は分数の形。
- ファイル名：`n{年2桁}{回}_{大問}.py`（例 `n241_3.py`＝2024第1回 大問3）。2026第1回〜2023第1回の7回×4大問。共通部品・図は `nc.py`（`../ruidai_sugaku2024_2025/common.py` を使う）。
- 作り方：`python3 mk.py n241_3 out.pdf`（/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic と `../nyushi_sugaku2026_r4/render.js`）→ `python3 ../compress_pdfs.py out.pdf`
- 検算：`python3 kenzan_{年2桁}{回}.py`（例 kenzan_241.py。sympy。全問 OK になること）
- モジュール名は d1 などにしない（../ruidai_sugaku2026/d1.py と名前がぶつかる）。
- Gトレ：`public/materials/nousan-{年}-{回}-sugaku-ruidai-{1..4}.pdf`、フォルダ「東京農業大学第三高校/{年}年度/類題プリント（大問別）/数学」、単元「{年}年度 第{回}回」。
