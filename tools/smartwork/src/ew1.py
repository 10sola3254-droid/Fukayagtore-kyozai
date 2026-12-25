"""中1の英語の学校ワークで共通の型（e1k・e1f・e1h）。ew.py（読みこみ・語句など）＋ ekm.py（過去形・進行形・was／were・感嘆文）＋ ek.py（want to・look・There is など）"""
import ew
from ew import *
import ekm      # 過去形など（中1は exc＝感嘆文。名前が同じ型は ekm のほうを使う）
from ekm import becards
ek.TTL.clear(); ek.TTL.update(TTL); ek.TTL.update({'ふり返り': 'ふり返り', '確認': '教科書の確認', 'S': 'Step ', '作': '表現しよう', 'M': 'Unit のまとめ '})
ek.ttl = lambda n: next((b + n[len(a):] for a, b in ek.TTL.items() if n.startswith(a)), n)
G['nt'] = lambda it: ('', 'ここに注目', None); G['x'] = G['nt']
ek.IRR.update({x.split()[0]: x.split()[1:] for x in 'ride rode ridden|fall fell fallen|wear wore worn|hold held held|break broke broken|lose lost lost'.split('|')})
_R2 = 'skate ski close bake travel talk cook call join wait change smile laugh move rain arrive receive'.split()
ek.VB |= {'ride', 'fall', 'wear', 'hold', 'break', 'lose'} | set(_R2); ek.PAST.update({ek.ed(v): v for v in ek.VB}); ek.PP.update({ek.pp(v): v for v in ek.VB})
_nn = ek._noun
def _noun(s):
    m = re.match(r"(?:There \w+|\w+ there) ((?:one|four|five|six|seven|eight|nine|ten|twenty|a lot of|a new|a good|a big|a famous|an? \w+|not any|any) \w+)", s)
    try: return m[1] if m and not re.match(r'(any|an?) \w+$', m[1]) else _nn(s)
    except TypeError: return m[1]
ek._noun = _noun
# ---------------- 足した型
def _doq(it):
    s = it['S'][0]['pl']; m = re.match(r"(?:(What|Where|When|How|Who|Which) )?(Do|Does|do|does) (.+?) (\w+)\b", s); w, d, sj, v = m.groups(); s3 = d.lower() == 'does'
    return f'一般動詞の疑問文は、主語の前に [[{d}]] を置く。{"主語が " + sj + " なので do" if not s3 else "主語の " + sj + " は1人なので does（動詞に s はつけない）"}。' + (f'「{ek.WH.get(w, w)}」とたずねるときは [[{w}]] を最初に置く。' if w else ''), '一般動詞の疑問文', stack(form(*([(w, ek.WH.get(w, ''), 1)] if w else []), (d, '', 1), (sj, 'だれが'), (v, 'もとの形')), cards([('I・you・2人以上', 'do'), ('he・she・だれか1人', 'does')], int(s3)))
def _isadj(it):
    s = it['S'][0]['pl'].rstrip('.'); m = re.match(r"(.*?) (am|is|are) (.*)", s); sj, b, a = m.groups()
    return f'「～は…です」は [[主語 ＋ be動詞 ＋ 様子を表す単語]]。{ekm._bew(sj, b)}。', 'be動詞の文「～です」', stack(form((sj, 'だれ・何が'), (b, '～です', 1), (a, '様子', 1)), becards(b))
def _lookn(it):
    s = it['S'][0]['pl'].rstrip('.'); m = re.match(r"(.*?) (don't|doesn't) look (.*)", s); sj, d, a = m.groups(); s3 = d == 'doesn\'t'
    return f'「～に見えない」は、look の前に [[{d}]] を置く。' + (f'主語の {sj} は1人・1つなので doesn’t。looks は look にもどす。' if s3 else f'主語が {sj} なので don’t。'), '「～に見えない」の形', stack(ek.flow(('見える', f'{sj} [{"looks" if s3 else "look"}] {a}.'), ('見えない', f'{sj} [{d} look] {a}.')), cards([('I・you・2人以上', "don't"), ('he・she・it・1人（1つ）', "doesn't")], int(s3)))
G['doq'], G['isadj'], G['lookn'] = _doq, _isadj, _lookn
def _pres(it):
    s = it['S'][0]; w = s['parts'][0]; sj = s['C'][0][0]; s3 = w.endswith('s')
    return f'「いつもすること」は、いまの形で言う。' + (f'主語の {sj} は1人なので、動詞に s（es）をつけて [[{w}]]。' if s3 else f'主語が {sj} なので、そのままの形 [[{w}]]。'), '一般動詞（いまの形）', stack(form((sj, 'だれが'), (w, 'する', 1)), cards([('I・you・2人以上', 'そのままの形'), ('he・she・だれか1人', 's（es）をつける')], int(s3)))
def _dontp(it):
    s = it['S'][0]['pl']; m = re.match(r"(.*?) (don't|doesn't|do not|does not) (\w+)", s); sj, d, v = m.groups(); s3 = d.startswith('does')
    return f'「～しません」は、動詞の前に [[{d}]] を置く。' + (f'主語の {sj} は1人なので doesn’t。動詞は、もとの形の {v}。' if s3 else f'主語が {sj} なので don’t。'), '一般動詞の否定文', stack(form((sj, 'だれが'), (d, '～ない', 1), (v, 'もとの形', 1)), cards([('I・you・2人以上', "don't"), ('he・she・だれか1人', "doesn't")], int(s3)))
def _edf(it):
    pl = it['S'][0]['pl']; v, w = pl.split(' → '); k = ek.edr(v)
    return f'{v} → [[{w}]]（{ek.EDN[k]}）。', '過去形の作り方', stack(form((v, 'いま'), '→', (w, '過去', 1)), cards(ek.EDC, k))
def _ingf(it):
    v, w = it['S'][0]['pl'].split(' → '); b, k, r = ekm._ingr(w)
    return f'{v} → [[{w}]]（{r}）。', 'ing 形の作り方', stack(form((v, 'もとの形'), '→', (w, 'ing 形', 1)), cards(ekm.INGC, k))
G['ingf'] = _ingf
G['pres'], G['dontp'], G['edf'] = _pres, _dontp, _edf
for _n in list(G): G[_n] = _safe(G[_n], _n)
__all__ = [n for n in dir() if not n.startswith('__')]
