# -*- coding: utf-8 -*-
"""2022 学力検査 大問1 ⑼〜⒃（学校選択と共通のものは no・unit を変えて使う）"""
import math
from kit2 import *
from y23z import plane, curve

YEL = '#fff59d'


# ---------- ⑼ 円周角 ----------
CO, CR = (150, 135), 95
CA, CC, CB = P2(CO, CR, 15), P2(CO, CR, 165), P2(CO, CR, 68)


def fig9(stage):
    O, A, C, B = CO, CA, CC, CB
    s = circle(O, CR)
    if stage == 1:
        # 下側（220°）の中心角
        s += '<path d="M%.1f %.1f L%.1f %.1f A28 28 0 1 0 %.1f %.1f Z" fill="#ffe0b2" stroke="%s" stroke-width="1.8"/>' % (
            O[0], O[1], *polar(O, 28, 165), *polar(O, 28, 15), ORG)
        s += arrow_label((O[0] + 70, O[1] + 70), polar(O, 22, -90), '360°−140°\n＝220°', 13, ORG)
        s += arcpath(O, CR, 165, 375, ORG, 4) if False else ''
        s += '<path d="M%.1f %.1f A%d %d 0 1 0 %.1f %.1f" fill="none" stroke="%s" stroke-width="4" opacity="0.7"/>' % (
            *C, CR, CR, *A, ORG)
    s += line(O, A) + line(O, C) + line(B, A) + line(B, C)
    if stage == 0:
        s += angmark(O, C, A, 18, '#000', 1.4, label='140°', lsize=13, ldist=30)
    else:
        s += angmark(O, C, A, 16, '#999', 1.2)
        s += L(O, '140°', 0, -26, 12, '#999')
    if stage == 2:
        s += angmark(B, C, A, 22, RED, 2, fill='#ffcdd2', label='220°÷2\n＝110°', lsize=13, lcolor=RED, at=(B[0] + 75, B[1] - 8))
        s += '<path d="M%.1f %.1f A%d %d 0 1 0 %.1f %.1f" fill="none" stroke="%s" stroke-width="4" opacity="0.7"/>' % (
            *C, CR, CR, *A, ORG)
        s += L(polar(CO, CR + 16, -90), 'この弧に対する角', 0, 4, 12, ORG, 'bold')
    elif stage == 0:
        s += angmark(B, C, A, 16, '#000', 1.2) + L(B, 'x', 2, 30, 14)
    s += dot(O, 3.5) + L(O, 'O', 0, 16) + L(A, 'A', 12, 2) + L(C, 'C', -12, 2) + L(B, 'B', 4, -10)
    return svg(300, 260 if stage else 245, s)


def p9(no='⑼'):
    h = head('円', U1 + no, '円周角は中心角の半分')
    h += mondai('右の図において，点Oは円の中心で，3点A，B，Cは円Oの円周上の点です。このとき，∠x の大きさを求めなさい。（4点）', fig9(0), 56) + answer('110°')
    h += koushiki('円周角の定理', '<p><b>円周角＝同じ弧に対する中心角の半分</b></p><p class="g">「同じ弧」を見ることが大事。∠x（B の角）がはさむ弧は、B と反対側の弧（下側）。</p>')
    h += kata(['∠x がはさんでいる弧（B の反対側、下の弧）を見つける', 'その弧に対する中心角を求める：360°−140°', '半分にする'])
    st1 = step(1, '∠x に対する中心角を求める', '<p>140° は上側（B の側）の弧に対する中心角。∠x がはさむのは<b>下側</b>の弧。</p>' + calc([
        (r'360^\circ-140^\circ=220^\circ', '1 回転は 360°'),
    ]) + bigfig(fig9(1), 62))
    st2 = step(2, '半分にする', calc([
        (r'\angle x=\dfrac{220^\circ}{2}=110^\circ', '円周角は中心角の半分'),
    ]) + bigfig(fig9(2), 62))
    return problem([h, st1, st2 + miss(['× 140°÷2＝70° → ○ 140° は B 側の弧の中心角。∠x は反対側の弧（220°）', '× 360°−70° など → ○ 先に中心角 220° を出してから半分'])])


