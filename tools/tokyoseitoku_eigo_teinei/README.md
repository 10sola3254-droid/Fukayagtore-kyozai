# 東京成徳深谷 英語「とてもていねいな解説」（2022〜2026）

2026-12-09 ひろ先生の依頼。見本＝公立2026 英語 学力検査「とてもていねいな解説」（tools/nyushi_eigo_teinei）。
対象＝大問1(1)から解けない生徒。1問＝1カード：問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ（英文を1語ずつ意味つき・地図・表・○×）→ 答え → ここで間違える。
答えは くわしい解説（tools/tokyoseitoku_eigo_r6）と同じ（学校の答え）。配点は公表されていないので書かない。

## 作り方
```
cd tools/tokyoseitoku_eigo_teinei
python3 build.py 2024 /tmp/t24.pdf          # yYYYY/cover.py・d1〜d7.py が原稿。はみ出しは自動で縮める（TIGHT）
cp /tmp/t24.pdf ../../public/materials/tokyoseitoku-2024-eigo-teinei.pdf
python3 daimon_ts.py ../../public/materials/tokyoseitoku-2024-eigo-teinei.pdf   # .daimon.json（pages・marks）
```
- ts.py：部品（tk.py を読みこむ）。card() の bun= は並べかえ用（答えは記号、できあがる文を下に）。
- wg() の印（* 黄・! 赤・^ 青・~ 灰）は「|」で区切ったかたまりの先頭にだけ書ける（途中に書くと記号がそのまま出る）。

## 同じ問題へ飛ぶ（marks）
- ていねいな解説：daimon_ts.py（見出し「大問N (M)」を読む）。
- くわしい解説（r6）：daimon_r6.py（大問の帯と「(n)」を読む）。
- 問題用紙（スキャン）：文字がないので画像を見て手で入れた（keep: true）。make_daimon_map.py・make_shomon_map.py を全体で回すと消えることがあるので注意。
- 3冊とも 大問・小問 の組が同じ（各年度40か所）ことを確認ずみ。
