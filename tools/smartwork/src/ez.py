"""もっとやさしい解説（くわしい解説でもわからない生徒用）。 build.py --easy のときだけ使う。
   形：きかれていること → ことばカード → コマ送り（1コマ＝1つのこと＋図）→ 答え → ひとことまとめ"""
import re, math
import lib as L
from lib import T, fig, fr, tw, CUR, DN

KN = '<i class="kn"></i>'
plain = lambda s: re.sub(r'<[^>]*>', '', s)

# ---------------- Section ごとの「やさしく言うと」「きかれていること」「ひとことまとめ」
SEC = {
 56: ('合同＝切りぬいて重ねると、ぴったり同じになる形。\nコピー機でコピーした形と同じ。', '重なる点・辺・角を答える', '重なる順に文字を読む。順番がいちばん大事。'),
 57: ('三角形は、3つの合言葉（合同条件）のどれか1つがそろえば「合同」と言える。\n全部の辺と角を調べなくてよい。', '合同な三角形と、その合言葉（合同条件）を答える', '等しいしるしを数える → 辺3つ／辺・角・辺／角・辺・角。'),
 58: ('「A ならば B」の A＝はじめからわかっていること（仮定）。\nB＝これから言いたいこと（結論）。', '仮定と結論を分ける', '「ならば」の前が仮定、後ろが結論。'),
 59: ('証明＝「なぜそう言えるか」を順番に説明すること。\nたんていが証拠を3つ集めて、犯人を当てるのと同じ。', '「なぜそう言えるか」を順番に説明する（＝証明）', '証拠（等しいところ）を3つ集める → 合同 → 重なる辺・角も等しい。'),
 60: ('証明＝「なぜそう言えるか」を順番に説明すること。\nたんていが証拠を3つ集めて、犯人を当てるのと同じ。', '「なぜそう言えるか」を順番に説明する（＝証明）', '線が交わっていたら「×の角」、平行線があったら「Zの角」をさがす。'),
 61: ('二等辺三角形＝2つの辺が同じ長さの三角形。\nすると、下の2つの角（底角）も同じ大きさになる。', '角が何度かを計算で出す', '底角は等しい。3つの角をたすと180°。'),
 62: ('二等辺三角形を見たら、下の2つの角（底角）が等しいことを使う。', '「なぜそう言えるか」を順番に説明する（＝証明）', 'AB＝AC を見たら、すぐ ∠B＝∠C にしるしをつける。'),
 63: ('2つの角が同じ大きさなら、その三角形は二等辺三角形。', '二等辺三角形かどうかを、角で調べる', '同じ角の「向かい側」の辺どうしが等しい。'),
 64: ('「A ならば B」をひっくり返した「B ならば A」が、逆。\n「犬ならば動物」は正しいが、逆の「動物ならば犬」は正しくない（ねこもいる）。', '逆を作って、正しいかどうかを答える', '逆は入れかえるだけ。合わない例（反例）が1つあれば、正しくない。'),
 65: ('正三角形＝3つの辺が全部同じ長さ。\n角も全部同じで、どれも60°。', '正三角形のきまりを使って、角や辺を出す', '正三角形の角は、どれも60°。'),
 66: ('直角三角形は特別。\n「斜辺」と「もう1つ」が同じなら合同と言える。', '合同な直角三角形と、その合言葉を答える', 'まず斜辺（直角の向かい側の辺）をさがす。'),
 67: ('直角三角形は特別。\n「斜辺」と「もう1つ」が同じなら合同と言える。', '合同な直角三角形と、その合言葉を答える', '斜辺＋角なら「1つの鋭角」、斜辺＋辺なら「他の1辺」。'),
 68: ('90°の角がある三角形の証明は、直角三角形の合言葉を使う。', '「なぜそう言えるか」を順番に説明する（＝証明）', '「90°」と「斜辺」を必ず書く。'),
 69: ('平行四辺形＝向かい合う辺が平行な四角形。\n向かい合う辺も角も同じ。対角線はまん中で交わる。', 'x や y に入る数を出す', '向かい合う辺・角は等しい。となりの角はたして180°。'),
 70: ('「平行四辺形」と書いてあったら、\n向かい合う辺・向かい合う角・対角線のきまりが使える。', '「なぜそう言えるか」を順番に説明する（＝証明）', '平行四辺形 → 対辺・対角・対角線のどれを使うか考える。'),
 71: ('5つの条件のどれか1つに当てはまれば、平行四辺形と言える。', '平行四辺形と言えるかどうかを答える', '「向かい合うものどうし」が等しいかを見る。'),
 72: ('四角形が平行四辺形だと言うには、5つの条件のどれか1つをそろえる。', '「なぜそう言えるか」を順番に説明する（＝証明）', '5つの条件のうち、そろえやすい1つをねらう。'),
 73: ('長方形＝角が全部90°。ひし形＝辺が全部同じ。正方形＝その両方。\nどれも平行四辺形のなかま。', 'どの四角形になるかを答える', '角がそろえば長方形、辺がそろえばひし形、両方なら正方形。'),
 74: ('長方形＝4つの角が全部90°の四角形。\n対角線の長さが同じ。', '長方形のきまりを使って答える', '長方形は、角が全部90°で、対角線の長さが等しい。'),
 75: ('ひし形＝4つの辺が全部同じ長さの四角形。\n対角線は90°に交わる。', 'ひし形のきまりを使って答える', 'ひし形は、辺が全部等しく、対角線が垂直。'),
 76: ('正方形＝角は全部90°、辺も全部同じ長さ。\n長方形とひし形の両方のきまりが使える。', '正方形のきまりを使って答える', '正方形は、長方形でもあり、ひし形でもある。'),
 77: ('底辺が同じで高さも同じなら、形がちがっても面積は同じ。\n平行線の間は、どこも同じ高さ（線路のはばと同じ）。', '面積が同じ三角形をさがす', '平行線の上の辺を底辺にして、頂点をすべらせる。'),
 78: ('面積を変えずに、形だけ変える。\n底辺はそのまま。頂点を、底辺と平行な線の上で動かす。', '面積が同じになる点Pを見つける', '動かさない辺（底辺）に平行な線をひく。'),
 79: ('高さが同じ三角形は、底辺が2倍なら面積も2倍。\nピザを切り分けるのと同じ。', '面積の比（何対何か）を出す', '高さが同じ → 面積の比＝底辺の比。'),
 80: ('樹形図＝枝分かれの図。全部書くから、数えもれがなくなる。\n服の組み合わせ（上2着×下3着）を全部書き出すのと同じ。', '全部で何通りあるかを、もれなく数える', '1つ目をたてに書く → 枝をのばす → 右はしを数える。'),
 81: ('さいころ2つは、6×6＝36マスの表にすると全部見える。', 'あてはまる目の出方が何通りかを数える', '表に数を書く → 〇をつける → 〇を数える。'),
 82: ('並べるときは、樹形図で全部書き出す。\n一度使ったカードは、もう使えない。', '全部で何通りあるかを、もれなく数える', '一度使ったカードは、次の枝に書かない。'),
 83: ('選ぶだけのときは、（A、B）と（B、A）は同じもの。\nじゃんけんの対戦表と同じ考え方。', '選び方が何通りあるかを数える', '自分より「後ろ」のものとだけ、枝でつなぐ。'),
 84: ('たくさん選ぶときは、「選ばないほう」を数えると楽。\n5人から4人選ぶ＝休む1人を決めるのと同じ。', '選び方が何通りあるかを数える', '選ぶ数が多いときは、選ばないものを決める。'),
 85: ('2つの組に分けるときは、片方が決まれば、もう片方も決まる。', '分け方が何通りあるかを数える', '人数（個数）の少ないほうだけ決める。'),
 86: ('確率＝起こりやすさを表す分数。\nくじ10本のうち当たりが3本なら、当たる確率は {{3|10}}。', '起こりやすさ（確率）を分数で答える', '確率＝あてはまる数を上、全部の数を下に書いた分数。'),
 87: ('さいころ2つの確率は、36マスの表で考える。\n分母（下の数）はいつも36。', '起こりやすさ（確率）を分数で答える', '36マスの表 → 赤〇を数える → 赤〇の数を上、36を下に書く。'),
 88: ('硬貨は1枚ずつ区別して、樹形図で全部書き出す。\n2枚なら4通り、3枚なら8通り。', '起こりやすさ（確率）を分数で答える', '樹形図を全部書く → 赤〇を数える → 分数にする。'),
 89: ('カードをひく問題は、樹形図で全部書き出す。\nもどさないなら、同じカードは2回出ない。', '起こりやすさ（確率）を分数で答える', '「もどす」か「もどさない」かを最初に確かめる。'),
 90: ('同じ色の玉でも、1個ずつ別のもの。\n番号をつけて区別して数える。', '起こりやすさ（確率）を分数で答える', '同じ色の玉にも番号をつける（〇1、〇2 …）。'),
 91: ('「ふくまれる」「少なくとも」は、1つでも入っていればOK。', '起こりやすさ（確率）を分数で答える', '全部書き出して、あてはまるものに赤〇。'),
 92: ('四分位数＝小さい順に並べて、4等分したときの区切りの数。\n背の順に並んで、4つのグループに分けるのと同じ。', 'データを小さい順に並べて、区切りの数を出す', '並べる → まん中 → 前半のまん中 → 後半のまん中。'),
 93: ('箱ひげ図＝5つの数（最小・第1・中央・第3・最大）を図にしたもの。', '5つの数を出して、箱ひげ図とくらべる', 'ひげのはし → 箱のはし → 箱の中の線、の順に見る。'),
}