# ---------- ⑽ グラフと符号 ----------
def fig10(stage):
    s, P = plane(130, 115, 15, (-7.5, 7.5), (-7, 7.2))
    s += curve(P, lambda x: -6 / x, 0.85, 7.3) + curve(P, lambda x: -6 / x, -7.3, -0.85)
    s += line(P(-3.3, 7.2), P(5, -7), BLU if stage else '#000', 2 if stage else 1.5)
    if stage:
        s += dot(P(0, 2.4), 4.5, RED) + L(P(0, 2.4), '切片 b＞0', 38, -4, 12, RED, 'bold')
        s += L(P(3.2, -3), '右下がり', 28, 0, 12, BLU, 'bold') + L(P(3.2, -3), 'a＜0', 28, 15, 12, BLU, 'bold')
        s += L(P(-4.5, 1.33), '左上', -2, -14, 12, ORG, 'bold') + L(P(4.5, -1.33), '右下', 8, 18, 12, ORG, 'bold')
        s += L(P(-5.5, -4.5), 'c＜0', 0, 0, 13, ORG, 'bold')
    return svg(260, 230, s)


def p10(no='⑽'):
    h = head('関数', U1 + no, 'グラフから a, b, c の符号を読む')
    h += mondai(r'右の図において，直線は一次関数 \(y=ax+b\) のグラフで，曲線は関数 \(y=\dfrac{c}{x}\) のグラフです。座標軸とグラフが，右の図のように交わっているとき，\(a,\ b,\ c\) の正負の組み合わせとして正しいものを，次のア〜クの中から一つ選び，その記号を書きなさい。（4点）'
                '<br>ア a＞0, b＞0, c＞0　イ a＞0, b＞0, c＜0　ウ a＞0, b＜0, c＞0　エ a＞0, b＜0, c＜0<br>オ a＜0, b＞0, c＞0　カ a＜0, b＞0, c＜0　キ a＜0, b＜0, c＞0　ク a＜0, b＜0, c＜0', fig10(0), 50) + answer('カ')
    h += kata(['直線の傾き a：右上がり → 正、右下がり → 負', '直線の切片 b：y 軸と交わる点が O より上 → 正、下 → 負', r'反比例 \(y=\dfrac{c}{x}\)：右上と左下 → c は正、左上と右下 → c は負'])
    tb = ('<table class="grid" style="font-size:12pt"><tr><th>文字</th><th>グラフのようす</th><th>符号</th></tr>'
          '<tr><td>a（傾き）</td><td>直線は右下がり</td><td><b class="r">a＜0</b></td></tr>'
          '<tr><td>b（切片）</td><td>y 軸と O より上で交わる</td><td><b class="r">b＞0</b></td></tr>'
          '<tr><td>c</td><td>曲線は左上と右下にある</td><td><b class="r">c＜0</b></td></tr></table>')
    st1 = step(1, '1 つずつ読みとる', tb, fig10(1), 56)
    st2 = step(2, '選ぶ', '<p>a＜0，b＞0，c＜0 → <b class="r">カ</b></p>')
    return problem([h, st1, st2 + miss(['× c＞0 → ○ 曲線が左上・右下にあるときは c は負', '× 直線と x 軸の交点（右側）を見て b＞0 と決める → ○ b は y 軸との交点で決める'])])


# ---------- ⑾ 円錐の展開図 ----------
def fig11(stage):
    O = (130, 30)
    R = 120
    A, B = P2(O, R, -90 - 67.5), P2(O, R, -90 + 67.5)
    s = ''
    if stage >= 1:
        s += '<path d="M%.1f %.1f A%d %d 0 0 0 %.1f %.1f" fill="none" stroke="%s" stroke-width="5" opacity="0.6"/>' % (*A, R, R, *B, RED)
    s += line(O, A) + line(O, B) + '<path d="M%.1f %.1f A%d %d 0 0 0 %.1f %.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (*A, R, R, *B)
    if stage >= 2:
        s += circle(O, R, '#aaa', 1.2, 'none', '5,4')
    c = (130, 196)
    r = 45
    s += circle(c, r, RED if stage >= 1 else '#000', 3 if stage >= 1 else 1.6)
    s += dim(O, B, '8cm', 14, BLU, 13, away=A) + line(c, P2(c, r, 0), '#000', 1.2) + dim(c, P2(c, r, 0), '3cm', 10, BLU, 12, side=-1)
    if stage == 0:
        s += angmark(O, A, B, 22, '#000', 1.2)
    else:
        s += angmark(O, A, B, 22, GRN, 1.6, label='?', lsize=14, lcolor=GRN, ldist=36)
    if stage >= 1:
        s += L(P2(O, R + 16, -90), '弧の長さ', -60, 4, 12, RED, 'bold') + L(c, '6π', 0, 5, 15, RED, 'bold')
    if stage >= 2:
        s += L(P2(O, R, 140), '円周 16π', 0, 0, 12, '#777', 'bold')
    s += dot(O, 3) + L(O, 'O', 0, -10) + L(A, 'A', -10, 4) + L(B, 'B', 10, 4)
    return svg(270, 250, s)


