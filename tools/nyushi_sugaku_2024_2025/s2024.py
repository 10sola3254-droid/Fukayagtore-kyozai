# -*- coding: utf-8 -*-
from kit import *
from cover import cover
import y24z as Z, y24d as D, y24s as S, y24fix as FX
TITLE = '2024 公立高校入試 数学（学校選択）くわしい解説'
COVER = cover(2024, '学校選択')
PROBS = [S.s1('⑴'), S.s2('⑵'), S.s3('⑶'), Z.p12('⑷'), FX.p15('⑸'), S.s6('⑹'), S.s7('⑺'), S.s8('⑻'), Z.p10('⑼'), FX.p16('⑽'),
         S.s21('⑴'), S.s22('⑵'), D.d31('⑴'), D.d32('⑵'), D.d33('⑶'),
         S.k41('⑴'), S.k42a('⑵①'), S.k42b('⑵②'), FX.d41('⑴', '大問5'), S.s52('⑵')]
