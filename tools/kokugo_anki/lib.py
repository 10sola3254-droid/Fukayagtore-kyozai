# -*- coding: utf-8 -*-
"""国語Gトレ「入試に出る暗記」共通の組版（HTML → render.js で PDF）

1ページ＝ page(帯, 中身)。中身があふれると render.js が「⚠ Nページ あふれ」と出す。
帯は Gトレの共通形式：解説／確認問題／解答・解説／チェックテスト
"""
import html as _h
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = '#8b2e4a'      # 国語の色（えんじ）
RED = '#d32f2f'

CSS = """
@page { size: A4; margin: 0 }
* { box-sizing: border-box }
body { margin: 0; font-family: 'BIZ UDPGothic', 'IPAPGothic', sans-serif; color: #222; font-size: 11.5pt; line-height: 1.6 }
.page { width: 210mm; height: 297mm; padding: 9mm 11mm 8mm; position: relative; page-break-after: always; overflow: hidden; display: flex; flex-direction: column }
.page:last-child { page-break-after: auto }
.top { display: flex; align-items: center; gap: 2.5mm; border-bottom: 2px solid MAIN; padding-bottom: 1.5mm; margin-bottom: 3mm }
.chip { background: MAIN; color: #fff; font-weight: bold; font-size: 9pt; padding: 0.6mm 2mm; border-radius: 1mm; white-space: nowrap }
.ttl { font-weight: bold; font-size: 13.5pt; color: MAIN; flex: 1 }
.band { font-weight: bold; font-size: 10.5pt; color: #fff; padding: 0.8mm 3mm; border-radius: 1mm; white-space: nowrap }
.band.k { background: #1565c0 } .band.q { background: #2e7d32 } .band.a { background: #c62828 } .band.t { background: #6a1b9a }
.body { flex: 1; overflow: hidden }
.foot { white-space: nowrap; display: flex; justify-content: space-between; font-size: 8pt; color: #666; border-top: 0.6px solid #bbb; padding-top: 1mm; margin-top: 2mm }
.foot b { font-size: 10pt; color: #333 }
h2 { font-size: 12.5pt; margin: 3.5mm 0 2mm; padding: 0.6mm 0 0.6mm 2.5mm; border-left: 2.2mm solid MAIN; background: #f7eef1 }
h2:first-child { margin-top: 0 }
h3 { font-size: 11.5pt; margin: 2.5mm 0 1.2mm; color: MAIN }
p { margin: 1mm 0 }
.box { border: 1.2px solid #999; border-radius: 2mm; padding: 2mm 3mm; margin: 2mm 0; background: #fff }
.point { border: 1.6px solid MAIN; border-radius: 2mm; padding: 2mm 3mm; margin: 2mm 0; background: #fdf6f8 }
.point .pl { display: inline-block; background: MAIN; color: #fff; font-weight: bold; font-size: 9.5pt; padding: 0 2mm; border-radius: 1mm; margin-right: 1.5mm }
.hint { border: 1px dashed #43a047; background: #f1f8e9; border-radius: 1.5mm; padding: 1mm 2.5mm; margin: 1.2mm 0; font-size: 10.5pt }
.hint::before { content: '💡ヒント　'; color: #2e7d32; font-weight: bold }
.miss { border: 1.2px solid #e65100; background: #fff3e0; border-radius: 1.5mm; padding: 1mm 2.5mm; margin: 1.5mm 0; font-size: 10.5pt }
.miss::before { content: '⚠ 間違えやすい！　'; color: #e65100; font-weight: bold }
.ans { color: RED; font-weight: bold }
.mk { background: #fff59d }
.q { margin: 2mm 0 1mm; font-weight: bold }
.qn { display: inline-block; background: #2e7d32; color: #fff; font-size: 9.5pt; padding: 0 1.8mm; border-radius: 1mm; margin-right: 1.5mm }
.qn.t { background: #6a1b9a } .qn.n { background: #1565c0 }
.line { border-bottom: 1px solid #999; height: 8mm; margin: 0.5mm 0 1.5mm 6mm }
.prob { background: #f2f2f2; border: 1px solid #ccc; border-radius: 1.5mm; padding: 1mm 2.5mm; margin: 1.5mm 0; font-size: 10.5pt }
.prob::before { content: '問題　'; color: #555; font-weight: bold }
table.t { border-collapse: collapse; width: 100%; margin: 1.5mm 0; font-size: 10.5pt }
table.t th { background: MAIN; color: #fff; font-weight: bold; padding: 0.8mm 1.5mm; border: 0.6px solid #fff }
table.t td { border: 0.6px solid #bbb; padding: 0.8mm 1.5mm; vertical-align: middle }
table.t tr:nth-child(even) td { background: #faf6f7 }
.kobun { font-family: 'BIZ UDPMincho', serif; font-size: 12.5pt; line-height: 2 }
.step { display: flex; gap: 2mm; align-items: flex-start; margin: 1.2mm 0 }
.step .sn { background: #1565c0; color: #fff; font-weight: bold; font-size: 9.5pt; padding: 0.3mm 1.8mm; border-radius: 1mm; white-space: nowrap; margin-top: 0.6mm }
.step .sb { flex: 1 }
.cols { display: flex; gap: 3mm } .cols > * { flex: 1; min-width: 0 }
.fig { text-align: center; margin: 1.5mm 0 }
.small { font-size: 9.5pt; color: #555 }
ruby rt { font-size: 50%; color: #555 }
""".replace('MAIN', MAIN).replace('RED', RED)

