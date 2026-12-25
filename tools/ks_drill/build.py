# -*- coding: utf-8 -*-
"""理科・社会 タブレット演習（public/drill/rika.html・shakai.html）のデータを作る。
  python3 build.py            # 12セットすべて（r2021〜r2026・s2021〜s2026）
  python3 build.py r2026 s2021
  python3 build.py --qa r2021 # 確認用の一覧ページ /tmp/ksqa/r2021.html も作る
中身：
  過去問（qs）   … くわしい解説の原稿（ext.py）から自動で作り、ov.py で手直し（書く問題を4択にする・図を足す など）
  チェッカー（words）… words.py（その年の過去問に必要な語句・公式・資料の見方）
"""
import os, sys, re, json, html as H, io
import pymupdf
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ext
REPO = os.path.dirname(os.path.dirname(HERE))
DRILL = os.path.join(REPO, 'public', 'drill')
KAKO = os.environ.get('KAKO_SRC', '/home/claude/kako/src')      # 2021〜2023 の問題PDF（講師アプリ kako/年度/…_mondai.pdf。図を足すときだけ使う）
os.environ.setdefault('K21', KAKO); os.environ.setdefault('SRC21', KAKO + '/s2021.pdf'); os.environ.setdefault('SRC22', KAKO + '/s2022.pdf')
LET = 'アイウエオカ'

DAI = {
 's': [(1, '世界地理', '🌍'), (2, '日本地理', '🗾'), (3, '歴史（古代〜近世）', '🏯'), (4, '歴史（近代〜現代）', '🚂'), (5, '公民', '⚖️'), (6, '地理・歴史・公民の融合', '🧭')],
 'r2026': [(1, '小問集合', '🔬'), (2, '気圧と大気の動き', '🌤️'), (3, '植物の吸水と蒸散', '🌱'), (4, '酸・アルカリと中和', '🧪'), (5, '音の性質', '🎵')],
 'r2025': [(1, '小問集合', '🔬'), (2, '地震とプレート', '🌋'), (3, '微生物のはたらき', '🦠'), (4, '密度', '⚖️'), (5, '電流と磁界', '🧲')],
 'r2024': [(1, '小問集合', '🔬'), (2, '月の見え方', '🌙'), (3, '動物の分類', '🐟'), (4, '炭酸水素ナトリウムの分解', '🧪'), (5, '斜面を下る運動', '🛷')],
 'r2023': [(1, '小問集合', '🔬'), (2, '太陽の動きと季節', '☀️'), (3, '遺伝の規則性', '🫛'), (4, '酸化銅の還元', '🧪'), (5, '凸レンズと光', '🔍')],
 'r2022': [(1, '小問集合', '🔬'), (2, '太陽・星・月の動き', '🌙'), (3, '消化・吸収と血液', '🫀'), (4, '気体の性質', '🧪'), (5, 'ばねと力の合成・分解', '🪝')],
 'r2021': [(1, '小問集合', '🔬'), (2, '地震', '🌋'), (3, '骨格・筋肉と進化', '💪'), (4, '電池とイオン', '🔋'), (5, '電流と発熱', '⚡')],
}

