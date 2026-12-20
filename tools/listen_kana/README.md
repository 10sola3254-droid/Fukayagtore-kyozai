# リスニング台本のカタカナを「実際に聞こえる音」に（2026-12-20 先生の指示）

- like it →「ライキッ」のように、つながる・消える・変わる音をカタカナにし、その語に薄いブルーのマーカー（`span.lk`、色は CSS 変数 `--lk`）。黄色は答えの根拠なので使わない。
- 読みは `data_2026.py`（1文＝英語と1語ずつのカタカナ、`[ ]` の語がマーカー）。学力検査・学校選択は同じ台本なので両方に入る。
- `python3 tools/listen_kana/apply.py public/listen/nyushi-2026-eigo.html public/listen/nyushi-2026-sentaku-listening.html`（何度かけても同じ。データにない英文は ⚠ で出る）
- ほかの年度は data_YYYY.py を作り、apply.py の load_data の名前を変えてかける。
