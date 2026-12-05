# 2026国語くわしい解説 r6 の作り方

版4（commit 6ead77c の nyushi-2026-kokugo-kaisetsu-r4.pdf）を土台に、版5（commit b82889c の -r5.pdf）から
「本文の活字の抜き出し（マーカーつき）」と「古文の本文＋現代語訳」をベクターのまま切り出して足したもの（ひろの選択 2026-12-05）。

    git show 6ead77c:public/materials/nyushi-2026-kokugo-kaisetsu-r4.pdf > k4.pdf
    git show b82889c:public/materials/nyushi-2026-kokugo-kaisetsu-r5.pdf > k5.pdf
    python3 extract.py k5.pdf            # quotes.json（問題ごとの抜き出し枠の位置）
    python3 build6.py k4.pdf k5.pdf out.pdf

フォントは BIZ UDPゴシック（npm @fontsource/biz-udpgothic の woff を fontTools で ttf に）。パスは build6.py の先頭。
入りきらない問題は直後に「つづき」ページを足し、抜き出しを1.5倍で1列に並べる（7ページ）。ページ番号は振り直し。
