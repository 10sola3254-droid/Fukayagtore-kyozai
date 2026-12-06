# -*- coding: utf-8 -*-
"""見本：東京成徳大深谷 2026年度 数学 大問3 類題プリント（確率・玉の取り出し）
使い方: python3 s2026_3.py out.html → node render.js out.html out.pdf"""
import sys, os, math, itertools
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(H, '..', 'tokyoseitoku_sugaku2026_v5'))
from lib import *
from common import tree, grid_table
import build as B

TITLE = '東京成徳大深谷 2026年度 数学 大問3 類題プリント'
R6 = range(1, 7)

CSS_ADD = r'''
.rtop { border-bottom: 3px solid #1f4e79; margin-bottom: 2mm; padding-bottom: 1mm; display:flex; justify-content:space-between; align-items:flex-end; }
.rtop .t1 { font-size: 10pt; color:#1f4e79; font-weight:bold; }
.rtop .t2 { font-size: 17pt; color:#1f4e79; font-weight:bold; }
.rec { border-collapse: collapse; font-size: 9.5pt; }
.rec td, .rec th { border: 1.2px solid #1f4e79; padding: 0.4mm 2mm; text-align:center; }
.rec th { background:#e3ecf6; }
.rec td { width: 9mm; height: 6mm; }
.use { border: 1.5px solid #1f4e79; border-radius: 2mm; padding: 1.2mm 4mm; font-size: 10.5pt; margin-bottom: 2mm; }
.katabox { border: 2px solid #6a1b9a; border-radius: 2mm; padding: 1.2mm 4mm; margin-bottom: 2.5mm; font-size: 11pt; }
.katabox b.h { color:#6a1b9a; }
.lv { display:flex; align-items:center; gap:3mm; margin: 2.5mm 0 1.5mm; }
.lv .lk { color:#fff; font-weight:bold; padding:0.3mm 3mm; border-radius:1mm; font-size:12pt; }
.lv .lt { font-weight:bold; font-size:12.5pt; }
.lv .lm { color:#555; font-size:10pt; margin-left:auto; }
.lvA .lk { background:#2e7d32; } .lvA .lt { color:#2e7d32; }
.lvB .lk { background:#1f4e79; } .lvB .lt { color:#1f4e79; }
.lvC .lk { background:#c00000; } .lvC .lt { color:#c00000; }
.q { border:1px solid #bbb; border-radius:1.5mm; margin-bottom:2mm; overflow:hidden; }
.q .qt { padding:1.5mm 3.5mm; background:#f7f7f7; font-size:11pt; line-height:1.65; }
.q .qn { display:inline-block; background:#444; color:#fff; font-weight:bold; padding:0 2mm; border-radius:1mm; margin-right:1.5mm; }
.q .sub { display:flex; border-top:1px dashed #bbb; }
.q .sub .sq { flex:1; padding:1mm 3.5mm; font-size:11pt; }
.q .sub .sa { width:40mm; border-left:1px dashed #bbb; padding:1mm 2mm; font-size:9pt; color:#888; }
.q .space { height: var(--h, 30mm); }
.ansh { background:#c00000; color:#fff; font-weight:bold; font-size:14pt; padding:1mm 4mm; margin-bottom:2mm; border-radius:1mm; }
.ak { border:1.5px solid #888; border-radius:2mm; margin-bottom:2.5mm; overflow:hidden; }
.ak .akh { background:#eee; font-weight:bold; padding:0.6mm 3mm; display:flex; gap:3mm; align-items:center; }
.ak .akh .av { color:#c00000; font-size:13pt; margin-left:auto; }
.ak .akb { padding:1.2mm 3.5mm; font-size:11pt; }
.ak .akb .row { display:flex; gap:4mm; align-items:center; }
.ak .akb .row > .fg { flex:none; }
.ak .akb .row > .tx { flex:1; }
.mi { color:#d9822b; font-weight:bold; }
table.grid.sm th, table.grid.sm td { padding: 0.3mm 1.8mm; line-height:1.25; }
table.grid th:first-child { white-space:nowrap; }
'''


def lv(cls, k, t, m=''):
    return '<div class="lv lv%s"><span class="lk">%s</span><span class="lt">%s</span><span class="lm">%s</span></div>' % (cls, k, t, m)


def q(no, text, subs=None, h=30):
    s = '<div class="q"><div class="qt"><span class="qn">%s</span>%s</div>' % (no, text)
    if subs:
        for sq, sh in subs:
            s += '<div class="sub"><div class="sq">%s<div class="space" style="--h:%dmm"></div></div><div class="sa">答え</div></div>' % (sq, sh)
    else:
        s += '<div class="sub"><div class="sq"><div class="space" style="--h:%dmm"></div></div><div class="sa">答え</div></div>' % h
    return s + '</div>'


