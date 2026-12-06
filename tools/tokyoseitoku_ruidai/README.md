# 東京成徳大深谷 類題プリント（大問別）— 見本（2026-12-06）

ひろ先生の依頼：旧マスタープリントを批評し、1科目1大問ごとの類題プリントに作り直す。
形：1ページ目に○×記録表＋「この大問の型」→ A 型の確認 → B 本番と同じ形 → C ちょっと上 → 解答・解説は最後にまとめる。
原題の解説はくり返さない（くわしい解説にまかせる）。

- s2026_3.py … 数学2026大問3（確率）。数学v5 の lib/common/build.py を流用。`python3 s2026_3.py out.html` → `node ../tokyoseitoku_sugaku2026_v5/render.js`（/home/claude/build に puppeteer-core katex @fontsource/biz-udpgothic）
- e2026_1.py … 英語2026大問1（新しい長文＋案内文、8問）。`python3 e2026_1.py out.pdf`
- k2026_1.py … 国語2026大問一（新しい論説文・縦書き、8問）。`python3 k2026_1.py out.pdf`
- rcommon.py / render.js … 英語・国語の共通部品（英語くわしい解説 r6 の core.py の上に重ねる）