# ---------------------------------------------------------------- 画像
class Img:
    def __init__(self, setid):
        self.set = setid; self.dir = os.path.join(DRILL, 'img', setid); os.makedirs(self.dir, exist_ok=True); self.done = {}; self.bytes = 0
        for f in os.listdir(self.dir): os.remove(os.path.join(self.dir, f))      # 前の版の画像は消してから作る
    def put(self, path, name=None):
        path = path.replace('file://', '')
        if path in self.done: return self.done[path]
        im = Image.open(path)
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA'); bg = Image.new('RGB', im.size, '#fff'); bg.paste(im, mask=im.split()[3]); im = bg
        else: im = im.convert('RGB')
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        base = re.sub(r'[^A-Za-z0-9_-]', '_', name or os.path.splitext(os.path.basename(path))[0])
        b1 = io.BytesIO(); im.save(b1, "JPEG", quality=72, optimize=True)
        b2 = io.BytesIO(); im.convert('L').quantize(16).save(b2, 'PNG')
        gray = sum(1 for (r, g, b) in list(im.resize((40, 40)).get_flattened_data()) if abs(r - g) > 14 or abs(g - b) > 14) < 12
        if gray and b2.tell() < b1.tell(): data, e = b2.getvalue(), 'png'
        else: data, e = b1.getvalue(), 'jpg'
        fn = base + '.' + e
        open(os.path.join(self.dir, fn), 'wb').write(data); self.bytes += len(data)
        self.done[path] = f'img/{self.set}/{fn}'
        return self.done[path]
    def crop(self, pdf, page, rect, name, dpi=150, trim=False):
        key = f'{pdf}#{page}#{rect}'
        if key in self.done: return self.done[key]
        d = pymupdf.open(pdf); pix = d[page - 1].get_pixmap(dpi=dpi, clip=pymupdf.Rect(*rect))
        tmp = f'/tmp/ks_{self.set}_{name}.png'; pix.save(tmp)
        if trim:      # まわりの白い所を切りつめる
            g = Image.open(tmp).convert('L'); bb = g.point(lambda v: 255 if v < 215 else 0).getbbox()
            if bb: Image.open(tmp).crop((max(0, bb[0] - 14), max(0, bb[1] - 10), min(g.width, bb[2] + 14), min(g.height, bb[3] + 10))).save(tmp)
        self.done[key] = self.put(tmp, name)
        return self.done[key]

def px(w):
    """原稿の幅（120mm・60% など）→ 画面での最大の幅(px)"""
    m = re.match(r'([\d.]+)\s*(mm|%|px)?', str(w))
    if not m: return 640
    v = float(m.group(1)); u = m.group(2) or 'px'
    return int(max(200, min(760, v * 4.6 if u == 'mm' else v * 7.2 if u == '%' else v)))

def fix(s, im, zoom=False):
    """解説原稿のHTML → アプリ用（画像をコピー、mm 幅を画面用に）"""
    if not s: return ''
    def img(m):
        tag = m.group(0); src = re.search(r'src="(file://[^"]+)"', tag)
        if not src: return tag
        w = re.search(r'width:\s*([\d.]+(?:mm|%|px))', tag)
        rel = im.put(src.group(1))
        if zoom: return f'<button type="button" class="zm"><img src="{rel}" alt="問題の図"></button>'
        return f'<img src="{rel}" alt="" style="width:min(100%,{px(w.group(1)) if w else 640}px)">'
    s = re.sub(r'<img\b[^>]*>', img, s)
    s = re.sub(r'(<image\b[^>]*?href=")(file://[^"]+)(")', lambda m: m.group(1) + im.put(m.group(2)) + m.group(3), s)
    s = re.sub(r'(<svg\b[^>]*?style=")width:\s*([\d.]+(?:mm|%|px))', lambda m: f'{m.group(1)}width:min(100%,{px(m.group(2))}px)', s)
    s = re.sub(r'style="[^"]*"', lambda m: re.sub(r'([\d.]+)mm', lambda k: f'{float(k.group(1)) * 4:.0f}px', m.group(0)), s)
    s = s.replace('font-family="BIZ UDPGothic"', '')
    return s.strip()

def plain_imgs(s):
    return list(dict.fromkeys(re.findall(r'file://[^"\')]+', s or '')))

def zm(rel): return f'<button type="button" class="zm"><img src="{rel}" alt="問題の図"></button>'

