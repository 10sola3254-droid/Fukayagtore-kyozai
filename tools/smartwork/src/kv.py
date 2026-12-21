"""中1スマートワーク やさしい解説：表面積・体積（86〜89）のコマ（1コマ＝1つの計算＋そのわけの図）"""
from fractions import Fraction as Fr
from d1 import *
import vz as V
F = lambda a, b: '{{%s|%s}}' % (a, b)
H2 = F(1, 2); H3 = F(1, 3)
def pi(c):
    c = Fr(c); return ('' if c == 1 else str(c.numerator)) + 'π' if c.denominator == 1 else F(c.numerator, c.denominator) + 'π'
SQ = lambda e: [(0, 0), (e, 0), (e, e), (0, e)]

# 底面：k＝'rt' 直角三角形（b, h）／'re' 長方形（w, h）／'ci' 円（r）／'any' 面積だけわかっている。poly＝見取図の底面、hm＝見取図の高さ、apex＝錐の頂点
def basefig(bk, val=None):
    k = bk['k']
    if k == 'rt': return V.halfrect(bk['b'], bk['h'], f'{bk["b"]}cm', f'{bk["h"]}cm', val=val)
    if k == 're': return V.gridrect(bk['w'], bk['h'], f'{bk["w"]}cm', f'{bk["h"]}cm', val=val)
    if k == 'ci': return V.circS(bk['r'], val=val)
    P = [(x * 40, y * 40) for x, y in bk['poly']]; c = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))
    return fit(pg(P, FY, INK, 1.6, op=.9) + (V.stx(c[0], c[1], val, 12, RED, b=True) if val else ''), P, 8)
def basewhy(bk):
    k = bk['k']
    if k == 'rt': return f'長方形（{bk["b"]}×{bk["h"]}＝{bk["b"] * bk["h"]}）の半分'
    if k == 're': return f'1cm² のマスが、たて{bk["h"]}×横{bk["w"]}＝{bk["w"] * bk["h"]}こ'
    if k == 'ci': return f'{bk["r"]}×{bk["r"]}＝{bk["r"] ** 2}。黄色の正方形の π こ分'
    return ''
def icon(bk, z=.42):
    if bk['k'] == 'ci': return V.disc(18)
    return shrink(basefig(bk), z)
def box(w, h, col=FB, u=None):
    u = u or min(6, 70 / w); return fit(V.rc(0, 0, w * u, h * u, col, INK, 1.4, .85), [(0, 0), (w * u, h * u)], 4)
def stackfig(bk, n, top, hl):
    if bk['k'] == 'ci': return V.cyl_layers(n, top, hl)
    return V.layers(bk['poly'], bk['hm'], n, top, hl, bk.get('sc', 30))
def infig(bk):
    if bk['k'] == 'ci': return V.cone_in(bk.get('rp', 36), bk.get('hp', 60))
    return V.pyr_in(bk['poly'], bk['apex'], bk.get('sc', 30))

def vol_item(b, h, bk, v, unit='cm'):
    return ('[[体積]]＝底面積×高さ', f'底面積 {b}cm² で、厚さ 1cm の板 → 1まい {b}cm³\nそれを {h}まい 積む\n{b}×{h}＝[[{v}（cm³）]]', stackfig(bk, h, f'{b}cm²', f'{h}cm（{h}まい）'))
def sum_item(parts, total, title='[[表面積]]＝全部の面をたす', memo=''):
    """parts＝[(小さい図, 値)]"""
    row = []
    for i, (f, v) in enumerate(parts): row += (['＋'] if i else []) + [(f, v)]
    return (title, '＋'.join(str(v) for _, v in parts) + f'＝[[{total}（cm²）]]' + (f'\n<<{memo}>>' if memo else ''), V.oprow(*row, f'＝ {total}'))

