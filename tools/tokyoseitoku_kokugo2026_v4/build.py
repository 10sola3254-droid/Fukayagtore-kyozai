# -*- coding: utf-8 -*-
"""東京成徳 2026 国語 くわしい解説（1問＝1ページのカード）"""
import re, sys, os, html, io
HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(HERE, '..', 'tokyoseitoku_kokugo_v3')
sys.path.insert(0, V3)
import render as R
from render import inl, table, masu, flow, vs, stroke_svg
from weasyprint import HTML
import pymupdf
from PIL import Image
from spec import Q
from shots import piece, marked, join, QTAG

IMG = os.path.join(HERE, 'img')
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
CONTENT = os.path.join(V3, 'content', '2026.txt')
NAVY, RED = R.NAVY, R.RED
TITLE = '東京成徳大深谷 2026年度　国語 くわしい解説'

CSS = R.CSS.replace('RUNHEAD', '中3 国語 ¦ ' + TITLE).replace('margin: 15mm 16mm 15mm 16mm', 'margin: 12mm 13mm 13mm 13mm').replace('content: counter(page);', 'content: "";') + f"""
html {{ font-size: FSpt; line-height: 1.5; }}
@page land {{ size: A4 landscape; margin: 10mm 12mm 11mm 12mm; }}
.land {{ page: land; }}
.chead {{ display:flex; align-items:center; background:{NAVY}; color:#fff; padding: 1.2mm 3mm; border-radius: 1.5mm 1.5mm 0 0; }}
.chead .no {{ font-size: 14pt; font-weight:bold; margin-right: 3mm; white-space:nowrap; }}
.chead .th {{ font-size: 12.5pt; font-weight:bold; }}
.chead .tg {{ margin-left:auto; font-size: 9pt; border: 0.7pt solid #fff; border-radius: 1mm; padding: 0 2mm; white-space:nowrap; }}
.cprob {{ background:#F2F2F2; padding: 1.6mm 3.5mm; border-radius: 0 0 1.5mm 1.5mm; font-size: 0.92em; line-height: 1.45; }}
.cprob p {{ margin: 0.3mm 0; }}
.cprob .opt {{ margin: 0.3mm 0 0.3mm 1em; }}
.ask {{ border-left: 2mm solid {RED}; background:#FDF2F2; padding: 1.2mm 3mm; margin: 2mm 0 1.5mm; font-weight:bold; }}
.ask .l {{ color:{RED}; font-size: 0.85em; margin-right: 2mm; }}
.mid {{ display:flex; gap: 4mm; align-items:flex-start; }}
.mid .left {{ flex: 1; min-width: 0; }}
.mid .right {{ flex: none; text-align:center; }}
.mid .right img {{ display:block; border: 0.8pt solid #999; }}
.mid .right .cap {{ font-size: 8pt; color:#555; margin-top: 0.8mm; line-height:1.3; }}
.step {{ margin: 1.6mm 0 0; }}
.step-h {{ font-size: 1.08em; }}
.num {{ width: 5.5mm; height: 5.5mm; line-height: 5.5mm; font-size: 9.5pt; }}
.step-b {{ margin: 0.5mm 0 0 7mm; }}
.chip {{ display:inline-block; background:{RED}; color:#fff; font-size: 0.8em; font-weight:bold; padding: 0 1.6mm; border-radius: 1mm; margin-right: 1.5mm; }}
.ref {{ margin: 0.6mm 0; }}
table.t {{ font-size: 0.92em; margin: 1mm 0; }}
table.t td, table.t th {{ padding: 0.5mm 1.6mm; }}
.ans {{ margin: 2mm 0 0; padding: 0.8mm 3.5mm; }}
.ans-h {{ font-size: 14.5pt; }}
.bottom {{ display:flex; gap: 3mm; margin-top: 2mm; align-items: stretch; }}
.bottom > div {{ flex: 1; margin: 0; }}
.rule, .miss, .memo {{ font-size: 0.92em; padding: 1.2mm 3mm; }}
.rule-h, .miss-h, .memo-h {{ font-size: 1em; }}
.miss {{ border: 1pt solid {RED}; border-left: 2.5mm solid {RED}; border-radius: 1mm; }}
.memo {{ border: 1pt solid #888; border-left: 2.5mm solid #888; border-radius: 1mm; }}
.memo-h {{ font-weight:bold; color:#333; }}
.vs {{ margin: 1.2mm 0; }}
.flow {{ margin: 1mm 0; line-height: 1.9; }}
.fb {{ max-width: 60mm; }}
.masu .m {{ width: 7.4mm; }} .masu .m .c {{ width: 7.2mm; height: 7.2mm; line-height: 7.2mm; font-size: 12pt; }}
.quote {{ padding: 0.8mm 3mm; margin: 1mm 0; font-size: 0.95em; }}
.lgd span {{ display:inline-block; color:#fff; font-weight:bold; font-size: 9pt; padding: 0 2mm; border-radius: 1mm; margin-right: 1.5mm; }}
.lhead {{ font-size: 15pt; font-weight:bold; color:{NAVY}; border-bottom: 1.2pt solid {NAVY}; margin-bottom: 1.5mm; }}
.lsub {{ font-size: 10pt; margin-bottom: 1.5mm; }}
.limg {{ text-align:center; }}
.limg img {{ border: 0.6pt solid #aaa; }}
.kt td {{ font-size: 10.5pt; padding: 0.7mm 2mm; line-height:1.4; }}
"""


