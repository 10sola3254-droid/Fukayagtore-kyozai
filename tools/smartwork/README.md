# 数学スマートワーク（中2・Section 56〜93）

定期試験対策 →「中2 ○○中」→ 📁数学スマートワーク。1単元（Section）＝問題2ページ ＋ くわしい解説。

| ファイル | 役目 |
|---|---|
| `marks.py` | 問題番号の位置（110dpi）・単元名・ページ番号。番号を直すときはここだけ |
| `make_mondai.py 元.pdf ../../public/materials [--check 画像フォルダ]` | スキャン（1見開き2ページ×38）→ `smart2-NN-mondai.pdf` ＋ `.daimon.json` |
| `src/c1.py`〜`c6.py` | 解説の中身（56–60／61–65／66–70／71–79／80–85／86–93） |
| `src/lib.py` | 解説の部品（図・証明・樹形図・さいころ・四分位数・CSS） |
| `src/build.py ../../../public/materials [--all 全部版.pdf] [NN …]` | 解説PDF（Section別。`smart2-NN-kaisetsu-r2.pdf`）＋ `.daimon.json`。`src/` の中で実行。Chrome・BIZ UDPゴシック・playwright が必要 |
| `register.py` | materials.json に学校ごとのテスト範囲で登録（古い登録は入れかえ） |

- 実行後に「注意」が出たら、その Section を画像で見る。`右はみ出し 1` ていどは問題なし。
- 問題と解説の `.daimon.json` は、(大問, 小問) の組が必ず同じになる（どの番号からも飛べる）。

## もっとやさしい解説（2026-12-20：くわしい解説でもわからない生徒用）

- `cd src && python3 build.py 出力フォルダ --easy [--all 全部版.pdf] [NN …]` → `smart2-NN-yasashii.pdf` ＋ `.daimon.json`。中身は同じ c1〜c6.py から `ez.py` が組みかえる（答えは必ずくわしい解説と同じになる）。
- 形：きかれていること → 考え方（たとえ）→ ことばカード（絵つき）→ コマ送り（1コマ＝1つのこと＋図）→ 答え → ひとことまとめ。
  - 証明：ゴール → 2つの三角形に色 → 等しいところを1コマに1つ（わけをやさしい言葉で）→ 合同条件カード → 証明を書く → ゴール。
  - 角度：わかった角を1コマに1つずつ図に書きこむ。＋−×が2つ以上の式は「計算の順番」を番号つきで出す。
  - さいころ：表をかく → 数を書く → 赤〇 → 分数。樹形図：1つ目 → 枝をのばす → 赤〇 → 分数（約分のしかたも出す）。
- Section ごとの「やさしく言うと・きかれていること・ひとことまとめ」は `ez.py` の `SEC`、ことばカードは `WORDS`。

## 中1（Section 64〜102：平面図形・空間図形・データの活用。2026-12-21 追加）

同じツールを、環境変数 `SMART_SET=1` をつけて動かす（つけなければ中2）。ファイル名は `smart1-NN-…`。