def sec(no, b):
    y, ask, tip = SEC[no] if no in SEC else SEC[int(no)]
    b = b.replace('<!--ASK-->', T(ask)).replace('<!--TIP-->', T(tip)).replace('<!--KG-->', T(y))
    return f'<div class="yz"><b>やさしく言うと</b><div>{T(y)}</div></div>' + b

# ---------------- ことばカード（その問題に出てくる言葉だけ、絵つきで）
_T = 'A .8,1.25;B 0,0;C 1.6,0'; _P = 'A .45,.95;B 0,0;C 1.6,0;D 2.05,.95'
mini = lambda P, **k: fig(P, w=k.pop('w', 92), h=k.pop('h', 62), fs=10, **k)
WORDS = [
 ('対頂角', '×の形の、向かい合う角。いつも等しい', lambda: mini('A 0,1;B 2,0;C 0,0;D 2,1;O 1,.5', segs=['AB', 'CD'], ang={'AOC': '1o', 'BOD': '1o'}, nolab='ABCDO')),
 ('錯角', '平行線にできる「Z」の形の角。等しい', lambda: mini('A 0,1;B 2,1;C 0,0;D 2,0;P 1.4,1;Q .6,0', segs=['AB', 'CD', 'PQ'], ang={'APQ': '1o', 'DQP': '1o'}, nolab='ABCDPQ')),
 ('同位角', '平行線の「同じ位置」の角。等しい', lambda: mini('A 0,1;B 2,1;C 0,0;D 2,0;P 1.3,1;Q .8,0;E 1.55,1.5;F .55,-.5', segs=['AB', 'CD', 'EF'], ang={'EPB': '1o', 'PQD': '1o'}, nolab='ABCDPQEF', h=70)),
 ('底角', '二等辺三角形の下の2つの角。等しい', lambda: mini(_T, polys=['ABC'], tick={'AB': 1, 'AC': 1}, ang={'ABC': '1o', 'ACB': '1o'}, nolab='ABC')),
 ('(?<!対)頂角', '二等辺三角形の、等しい辺ではさまれた角', lambda: mini(_T, polys=['ABC'], tick={'AB': 1, 'AC': 1}, ang={'BAC': '1r'}, nolab='ABC')),
 ('斜辺', '直角の向かい側の、いちばん長い辺', lambda: mini('A 0,1;B 0,0;C 1.7,0', polys=['ABC'], rt=['ABC'], hl={'AC': 'r'}, nolab='ABC')),
 ('鋭角', '90°より小さい角', lambda: mini('A 0,1;B 0,0;C 1.7,0', polys=['ABC'], rt=['ABC'], ang={'ACB': '1o'}, nolab='ABC')),
 ('対辺', '向かい合う辺', lambda: mini(_P, polys=['ABCD'], hl={'AD': 'r', 'BC': 'r'}, nolab='ABCD')),
 ('対角線', '向かい合う頂点を結ぶ線', lambda: mini(_P, polys=['ABCD'], segs=['AC'], hl={'AC': 'r'}, nolab='ABCD')),
 ('対角(?!線)', '向かい合う角', lambda: mini(_P, polys=['ABCD'], ang={'BAD': '1o', 'BCD': '1o'}, nolab='ABCD')),
 ('中点', 'まん中の点。左右が同じ長さ', lambda: mini('A 0,0;M 1,0;B 2,0', segs=['AB'], tick={'AM': 1, 'MB': 1}, dots='M', h=30, nolab='AB')),
 ('(?<!垂直)二等分線', '角を、同じ大きさ2つに分ける線', lambda: mini('A 1.8,1;O 0,0;B 2,0;P 2,.52', segs=['OA', 'OB', 'OP'], ang={'AOP': '1o', 'POB': '1o'}, nolab='AOBP')),
 ('垂線|垂直|⊥', '90°（直角）に交わること', lambda: mini('A 0,0;B 2,0;H 1,0;P 1,1', segs=['AB', 'PH'], rt=['PHB'], nolab='ABHP')),
 ('外角', '辺をのばしてできる、外側の角', lambda: mini('A .6,1;B 0,0;C 1.3,0;D 2.1,0', polys=['ABC'], segs=['CD'], ang={'ACD': '1r'}, nolab='ABCD')),
 ('∥|平行', 'どこまでのばしても交わらない', lambda: mini('A 0,.7;B 2,.7;C 0,0;D 2,0', segs=['AB', 'CD'], par=['AB', 'CD'], nolab='ABCD', h=36)),
 ('≡|合同', 'ぴったり重なる形（形も大きさも同じ）', None),
 ('仮定', '問題文に書いてあること。そのまま使ってよい', None),
 ('結論', 'これから説明したいこと（ゴール）', None),
 ('共通', '2つの三角形が、いっしょに使っている辺や角', None),
 ('対応', '重ねたとき、ぴったり重なる相手', None),
 ('反例', '「正しくない」とわかる、合わない例', None),
 ('樹形図', '枝分かれの図。もれなく書き出せる', None),
 ('確率', '起こりやすさ。あてはまる数を上、全部の数を下に書いた分数', None),
 ('約分|約分する', '分数の上と下を、同じ数でわって小さくする', None),
 ('中央値', '小さい順に並べたときの、まん中の数', None),
 ('四分位範囲', '第3四分位数−第1四分位数（箱の長さ）', None),
 ('第1四分位数', '前半（小さいほうの半分）のまん中の数', None),
 ('第3四分位数', '後半（大きいほうの半分）のまん中の数', None),
 ('延長', '線を、まっすぐ先へのばすこと', None),
 ('等積|面積の等しい|面積が等しい', '形はちがっても、広さが同じ', None),
]
_wc = {}
def words(s, n=4):
    hit = []
    for pat, exp, f in WORDS:
        m = re.search(pat, s)
        if m: hit.append((m.start(), pat.split('|')[-1] if pat[0] in '∥≡' else re.sub(r'\(\?.*?\)', '', pat.split('|')[0]), exp, f))
    hit.sort(key=lambda x: x[0]); out = ''
    for _, name, exp, f in hit[:n]:
        if f and name not in _wc: _wc[name] = f()
        out += f'<div class="wc">{_wc.get(name, "")}<div><b>{name}</b>＝{exp}</div></div>'
    return f'<div class="ws">{out}</div>' if out else ''

