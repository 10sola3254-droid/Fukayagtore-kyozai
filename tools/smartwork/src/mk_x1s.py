"""上柴中1年 社会 冬休み課題の問題ページ（打ち直し）。 SMART_SET=h1h python3 mk_x1s.py。雨温図は uon1.py（読みとって、かき直し）"""
import re, os, sys
sys.path.insert(0, '..')
import pmk, x1s, uon1
NUM = lambda s, d: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', re.sub(r'\[(\d)\]', lambda m: f'<span class="bl"><i class="k sq" data-d="{d}" data-l="［{m[1]}］">{m[1]}</i></span>', re.sub(r'\{(\d+)\}', lambda m: f'<span class="bl">（<i class="k" data-d="{d}" data-l="({m[1]})">{m[1]}</i><u></u>）</span>', s)))
CSSX = '''.sec{margin:0 0 9px}.key{border:1.5px solid #1F4E79;border-radius:7px;padding:3px 12px;margin:0 0 8px;font-size:15px}.key b{color:#1F4E79;margin-right:8px}
.l{display:grid;grid-template-columns:112px 1fr;border-bottom:1px solid #C9D3DE;padding:2px 2px;font-size:16.5px;line-height:2.12}.l>span:first-child{font-weight:bold;color:#1F4E79;font-size:14.5px}.c .l{grid-template-columns:30px 1fr;border:0;padding:0 2px}
.one .l{line-height:1.93}.one .sec{margin-bottom:5px}.one .h{margin:6px 0 4px}.rl .t{padding:2px 14px}.rl p{line-height:1.95!important}.bl{white-space:nowrap}.bl u{display:inline-block;width:112px;text-decoration:none}.bl .k{font-size:13px;vertical-align:-2px;margin-right:1px}.sq{border:1.4px solid #1F4E79;padding:0 5px;font-size:13px!important;vertical-align:1px!important;margin-right:80px!important;position:relative}.sq::after{content:"";position:absolute;left:19px;bottom:-3px;width:78px;border-bottom:1.3px solid #333}
.gd{display:grid;grid-template-columns:1fr 1fr;gap:9px 12px}.gd .sec{border:1.5px solid #1F4E79;border-radius:7px;overflow:hidden;margin:0;padding:0 0 5px}.gd .h{margin:0;border-left:0;font-size:16px;display:flex;gap:8px;align-items:center}.gd .bl u{width:88px}.gd img{display:block;height:172px;margin:4px auto 2px}.gd p{margin:0 9px;font-size:14.5px;line-height:1.95}.gd p.s{font-weight:bold;font-size:15px}
.rl p{margin:0 0 0 14px;font-size:15.5px;line-height:2.15}.rl .t{border:1.4px solid #333;border-bottom:0;background:#F3F6FA;font-weight:bold;font-size:17px;padding:4px 14px;text-align:center}.rl .b{border:1.4px solid #333;padding:3px 6px;margin-bottom:5px}.rl .b{padding:1px 6px}.rl .t{font-size:16px!important;padding:1px 14px!important}.rl p{line-height:1.8!important}'''
KEY = [None, '農耕・牧畜が広がり、古代文明が各地で生まれた時代', '稲作が東アジアから伝わり、国ができ、統一へと向かった時代。', '・大国である隋や唐に対抗するため、天皇中心の政治を目指す！<br>・大陸から伝わってきた仏教文化の影響を大きく受ける！', '・律令国家となり、天皇の権力が最強の時代。　・税で民衆は苦しい…<br>・文化も全て天皇の命令によるもの。', '・天皇→貴族→上皇→武士と権力が移り変わる時代　・遣唐使が廃止され、国風文化が栄える', '・武士中心だが、様々な権力が分立する時代　・戦乱や災害が文化や社会・経済に大きく影響', '・様々な権力が分立する時代　・民衆の力が大きくなる時代']
sc = lambda n: f'<span class="nm">氏名＿＿＿＿＿＿＿＿　／{n}</span>'
def head(t, n): return f'<div class="ttl"><span class="g">中1 社会</span>{t}{sc(n)}</div>'
img = lambda k: '<div style="text-align:center;height:186px;margin-top:4px">' + uon1.svg(k - 1, .8) + '</div>'
P = []; k0 = {}
o = head('気候帯・宗教の復習', 35) + '<div class="key"><b>①〜⑥</b>雨温図を見て、気候帯の名前と、空らんに合う言葉を書きなさい。</div><div class="gd">'
for i, (d, h, s, L, _) in enumerate(x1s.KK[:6]):
    o += f'<div class="sec"><div class="h" data-d="{d}">{d}<span style="border-bottom:1.3px solid #333;width:170px;height:1.3em"></span></div><i class="k" data-d="{d}" data-l="気候帯" style="position:absolute;margin-top:-26px;margin-left:10px;opacity:0">・</i>{img(i + 1)}<p class="s">{NUM(s, d)}</p>' + ''.join(f'<p>・{NUM(l, d)}</p>' for l in L) + '</div>'
    if i == 3: P.append(o + '</div>'); o = head('気候帯・宗教の復習', 35) + '<div class="gd">'
P.append(o + '</div><div class="sec rl"><div class="h" data-d="宗教">世界の宗教</div>' + ''.join(f'<div class="t">{NUM(t, "宗教")}</div><div class="b">' + ''.join(f'<p>・{NUM(l, "宗教")}</p>' for l in L) + '</div>' for t, L in x1s.SY) + '</div>')
UN = [(1, 2)]
for i, (t, y, B) in enumerate(x1s.S[1:], 1):
    n = x1s._n[i - 1]; hd = head('歴史マスターへの道　' + t.split(' ', 1)[0][2:] + ' ' + t.split(' ', 1)[1], n) + f'<div class="key"><b>この時代の鍵</b>{KEY[i]}</div>'; tl = len(B) == 2; secs = []
    for nm, ti, tx, _ in B:
        s = f'<div class="sec {"" if tl else "c"}"><div class="h" data-d="{nm}">{nm}　{ti}</div>'
        for l in tx.strip().split('\n'): a, b = l.split('|', 1); s += f'<div class="l"><span>{a}</span><span>{NUM(b, nm)}</span></div>'
        secs.append(s + '</div>')
    f = len(P) + 1
    if tl or n > 30 or 0: P += [hd + ''.join(secs[:len(secs) // 2]), hd + ''.join(secs[len(secs) // 2:])]
    else: P.append('<div class="one">' + hd + ''.join(secs) + '</div>')
    UN.append(tuple(range(f, len(P) + 1)))
if __name__ == '__main__':
    print(UN); pmk.build('x1s', ''.join(f'<div class="pg">{p}<div class="no">- {j + 1} -</div></div>' for j, p in enumerate(P)), CSSX)