# ---------------------------------------------------------------- 選択肢・答え
def parse_choices(s):
    """「…ア ○○　イ ○○　ウ ○○　エ ○○」→（前の文, [選択肢]）。なければ None"""
    cands = [m for m in re.finditer(r'(?:^|(?<=[\s　>]))ア[ 　]+', s)]
    for a in reversed(cands):
        pos = [(a.start(), a.end())]; st = a.end()
        for L in LET[1:]:
            m = re.compile(r'(?<=[\s　>])' + L + r'[ 　]+').search(s, st)
            if not m: break
            pos.append((m.start(), m.end())); st = m.end()
        if len(pos) < 3: continue
        ch = []
        for i, (b, e) in enumerate(pos):
            t = s[e:pos[i + 1][0]] if i + 1 < len(pos) else s[e:]
            t = re.sub(r'(<br\s*/?>|</p>|<p[^>]*>|</div>|\s|　)+$', '', t); t = re.sub(r'^(<br\s*/?>|\s|　)+', '', t)
            ch.append(t)
        tail = ''
        m = re.search(r'<br\s*/?>', ch[-1])
        if m: tail = ch[-1][m.end():]; ch[-1] = ch[-1][:m.start()].strip()
        if all(c and len(ext.txt(c)) < 150 for c in ch):
            pre = re.sub(r'(<br\s*/?>|<p[^>]*>|\s|　)+$', '', s[:a.start()])
            return pre + ('<br>' + tail if tail else ''), ch
    return None

def frac(s):
    """{上/下} → 分数"""
    return re.sub(r'\{([^{}/]+)/([^{}]+)\}', r'<span class="fr"><span>\1</span><span>\2</span></span>', s)

def letters_in(a):
    """答えの文の中の、記号として書かれた ア〜カ"""
    return re.findall(r'(?<![ァ-ヶーぁ-ん一-龠A-Za-z])([ア-カ])(?![ァ-ヶーぁ-ん一-龠])', a)

def nopt(text, default, need):
    m = re.search(r'ア\s*[～〜~－-]\s*([ウ-カ])', text)
    n = LET.index(m.group(1)) + 1 if m else default
    return max(n, need)

def classify(q, o):
    """q: dict(ans, ch(選択肢の文 or None), qtext …) に type・a・ch を入れる"""
    a = q['ans'].strip(); a0 = re.sub(r'[（(].*?[)）]', '', a).strip()
    ls = letters_in(a)
    ch = q.pop('chs', None); q['_used'] = False
    def use(): q['_used'] = bool(ch)
    if 'ch' in o:            # 書く問題を4択に
        ok = o.get('ok') or re.sub(r'^（例）', '', a)
        q.update(type='choice', ch=[frac(H.escape(x)) for x in [ok] + list(o['ch'])], a=0, mix=True, ans=ok); return
    if 'opts' in o:          # A〜D など、記号そのものをえらぶ
        lab = list(o['opts']); q.update(type='choice', ch=[''] * len(lab), lab=lab, a=lab.index(a0)); return
    if o.get('type') == 'self':
        q.update(type='self'); return
    n = o.get('n')
    if re.fullmatch(r'[ア-カ]', a0):
        k = LET.index(a0); n = n or (len(ch) if ch else nopt(q['qtext'], 4, k + 1))
        q.update(type='choice', ch=ch or [''] * n, a=k, lab=list(LET[:n])); use(); return
    if re.fullmatch(r'[ア-カ](\s*[、・,，と]\s*[ア-カ])+', a0):
        ks = [LET.index(x) for x in ls]; n = n or (len(ch) if ch else nopt(q['qtext'], 5, max(ks) + 1))
        q.update(type='multi', ch=ch or [''] * n, a=sorted(ks), lab=list(LET[:n])); use(); return
    if re.fullmatch(r'[ア-カ](\s*(→|⇒|->)\s*[ア-カ])+', a0):
        ks = [LET.index(x) for x in ls]; n = max(ks) + 1
        q.update(type='order', ch=ch or [''] * n, a=ks, lab=list(LET[:n])); use(); return
    if len(ls) == 1 and (ch or o.get('n') or o.get('letter')):   # 記号＋書く部分
        k = LET.index(ls[0]); n = n or (len(ch) if ch else nopt(q['qtext'], 4, k + 1))
        q.update(type='choice', ch=ch or [''] * n, a=k, lab=list(LET[:n]), always=True, ans=ls[0]); q.setdefault('model', q['anshtml']); use(); return
    q.update(type='self')

# ---------------------------------------------------------------- 2021〜2023（qlib）
def steps_html(how, steps):
    o = '<div class="stl">'
    if how: o += f'<div><span class="n k">解き方</span><span>{how}</span></div>'
    for i, s in enumerate(steps): o += f'<div><span class="n">ステップ{i + 1}</span><span>{s}</span></div>'
    return o + '</div>'