def ask_of(s):
    if re.search('証明(しなさい|した|を完成)', s): return '「なぜそう言えるか」を順番に説明する（＝証明）'
    if '確率' in s: return '起こりやすさ（確率）を分数で答える'
    if re.search('何通り|何個|何本|何試合|何種類|全部で何', s): return '全部でいくつあるかを、もれなく数える'
    if '合同条件' in s: return '合同な三角形と、その合言葉（合同条件）を答える'
    if '∠x' in s: return '角が何度かを計算で出す'
    if re.search('[xyab]の値', s): return 'x や y に入る数を出す'
    return '<!--ASK-->'

# ---------------- 計算の順番（＋−×が2つ以上つづく式を、1つずつに分ける）
def cnum(i): return f'<i class="c">{i}</i>'
def calc_memo(raw):
    s = re.sub(r'<<.*?>>', '', raw, flags=re.S); s = re.sub(r'[\s　\[\]]', '', s); out = ''
    m = re.search(r'(?<![\d.（(|])(\d+(?:\.\d+)?)(°?)((?:[−＋×]\d+(?:\.\d+)?°?){2,})＝(\d+(?:\.\d+)?)', s)
    if m:
        u = m[2]; nums = [float(m[1])] + [float(x) for x in re.findall(r'[−＋×](\d+(?:\.\d+)?)', m[3])]; ops = re.findall(r'[−＋×]', m[3])
        f = L.fmt; order = [i for i, o in enumerate(ops) if o == '×'] + [i for i, o in enumerate(ops) if o != '×']
        rank = {i: k + 1 for k, i in enumerate(order)}
        expr = f(nums[0]) + u + ''.join(f'<span class="op">{o}{cnum(rank[i])}</span>{f(nums[i + 1])}{u}' for i, o in enumerate(ops))
        v = nums[:]; alive = list(range(len(nums))); steps = []
        for k, i in enumerate(order):
            a = max(j for j in alive if j <= i); b = min(j for j in alive if j > i)
            r = v[a] * v[b] if ops[i] == '×' else (v[a] + v[b] if ops[i] == '＋' else v[a] - v[b])
            steps.append(f'{cnum(k + 1)} {f(v[a])}{ops[i]}{f(v[b])}＝<b>{f(r)}</b>'); v[a] = r; alive.remove(b)
        if abs(v[alive[0]] - float(m[4])) < 1e-9:
            out += f'<div class="cm"><b>計算の順番</b>{expr}<br>' + '　→　'.join(steps) + '</div>'
    m = re.search(r'\{\{(\d+)°?\|(\d)\}\}＝(\d+(?:\.\d+)?)', s)
    if m and int(m[2]) in (2, 3) and abs(int(m[1]) / int(m[2]) - float(m[3])) < 1e-9:
        n = int(m[2]); w = 150 / n
        bar = ''.join(f'<rect x="{1 + i * w}" y="1" width="{w}" height="20" fill="{"#FFE9A0" if i == 0 else "#fff"}" stroke="#444"/><text x="{1 + i * w + w / 2}" y="11.5" class="t" style="font-size:12px">{m[3]}</text>' for i in range(n))
        out += f'<div class="cm"><b>分数の計算</b>{m[1]} を {n}つに等しく分ける → 1つ分は <b>{m[3]}</b><br><svg width="152" height="22">{bar}</svg></div>'
    return out

# ---------------- コマ
def svgw(h): return sum(float(x) for x in re.findall(r'<svg[^>]*?\swidth="([\d.]+)"', h))
def lines(b):
    """本文を「1行＝1つのこと」に分けて番号をふる。<<…>> は ← のメモ"""
    if not b: return ''
    if re.search(r'<(div|table|svg)', b): return T(b)
    b = re.sub(r'<<(.*?)>>', lambda m: '<<' + m[1].replace('\n', ' ') + '>>', b, flags=re.S)
    G = []; prev = ''
    for ln in b.split('\n'):
        if not ln.strip('　 '): continue
        mid = prev and not prev.startswith('<<') and (plain(T(prev)).rstrip()[-1:] in 'はをのがでとにへもや、「（・' or ln[0] in '。、」）' or (ln[0] in 'のをがにで' and prev.rstrip()[-1:] in '）)」'))
        new = not G or ln[0] in '①②③④⑤⑥' or not (mid or ln[0] in '　＝→−＋<（' or ln.startswith('よって'))
        if ln.startswith('<<') and G: new = False
        if new: G.append([ln])
        elif mid: G[-1][-1] += ln.lstrip('　')
        else: G[-1].append(ln)
        prev = ln
    out = ''
    for i, g in enumerate(G):
        mark = i + 1
        if g[0][0] in '①②③④⑤⑥': mark = '①②③④⑤⑥'.index(g[0][0]) + 1; g[0] = g[0][1:].lstrip()
        main = [x for x in g if not x.startswith('<<')]; memo = [x[2:-2] for x in g if x.startswith('<<')]
        h = T('\n'.join(x.lstrip('　') if j else x for j, x in enumerate(main)))
        h += ''.join(f'<div class="nz">← {T(x)}</div>' for x in memo) + calc_memo('\n'.join(g))
        out += f'<div class="ln">{cnum(mark) if len(G) > 1 else ""}<div>{h}</div></div>'
    return out
def koma(title, figh='', body='', wide=None, cls=''):
    if wide is None:
        ws = [float(x) for x in re.findall(r'<svg[^>]*?\swidth="([\d.]+)"', figh)]; w = (max(ws, default=0) if 'flex-direction:column' in figh else sum(ws) + 26 * figh.count('<b>') * ('class="opr"' in figh))
        wide = bool(figh) and (w * 1.25 > 296 or 'class="tb' in figh or 'class="two' in figh or 'data-wide' in figh)
    return (f'<div class="km{" wd" if wide else ""}{" " + cls if cls else ""}"><div class="kh">{KN}<b>{T(title)}</b></div>'
            f'<div class="kb">{f"<div class=\"kf\">{figh}</div>" if figh else ""}{f"<div class=\"kt\">{body}</div>" if body else ""}</div></div>')
def step(n, t, b, f=''):
    nt = ''.join(re.findall(r'<div class="nt">.*?</div>', f, flags=re.S)); f = re.sub(r'<div class="nt">.*?</div>', '', f, flags=re.S)
    return koma(t, f, lines(b) + nt.replace('class="nt"', 'class="nz"'))

