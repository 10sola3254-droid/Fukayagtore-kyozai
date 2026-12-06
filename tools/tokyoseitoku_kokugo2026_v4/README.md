# 東京成徳 2026 国語 くわしい解説 v4（1問＝1ページのカード）

ひろの依頼（2026-12-06）：公立「2026入試 国語 くわしい解説 r7」を見本に、問題用紙の本文に根拠のマーカーを引いた形。

- 大問の最初に「本文」ページ（横向き）：問題用紙のスキャンに、問題ごとの色でマーカー＋「問N」の札。
- 1問＝1ページ：問題 → 聞かれていること → 解き方（左）＋問題用紙の切り出し（右、黄＝根拠・赤枠＝傍線・根拠①の札）→ 正解 → 間違えやすい／次の問題でも使える解き方。
- 解説の文は v3 の原稿 `../tokyoseitoku_kokugo_v3/content/2026.txt` をそのまま使う（「何を聞かれている？」の手順は spec.py の「聞かれていること」に置きかえ、本文の引用は「根拠①」の札に置きかえ）。
- 問題用紙はスキャン（文字データなし）。tesseract（jpn_vert）で読んだ結果を `ocr/p13〜p20.hocr` に保存してあり、spec.py の文字列を探してマーカーの位置を決める。読み取れない所（⑦⑧の傍線、古文）は spec.py に座標（rects）で書いてある。

作り方：

    python3 prep.py /mnt/project-files/tokyoseitoku-mondai/東京成徳大学2026.pdf   # rot/ に回転したページ
    python3 mkshots.py                                                           # img/ に切り出し
    python3 build.py tokyoseitoku-2026-kokugo-kaisetsu-v4.pdf                    # out/ にPDF

フォントは BIZ UDPゴシック（~/.fonts）。