def parse_v3():
    qs = {}; cur = None; sec = None
    for ln in open(CONTENT, encoding='utf-8').read().split('\n'):
        if ln.startswith('@q'):
            spec = ln.split(' ', 1)[1]
            no, theme, tag = [x.strip() for x in spec.split('|')]
            cur = qs[no] = dict(theme=theme, tag=tag, lines=[])
        elif ln.startswith('== '):
            cur = None
        elif cur is not None and ln.strip():
            cur['lines'].append(ln)
    return qs


def tag_of(l):
    m = re.match(r'^(問|選|空|>>|Q|T|VS|FLOW|MASU|STROKE|REP|正解|型|誤|覚|N|確|LAB|P|KO)(\s|$)', l)
    return (m.group(1), l[m.end():].strip()) if m else ('', l)


def body_html(q, sp, kobun):
    prob = []; left = []; bottom = []; ans = None
    step_open = False; stepn = 0; skip = False; trows = []; refn = 0; kanji_test = []
    def flush_t():
        if trows: left.append(table(trows)); trows.clear()
    def close_step():
        nonlocal step_open
        flush_t()
        if step_open: left.append('</div></div>'); step_open = False
    for l in q['lines']:
        t, rest = tag_of(l)
        if t != 'T': flush_t()
        if t == '問': prob.append(f'<p>{inl(rest)}</p>')
        elif t == '選': prob.append(f'<p class="opt">{inl(rest)}</p>')
        elif t == '空': prob.append(f'<div class="fill">{inl(rest)}</div>')
        elif t == '>>':
            close_step()
            skip = rest.startswith('何を聞かれている')
            if skip: continue
            stepn += 1
            left.append(f'<div class="step"><div class="step-h"><span class="num">{stepn}</span>{inl(rest)}</div><div class="step-b">'); step_open = True
        elif skip: continue
        elif t == 'Q':
            src, _, qt = rest.partition('::')
            if sp.get('pieces') and not kobun:
                refn += 1
                left.append(f'<div class="ref"><span class="chip">根拠{"①②③④"[refn-1]}</span>{inl(src.strip())}{"段落" if src.strip().startswith("(") else ""}（右の図の黄色）</div>')
            else:
                if sp.get('pieces'):
                    refn += 1
                    left.append(f'<div class="quote"><span class="chip">根拠{"①②③④"[refn-1]}</span>{inl(qt.strip())}</div>')
                else:
                    left.append(f'<div class="quote"><div class="src">{inl(src.strip())}</div>{inl(qt.strip())}</div>')
        elif t == 'T': trows.append(rest)
        elif t == 'VS': left.append(vs(rest))
        elif t == 'FLOW': left.append(flow(rest))
        elif t == 'MASU': left.append(masu(rest))
        elif t == 'REP':
            h, _, x = rest.partition('::'); left.append(f'<div class="rep"><div class="h">{inl(h.strip())}</div>{inl(x.strip())}</div>')
        elif t == 'STROKE':
            ch, n = rest.split(); n = int(n)
            _, total = stroke_svg(ch, 1, n)
            fr = []
            for k in range(1, n + 1):
                svg, _ = stroke_svg(ch, k, n, size=17)
                fr.append(f'<div class="f{" big" if k == n else ""}">{svg}<div>{k}画目</div></div>')
            svg, _ = stroke_svg(ch, total, n, size=17)
            fr.append(f'<div class="f">{svg}<div>完成（{total}画）</div></div>')
            left.append('<div class="stroke">' + ''.join(fr) + '</div>')
        elif t == '正解': close_step(); ans = rest
        elif t == '型':
            parts = [x.strip() for x in rest.split(';;')]
            bottom.append(f'<div class="rule"><div class="rule-h">次の問題でも使える解き方</div>' + ''.join(f'<div>{inl(x)}</div>' for x in parts) + '</div>')
        elif t == '誤': bottom.insert(0, f'<div class="miss"><div class="miss-h">間違えやすい！</div>{inl(rest)}</div>')
        elif t == '覚': bottom.insert(0, f'<div class="memo"><div class="memo-h">覚えよう</div>{inl(rest)}</div>')
        elif t == 'N': left.append(f'<div class="note">{inl(rest)}</div>')
        elif t == 'LAB' and 'もう一度テスト' in rest: continue
        elif t == 'LAB': close_step(); left.append(f'<div class="step-h" style="margin-top:2mm">{inl(rest)}</div>')
        elif t == '確':
            if q['tag'] == '漢字':
                qq, _, a = rest.partition('||'); kanji_test.append((qq, a))
            continue
        else:
            left.append(f'<p style="margin:0.6mm 0">{inl(rest)}</p>')
    close_step()
    if ans: left.append(f'<div class="ans"><div class="ans-h"><span class="mark">正解</span>{inl(ans)}</div></div>')
    if kanji_test:
        o = ['<div class="miss" style="border-color:#666;border-left-color:#666;margin-top:2mm"><div class="miss-h" style="color:#333">もう一度テスト</div>']
        for qq, a in kanji_test:
            o.append(f'<div>{inl(qq.replace(";;", " "))}<span style="font-size:8.5pt;color:#777">　答え：{inl(a.strip())}</span></div>')
        o.append('</div>'); bottom.insert(0, ''.join(o))
    return prob, left, bottom