def q(no, text, ans, bl, f='', wide=False, ask=None, nokg=False):
    body = ''.join(bl); nm = no or DN[CUR['d']]; k = [0]
    def num(m): k[0] += 1; return f'<i class="kn">{k[0]}</i>'
    body = re.sub(re.escape(KN), num, body)
    ld = CUR.get('lead'); lt = lf = ''
    if ld:
        m = re.match(r'\((\d)\)', ld[0].strip())
        if not m or nm.startswith(f'({m[1]})'): lt, lf = ld
    full = (lt + '\n' if lt else '') + text
    small = f'<small>{DN[CUR["d"]]}</small>' if no else ''
    a = T(ans)
    if re.search(r'\(1\).*　+\(2\)', ans) and len(plain(a)) > 22: a = re.sub(r'　+(\(\d\))', r'<br>\1', a)
    code = ",".join(map(str, L.codes(no)))
    return (f'<div class="q ez d{CUR.get("col") or CUR["d"]}" data-d="{CUR["d"]}" data-c="{code}" data-n="{nm}">'
            f'<div class="pb{" wide" if wide else ""}"><div class="tx">{L.mk(no)}<i class="no">{small}{nm}</i></a>{T(full)}</div>{lf}{f}</div>'
            f'<div class="ak"><b>きかれていること</b>{T(ask) if ask else ask_of(full)}</div>{"" if nokg else "<div class=kg><b>考え方</b><div>"+(T(CUR['kg']) if CUR.get('kg') else '<!--KG-->')+"</div></div>"}{words(plain(T(full)) + plain(body))}'
            f'{body}<div class="an"><i>{no if len(no) < 9 else ""}{"の" if no and len(no) < 9 else ""}答え</i><span>{a}</span></div>'
            f'<div class="hm"><b>ひとことまとめ</b>{T(CUR["tip"]) if CUR.get("tip") else "<!--TIP-->"}</div></div>')

# ---------------- 証明（コマ送り）
REASON = [('仮定', '問題文に書いてある'), ('共通な辺', '2つの三角形が、同じ辺をいっしょに使っている'), ('共通な角', '2つの三角形が、同じ角をいっしょに使っている'),
 ('対頂角', '×の形の向かい合う角は等しい'), ('錯角', '平行線の「Z」の形の角は等しい'), ('同位角', '平行線の同じ位置の角は等しい'),
 ('二等辺三角形の底角', '二等辺三角形の下の2つの角は等しい'), ('正三角形', '正三角形は、辺も角も全部等しい（角は60°）'),
 ('対角線.*中点', '平行四辺形の対角線は、まん中で交わる'), ('平行四辺形の対辺', '平行四辺形の向かい合う辺は等しい'), ('平行四辺形の対角', '平行四辺形の向かい合う角は等しい'),
 ('合同な図形の対応する', '合同な図形は、重なる辺・角が等しい'), ('内角の和', '三角形の3つの角をたすと180°'), ('となり合う角', '平行四辺形のとなりの角をたすと180°'),
 ('二等分線', '角を半分に分けている'), ('中点', 'まん中の点だから、左右が同じ長さ'), ('斜辺', '斜辺＝直角の向かい側の辺'), ('⊥', '90°に交わっている')]
def easy_reason(w):
    w = plain(T(w)); e = [b for a, b in REASON if re.search(a + ('(?!線)' if a.endswith('対角') else ''), w)]
    return f'<div class="rs"><b>わけ</b>{w}' + ''.join(f'<br>＝ {x}' for x in e[:2]) + '</div>' if w else ''
CONDS = [('斜辺と1つの鋭角', 5), ('斜辺と他の1辺', 4), ('3辺', 0), ('2辺とその間の角', 1), ('1辺とその両端の角', 2), ('3組の辺', 0), ('2組の辺とその間の角', 1), ('1組の辺とその両端の角', 2)]
_R = 'A 0,1.05;B 0,0;C 1.7,0'
def cond_cards(end):
    e = plain(T(end)); hit = next((i for n, i in CONDS if n in e), None)
    if hit is None: return '', ''
    cards = [('3辺', lambda: mini(_T, polys=['ABC'], tick={'AB': 1, 'BC': 2, 'CA': 3}, nolab='ABC'), '辺・辺・辺'),
             ('2辺とその間の角', lambda: mini(_T, polys=['ABC'], tick={'AB': 1, 'BC': 2}, ang={'ABC': '1o'}, nolab='ABC'), '辺・角・辺'),
             ('1辺とその両端の角', lambda: mini(_T, polys=['ABC'], tick={'BC': 1}, ang={'ABC': '1o', 'ACB': '2b'}, nolab='ABC'), '角・辺・角'),
             None,
             ('斜辺と他の1辺', lambda: mini(_R, polys=['ABC'], rt=['ABC'], hl={'AC': 'r'}, tick={'BC': 1}, nolab='ABC'), '直角＋斜辺＋辺'),
             ('斜辺と1つの鋭角', lambda: mini(_R, polys=['ABC'], rt=['ABC'], hl={'AC': 'r'}, ang={'ACB': '1o'}, nolab='ABC'), '直角＋斜辺＋角')]
    use = [4, 5] if hit >= 4 else [0, 1, 2]
    if '組の' in e: cards = [(re.sub(r'^([123])辺', r'\1組の辺', c[0]), *c[1:]) if c else c for c in cards]      # 学校の書き方に合わせる
    global mini; _m = mini; mini = lambda P, **k: _m(P, w=112, h=76, **k)
    h = '<div class="cc">' + ''.join(f'<div class="{"on" if i == hit else ""}">{cards[i][1]()}<br>{cards[i][0]}<small>（{cards[i][2]}）</small></div>' for i in use) + '</div>'
    mini = _m
    return h, cards[hit][0]
def _ring(x, n): return x if len(x) == 3 else n[n.index(x) - 1] + x + n[(n.index(x) + 1) % len(n)]
def goal_of(end):
    last = [x for x in end.split('\n') if x.strip()][-1]; last = plain(T(last))
    g = re.split('から、|よって、|ので、', last)[-1].rstrip('。')
    return re.sub('である$', '', g)
def goal_marks(g, n1, n2):
    hl, ang = {}, {}
    try:
        m = re.search(r'([A-Z]{2})＝([A-Z]{2})', g)
        if m and '∠' not in g: hl = {m[1]: 'p', m[2]: 'p'}
        m = re.search(r'∠([A-Z]{1,3})＝∠([A-Z]{1,3})', g)
        if m: ang = {_ring(m[1], n1): '1p', _ring(m[2], n2): '1p'}
    except Exception: pass
    return hl, ang
def _same(key, x):
    if x[0] == 's': return len(key) == 2 and set(key) == set(x[1])
    return len(key) == 3 and key[1] == x[1][1] and set(key) == set(x[1])