| ファイル | 役目 |
|---|---|
| `marks1.py` | 中1の問題番号の位置（110dpi・ページ全体の画像の px）・単元名・ページ番号 |
| `SMART_SET=1 python3 make_mondai.py 元.pdf ../../public/materials` | スキャン（1見開き2ページ×39）→ `smart1-NN-mondai.pdf` ＋ `.daimon.json` |
| `src/k1.py`〜`k5.py` | 解説の中身（64–72 作図／73–80 対称・おうぎ形・移動／81–89 立体・表面積と体積／90–96 位置関係・多面体・投影図・切り口／97–102 データ） |
| `src/d1.py` | 中1の図の部品：平面の図（`fit` `ln` `pg` `arc` `dim`）、方眼 `Gd`、立体の見取図 `Sol`・`solid`（見えない辺は自動で点線）、`cyl` `cone` `ball`、表 `tbl`、ヒストグラム `hist`、コマ `komas`、作図のコマ送り `cq`（`tools/math_teiki/koma.py` を使う）、問題 `Q`（`ask=` きかれていること・`kg=` 考え方・`tip=` ひとことまとめ） |
| `src/ez1.py` | やさしい解説の言葉：Section ごとの `SEC1`、ことばカード `WORDS1` |
| `cd src && SMART_SET=1 python3 build.py 出力フォルダ [--easy] [--all 全部.pdf] [NN …]` | `smart1-NN-kaisetsu.pdf`／`--easy` で `smart1-NN-yasashii.pdf` ＋ `.daimon.json` |
| `src/vz.py` | 中1 やさしい解説：計算の「わけ」を目で見せる図。円の分け図 `pie`、テープ図 `tape`、円周 `circL`・円の面積 `circS`、てんびん `bal` `balstep`、絵の式 `oprow`、マス目 `gridrect`、長方形の半分 `halfrect`、板を積む `layers` `cyl_layers`、柱の中の錐 `pyr_in` `cone_in`、人数の点 `dots`、帯 `stackbar` `cumbar`、100マス `grid100`、数直線 `numline`、ならす `levelbars`、割合の帯 `propbars`、近づくようす `trend` |
| `src/kv.py` | 中1 やさしい解説：表面積・体積（86〜89）のコマ（1コマ＝1つの計算＋そのわけの図） |
| `SMART_SET=1 python3 register.py` | 中1の各学校に登録。数学の最初の教材が 5章-1〜5 → 64〜102、5章-6〜8（移動）→ 66〜、5章-9〜（作図）→ 66〜77・81〜 |

- 解説は1つの内容（k1〜k5）から2種類できる：`step()`／`komas()` が、くわしい解説では横ならびのステップ、やさしい解説では1コマずつの大きな図になる。作図は手順の数だけコマが出る。
- 計算の答えは、内容ファイルの中で `assert` して、解答と合わないとビルドが止まる（76・77・86〜89・97〜102）。
- 割り算は `F(a, b)`（＝`{{a|b}}`）で縦の分数にする。`<<…>>`（緑のメモ）の最後を分数で終わらせない。
- **中2のやさしい解説も同じ**（2026-12-22。`smart2-NN-yasashii-r2.pdf`）：図の部品は `src/ez.py` の `fracfig`（マスに色・約分は青わく）・`numtree`（樹形図の右はしに番号）・`gyfig`（逆：前と後ろを入れかえる）・`bal` `balstep`（てんびん）・`jump`（数直線を動く）・`bfig`（①②③の番号札つきの図）。`proof`・`pj`・`cg`・`gy`・`frac_koma` は自動で図が入る。c1〜c6.py の `step()` には `E(図)`（やさしい解説だけ）を4つ目に渡す。
- **中1のやさしい解説は、すべてのコマ（ステップ）に図を入れる**（2026-12-22 先生の指示：ステップごとに図、計算の理由が目で見てわかるように）。ファイル名は `smart1-NN-yasashii-r2.pdf`。
  - 1コマ＝1つの計算。計算のコマには、その「わけ」の図を付ける：おうぎ形＝円を分けた何こ分（`pie`）と、円周・円の面積を分けたテープ図（`tape`）／三角形＝長方形の半分／長方形＝1cm² のマス／表面積＝面の絵をたす（`oprow`）／体積＝底面の板を積む（`layers`）／錐＝同じ底面・高さの柱の3分の1／球＝同じ半径の円4つ分・1辺が半径の立方体／方程式＝てんびん／相対度数＝人数の点／累積＝帯／階級値＝数直線のまん中／平均＝柱をならす。
  - くわしい解説と同じ k1〜k5.py の中で、`EZ()`・`E(やさしい解説だけ, くわしい解説だけ)`・`zz(キー, ふつうのコマ)`（k5.py）で分ける。**くわしい解説の中身は変えない**（作り直したら、前の PDF と `pdftotext` でくらべる）。
  - `build.py --easy` は、図のないコマ・コマからはみ出した図・図と文の重なりがあると「注意」に出す。「注意なし」になるまで直す。
  - やさしい解説のコマの中の図は 1.25倍で表示（`ez.py` の `.kf svg.fig{zoom:1.25}`。作図のコマ送りは `d1.kscene` で元の大きさにもどしてある）。