def frac(n, d):
    g = math.gcd(n, d)
    if g == 1:
        return m(r'\dfrac{%d}{%d}' % (n, d))
    return m(r'\dfrac{%d}{%d}=\dfrac{%d}{%d}' % (n, d, n // g, d // g))


def ak(no, ans, body):
    return '<div class="ak"><div class="akh"><span class="qn" style="background:#444;color:#fff;padding:0 2mm;border-radius:1mm">%s</span><span class="av">答え　%s</span></div><div class="akb">%s</div></div>' % (no, ans, body)


def stack(fig, tx):
    return '<div style="text-align:center">%s</div>%s' % (fig, tx)


def row(fig, tx):
    return '<div class="row"><div class="fg">%s</div><div class="tx">%s</div></div>' % (fig, tx)


def calc_line(n, d, labn='○の数', labd='全部の数'):
    g = math.gcd(n, d)
    s = m(r'\dfrac{\text{%s}}{\text{%s}}=\dfrac{%d}{%d}' % (labn, labd, n, d))
    if g > 1:
        s += m(r'=\dfrac{%d}{%d}') % (n // g, d // g) + '<span class="g" style="font-size:10pt">（分母と分子を %d でわる）</span>' % g
    return '<p style="font-size:13pt;margin:1.5mm 0">%s</p>' % s


# ------------------------------------------------------------------ 問題
page1 = (
    '<div class="rtop"><div><div class="t1">東京成徳大深谷 2026年度　数学　大問3</div><div class="t2">類題プリント　確率（玉の取り出し）</div></div>'
    '<table class="rec"><tr><th></th><th>A</th><th>B①</th><th>B②</th><th>C</th></tr>'
    '<tr><th>1回目</th><td></td><td></td><td></td><td></td></tr><tr><th>2回目</th><td></td><td></td><td></td><td></td></tr></table></div>'
    '<div class="use">過去問の大問3を解き、くわしい解説を読んでから使おう。<b>A → B → C</b> の順に解き、答え合わせは最後の「解答・解説」で。'
    'できたら○、できなかったら×を右上の表に書き、×の問題は1週間後にもう一度。</div>'
    '<div class="katabox"><b class="h">この大問の型</b>　'
    '<b>戻さない</b> → 全部は 6×5＝30通り（同じ数どうしは×）　／　'
    '<b>戻す</b> → 全部は 6×6＝36通り（6×6の表を書く）　／　'
    '<b>同時に</b> → 順番を区別しない（1と2、2と1は同じ）</div>'
    + lv('A', 'A', '型の確認', '目標 各3分')
    + q('A1', '1〜5の数字が書かれた5個の玉が袋に入っています。1個取り出して数字を a とし、玉を<b>戻さずに</b>2個目を取り出して数字を b とします。'
        'a＋b が偶数になる確率を求めなさい。', h=62)
    + q('A2', '1〜6の数字が書かれた6個の玉が袋に入っています。1個取り出して数字を a とし、玉を<b>戻して</b>よく混ぜてから2個目を取り出し、数字を b とします。'
        'a×b が 12 以上になる確率を求めなさい。', h=62)
)
page2 = (
    lv('B', 'B', '本番と同じ形', '目標 各6分（本番の大問3と同じ量）')
    + q('B①', '1〜6の数字が書かれた6個の玉が袋に入っています。次の問いに答えなさい。', [
        ('(1) 1個取り出して数字を a とし、玉を戻さずに2個目を取り出して数字を b とします。a＋b＝7 となる確率を求めなさい。', 36),
        ('(2) 1個取り出して数字を a とし、玉を戻してよく混ぜてから2個目を取り出し、数字を b とします。a² が 5b より大きくなる確率を求めなさい。', 40)])
)
page2b = (
    q('B②', '1〜6の数字が書かれた6枚のカードがあります。次の問いに答えなさい。', [
        ('(1) 1枚ひいて数字を a とし、カードを戻さずに2枚目をひいて数字を b とします。十の位が a、一の位が b の2けたの整数が 3 の倍数になる確率を求めなさい。', 36),
        ('(2) 1枚ひいて数字を a とし、カードを戻してから2枚目をひいて数字を b とします。' + m(r'\sqrt{ab}') + ' が整数になる確率を求めなさい。', 40)])
)
page3 = (
    lv('C', 'C', 'ちょっと上', '目標 5分')
    + q('C', '1〜6の数字が書かれた6個の玉が袋に入っています。この袋から<b>同時に2個</b>取り出すとき、2個の玉の数字の和が素数になる確率を求めなさい。', h=200)
)

# ------------------------------------------------------------------ 解答
ODD = {1, 3, 5}
t_a1, c_a1, n_a1 = tree(range(1, 6), lambda a: [b for b in range(1, 6) if b != a], lambda a, b: (a + b) % 2 == 0,
                        cols=3, rh=19, fs=15, leaf=lambda a, b: '%d' % (a + b))
A1 = ak('A1', frac(8, 20), stack('<div style="width:150mm;margin:auto">%s</div>' % t_a1,
        '<p>戻さないので、2個目は1個目と<b>ちがう数</b>だけ。全部は 5×4＝<b>20通り</b>。</p>'
        '<p>右の数は a＋b。偶数になるのは<span class="r">○</span>の <b>8通り</b>。</p>' + calc_line(8, 20)
        + '<p class="mi">まちがえやすい：全部を 5×5＝25 にしない（同じ玉は2回出ない）。</p>'))

g, c = grid_table(R6, R6, 'a＼b', lambda a, b: a * b, lambda a, b: a * b >= 12, fs=11)
A2 = ak('A2', frac(c, 36), row(g.replace('class="grid"', 'class="grid sm"'),
        '<p>戻すので全部は 6×6＝<b>36通り</b>。表の各マスに a×b を書く。</p><p>12 以上に<span class="r">○</span>をつけると <b>%d個</b>。</p>' % c
        + calc_line(c, 36)))

t_b1, c_b1, _ = tree(R6, lambda a: [b for b in R6 if b != a], lambda a, b: a + b == 7, cols=3, rh=15, fs=13, leaf=lambda a, b: '%d' % (a + b))
B11 = ak('B①(1)', frac(6, 30), stack('<div style="width:150mm;margin:auto">%s</div>' % t_b1,
         '<p>戻さない → 全部 6×5＝<b>30通り</b>。</p><p>a＋b＝7 は <span class="r">○</span>の <b>6通り</b>（1と6、2と5、3と4 をどちらの順でも）。</p>' + calc_line(6, 30)))
g, c = grid_table(R6, R6, 'a＼b', lambda a, b: '%d<br><span style="font-size:9pt;color:#1f6fb5">%d</span>' % (a * a, 5 * b), lambda a, b: a * a > 5 * b, fs=10)
B12 = ak('B①(2)', frac(c, 36), row(g.replace('class="grid"', 'class="grid sm"'),
         '<p>各マスの上に a²、下に<span class="b">青で 5b</span> を書いてくらべる。</p><p>a² のほうが大きいマスに<span class="r">○</span> → <b>%d個</b>。</p>' % c
         + calc_line(c, 36) + '<p class="mi">まちがえやすい：「より大きい」は等しいときをふくまない。</p>'))

t_b2, c_b2, _ = tree(R6, lambda a: [b for b in R6 if b != a], lambda a, b: (10 * a + b) % 3 == 0, cols=3, rh=15, fs=13, leaf=lambda a, b: '%d' % (10 * a + b))
B21 = ak('B②(1)', frac(10, 30), stack('<div style="width:150mm;margin:auto">%s</div>' % t_b2,
         '<p>全部 6×5＝<b>30通り</b>。右の数が2けたの整数。</p><p>3の倍数は<b>各位の数の和が3の倍数</b>。<span class="r">○</span>は <b>10通り</b>。</p>' + calc_line(10, 30)))
g, c = grid_table(R6, R6, 'a＼b', lambda a, b: a * b, lambda a, b: math.isqrt(a * b) ** 2 == a * b, fs=11)
B22 = ak('B②(2)', frac(c, 36), row(g.replace('class="grid"', 'class="grid sm"'),
         '<p>' + m(r'\sqrt{ab}') + ' が整数 ⇔ ab が <b>1、4、9、16、25、36</b>（同じ数を2回かけた数）。</p><p><span class="r">○</span>は <b>%d個</b>。</p>' % c
         + calc_line(c, 36) + '<p class="mi">まちがえやすい：1×4、4×1 の「4」を忘れやすい。</p>'))

pairs = list(itertools.combinations(R6, 2))
isp = lambda n: n > 1 and all(n % k for k in range(2, n))
cs = ''.join('<span style="display:inline-block;margin:0.6mm 1.2mm;padding:0 1.5mm;%s">%d と %d（%d）</span>' % (
    'border:2px solid #c00000;border-radius:3mm;color:#c00000;font-weight:bold' if isp(a + b) else 'color:#666', a, b, a + b) for a, b in pairs)
nc = sum(isp(a + b) for a, b in pairs)
C1 = ak('C', frac(nc, 15), '<p><b>同時に</b>取り出すので「1と2」と「2と1」は同じ。組を全部書くと <b>15組</b>（かっこは和）。</p>'
        '<div style="margin:1mm 0 1.5mm;font-size:11.5pt">%s</div>' % cs
        + '<p>和が素数（2、3、5、7、11）の組に<span class="r">○</span> → <b>%d組</b>。</p>' % nc + calc_line(nc, 15, '○の組', '全部の組')
        + '<p class="mi">まちがえやすい：順番を区別して 6×5＝30 にすると、○も2倍になって答えは同じ。でも「全部15組」と数えるほうが速くて確実。</p>')

PROBS = ['<div class="prob nocol">%s</div>' % page1, '<div class="prob nocol">%s%s</div>' % (page2, page2b), '<div class="prob nocol">%s</div>' % page3,
         '<div class="prob nocol"><div class="ansh">解答・解説（全部解いてから見よう）</div>%s%s</div>' % (A1, A2),
         '<div class="prob nocol pack">%s</div>' % B11, '<div class="prob nocol pack">%s</div>' % B12, '<div class="prob nocol pack">%s</div>' % B21, '<div class="prob nocol pack">%s</div>' % B22, '<div class="prob nocol pack">%s</div>' % C1]

if __name__ == '__main__':
    B.CSS += CSS_ADD
    open(sys.argv[1], 'w').write(B.build(TITLE, PROBS, ''))
