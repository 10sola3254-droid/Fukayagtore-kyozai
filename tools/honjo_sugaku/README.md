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

## 進みぐあい（2026-12-26）

| 試験 | データ | 解説PDF |
|---|---|---|
| 2026 第1回 | h2026_1.py | ✅ honjo-2026-1-sugaku-kaisetsu.pdf |
| 2026 第2回 | h2026_2.py | ✅ |
| 2025 第1回 | h2025_1.py | ✅ |
| 2025 第2回 | h2025_2.py | ✅ |
| 2024 推薦第1回 | h2024_1.py | ✅（大問5 は問題用紙がぼやけている。条件 AE＝2・AB＝CE＝4 は出版社の解説の式で確かめた） |
| 2024 推薦第2回 | h2024_2.py | ✅ |
| 2023 推薦第1回 | h2023_1.py | ✅ |
| 2023 推薦第2回 | h2023_2.py | ✅（24ページ。出版社の解答と全問一致：2026-12-26 照合） |

- 答えは8本とも全問、自分で解いて出版社の解答と照合し、python で検算した。
- 作る流れ：問題用紙の画像を読む → `hYYYY_K.py` を書く → `./mk.sh hYYYY_K out.pdf`（`over=0`・`KATEX_ERR:[]`・`WIDE:[]`）→ 一覧画像と図の拡大で確かめる → `public/materials/honjo-YYYY-K-sugaku-kaisetsu.pdf` に置いて compress_pdfs.py → `daimon.py` の `MONDAI['YYYY-K']` に問題用紙の番号の位置を書いて `python3 tools/honjo_sugaku/daimon.py YYYY-K` → `python3 tools/make_nav_map.py --check 問題PDF out.png` で線の位置を目で確かめる → `python3 tools/honjo_mondai/register.py` → push。
- 式（KaTeX）の中に `<` を書かない（`100<n<144` は HTML のタグと読まれて消える）。`\lt` を使う。
- 図を縮めて置くときは `f.svg(0.7)`。はじめから点が紙の外に出る図（のばした頂点など）は、Fig の高さを足す。
- 1 ページに入りきらず 2 段組みになった問題は `problem([...], nocol=True)` にして、図の大きさ・行数を減らす。
- 寸法線 `sunpo(p, q, …, off)`：左→右に引くとき、off が＋だと上、−だと下に出る。`Plane` は原点の O を自動で書く（自分で足さない）。

## 裏技のページ（2026-12-28）

いま公開しているPDF（-rN）には「この問題の裏技」のページがはさんである。作り直したら、裏技なしの新しいPDFと .daimon.json を commit し、`tools/urawaza/BASE.json` をその版に直してから `tools/urawaza/insert_all.py` を通す。
