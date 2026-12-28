# 本庄東高校 英語「1問ずつ学習」（タブレット用）

`public/study/honjo-年-回-eigo.html`（8回分。2023〜2026）を作る。画面は東京農大三と共通の `public/study/study.js`・`study.css`、本庄東だけの見た目は `lv-honjo.css`（自動生成）。

```
cd tools/honjo_study && python3 build.py 2026_1     # 1回分
python3 build.py all                                # 8回分
python3 ../honjo_mondai/register.py                 # materials.json に登録（📱ボタンは自動で出る）
```

- もとのデータ：解説＝`tools/honjo_eigo/y{key}`、もっとくわしい解説＝`tools/honjo_eigo_teinei/y{key}`。答えは `ans.py`（照合ずみ）と自動で照らす。ちがえば止まる。
- 手で書く所＝`data/y{key}.py`：`DS`（本番が書く問題を4択にするときの、まちがいの選択肢）、`OS`（並べかえの英文のスラッシュ訳）、`W`（大問3〜5の単語）、`CHK`（熟語・連語／文法のチェッカー）、`EX`（単語の例文を手で決めるとき。同じつづりで意味がちがう語など）。
- 問題の形（`q.t`）：なし＝選ぶ、`m`＝2つ選ぶ、`o`＝並べかえ（タップ）、`s`＝英作文（答えの例を見て自分で ⭕🤔❌）。
- 発音カタカナがない語は `⚠` で出る → `tools/honjo_eigo_teinei/kana.txt` に足す。
- study.js・study.css を直したら、build.py の `v` を1つ上げて作り直す（農大三は `tools/nousan_study/build.py`）。農大三のページも動くか確かめる。
- 文法のまちがいの選択肢は、入れると文として成り立たないものだけ（または日本語で答えが1つに決まるもの）にする。
