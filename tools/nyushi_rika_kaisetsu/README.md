# 公立入試 理科 くわしい解説（2024・2025・2026）生成ツール

2026-12-05 作成。改善プロンプト（問題の要点 → 解き方・考え方 → 答え → 覚えておくこと、確認問題）に合わせた版。

- 原稿：`y2024.py` `y2025.py` `y2026.py`（1問＝1つの `Q(...)`。文章を直すときはここを編集）
- 共通の見た目：`core.py`（CSS、フッター「学習空間　深谷上柴教室」とページ番号）
- 図（SVG）：`svgs.py`（重力の分解・試験管の向き・円柱コップの光・震央の作図・双子葉類の茎など）
- 問題冊子から切り出した図：`fig24/` `fig25/` `fig26/`

## 作り方

```
npm i @fontsource/biz-udpgothic          # フォント
mkdir -p font/files && cp node_modules/@fontsource/biz-udpgothic/{400,700}.css font/ \
  && cp node_modules/@fontsource/biz-udpgothic/files/*-{400,700}-normal.woff2 font/files/
sed -i 's#url(./files/\([^)]*\).woff2) format(.woff2.), url(./files/[^)]*.woff) format(.woff.)#url(./files/\1.woff2) format("woff2")#' font/*.css
python3 y2024.py out   # → out/nyushi-2024-rika-kaisetsu-r3.pdf（google-chrome と pymupdf が必要）
python3 chk.py out/xxx.pdf   # 小問がページをまたいでいないか（★続き が出たら図を小さくする）
python3 fs.py out/xxx.pdf    # 文字の大きさの一覧（10pt未満がないか）
```

差しかえるときは、ファイル名の -rN を1つ上げ、`tools/compress_pdfs.py` で軽くしてから materials.json のURLを直す。