def norm_k(subj, year, im, OV):
    out = []
    src = ext.load_k(subj, year)
    for i, r in enumerate(src):
        o = OV.get(i, {})
        q = dict(d=r['d'], no=r['no'], pts=r['pts'], ttl=ext.txt(r['title']))
        q['sub'] = len(ext.txt(r['ans_sub'])) > 12
        ans = ext.txt(r['ans']); q['ans'] = ans; q['anshtml'] = fix(r['ans'], im) + (f'<div class="small">{fix(r["ans_sub"], im)}</div>' if r['ans_sub'] else '')
        if subj == 'r':
            mon = r['mon']; pc = parse_choices(mon)
            if pc: mon, q['chs'] = pc[0], [fix(c, im) for c in pc[1]]
            figs = list(dict.fromkeys(plain_imgs(r['mon'] + r['monfig']) + ([] if o.get('nozu') else plain_imgs(r['zu']))))
            figh = ''.join(zm(im.put(f)) for f in figs)
            strip = lambda t: re.sub(r'<div class="fg">.*?</div>|<img\b[^>]*>', '', t, flags=re.S)
            qh = f'<p>{fix(strip(mon), im)}</p>' + figh
            q['q_alt'] = f'<p>{fix(strip(r["mon"]), im)}</p>' + figh
            kai = steps_html(fix(r['how'], im), [fix(s, im) for s in r['steps']]) + (f'<div class="kbox mi"><b>間違えやすい！</b>{fix(r["miss"], im)}</div>' if r['miss'] else '')
            zb = f'<div class="kbox zu"><b>図で見る</b>{fix(r["zu"], im)}</div>' if r['zu'] else ''
            q['zubox'] = zb
            more = zb + (f'<div class="kbox go"><b>関連する語句</b>{fix(r["goku"], im)}</div>' if r['goku'] else '')
            q['qtext'] = ext.txt(r['mon'])
        else:
            figs = plain_imgs(r['mon'])
            pgs = [int(m.group(1)) for m in (re.search(r'(?:^|_)p(\d+)_', os.path.basename(f)) for f in figs) if m]
            q['pg'] = sorted({(g if (year != 2023 or g <= 13) else g - 1) + 1 for g in pgs})
            qh = f'<p class="lead">問題用紙の <b>{r["no"]}</b> に答えよう。</p><p><b>きかれていること</b>　{fix(r["kik"], im)}</p>' + ''.join(zm(im.put(f)) for f in figs)
            kai = f'<div class="kbox ki"><b>聞かれていること</b>{fix(r["kik"], im)}</div>' + fix(r['mon'], im) + steps_html(fix(r['how'], im), [fix(s, im) for s in r['steps']])
            more = (f'<div class="kbox go"><b>関連する語句</b>{fix(r["goku"], im)}</div>' if r['goku'] else '') + (f'<div class="kbox mi"><b>間違えやすい！</b>{fix(r["miss"], im)}</div>' if r['miss'] else '')
            q['qtext'] = ext.txt(r['kik'])
        q.update(q=qh, kai=kai, more=more, goku=ext.txt(r['goku']))
        out.append(q)
    return out

