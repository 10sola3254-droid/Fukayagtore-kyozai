# 正智深谷高校 入試 くわしい解説／解き直しプリント 生成ツール

- `seigen.py` … HTML→PDF（WeasyPrint）の共通部品。数式は `M(r"\sqrt{27}")` で根号に上線が入る画像になる。
- `svgfig.py` … 数学の図（SVG）。
- データ：`e年_回.py`（英語）・`s年_回.py`（数学）・`k年_回.py`（国語）。1問＝ask/prob/fig/ans/steps/terms/miss/prac。
- 作る：`python3 build.py e2026_1 eigo` → `out/seichi-2026-1-eigo-kaisetsu.pdf` と `-tnNN.pdf`
- 登録：`python3 register.py e2026_1 eigo 英語`（public/materials へコピー・圧縮・materials.json に追記）
- 準備：BIZ UDPゴシック（~/.fonts）、`pip install weasyprint pymupdf`。数学の図は元PDFから `pdfimages` で取り出し、/home/claude/img年/ に置く。
- 完成済み：2026年度 第1回・第2回、2025年度 第1回（英数国）。
- 新プロンプト形式（r3・2026-12-05）：英語・国語は `python3 build3.py e2026_1 eigo` → `out3/` に `-r3-` のPDF。`up3.py` が各問に「この問題で使う型」「最初の一手の理由」「ステップごとの図」を足す（型は問題の種類ごと）。登録は `python3 register3.py e2026_1 eigo 英語 -r3`（古い版を消して差しかえ）。特定の問題だけ手で直すときは `over3.py` に `OVER[(ファイル名, 大問id, 問番号)] = dict(kata=[...], first="...")`。
