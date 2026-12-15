# -*- coding: utf-8 -*-
from kit2 import *
from cover import cover
import y21z as Z, y21d as D, s21 as S
TITLE = '2021 公立高校入試 数学（学校選択）くわしい解説'
COVER = cover(2021, '学校選択')
PROBS = [S.s1('⑴'), S.s2('⑵'), S.s3('⑶'), Z.p10('⑷'), Z.p13('⑸'), Z.p15('⑹'), S.s7('⑺'), S.s8('⑻'), S.s9('⑼'), S.s10('⑽'),
         S.s21('⑴'), S.s22('⑵'), S.s31('⑴'), S.s32('⑵'),
         D.d42('⑴'), S.s42('⑵'), D.d43('⑶', fig_hh=True), S.s51('⑴'), S.s52('⑵'), S.s53('⑶')]
