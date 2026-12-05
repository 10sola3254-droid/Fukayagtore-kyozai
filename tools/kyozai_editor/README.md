# 教材の修正画面（くわしい解説PDFの文言をページを見ながら直す）

修正画面（Claude のアーティファクト）は3つある。どれも持ち主だけが開ける。教材の一覧は `materials.py`（`groups` と `EDITORS`）。

| 画面 | slug | 教材 |
|---|---|---|
| **Gトレ 全教材**（2026-12-05 に正智深谷の画面を広げた）<br>https://claude.ai/artifact/2mXUwM5nCknTK8A17J966t | `0e50a648-20eb-4d67-adfc-9b5071594d99` | **Gトレの materials.json にあるPDFすべて**（756冊・約8000ページ）＋正智 数学新版（ブランチ `seichi-sugaku-r4`、Gトレ未反映）。下の「Gトレ 全教材の修正画面」 |
| 東京成徳大深谷<br>https://claude.ai/artifact/MZNeC7d968uSaVL3u2RUkj | `a67be925-4032-48a1-96cc-a1a359ef7004` | 東京成徳大深谷 英語 2022〜2026（v4）・数学 2022〜2025（v3）・国語 2022〜2026（v3） |
| 埼玉県公立入試（公立入試対策プロジェクト）<br>https://claude.ai/artifact/KYzqqqDjas1VaPCJV1GDUk | `963c32ff-8a78-4dec-9e22-bb3daf99c791` | 公立入試 英語2026 くわしい解説・マスタープリント大問2〜5、理科・社会 くわしい解説 2024〜2026（`groups=["koritsu"]`。下の「公立入試の修正画面」） |

どの画面の修正リストかは、頼まれたプロジェクトで決める（公立入試対策プロジェクトで「修正リストを反映して」→ koritsu の画面、深谷Gトレのプロジェクトなら Gトレ 全教材の画面）。
同じ教材が2つの画面に出ていることがある（東京成徳・公立入試の教材は全教材の画面にも出る）。反映するときは、その教材が載っている画面の修正リストをどれも読む。

- 先生は画面で「教材・ページ」を選び、右の修正欄で文言を直して保存する（または「AIで直す」で案を作って採用）。
  直せない所（図・レイアウト・仕様）は「このページへの依頼」に書く。
- 保存した修正はアーティファクトの db（collection `edits`、1件=1文書、`status: "pending"`）にたまる。Gトレにはまだ出ない。
- 東京成徳 英語・数学・国語は東京成徳の画面と全教材の画面の両方に出る。反映するときは**両方の画面の修正リスト**を読む。
- 東京成徳 数学 2026年度（公開中 v4）は元ファイルが見つかっていないので画面に入れていない（`tools/tokyoseitoku_sugaku_v3/README.md`）。マスタープリントも元ファイルがない。

## 2つの直し方（materials.py の mode）
| mode | 教材 | 直し方 |
|---|---|---|
| `src` | 元ファイルがある 73冊（＋ブランチ8冊）：正智深谷 英語・国語（くわしい解説 r4）、東京成徳 英語・数学 v3・国語 v3、公立入試2026 英語（くわしい解説・マスタープリント大問2〜5）、公立入試 理科・社会 くわしい解説（2024〜2026）、英語 定期試験編 24冊、正智 数学新版（ブランチ） | 元ファイルの文字列を書きかえ → build で作り直す（`apply.py`）。作り直しが公開中PDFと全ページ文字一致することを 2026-12-05 に確認済み（英語 定期試験編24冊・正智 英語/国語16冊・東京成徳 英語5冊・公立入試11冊は全冊） |
| `pdf` | それ以外の 691冊（元ファイルがリポジトリにない：数学・英語受験編・理科要点・北辰・公立/私立入試の多く・入試問題PDFなど） | PDFの文字を1行ずつ直接書きかえる（`pdfedit.py`）。行の文字だけ消して、同じ位置・大きさ・色で書き直す。元のフォントに文字がなければ BIZ UDPゴシック／明朝。1行に入りきらないと80%まで小さくし、それでも無理ならNG。縦書き・回転ページ・重なった行は書きかえない（依頼欄へ） |

