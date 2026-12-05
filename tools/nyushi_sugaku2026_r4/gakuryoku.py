# -*- coding: utf-8 -*-
from lib import *
import p_keisan as K, p_zukei as Z, p_dai2 as D2, p_dai345 as D
TITLE = '2026 公立高校入試 数学（学力検査）くわしい解説'
COVER = ('<div class="prob"><div class="chunk cover"><h1>2026年 公立高校入試 数学（学力検査問題）くわしい解説</h1>'
         '<div class="howto"><b>使い方</b>　① 問題を読んで、まず自分で解く。② 答えを見て、合っていたら「間違えやすい！」だけ読む。'
         '③ まちがえたら、ステップを 1 つずつ読んで、式をノートに写す。緑の「←」は、その行でしたことです。</div>'
         '<p style="font-size:9pt">※入試問題の著作権は出題者および各原著作者に帰属します。解説・図の著作権は %s に帰属します。</p></div></div>' % KYOSHITSU)
PROBS = [K.p1(), K.p2(), K.p3(), K.p4(), K.p5(), K.p6(), K.p7(), K.p8(), K.p9(),
         Z.p10(), Z.p11(), Z.p12(), Z.p13(), Z.p14(), Z.p15(), Z.p16(),
         D2.g21(), D2.g22(), D.d31(), D.d32(), D.d33(), D.d41(), D.d42()]