# ---------------------------------------------------------------- 理科 2024〜2026
def norm_r(year, im, OV):
    out = []
    for i, r in enumerate(ext.load_r(year)):
        b = r['body']
        m = re.search(r'<div class="ans"><span class="lab">(.*?)</span>(.*?)</div>', b, re.S)
        anshtml = m.group(2).strip() if m else ''
        if m: b = b[:m.start()] + b[m.end():]
        kks = re.findall(r'<div class="kk">.*?</div></div>', b, re.S); b = re.sub(r'<div class="kk">.*?</div></div>', '', b, flags=re.S)
        parts = re.split(r'<h3>(.*?)</h3>', b)
        pre = parts[0]; secs = list(zip(parts[1::2], parts[2::2]))
        qsec = ''.join(c for t, c in secs if t == '問題の要点')
        mem = ''.join(c for t, c in secs if t == '覚えておくこと')
        kai = ''.join((f'<h3>{t}</h3>' if t != '解き方・考え方' else '') + c for t, c in secs if t not in ('問題の要点', '覚えておくこと'))
        q = dict(d=r['d'], no=r['no'], pts=r['pts'], ttl=ext.txt(r['title']), ans=ext.txt(anshtml), anshtml=fix(anshtml, im))
        q['q_alt'] = fix(pre + qsec, im, zoom=True)
        chp = re.findall(r'<p class="ch">(.*?)</p>', qsec, re.S)
        if chp:
            pc = parse_choices(' ' + '　'.join(chp))
            if pc and not ext.txt(pc[0]):
                q['chs'] = [fix(c, im) for c in pc[1]]; qsec = re.sub(r'<p class="ch">.*?</p>', '', qsec, flags=re.S)
        if 'chs' not in q:
            ps = re.findall(r'<p>(.*?)</p>', qsec, re.S)
            for one in reversed(ps):
                pc = parse_choices(one)
                if pc and ext.txt(pc[0]):
                    q['chs'] = [fix(c, im) for c in pc[1]]; qsec = qsec.replace(f'<p>{one}</p>', f'<p>{pc[0]}</p>'); break
        q['qtext'] = ext.txt(pre + qsec)
        q['q'] = fix(pre + qsec, im, zoom=True)
        q['kai'] = fix(kai, im)
        q['more'] = (f'<div class="kbox go"><b>覚えておくこと</b>{fix(mem, im)}</div>' if mem.strip() else '') + ''.join(fix(k, im) for k in kks)
        q['goku'] = ext.txt(mem)
        out.append(q)
    return out

# ---------------------------------------------------------------- 社会 2024〜2026
def md(s):
    s = H.escape(s)
    s = re.sub(r'==(.+?)==', r'<mark>\1</mark>', s); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = s.replace('[事]', '<span class="tag f">資料の事実</span>').replace('[推]', '<span class="tag r">知識で考える</span>')
    s = s.replace('[○]', '<span class="ok">○</span>').replace('[×]', '<span class="ng">×</span>')
    return s.replace('\n', '<br>')

def body_html(items, pdf, im, key):
    out = []; n = 0
    for j, it in enumerate(items):
        k = it[0]
        if k == 'h': n += 1; out.append(f'<h2><span class="n">{n}</span>{md(it[1])}</h2>')
        elif k == 'H': out.append(f'<h2>{md(it[1])}</h2>')
        elif k == 'p': out.append(f'<p>{md(it[1])}</p>')
        elif k == 'ul': out.append('<ul>' + ''.join(f'<li>{md(x)}</li>' for x in it[1]) + '</ul>')
        elif k == 't':
            rows = it[1]
            out.append('<table class="t">' + ''.join('<tr>' + ''.join(f'<{"th" if a == 0 else "td"}>{md(str(c))}</{"th" if a == 0 else "td"}>' for c in r) + '</tr>' for a, r in enumerate(rows)) + '</table>')
        elif k == 'flow':
            out.append('<div class="flow">' + '<span class="ar">→</span>'.join(f'<span class="b{" e" if a == len(it[1]) - 1 else ""}">{md(b)}</span>' for a, b in enumerate(it[1])) + '</div>')
        elif k == 'fig':
            p, y0, y1, x0, x1 = it[1]; rel = im.crop(pdf, p, (x0, y0, x1, y1), f'{key}_{p}_{int(y0)}_{int(y1)}_{int(x0)}')
            out.append(f'<div class="fig"><img src="{rel}" alt="" style="width:min(100%,{px(str(it[2] if len(it) > 2 else 120) + "mm")}px)">' + (f'<div class="cap">{md(it[3])}</div>' if len(it) > 3 else '') + '</div>')
        elif k == 'miss': out.append(f'<div class="kbox mi"><b>間違えやすい点</b>{md(it[1])}</div>')
        elif k == 'html': out.append(it[1])
    return ''.join(out)