def line_frames(base, mark, lines_, bs, kw=185, extra=None):
    """番号つきの1行＝1コマ。図は、その行までのしるしだけを出す"""
    out = []; i = 0; pre = []
    for l in lines_:
        e, _, w = l.partition('|')
        if e[0] == '*': pre.append((e[1:], w)); continue
        i += 1; m = dict(base); m.update(mark); m['w'] = min(m.get('w', 170) * 1.1, kw); m.pop('h', None)
        later = [x for x in bs if x[2] > i]; cur = [x for x in bs if x[2] == i]
        for key in ('tick', 'ang'):
            if key in m: m[key] = {k: v for k, v in m[key].items() if not any(_same(k, x) for x in later)}
        hl = dict(m.get('hl', {}))
        for x in cur:
            if x[0] == 's': hl[x[1]] = x[3]
        m['hl'] = hl; m['badge'] = [x for x in bs if x[2] <= i]
        c = L.lcol(w)
        body = ''.join(f'<div class="pr">{T(a)}{"<small>（" + plain(T(b)) + "）</small>" if b else ""}</div>' for a, b in pre)
        if pre: body = '<div class="prb"><b>その前に</b>' + body + '</div>'
        body += f'<div class="eq1"><b class="nb {c}">{i}</b>{T(e)}</div>' + easy_reason(w) + ('<div class="rs"><b>わけ</b>上の「その前に」からわかる</div>' if pre and not w else '')
        out.append(koma(f'等しいところ {i}つ目' + ('（問題文から）' if c == 'r' else '（自分で見つける）'), fig(**m), body, wide=False)); pre = []
    return out, pre

def proof(no, text, ans, base, mark, pr, wy, lines_, end, ms, n1, n2, tail=''):
    b = dict(base); b['h'] = min(b.get('h') or 999, 100)
    A, B = L.badges(lines_, n1, n2); seen = set(); bs = []
    nl = [l for l in lines_ if l[0] != '*']
    com = {int(x[2]) for x in A if x[0] == 'a' and '共通' in nl[x[2] - 1]}
    for x in A + [y for y in B if not (y[0] == 'a' and y[2] in com)]:
        k = (x[0], frozenset((x[1][0], x[1][-1])), x[1][1] if x[0] == 'a' else '')
        if k not in seen: seen.add(k); bs.append(x)
    g = goal_of(end); cong = f'△{n1}≡△{n2}'; direct = '≡' in g
    hl, ang = goal_marks(g, n1, n2)
    m0 = dict(base); m0['w'] = min(m0.get('w', 170) * 1.1, 185); m0.pop('h', None); m0['hl'] = {**m0.get('hl', {}), **hl}; m0['ang'] = {**m0.get('ang', {}), **ang}
    F = [koma('ゴールをたしかめる', fig(**m0), f'<div class="ln"><div>言いたいことは <b class="gl">{g}</b>' + ('（図の紫のところ）' if hl or ang else '') + '</div></div>'
              + ('' if direct else f'<div class="ln"><div><b>作戦</b>：{"それが入った" if hl or ang else ""}2つの三角形が<br>「ぴったり重なる（合同）」と言う。<br>→ 重なる辺や角は等しい、と言える。</div></div>'), wide=False)]
    m1 = dict(base); m1['w'] = m0['w']; m1.pop('h', None); m1['fill'] = mark.get('fill', {})
    cols = {'y': '黄色', 'b': '青', 'g': '緑', 'o': 'オレンジ', 'p': '紫', 'w': '白'}
    leg = '　'.join(f'{cols.get(c, "")}＝△{k}' for k, c in m1['fill'].items())
    F.append(koma('2つの三角形に色をぬる', fig(**m1), f'<div class="ln"><div>くらべるのは <b>△{n1}</b> と <b>△{n2}</b><br>{leg}</div></div><div class="nz">{T(wy)}</div><div class="ln"><div>この2つの「等しいところ」を<b class="r">3つ</b>さがす。</div></div>', wide=False))
    fr_, rest = line_frames(base, mark, lines_, bs)
    F += fr_
    cc, cn = cond_cards(end)
    ks = ''.join('辺' if x[0] == 's' else '角' for x in A)
    ma = dict(base); ma.update(mark); ma['w'] = m0['w']; ma.pop('h', None); ma['badge'] = bs; fall = fig(**ma)      # ①②③のしるしが全部入った図
    if cc: F.append(koma('合言葉（合同条件）をえらぶ', fall, f'<div class="ln"><div>図の①②③は「<b>{"・".join(ks)}</b>」' + ('（＋直角と斜辺）' if '斜辺' in cn else '') + f' → <b class="r">{cn}</b></div></div>{cc}'))
    F.append(koma('証明を書く（図の①②③を、順番に書くだけ）', fall, L.tmpl(n1, n2, lines_, end), wide=True))
    if not direct:
        pp = pr((A, B)) if callable(pr) else pr
        F.append(koma('ゴール！', pp, f'<div class="ln"><div>{cong}（ぴったり重なる）<br>→ 重なる辺・角は等しい<br>→ <b class="gl">{g}</b></div></div>'))
    tl = (L.miss(ms) if ms else '') + tail
    return q(no, text, ans, F + [tl], f='' if L.WORKLEAD() else fig(**b), ask=f'「{g}」と言えるわけを、順番に説明する（＝証明）', nokg=True)

def pj(no, text, base, mk, note, head, lines_, end, ms):
    b = dict(base); b['h'] = 100
    nm = re.search('四角形([A-Z]{4})', head); nm = nm[1] if nm else 'ABCD'
    P = L.pts(base['P']) if isinstance(base['P'], str) else base['P']
    A, B = L.badges(lines_, nm, nm); seen = set(); bs = []
    for x in A + B:
        k = (x[0], frozenset((x[1][0], x[1][-1])), x[1][1] if x[0] == 'a' else '')
        if k not in seen and all(c in P for c in x[1]): seen.add(k); bs.append(x)
    g = goal_of(end); cond = re.search(r'\[\[(.+?)\]\]', end); cond = cond[1] if cond else ''
    m0 = dict(base); m0['w'] = min(m0.get('w', 170) * 1.1, 185); m0.pop('h', None)
    F = [koma('ゴールをたしかめる', fig(**m0), f'<div class="ln"><div>言いたいことは <b class="gl">{g}</b></div></div>'
              + (f'<div class="ln"><div><b>作戦</b>：「<b class="r">{cond}</b>」を言えばよい。</div></div>' if cond else '') + f'<div class="nz">{T(note)}</div>', wide=False)]
    fr_, rest = line_frames(base, mk, lines_, bs)
    for i, k in enumerate(fr_): fr_[i] = k.replace('等しいところ ', 'わかること ')
    F += fr_
    ma = dict(base); ma.update(mk); ma['w'] = m0['w']; ma.pop('h', None); ma['badge'] = bs
    F.append(koma('証明を書く（図の番号の順に書くだけ）', fig(**ma), L.tmpl(head, '', lines_, end), wide=True))
    return q(no, text, '下の証明', F + [L.miss(ms) if ms else ''], f=fig(**b), ask=f'「{g}」と言えるわけを、順番に説明する（＝証明）', nokg=True)

