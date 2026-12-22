"""学校ワークの図形・証明の共通部品（くわしい解説・やさしい解説の両方で動く）。w_○○.py から使う。"""
from lib import *
import ez
from c1 import PPB, GJ
import vz as V
C3, C2, C1 = '[[3組の辺]]', '[[2組の辺とその間の角]]', '[[1組の辺とその両端の角]]'
def setup(secs): ez.SEC.update(secs)
def fin(c, cong, last, kind='辺の長さ'):
    """証明のおわりの文"""
    return f'①、②、③から、{c}が、それぞれ等しいので、\n{cong}' + (f'\n合同な図形では、対応する{kind}は等しいので、\n{last}' if last else '')
def kk(no, text, a, b, body, f='', ft=''):
    """仮定と結論。a＝仮定、b＝結論、f＝問題の図、ft＝2つ目のステップの図"""
    return q(no, text, f'仮定　{a}<br>結論　{b}', step(1, '「ならば」の前と後ろに分ける', '前（青）＝[[仮定]]（わかっていること）\n後ろ（オレンジ）＝[[結論]]（言いたいこと）', ez.gyfig(a, b)), *([step(2, '図で見る', body, ft or f)] if body else []), f=f)
def aq(no, text, ans, base, given, S, ms='', fk={}):
    """角度：S＝[(題, 説明, その時に書きこむ角 {}, 色をつける辺など {})…]"""
    out = []; call = dict(given); ang = {}
    for i, (t, b, add, *ex) in enumerate(S, 1):
        call = {k: (v if k in given else re.sub('^[rbgo]:', '', v)) for k, v in call.items()}; call.update(add); ang.update({k: '1' + (v[0] if v[1:2] == ':' else 'k') for k, v in call.items()})
        kw = dict(base); kw.update(ex[0] if ex else {}); kw['w'] = min(base.get('w', 180) * 1.05, 215)
        out.append(step(i, t, b, fig(call=call, ang=ang, **kw)))
    return q(no, text, ans, *out, miss(ms) if ms else '', f=fig(call=given, **{**base, 'h': min(base.get('h', 150), 150)}))
def bar180(segs, total='180°'): return V.stackbar(segs, W=230, total=total)
