# 2026 公立入試 英語（学力検査）くわしい解説・マスタープリント 生成

- `python3 build.py` → out/kaisetsu.pdf（大問1〜5・練習なし）と out/master2〜5.pdf（各問のすぐ下に練習→点線→練習の解答）
- データ：d1.py〜d5.py（1問＝ask/prob/ans/kata/first/ss/terms/miss/touan/prac）。部品は core.py と ../seichi/seigen.py（WeasyPrint）。
- imgs/ は問題PDFから切り出した絵（No.1〜3・シンボルマーク）と、答えに赤丸をつけたもの。
