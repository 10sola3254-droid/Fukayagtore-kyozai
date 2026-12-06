# 正智深谷 2026 国語 くわしい解説（r5：公立「国語見本」の形）

問題用紙のスキャン（/mnt/project-files/正智深谷2026.pdf）から作る。
1. `python3 prep.py 正智深谷2026.pdf .` … 11〜18, 43〜50ページを画像化し、指（赤い大きな塊）と綴じ目の影を消して clean/ へ
2. `python3 ocr.py` … tesseract jpn_vert で ocr/ を作る（マーカー位置探し用）
3. `python3 build.py s2026_1 out/x.pdf` / `s2026_2` … 本文ページ（問題ごとの色マーカー・札）→古文1文ずつ→1問1ページのカード
中身は s2026_N.py（Dai/Q/B=傍線/E=根拠、j='sdn…' は選択肢判定 s=同じ d=ちがう n=書いていない）、古文訳は kobun_data.py。
解き方の文章の一部は tools/seichi_kokugo_r4/k2026_N.py（r4）を読み込む（r4load.py）。
第2回のスキャンには 三 問二〜 と 四 の問題ページが無いので、そこの問題文は r4 から。
4. `python3 shrink.py out/x.pdf 出力.pdf` … 画像を260dpi相当のJPEGに縮める（compress_pdfs.py はスキャン画像で ⚠変化大 になるため）