def norm_s(year, im, OV):
    QS, pdf = ext.load_s(year); out = []
    for i, r in enumerate(QS):
        m = re.match(r'大問(\d)\s*(.*)', r['no']); d = int(m.group(1)); no = m.group(2)
        q = dict(d=d, no=no, pts='', ttl=r['title'], ans=r['ans'], anshtml=md(r['ans']))
        body = list(r.get('body', []))
        lead = []
        while body and body[0][0] == 'fig': lead.append(body.pop(0))
        if not lead: lead = [b for b in body if b[0] == 'fig']
        q['pg'] = [it[1][0] for it in r.get('body', []) if it[0] == 'fig']
        figs = ''
        for it in lead:
            p, y0, y1, x0, x1 = it[1]; figs += zm(im.crop(pdf, p, (x0, y0, x1, y1), f'q{i}_{p}_{int(y0)}_{int(y1)}_{int(x0)}'))
            if len(it) > 3: figs += f'<div class="cap">{md(it[3])}</div>'
        chs = None
        if r.get('choices'):
            pc = parse_choices(' ' + '　　'.join(r['choices']))
            if pc and not pc[0].strip(): chs = [md(c) for c in pc[1]]
        qh = f'<p>{md(r["point"])}</p>' + ('' if chs or not r.get('choices') else '<div class="ch">' + '<br>'.join(md(c) for c in r['choices']) + '</div>') + figs
        if chs: q['chs'] = chs; q['q_alt'] = f'<p>{md(r["point"])}</p>' + '<div class="ch">' + '<br>'.join(md(c) for c in r['choices']) + '</div>' + figs
        q['qtext'] = r['point'] + ' ' + ' '.join(r.get('choices', []))
        q['q'] = qh
        q['kai'] = body_html(body, pdf, im, f'k{i}') + body_html(r.get('after', []), pdf, im, f'a{i}')
        cq, ca = r['check']
        q['more'] = (f'<div class="kbox mi"><b>間違えやすい点</b>{md(r["miss"])}</div>' if r.get('miss') else '') + f'<div class="kk"><span class="qq">たしかめ</span>　{md(cq)}<div class="aa">答え：{md(ca)}</div></div>'
        q['goku'] = f'{cq} → {ca}'
        out.append(q)
    return out

# ---------------------------------------------------------------- チェッカーの語
def parse_words(text, setid):
    """1行＝1つ。
      語句：  分野/種類|語句|よみ|説明|ポイント（なくてもよい）|出た所
      解き方：分野/Q|問い|正解|誤り1|誤り2|誤り3|説明|出た所
    分野＝理科：地・生・化・物／社会：地・歴・公。種類＝語（ことば）・人（人物）・所（場所・国）・式（化学式・公式）・事（できごと・きまり）"""
    ws = []
    for ln, line in enumerate(text.strip().split('\n')):
        line = line.strip()
        if not line or line.startswith('#'): continue
        f = [x.strip() for x in line.split('|')]
        c, k = f[0].split('/')
        try:
            if k == 'Q':
                assert len(f) == 8, 'Q は8こ'
                ws.append(dict(c=c, k='Q', q=f[1], ch=f[2:6], m=f[6], s=f[7]))
            else:
                assert len(f) == 6, '語句は6こ'
                ws.append(dict(c=c, k=k, e=f[1], r=f[2], m=f[3], x=f[4], s=f[5]))
        except AssertionError as e:
            raise SystemExit(f'words {setid} {ln + 1}行目：{e}（{len(f)}こ）\n  {line}')
    return ws

