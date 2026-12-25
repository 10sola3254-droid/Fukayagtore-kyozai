# 教科書本文チェッカー・本文 問題プリント（定期試験対策 英語［教科書本文］）

2026-12-25 先生の指示：中1・中2の教科書本文で、公立入試英語の「📱演習」のようにタブレットで学習できるチェッカーと、印刷できる問題プリント（並べかえ・指示語・連語・英問英答など）を作る。

もとにするのは、すでにある「本文読みとりガイド」`public/materials/english-honbun-*-sp.pdf`（13冊）。ガイドの英文・訳・発音カタカナ・指示語・答え方・連語・並べかえの注記を読み取って、そこから問題を作る（新しい英文は足さない）。

## できるもの（1単元につき）

| もの | 場所 |
|---|---|
| 本文チェッカー（タブレット） | `public/drill/eigo.html?set=nh2u6`（データ `public/drill/data/nh2u6.js`） |
| 本文 問題プリント（問題＋解答・解説） | `public/materials/english-honbun-2-nh-u6-mondai.pdf` |
| ［問題｜解説］の切りかえ用 | `…-mondai-Q.pdf`・`…-mondai-A.pdf`・それぞれの `.daimon.json`・`…-mondai.sets.json` |

セットの名前：`nh`＝NEW HORIZON、`hwg`＝Here We Go!、次の数字＝学年、`u6`＝Unit 6。

- チェッカー：問題チャレンジ（文法＝基本文の（　）／指示語／並べかえ／連語／英問英答／内容理解）＋覚えるチェッカー（単語・連語・文法）。しくみは公立入試の演習と同じ `eigo.html`（`D.kind === "honbun"` のとき「大問」を「Part」に読みかえる）。答え・解説には英語の1語ずつに発音カタカナ。
- 問題プリント：Part ごとに本文（下線①＝指示語、〔 〕(A)＝並べかえ、（ ア ）＝連語）→ 問い。最後に「基本文・連語チェック」。解答・解説は問題文を再掲し、答えは赤、STEP、かたまりカード、英文の上に発音カタカナ。各ページの下にページ番号。
- アプリでは［問題｜解説］と番号（P1 問1 …）のボタンが出て、同じ番号へ飛ぶ（理科17と同じ `.sets.json` の `"of"` のしくみ）。

## 作り方

```
cd tools/honbun_drill
python3 parse.py            # 本文ガイドPDF → raw/*.json（pip install pymupdf）
python3 model.py            # 読み取りの確認（⚠ が出たら ov.py を直す）
python3 mkdrill.py          # → public/drill/data/<セット>.js（pip install cmudict）
python3 check.py            # 検品：全問を本文と照合。「まちがい 0」にする
python3 mkprint.py          # → public/materials/english-honbun-…-mondai*.pdf
python3 mkguide.py          # Part ごとの本文ガイド（…-u5-1-sp.pdf）
python3 mkprint.py --parts  # Part ごとの問題プリント（…-u5-1-mondai.pdf）
python3 ../compress_pdfs.py ../../public/materials/english-honbun-*-mondai*.pdf ../../public/materials/english-honbun-?-*-u*-?-sp.pdf
python3 register.py         # materials.json に登録（本文ガイドのある学校すべて。何回動かしてもよい）
```

- `mkprint.py` は `/home/claude/build`（`npm i puppeteer-core`）と `/home/claude/fonts/BIZUDPGothic-*.ttf` を使う。
- 1単元だけ：`python3 mkdrill.py 2-nh-u6`、`python3 mkprint.py 2-nh-u6`。
- 中身を見る：`python3 rev.py nh2u6`（`python3 rev.py nh2u6 並べかえ,連語` で種類をしぼる）。

## 手で書いてある所（ov.py）

- `S`＝指示語の答えの書き方と、まちがいの選択肢3つ（`None`＝問題にしない）。
- `N`＝日本語で答える問題の答えと、まちがいの選択肢3つ。
- `K`＝基本文の（　）にする語句・まちがいの選択肢3つ・わけ。**まちがいの選択肢は、入れると文として成り立たないものにする**（現在形でも正しい文になる go / watch などは使わない）。
- `W`＝覚えるチェッカーの単語と意味。
- 番号は本文ガイドに出てくる順（指示語・日本語で答える・基本文それぞれ単元の中で1から）。

## 新しい単元を足すとき

1. 本文読みとりガイド `english-honbun-<学年>-<nh|hwg>-u<番号>-sp.pdf` を先に作って materials.json に登録する。
2. `model.py` の `KEYS` に足し、`parse.py` → `model.py` で ⚠ を見ながら `ov.py` に S・N・K・W を書く。
3. 上の「作り方」を順に動かす。

## 決まり

- 文まるごとが（　）になる連語（What's up? など）は、空らんの問題にしない（チェッカーだけ）。
- 並べかえは、本文ガイドのかたまり（意味のまとまり）でならべる。文のはじめの語は小文字にする（I と名前はそのまま）。
- 英問英答：Yes / No は4択、3〜9語の答えは語をならべる、そのほかは4択。
- やさしい解説（別冊）は作っていない。解説は STEP とかたまりカードで1冊にまとめてある。

## Part ごとに分けたもの（U5-1・U5-2 …。2026-12-25 先生の指示）

- 番号と教材名は `parts.py`。チェッカーは同じデータを `&p=番号` で開く（`mkdrill.py` が語ごとに `p`＝出てくる Part を付ける。決まらない語は `PART_HAND`）。
- `mkguide.py` は、もとのガイドの枠（1文ごと）を切り取ってならべ直す。型カードを入れる Part が自動で決まらないときは `PAT` に書く。
- プリントの解説の最後のページがほとんど空になるときは、解説だけ 96〜93% にしてページを減らす。
- ガイドを直したら `parse.py` → `mkdrill.py` → `check.py` → `mkguide.py` → `mkprint.py`・`mkprint.py --parts` → 圧縮 → `register.py`。