def p11(no='⑾'):
    h = head('空間図形', U1 + no, '円錐の展開図：おうぎ形の中心角')
    h += mondai('右の図は，母線の長さが8cm，底面の円の半径が3cmの円錐の展開図です。図のおうぎ形OABの中心角の大きさを求めなさい。（4点）', fig11(0), 50) + answer('135°')
    h += kata(['組み立てると、おうぎ形の弧（赤）と底面の円周（赤）がぴったり重なる → 長さが等しい', '弧の長さ＝半径 8 の円の円周 × （中心角／360°）', '中心角＝360°×（弧の長さ／半径 8 の円周）'])
    st1 = step(1, '弧の長さ＝底面の円周', calc([
        (r'2\times\pi\times3=6\pi', '底面の円周（直径×π）'),
    ]) + '<p>だから おうぎ形の弧の長さも <b>6π</b> cm。</p>', fig11(1), 56)
    st2 = step(2, '半径 8 の円の何倍かを考える', calc([
        (r'2\times\pi\times8=16\pi', 'おうぎ形を全部の円にしたときの円周'),
        (r'\dfrac{6\pi}{16\pi}=\dfrac{3}{8}', r'弧は 円周の \(\dfrac{3}{8}\)'),
        (r'360^\circ\times\dfrac{3}{8}=135^\circ', r'中心角も 360° の \(\dfrac{3}{8}\)'),
    ]))
    return problem([h, st1, st2 + miss([r'× \(360\times\dfrac{8}{3}\) → ○ 分数は \(\dfrac{\text{底面の半径}}{\text{母線}}=\dfrac{3}{8}\)', '× 底面の円の面積を使う → ○ 使うのは長さ（円周）'])])


# ---------- ⑿ √(540/n) ----------
def p12(no='⑿'):
    h = head('平方根', U1 + no, '√ の中を（整数）² にする')
    h += mondai(r'\(\sqrt{\dfrac{540}{n}}\) の値が整数となるような自然数 \(n\) は，全部で何通りあるか求めなさい。（4点）') + answer('4通り')
    h += kata(['540 をはしご算で素因数分解する', '√ がはずれる → √ の中が「同じ数 2 つずつ」（＝整数の 2 乗）になればよい', 'n で わって、残りが 1, 2², 3², 2²×3² になる n を全部さがす'])
    st1 = step(1, '540 を素因数分解する', '<div style="display:flex;gap:8mm;align-items:center">%s<div>%s</div></div>' % (ladder(540, [2, 2, 3, 3, 3]), calc([
        (r'540=2\times2\times3\times3\times3\times5', ''),
        (r'=\textcolor{#1f6fb5}{2^2}\times\textcolor{#1f6fb5}{3^2}\times\textcolor{#c00000}{3\times5}', '同じ数 2 つの組（青）と、余り（赤）'),
    ])))
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th>n</th><th>\\(\\dfrac{540}{n}\\)</th><th>√ の値</th></tr>'
          '<tr><td>3×5＝<b>15</b></td><td>2²×3²＝36</td><td>6</td></tr>'
          '<tr><td>3×5×2²＝<b>60</b></td><td>3²＝9</td><td>3</td></tr>'
          '<tr><td>3×5×3²＝<b>135</b></td><td>2²＝4</td><td>2</td></tr>'
          '<tr><td>3×5×2²×3²＝<b>540</b></td><td>1</td><td>1</td></tr></table>')
    st2 = step(2, 'n を全部さがす', '<p>余りの <b class="r">3×5</b> は n で必ずわる。そのうえで、青の 2²、3² を「わる／わらない」で組み合わせる。</p>' + tb
               + '<p>→ n＝15, 60, 135, 540 の <b class="r">4通り</b></p>')
    return problem([h, st1, st2 + miss(['× n＝15 だけで 1 通り → ○ 2²、3² もいっしょにわっても √ ははずれる', '× 540÷n＝1 のとき（n＝540）を忘れる → ○ √1＝1 も整数'])])