# ---------------- 角度（わかった順に、1コマに1つずつ書きこむ）
def ang_q(no, P, polys, given, found, steps, ans, segs, w, ms, tick, h, text, AB):
    tk = {AB[0]: 1, AB[1]: 1} if tick else {}; nol = [p for p in 'XY' if p in P]
    f1 = fig(P, polys, segs, call=given, w=w, h=h, nolab=nol)
    G = []
    for ln in steps.split('\n'):
        if ln[:1] in '①②③④⑤⑥' or not G: G.append([ln])
        else: G[-1].append(ln)
    numof = lambda v: next((('①②③④⑤⑥'.index(c) + 1) for c in v if c in '①②③④⑤⑥'), len(G))
    F = []
    if tick: F.append(koma('同じ長さの辺にしるしをつける', fig(P, polys, segs, tick=tk, call=given, w=w, h=h, nolab=nol),
                           f'<div class="ln"><div>{AB[0]}＝{AB[1]} だから二等辺三角形。<br>等しい辺に同じしるし（｜）をつける。</div></div>', wide=False))
    for i, g in enumerate(G):
        k = i + 1; call = dict(given); an = {}
        for key, v in found.items():
            n = min(numof(v), len(G))
            if n > k: continue
            if n < k: v = re.sub(r'^[rbgo]:', 'k:', v) if re.match(r'^[rbgo]:', v) else v
            v = re.sub('[①-⑥]', '', v); call[key] = v; an[key] = '1' + (v[0] if v[1:2] == ':' and v[0] in 'rbgo' else 'k')
        t = re.sub(r'^[①-⑥]\s*', '', g[0]); head = plain(T(re.sub(r'＝.*', '', t)))[:14]
        F.append(koma('∠x を出す' if i == len(G) - 1 else 'わかる角を1つ出して、図に書きこむ', fig(P, polys, segs, tick=tk, call=call, ang=an, w=w, h=h + 6, nolab=nol), lines('\n'.join([t] + g[1:])), wide=False))
    return q(no, text, ans, F + [L.miss(ms) if ms else ''], f=f1, ask='∠x が何度かを、計算で出す')

# ---------------- 合同な三角形をさがす／逆
def cg(no, text, ans, pp, memo, f, right=False):
    cc, cn = cond_cards(ans)
    F = [koma('直角をそろえて並べる' if right else '向きをそろえて並べて、同じしるしをさがす', pp, f'<div class="ln"><div>{T(memo)}</div></div>' if memo else '')]
    if cc: F.append(koma('合言葉（合同条件）をえらぶ', cc, f'<div class="ln"><div>上の図のしるしと同じ形のカードをえらぶ<br>等しいしるしの組み合わせ → <b class="r">{cn}</b></div></div>', wide=True))
    return q(no, text, ans, F, f=f, ask='合同な三角形と、その合言葉（合同条件）を答える')
def gy(no, a, b, rev, ok, body, f, full):
    bx = lambda t, c, bg: f'<span style="display:inline-block;border:1.6px solid {c};border-radius:5px;padding:1px 9px;background:{bg};font-weight:bold">{t}</span>'
    A = bx(a, '#1769AA', '#E8F2FB'); B = bx(b, '#C07000', '#FFF6E8')
    F = [koma('「ならば」の前と後ろに分ける', gyfig(a, b), f'<div class="ln"><div style="line-height:2">{A} ならば {B}<br><span class="nz">前（青）＝仮定　後ろ（オレンジ）＝結論</span></div></div>'),
         koma('前と後ろを入れかえる → これが「逆」', gyfig(a, b, True), f'<div class="ln"><div style="line-height:2">{B} ならば {A}</div></div>'),
         koma('逆が正しいか調べる', f, lines(body) + f'<div class="ln"><div>→ <b class="r">{ok}</b></div></div>')]
    return q(no, full or f'{a} ならば、{b} である', f'逆：{rev}<br>{ok}', F, ask='逆を作って、正しいかどうかを答える')

