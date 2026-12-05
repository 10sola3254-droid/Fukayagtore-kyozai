# -*- coding: utf-8 -*-
"""年度ごとの content{年}.py で共通に使う部品（表紙・正解一覧）。"""
from parts import KAK


def b(x):
    return f"( {x} )"


def tagtxt(t):
    return "設問" + t if t else ""


def cover(year, nq, toc):
    rows = "".join(f'<tr><td>{t}</td><td class="pg"><a href="#{i}"></a></td></tr>' for t, i in toc)
    return f"""
<div class="cover">
<h1>東京成徳大深谷高校 {year}年度<br>英語 くわしい解説</h1>
<div class="sub">大問1〜大問7　全{nq}問の解き方と、確認問題@NK@問</div>
<h3>この解説の使い方</h3>
<ol>
<li>まず問題を自分で解く（答えは書きこんでおく）。</li>
<li>1問ずつ「解き方」を①から順に読む。<b>正解を見る前に</b>、どこを見ればよかったかを確かめる。</li>
<li>まちがえた問題は「よくある間違い」を読み、自分のまちがいの原因を見つける。</li>
<li>「覚えること」（1問に1〜2個）をノートに書く。</li>
<li>「確認問題」（入試問題ではない練習）を解き、最後のページで答え合わせをする。</li>
</ol>
<p class="small" style="margin-top:2mm">※ 正解は教室で本文と照らし合わせて確かめたものです（学校からの正式な解答・配点は公表されていません）。<br>
※ 入試問題の著作権は出題者および各原著作者に帰属します。解説・確認問題・図解の著作権は学習空間 深谷上柴教室に帰属します。</p>
<h3>もくじ</h3>
<table class="toc">{rows}<tr><td>入試問題の正解一覧／確認問題の答え</td><td class="pg"><a href="#key"></a></td></tr></table>
</div>
"""


def tail(KEY):
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{x}</td></tr>" for a, x in KEY)
    out = [f'<h1 class="dai pb" id="key">入試問題の正解一覧</h1><table class="key"><tr><th style="width:22mm">大問</th><th>正解</th></tr>{rows}</table>'
           '<p class="small" style="margin-top:2mm">（並べかえは記号を左から順に並べたもの）</p>']
    out.append('<h1 class="dai" style="margin-top:8mm">確認問題の答え</h1>')
    for n, q, a, why in KAK:
        out.append(f'<div class="ka" id="ka{n}"><span class="h">確認問題 {n}</span>　<span class="a">{a}</span><br><span class="small" style="font-size:11.5pt;color:#333">{why}</span></div>')
    return "".join(out)


def finish(H):
    H[0] = H[0].replace("@NK@", str(len(KAK)))
