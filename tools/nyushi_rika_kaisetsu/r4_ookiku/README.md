# 2026 理科 くわしい解説 r7（版4＋文字を大きく）

11/30 の版4（nyushi-2026-rika-kaisetsu-r4.pdf, commit afb78e2）の内容・図をそのまま使い、文字を大きくして組み直したもの。

1. `git show afb78e2:public/materials/nyushi-2026-rika-kaisetsu-r4.pdf > /tmp/v26/r4.pdf`
2. `python3 parse2.py` → elems2.json（版4の枠・文字の位置を読む）
3. `python3 draft.py` → draft.json（1問ずつの文章）
4. `python3 build.py` → nyushi-2026-rika-kaisetsu-r7.pdf（「図で見る」と問題の図は版4から切り出し、文章は12pt前後で組み直す）
   - 分数のある計算（大問1問8・大問2問2・大問5問4・問5）は overrides.json で手で書いている
   - フォントは ../gen/font（README参照）を使う