def pv_items(base, bexpr, per, ws, h, bk, netf, what):
    side = per * h; S_ = base * 2 + side; it = []
    if 'S' in what:
        it += [('[[底面積]]（底面1つ分）', f'{bexpr}＝{base}（cm²）\n<<{basewhy(bk)}>>', basefig(bk, f'{base}cm²')),
               ('側面をひらくと、[[1つの長方形]]', f'たて＝高さ {h}cm\n横＝底面のまわりの長さ\n{"＋".join(map(str, ws))}＝{per}（cm）', netf),
               ('[[側面積]]＝たて×横', f'{h}×{per}＝{side}（cm²）', V.rectS(per, h, f'{per}cm', f'{h}cm', f'{side}cm²')),
               sum_item([(icon(bk), base), (icon(bk), base), (box(per, h), side)], S_, '[[表面積]]＝底面2つ＋側面', f'式で書くと　{base}×2＋{side}')]
    if 'V' in what: it.append(vol_item(base, h, bk, base * h))
    return it

def v3_items(bname, bexpr, base, h, bk, pi_, with_base=True):
    b = pi(base) if pi_ else str(base); col = pi(base * h) if pi_ else str(base * h); v = pi(Fr(base * h, 3)) if pi_ else str(Fr(base * h, 3)); it = []
    if with_base: it.append((f'[[底面積]]（{bname}）', f'{bexpr}＝{b}（cm²）\n<<{basewhy(bk)}>>', basefig(bk, f'{b}cm²' if not pi_ else b)))
    it += [('同じ底面・同じ高さの[[柱]]（点線）を考える', f'柱の体積＝底面積×高さ\n{b}×{h}＝{col}（cm³）', infig(bk)),
           (f'錐の体積は、柱の {H3}', f'{col}×{H3}＝[[{v}（cm³）]]\n<<錐に水を入れて柱にうつすと、3ばいでちょうどいっぱい>>\n<<1つの式にすると　{H3}×{b}×{h}>>', V.tape(3, 1, col, v, '柱 ', '錐 ', W=180, each=v))]
    return it

def s4_items(a, m, exp):
    base = a * a; one = Fr(a * m, 2); side = one * 4
    return [('[[底面積]]（正方形）', f'{a}×{a}＝{base}（cm²）\n<<1cm² のマスが、たて{a}×横{a}＝{base}こ>>', V.gridrect(a, a, f'{a}cm', f'{a}cm', val=f'{base}cm²')),
            ('側面の三角形[[1つ分]]', f'長方形（{a}×{m}＝{a * m}）の半分\n{H2}×{a}×{m}＝{one}（cm²）', V.halfrect(a, m, f'{a}cm', f'{m}cm', 'iso', val=f'{one}cm²')),
            ('同じ三角形が[[4つ]]', f'{one}×4＝{side}（cm²）\n<<ひらくと、正方形のまわりに三角形が4つ>>', V.pynet(a, m, str(one))),
            ('[[表面積]]＝底面＋側面', f'{base}＋{side}＝[[{exp}（cm²）]]\n<<錐の底面は1つだけ>>', V.pynet(a, m, str(one), str(base)))]

def ang_items(m, r, netf):
    """円錐の展開図：おうぎ形の中心角（弧＝底面の円周 から）"""
    f = Fr(r, m); n_, k_ = f.denominator, f.numerator; a = 360 * r // m; fq = F(k_, n_)
    return [('おうぎ形の弧の長さ＝底面の[[円周]]', '組み立てると、[[赤い弧]]は[[青い円]]にぴったり1周まきつく\nだから、長さが同じ', netf),
            ('2つの円周を出す', f'底面（半径 {r}cm）の円周：2π×{r}＝[[{2 * r}π]]\nおうぎ形のもとの円（半径 {m}cm）の円周：2π×{m}＝[[{2 * m}π]]', V.hs(V.cap(V.circL(r, 24), '底面'), V.cap(V.circL(m, 38), 'もとの円'))),
            (f'弧は、もとの円周の {fq}', f'弧 {2 * r}π は、円周 {2 * m}π の {F(2 * r, 2 * m)}＝{fq}\n中心角も、360° の {fq}\n360×{fq}＝[[{a}]]（°）', V.hs(V.tape(n_, k_, f'{2 * m}π', f'{2 * r}π', '円周 ', '弧 ', W=170, each=pi(Fr(2 * m, n_))), V.pie(a, 90 - a / 2, 36))),
            ('方程式でも同じになる', f'中心角を a° とすると　2π×{m}×{F("a", 360)}＝2π×{r}\n両方を 2π でわる：{m}×{F("a", 360)}＝{r}\n両方に 360 をかける：{m}a＝{r * 360}\na＝[[{a}]]', V.balstep(f'2π×{m}×' + F('a', 360), f'2π×{r}', '両方を 2π でわる', f'{m}×' + F('a', 360), str(r)))], a
