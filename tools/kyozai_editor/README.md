# 教材の修正画面（くわしい解説PDFの文言をページを見ながら直す）

- 修正画面（Claude のアーティファクト）: https://claude.ai/artifact/2mXUwM5nCknTK8A17J966t
  （slug `0e50a648-20eb-4d67-adfc-9b5071594d99`。持ち主だけが開ける）
- 対象: 正智深谷 2023〜2026 第1回・第2回の 英語・国語・数学（数学はブランチ `seichi-sugaku-r4`、Gトレ未反映）、東京成徳大深谷 英語 2022〜2026。一覧は `materials.py`。
- 先生は画面で「教材・ページ」を選び、右の修正欄で文言を直して保存する（または「AIで直す」で案を作って採用）。
  直せない所（図・レイアウト・仕様）は「このページへの依頼」に書く。
- 保存した修正はアーティファクトの db（collection `edits`、1件=1文書、`status: "pending"`）にたまる。Gトレにはまだ出ない。

## しくみ
- `extract.py` … 元ファイル（Python）の文字列リテラルを ast で読み、ブロックのタグ（div・td・br など）で区切った「文章のかたまり」ごとに、ファイル・行・元の文字列を記録。PDFのページの文字と照らして、どのページに出ているか・ページ上の位置を調べる。ページ画像（10ページずつ縦につないだ WebP）も作る。
- `apply.py` … 1件の修正を元ファイルに書きこむ（行の近くの文字列リテラルの中で、元の文字列がちょうど1回出てくる所だけ。エスケープも合わせる。書きこんだあと Python の文法チェック）。
- `reflect.py` … 修正リストを全部書きこみ → 該当教材を作り直し → 変わったページを調べる。`--publish` で Gトレ（public/materials）の PDF を別名（`-e1`, `-e2` …）で差しかえ、materials.json を書きかえ、古いPDFを消す。
- 作り直しで今の公開PDFと同じものができることは 2026-12-05 に確認済み（国語・英語・数学・東京成徳 各1冊で全ページの文字が一致）。

## 「修正リストを反映して」と頼まれたときの手順（Claude 向け）
1. 準備: リポジトリを main で用意。数学があれば `git worktree add ../sugaku origin/seichi-sugaku-r4`。
   `pip install weasyprint pymupdf matplotlib pillow`、フォント BIZ UDPGothic / BIZ UDPMincho（google/fonts の ofl/bizudpgothic, ofl/bizudpmincho の ttf を ~/.fonts へ）、数学は `npm install --prefix /home/claude/mj mathjax-full@3`。
2. db_query（slug 上記、collection `edits`、where status == "pending"）で修正リストを読み、そのまま JSON 配列で `/tmp/edits.json` に保存。
3. kind="request"（自由な依頼）があれば、先に内容を読んで元ファイル・parts.py などを手で直す（仕様が大きく変わるものは先生に確認）。
4. `python3 tools/kyozai_editor/reflect.py /tmp/edits.json --root main=<repo> --root seichi-sugaku-r4=<worktree> --publish --report /tmp/rep.json`
   - NG の修正は直さずに理由を先生に伝える。ページ数が増えた・変わったページが多すぎる場合は、PDF を見て確かめる。
5. main に commit・push（Cloudflare が自動で公開）。数学はブランチ `seichi-sugaku-r4` に commit・push（Gトレには出さない）。
6. 作り直した教材だけ `python3 tools/kyozai_editor/extract.py /home/claude/ed --root main=<repo> --root seichi-sugaku-r4=<worktree> <id ...>` を実行し、
   修正画面に `data/<id>.json`・`data/index.json`・`img/<id>/s*.webp` を publish_files（patch）で上書きする（`/home/claude/ed` に前回の data/index.json がなければ、アーティファクトから読みこむか全部作り直す）。
7. 反映できた修正は db_write の merge で `status: "applied", appliedAt: 日時` にする（依頼も対応したら applied）。
8. 先生に「何件反映・どのページ・NG とその理由」を短く報告。