def card(no, q, sp, shot_h, fs):
    kobun = no.startswith('大問二')
    prob, left, bottom = body_html(q, sp, kobun)
    right = ''
    fn = None
    if sp.get('pieces'): fn = f"{IMG}/{no.replace(' ', '_')}.png"; cap = '問題用紙の本文（そのままの形）。黄色＝根拠、赤い枠＝傍線部'
    elif sp.get('img'): fn = f"{IMG}/{sp['img']}.png"; cap = '問題用紙'
    if fn:
        im0 = Image.open(fn).convert('RGB'); w, h = im0.size
        jf = fn[:-4] + '.jpg'; im0.save(jf, quality=80); fn = jf
        hh = shot_h; ww = w / h * hh
        if sp.get('img') == 'hai': hh = 30; ww = w / h * hh
        if ww > 92: ww = 92; hh = h / w * ww
        right = f'<div class="right" style="width:{ww:.1f}mm"><img src="file://{fn}" style="width:{ww:.1f}mm;height:{hh:.1f}mm"><div class="cap">{cap}</div></div>'
    head = f'<div class="chead"><span class="no">{html.escape(no)}</span><span class="th">{inl(q["theme"])}</span><span class="tg">{html.escape(q["tag"])}</span></div>'
    o = [f'<div class="cardp">{head}<div class="cprob">{"".join(prob)}</div>',
         f'<div class="ask"><span class="l">聞かれていること</span>{sp["ask"]}</div>',
         f'<div class="mid"><div class="left">{"".join(left)}</div>{right}</div>',
         f'<div class="bottom">{"".join(bottom)}</div></div>' if bottom else '</div>']
    return ''.join(o)


def doc(body, fs=11):
    css = CSS.replace('FSpt', f'{fs}pt')
    return f'<html lang="ja"><head><meta charset="utf-8"><style>{css}</style></head><body>{body}</body></html>'


def pdf(body, fs=11):
    return HTML(string=doc(body, fs), base_url='/').write_pdf()


def fit_card(no, q, sp):
    for fs in (11.5, 11, 10.5, 10):
        for sh in (150, 135, 120, 105, 92):
            b = pdf(card(no, q, sp, sh, fs), fs)
            n = pymupdf.open(stream=b, filetype='pdf').page_count
            if n == 1:
                return b, fs, sh
            if not (sp.get('pieces') or sp.get('img')): break
    raise SystemExit(f'does not fit: {no}')


# ---------- 本文一覧 ----------
LIST = {  # 大問 -> [(page, xrange)]
    '大問一': [(13, None), (14, None), (15, (1130, 3018))],
    '大問二': [(18, (1440, 3000))],
    '大問三': [(19, (720, 1960))],
}


