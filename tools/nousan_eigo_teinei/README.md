# 農三 英語「とてもていねいな解説」

東京農大三 2023第1回・2024〜2026 第1回/第2回（7冊）。くわしい解説（tools/nousan_eigo）のデータを読みこみ、
公立入試の英語とてもていねいな解説（tools/nyushi_eigo_teinei の tk.py）と同じ形で作る。

```
python3 build.py 2026_1 ../../public/materials/nousan-2026-1-eigo-teinei.pdf   # 公式解答と照合
python3 ../compress_pdfs.py ../../public/materials/nousan-2026-1-eigo-teinei.pdf
python3 daimon.py ../../public/materials/nousan-2026-1-eigo-teinei.pdf          # .daimon.json（marks つき）
```
- y{年}_{回}/d1〜d5.py が大問ごとのカード。src.py がくわしい解説のデータを読む、nt.py が部品。
- .daimon.json は daimon.py で作る（make_daimon_map.py・make_shomon_map.py は使わない）。
- リスニングの放送文は未公表なので、問いと選択肢・聞く前に決めることだけ。
