"""上柴中2年 冬休み課題の問題ページ（打ち直し。漢字すべてにふりがな）。 python3 mk_x2h.py"""
import re, pmk, x2h, x2furi, fk
CSSX = '''.wb{border:1.6px solid #1F4E79;border-radius:7px;padding:3px 12px 5px;margin:0 0 9px;text-align:center;font-size:16.5px;line-height:2.05}.wb b{color:#1F4E79;margin-right:8px}.wb span{display:inline-block;margin:0 9px}
.ld{font-size:15.5px;margin:0 0 6px;line-height:1.9}.row{display:grid;grid-template-columns:44px 1fr 206px;border:1.4px solid #333;border-top:0;min-height:196px;align-items:center;font-size:17px;line-height:2.05}.row.f{border-top:1.4px solid #333}.row>div{padding:5px 11px}.row>.n{text-align:center;font-size:19px;padding:0}.row>.a{border-left:1.4px dashed #777;align-self:stretch}'''
b = ''; pn = 0
for k, (nm, t, bank, _, _) in enumerate(x2h.SETS):
    R = x2h.rows(k); assert sorted(re.sub('　', '\n', bank).split()) == sorted(r[1] for r in R), nm
    for h, e in x2h.PGS:
        pn += 1; d = f'{h + 1}〜{e}'
        b += f'<div class="pg"><div class="ttl"><span class="g">中2 社会</span>歴史復習テスト　{nm}<span class="nm">氏名＿＿＿＿＿＿＿＿　／10</span></div><div class="ld h" data-d="{d}">次の文で説明された人物・用語を、〈語群〉から選んで答えなさい。</div><div class="wb"><b>〈語群〉</b>' + ''.join(f'<span>{w}</span>' for w in bank.split('　')) + '</div>'
        b += ''.join(f'<div class="row{" f" if j == h else ""}"><div class="n"><i class="k" data-d="{d}" data-l="{j + 1}">{j + 1}</i></div><div>{R[j][0]}</div><div class="a"></div></div>' for j in range(h, e)) + f'<div class="no">- {pn} -</div></div>'
pmk.build('x2h', b, CSSX, fk.HT)
import collections; S = collections.OrderedDict()
for (w, y), c in fk.USED.items(): S[w + ' ' + y] = c[0]
open('/tmp/x2h_yomi.txt', 'w').write('\n'.join(f'{a}\t{c}' for a, c in S.items())); print('読めない', fk.BAD)
