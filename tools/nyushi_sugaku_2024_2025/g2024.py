# -*- coding: utf-8 -*-
from kit import *
from cover import cover
import y24k as K, y24z as Z, y24d as D, y24fix as FX
TITLE = '2024 公立高校入試 数学（学力検査）くわしい解説'
COVER = cover(2024, '学力検査')
PROBS = [K.p1(), K.p2(), K.p3(), K.p4(), K.p5(), K.p6(), K.p7(), K.p8(), K.p9(),
         Z.p10(), Z.p11(), Z.p12(), Z.p13(), Z.p14(), FX.p15(), FX.p16(),
         D.g21(), D.g22(), D.d31(), D.d32(), D.d33(), FX.d41(), FX.d42()]