# ---------------------------------------------------------------- 問題用紙のページ（大問ごと）
def exam_pages(setid, qs, src):
    """大問 → PDF のページ番号（1始まり）のならび。小問ごとの開くページ q['p'] も入れる"""
    subj, year = setid[0], int(setid[1:]); pg = {}
    if year >= 2024 and subj == 's':          # 社会：資料の切り出しのページから
        for q in qs:
            for g in q.get('pg', []): pg.setdefault(q['d'], []).append(g)
        pg = {d: list(range(min(v), max(v) + 1)) for d, v in pg.items()}
        if pg.get(6) and pg.get(5) and pg[6][0] > pg[5][-1] + 1: pg[6] = list(range(pg[5][-1] + 1, pg[6][-1] + 1))
        for q in qs:
            if q.get('pg'): q['p'] = pg[q['d']].index(q['pg'][0])
    elif year >= 2024:
        dj = json.load(open(src[:-4] + '.daimon.json'))
        nv = dj.get('nav', dj.get('marks', []))
        if 'pages' in dj:
            for i, d in enumerate(dj['pages']):
                if d: pg.setdefault(d, []).append(i + 1)
        else:                      # nav だけのとき：大問の始まりのページ 〜 次の大問の前のページ
            st = {}
            for n in nv: st[n[2]] = min(st.get(n[2], 999), n[0])
            ds = sorted(st)
            for a, d in enumerate(ds):
                end = st[ds[a + 1]] - 1 if a + 1 < len(ds) else max(n[0] for n in nv if n[2] == d)
                pg[d] = list(range(st[d], max(end, st[d]) + 1))
        nav = {(n[2], n[3]): n[0] for n in nv}
        for q in qs:
            m = re.search(r'問\s*(\d+)', q['no']); k = (q['d'], int(m.group(1)) if m else 0)
            if k in nav and nav[k] in pg.get(q['d'], []): q['p'] = pg[q['d']].index(nav[k])
    elif subj == 'r':
        pg = {1: [2, 3], 2: [4, 5, 6], 3: [7, 8, 9], 4: [10, 11, 12], 5: [13, 14, 15]}
    else:
        for q in qs:
            for g in q.get('pg', []): pg.setdefault(q['d'], []).append(g)
        pg = {d: list(range(min(v), max(v) + 1)) for d, v in pg.items()}
        for q in qs:
            if q.get('pg'): q['p'] = pg[q['d']].index(q['pg'][0])
    return pg

def nav_rect(src, q):
    """問題PDFの .daimon.json（nav）から、その小問の範囲（ページ, 四角）を出す"""
    try: nv = sorted(json.load(open(src[:-4] + '.daimon.json')).get('nav', []))
    except Exception: return None
    m = re.search(r'問\s*(\d+)', q['no']); k = (q['d'], int(m.group(1)) if m else -1)
    hit = [n for n in nv if (n[2], n[3]) == k]
    if not hit: return None
    pgn, y = hit[0][0], hit[0][1]
    page = pymupdf.open(src)[pgn - 1]; W, Hh = page.rect.width, page.rect.height
    nxt = [n[1] for n in nv if n[0] == pgn and n[1] > y + 0.02]
    y1 = min(nxt) * Hh - 3 if nxt else Hh - 66
    return pgn, (38, max(0, y * Hh - 8), W - 38, y1)

