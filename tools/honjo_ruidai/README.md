# 本庄東高校 数学 類題プリント（大問別）

A 型の確認（1つの型に2問）→ A の答えと解説 → B 本番と同じ形の類題 → B の答えと解説。公立・農大三の類題と同じ形。

```
python3 mk.py 2026_1          # 大問1〜6（番号を付けるとその大問だけ）→ public/materials/honjo-2026-1-sugaku-ruidai-N.pdf と titles.json
python3 ../compress_pdfs.py ../../public/materials/honjo-2026-1-sugaku-ruidai-?.pdf
python3 ../honjo_mondai/register.py
```

- `hc.py`＝共通部品（図・`X`＝1問・`S`＝ステップ・`K`＝型・`sheet`＝1冊）。`h2026_1.py` など＝1回分。1つの型は関数1つで、数を変えて A の2問と B の1問を作る。答えは関数の中で計算し、`ck()` で別の方法でも確かめる（合わなければ止まる）。
- **数は本番（問題用紙）と同じにしない**。にた型はほかの回の関数を import して使える（例 `from h2026_1 import rt, t8`）。
- `sunpo_svg.py`（文から長さを読んで図に寸法線を足すしくみ）は使わない（mk.py で止めてある）。となりの問題の数が図に入ることがあるため。長さは図の関数の中で `sunpo()` で書く。
- 必要：/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic。
- 進みぐあい：✅ 2026 第1回・第2回、2025 第1回・第2回、2024 推薦第1回・第2回、2023 推薦第1回・第2回（8回分すべて）。

## 英語の類題
```
python3 mke.py 2026_1          # 大問1〜6 → public/materials/honjo-2026-1-eigo-ruidai-N.pdf と titles_eigo.json
```
- `he.py`＝部品、`e2026_1.py` など＝1回分の原稿（D1〜D6）。A 型の確認（1つの型に2問）→ 解説 → B 本番と同じ形 → 解説（本文と訳つき）。英文は全部新しく書いたもの（本番の文は使わない）。
- 選択肢は「正しいものを先頭」に書くと、ならびと記号・○×表が自動で出る。並べかえは `RO()`、対話文は `PICK()`。
- 発音カタカナは答えと解説のページだけに自動で付く。足りない語・まちがいは `../honjo_eigo_teinei/kana.txt`。文の中だけ変えるときは `read~レッド` のように書く。
- 進みぐあい：✅ 2026 第1回・第2回、2025 第1回・第2回。2024 推薦第1回。次は 2024 推薦第2回 → 2023 推薦第1回・第2回
