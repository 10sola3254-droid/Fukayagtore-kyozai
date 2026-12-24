"""はじめの Study・Check（左ページ）の解説。中身は st2.py（中2）・st1.py（中1）。
   ST[Section] = lambda: (Study の html, Check の html)。どちらも STEP1 の前に入る。
   Check の穴うめ（ア・イ…）の答えは C(html, 'ア 〇〇', 'イ 〇〇' …) で、まとめて「穴うめの答え」に出す。"""
import re
import lib as L
from lib import *
def ana(*a): return '<div class="ana" data-d="5" data-pc="0" data-n="穴うめの答え"><b>穴うめの答え</b>' + ''.join(f'<span><i>{x.split(" ", 1)[0]}</i>{T(x.split(" ", 1)[1])}</span>' for x in a) + '</div>'
def add(h, x):
    """問題の枠の中（やさしい解説は答えの前、くわしい解説は最後）に x を足す。枠が2つ以上なら、うしろにならべる"""
    if len(re.findall(r'<div class="q ', h)) != 1: return h + x
    x = x.replace(' data-d="5" data-pc="0" data-n="穴うめの答え"', '')
    if MODE['ez']: i = h.rindex('<div class="an">'); return h[:i] + x + h[i:]
    i = h.rindex('</div>'); return h[:i] + x + h[i:]
def C(h, *a): return add(h, ana(*a))
def install(ST):
    ez = __import__('ez') if MODE['ez'] else None
    for k, (no, t, p, b) in enumerate(L.SECS):
        n = int(no); x = ''
        for name, f in zip(('Study', 'Check'), ST[n]): x += brow(name) + f()
        if ez:
            y, ask, tip = ez.SEC[no] if no in ez.SEC else ez.SEC[n]
            x = x.replace('<!--ASK-->', T(ask)).replace('<!--TIP-->', T(tip)).replace('<!--KG-->', T(y))
        i = b.index('<div class="bw d1"'); L.SECS[k] = (no, t, p, b[:i] + x + b[i:])
