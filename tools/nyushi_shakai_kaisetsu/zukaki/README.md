# 2026社会くわしい解説（図に書きこみ版 r8）
- b26.py：30問のデータ（問題PDFの切り出し範囲と、マーカー・〇・吹き出し・計算の位置。座標は問題PDFのpt）
- core2.py：WeasyPrintで組む（理科r8と同じ「問題→聞かれていること→答え・解き方→関連する語句・間違えやすい」）
- zg.py：座標を読むための方眼画像。rr.sh b26 1 で方眼つきプレビュー
- 生成：python3 -c "from core2 import build;import b26;build(2026,b26.PDF,b26.QS,'out.pdf')"
- b24.py・b25.py：2024・2025（r4）。2024の問題PDFは画像なので、マーカー位置は tesseract の文字位置（ocrfind.py、/tmp/ocr24/pN.tsv）で探す
