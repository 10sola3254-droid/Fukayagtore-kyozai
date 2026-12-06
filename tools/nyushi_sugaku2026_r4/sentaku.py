# -*- coding: utf-8 -*-
from lib import *
import p_keisan as K, p_zukei as Z, p_dai2 as D2, p_dai345 as D, p_rittai as R
TITLE = '2026 公立高校入試 数学（学校選択）くわしい解説'
COVER = ('<div class="prob"><div class="chunk cover"><h1>2026年 公立高校入試 数学（学校選択問題）くわしい解説</h1>'
         '<div class="howto"><b>使い方</b>　① 問題を読んで、まず自分で解く。② 答えを見て、合っていたら「間違えやすい！」だけ読む。'
         '③ まちがえたら、ステップを 1 つずつ読んで、式をノートに写す。緑の「←」は、その行でしたことです。</div>'
         '<p style="font-size:9pt">※入試問題の著作権は出題者および各原著作者に帰属します。解説・図の著作権は %s に帰属します。</p></div></div>' % KYOSHITSU)
PROBS = [K.s1('⑴'), K.s2('⑵'), K.s3('⑶'), Z.p11('⑷'), Z.p12('⑸'), K.s6('⑹'), Z.s7('⑺'), Z.s8('⑻'), R.s9('⑼'), Z.p16('⑽'),
         D2.s21('⑴'), D2.s22('⑵'), D.d31('⑴'), D.d32('⑵'), D.d33('⑶'), D.d41('⑴'), D.d42('⑵'), D.s43('⑶'), R.s51('⑴'), R.s52('⑵')]
