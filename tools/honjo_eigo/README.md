# 本庄東高校 英語 くわしい解説

- 部品は農大三のツール（`tools/nousan_eigo` の core.py・common.py・render.js）をそのまま使う。中身は `y{年}_{回}/d1.py〜`（`D1`…：n・title・pt・head・qs）と `ans.py`（答えの頭文字を順につないだもの。出版社の解答と照合して書く）。
- 作る：`python3 build.py 2026_1 out.pdf`（BIZ UDPゴシックを ~/.fonts に入れておく。正答とちがうと止まる。`y2026_1/heads.json` もできる）。
- 置く：`public/materials/honjo-年-回-eigo-kaisetsu.pdf`（差しかえは `-r2`…）→ `compress_pdfs.py` → `python3 tools/honjo_eigo/daimon.py 2026_1`（問題用紙の番号の位置は daimon.py の `MONDAI` に手で書く。tesseract の tsv で行の位置を出すと早い）→ `python3 tools/honjo_mondai/register.py`。
- 形：この大問で聞かれること → 単語（カタカナ・強く読む所は太字）→ 本文の全文スラッシュ訳（根拠に問の色）→ 1問ずつ（問題文・聞かれていること・答え・選択肢の○×・まちがえやすい）。英作文は型・答えの例・減点ミス。
- 問題文の読み取りは tesseract（eng+jpn）＋ 下線・空らん・数字は画像で確認。

## 進みぐあい（2026-12-26）
- ✅ 2026年度 第1回（20ページ。出版社の解答と全問一致）
- ✅ 2026年度 第2回（20ページ。-r2。出版社の解答と照合ずみ：大問5(2) を カ How so → ア Yes, so に直した）
- まだ：2025・2024・2023 の各2回
