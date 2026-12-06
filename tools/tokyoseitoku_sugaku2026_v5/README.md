# 東京成徳大深谷 2026年度 数学 くわしい解説 v5（公立2026 r6 と同じ形）

ひろの依頼（2026-12-06）：公立2026の数学解説と同じ形に。計算は順番と途中式、分数は分母1→通分、乗法は4回かける、
√ははしご算、確率は樹形図を全部・さいころは6×6表、空間図形は見取図と同じ向きの平面図、証明は向きをそろえて並べてからテンプレ（理由は（ ））、
連立は筆算、y=ax² の変化の割合は a×(x₁＋x₂)、( )( ) は 1×〇 の組さがし、/ は使わない、角度の数字は矢印。

- lib.py・build.py・render.js は ../nyushi_sugaku2026_r4 のコピー（build.py は c2026 を読むように変更、確認問題の CSS を追加）
- c2026.py が本文・図・確認問題。figs.py は ../tokyoseitoku_sugaku_v3 の図部品（座標平面）
- 作り方：/home/claude/build に puppeteer-core, katex, @fontsource/biz-udpgothic を npm i して `./mk.sh out.pdf`