# ---------- ⒀ 平行線と線分の比 ----------
HB, HD = (35, 175), (235, 175)
_u = (32, -64)
HA = (HB[0] + _u[0], HB[1] + _u[1])
HC = (HD[0] + 1.5 * _u[0], HD[1] + 1.5 * _u[1])
HE = inter(HA, HD, HB, HC)
HF = inter(HE, (HE[0] + _u[0], HE[1] + _u[1]), HB, HD)


def fig13(stage):
    A, B, C, D, E, F = HA, HB, HC, HD, HE, HF
    s = ''
    if stage == 1:
        s += poly([E, A, B], '#bbdefb', 'none', 0, 0.8) + poly([E, D, C], '#ffe0b2', 'none', 0, 0.8)
    if stage == 2:
        s += poly([B, E, F], '#bbdefb', 'none', 0, 0.8) + poly([B, C, D], '#ffe0b2', 'none', 0, 0.35)
    s += line(A, B) + line(C, D) + line(B, D) + line(A, D) + line(B, C) + line(E, F, RED if stage == 2 else '#000', 2.4 if stage == 2 else 1.6)
    s += dim(A, B, '2cm', 12, BLU, 13, away=D) + dim(D, C, '3cm', 12, ORG, 13, away=B)
    if stage == 1:
        s += L(cen(B, E), '2', -4, 14, 14, BLU, 'bold') + L(cen(E, C), '3', 6, 14, 14, ORG, 'bold')
    if stage == 2:
        s += L(cen(B, E), '2', -4, 14, 14, BLU, 'bold') + L(cen(E, C), '3', 6, 14, 14, ORG, 'bold')
        s += L(F, 'EF', 22, -18, 13, RED, 'bold')
    s += L(A, 'A', -10, -4) + L(B, 'B', -10, 8) + L(C, 'C', 10, -4) + L(D, 'D', 10, 8) + L(E, 'E', 0, -10) + L(F, 'F', 0, 15)
    return svg(300, 195, s)


def p13(no='⒀'):
    h = head('平面図形', U1 + no, '平行線と線分の比')
    h += mondai('右の図で，AB，CD，EFは平行です。AB＝2cm，CD＝3cmのとき，EFの長さを求めなさい。（4点）', fig13(0), 58) + answer(m(r'\dfrac{6}{5}') + ' cm')
    h += kata(['AB∥CD → △EAB と △EDC は相似（ちょうちょ形）→ BE：EC＝2：3', 'EF∥CD → △BEF と △BCD は相似 → EF：CD＝BE：BC', 'BE：BC＝2：(2＋3)＝2：5 を使う'])
    st1 = step(1, 'ちょうちょ形で BE：EC を求める', '<p>AB∥CD なので △EAB∽△EDC（相似比 AB：DC＝2：3）。</p>' + calc([(r'BE:EC=2:3', '対応する辺の比も 2：3')]), fig13(1), 60)
    st2 = step(2, '△BCD で EF を求める', '<p>EF∥CD なので △BEF∽△BCD。</p>' + calc([
        (r'BE:BC=2:(2+3)=2:5', 'BC は BE＋EC'),
        (r'EF:CD=2:5', ''),
        (r'EF:3=2:5', ''),
        (r'5\times EF=3\times2', '外側どうし＝内側どうし'),
        (r'EF=\dfrac{6}{5}', ''),
    ]), fig13(2), 60)
    return problem([h, st1, st2 + miss(['× EF：CD＝2：3 → ○ △BEF と △BCD の比は BE：BC＝2：5', r'× \(\dfrac{2+3}{2}\) など平均にする → ○ 相似の比で求める（答えは \(\dfrac{2\times3}{2+3}\)）'])])


# ---------- ⒁ 箱ひげ図 ----------
def boxfig():
    y = 62
    xs = [30, 85, 150, 205, 290]
    s = line((xs[0], y), (xs[1], y), '#000', 1.6) + line((xs[3], y), (xs[4], y), '#000', 1.6)
    s += '<rect x="%d" y="%d" width="%d" height="36" fill="#bbdefb" stroke="#000" stroke-width="1.6"/>' % (xs[1], y - 18, xs[3] - xs[1])
    s += line((xs[2], y - 18), (xs[2], y + 18), RED, 3)
    for x in (xs[0], xs[4]):
        s += line((x, y - 10), (x, y + 10), '#000', 1.6)
    labs = ['最小値', '第1四分位数', '中央値\n（第2四分位数）', '第3四分位数', '最大値']
    for x, t in zip(xs, labs):
        for k, r in enumerate(t.split('\n')):
            s += text((x, y + 36 + k * 14), r, 11, RED if '中央' in t else '#333', 'middle', 'bold')
    s += '<path d="M%d %d L%d %d" stroke="%s" stroke-width="2" marker-end=""/>' % (xs[1], y - 30, xs[3], y - 30, ORG)
    s += text(((xs[1] + xs[3]) / 2, y - 37), '四分位範囲＝第3−第1', 12, ORG, 'middle', 'bold')
    return svg(320, 135, s)


