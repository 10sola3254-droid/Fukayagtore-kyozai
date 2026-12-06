# -*- coding: utf-8 -*-
from kit import *
from cover import cover
import y24z as Z, y24d as D, y24s as S, y24fix as FX, y24sfig as SF
TITLE = '2024 公立高校入試 数学（学校選択）くわしい解説'
COVER = cover(2024, '学校選択')
PROBS = [S.s1('⑴'), S.s2('⑵'), SF.s3('⑶'), SF.p12('⑷'), FX.p15('⑸'), SF.s6('⑹'), S.s7('⑺'), S.s8('⑻'), Z.p10('⑼'), FX.p16('⑽'),
         S.s21('⑴'), S.s22('⑵'), D.d31('⑴'), D.d32('⑵'), D.d33('⑶'),
         SF.k41('⑴'), SF.k42a('⑵①'), SF.k42b('⑵②'), FX.d41('⑴', '大問5'), SF.s52('⑵')]