# ---------------------------------------------------------------- 組み立て
def build(setid, qa=False):
    import ov, words
    subj, year = setid[0], int(setid[1:])
    OV = ov.OV.get(setid, {})
    im = Img(setid)
    qs = norm_k(subj, year, im, OV) if year <= 2023 else (norm_r(year, im, OV) if subj == 'r' else norm_s(year, im, OV))
    src = {2021: KAKO + f'/{setid}.pdf', 2022: KAKO + f'/{setid}.pdf', 2023: KAKO + f'/{setid}.pdf'}.get(year) or os.path.join(REPO, 'public/materials', f'nyushi-{year}-{"rika" if subj == "r" else "shakai"}-mondai-c.pdf')
    for i, q in enumerate(qs):
        o = OV.get(i, {})
        if 'a' in o: q['ans'] = o['a']
        if 'q' in o: q['q'] = o['q']; q['qtext'] = ext.txt(o['q'])
        if o.get('nofig'): q['q'] = re.sub(r'<button type="button" class="zm">.*?</button>', '', q['q'])
        for j, (pg, rect) in enumerate(o.get('figs', [])):
            q['q'] += zm(im.crop(src, pg, rect, f'x{i}_{j}', dpi=170, trim=True))
        if 'model' in o: q['model'] = o['model']
        classify(q, o)
        if not q.pop('_used') and q.get('q_alt') and 'q' not in o: q['q'] = q['q_alt']
        if year >= 2024 and q['type'] != 'self' and not q.get('mix') and all(not c for c in q['ch']) and '<img' not in q['q'] and 'figs' not in o:
            rc = nav_rect(src, q)
            if rc: q['q'] += zm(im.crop(src, rc[0], rc[1], f'n{i}', dpi=170, trim=True))
            else: print('  ※図も選択肢もない（ov.py の figs で足す）', setid, i, q['d'], q['no'])
        if q['type'] != 'self' and (o.get('always') or q.get('sub')):   # 記号のほかに書く部分がある問題：正解でも答えの例を見せる
            q['always'] = True; q.setdefault('model', q['anshtml'])
        if q['type'] == 'self':
            q['model'] = q.get('model') or q['anshtml']
            if '図' in q['ans'] or o.get('figans'):
                q['figans'] = True
                if q.get('zubox'): q['kai'] = q['zubox'] + q['kai']; q['more'] = q['more'].replace(q['zubox'], '')
        if 'kai+' in o: q['kai'] += o['kai+']
        q['i'] = i
    pg = exam_pages(setid, qs, src)
    pages = {str(d): [im.crop(src, n, tuple(pymupdf.open(src)[n - 1].rect), f'pg-{n}', dpi=118) for n in v] for d, v in sorted(pg.items())}
    ws = parse_words(words.W.get(setid, ''), setid)
    name = '理科' if subj == 'r' else '社会'
    dai = DAI['s'] if subj == 's' else DAI[setid]
    data = dict(id=setid, subj=name, year=year, title=f'{year}入試 {name}', short=f'{year} {name}',
                daimon=[dict(n=n, name=nm, icon=ic) for n, nm, ic in dai if any(q['d'] == n for q in qs)], pages=pages,
                qs=[{k: v for k, v in q.items() if k in ('d', 'no', 'pts', 'ttl', 'q', 'type', 'ch', 'lab', 'a', 'mix', 'ans', 'model', 'always', 'figans', 'kai', 'more', 'p') and v not in ('', None)} for q in qs],
                words=ws)
    return data, qs, im

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    qa = '--qa' in sys.argv
    sets = args or [s + str(y) for s in 'rs' for y in range(2026, 2020, -1)]
    import words
    # 6年分の語（選択肢用）と読みがな
    pool = {'r': {}, 's': {}}; yomi = {'r': {}, 's': {}}
    for sid, text in words.W.items():
        for w in parse_words(text, sid):
            if w['k'] == 'Q': continue
            pool[sid[0]].setdefault(w['c'] + w['k'], [])
            if w['e'] not in pool[sid[0]][w['c'] + w['k']]: pool[sid[0]][w['c'] + w['k']].append(w['e'])
            yomi[sid[0]][w['e']] = w['r']
    for sid in sets:
        data, qs, im = build(sid, qa)
        data['pool'] = pool[sid[0]]; data['yomi'] = yomi[sid[0]]
        js = 'window.KS=window.KS||{};window.KS[' + json.dumps(sid) + ']=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
        open(os.path.join(DRILL, 'data', sid + '.js'), 'w', encoding='utf-8').write(js)
        from collections import Counter
        c = Counter(q['type'] + ('*' if q.get('mix') else '') for q in qs)
        print(f'{sid}: {len(qs)}問 {dict(c)}　語{len(data["words"])}　js {len(js) // 1024}KB　図 {len(set(im.done.values()))}枚 {im.bytes // 1024}KB')
        if qa:
            os.makedirs('/tmp/ksqa', exist_ok=True)
            with open(f'/tmp/ksqa/{sid}.txt', 'w') as f:
                for q in qs:
                    f.write(f"{q['i']}|{q['d']}{q['no']}|{q['type']}{'*' if q.get('mix') else ''}|n={len(q.get('ch', []))}|A:{q['ans'][:70]}|{q['ttl']}\n")

if __name__ == '__main__':
    main()
