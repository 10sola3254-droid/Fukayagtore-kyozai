"""藤沢中1年 冬休み課題 英語（単語48・英文18）。原稿は x3e_data.py。発音カタカナは ekana.py（1語ずつ上に付ける）"""
from xm import *
from x3e_units import UN
import x3e_data as D_, ekana, html as _h
def rb(s, z=17, red=False):
    """英語の1語ずつの上にカタカナ"""
    o = ''
    for m in re.finditer(ekana.WORD + r"|[^A-Za-z]+", s):
        w = m[0]; o += f'<ruby>{_h.escape(w, False)}<rt>{ekana.kana(w)}</rt></ruby>' if re.match('[A-Za-z]', w) else _h.escape(w, False)
    return f'<span class="eg" style="font-size:{z}px;{"color:#C00000;font-weight:bold" if red else ""}">{o}</span>'
def sl(en, ja, z=16):
    """語順の箱：上に英語（カタカナ）、下に日本語"""
    E_ = en.split(' / '); J_ = ja.split(' / '); assert len(E_) == len(J_), (en, ja); C = ('#FFF6B3', '#DCEBFA', '#E4F3E5', '#F6E6F7')
    return '<div class="bx" style="display:flex;flex-wrap:wrap;gap:5px;justify-content:center">' + ''.join(f'<div style="background:{C[i % 4]};border:1.2px solid #9FB3C6;border-radius:6px;padding:3px 8px 4px;text-align:center">{rb(a, z)}<div style="font-size:12px;line-height:1.4;color:#444;border-top:1px dashed #9FB3C6;margin-top:2px">{T(b)}</div></div>' for i, (a, b) in enumerate(zip(E_, J_))) + '</div>'
def full(en): return ' '.join(x.strip() for x in en.replace(' // ', ' ').split(' / '))
def blank(en):
    """空らん（はじめの字だけ）"""
    return '<div style="text-align:center;font-size:19px;letter-spacing:2px;line-height:1.8">' + ' '.join((w[0] + '＿' * max(1, (len(w) - 1) // 2)) if re.match('[A-Za-z]', w) else w for w in re.findall(r"[A-Za-z']+|[^\sA-Za-z]+", en)) + '</div>'
def words(a, b):
    o = [head('日本語に合う英語を書きなさい。', '単語・熟語を英語で書く', '声に出す → 見ながら書く → [[見ないで書く]]。', '声に出しながら、見ないで3回書く。', 2, 26)]
    for l in D_.W.split('\n'):
        n, en, ja, nt, ex, ej = l.split('|')
        if not a <= int(n) <= b: continue
        big = f'<div style="text-align:center;line-height:2.1">{rb(en, 23, True)}</div>'
        k = [('声に出して読む', f'意味：[[{ja}]]', big), ('ここに注意', nt, blank(en)), ('文の中で使う', '', sl(ex, ej))] if MODE['ez'] else [('読み方・注意', nt, big), ('文の中で使う', '', sl(ex, ej, 15))]
        o.append(qq(f'({n})', ja, en, *k, cols=2))
    return o
def sents(a, b):
    o = [head('日本語に合う英文を書きなさい。', '英語の語順で、文を作る', '英語は、[[箱の順番]]で言う。\n日本語と順番がちがうので、箱ごとに覚える。', '箱の順番を、声に出して3回言う。', 1, 40)]
    for l in D_.S.split('\n'):
        n, ja, en, sj, ty, pt, ms = l.split('|')
        if not a <= int(n) <= b: continue
        EE = en.split(' // '); JJ = sj.split(' // '); assert len(EE) == len(JJ)
        bx = '<div style="display:grid;gap:7px">' + ''.join(sl(x, y) for x, y in zip(EE, JJ)) + '</div>'
        o.append(qq(f'({n})', ja, '\n'.join(full(x) for x in EE), ('文の形をつかむ', f'{ty}\n<<{pt}>>', V.chip(re.sub(r'\[\[|\]\]', '', ty).split('／')[0].split('＝')[0].split('は ')[-1] if len(ty) < 40 else '語順')) if 0 else ('文の形をつかむ', f'{ty}\n<<{pt}>>', '<div style="text-align:center;line-height:2.3">' + '<br>'.join(rb(full(x), 16) for x in EE) + '</div>'), ('箱の順番にならべる', '', bx), ms=ms, cols=1))
    return o
@bk
def e1(): return words(1, 13)
@bk
def e2(): return words(14, 26)
@bk
def e3(): return words(27, 39)
@bk
def e4(): return words(40, 48)
@bk
def e5(): return sents(1, 9)
@bk
def e6(): return sents(10, 18)
_w = ('単語は「音」といっしょに覚える。\nカタカナを見て、声に出しながら書こう。', '単語・熟語を英語で書く', '声に出す → 書く → 見ないで書く。'); _s = ('英語は、言う順番がきまっている。\n箱の順番どおりに言えば、文ができる。', '日本語を英文にする', '箱の順番で言う。')
SN = {'1': _w, '2': _w, '3': _w, '4': _w, '5': _s, '6': _s}
