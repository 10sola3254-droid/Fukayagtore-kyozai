# 2024・2025 公立入試 国語 くわしい解説 r4（2026 r7 と同じ形）

- 作り方: `python3 gen.py d25 exam25 out.pdf` / `python3 gen.py d24 exam24 out.pdf`
- d24.py / d25.py: 問題ごとの文章・ステップ・根拠の言葉（marks）・古文1文ずつ（KOBUN）
- exam25.py: 2025問題PDF（文字あり、90°回転）から文字位置を取る（2026 r7 の exam.py と同じ）
- exam24.py: 2024問題PDFは画像のみ → ocr24/*.hocr（tesseract jpn_vert --psm 5、300dpi）の文字位置。見つからない言葉はあいまい一致（一致率0.6以上）
- フォント: BIZ UDPゴシック（①などを含む全文字版 TTF、gen.py の FONTDIR）
- 大問5（作文）は入れない（ひろの指定）