- 正智深谷の「解き直しプリント（-r3-tnNN）」と数学 r3 くわしい解説は、今の元ファイル（tools/seichi/*.py）から作るとページ数が変わる（中身が新しくなっている）ので `pdf` で直す。
- 公立入試2026 英語「学校選択 くわしい解説」は元ファイルの出力と一致しないので `pdf` で直す。

## しくみ
- `pdfedit.py` … 元ファイルのないPDFを1行ずつ取り出す・書きかえる（上の「2つの直し方」）。
- `extract.py` … 元ファイルから「文章のかたまり」を取り出し、ファイル・行・元の文字列を記録。PDFのページの文字と照らして、どのページに出ているか・ページ上の位置を調べる。ページ画像（10ページずつ縦につないだ WebP）も作る。
  - Python の元ファイル（英語・数学）：文字列リテラルを ast で読み、ブロックのタグ（div・td・br など）で区切る。
  - 行ごとのテキスト原稿（東京成徳 国語 `content/YEAR.txt`）：`txtsrc.py`。1行＝命令＋文章、`|` `;;` `::` `→` `||` で区切った部分を1つずつ。`INCLUDE` 先（本文）もその場所に入る。
- `apply.py` … 1件の修正を元ファイルに書きこむ（行の近くで元の文字列がちょうど1回出てくる所だけ。Python はエスケープを合わせて文法チェック、テキスト原稿は区切り記号が増減する修正を断る）。
- `reflect.py` … 修正リストを全部書きこみ → 該当教材を作り直し（同じファイルを使う教材も全部） → 変わったページを調べる。`--publish` で Gトレ（public/materials）の PDF を別名（`-e1`, `-e2` …）で差しかえ、materials.json を書きかえ、古いPDFを消す。
- 作り直しで今の公開PDFと同じものができることは 2026-12-05 に確認済み（東京成徳：英語5・数学4・国語5 の全14冊、全ページの文字が一致。正智深谷：各教科1冊）。
  ためしに1か所直して作り直すと、そのページだけ変わることも確認済み（東京成徳 英・数・国 各1冊。ためしの修正は元に戻した）。

## 「修正リストを反映して」と頼まれたときの手順（Claude 向け）
1. 準備: リポジトリを main で用意。正智の数学があれば `git worktree add ../sugaku origin/seichi-sugaku-r4`。
   `pip install weasyprint pymupdf matplotlib pillow`、フォント BIZ UDPGothic / BIZ UDPMincho（google/fonts の ofl/bizudpgothic, ofl/bizudpmincho の ttf を ~/.fonts へ、`fc-cache -f`）。
   正智の数学は `npm install --prefix /home/claude/mj mathjax-full@3`。東京成徳の数学は `cd tools/tokyoseitoku_sugaku_v3 && npm install`（KaTeX。Node 22・Playwright・Google Chrome も要る）。
2. どちらの画面の修正か確かめ、db_query（slug は上の表、collection `edits`、where status == "pending"）で修正リストを読み、そのまま JSON 配列で `/tmp/edits.json` に保存（2つの画面を反映するときは別々のファイルにして順に実行）。
3. kind="request"（自由な依頼）があれば、先に内容を読んで元ファイル・parts.py / render.py / engine.py などを手で直す（仕様が大きく変わるものは先生に確認）。
4. `python3 tools/kyozai_editor/reflect.py /tmp/edits.json --root main=<repo> [--root seichi-sugaku-r4=<worktree>] --publish --report /tmp/rep.json`
   - NG の修正は直さずに理由を先生に伝える。ページ数が増えた・変わったページが多すぎる場合は、PDF を見て確かめる。
5. main に commit・push（Cloudflare が自動で公開）。push の前に `git status` で、関係ない教材（とくに東京成徳の他教科・他年度）が消えたり古い版に戻ったりしていないか確かめる。正智の数学はブランチ `seichi-sugaku-r4` に commit・push（Gトレには出さない）。
6. 作り直した教材だけデータと画像を作り直す。
   東京成徳の画面: `python3 tools/kyozai_editor/extract.py /home/claude/ed_ts --root main=<repo> <id ...>`
   正智の画面: `python3 tools/kyozai_editor/extract.py /home/claude/ed --root main=<repo> --root seichi-sugaku-r4=<worktree> <id ...>`
   公立入試の画面: `python3 tools/kyozai_editor/extract.py /home/claude/ed_koritsu --root main=<repo> <id ...>`（下の「公立入試の修正画面」）
   修正画面に `data/<id>.json`・`data/index.json`・`img/<id>/s*.webp` を publish_files（patch）で上書きする。出力先に前回の data/index.json がなければ、先にアーティファクトから data/index.json を読みこむか、`--group tokyoseitoku`（または seichi）で全部作り直す。
7. 反映できた修正は db_write の merge で `status: "applied", appliedAt: 日時` にする（依頼も対応したら applied）。
8. 先生に「何件反映・どのページ・NG とその理由」を短く報告。


## Gトレ 全教材の修正画面（2026-12-05）
- 先生は「教科 → まとまり（フォルダ・単元）→ 教材 → ページ」を選ぶ（上の検索欄でもさがせる）。右に修正欄、「AIで直す」「このページをまとめてAIで見直す」、「このページへの依頼」。上に「元ファイルから作り直す教材／PDFを直接直す教材」と出る。
- 保存は db（collection `edits`）。`kind` は `text`（元ファイル）・`pdf`（PDFの1行。`page`・`bb`（行の位置 pt）・`o`・`n`）・`request`（依頼）。
- 反映：上の手順の 2〜5（slug は `0e50a648-…`）。`reflect.py` が `pdf` の修正も書きこむ（同名の .json・.sets.json も引きつぎ、文字の変わったページがない教材は公開しない）。
  準備は直す教材の種類に必要なものだけ（`pdf` の教材だけなら pymupdf と ~/.fonts の BIZ UDPゴシック・明朝だけ。英語 定期試験編は `pip install playwright && python3 -m playwright install chromium`）。
- 画面の更新：`python3 tools/kyozai_editor/extract.py /home/claude/ed --root main=<repo> --gtore <作り直した教材の id ...>`
  - その教材が入っている pack（全部で48。id で決まる）のデータ `pack/p<k>.json` と、ページ画像 `img/a<k>-<j>.webp`（24ページずつ・64dpi）と `data/index.json` を作り直す（pack の他の教材のデータは自動で作る）。最後の行に「pack: p3 p17 …」と出る。
  - publish_files（patch）で `pack/p<k>.json`・`img/a<k>-*.webp`・`data/index.json` を上書き（その前に list_files。画像の枚数がへったら、余った `img/a<k>-<j>.webp` は remove に）。
  - アーティファクトは「512ファイル・合計256MBまで」。2026-12-05 時点で 440ファイル・約235MB。入らなくなったら extract.py の CW・CH（64dpi）や QA（画質40）を下げて `--gtore --all` で全部作り直す。1回の publish は 256ファイル・64MBまで。
  - 正智 数学新版（ブランチ）だけは前の形（`data/<id>.json`・`img/<id>/s*.webp`）。
- 新しい教材をGトレに入れたら、`--gtore <id>` で画面にも出る（id は PDF名から `.pdf` と `-eN` をとったもの）。元ファイルから作る教材は `materials.py` に足し、作り直しが公開中PDFと一致するか確かめる。
- PDFの名前が `-eN` に変わると、生徒がその教材に書きこんだペンの書きこみ（端末に保存）は新しいPDFでは出なくなる。

## 公立入試の修正画面（2026-12-05 追加）
- 載せている教材（元ファイルがリポジトリにあるものだけ・11冊。作り直すと公開中のPDFと全ページの文字が一致することを 2026-12-05 に確認）:
  - 英語2026（学力検査）くわしい解説・マスタープリント大問2〜5 … `tools/nyushi_eigo2026`（d1〜d5.py。d2〜d5 は解説とマスタープリントの両方に出るので、直すと両方作り直す）
  - 理科 くわしい解説 2024・2025・2026 … `tools/nyushi_rika_kaisetsu`（y20XX.py の `Q(...)` の f文字列。Chrome headless）
  - 社会 くわしい解説 2024・2025・2026 … `tools/nyushi_shakai_kaisetsu`（a2X.py の `QS`。`**太字**` `==マーカー==` `[事]` `[推]` の記号はそのまま元ファイルに入る）
- それ以外（2024・2025の英語・国語・数学、2026の国語・数学、マスタープリントの多く）は PDF しかなく、この画面では直せない（一覧はプロジェクトの「教材の修正画面/元ファイルがない教材.md」）。元ファイルを repo に入れて `materials.py` に足せば載せられる。
- 準備（上の1に加えて）:
  - 理科: `npm i @fontsource/biz-udpgothic` して `tools/nyushi_rika_kaisetsu/README.md` のとおり `font/` を作る。`google-chrome` が要る。
  - 社会: BIZ UDPゴシックの ttf を `/tmp/fonts/BIZUDPGothic-400.ttf`・`-700.ttf` に置く（google/fonts の BIZUDPGothic-Regular/Bold.ttf をこの名前でコピー）。
  - 英語: `~/.fonts` の BIZ UDPGothic と matplotlib。
- 反映: `python3 tools/kyozai_editor/reflect.py /tmp/edits.json --root main=<repo> --publish --report /tmp/rep.json`
  （公開PDFは `-r6-e1.pdf` のように別名になり、materials.json も書きかわる。社会は巻末の「自力で確認」答え一覧のページも変わるのがふつう）
- 画面の更新: `python3 tools/kyozai_editor/extract.py /home/claude/ed_koritsu --root main=<repo> --group koritsu`（または作り直した id だけ）→ 公立入試の画面に `data/<id>.json`・`data/index.json`・`img/<id>/s*.webp` を publish_files（patch）。
  `/home/claude/ed_koritsu/data/index.json` がないときは、id を指定せず `--group koritsu` で全部作る（index.json に公立入試の教材だけが入る）。
- 2026-12-05 のためし: 理科2026 p5・社会2025 p8・英語マスタープリント大問3 p4 に1か所ずつ書きこんで作り直し → 変わったのはそのページだけ（社会は巻末の答え一覧 p38 も）。ためしは元に戻した。
