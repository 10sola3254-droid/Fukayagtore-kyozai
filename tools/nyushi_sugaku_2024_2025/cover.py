# -*- coding: utf-8 -*-
from kit import KYOSHITSU


def cover(year, kind):
    return ('<div class="prob"><div class="chunk cover"><h1>%d年 公立高校入試 数学（%s問題）くわしい解説</h1>'
            '<div class="howto"><b>使い方</b>　① 問題を読んで、まず自分で解く。② 答えを見て、合っていたら「間違えやすい！」だけ読む。'
            '③ まちがえたら、ステップを 1 つずつ読んで、式をノートに写す。緑の「←」は、その行でしたことです。</div>'
            '<p style="font-size:9pt">※入試問題の著作権は出題者および各原著作者に帰属します。解説・図の著作権は %s に帰属します。</p></div></div>' % (year, kind, KYOSHITSU))
