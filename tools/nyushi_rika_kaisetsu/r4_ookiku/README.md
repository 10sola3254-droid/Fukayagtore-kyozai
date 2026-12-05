# 2026 理科 くわしい解説 r8（版4＋文字を大きく）

11/30 の版4（nyushi-2026-rika-kaisetsu-r4.pdf, commit afb78e2）の内容・図をそのまま使い、文字を大きくして組み直したもの。

1. `git show afb78e2:public/materials/nyushi-2026-rika-kaisetsu-r4.pdf > /tmp/v26/r4.pdf`
2. `python3 parse2.py` → elems2.json（版4の枠・文字の位置を読む）
3. `python3 draft.py` → draft.json（1問ずつの文章）
4. `python3 build.py` → nyushi-2026-rika-kaisetsu-r8.pdf（「図で見る」と問題の図は版4から切り出し、文章は12pt前後で組み直す）
   - 分数のある計算（大問1問8・大問2問2・大問5問4・問5）は overrides.json で手で書いている
   - フォントは ../gen/font（README参照）を使う
- r8: 各問の順番を「問題 → 聞かれていること → 図で見る → 答え」に変更（ひろの依頼 12/5）。build.py の出力名は r7 のままなので、コピー時に名前を変える。

## 2024（r4）・2025（r5）も同じ形に（12/5）
もとにした版：2024 は commit 29325da の nyushi-2024-rika-kaisetsu-c.pdf、2025 は commit 29325da の nyushi-2025-rika-kaisetsu-r2-c.pdf（どちらも11/29〜30の「聞かれていること・本番の問題・図で見る」版）。
1. `python3 parse_old.py /tmp/v25/a.pdf d25.json`（2025は `FORCE_TBL=15` で大問3問3の問題を画像のまま使う）
2. `python3 fit.py 2025` → nyushi-2025-rika-kaisetsu-new.pdf（1問が1ページに入るまで図の大きさを自動で小さくし、ov25.json に記録）
3. 分数のある計算は ov24.json / ov25.json で手書き
