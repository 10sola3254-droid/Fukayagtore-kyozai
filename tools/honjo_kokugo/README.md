# 本庄東 国語 くわしい解説（tools/honjo_kokugo）

農大三の国語ツール（`tools/nousan_kokugo`）の組み立て（build.py・shots.py・locate.py・api.py）をそのまま使う。
本文は問題用紙のスキャンに黄色マーカー（根拠）と赤枠（傍線部）、1問＝1ページ（問題 → 聞かれていること → 解き方・ステップと問題用紙の切り出し → 選択肢の判定 → 正解 → 間違えやすい・語句）。

## 作り方（1回ぶん）

```
pip install weasyprint pymupdf opencv-python pillow        # tesseract（jpn_vert）も必要
python3 prep.py 元PDFのフォルダ 2026 12-26     # 元のスキャン → clean/p2612.png …（年の下2けた×100＋PDFのページ。原寸）
python3 ocr.py                                  # 縦書きOCR → ocr/（マーカーの位置さがし用）
python3 mk.py h2026_1 out/h2026_1.pdf           # 中身 h2026_1.py → PDF（2〜3分）。HK_DEBUG=1 でマーカーのページと誤差を出す
python3 ../nousan_kokugo/shrink.py out/h2026_1.pdf out/s.pdf    # 軽くする（compress_pdfs.py は使わない）
cp out/s.pdf ../../public/materials/honjo-2026-1-kokugo-kaisetsu.pdf
python3 daimon.py 2026_1                        # 問題用紙と解説の .daimon.json（keep）
python3 ../honjo_mondai/register.py             # materials.json
```

- `clean/`・`ocr/`・`img/`・`out/` はリポジトリに入れない（元のスキャンから作り直せる）。
- 元のスキャンのページ（PDFのページ番号）は `tools/honjo_mondai/build.py` の `P`。

## 中身のファイル（h年_回.py）

農大三と同じ書き方（`Dai`・`Q`・`B`・`E`。`tools/nousan_kokugo/README.md`）。ちがう所：

- 文字起こしがないので、**問題文 `prob=`・選択肢 `choices=[…]`・正解 `ans=` を全部の Q に書く**。正解は出版社の解答と照合する（出版社の解説ページは載せない）。
- `PAGENO = {2612: 12, …}`（スキャンのページ → 冊子のページ番号）。
- 選択肢の記号はア〜（mk.py が `syms='アイウエオ'` にする）。
- 本庄東は1ページ1段で上下いっぱいまで本文（`hk.py` が段の切り方を上書き）。
- 本文の最後のページは左が設問なので、`listpages=[…, (2615, None, (2240, 9999))]`（本文のある x の範囲）にする。
- **傍線部 `B(…)` には必ず `p=ページ` を書く**（同じ言葉が設問のページにもあり、そちらに枠が付くため）。根拠 `E(…)` も、設問文に同じ言葉があるときは `p=`。
- OCR が読めない所（丸数字の横など）は `rects=[(x0, y0, x1, y1)]` で場所を書く（clean の画像の座標）。
- 知識問題（漢字・語句・文法）は `img=False`。大問の `listpages=[]`。答えの表は `check=[(番号, 答え, 理由)]`、ならべて見せる表は `left='<table class="ans3">…'`。

## daimon.py

- 解説：ページの上の見出し「一　問三」を読む。大問の見出しがない大問（知識だけ）は、最初の問の所を大問の始まりにする。
- 問題用紙：縦書きなのでページだけ（`MONDAI` に「ページ → 大問と小問」を書く。農大三の国語と同じ形＝`pages`・`nav`）。
- make_daimon_map.py・make_shomon_map.py・make_nav_map.py は使わない。

## 進みぐあい

- ✅ 2026年度 第1回（小説・論説・知識。古文なし。33ページ）
- ✅ 2026年度 第2回（小説・論説・知識。古文なし。32ページ。問題用紙 p.12 は写真の下はしが1〜2文字切れている）
- ✅ 2025年度 第1回（小説・論説・知識。33ページ。大問三 問四・問五＝冊子 p.25 は写真がぼやけて読めないため、問題文なしで正解とことわざ・四字熟語の意味だけ。撮り直しが来たら h2025_1.py に問題文を書く）
- ✅ 2025 第2回（32ページ。もとのスキャンは冊子 p.13 を2回撮ってある＝PDF p.49 と p.50。2枚目は使わない：`tools/honjo_mondai/build.py` の `SKIP`。問題用紙PDFは14ページ）
- ✅ 2024年度 推薦第1回（小説・論説・知識。29ページ。記述2問＝一 問一・二 問五 は、型の表と答えの例。問題用紙 p.20 の右上は写真がうすい → 根拠の位置は `rects` で指定）
- ✅ 2024年度 推薦第2回（小説・論説・知識。28ページ。記述2問＝一 問五・二 問四。二 問七は「合わないもの」＝`neg=True`）
- ✅ 2023年度 推薦第1回（小説・随筆・知識。26ページ。記述2問＝一 問二・二 問四）
- まだ：2023 推薦第2回
