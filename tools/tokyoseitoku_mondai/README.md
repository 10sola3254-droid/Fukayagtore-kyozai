# 東京成徳深谷 問題用紙（入試問題）

元：ひろのスキャン `東京成徳大学YEAR.pdf`（CamScanner、英数国＋学校の解答）。
`python3 build.py 元PDFのフォルダ 出力フォルダ [年度...]` で `tokyoseitoku-YEAR-{eigo,sugaku,kokugo}-mondai.pdf` を作る。
科目ごとのページ範囲は build.py の PAGES。学校の解答・解説ページは入れない（ひろ指示）。
補正：白黒・背景/裏写りを白・ふちの指と影を白・CamScannerロゴなし・国語は縦書きの向きに回転・約200dpi。