def p14(no='⒁'):
    h = head('データの活用', U1 + no, '箱ひげ図のしくみ')
    h += mondai('次のア〜エの中から，箱ひげ図について述べた文として誤っているものを一つ選び，その記号を書きなさい。（4点）<br>'
                'ア　データの中に離れた値がある場合，四分位範囲はその影響を受けにくい。<br>イ　四分位範囲は第3四分位数から第1四分位数をひいた値である。<br>'
                'ウ　箱の中央は必ず平均値を表している。<br>エ　第2四分位数と中央値は必ず等しい。') + answer('ウ')
    st1 = step(1, '箱ひげ図の各部分を確かめる', boxfig())
    tb = ('<table class="grid" style="font-size:11.5pt"><tr><th></th><th>理由</th><th>判定</th></tr>'
          '<tr><td>ア</td><td>四分位範囲は まん中の半分のデータの散らばり。はしの離れた値は箱に入らない</td><td>正しい</td></tr>'
          '<tr><td>イ</td><td>四分位範囲＝第3四分位数−第1四分位数</td><td>正しい</td></tr>'
          '<tr><td class="y">ウ</td><td class="y">箱の中の線は<b>中央値</b>。平均値は箱ひげ図には表されない。また中央値の線が箱のまん中にあるとはかぎらない</td><td class="y"><b class="r">誤り</b></td></tr>'
          '<tr><td>エ</td><td>第2四分位数は中央値のこと</td><td>正しい</td></tr></table>')
    st2 = step(2, '1 つずつ判定する', tb)
    return problem([h, st1, st2 + miss(['× エ を選ぶ → ○ 第2四分位数＝中央値（同じもの）', '× 箱の中の線を平均値とおぼえる → ○ 中央値'])], pack=False)


# ---------- ⒂ 標本調査（印をつけた魚） ----------
def p15(no='⒂'):
    h = head('データの活用', U1 + no, '標本調査：印の割合で全体を推定')
    h += mondai('ある養殖池にいる魚の総数を，次の方法で調査しました。このとき，この養殖池にいる魚の総数を推定し，小数第1位を四捨五入して求めなさい。（4点）<br>'
                '【1】網で捕獲すると魚が22匹とれ，その全部に印をつけてから養殖池にもどした。<br>【2】数日後に網で捕獲すると魚が23匹とれ，その中に印のついた魚が3匹いた。') + answer('およそ 169 匹')
    h += kata(['「池全体の印の割合」＝「2 回目にとった魚の印の割合」と考える', '全体を x 匹として比の式をつくる', '計算して小数第 1 位を四捨五入'])
    tb = ('<table class="grid" style="font-size:12pt;text-align:center"><tr><th></th><th>全部の魚</th><th>印の魚</th></tr>'
          '<tr><td>池全体</td><td class="y"><b class="r">x</b> 匹</td><td>22 匹</td></tr>'
          '<tr><td>2 回目にとった魚</td><td>23 匹</td><td>3 匹</td></tr></table>')
    st1 = step(1, '表にまとめて比の式をつくる', tb + calc([(r'x:22=23:3', '全部：印 の比が同じ')]))
    st2 = step(2, '計算する', calc([
        (r'3\times x=22\times23', '外側どうし＝内側どうし'),
        (r'x=\dfrac{506}{3}', '22×23＝506'),
        (r'x=168.66\cdots', '506÷3 を小数第 2 位まで'),
        (r'x\fallingdotseq169', '小数第 1 位（6）を四捨五入'),
    ]))
    return problem([h, st1, st2 + miss(['× x：23＝22：3 として x＝168.6… のつもりで別の値 → ○ 「全部：印」を左右でそろえる', '× 168 → ○ 小数第 1 位は 6 なので切り上げて 169'])], pack=False)


