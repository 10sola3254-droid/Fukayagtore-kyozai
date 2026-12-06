# -*- coding: utf-8 -*-
from lib import *
import p_keisan as K, p_zukei as Z, p_dai2 as D2, p_dai345 as D
TITLE = '2026 公立高校入試 数学（学力検査）くわしい解説'
COVER = ''  # ひろの指示（2026-12-06）：「使い方」の表紙はなし。1ページ目から問1
PROBS = [K.p1(), K.p2(), K.p3(), K.p4(), K.p5(), K.p6(), K.p7(), K.p8(), K.p9(),
         Z.p10(), Z.p11(), Z.p12(), Z.p13(), Z.p14(), Z.p15(), Z.p16(),
         D2.g21(), D2.g22(), D.d31(), D.d32(), D.d33(), D.d41(), D.d42()]
