# 本庄東高校 数学 とてもていねいな解説（［やさしい解説］ボタン）

- くわしい解説（`tools/honjo_sugaku`）でもわからない生徒向け。**文字だけのステップを作らない。計算には「なぜそうするか」が見える図を付ける。1文は短く、中学生の言葉で。**
- `yYYYY_K.py` が1冊ぶん。問題文・図は `tools/honjo_sugaku/hYYYY_K.py` を `OLD` として読みこんで使う。答えはくわしい解説（出版社の解答と照合ずみ）と同じにする。
- 部品：`tl.py`（tools/nousan_sugaku_teinei。step・calc・dougu・kotae など）＋ `bl.py`（てんびん式 `eq`・はさむ表 `hasami`・マイナスの数え方 `pm`・帯 `bars`・玉 `balls`／`cset`・数直線 `nline`・傾きの階段 `slope`・流れ `flow`・`matome`・`tatoe`・`chie`）。
- 1問の形：問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ（図つき）→ 答え・確かめ → ここで間違える → ひとことまとめ。
- 作る：`./mk.sh y2026_1 /tmp/out.pdf`（`KATEX_ERR:[]`・`WIDE:[]`・`over=0`）→ 一覧画像で図の重なり・切れを見る → `public/materials/honjo-2026-1-sugaku-teinei.pdf` → `compress_pdfs.py` → `python3 tools/honjo_sugaku/daimon.py 2026-1` → `python3 tools/honjo_mondai/register.py` → push。
- ファイル名を `t2026_1.py` にしない（農大三の同じ名前のファイルが読みこまれる）。
- **pdf_sunpo.py はかけない**（図がはじめから寸法線）。

## 進みぐあい
- ✅ 2026 第1回・第2回、2025 第1回・第2回、2024 推薦第1回・第2回、2023 推薦第1回・第2回（8本すべて）（2026-12-28）

## 裏技のページ（2026-12-28）

いま公開しているPDF（-rN）には「この問題の裏技」のページがはさんである。作り直したら、裏技なしの新しいPDFと .daimon.json を commit し、`tools/urawaza/BASE.json` をその版に直してから `tools/urawaza/insert_all.py` を通す。
