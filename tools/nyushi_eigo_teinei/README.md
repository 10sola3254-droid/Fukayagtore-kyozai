# 公立入試 英語「とてもていねいな解説」（やさしい解説ボタン、2026-12-09〜）

ひろ先生の依頼：英語が10点の生徒でもわかる・解けるようになる解説。今のくわしい解説（r6）は残し、Gトレで［問題｜解説｜やさしい解説］にする。

## 形（数学のとてもていねいな解説と同じ流れを英語に合わせたもの）
- 表紙：英語が苦手な人の5つのルール＋点のとりやすい順（★★★）
- 大問のはじめ：何の話か（日本語）＋問題の一覧（とりやすさ★）＋本文の地図（段落ごとの日本語1行）
- 1問：問題 → この問題でやること → 使う道具（目じるしの言葉・文の形） → 最初の一手 → ステップ → 答え（答案の書き方） → ここで間違える
- 本文は全部訳さない。答えに必要な1〜2文だけを、かたまりごとに下に意味（`wg`）。リスニングは上にカタカナ。
- 「どこを読むか」は段落の地図（`pmap`）で光らせる。書く問題は語数のマス（`boxes`）。

## 作り方
```
python3 build.py y2026g ../../public/materials/nyushi-2026-eigo-teinei.pdf
python3 ../compress_pdfs.py ../../public/materials/nyushi-2026-eigo-teinei.pdf
python3 daimon_eigo.py ../../public/materials/nyushi-2026-eigo-teinei.pdf   # .daimon.json（pages と marks）
```
- tk.py … 部品と CSS。y2026g/cover.py（表紙・TITLE）、d1.py〜d5.py（CARDS）。
- 年度・種類のフォルダ：y2026g・y2026s・y2025g・y2025s・y2024g・y2024s（g＝学力検査、s＝学校選択）。出力は nyushi-YYYY-eigo-teinei.pdf／nyushi-YYYY-eigo-sentaku-teinei.pdf。
- 学校選択の大問1は学力検査の d1 をもとに No.6・No.7 だけ差しかえ。学校選択の長文が学力と同じ会話のとき（2025s 大問2・2024s 大問2）は、学力のカードを exec で読みこんで番号だけかえて使う。
- 中身（答え・本文）は tools/nyushi_eigo_r6 の同じ年度のファイルと問題PDFで確かめて書く。表紙は tk.cover()。
- 絵は ../nyushi_eigo_r6/imgs を使う。
- render.js … playwright（/opt/node-tools）＋ /usr/bin/google-chrome。フォント BIZ UDPGothic を OS に入れておく（nyushi_eigo_r6/README.md）。
