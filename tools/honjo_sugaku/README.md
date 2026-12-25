# 本庄東高校 数学 くわしい解説

- `hYYYY_K.py` が1冊ぶんの中身（問題・答え・ステップ・図）。部品は農大三のツール（`tools/nousan_sugaku` の lib・common・figs・nl・build・render.js）をそのまま使い、`hl.py` が読みこむ（表 `tbl`・寸法線 `sunpo`）。
- 作る：`./mk.sh h2026_1 out.pdf`（/home/claude/build に `npm install puppeteer-core katex @fontsource/biz-udpgothic`）。出力の `over=0`・`KATEX_ERR:[]`・`WIDE:[]` を確かめる。
- 置く：`public/materials/honjo-年-回-sugaku-kaisetsu.pdf`（差しかえは `-r2`…）→ `python3 tools/compress_pdfs.py` → `python3 tools/honjo_sugaku/daimon.py 2026-1`（問題用紙と解説の `.daimon.json`。問題用紙の番号の位置は daimon.py の `MONDAI` に手で書く。`python3 tools/make_nav_map.py --check 問題.pdf out.png` で目で確かめる）→ `python3 tools/honjo_mondai/register.py`。
- 図は自作。長さは寸法線（`sunpo`）、三平方は「底辺² ＋ 高さ² ＝ 斜辺²」。図の文字が小さくならないよう、図の大きさ（px）は置く幅（mm×3.8）に近くする。pdf_sunpo.py はかけない。
- 答えは原本（出版社）の解答と全問照合する。

## 進みぐあい（2026-12-25）
- ✅ 2026年度 第1回（25ページ。原本の解答と全問一致）
- まだ：2026 第2回、2025 第1回・第2回、2024 推薦第1回・第2回、2023 推薦第1回・第2回
- まだ：とてもていねいな解説（やさしい解説）、類題プリント、数学の裏技
