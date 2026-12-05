# 東京成徳大深谷 国語 くわしい解説 v3（2022〜2026）元ファイル

- 原稿：`content/YEAR.txt`（1行＝命令＋文章。`問` `選` `Q` `T` `正解` `型` `確` など）、本文は `content/passages/YEAR-N.txt`（`INCLUDE` で差しこむ）。
- 描画：`render.py`（WeasyPrint、BIZ UDPゴシック）。筆順の図は KanjiVG（`kvg/` にキャッシュ、なければネットから取る）。
- 作り方：`python3 render.py 2026` → `out/tokyoseitoku-2026-kokugo-kaisetsu-v3.pdf`
- 2026-12-05 に、作り直したPDFが Gトレ公開中の `-v3.pdf` と全ページの文字で一致することを確認済み。
- 元は別スレッドで作った「編集データ_content_tools.zip」（プロジェクトファイル kokugo-kaisetsu-v3/）。修正画面（tools/kyozai_editor）から直すために、ここに置いた。
