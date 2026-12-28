# 本庄東 英語「とてもていねいな解説」（［やさしい解説］ボタン）

くわしい解説（`tools/honjo_eigo/y{年}_{回}`）のデータを読み、農大三・公立の英語やさしい解説の部品に重ねて作る。答え・本文の文・選択肢の○×は、くわしい解説（出版社の解答と照合ずみ）から取るので、ここには書かない。

- 部品 `nt2.py`：`Src(n)`（大問nのデータ）・`head`（何の話か＋★）・`card`（1問：問題→やること→道具→最初の一手→ステップ→答え→間違える）・`sen(s.S('文のはじめ'), '!2 ^0 *1', '訳')`（! 答え＝赤、^ 問題と同じ言葉＝青、* 目じるし＝黄、~ うすい）・`pm(s, 段落番号0〜)`・`flow`・`two`・`tline`・`tiles`・`boxes`・`oxs`・`wtable`・`essay`（英作文の9文の型）。
- **英文の上に発音カタカナが自動で付く**（`tools/smartwork/src/ekana.py`。要 `pip install cmudict`）。まちがい・足りない語は `kana.txt` に足す（build.py が ⚠ で知らせる）。
- 作る：`python3 build.py 2026_1 out.pdf`（答えの頭文字を ans.py と照合）→ `public/materials/honjo-年-回-eigo-teinei.pdf` → `compress_pdfs.py` → `python3 tools/honjo_eigo/daimon.py 2026_1` → `python3 tools/honjo_mondai/register.py`。
- どのステップにも図・表・かたまり訳を入れる（文字だけにしない）。`sen` の訳は、かたまりをつないだだけで読みにくいときは自分で書く。

## 進みぐあい
- ✅ 2026 第1回・第2回、2025 第1回（2026-12-28）
- まだ：2025 第2回、2024 推薦第1回・第2回、2023 推薦第1回・第2回
