# 公立入試 英語くわしい解説 r6 形式（2026-12-06〜）

ひろ先生の指定：版4（11/30 例題カード）＋訳を大きく＋単語表＋
①この大問で聞かれること ②問題の言葉と本文の言葉を同じ色でつなぐ ③選択肢を全部○×・×の理由タグ ④英作文は型＋そのまま使える文＋減点ミス。
確認テスト・練習問題は入れない。情報を多くしすぎない。

## 6冊（2026-12-06 Gトレに入れた版）
| フォルダ | 教材 | Gトレのファイル |
|---|---|---|
| y2026g | 2026 学力検査 | nyushi-2026-eigo-kaisetsu-r6.pdf |
| y2026s | 2026 学校選択 | nyushi-2026-eigo-sentaku-kaisetsu-r6.pdf |
| y2025g | 2025 学力検査 | nyushi-2025-eigo-kaisetsu-r4.pdf |
| y2025s | 2025 学校選択 | nyushi-2025-eigo-sentaku-kaisetsu-r2.pdf |
| y2024g | 2024 学力検査 | nyushi-2024-eigo-kaisetsu-r4.pdf |
| y2024s | 2024 学校選択 | nyushi-2024-eigo-sentaku-kaisetsu-r3.pdf |

## 作り方
```
python3 build.py y2025g "2025入試 英語（学力検査）くわしい解説" out.pdf
python3 ../compress_pdfs.py out.pdf   # Gトレに入れる前に（別名 -rN で）
```
- core.py … 部品（sl スラッシュ訳、link 同色でつなぐ、ox 選択肢○×、kata 英作文の型 など）。
- y20XX?/d1.py〜d5.py … 大問ごとのデータ（変数名はモジュール名の大文字 D1 など）。
- sl() は英文・訳・読みの「 / 」の数をそろえる。〔〕の中の / は「／」と書く。
- imgs/ … リスニングの絵・地図など（問題PDFを300dpiで切り出し、答えに印をつけた *a.png）。
- render.js … HTML→PDF（playwright＋/usr/bin/google-chrome、ヘッダー・フッターつき）。playwright の場所は render.js 内で指定。
- フォント BIZ UDPGothic を OS に入れておく（npm @fontsource/biz-udpgothic の woff2 を fontTools で結合して ttf に）。
