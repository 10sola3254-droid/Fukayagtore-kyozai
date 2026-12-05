# 東京成徳大深谷 2026年度 英語 くわしい解説（改訂版）生成データ

- 文章・問題・解説はすべて `content.py`（1問＝Q(番号, テーマ, 問題, 解き方の手順, 正解, 覚えること, よくある間違い, 確認問題)）。
- 見た目（文字サイズ・色・余白）は `parts.py` の CSS。メインカラー #1F4E79、強調カラー #C00000 の2色。
- 作り方：`pip install weasyprint` と BIZ UDPゴシック（~/.fonts）を入れて `python3 build.py` → out/ に PDF と HTML。
- 文章だけ直すなら、HTML を Word やブラウザで開いて編集することもできます（ただし PDF の改ページは build.py で作り直したときに整います）。

## 2022〜2025年度
- 同じ部品（parts.py）で年度ごとに content{年}.py を作る。共通の表紙・正解一覧は common.py。
- 作り方: `python3 build_year.py 2025` → out/tokyoseitoku-2025-eigo-kaisetsu.pdf