def cone_s_items(m, r, a):
    """円錐の表面積：底面の円＋側面のおうぎ形（半径 m・中心角 a）"""
    f = Fr(a, 360); n_, k_ = f.denominator, f.numerator; fq = F(k_, n_); side = m * m * f; base = r * r
    return [('[[底面積]]（円）', f'π×{r}×{r}＝{pi(base)}（cm²）\n<<{r}×{r}＝{base}。黄色の正方形の π こ分>>', V.circS(r, 36, val=pi(base))),
            (f'[[側面積]]＝半径 {m}cm の円の {fq}', f'円の面積＝π×{m}×{m}＝{pi(m * m)}\nその {fq} → {pi(m * m)}×{fq}＝{pi(side)}（cm²）\n<<1つの式にすると　π×{m}²×{F(a, 360)}>>', V.hs(V.pie(a, 90 - a / 2, 38, each=pi(Fr(m * m, n_)), deg=False), V.tape(n_, k_, pi(m * m), pi(side), '円の面積 ', 'おうぎ形 ', W=170, each=pi(Fr(m * m, n_))))),
            sum_item([(V.disc(16), pi(base)), (V.sect(a, 30), pi(side))], pi(base + side), '[[表面積]]＝底面＋側面', '錐の底面は1つだけ')]

def sp_items(r):
    S_ = 4 * r * r; Vv = Fr(4 * r ** 3, 3)
    r3 = r ** 3; L = [f'{F(4, 3)}π×{r3}']
    if r > 1: L.append(f'＝{F(f"4×{r3}", 3)}π')
    if Vv.denominator == 1: L += [f'＝{F(4 * r3, 3)}π', f'＝[[{pi(Vv)}（cm³）]] <<{4 * r3} は 3 でわりきれる>>']
    else: L.append(f'＝[[{pi(Vv)}（cm³）]] <<わりきれないので、分数のまま>>')
    calc = '\n'.join(L)
    return [(f'まず、半径 {r}cm の[[円]]の面積', f'π×{r}×{r}＝{pi(r * r)}（cm²）\n<<{r}²＝{r}×{r}＝{r * r}>>', V.circS(r, 36, val=pi(r * r))),
            ('球の表面積は、その円の[[4つ分]]', f'{pi(r * r)}×4＝[[{pi(S_)}（cm²）]]\n<<公式　4πr²＝4×(π×r×r)>>', V.oprow((ball(28, pad=6), '球の表面'), '＝', (V.circ4(pi(r * r)), '同じ半径の円 4つ'))),
            (f'{r}³＝{r}×{r}×{r}（1辺 {r}cm の[[立方体]]）', f'{r}×{r}×{r}＝{r ** 3}\n<<1cm³ の小さい立方体が {r ** 3}こ>>', V.cubefig(r, f'{r}cm')),
            ('球の体積は、その立方体の ' + F(4, 3) + 'π 倍', calc + f'\n<<公式　{F(4, 3)}πr³。{F(4, 3)}π は約4.2>>', V.oprow((V.cubefig(r, '', grid=False, z=.5), str(r ** 3)), '× ' + F(4, 3) + 'π ＝', (ball(28, pad=6), pi(Vv))))]