# ---------- ⒃ アイスクリーム（体積と価格） ----------
def cups(hl=False):
    def cup(x, r, hgt, lab, col):
        top = 150 - hgt
        s = '<path d="M%.1f %.1f L%.1f %.1f A%.1f %.1f 0 0 0 %.1f %.1f L%.1f %.1f" fill="%s" stroke="#000" stroke-width="1.4"/>' % (
            x - r, top, x - r, 150, r, r * 0.25, x + r, 150, x + r, top, col)
        s += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#fff" stroke="#000" stroke-width="1.4"/>' % (x, top, r, r * 0.25)
        s += text((x, 185), lab, 13, '#000', 'middle', 'bold')
        return s
    s = cup(45, 22.5, 30, 'S', '#fff59d') + cup(120, 30, 40, 'M', '#ffe0b2') + cup(225, 37.5, 80, 'L', '#bbdefb')
    s += dim((22.5, 120), (67.5, 120), '3', 10, BLU, 11) + dim((90, 110), (150, 110), '4', 10, BLU, 11) + dim((187.5, 70), (262.5, 70), '5', 10, BLU, 11)
    s += dim((270, 70), (270, 150), '2', 10, ORG, 11, side=-1) + dim((157, 110), (157, 150), '1', 8, ORG, 11, side=-1)
    return svg(300, 195, s)


def p16(no='⒃', unit=None):
    h = head('空間図形', (unit or U1) + no, '相似な立体の体積比と割安')
    h += mondai('ある店では同じ味のアイスクリームをS，M，Lの3種類のサイズで販売しており，価格は次の表のとおりです。これらのアイスクリームをすべて円柱とみなして考えると，SサイズとMサイズは相似な立体で，相似比は3：4です。また，MサイズとLサイズの底面の半径の比は4：5で，Lサイズの高さはMサイズの2倍です。このとき，最も割安なサイズを求め，その理由を数や式を用いて説明しなさい。（5点）'
                '<br>価格：S 160円，M 320円，L 960円') + answer('L サイズ')
    h += kata(['相似な立体の体積比は 相似比の 3 乗（S：M）', 'M と L は相似ではない → 体積＝底面積×高さ で比をつくる（M：L）', 'S：M：L の体積の比を 1 本にして、「1 円あたりの体積」を比べる'])
    st1 = step(1, 'S：M の体積比（相似）', calc([
        (r'3^3:4^3=27:64', '相似比 3：4 → 体積比は 3 乗'),
    ]), cups(), 62)
    st2 = step(2, 'M：L の体積比（底面積×高さ）', calc([
        (r'\text{底面積の比}\ 4^2:5^2=16:25', '半径の比 4：5 → 面積は 2 乗'),
        (r'\text{高さの比}\ 1:2', 'L は M の 2 倍'),
        (r'(16\times1):(25\times2)=16:50', '体積＝底面積×高さ'),
    ]))
    st3 = step(3, 'S：M：L を 1 本の比にする', calc([
        (r'S:M=27:64', ''),
        (r'M:L=16:50=64:200', 'M を 64 にそろえる（両方を 4 倍）'),
        (r'S:M:L=27:64:200', ''),
    ]))
    st4 = step(4, '1 円あたりの体積を比べる', calc([
        (r'\text{価格の比}\ 160:320:960=1:2:6', '160 でわる'),
        (r'\dfrac{27}{1}:\dfrac{64}{2}:\dfrac{200}{6}', '体積 ÷ 価格（分数の形）'),
        (r'=27:32:\dfrac{100}{3}', ''),
        (r'=81:96:100', '全部に 3 をかけて整数にする'),
    ]) + '<p>1 円あたりの体積がいちばん大きい（同じお金でいちばん多く食べられる）のは <b class="r">L</b>。</p>')
    an = toan(['S と M の体積比は 3³：4³＝27：64', 'M と L の体積比は（4²×1）：（5²×2）＝16：50＝64：200', 'よって S：M：L＝27：64：200', '価格の比は 160：320：960＝1：2：6 なので、1 円あたりの体積の比は',
               r'\(\dfrac{27}{1}:\dfrac{64}{2}:\dfrac{200}{6}=81:96:100\)', 'よって、最も割安なのは L サイズ'])
    return problem([h, st1, st2, st3, st4 + an + miss(['× M と L を相似として 4³：5³ → ○ 高さの比が 4：5 ではないので相似ではない', '× 体積だけ比べて L → ○ 価格も考えて「1 円あたり」で比べる（理由に書く）'])])
