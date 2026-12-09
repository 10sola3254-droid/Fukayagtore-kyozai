# 東京成徳深谷 数学「とてもていねいな解説」（2022〜2026）

1問も解けない生徒向け（大問1(1)から）。1問ずつ：問題 → この問題でやること → 使う道具 → 最初の一手 →
1行ずつのステップ（黄＝変わった所、緑の←＝説明、表・図）→ 答え → ここで間違える！（×／○）。
形は ../nousan_sugaku_teinei と同じ。図の部品は ../tokyoseitoku_sugaku2026_v5（lib, common, figs, compat, ny20xx, c2026, v3_yYYYY）を使う。

## 作り方
    ./mk.sh t2026 /tmp/t2026.pdf        # tYYYY.py → HTML → PDF（node: /home/claude/build に puppeteer-core, katex）
    cp /tmp/t2026.pdf ../../public/materials/tokyoseitoku-2026-sugaku-teinei.pdf
    python3 ../compress_pdfs.py ../../public/materials/tokyoseitoku-2026-sugaku-teinei.pdf
    python3 daimon_teinei.py ../../public/materials/tokyoseitoku-2026-sugaku-teinei.pdf   # ページ→大問
    python3 shomon_teinei.py 2026     # 小問の位置（問題用紙の marks と合わせる。OCR不要）

materials.json の細かい単元は「数学 とてもていねいな解説（はじめての人向け・1行ずつ表と図で）」。
「数学 問題用紙（入試問題）」「数学 くわしい解説（…）」と同じ単元にあると［問題｜解説｜やさしい解説］の3つのボタンになる。