- アプリ：Section の番号が中2と重なるので、単元の見出し（グループ名）は `app.js` の `SMART_GROUPS1`（フォルダが「中1 …」のとき）。
- 元のスキャンは、Section 64 の左ページ（学習ページ）の左はしが切れている（元の写真のまま）。

## 学校ワーク（2026-12-22 先生の指示：各中学の数学・学校ワークにも、くわしい解説とステップごとに図の入ったやさしい解説）

ワークごとに名前（kami2 など）を付け、`SMART_SET=名前` で動かす。
- `wk_名前.py`：学校（SCHOOLS）・単元（UNITS：番号「章-番号」、題名、元PDFのページ、大問と小問の位置。座標は幅760pxのページ画像）。大問の名前は A1・B2・C3・問1 など。
- `src/w_名前.py`：解説の中身。`big(大問の順番, 名前, 題, ひとことまとめ, 考え方)` で大問を始める。共通部品は `src/wb.py`（`cq` 何通り・`pq` `nq` 確率・`quarts` 四分位数・`bx` `vbox` 箱ひげ図・`hist`）と、スマートワークの c5・c6・vz。
- 作る順：`python3 make_work.py 出力 [確認画像]` → `python3 src/build.py 出力`（くわしい）→ `python3 src/build.py 出力 --easy`（やさしい。「注意なし」まで直す）→ public/materials へコピー → `python3 register_work.py`（全ワークを登録）。
- できるファイル：`work-名前-章-番号-mondai / kaisetsu / yasashii.pdf` と `.daimon.json`。
- 解答が付いていないワークなので、答えは自分で解き、数え上げ・計算を中身のコードで検算する（`chk`）。
- 同じワークの学校：上柴中2年＝江南中2年（6・7章）、岡部中1年＝幡羅中1年（5〜7章）。
- 図形・証明の単元は共通部品 `src/gb.py`（`kk` 仮定と結論・`aq` 角度を1つずつ書きこむ・`fin` 証明のおわりの文）と lib の `proof`。見本は `w_kounan2.py`。表で数える確率は wb の `sq`（もどさない perm・同時 comb・もどす rep）。
- `build.py` は、解説と問題ページの番号が1つでもちがうと「番号がちがう」と出す。元PDFに回転がついていても `make_work.py` が直す。

## 理科の学校ワーク（SMART_SET=r1a など。2026-12-22）

- 入口 `wk_<名>.py`（単元表・学校）→ 中身 `src/w_<名>.py`。1問＝1行：`i(番号, x, y, 答え, なぜ, 図, やさしい言葉, xl=, xr=, b=)`。x・y は**幅760pxのページ画像**での番号の左はし・文字の行のまん中、xl・xr・b は問題文を切り出す左右・下のはし。答えだけ書くと、言葉の辞書（`kc.py` 中1・`kt.py` 天気・`kd.py` 電気）から説明と図が入る。
- `unit(はじめのページ, 題名, S(ページ…), 'p.○', ポイント)` → `D(大問, ページ, x, y, 題名, xr, b, col)` → `i(...)`。計算は `st=[(見出し, 文, 図)…]`（電気は `sR sI sV sW sJ`）。割り算は `{{上|下}}`、赤い字は `[[ ]]`、太字は `** **`。
- 図：`rg.py`（共通・中1）、`rt.py`（天気）、`rd.py`（電気。`units` は rk と名前が重なるので最後に rd から入れ直す）。
- 同じワークを別の学校が使うとき：位置だけ `src/remap.py` で移す（`wk_r2f.py`・`wk_r2g.py`）。一部だけ同じときは `src/bt.py` の `bank`／`use`。
- 手順：`SMART_SET=<名> python3 src/build.py 出力`（`--easy` も）→「注意なし」→ `make_work.py 出力 [確認画像の場所]` で番号の位置を目で確認 → PDFと .daimon.json を `public/materials` へ → `register_work.py` → 390px でジャンプを確認 → `sw.js` の版を1つ上げて push。
- 1単元は小問25こくらいまで（多いと上の帯からはみ出す）。