def list_pages():
    out = []
    for dai, pages in LIST.items():
        qs = [(k, v) for k, v in Q.items() if k.startswith(dai)]
        legend = ''.join(f'<span style="background:rgb{QTAG[v["qn"]]}">{k.split()[1]}</span>' for k, v in qs if v['pieces'])
        for i, (p, xr) in enumerate(pages):
            marks = []
            for k, v in qs:
                for pc in v['pieces']:
                    for m in pc:
                        if m['p'] != p: continue
                        mm = dict(m); mm['q'] = v['qn']
                        mm['tag'] = (k.split()[1] if m.get('tag') in ('根拠①', '文末') else None) if m['k'] == 'ev' else None
                        marks.append(mm)
            im, _ = marked(p, marks, mode='list')
            if xr: im = im.crop((xr[0], 0, xr[1], im.height))
            fn = f'{IMG}/list_{p}.jpg'; im.convert('RGB').resize((im.width*3//4, im.height*3//4)).save(fn, quality=78)
            w, h = im.size; hh = 152; ww = w / h * hh
            if ww > 270: ww = 270; hh = h / w * ww
            sub = f'{dai} 本文（問題用紙 {p+1}ページ{"・続き" if i else ""}）'
            out.append(f'<div class="land" style="break-before:page"><div class="lhead">{sub}</div>'
                       f'<div class="lsub">色のマーカー＝その問題の答えの根拠。札は問題の番号。赤い枠＝傍線部。<b>まず自分で解いてから</b>答えの場所を確かめよう。　<span class="lgd">{legend}</span></div>'
                       f'<div class="limg"><img src="file://{fn}" style="width:{ww:.1f}mm;height:{hh:.1f}mm"></div></div>')
        if dai == '大問二':
            rows = []
            for ln in open(os.path.join(V3, 'content', 'passages', '2026-2.txt'), encoding='utf-8'):
                if ln.startswith('KO '):
                    a, b = ln[3:].split('//')
                    rows.append(f'<tr><td class="ko">{inl(a.strip())}</td><td class="ya">{inl(b.strip())}</td></tr>')
            out.append('<div style="break-before:page"><div class="lhead">大問二　古文を1文ずつ（左＝古文、右＝現代語訳）</div>'
                       '<div class="lsub">まず右の現代語訳を読んで、だれが何をしたかをつかもう。</div>'
                       '<table class="kobun kt"><tr><th>古文</th><th>現代語訳</th></tr>' + ''.join(rows) + '</table>'
                       '<div class="step-h" style="margin-top:3mm">話の流れ</div>' + flow('狐：肉がほしい → 烏をほめて「歌を聞きたい」 → 烏が歌おうと口を開ける → *肉が落ちて狐が取る') +
                       '<div class="gloss">覚えたい古文の言葉：まほし＝～したい　侍れ（はべれ）＝～でございます　真（まこと）＝本当のこと　べからず＝～してはいけない　べし＝～するのがよい　慢気（まんき）＝おごり高ぶる心</div></div>')
    return out


COVER = f'''<h1>{TITLE}</h1><div class="cover-sub">中学3年　高校入試 過去問の解き直し（1問＝1ページ）</div>
<div class="step-h">この解説の使い方</div>
<ul class="howto">
<li>まず、何も見ないで問題を解く。答え合わせはそのあと。</li>
<li>大問の最初の「本文」のページで、問題ごとの色のマーカーを見る。<b>答えの根拠は本文のこの場所</b>。</li>
<li>1問＝1ページ。上から「問題 → 聞かれていること → 本文の根拠（右の図）→ 解き方 → 正解」の順に読む。</li>
<li>右の図は問題用紙そのもの。<b>黄色</b>＝答えの根拠、<b>赤い枠</b>＝傍線部、<b>根拠①</b>の札は左の説明と同じ番号。</li>
<li>いちばん下の「次の問題でも使える解き方」は、ほかの文章でも使えるルール。ノートに写そう。</li>
</ul>
<div class="step-h">大問の一覧</div>
{table(['!大問 | 内容 | 解くときのポイント', '一 | 論説文（コミュニケーションと「情動」） | 設問の言葉と同じ言葉を本文で探す', '二 | 古文（伊曽保物語） | 現代語訳でだれが何をしたかをつかむ', '三 | 文法・語句・筆順 | 手順どおりに見分ける', '四 | 漢字の読み書き | 意味と例文でいっしょに覚える'])}
<div class="note">配点は学校が公表していないため、のせていません。本文の（1）（2）…は段落の番号です。筆順の図は KanjiVG（Ulrich Apel, CC BY-SA 3.0）のデータをもとに作成しました。</div>'''


def main(outname):
    qs = parse_v3()
    parts = [pdf(COVER, 12)]
    lp = list_pages()
    order = list(Q.keys())
    li = {'大問一': lp[0:3], '大問二': lp[3:5], '大問三': lp[5:6]}
    done = set(); log = []
    for no in order:
        dai = no.split()[0]
        if dai in li and dai not in done:
            for x in li[dai]: parts.append(pdf(x, 11))
            done.add(dai)
        b, fs, sh = fit_card(no, qs[no], Q[no]); parts.append(b); log.append((no, fs, sh))
    out = pymupdf.open()
    for b in parts:
        out.insert_pdf(pymupdf.open(stream=b, filetype='pdf'))
    for i, pg in enumerate(out, 1):
        r = pg.rect
        pg.insert_text((r.width - 40, r.height - 18), str(i), fontsize=10, fontname='helv', color=(0.2, 0.2, 0.2))
    out.save(f'{OUT}/{outname}', garbage=4, deflate=True)
    for l in log: print(*l)
    print('pages', out.page_count)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'test.pdf')
