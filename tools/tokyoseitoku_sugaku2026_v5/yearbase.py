# -*- coding: utf-8 -*-
"""v3 の原稿を読みこんで新しい形にし、問題ごとの作り直し（OV）で置きかえる"""
import sys, importlib
import compat
sys.modules['engine'] = compat
from compat import *


def make(year, OV, nocol=(), style2=False):
    compat.STYLE2 = style2
    mod = importlib.import_module('v3_y%d' % year)
    title = '東京成徳大深谷高校 %d年度 数学 くわしい解説' % year
    probs = []
    for no, daimon, pr in compat.groups(mod.G):
        if no in OV:
            probs.append(OV[no](daimon, pr))
        else:
            probs.append(compat.convert(pr, daimon, nocol=no in nocol))
    cover = ('<div class="prob"><div class="chunk cover"><h1>%s</h1>'
             '<div class="howto"><b>使い方</b>　① 問題を読んで、まず自分で解く。② 答えを見て、合っていたら「間違えやすい！」だけ読む。'
             '③ まちがえたら、ステップを 1 つずつ読んで、式をノートに写す。緑の「←」は、その行でしたことです。</div>'
             '<p style="font-size:9pt">※配点は学校が公表していないため、のせていません。入試問題の著作権は出題者および各原著作者に帰属します。解説・図の著作権は %s に帰属します。</p></div></div>' % (title, KYOSHITSU))
    if style2:
        cover = ''
    return title, probs, cover


def H(daimon, pr, title=None, unit=None, fig=None, figw=58, ans=None, q=None, after_q=''):
    """頭（大問見出し＋見出し＋問題＋答え）。v3 の問題文・答えをそのまま使う"""
    u, _, t = pr.title.partition('｜')
    f = pr.fig if fig is None else fig
    h = (section(M(daimon)) if daimon else '') + head(M(unit or u), '大問' + zen(pr.no), M(title or t))
    return h + mondai(M(q or pr.q), f, figw if f else None) + after_q + answer(M(ans or pr.ans))