BANDS = {'k': '解説', 'q': '確認問題', 'a': '解答・解説', 't': 'チェックテスト', 'ta': 'テストの解答・解説'}


class Doc:
    def __init__(self, no, title, sub='', short=''):
        self.no, self.title, self.sub, self.pages = no, title, sub, []
        self.short = short or title.split('（')[0]

    def page(self, kind, body):
        self.pages.append((kind, body))

    def html(self):
        out = []
        n = len(self.pages)
        for i, (kind, body) in enumerate(self.pages):
            cls = 'a' if kind == 'ta' else kind
            out.append(
                '<div class="page"><div class="top"><span class="chip">中3 国語</span>'
                '<span class="ttl">国語%s　%s</span><span class="band %s">%s</span></div>'
                '<div class="body">%s</div>'
                '<div class="foot"><span>国語Gトレ　入試に出る暗記　%s　　© 学習空間　深谷上柴教室　無断転載・複製・配布を禁じます</span><b>p. %d / %d</b></div></div>'
                % (self.no, self.title, cls, BANDS[kind], body, self.short, i + 1, n))
        return ('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body>%s</body></html>'
                % (_h.escape(self.title), CSS, ''.join(out)))

    def build(self, out_pdf):
        hp = os.path.splitext(out_pdf)[0] + '.html'
        open(hp, 'w').write(self.html())
        subprocess.run(['node', os.path.join(HERE, 'render.js'), hp, out_pdf], check=True)


# ---------- 部品 ----------
def h2(t): return '<h2>%s</h2>' % t
def h3(t): return '<h3>%s</h3>' % t
def box(t, cls='box', style=''): return '<div class="%s" style="%s">%s</div>' % (cls, style, t)
def point(label, t): return '<div class="point"><span class="pl">%s</span>%s</div>' % (label, t)
def hint(t): return '<div class="hint">%s</div>' % t
def miss(t): return '<div class="miss">%s</div>' % t
def ans(t): return '<span class="ans">%s</span>' % t
def mk(t): return '<span class="mk">%s</span>' % t
def prob(t): return '<div class="prob">%s</div>' % t
def lines(n=1): return '<div class="line"></div>' * n


def q(num, text, kind=''):
    return '<div class="q"><span class="qn %s">%s</span>%s</div>' % (kind, num, text)


def table(rows, head=True, widths=None, style=''):
    h = '<table class="t" style="%s">' % style
    if widths:
        h += '<colgroup>' + ''.join('<col style="width:%s">' % w for w in widths) + '</colgroup>'
    for i, r in enumerate(rows):
        tag = 'th' if head and i == 0 else 'td'
        h += '<tr>' + ''.join('<%s>%s</%s>' % (tag, c, tag) for c in r) + '</tr>'
    return h + '</table>'


def steps(items):
    return ''.join('<div class="step"><span class="sn">%s</span><div class="sb">%s</div></div>' % it for it in items)


def cols(*xs): return '<div class="cols">%s</div>' % ''.join('<div>%s</div>' % x for x in xs)
def fig(svg): return '<div class="fig">%s</div>' % svg


def svg(w, h, body, scale=1.0):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%gmm" height="%gmm" viewBox="0 0 %g %g" '
            'font-family="BIZ UDPGothic, sans-serif">%s</svg>' % (w * scale, h * scale, w * 4, h * 4, body))


# SVG の小部品（座標は 1mm = 4）
def rect(x, y, w, h, fill='#fff', stroke='#888', sw=2, r=8):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"/>' % (x, y, w, h, r, fill, stroke, sw)


def text(x, y, t, size=16, fill='#222', anchor='middle', bold=False, font=None):
    f = ' font-family="%s"' % font if font else ''
    return '<text x="%g" y="%g" font-size="%g" fill="%s" text-anchor="%s"%s%s>%s</text>' % (
        x, y, size, fill, anchor, ' font-weight="bold"' if bold else '', f, t)


def arrow(x1, y1, x2, y2, color='#555', sw=3, head=10):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - head * math.cos(a - 0.45), y2 - head * math.sin(a - 0.45))
    p2 = (x2 - head * math.cos(a + 0.45), y2 - head * math.sin(a + 0.45))
    return ('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g"/>'
            '<polygon points="%g,%g %g,%g %g,%g" fill="%s"/>' % (x1, y1, x2 - 0.6 * head * math.cos(a), y2 - 0.6 * head * math.sin(a), color, sw,
                                                                x2, y2, p1[0], p1[1], p2[0], p2[1], color))


def esc(t): return _h.escape(t)


def kai_l(num, answer, st, ms=''):
    """解答・解説の1問：番号＋答え（赤）＋ステップ＋間違えやすい"""
    return ('<div class="q"><span class="qn">%s</span>答え　<span class="ans">%s</span></div>' % (num, answer)
            + steps(st) + (miss(ms) if ms else ''))


def dbl(t): return '<span style="text-decoration:underline double">%s</span>' % t
