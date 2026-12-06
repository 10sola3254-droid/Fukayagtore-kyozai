# -*- coding: utf-8 -*-
from lib import *
import p_keisan as K, p_zukei as Z, p_dai2 as D2, p_dai345 as D, p_rittai as R
TITLE = '2026 公立高校入試 数学（学校選択）くわしい解説'
COVER = ''  # ひろの指示（2026-12-06）：「使い方」の表紙はなし。1ページ目から問1
PROBS = [K.s1('⑴'), K.s2('⑵'), K.s3('⑶'), Z.p11('⑷'), Z.p12('⑸'), K.s6('⑹'), Z.s7('⑺'), Z.s8('⑻'), R.s9('⑼'), Z.p16('⑽'),
         D2.s21('⑴'), D2.s22('⑵'), D.d31('⑴'), D.d32('⑵'), D.d33('⑶'), D.d41('⑴'), D.d42('⑵'), D.s43('⑶'), R.s51('⑴'), R.s52('⑵')]
