# 数学スマートワーク（中2・Section 56〜93）

定期試験対策 →「中2 ○○中」→ 📁数学スマートワーク。1単元（Section）＝問題2ページ ＋ くわしい解説。

| ファイル | 役目 |
|---|---|
| `marks.py` | 問題番号の位置（110dpi）・単元名・ページ番号。番号を直すときはここだけ |
| `make_mondai.py 元.pdf ../../public/materials [--check 画像フォルダ]` | スキャン（1見開き2ページ×38）→ `smart2-NN-mondai.pdf` ＋ `.daimon.json` |
| `src/c1.py`〜`c6.py` | 解説の中身（56–60／61–65／66–70／71–79／80–85／86–93） |
| `src/lib.py` | 解説の部品（図・証明・樹形図・さいころ・四分位数・CSS） |
| `src/build.py ../../../public/materials [--all 全部版.pdf] [NN …]` | 解説PDF（Section別）＋ `.daimon.json`。`src/` の中で実行。Chrome・BIZ UDPゴシック・playwright が必要 |
| `register.py` | materials.json に学校ごとのテスト範囲で登録（古い登録は入れかえ） |

- 実行後に「注意」が出たら、その Section を画像で見る。`右はみ出し 1` ていどは問題なし。
- 問題と解説の `.daimon.json` は、(大問, 小問) の組が必ず同じになる（どの番号からも飛べる）。
