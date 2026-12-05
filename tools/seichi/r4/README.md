# 正智深谷 数学 くわしい解説 r4（中学生向け数学教材・解説改善プロンプト版）

- 1問の形：問題 → 最初に注目すること → 解き方（操作がわかる見出しのステップ）→ 答え → 自分で解いてみよう（確認問題）
- 確認問題の答えは冊子の最後「確認問題の答え」にまとめる。
- 色は黒・濃紺・赤だけ。赤の所は太字にもして、白黒印刷でも区別できるようにしている。
- 数式は MathJax（TeX → SVG）。`\hl{...}` で変化した所を赤太字。点の名前（大文字）は自動で立体。

## 使い方
```
npm install --prefix /home/claude/mj mathjax-full@3     # 初回だけ（NODE_PATH は kaisetsu4.py で指定）
python3 build4.py s2026_1          # out/seichi-2026-1-sugaku-r4-kaisetsu.pdf
python3 build4.py s2026_1 --tn     # 大問ごとの解き直し版（-tnNN.pdf）も作る
```
- フォント：BIZ UDPGothic（~/.fonts）。無いときは npm の @fontsource/biz-udpgothic を fonttools で1つの TTF にまとめる。
- 問題の図（img/年-回/）は、公開中の r3 解説 PDF から `pdfimages` で取り出したもの。
