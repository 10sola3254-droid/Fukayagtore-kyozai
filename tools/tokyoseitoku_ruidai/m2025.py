# -*- coding: utf-8 -*-
"""東京成徳大深谷 2025年度 数学 類題プリント（大問1〜5）  python3 m2025.py [番号...]"""
import sys
from mfigs25 import *   # noqa

Y = '2025'


def tbl(rows, cls='grid'):
    h = '<table class="%s">' % cls
    for i, r in enumerate(rows):
        h += '<tr>' + ''.join(('<th>%s</th>' if (i == 0 or j == 0) else '<td>%s</td>') % c for j, c in enumerate(r)) + '</tr>'
    return h + '</table>'


def side(body, fig, w=55):
    return '<div class="sflex"><div class="stx">%s</div><div class="sfig" style="width:%dmm">%s</div></div>' % (body, w, fig)


# ============================ 大問1 ============================
STEP4 = [(1, 1), (2, 1), (2, 2), (3, 2)]
STEP6 = [(1, 1), (2, 1), (2, 2), (3, 2), (3, 3)]


def d1():
    A = [
        q('A1', '1 辺 2 cm の正方形 4 枚を右の図のように組み合わせた図形を，直線 ℓ を回転の軸として 1 回転させてできる立体の体積を求めなさい。円周率は π とします。',
          h=42, fig=fig_steps(STEP4), figw=34),
        q('A2', '右の図で，点 O は円の中心，3 点 A，B，C は円周上の点です。AB＝AC，∠BAC＝50° のとき，∠x（∠ABO）の大きさを求めなさい。',
          h=42, fig=fig_circle(40, show={'BAC': ('50°', '#1f4e79'), 'x': ('x', '#c00000')}), figw=40),
    ]
    AANS = [
        ak('A1', m(r'64\pi') + ' cm³',
           step(1, '段ごとに分けて、半径を見る', '<p>回転させると段ごとに円柱になる。1 つの段の高さは 2 cm。</p>'
                '<p>3 段目は軸からはなれているので、<b>まん中があいた円柱</b>（大きい円柱 − 小さい円柱）。</p>', fig_steps(STEP4, mode=1), 62)
           + step(2, '段ごとに体積を出してたす', calc([
               (r'1\text{段目}=2\times2\times\pi\times2=8\pi', '半径 2、高さ 2'),
               (r'2\text{段目}=4\times4\times\pi\times2=32\pi', '半径 4、高さ 2'),
               (r'3\text{段目}=4\times4\times\pi\times2-2\times2\times\pi\times2', '半径 4 の円柱 − 半径 2 の円柱'),
               (r'=32\pi-8\pi=24\pi', ''),
               (r'8\pi+32\pi+24\pi=64\pi', '')]))
           + mi('3 段目を「半径 2 の円柱」としない。半径は軸からいちばん遠い所まで、あいた所をひく。')),
        ak('A2', m(r'25^\circ'),
           step(1, '円周角 → 中心角', calc([(r'\angle BOC=50^\circ\times2=100^\circ', '同じ弧 BC の中心角は円周角の 2 倍')]),
                fig_circle(40, 1, show={'BAC': ('50°', '#1f4e79'), 'BOC': ('100°', '#d9822b'), 'OBC': ('40°', '#d9822b'), 'OCB': ('40°', '#d9822b')}), 48)
           + step(2, '△OBC は二等辺三角形（OB＝OC＝半径）', calc([(r'\angle OBC=\dfrac{180^\circ-100^\circ}{2}=40^\circ', '')]))
           + step(3, '△ABC も二等辺三角形（AB＝AC）', calc([(r'\angle ABC=\dfrac{180^\circ-50^\circ}{2}=65^\circ', ''),
                                                       (r'x=\angle ABC-\angle OBC=65^\circ-40^\circ=25^\circ', '')]))
           + mi('∠BOC を 25° としない。中心角は円周角の「2 倍」。')),
    ]
    Bq = [q('B', '次の問いに答えなさい。', [
        (r'(1)　\(-63\div(-7)-12\) を計算しなさい。', 14),
        (r'(2)　\(\sqrt{75}-\sqrt6\times\sqrt2\) を計算しなさい。', 20),
        (r'(3)　\(20x^3y\div(-2x)^2\times y\) を計算しなさい。', 18),
        (r'(4)　\(6a-5-(-4a+3)\) を計算しなさい。', 14),
        (r'(5)　\(\sqrt{20}\div\sqrt{45}\div\sqrt3\) を計算しなさい。', 22),
        (r'(6)　2次方程式 \(2x^2-7x+2=0\) を解きなさい。', 22),
    ]), q('B', '（つづき）', [
        ('(7)　1 辺 2 cm の正方形 5 枚を右の図のように組み合わせた図形を，直線 ℓ を回転の軸として 1 回転させてできる立体の体積を求めなさい。円周率は π とします。'
         '<div style="width:44mm;margin:1mm auto 0">%s</div>' % fig_steps(STEP6), 40),
        ('(8)　右の図で，点 O は円の中心，3 点 A，B，C は円周上の点です。AB＝AC，∠OBC＝36° のとき，∠x（∠ABO）の大きさを求めなさい。'
         '<div style="width:48mm;margin:1mm auto 0">%s</div>' % fig_circle(36, show={'OBC': ('36°', '#1f4e79'), 'x': ('x', '#c00000')}), 40),
    ])]
    BANS = [
        ak('(1)', m('-3'), calc([(r'-63\div(-7)-12', 'わり算を先に'), (r'=9-12', '−÷− ＝ ＋、63÷7＝9'), (r'=-3', '')])),
        ak('(2)', m(r'3\sqrt3'), '<div class="sflex"><div>%s</div><div class="stx">%s</div></div>' % (ladder(75, [3, 5, 5]), calc([
            (r'\sqrt{75}=5\sqrt3', '左のはしご算'),
            (r'\sqrt6\times\sqrt2=\sqrt{12}=2\sqrt3', '12＝2×2×3'),
            (r'5\sqrt3-2\sqrt3=3\sqrt3', '√3 が 5 こ − 2 こ')])) + LADDER_NOTE),
        ak('(3)', m('5xy^2'), calc([
            (r'(-2x)^2=(-2x)\times(-2x)=4x^2', '先に 2 乗。− × − ＝ ＋'),
            (r'20x^3y\div4x^2\times y=\dfrac{20\times x\times x\times x\times y\times y}{4\times x\times x}', '÷ のうしろだけ分母へ'),
            (r'=5xy^2', '20÷4＝5、x を 2 こ消す')]) + mi('(−2x)² を −4x² にしない。')),
        ak('(4)', m('10a-8'), calc([(r'6a-5-(-4a+3)', ''), (r'=6a-5+4a-3', 'かっこの前が − → 中の符号が両方かわる'), (r'=10a-8', '')])),
        ak('(5)', m(r'\dfrac{2\sqrt3}{9}'), calc([
            (r'\sqrt{20}\div\sqrt{45}\div\sqrt3=\sqrt{\dfrac{20}{45\times3}}', '1 つの √ にまとめる'),
            (r'=\sqrt{\dfrac{4}{27}}=\dfrac{2}{\sqrt{27}}=\dfrac{2}{3\sqrt3}', '5 で約分。27＝3×3×3'),
            (r'=\dfrac{2\times\sqrt3}{3\sqrt3\times\sqrt3}=\dfrac{2\sqrt3}{9}', '分母と分子に √3 をかける（有理化）')]) + mi('分母に √ を残したまま答えにしない。')),
        ak('(6)', m(r'x=\dfrac{7\pm\sqrt{33}}{4}'), calc([
            (r'x=\dfrac{-(-7)\pm\sqrt{(-7)^2-4\times2\times2}}{2\times2}', 'a＝2，b＝−7，c＝2'),
            (r'=\dfrac{7\pm\sqrt{49-16}}{4}', '分母は 2×a＝4'),
            (r'=\dfrac{7\pm\sqrt{33}}{4}', '33＝3×11 → これ以上かんたんにならない')]) + mi('分母を 2 にしない。分母は「2×a」。')),
        ak('(7)', m(r'104\pi') + ' cm³', side(calc([
            (r'1\text{段目}=2\times2\times\pi\times2=8\pi', ''),
            (r'2\text{段目}=4\times4\times\pi\times2=32\pi', ''),
            (r'3\text{段目}=6\times6\times\pi\times2-2\times2\times\pi\times2', 'あいた所（半径 2）をひく'),
            (r'=72\pi-8\pi=64\pi', ''),
            (r'8\pi+32\pi+64\pi=104\pi', '')]), fig_steps(STEP6, mode=1), 60)),
        ak('(8)', m(r'27^\circ'), side(calc([
            (r'\angle OCB=36^\circ', 'OB＝OC（半径）'),
            (r'\angle BOC=180^\circ-36^\circ\times2=108^\circ', ''),
            (r'\angle BAC=\dfrac{108^\circ}{2}=54^\circ', '円周角は中心角の半分'),
            (r'\angle ABC=\dfrac{180^\circ-54^\circ}{2}=63^\circ', 'AB＝AC'),
            (r'x=63^\circ-36^\circ=27^\circ', '')]), fig_circle(36, 1, show={'OBC': ('36°', '#1f4e79'), 'OCB': ('36°', '#d9822b'), 'BOC': ('108°', '#d9822b'), 'BAC': ('54°', '#d9822b')}), 48)),
    ]
    return dict(year=Y, dai='大問1', title='小問集合（計算・方程式・回転体・円）',
                kata='① ÷ が先、＋− があと ② √ ははしご算で外に出してからたす ③ (−2x)² は先に計算 ④ かっこの前の − は符号を両方かえる '
                     '⑤ √ のわり算は 1 つにまとめて有理化 ⑥ 解の公式の分母は 2a ⑦ 回転体は段ごとに円柱、あいた所はひく ⑧ 円は「半径で二等辺三角形」「円周角＝中心角の半分」',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 15分（本番の大問1と同じ8問）', atime='目標 各4分')


# ============================ 大問2 ============================
def d2():
    tA = tbl([['', '男子', '女子'], ['犬を飼っている', r'\(x\)', '25'], ['飼っていない', '60', r'\(y\)']])
    A = [
        q('A1', 'ある学年の生徒 180 人について，犬を飼っているかどうかを調べ，右の表にまとめました。<br>(a) 犬を飼っていない生徒数を \\(y\\) を用いて表しなさい。<br>'
          '(b) 生徒の合計が 180 人であることから式をつくり，「\\(x+y=\\)□」の形にしなさい。', h=40, fig=tA, figw=64),
        q('A2', r'A＝\(x+10\)，B＝\(y+5\) とします。「A の 3 倍は，B の 2 倍より 30 大きい」という関係を式にして整理し，\(x+y=10\) と連立させて，\(x\)，\(y\) の値を求めなさい。', h=70),
    ]
    AANS = [
        ak('A1', '(a) ' + m('y+60') + '（人）　(b) ' + m('x+y=95'),
           '<p>(a) 表の「飼っていない」の行を横にたす → 60＋\\(y\\)</p>' + calc([
               (r'x+25+60+y=180', '(b) 表の 4 つのマスを全部たす'), (r'x+y+85=180', '25＋60＝85'), (r'x+y=95', '両辺から 85 をひく')])),
        ak('A2', m(r'x=6,\ y=4'),
           step(1, '言葉の式 → 数の式', '<p>「3 倍は 2 倍より 30 大きい」→ <b>大きい方 − 小さい方 ＝ 30</b></p>' + calc([
               (r'3(x+10)-2(y+5)=30', ''), (r'3x+30-2y-10=30', 'かっこをはずす'), (r'3x-2y=10', '30−10＝20 を右へ：30−20＝10')]))
           + step(2, 'y をそろえてたす', hissan([
               dict(lab='', t=['3x', '-2y', '=', '10']),
               dict(lab='(x＋y＝10)×2', op='+)', t=['2x', '+2y', '=', '20']),
               dict(line=True, t=['5x', '', '=', '30'])]) + calc([(r'x=6', ''), (r'6+y=10,\ y=4', '')]))
           + mi('3(x＋10)＝2(y＋5)−30 としない。大きいのは「3 倍」のほう。')),
    ]
    tB = tbl([['', '男子', '女子'], ['部活動に入っている', r'\(x\)', '150'], ['入っていない', '60', r'\(y\)']])
    Bq = [q('B', 'ある中学校の全校生徒 500 人について，部活動に入っているかどうかを調べ，下の表にまとめました。部活動に入っている生徒数の 2 倍は，入っていない生徒数の 5 倍より 160 人多いです。'
            '<div style="width:80mm;margin:1mm auto 0">%s</div>' % tB, [
                (r'(1)　部活動に入っている生徒数を \(x\) を用いて表しなさい。', 12),
                (r'(2)　次の連立方程式のア，イにあてはまる式を \(x\)，\(y\) を用いて表しなさい。　\(\begin{cases}\text{ア}=500\\\text{イ}=160\end{cases}\)', 40),
                ('(3)　部活動に入っている男子の生徒数と，入っていない女子の生徒数をそれぞれ求めなさい。', 60)])]
    BANS = [
        ak('(1)', m('x+150') + '（人）', '<p>「入っている」の行を横にたす。</p>'),
        ak('(2)', 'ア　' + m('x+y+210') + '　イ　' + m('2x-5y'), calc([
            (r'x+150+60+y=500', 'ア：4 つのマスの合計'), (r'x+y+210=500', '150＋60＝210'),
            (r'2(x+150)-5(60+y)=160', 'イ：2 倍のほうが多い → 多い方 − 少ない方'),
            (r'2x+300-300-5y=160', ''), (r'2x-5y=160', '300−300＝0')])),
        ak('(3)', '入っている男子 230 人，入っていない女子 60 人', step(1, '式を整える', calc([(r'x+y=290', '①（ア：210 を右へ）'), (r'2x-5y=160', '②')]))
           + step(2, '①を 2 倍して、ひく', hissan([
               dict(lab='①×2', t=['2x', '+2y', '=', '580']),
               dict(lab='②', op='-)', t=['2x', '-5y', '=', '160']),
               dict(line=True, t=['', '7y', '=', '420'])]) + calc([(r'y=\dfrac{420}{7}=60', ''), (r'x+60=290,\ x=230', '①に代入')]))
           + '<p class="g">確かめ：入っている 230＋150＝380 人、入っていない 60＋60＝120 人。380×2−120×5＝760−600＝160 ○</p>'
           + mi('2y−(−5y) を −3y としない。ひき算なので 2y＋5y＝7y。')),
    ]
    return dict(year=Y, dai='大問2', title='連立方程式の利用（表）',
                kata='① 表の行・列をたして人数を文字で表す ② 合計の式（4 マス全部）③「○倍は△倍より□多い」→ 多い方 − 少ない方 ＝ □ ④ 係数をそろえて筆算でたす・ひく ⑤ 求めた数で確かめ',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各4分')


# ============================ 大問3 ============================
R6 = range(1, 7)


def gt(val, ok, fs=11, corner='a＼b'):
    g, c = grid_table(R6, R6, corner, val, ok, fs=fs)
    return g.replace('class="grid"', 'class="grid sm"'), c


def d3():
    A = [
        q('A1', '円形に並んだ A，B，C，D の 4 つのマスがあり，コマは A から出発します。さいころを 2 回投げ，2 回とも<b>右回り</b>に，出た目の数だけ 1 マスずつ移動させます。コマが最後に C のマスに止まる確率を求めなさい。',
          h=60, fig=fig_ring('ABCD'), figw=50),
        q('A2', '同じ 4 つのマスで，さいころを 2 回投げ，1 回目は<b>右回り</b>，2 回目は 1 回目に止まったマスから<b>左回り</b>に，出た目の数だけ移動させます。コマが最後に B のマスに止まる確率を求めなさい。', h=60),
    ]
    g1, c1 = gt(lambda a, b: a + b, lambda a, b: (a + b) % 4 == 2)
    g2, c2 = gt(lambda a, b: str(a - b).replace('-', '−'), lambda a, b: (a - b) % 4 == 1)
    AANS = [
        ak('A1', frac_ans(c1, 36), '<div class="sflex"><div>%s</div><div class="stx"><p><b>4 マスで 1 周</b>。C は A から 2 マス目 → 進んだ数が <b>2，6，10</b> なら C。</p>'
           '<p>表の各マスに a＋b を書き、2・6・10 に<span class="r">○</span> → <b>%d通り</b>。</p>%s</div></div>' % (g1, c1, kakuritsu(c1, 36))
           + mi('和が 2 の 1 通りだけで終わらない。1 周・2 周してから C に止まる場合もある。')),
        ak('A2', frac_ans(c2, 36), '<div class="sflex"><div>%s</div><div class="stx"><p>右に a、左に b → 結局 <b>a−b だけ右</b>に進んだのと同じ。</p>'
           '<p>B は右に 1 マス。a−b が <b>1，5，−3</b>（左に 3＝右に 1）なら B。</p><p>各マスに a−b を書き、条件に合う数に<span class="r">○</span> → <b>%d通り</b>。</p>%s</div></div>' % (g2, c2, kakuritsu(c2, 36))
           + mi('a−b が −3 の場合を落とさない。左に 3 マスもどると B。')),
    ]
    Bq = [q('B', '円形に並んだ A，B，C，D，E の 5 つのマスがあります。コマは A から出発し，さいころの出た目の数だけ，1 マスずつ移動します。次の問いに答えなさい。', [
        ('(1)　次の文の ア〜ウ にあてはまる数を答えなさい。<br>・さいころを 1 回投げて右回りに移動させるとき，B に止まるのは出た目が 1 と［ア］のときである。<br>'
         '・さいころを 2 回投げて 2 回とも右回りに移動させるとき，ちょうど 2 周して A に止まるのは，出た目の和が［イ］のときで，その確率は［ウ］である。', 50),
        ('(2)　さいころを 2 回投げ，1 回目は右回り，2 回目は 1 回目に止まったマスから左回りに移動させます。コマが最後に A のマスに止まる確率を求めなさい。', 50)],
        fig=fig_ring('ABCDE'), figw=50)]
    gb1, cb1 = gt(lambda a, b: a + b, lambda a, b: a + b == 10)
    gb2, cb2 = gt(lambda a, b: str(a - b).replace('-', '−'), lambda a, b: (a - b) % 5 == 0)
    BANS = [
        ak('(1)', 'ア　6　イ　10　ウ　' + frac_ans(cb1, 36), '<p>ア：<b>5 マスで 1 周</b>。B は 1 マス目、1 周して 1＋5＝6 マス目も B。</p>'
           '<p>イ：2 周＝5×2＝<b>10</b> マス。</p><div class="sflex"><div>%s</div><div class="stx"><p>ウ：表の各マスに a＋b を書き、10 に<span class="r">○</span> → <b>%d通り</b>。</p>%s</div></div>'
           % (gb1, cb1, kakuritsu(cb1, 36)) + mi('4 マスのときと同じように「1 周＝4」で考えない。マスの数を数える。')),
        ak('(2)', frac_ans(cb2, 36), '<div class="sflex"><div>%s</div><div class="stx"><p>右に a、左に b → <b>a−b だけ右</b>。</p><p>A にもどるのは a−b が <b>0，5，−5</b> のとき。</p>'
           '<p>各マスに a−b を書き、0・5・−5 に<span class="r">○</span> → <b>%d通り</b>。</p>%s</div></div>' % (gb2, cb2, kakuritsu(cb2, 36))
           + mi('同じ目（a−b＝0）の 6 通りだけにしない。(6, 1) と (1, 6) も A にもどる。')),
    ]
    return dict(year=Y, dai='大問3', title='確率（さいころとコマ）',
                kata='① マスの数＝1 周。進んだ数から 1 周分をひいて止まるマスを決める ② 右回りと左回り → 「右に a−b」と同じ ③ 6×6 の表の各マスに a＋b や a−b を書き、条件に合う数に赤○ ④ 確率＝○の数÷36',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 10分', atime='目標 各4分')


# ============================ 大問4 ============================
def d4():
    f0, P = fig_sim()
    A = [
        q('A1', '右の図で，点 D は辺 BC 上の点で，△ABD∽△ACE です。次の (a)〜(c) にあてはまる辺や角を答えなさい。<br>(a) 辺 AD に対応する辺　(b) ∠ABD に対応する角<br>(c) AB：AC＝AD：□', h=30, fig=f0, figw=55),
        q('A2', '右の図で，∠ABD＝50°，∠BAD＝30° です。また，∠ADE＝∠ABC です。<br>(a) ∠ADC の大きさを求めなさい。　(b) ∠EDC の大きさを求めなさい。', h=45, fig=fig_sim(labels=[(P['B'][0] + 26, P['B'][1] - 8, '50°', '#1f4e79'), (P['A'][0] - 2, P['A'][1] + 34, '30°', '#1f4e79')])[0], figw=55),
    ]
    AANS = [
        ak('A1', '(a) AE　(b) ∠ACE　(c) AE', '<p>△<b>A</b><b>B</b><b>D</b>∽△<b>A</b><b>C</b><b>E</b> → 文字の順番どおり <b>A↔A、B↔C、D↔E</b>。</p>'
           + side('<p>(a) AD の A→A、D→E で <b>AE</b>。</p><p>(b) ∠ABD は B の角 → C の角 <b>∠ACE</b>。</p><p>(c) AB↔AC、AD↔AE なので AB：AC＝AD：<b>AE</b>。</p>', fig_sim(1)[0], 52)
           + mi('図の見た目で対応を決めない。∽ の式の文字の順番で決める。')),
        ak('A2', '(a) 80°　(b) 30°', calc([
            (r'\angle ADC=\angle ABD+\angle BAD=50^\circ+30^\circ=80^\circ', '△ABD の外角は、となりにない 2 つの角の和'),
            (r'\angle ADE=\angle ABC=50^\circ', '問題の条件'),
            (r'\angle EDC=\angle ADC-\angle ADE=80^\circ-50^\circ=30^\circ', 'D の所で ∠ADC を 2 つに分ける')])
           + '<p class="g">∠EDC は ∠BAD と同じ 30° になる。本番の (2) はこのしくみ。</p>'),
    ]
    Bq = [q('B', '右の図で，点 D は辺 BC 上の点で，△ABC∽△ADE です。次の問いに答えなさい。', [
        ('(1)　△ABD∽△ACE であることを次のように証明しました。ア〜エにあてはまる辺・角・言葉を答えなさい。'
         '<span style="display:block;border:1px solid #999;padding:2px 6px;margin-top:3px;background:#fff;line-height:1.7">△ABD と △ACE において，<br>'
         '仮定より AB：AD＝AC：［ア］ だから，AB：AC＝AD：［ア］…①<br>仮定より ∠BAC＝∠DAE<br>∠BAD＝∠BAC−［イ］，∠CAE＝∠DAE−［イ］ だから，∠BAD＝［ウ］…②<br>'
         '①，②より，［エ］から，△ABD∽△ACE</span>', 34),
        ('(2)　∠BAD＝24° のとき，∠EDC の大きさを求めなさい。', 34),
        ('(3)　AB＝6 cm，AC＝9 cm，BD＝3 cm のとき，CE の長さを求めなさい。', 34)], fig=f0, figw=52)]
    BANS = [
        ak('(1)', 'ア AE　イ ∠DAC　ウ ∠CAE　エ 2組の辺の比とその間の角がそれぞれ等しい',
           side('<p>ア：△ABC∽△ADE の対応は A↔A、B↔D、C↔E → AB：AD＝AC：<b>AE</b>。内側の AD と AC を入れかえて ①。</p>'
                '<p>イ・ウ：∠BAC と ∠DAE から<b>同じ ∠DAC</b> をひく → 残りの ∠BAD と <b>∠CAE</b> が等しい。</p>'
                '<p>エ：①は 2 組の辺の比、②はその間の角。</p>', fig_sim(1)[0], 52)
           + mi('エを「2組の角がそれぞれ等しい」としない。①は辺の比なので「2組の辺の比とその間の角」。')),
        ak('(2)', m(r'24^\circ'), calc([
            (r'\angle ADC=\angle ABD+\angle BAD', '△ABD の外角'),
            (r'\angle ADC=\angle ADE+\angle EDC', 'D の所で分ける'),
            (r'\angle ABD=\angle ADE', '△ABC∽△ADE（B↔D）'),
            (r'\angle EDC=\angle BAD=24^\circ', '同じ角をひくと残りが等しい')])),
        ak('(3)', m(r'\dfrac{9}{2}') + ' cm', '<p>(1) の △ABD∽△ACE（B↔C、D↔E）を使う。</p>' + calc([
            (r'AB:AC=BD:CE', '同じ位置の辺どうし'), (r'6:9=3:CE', ''), (r'6\times CE=9\times3', '外側どうし ＝ 内側どうし'),
            (r'CE=\dfrac{27}{6}=\dfrac{9}{2}', '3 で約分')]) + mi('6：9＝CE：3 としない。△ABD の辺を左、△ACE の辺を右にそろえる。')),
    ]
    return dict(year=Y, dai='大問4', title='相似の証明と角',
                kata='① ∽ の式の文字の順番で対応を決める ② 比の式は内側を入れかえてもよい ③ 大きな角から同じ角をひく（またはたす）と残りが等しい ④ 外角＝となりにない 2 つの角の和 ⑤ 相似な三角形の辺の比で長さ',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 12分', atime='目標 各3分')


# ============================ 大問5 ============================
def d5():
    pA = fig_sq(1, -1, 2, xr=(-2.2, 3.2), yr=(-0.8, 5.2), w=220, h=230)
    pB = fig_sq(0.25, -4, 8, xr=(-6, 10.5), yr=(-1.5, 18.5), w=240, h=260)
    pB1 = fig_sq(0.25, -4, 8, 1, xr=(-6, 10.5), yr=(-1.5, 18.5), w=240, h=260, lab={'A': 'A(−4, 4)', 'B': 'B(t, 4)', 'C': 'C'})
    pB1.lab((3, 4), 't+4', 0, -8, 14, '#1f6fb5', bold=True)
    pB1.lab((8, 10), 't+4', -26, 0, 14, '#1f6fb5', bold=True)
    pB2 = fig_sq(0.25, -4, 8, 1, xr=(-6, 10.5), yr=(-1.5, 18.5), w=240, h=260, lab={'A': 'A(−4, 4)', 'C': 'C(8, 16)'})
    pB2.seg((-6, 2), (10.5, 18.5), '#c00000', 2.2)
    A = [
        q('A1', r'関数 \(y=ax^2\) のグラフが点 \((6,\ -12)\) を通るとき，\(a\) の値を求めなさい。', h=30),
        q('A2', r'関数 \(y=x^2\) のグラフ上に点 A\((-1,\ 1)\) と点 C があります。辺 AB が \(x\) 軸に，辺 BC が \(y\) 軸に平行になるように正方形 ABCD をつくります。点 C の座標を求めなさい。ただし，C の \(x\) 座標は正とします。',
          h=60, fig=pA.svg(), figw=48),
    ]
    pA1 = fig_sq(1, -1, 2, 1, xr=(-2.2, 3.2), yr=(-0.8, 5.2), w=220, h=230, lab={'B': 'B(t, 1)'})
    pA1.lab((0.5, 1), 't+1', 0, 16, 13, '#1f6fb5', bold=True)
    AANS = [
        ak('A1', m(r'a=-\dfrac{1}{3}'), calc([(r'-12=a\times6^2', 'x＝6、y＝−12 を入れる'), (r'-12=36a', ''), (r'a=-\dfrac{12}{36}=-\dfrac{1}{3}', '12 で約分')])),
        ak('A2', '(2, 4)', side(calc([
            (r'B=(t,\ 1)', 'C の x 座標を t。B は A と同じ高さ'),
            (r'AB=t-(-1)=t+1', '右の x − 左の x'),
            (r'C=(t,\ 1+(t+1))=(t,\ t+2)', '正方形なので BC＝AB'),
            (r't+2=t^2', 'C は y＝x² の上'),
            (r't^2-t-2=0', ''),
            (r'(t-2)(t+1)=0', 'かけて −2、たして −1'),
            (r't=2', 't＞0')]) + '<p>C(2, 2＋2)＝<b>(2, 4)</b></p>', pA1.svg(), 50)),
    ]
    Bq = [q('B', r'右の図のように，関数 \(y=ax^2\) のグラフ上に，点 A\((-4,\ 4)\) と点 C があります。辺 AB が \(x\) 軸に，辺 BC が \(y\) 軸に平行になるように正方形 ABCD をつくります。ただし，C の \(x\) 座標は正とします。次の問いに答えなさい。', [
        (r'(1)　\(a\) の値を求めなさい。', 25),
        ('(2)　点 C の座標を求めなさい。', 55),
        ('(3)　2 点 A，C を通る直線の式を求めなさい。', 35)], fig=pB.svg(), figw=52)]
    BANS = [
        ak('(1)', m(r'a=\dfrac{1}{4}'), calc([(r'4=a\times(-4)^2', 'A を代入'), (r'4=16a', '(−4)²＝16'), (r'a=\dfrac{4}{16}=\dfrac{1}{4}', '')])
           + mi('(−4)² を −16 にしない。')),
        ak('(2)', '(8, 16)', side(calc([
            (r'B=(t,\ 4),\ AB=t+4', 'C の x 座標を t'),
            (r'C=(t,\ 4+(t+4))=(t,\ t+8)', 'BC＝AB'),
            (r't+8=\dfrac{1}{4}t^2', 'C はグラフの上'),
            (r'4t+32=t^2', '両辺に 4 をかける'),
            (r't^2-4t-32=0', ''),
            (r'(t-8)(t+4)=0', 'かけて −32、たして −4'),
            (r't=8', 't＞0')]) + '<p>C(8, 8＋8)＝<b>(8, 16)</b></p>', pB1.svg(), 52)
           + mi('C の y 座標を t＋4 にしない。A の高さ 4 に、1 辺 t＋4 をたす。')),
        ak('(3)', m('y=x+8'), side(calc([
            (r'\text{傾き}=\dfrac{16-4}{8-(-4)}=\dfrac{12}{12}=1', 'y の増え方 ÷ x の増え方'),
            (r'y=x+b', ''),
            (r'16=8+b,\ b=8', 'C(8, 16) を入れる')]), pB2.svg(), 50)),
    ]
    return dict(year=Y, dai='大問5', title='関数 y＝ax² と正方形',
                kata='① 通る点を y＝ax² に代入して a ② 求める点の x 座標を t とおき、正方形の辺の長さを t で表す ③ 「点がグラフの上」で t の 2 次方程式 ④ 条件（x 座標が正）で答えを 1 つにする',
                A=A, AANS=AANS, B=Bq, BANS=BANS, btime='目標 12分', atime='目標 各4分')


ALL = {1: ('sugaku-ruidai01', d1), 2: ('sugaku-ruidai02', d2), 3: ('sugaku-ruidai03', d3), 4: ('sugaku-ruidai04', d4), 5: ('sugaku-ruidai05', d5)}

if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]] or list(ALL)
    for k in ks:
        name, fn = ALL[k]
        render(fn(), os.path.join(os.environ.get('RUIDAI_OUT', '/home/claude/ruidai_out'), 'tokyoseitoku-%s-%s.pdf' % (Y, name)))
