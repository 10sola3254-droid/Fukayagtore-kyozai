# リスニング台本のカタカナを「実際に聞こえる音」に（2026-12-20 先生の指示）

- like it →「ライキッ」のように、つながる・消える・変わる音をカタカナにし、その語に薄いブルーのマーカー（`span.lk`、色は CSS 変数 `--lk`）。黄色は答えの根拠なので使わない。
- 読みは `data_YYYY.py`（1文＝英語と1語ずつのカタカナ、`[ ]` の語がマーカー）。学力検査・学校選択は同じ台本なので両方に入る。
  - 2026 は手で書いた。2021〜2025 は `gen.py` の自動下書き（つながる・t/d が消える・-ing の g・t/d/s/z＋you・母音の間の t がラ行・よく出る語の表 WORD）を目で見て確かめたもの。直すときは data を手で書きかえる（gen.py をもう一度かけると上書きされる）。
- 入れ方：
  ```
  python3 tools/listen_kana/apply.py data_2026 public/listen/nyushi-2026-eigo.html public/listen/nyushi-2026-sentaku-listening.html
  python3 tools/listen_kana/apply.py data_2025 public/listen/nyushi-2025-eigo.html public/listen/nyushi-2025-sentaku-listening.html
  python3 tools/listen_kana/apply.py data_2024 public/listen/nyushi-2024-eigo.html public/listen/nyushi-2024-sentaku-listening.html
  ```
  何度かけても同じ。データにない英文は ⚠ で出る。
- 2021〜2023 は Gトレではなく講師アプリの過去問ページ（artifact ef9c4220…）の `listen/kako-YYYY-{gakuryoku,sentaku}-listening.html`。read_file で取り出して apply.py data_YYYY をかけ、publish_files で同じパスに戻す。
- 下書きの作り方：`python3 tools/listen_kana/gen.py data_2027 ページ1.html [ページ2.html]`