## GKT学力アップ問題集・冬休み課題（2026-12-23）

- `SMART_SET=gkt2s`（GKT 中2 数学）・`gkt2k`（GKT 中2 国語）・`r2l`（川本中2年 理科 冬休み課題）。`wk_*.py` の `BOOK` がフォルダ名・種類のタブになる。`EASY = False` なら、やさしい解説を登録しない。
- 元のスキャン → `python3 gkt_prep.py math|koku|rika 元.pdf ../../public/materials`（窓と座標は `src/gktw.py`）→ `make_work.py` → `build.py`（`--easy`）→ `register_work.py`。
- 国語の部品は `w_gkt2k.py`：`U`（大問）`Q`（1問）`S`（ステップ）`opt`（選択肢の○×）`cond`（条件チェック）`kata`（書き方の型）`alt`（ほかの答えの例）`ev`（本文の根拠）。`==…==` は薄い黄色のマーカー、`__…__` は型の下線。

## 社会の学校ワーク（SMART_SET=g2k・h2k など。2026-12-23）

- **地理** `g2k`（中2 上柴中 p.28〜80。くわしい解説＋やさしい解説）：中身 `src/w_g2k.py`、辞書 `src/kg.py`、図 `src/sg.py`（日本地図 mp は `src/jp.json`＝jpn-atlas（BSD-3）の県の形から作成。流れ ef・比較 cp・年表 tl・帯 obi・雨温図 uon など）。答えはワークの解答と照合ずみ。
- **歴史**（くわしい解説だけ。`wk_*.py` の `EASY = False`）：`h2k` 中2上柴中・`h2m` 三尻中・`h2e` 江南中・`h2w` 川本中・`h1h` 中1幡羅中。部品は `src/hk.py`、近世・近代の言葉の説明は `src/kh.py`（全校で共通）、古代・中世は `src/w_h1h.py` の中。答えが辞書の言葉なら、説明は自動で入る。
  - 座標は**幅860pxのページ画像**で書く（HD＝大問、COL＝等間隔の番号、QQ＝(1)(2)…、SQ＝ちらばる番号）。
  - 辞書の説明が問題の時代に合わないとき（「長崎」「ドイツ」など、何度も出る言葉）は、`答え＝＝説明` で上書きする。
  - 答えの照合：h2k はワークの解答と照合ずみ。**h2m・h2e・h2w・h1h はワークに解答がないため自分で解いたもの**。解答が手に入ったら照合する。
  - 上柴中2年の7章・まとめ（p.76〜104）は、問題だけのページがアプリにないので未作成。
- **ふりがな** `src/sr.py`：小学校で習わない・むずかしい漢字に自動でつける。読みは `src/sr_dic.txt`（言葉 読み）が優先、ない言葉は fugashi。人名・地名・歴史の言葉は必ず辞書に入れる。
- 作る：`SMART_SET=h2e python3 make_work.py 出力` → `src/build.py 出力`（地理は `--easy` も）→「注意なし」→ `public/materials/` へ → `register_work.py`。必要：fugashi・unidic-lite。

## 国語の学校ワーク（中2。2026-12-23）