# ---------------- 文字だけのコマをなくすための図（2026-12-22 先生の指示：ステップごとに図、わけが目で見てわかるように）
def fracfig(h, n, what='赤〇'):
    """n マスのうち h マスに色。約分できるときは、同じ数ずつ太い青わくでまとめる（約分のわけ）"""
    g = math.gcd(h, n); cand = [c for c in range(g, 21, g) if n % c == 0 and c >= min(5, n)]
    cols = n if n <= 12 else (cand[0] if cand else 10); u = 24 if cols <= 10 else (20 if cols <= 12 else (14 if cols <= 18 else 12.5)); rows = -(-n // cols)
    o = ''.join(f'<rect x="{1 + (i % cols) * u:.1f}" y="{1 + (i // cols) * u:.1f}" width="{u}" height="{u}" fill="{"#F4B6B6" if i < h else "#fff"}" stroke="#555" stroke-width=".9"/>' for i in range(n))
    if g > 1: o += ''.join(f'<rect x="{2.2 + (k * g % cols) * u:.1f}" y="{2.2 + (k * g // cols) * u:.1f}" width="{g * u - 2.4:.1f}" height="{u - 2.4:.1f}" rx="3" fill="none" stroke="#1769AA" stroke-width="2.4"/>' for k in range(n // g))
    cap = f'{n}マスのうち <b class="r">{h}マス</b>に色' + (f'<br><b style="color:#1769AA">{g}マスずつ</b>まとめると<br>{n // g}組のうち <b class="r">{h // g}組</b>' if g > 1 else '')
    return f'<svg width="{cols * u + 2:.0f}" height="{rows * u + 2:.0f}">{o}</svg><div class="nz" style="text-align:center">{cap}</div>'
def numtree(t):
    """樹形図の右はしに 1、2、3… と番号をふる（数えるコマ用）"""
    k = [0]
    def go(n):
        if not n[1]: k[0] += 1; return (n[0], [], f'{k[0]}', False)
        return (n[0], [go(c) for c in n[1]], n[2], False)
    return [go(r) for r in t]
def bfig(lines_, n1, n2, **kw):
    """証明の①②③の番号札をつけた図"""
    A, B = L.badges(lines_, n1, n2); seen = set(); bs = []
    for x in A + B:
        k = (x[0], frozenset((x[1][0], x[1][-1])), x[1][1] if x[0] == 'a' else '')
        if k not in seen: seen.add(k); bs.append(x)
    return fig(badge=bs, **kw)
def _tw(s): return sum(13 if ord(c) > 0x2fff else 13 if c in '△∠＝⊥∥' else 9.8 if c.isupper() else 7.8 for c in s) + 20
def gyfig(a, b, swap=False):
    """「a ならば b」の前（青）と後ろ（オレンジ）。swap＝入れかえて逆をつくる図"""
    a, b = plain(T(a)), plain(T(b)); w = max(_tw(a), _tw(b), 76)
    def bx(x, y, t, c, bg, op=1): return f'<g opacity="{op}"><rect x="{x}" y="{y}" width="{w}" height="27" rx="5" fill="{bg}" stroke="{c}" stroke-width="1.9"/><text x="{x + w / 2}" y="{y + 14}" font-size="13" font-weight="bold" text-anchor="middle" dominant-baseline="central" fill="#111">{t}</text></g>'
    A = lambda x, y, op=1: bx(x, y, a, '#1769AA', '#E8F2FB', op); B = lambda x, y, op=1: bx(x, y, b, '#C07000', '#FFF6E8', op)
    dn = lambda x, op=1: f'<g opacity="{op}"><line x1="{x}" y1="48" x2="{x}" y2="66" stroke="#444" stroke-width="1.6"/><path d="M{x - 5},64 L{x + 5},64 L{x},72 Z" fill="#444"/><text x="{x + 9}" y="59" font-size="11.5" fill="#444" dominant-baseline="central">ならば</text></g>'
    tl = lambda x, y, t, c: f'<text x="{x}" y="{y}" font-size="11.5" font-weight="bold" fill="{c}" dominant-baseline="central">{t}</text>'
    if not swap:
        return f'<svg width="{w + 82:.0f}" height="104">' + A(2, 20) + dn(2 + w / 2) + B(2, 74) + tl(w + 8, 34, '前＝仮定', '#1769AA') + tl(w + 8, 88, '後ろ＝結論', '#C07000') + '</svg>'
    X = w + 56; hd = lambda x, t: f'<text x="{x + w / 2}" y="9" font-size="11.5" font-weight="bold" text-anchor="middle" fill="#555">{t}</text>'
    cr = (f'<path d="M{4 + w},34 C{w + 34},34 {w + 26},88 {X - 9},88" fill="none" stroke="#1769AA" stroke-width="1.8"/><path d="M{X - 10},83 L{X - 10},93 L{X - 1},88 Z" fill="#1769AA"/>'
          f'<path d="M{4 + w},88 C{w + 34},88 {w + 26},34 {X - 9},34" fill="none" stroke="#C07000" stroke-width="1.8"/><path d="M{X - 10},29 L{X - 10},39 L{X - 1},34 Z" fill="#C07000"/>')
    return f'<svg width="{X + w + 4:.0f}" height="104">' + hd(2, 'もとの文') + hd(X, '逆') + A(2, 20, .55) + dn(2 + w / 2, .55) + B(2, 74, .55) + cr + B(X, 20) + dn(X + w / 2) + A(X, 74) + '</svg>'
def bal(l, r): return f'<div class="bal"><div>{T(l)}</div><div>{T(r)}</div></div>'
def balstep(l1, r1, op, l2, r2):
    """てんびん：両方に同じことをしても、つり合ったまま"""
    return f'<div class="bals">{bal(l1, r1)}<div class="balop">▼ {T(op)} ▼</div>{bal(l2, r2)}</div>'
def jump(lo, hi, a, b, lab, la, lb):
    """数直線の上を a から b へ動く（たし算・ひき算のわけ）"""
    u = 26; X = lambda v: 14 + (v - lo) * u; y = 58; W = X(hi) + 14
    o = f'<line x1="4" y1="{y}" x2="{W - 4}" y2="{y}" stroke="#333" stroke-width="1.5"/>' + ''.join(f'<line x1="{X(v)}" y1="{y - 5}" x2="{X(v)}" y2="{y + 5}" stroke="#333" stroke-width="1.2"/><text x="{X(v)}" y="{y + 15}" font-size="11" text-anchor="middle" fill="#333">{v}</text>' for v in range(lo, hi + 1))
    o += f'<path d="M{X(a)},{y - 8} Q{(X(a) + X(b)) / 2},{y - 50} {X(b) + (3 if b < a else -3)},{y - 9}" fill="none" stroke="#C00000" stroke-width="2"/><path d="M{X(b) - 4},{y - 15} L{X(b) + 7},{y - 13} L{X(b)},{y - 5} Z" fill="#C00000"/>'
    o += f'<text x="{(X(a) + X(b)) / 2}" y="{y - 38}" font-size="12.5" font-weight="bold" text-anchor="middle" fill="#C00000">{lab}</text><circle cx="{X(a)}" cy="{y}" r="4" fill="#1769AA"/><circle cx="{X(b)}" cy="{y}" r="4" fill="#C00000"/>'
    o += f'<text x="{X(a)}" y="{y + 30}" font-size="12" font-weight="bold" text-anchor="middle" fill="#1769AA">{la}</text><text x="{X(b)}" y="{y + 30}" font-size="12" font-weight="bold" text-anchor="middle" fill="#C00000">{lb}</text>'
    return f'<svg width="{W:.0f}" height="{y + 38}">{o}</svg>'

# ---------------- さいころの表
def frac_koma(h, n, what='赤〇'):
    g = math.gcd(h, n)
    b = f'<div class="ln"><div>確率＝{fr("あてはまる数（" + what + "）", "全部の数")}＝{fr(h, n)}</div></div>'
    if g > 1: b += (f'<div class="cm"><b>約分</b>上と下を、同じ数 <b>{g}</b> でわる<br>上：{h} を {g} でわる → <b>{h // g}</b>　　下：{n} を {g} でわる → <b>{n // g}</b></div>'
                    f'<div class="ln"><div>{L.prob_frac(h, n)}</div></div>')
    else: b += '<div class="nz">← これ以上、同じ数でわれない。このまま答え</div>'
    bar = fracfig(h, n, what)
    return koma('分数にする', bar, b, wide=False)
def _dice(val, hit, cap, names, text, extra=''):
    d0, _ = L.dice(val, hit, '', s=27, names=names, show=0); d1, _ = L.dice(val, hit, '', s=27, names=names, show=1, ex=(2, 3)); d2, c = L.dice(val, hit, '', s=27, names=names)
    v = str(val(2, 3)).replace('-', '−')
    F = [koma('6×6の表をかく', d0, f'<div class="ln"><div>たて＝{names[0]}の目、横＝{names[1]}の目。<br>マスは 6×6＝<b class="r">36個</b><br>（＝目の出方は全部で36通り）</div></div>', wide=False),
         koma('マスに数を書く', d1, f'<div class="ln"><div>{T(re.split("。", cap)[0])}</div></div><div class="ln"><div>たとえば黄色のマス：<br>{names[0]}が2、{names[1]}が3 のマスには <b>{v}</b> と書く</div></div>', wide=False),
         koma('あてはまるマスに赤〇 → 数える', d2, f'<div class="ln"><div>{"「" + T(text.rstrip("。")) + "」に合うマスに赤〇。" if text and len(text) < 34 and "\n" not in text else "条件に合うマスに赤〇をつける。"}</div></div><div class="ln"><div>赤〇は <b class="r">{c}個</b></div></div>' + (f'<div class="nz">{T(extra)}</div>' if extra else '') + (f'<div class="nz">{T(cap)}</div>' if '。' in cap else ''), wide=False)]
    return F, c
def dq(no, text, val, hit, exp, cap, unit, extra):
    F, c = _dice(val, hit, cap, ('A', 'B'), text, extra); assert c == exp
    return q(no, text, f'{c}{unit}', F, ask='あてはまる目の出方が何通りかを数える')
def dp(no, text, val, hit, exp, cap, names):
    F, c = _dice(val, hit, cap, names, text); assert c == exp
    return q(no, text, pans(c, 36), F + [frac_koma(c, 36)], ask='起こりやすさ（確率）を分数で答える')
def pans(h, n): g = math.gcd(h, n); return fr(h // g, n // g)

# ---------------- 樹形図
def depth(t): return 1 + max((depth(n[1]) for n in t if n[1]), default=0)
def prune(t, d): return [(n[0], prune(n[1], d - 1) if d > 1 else [], n[2] if not n[1] else None, False) for n in t]
def nohit(t): return [(n[0], nohit(n[1]), n[2], False) for n in t]
def tree_frames(t, heads, lh, cw, memo='', count=True):
    h, n = L.cnt(t); D = depth(t); F = []; kw = dict(heads=heads, lh=lh, cw=cw)
    if n <= 16:
        F.append(koma('1つ目を、たてに全部書く', L.tree(prune(t, 1), **{**kw, 'heads': heads[:1] if heads else None}), f'<div class="ln"><div>1つ目は {len(t)}通り。</div></div>', wide=False))
        if D >= 3: F.append(koma('2つ目の枝をのばす', L.tree(prune(t, 2), **{**kw, 'heads': heads[:2] if heads else None}), '<div class="ln"><div>1つ目のそれぞれから、2つ目を枝でつなぐ。</div></div>'))
    F.append(koma('最後まで枝をのばして、右はしを数える', L.tree(nohit(t), **kw), f'<div class="ln"><div>右はしの数＝全部の場合の数 → <b class="r">{n}通り</b></div></div>' + (f'<div class="nz">{T(memo)}</div>' if memo and not count else '')))
    if count:
        F.append(koma('あてはまるものに赤〇 → 数える', L.tree(t, **kw), f'<div class="ln"><div>赤〇は <b class="r">{h}通り</b></div></div>' + (f'<div class="nz">{T(memo)}</div>' if memo else '')))
    return F, h, n
def tp(no, text, t, exp, heads, memo, lh, cw):
    F, h, n = tree_frames(t, heads, lh, cw, memo); assert (h, n) == exp
    return q(no, text, pans(h, n), F + [frac_koma(h, n)], ask='起こりやすさ（確率）を分数で答える')
def cq5(no, text, ans, t, exp, memo, cw):
    F, h, n = tree_frames(t, None, 21, cw, memo, count=False); assert n == exp
    return q(no, text, ans, F, ask='選び方が全部で何通りあるかを数える')
def iq(items, no, text, Lst, hit, exp, memo):
    f0, _ = items(Lst, lambda *a: False); f1, h = items(Lst, hit); n = len(Lst); assert (h, n) == exp
    F = [koma('全部かく', f0, f'<div class="ln"><div>ひき方（取り出し方）は全部で <b class="r">{n}通り</b></div></div>', wide=False),
         koma('あてはまるものに赤〇 → 数える', f1, f'<div class="ln"><div>赤〇は <b class="r">{h}通り</b></div></div>' + (f'<div class="nz">{T(memo)}</div>' if memo else ''), wide=False)]
    return q(no, text, pans(h, n), F + [frac_koma(h, n)], ask='起こりやすさ（確率）を分数で答える')

CSS = '''
.page .in{zoom:1.2;width:612px}
.yz{border:2px solid #2E7D32;border-radius:9px;background:#F3FAF3;padding:4px 10px;margin:0 0 7px;font-size:15px;line-height:1.55;display:flex;gap:10px;align-items:center}
.yz>b{flex:0 0 auto;background:#2E7D32;color:#fff;border-radius:6px;padding:2px 9px;font-size:13.5px}
.q.ez{padding:8px 9px 5px}.q.ez>.pb{font-size:14px;line-height:1.55}
.ak{background:#FFF6B3;border-radius:6px;padding:3px 10px;margin:0 0 5px;font-size:15px;font-weight:bold;line-height:1.5}
.ak>b,.hm>b{background:#222;color:#fff;border-radius:4px;padding:1px 8px;margin-right:9px;font-size:12.5px;white-space:nowrap}
.ws{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 6px}
.wc{display:flex;align-items:center;gap:6px;border:1.4px dashed #7B2D8E;border-radius:7px;padding:2px 8px;font-size:12.5px;line-height:1.4;flex:1 1 46%;background:#FBF6FD}.wc b{color:#7B2D8E;font-size:14px}.wc svg{flex:0 0 auto;zoom:.66}.q.ez .again{zoom:.86}.kb{min-height:0}
.km{border:1.7px solid var(--k);border-radius:9px;margin:0 0 7px;overflow:hidden;break-inside:avoid;background:#fff}
.kh{display:flex;align-items:center;gap:9px;background:var(--kb);padding:3px 9px;font-size:15.5px;color:#111;line-height:1.35}
.kn{font-style:normal;flex:0 0 auto;width:28px;height:28px;border-radius:50%;background:var(--k);color:#fff;font-weight:bold;font-size:17px;display:flex;align-items:center;justify-content:center}
.kb{display:flex;align-items:center;gap:12px;padding:6px 10px}
.kf{flex:0 0 auto;max-width:50%;text-align:center;min-width:0}.kt{flex:1 1 0;min-width:0;font-size:15px;line-height:1.6}
.km.wd .kb{flex-direction:column;align-items:stretch;gap:5px}.km.wd .kf{max-width:100%}
.kf svg.fig{zoom:1.25}.kf .pair svg.fig{zoom:1.1}.kf svg.tr,.kf .dc svg{zoom:1.12}
.ln{display:flex;gap:7px;margin:2px 0;align-items:flex-start}.ln>div{flex:1 1 0;min-width:0}
i.c{font-style:normal;flex:0 0 auto;color:#fff;background:#1F4E79;border-radius:50%;width:20px;height:20px;font-size:12.5px;font-weight:bold;display:inline-flex;align-items:center;justify-content:center;margin:3px 2px 0 0;vertical-align:top;line-height:1}
.nz{color:#2E7D32;font-size:13.6px;line-height:1.5}
.cm{border:1.4px solid #C07000;background:#FFF8EC;border-radius:6px;padding:2px 8px;margin:3px 0;font-size:14px;line-height:1.75}.cm>b:first-child{color:#C07000;margin-right:9px;font-size:13px}
.cm .op{position:relative;margin:0 3px}.cm .op i.c{position:relative;top:-9px;width:15px;height:15px;font-size:10px;margin:0 0 0 -1px;background:#C07000}.cm i.c{background:#C07000;margin-top:0;vertical-align:middle}
.hm{border:1.7px solid #2E7D32;background:#EBF5EB;border-radius:7px;padding:3px 10px;font-size:14.8px;margin:4px 0 3px;line-height:1.5}.hm>b{background:#2E7D32}
.q.ez .an{font-size:19px;border:2.2px solid #C00000;border-radius:8px;padding:4px 10px;margin:6px 0 4px;background:#fff}
.gl{color:#7B2D8E;font-size:17px}
.eq1{font-size:18px;font-weight:bold;display:flex;align-items:center;gap:8px;margin:2px 0}
.rs{background:#EEF4FB;border-left:4px solid #1769AA;padding:2px 8px;font-size:13.8px;margin:3px 0;line-height:1.5}.rs>b{color:#1769AA;margin-right:8px}
.prb{border:1.2px dashed #888;border-radius:6px;padding:2px 8px;font-size:13.6px;margin:0 0 3px;line-height:1.5}.prb>b{color:#555;font-size:12.5px}.pr small{color:#1769AA}
.kf .cc{min-width:330px}.kf .nz{margin-top:2px}
.bal{display:grid;grid-template-columns:1fr 1fr;gap:0 22px;position:relative;padding:0 8px 21px;font-size:14.5px;line-height:1.5;align-items:end}
.bal>div{border:1.6px solid #1F4E79;border-radius:6px;background:#EEF5FC;padding:2px 9px;text-align:center;min-width:56px;font-weight:bold;white-space:nowrap}
.bal:before{content:"";position:absolute;left:2px;right:2px;bottom:14px;height:4px;background:#555;border-radius:2px}
.bal:after{content:"";position:absolute;left:calc(50% - 10px);bottom:0;border:10px solid transparent;border-bottom:14px solid #555;border-top:0}
.bals{display:inline-block}.balop{text-align:center;color:#C07000;font-weight:bold;font-size:12.5px;margin:1px 0 3px}
.cc{display:flex;gap:6px;margin:4px 0}.cc>div{flex:1;border:1.5px solid #bbb;border-radius:7px;text-align:center;font-size:12.5px;padding:3px;color:#888;line-height:1.35}.cc>div.on{border:2.6px solid #C00000;background:#FFF6B3;color:#111;font-weight:bold}.cc small{display:block;font-weight:normal}
.q.ez .ms{font-size:14px}.q.ez .pf{font-size:14.5px}
.end{display:none}
.q.ez>.pb .mk .no{margin-right:114px}
.kg{display:flex;gap:9px;align-items:center;border-left:5px solid #2E7D32;background:#F3FAF3;padding:2px 9px;margin:0 0 5px;font-size:13.8px;line-height:1.5}.kg>b{flex:0 0 auto;color:#2E7D32}
'''
