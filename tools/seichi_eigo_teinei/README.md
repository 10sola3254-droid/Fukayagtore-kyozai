# 正智深谷 英語「とてもていねいな解説」（やさしい解説ボタン、2026-12-09〜）

ひろ先生の依頼：公立 英語「とてもていねいな解説」（tools/nyushi_eigo_teinei）と同じ形で、正智深谷 2023〜2026 第1回・第2回の英語8冊。今のくわしい解説（r6）は残し、Gトレで［問題｜解説｜やさしい解説］にする。

## しくみ
- 中身は `r6data/`（r6 くわしい解説のデータ。学校の解答と照合ずみ）。`shim.py` が r6 の部品を「データ」として読み、`conv.py` が公立の形（問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ → 答え → ここで間違える）に組みかえる。部品と見た目は `../nyushi_eigo_teinei/tk.py`、追加の CSS と表紙は `cover.py`。
- 大問ごとの「何の話？」は `extra/y年_回.py` の STORY。1問ごとに直したいときは OV（例 `OV = {"E": {3: {"first": "…", "why": "…", "miss": ["…"]}}}`）。
- 長文は本文を全部のせず、答えの手がかりの文（r6 の [[n:…]] の印）だけをかたまりごとに意味つきで出す。段落の地図で読む場所を光らせる。

## 作り方
```
python3 build.py y2026_1 ../../public/materials/seichi-2026-1-eigo-teinei.pdf
python3 ../compress_pdfs.py ../../public/materials/seichi-2026-1-eigo-teinei.pdf
python3 daimon_teinei.py ../../public/materials/seichi-2026-1-eigo-teinei.pdf     # やさしい解説の大問・小問の位置
```
- フォント BIZ UDPGothic を OS に入れておく（~/.fonts）。playwright は /opt/node-tools。

## 問題 ⇔ 解説 ⇔ やさしい解説 で同じ小問へ
- 問題用紙（スキャン）の位置：`mondai_marks_manual.py`（ページを見て書いた位置。2026第1回は `mondai_marks.py` の OCR 結果）。`python3 mondai_marks_manual.py` で7冊の `seichi-年-回-eigo-mondai.daimon.json` を書く（keep: true）。
- r6 くわしい解説の位置：`r6_marks.py`。
- 小問の番号は r6 のカード番号（会話文は空所の番号 13〜17 など）で、3つのPDFでそろえてある。
- **tools/make_shomon_map.py を正智英語に使わない**（問題用紙の marks を上書きする）。