- `wk_k2y.py`＝よくわかる国語の学習2（上柴・幡羅・藤沢・明戸・南・川本・三尻。答えはワークの解答と照合ずみ）、`wk_k2h.py`＝江南中のワーク（答えは自分で解いたもの）。中身は `src/dk2y1〜3.py`・`src/dk2h.py`、形の説明は `src/kk.py` のはじめ。
- 根拠は `V 教科書のページ|本文==マーカー==`。同じデータから、解説の「教科書の根拠」と、教科書画像のマーカー・番号札の両方を作る。
- 順番：
  1. `SMART_SET=k2y python3 make_work.py 出力`（問題）
  2. `SMART_SET=k2y python3 src/build.py 出力`（くわしい解説。「注意なし」にする）
  3. `python3 src/kk_book.py k2y 教科書画像フォルダ 出力 [単元…]`（教科書。画像 `c/NNN.png` と `ocr/NNN.hocr`＝tesseract jpn_vert が必要。リポジトリには入れていない）。`CHKIMG=x.png` を付けると、マーカーの最初と最後の字を切り出した確認画像が出る。合わない所は `FIX` に手で書く。
  4. `python3 src/kk_text.py 教科書画像フォルダ 出力`（マーカーなしの教科書本文）
  5. public/materials へコピーして `python3 register_work.py`、`public/sw.js` の VERSION を上げる。

## 英語スマートワーク（中1 e1・中2 e2。2026-12-23）

1. `python3 eigo_prep.py 1|2 元のスキャン.pdf 出力.pdf`（向き・白さ・余白）→ `python3 eigo_clean.py 1|2 入力 出力`（残った黒いかけら・指。場所は中に書いてある）→ `public/materials/eigo-smart1.pdf`・`eigo-smart2.pdf`（組み立ての元。アプリの一覧には出さない）。
2. `src/e1.txt`・`src/e2.txt` に1行1問で書く（書き方はファイルの先頭と `src/ek.py` の parse）。`@ページ:見出しのy 名前 #型`、本文は `P 英 / 英 = 日 / 日`、日本語・記号の答えは `>答え | わけ`。
3. `python3 eigo_box.py 1|2`：番号の左の□をさがして `src/e1.pos.json` を作り、問題数と照合。合わない大問（△）は `src/e1.fix.json` に手で書く（座標は幅760px）。
4. `python3 src/ekana.py` で全単語の読みを見て、直すものは `src/ekana.txt` に足す。
5. `SMART_SET=e1 python3 src/build.py 出力 [--easy] [単元…]`（「注意なし」「要確認」を見る）→ `SMART_SET=e1 python3 make_work.py 出力 [確認画像]` → `public/materials/` に置く → `python3 register_work.py`。
- 型を足すときは `src/ek.py` に `@g('名前')` の関数を作る（it → わけ, コマの題, 図のHTML）。主語・動詞の形は英文から自動で読む。

## やさしい教科書（中2 国語。2026-12-24）

- `python3 src/ya_book.py 名前 教科書画像フォルダ 出力 [確かめ画像フォルダ]` → `kokugo-yasashii2-名前.pdf`。名前＝merosu・botchan・natsu・gaia・manabu・tanka・buta。
- 中身は `src/ya_名前.py`：`A`＝書きこみ（`Q` 問いと答え・`K` 心情（説明文は筆者の考え）・`R` ポイント・`H` 表現・`G` 語句・`C` 前の続き・`S` 場面の始まり）。本文は `'前後の文==印を付ける所=='` と書く（ページは自動でさがす。`p=` で指定もできる）。`SCENES`＝場面マップ、`SUM`＝ページの一言、`INFO`＝前後のページ（人物・流れ・心情曲線・まとめ・確認テスト）。短歌と豚は、学校ワークのデータ（V）の場所をそのまま使う。
- 確かめ：出力の「△」（本文と合わない所）と「⚠ はみ出し」を直す。確かめ画像フォルダの `ya-名前-chk.png` で、印の最初と最後の字を見る。
- 必要：`/home/claude/fonts/KleeOne-SemiBold.ttf`（google/fonts の ofl/kleeone）と BIZ UDPゴシック。
- 登録は `python3 register_work.py`（`_Y` に作品を足す）。
