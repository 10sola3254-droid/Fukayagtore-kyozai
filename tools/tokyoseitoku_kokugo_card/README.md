# 東京成徳 国語 くわしい解説 2022〜2025（1問＝1ページのカード）

2026年度（tools/tokyoseitoku_kokugo2026_v4）と同じ形。ひろの依頼（2026-12-06）。
部品（locate.py・shots.py・build.py・mkshots.py・prep.py）は 2026 版を年度で切りかえられるようにしたもの。年度は環境変数 TSY。

- y年度/spec.py：本文ページ（LIST）、問題ごとの「聞かれていること」とマーカー（ev＝根拠の黄、bou＝傍線の赤枠、読めない所は rects に座標）、古文ページ（KOBUN：人物と話の組み立て＋1文ずつ原文／訳＋覚えたい古文単語）、漢字・筆順の切り出し（CROPS）。
- y年度/ocr/*.hocr：tesseract（jpn_vert）の読み取り結果。
- 解説の文は v3 の原稿 ../tokyoseitoku_kokugo_v3/content/年度.txt。
- 問題用紙のスキャンに写りこんだ指は prep.py が白くぬる。

作り方（例 2025）：

    TSY=2025 python3 prep.py        # 問題用紙PDF → y2025/rot/（指を消す）
    ./ocr.sh 2025                   # 初回だけ（ocr/ がなければ）
    TSY=2025 python3 preview.py     # 本文のマーカーを /tmp/pv_*.png で確認
    TSY=2025 python3 check.py       # マーカーの文字が見つかるか
    TSY=2025 python3 mkshots.py
    TSY=2025 python3 build.py tokyoseitoku-2025-kokugo-kaisetsu-v4.pdf   # y2025/out/
    python3 sheet.py y2025/out/xxx.pdf 25                                # 全ページの一覧画像

autospec.py は v3 原稿から spec の下書きを出す（新しい年度用）。
