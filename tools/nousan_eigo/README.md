# 東京農業大学第三高校 英語 くわしい解説（2023〜2026）

- データ：`y{年}_{回}/d1.py〜d5.py`（大問1・2 リスニング、大問3 適語選択、大問4・5 長文）
- 作り方：`python3 build.py 2026_1 out.pdf`（playwright＋Chrome、フォント BIZ UDPGothic）
  - `/mnt/project-files/農三_文字起こし/{年}/{年}_第{回}回_解説解答.md` の英語解答と照合し、ちがうと止まる。
- 登録：`public/materials/nousan-{年}-{回}-eigo-kaisetsu.pdf` → `compress_pdfs.py` → `make_daimon_map.py`。
  materials.json は「英語 問題用紙（入試問題）」の直後に「英語 くわしい解説（…）」の行（［問題｜解説］で切りかわる）。
- リスニングの放送文は未公表なので、答え・選択肢の意味・聞く前に決めておくことだけをのせる。農三は英作文なし。
