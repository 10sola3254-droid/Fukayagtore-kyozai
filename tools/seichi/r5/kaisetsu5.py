# -*- coding: utf-8 -*-
"""正智深谷 数学 くわしい解説 r5（2026 公立高校入試 数学くわしい解説の形）

1問＝1ページ（入りきらないものだけ2ページ）。ページの形：
  見出し帯（中3 数学｜単元 大問 題）→ 問題（灰色）→ 答え（赤）→
  計算する順番／この問題で使う型 → 覚えよう（公式）→ ステップ1, 2, … → 間違えやすい！
2段組み（split=k：最初の k 個の部品が左の段、残りが右の段）で1ページに収める。

文章の書き方（データ側）
  $...$   … 数式（MathJax → SVG）
  **...**  … 太字
  !!...!!  … 赤の太字
  ^^...^^  … 緑（説明の書きこみ）
数式の中
  \\hl{...} … 赤（変化した所・入れる数）
  \\gr{...} … 緑
  \\bx{...} … 赤い四角でかこむ（代入した数が目で見てわかるように）
"""
import re, os, json, hashlib, subprocess, html, tempfile, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
MJ = os.environ.get("MJ_NODE_PATH", "/home/claude/mj/node_modules")
FONTCSS = os.environ.get("FONT_CSS_DIR", "/home/claude/fnt/node_modules/@fontsource/biz-udpgothic")
CACHE = os.path.join(HERE, ".mjcache.json")
MACROS = (r"\definecolor{hlred}{RGB}{204,0,0}\definecolor{grn}{RGB}{46,125,50}\definecolor{blu}{RGB}{30,90,170}"
          r"\newcommand{\hl}[1]{{\color{hlred}{#1}}}\newcommand{\gr}[1]{{\color{grn}{#1}}}\newcommand{\bl}[1]{{\color{blu}{#1}}}"
          r"\newcommand{\bx}[1]{{\color{hlred}{\boxed{\color{hlred}{#1}}}}}")

# ------------------------------------------------------------------ 数式
_pending = {}
_cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}

def _key(t):
    return hashlib.md5(t.encode()).hexdigest()[:16]

def T(tex):
    tex = tex.replace("［", "[").replace("］", "]")
    # 点・線分の名前（大文字）は図と同じ立体の文字にする
    parts = re.split(r"(\\text\{[^{}]*\})", tex)
    tex = "".join(p if p.startswith("\\text{") else
                  re.sub(r"(?<![\\a-zA-Z{])([A-Z]{1,4}'?)(?![a-zA-Z])", r"\\mathrm{\1}", p) for p in parts)
    full = MACROS + tex
    k = _key(full)
    if k not in _cache:
        _pending[k] = full
    return f"@@MJ:{k}@@"

def _render_all():
    todo = [[k, t] for k, t in _pending.items() if k not in _cache]
    if todo:
        env = dict(os.environ, NODE_PATH=MJ)
        r = subprocess.run(["node", f"{HERE}/tex2svg5.js"], input=json.dumps(todo), text=True, capture_output=True, env=env)
        if r.returncode or "ERR" in r.stderr:
            raise SystemExit("MathJax error:\n" + r.stderr)
        _cache.update(json.loads(r.stdout))
        json.dump(_cache, open(CACHE, "w"))
    _pending.clear()

def _resolve(s):
    _render_all()
    return re.sub(r"@@MJ:(\w+)@@", lambda m: f'<span class="m">{_cache[m.group(1)]}</span>', s)

def tx(s):
    s = re.sub(r"\$(.+?)\$", lambda m: T(m.group(1)), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"!!(.+?)!!", r'<b class="r">\1</b>', s)
    s = re.sub(r"\^\^(.+?)\^\^", r'<span class="g">\1</span>', s)
    return s

# ------------------------------------------------------------------ 部品
def P(s, cls=""):
    return f'<p class="tx {cls}">{tx(s)}</p>'

def H(s):
    """途中式の中の小見出し"""
    return f'<p class="tx cap2">{tx(s)}</p>'

def G(s):
    """緑の説明（なぜ？・書きこみ）"""
    return f'<p class="tx g">{tx(s)}</p>'

def L(*rows, size=None):
    """途中式。row = "tex" か ("tex", "説明")。説明は式の右に緑で「← 説明」。
    説明を式の下に置きたいときは ("tex", "説明", "u")。"""
    out = ""
    for r in rows:
        if isinstance(r, str):
            r = (r, "")
        t, n = r[0], r[1]
        under = len(r) > 2 and r[2] == "u"
        note = f'<span class="nt">← {tx(n)}</span>' if n else ""
        if under:
            out += f'<tr><td class="ex">{T(t)}</td><td></td></tr><tr><td class="nu" colspan="2">{note}</td></tr>'
        else:
            out += f'<tr><td class="ex">{T(t)}</td><td class="nc">{note}</td></tr>'
    st = f' style="font-size:{size}pt"' if size else ""
    return f'<table class="eqs"{st}>{out}</table>'

def FIG(svg, cap=None, w=None, align="center"):
    c = f'<div class="cap">{tx(cap)}</div>' if cap else ""
    st = f'width:{w};' if w else ""
    return f'<div class="fig" style="{st}text-align:{align}">{svg}{c}</div>'

def SIDE(left, right, rw="45%"):
    return f'<div class="side"><div class="sl">{left}</div><div class="sr" style="flex:0 0 {rw}">{right}</div></div>'

def TABLE(head, rows, cls="tb", hl_rows=()):
    h = "".join(f"<th>{tx(str(x))}</th>" for x in head) if head else ""
    b = ""
    for i, r in enumerate(rows):
        c = ' class="hr"' if i in hl_rows else ""
        b += f"<tr{c}>" + "".join(f"<td>{tx(str(x))}</td>" for x in r) + "</tr>"
    return f'<table class="{cls}">' + (f"<tr>{h}</tr>" if h else "") + b + "</table>"

def _factors(n):
    fs, m, p = [], n, 2
    while m > 1:
        while m % p:
            p += 1
        fs.append(p); m //= p
    return fs

def LADDER(n, note=True, root=True):
    """はしご算（割り算の逆の形）で素因数分解。1 になるまで割る。
    同じ数2つを1つの〇でくくり、〇の左にその整数（√の外に出る数）をのせる。root=True で下に √n＝○√△"""
    fs = _factors(n)
    rows = []
    m = n
    for p in fs:
        rows.append((p, m)); m //= p
    fsz, rh = 16, 22
    nw = len(str(n)) * fsz * 0.6
    xo, xd, xv = 12, 40, 52          # 外に出る数・割る数・割られる数の x
    W = xv + nw + 10
    H = (len(rows) + 1) * rh + 8
    it = []
    # 〇でくくる組（上から順に同じ数を2つずつ）
    pairs, i, out, inside = [], 0, 1, 1
    while i < len(fs):
        if i + 1 < len(fs) and fs[i] == fs[i + 1]:
            pairs.append(i); out *= fs[i]; i += 2
        else:
            inside *= fs[i]; i += 1
    paired = set(pairs) | {k + 1 for k in pairs}
    for k in pairs:
        cy = 4 + rh * (k + 1.5) - 10
        it.append(f'<ellipse cx="{xd - 5}" cy="{cy}" rx="11" ry="{rh * 0.95:.1f}" fill="none" stroke="#CC0000" stroke-width="1.8"/>')
        it.append(f'<text x="{xo - 2}" y="{cy + 6}" font-size="{fsz}" fill="#CC0000" font-weight="bold" text-anchor="middle">{fs[k]}</text>')
    for k, (p, v) in enumerate(rows):
        y = 4 + rh * (k + 1) - 5
        col = "#1E5AAA" if k in paired else "#1a1a1a"
        it.append(f'<text x="{xd}" y="{y}" font-size="{fsz}" fill="{col}" font-weight="bold" text-anchor="end">{p}</text>')
        it.append(f'<text x="{xv + 3}" y="{y}" font-size="{fsz}" fill="#1a1a1a">{v}</text>')
        yl = 4 + rh * (k + 1) + 1
        it.append(f'<polyline points="{xd + 4},{yl - rh + 4} {xd + 4},{yl} {xv + nw + 6},{yl}" fill="none" stroke="#222" stroke-width="1.4"/>')
    it.append(f'<text x="{xv + 3}" y="{4 + rh * (len(rows) + 1) - 5}" font-size="{fsz}" fill="#888">1</text>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}" '
           f'font-family="BIZ UDPGothic, IPAGothic">' + "".join(it) + "</svg>")
    res = ""
    if root:
        o = "" if out == 1 else str(out)
        r = "" if inside == 1 else f"\\sqrt{{{inside}}}"
        res = f'<div class="lres">{T(chr(92) + "sqrt{" + str(n) + "}=" + (o + r if (o or r) else "1"))}</div>'
    return f'<div class="ladder">{svg}{res}</div>'

def LADDERS(*ns):
    return '<div class="ladders">' + "".join(LADDER(n) for n in ns) + "</div>"

def DICE(cond, rowlab="A", collab="B", mark="○", val=None, ng=None):
    """さいころ2つの表（1〜6）。val(a, b) があれば各マスにその数（TeX）を入れ、cond が真のマスは数に赤丸。
    val が無ければ cond が真のマスに○"""
    corner = f'<th class="c"><span class="cb">{collab}→</span><span class="ca">{rowlab}↓</span></th>'
    h = f'<tr>{corner}' + "".join(f"<th>{b}</th>" for b in range(1, 7)) + "</tr>"
    n = 0
    for a in range(1, 7):
        h += f"<tr><th>{a}</th>"
        for b in range(1, 7):
            if ng and ng(a, b):
                h += '<td class="x"></td>'; continue
            ok = cond(a, b)
            n += 1 if ok else 0
            if val:
                v = T(val(a, b))
                h += f'<td class="v{" o" if ok else ""}"><span class="{"rc" if ok else "ng"}">{v}</span></td>'
            elif ok:
                h += f'<td class="o">{mark}</td>'
            else:
                h += "<td></td>"
        h += "</tr>"
    cls = "dice dv" if val else "dice"
    return f'<table class="{cls}">{h}</table>', n

def PAIRS(rows, hl=None, head=("かけて", "たして")):
    """（ ）（ ）の数さがし：rows = [(a, b)] → a×b と a＋b。hl の行が当たり"""
    body = ""
    for i, (a, b) in enumerate(rows):
        sa = f"{a}" if a >= 0 else f"({a})"
        sb = f"{b}" if b >= 0 else f"({b})"
        s = a + b
        cls = ' class="hr"' if i == hl else ""
        mark = "　← これ！" if i == hl else ""
        body += f"<tr{cls}><td>{sa} × {sb}</td><td>{sa} ＋ {sb} ＝ {s}{mark}</td></tr>"
    return f'<table class="tb pairs"><tr><th>{head[0]}</th><th>{head[1]}</th></tr>{body}</table>'

def RENRITSU(rows):
    """手書き風の連立（たてにそろえる）。
    rows の1行 = dict(lab="①", cells=["-7x", "+2y", "=", "-10"], kind="row"|"mul"|"op"|"sum", op="+)" など)
      kind="mul" … 各項の下に小さく ×3（cells は "×3" などの文字）
      kind="op"  … 左に +) や −) をつけ、下に線をひく
      kind="sum" … 線の下の結果"""
    out = ""
    for r in rows:
        k = r.get("kind", "row")
        lab = f'<td class="lb">{tx(r.get("lab", ""))}</td>'
        opc = f'<td class="op">{r.get("op", "")}</td>'
        if k == "mul":
            cells = "".join(f'<td class="mu">{c}</td>' if c else "<td></td>" for c in r["cells"])
        else:
            cells = "".join(f'<td class="te">{T(c) if c else ""}</td>' for c in r["cells"])
        cls = {"op": "uline", "sum": "sum"}.get(k, "")
        out += f'<tr class="{cls}">{lab}{opc}{cells}</tr>'
    return f'<table class="ren">{out}</table>'

def ARCS(tokens, arcs, size=24, gap=6):
    """式に湾曲した矢印をかく（分配法則）。
    tokens = [("4", "n"), ("(", "o"), ("a", "v"), ...]　n=数 v=文字（斜体） o=記号
    arcs = [(from_i, to_i, "×", 色), ...]　同じ from の1本目は式の上、2本目は式の下に弧の矢印"""
    wmap = {"n": 0.6, "v": 0.55, "o": 0.75}
    xs, x = [], 6
    for t, k in tokens:
        w = sum(wmap["n"] if c.isdigit() else wmap.get(k, 0.6) for c in t) * size
        if t in ("(", ")"):
            w = 0.42 * size
        xs.append((x, w)); x += w + (gap if t not in ("(",) else 1)
    W = x + 6
    base = size * 2.3
    H = base + size * 1.35
    it = []
    for i, (t, k) in enumerate(tokens):
        x0, w = xs[i]
        sty = ' font-style="italic" font-family="Times New Roman, serif"' if k == "v" else ' font-family="Times New Roman, serif"'
        it.append(f'<text x="{x0 + w / 2:.1f}" y="{base:.1f}" font-size="{size}" text-anchor="middle"{sty}>{t}</text>')
    rank = {}
    for a, b, lab, col in arcs:
        xa = xs[a][0] + xs[a][1] / 2; xb = xs[b][0] + xs[b][1] / 2
        r_ = rank.get(a, 0); rank[a] = r_ + 1
        up = r_ == 0
        y0 = base - size * 0.82 if up else base + size * 0.22
        hgt = size * 0.55 * (-1 if not up else 1)
        cx = (xa + xb) / 2
        ye = y0 - (2 if up else -2)
        it.append(f'<path d="M{xa:.1f},{y0:.1f} Q{cx:.1f},{y0 - hgt * 2:.1f} {xb:.1f},{ye:.1f}" fill="none" stroke="{col}" stroke-width="1.6"/>')
        if up:
            it.append(f'<polygon points="{xb:.1f},{y0:.1f} {xb - 6:.1f},{y0 - 8:.1f} {xb + 3:.1f},{y0 - 8:.1f}" fill="{col}"/>')
        else:
            it.append(f'<polygon points="{xb:.1f},{y0:.1f} {xb - 6:.1f},{y0 + 8:.1f} {xb + 3:.1f},{y0 + 8:.1f}" fill="{col}"/>')
        ly = y0 - hgt - (4 if up else -size * 0.62)
        it.append(f'<text x="{cx:.1f}" y="{ly:.1f}" font-size="{size * 0.66:.1f}" fill="{col}" font-weight="bold" text-anchor="middle" '
                  f'font-family="BIZ UDPGothic, IPAGothic">{lab}</text>')
    return (f'<svg class="arcs" xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">'
            + "".join(it) + "</svg>")

def BOX(kind, title, *parts):
    """kind: order（計算する順番・使う型） / formula（覚えよう） / miss（間違えやすい） / first（最初の一手） / write（答案の書き方）"""
    body = "".join(parts)
    return f'<div class="box {kind}"><div class="bt">{tx(title)}</div><div class="bb">{body}</div></div>'

def ORDER(items, title="計算する順番"):
    # 2026-12-06 ひろさん：「計算する順番」の箱は全部消す（順番は途中式の①②…で見せる）
    return ""
    nums = "①②③④⑤⑥⑦⑧"
    return BOX("order", title, "".join(f'<div class="oi">{nums[i]} {tx(s)}</div>' for i, s in enumerate(items)))

def KATA(items):
    return ORDER(items, "この問題で使う型")

def CALC(*parts, title="途中式"):
    """大問Ⅰの基本計算：ステップに分けず、途中式を1つの箱にまとめる"""
    return BOX("calc", title, *parts)

def FORMULA(title, *parts):
    return BOX("formula", "覚えよう（公式）　" + title, *parts)

def MISS(*items):
    """items = ("まちがい", "正しく")"""
    s = ""
    for w, r in items:
        s += f'<div class="mi">× {tx(w)} → <span class="ok">○ {tx(r)}</span></div>'
    return BOX("miss", "間違えやすい！", s)

def FIRST(s):
    return f'<div class="first"><b>最初の一手の理由：</b>{tx(s)}</div>'

class _Step:
    def __init__(self, title, parts):
        self.title, self.parts = title, parts

def ST(title, *parts):
    return _Step(title, parts)

def PG(unit, no, title, prob, ans, blocks, probfig=None, split=None, pfw="40%", ans_note="", cont=False):
    """1問（1ページ）。blocks は ORDER/FORMULA/ST/MISS などを順に並べたもの。"""
    return dict(unit=unit, no=no, title=title, prob=prob, ans=ans, blocks=blocks, probfig=probfig, split=split,
                pfw=pfw, ans_note=ans_note, cont=cont)

# ------------------------------------------------------------------ CSS
FS = 1.18   # 2026-12-06 ひろさん：文字を大きく（本文の pt をまとめて拡大）
def css(footer):
    c = _css(footer)
    i = c.index("* { box-sizing")
    body = re.sub(r"(\d+(?:\.\d+)?)pt", lambda m: f"{float(m.group(1)) * FS:.2f}pt", c[i:])
    return c[:i] + body
def _css(footer):
    return """
@page { size: A4; margin: 11mm 12mm 13mm 12mm;
  @bottom-left { content: "© 2026 学習空間 深谷上柴教室　無断転載・複製・配布を禁じます"; font-family: "BIZ UDPGothic"; font-size: 7pt; color: #888; }
  @bottom-center { content: "- " counter(page) " -"; font-family: "BIZ UDPGothic"; font-size: 8pt; color: #555; }
  @bottom-right { content: "%s"; font-family: "BIZ UDPGothic"; font-size: 7pt; color: #888; }
}
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "BIZ UDPGothic", "IPAGothic", sans-serif; font-size: 10.5pt; line-height: 1.55; color: #1a1a1a; margin: 0; }
.pg { break-before: page; }
.pg.pg0 { break-before: auto; }
.pg.cont { break-before: auto; break-inside: avoid; margin-top: 5mm; padding-top: 4mm; border-top: 1.5px dashed #9DB3D3; }
.hd { display: flex; align-items: center; border-bottom: 2.2px solid #1F3F73; margin-bottom: 2.5mm; break-after: avoid; }
.hd .tag { background: #1F3F73; color: #fff; font-weight: bold; font-size: 10.5pt; padding: 1.2mm 3mm; margin-right: 3mm; white-space: nowrap; }
.hd .tt { color: #1F3F73; font-weight: bold; font-size: 14.5pt; line-height: 1.3; padding: 1mm 0; }
.hd .tt .u { margin-right: 3mm; }
.prob { background: #F2F3F5; border: 1px solid #D5D8DD; border-radius: 4px; padding: 2.5mm 3.5mm; margin-bottom: 2.5mm; display: flex; gap: 4mm; align-items: center; }
.prob .pt { flex: 1; }
.prob .pf { text-align: center; }
.prob .pf img { max-width: 100%%; }
.prob .small { font-size: 8.5pt; color: #555; }
.ans { display: flex; align-items: center; margin: 0 0 2.5mm; break-after: avoid; }
.ans .at { background: #CC0000; color: #fff; font-weight: bold; padding: 0.8mm 2.5mm; margin-right: 3mm; font-size: 10.5pt; white-space: nowrap; }
.ans .av { color: #CC0000; font-weight: bold; font-size: 14pt; }
.ans .av svg { color: #CC0000; }
.ans .an { color: #555; font-size: 9.5pt; margin-left: 3mm; }
.cols { display: grid; grid-template-columns: 1fr 1fr; gap: 3.5mm; align-items: start; }
.box, .step { border-radius: 6px; margin-bottom: 2.5mm; break-inside: avoid; }
.box .bt { font-weight: bold; padding: 1.5mm 3mm 0.5mm; }
.box .bb { padding: 0.5mm 3mm 2mm; }
.box.order { border: 1.8px solid #1F3F73; }
.box.calc { border: 1.2px solid #9DB3D3; }
.box.calc .bt { background: #E4ECF7; color: #1F3F73; border-radius: 5px 5px 0 0; padding-bottom: 1.2mm; }
.box.calc .bb { padding-top: 1.5mm; }
.box.calc p.cap2 { color: #1F3F73; font-weight: bold; margin-top: 1.5mm; }
.box.order .oi { padding-left: 1.2em; text-indent: -1.2em; }
.box.formula { border: 1.8px solid #8E44AD; }
.box.formula .bt { background: #F3E8F8; color: #6C2C8C; border-radius: 5px 5px 0 0; padding-bottom: 1.2mm; }
.box.formula .bb { padding-top: 1.5mm; }
.box.miss { border: 1.5px solid #E3A24A; }
.box.miss .mi { padding-left: 1.2em; text-indent: -1.2em; }
.box.miss .ok { color: #1a1a1a; }
.box.write { border: 1.8px solid #CC0000; }
.box.write .bt { background: #CC0000; color: #fff; border-radius: 4px 4px 0 0; padding-bottom: 1.2mm; }
.first { background: #FFF4E3; border-left: 4px solid #E3A24A; padding: 1.5mm 3mm; margin-bottom: 2.5mm; font-size: 10pt; break-inside: avoid; }
.step { border: 1.2px solid #9DB3D3; }
.step.big { break-inside: auto; }
.step .sh { break-after: avoid; }
.sb > table, .sb > .side, table.eqs tr { break-inside: avoid; }
.step .sh { background: #E4ECF7; border-radius: 5px 5px 0 0; padding: 1.2mm 2.5mm; font-weight: bold; color: #1F3F73; display: flex; align-items: center; gap: 2.5mm; }
.step .sh .sn { background: #1F3F73; color: #fff; border-radius: 3px; padding: 0.3mm 2mm; font-size: 9.5pt; white-space: nowrap; }
.step .sb { padding: 1.5mm 3mm 2mm; }
p.tx { margin: 0.6mm 0; }
.g { color: #2E7D32; }
b.r { color: #CC0000; }
table.eqs { border-collapse: collapse; margin: 0.5mm 0 1mm; font-size: 11.5pt; }
table.eqs td { padding: 0.9mm 0; vertical-align: middle; }
table.eqs td.ex { white-space: nowrap; padding-right: 3mm; }
table.eqs td.nc, table.eqs td.nu { color: #2E7D32; font-size: 8.8pt; line-height: 1.3; }
table.eqs td.nc { min-width: 30mm; }
table.eqs td.nu { padding: 0 0 0.8mm 4mm; }
.nt { color: #2E7D32; }
.fig { margin: 1mm 0; break-inside: avoid; }
.fig .cap { font-size: 8.8pt; color: #555; margin-top: 0.3mm; }
.side { display: flex; gap: 3mm; align-items: center; }
.side .sl { flex: 1; min-width: 0; }
table.tb { border-collapse: collapse; margin: 1mm 0; font-size: 10pt; }
table.tb th, table.tb td { border: 1px solid #7A8699; padding: 0.8mm 2.2mm; text-align: center; }
table.tb th { background: #E8EDF5; }
table.tb tr.hr td { background: #FFF0F0; color: #CC0000; font-weight: bold; }
table.dice { border-collapse: collapse; margin: 1mm 0; }
table.dice th, table.dice td { width: 9mm; height: 7.6mm; border: 1px solid #7A8699; text-align: center; font-size: 10.5pt; padding: 0; }
table.dice th { background: #E8EDF5; }
table.dice th.c { font-size: 8pt; }
table.dice td.o { color: #CC0000; font-weight: bold; }
table.dice td.x { background: #9AA3B0; }
.ladders { display: flex; gap: 9mm; margin: 1mm 0 1mm 2mm; align-items: flex-start; }
div.ladder { display: inline-block; text-align: left; }
div.ladder svg { display: block; }
.lres { color: #CC0000; font-weight: bold; margin-top: 0.5mm; }
table.dice.dv th, table.dice.dv td { width: 11mm; height: 10mm; }
table.dice th.c { position: relative; background: linear-gradient(to top right, #E8EDF5 49%%, #7A8699 50%%, #E8EDF5 51%%); }
table.dice th.c .cb { position: absolute; right: 0.6mm; top: 0.2mm; font-size: 8pt; }
table.dice th.c .ca { position: absolute; left: 0.6mm; bottom: 0.2mm; font-size: 8pt; }
table.dice td.v .ng { color: #888; }
table.dice td.v { font-size: 14pt; }
table.dice td.v .rc { display: inline-flex; align-items: center; justify-content: center; width: 7.6mm; height: 7.6mm; border: 2px solid #CC0000; border-radius: 50%%; color: #CC0000; font-weight: bold; }
svg.arcs { display: block; margin: 0.5mm 0 0 0; }
table.ren { border-collapse: collapse; font-size: 11.5pt; margin: 1mm 0; }
table.ren td { padding: 0.6mm 1.5mm; text-align: right; white-space: nowrap; }
table.ren td.lb { color: #1E5AAA; text-align: left; font-size: 10pt; padding-right: 2mm; }
table.ren td.op { color: #CC0000; font-size: 11pt; }
table.ren td.mu { color: #1E5AAA; font-size: 8.5pt; padding-top: 0; padding-bottom: 0; }
table.ren tr.uline td.te { border-bottom: 1.5px solid #222; }
.span { break-inside: avoid; }
.m svg { vertical-align: middle; }
.m { display: inline-block; text-indent: 0; }
.ans .m svg { vertical-align: middle; }
.cover { border: 1.5px solid #1F3F73; border-radius: 6px; padding: 3mm 4mm; margin-bottom: 3mm; }
h1 { color: #1F3F73; font-size: 17pt; margin: 0 0 2mm; border-bottom: 2.2px solid #1F3F73; padding-bottom: 1mm; }
.toc { columns: 2; column-gap: 8mm; font-size: 9.5pt; }
.toc div { border-bottom: 0.5px dotted #bbb; padding: 0.4mm 0; break-inside: avoid; }
""" % footer

# ------------------------------------------------------------------ 組み立て
def _blocks_html(blocks, sn):
    out = []
    for b in blocks:
        if isinstance(b, _Step):
            sn[0] += 1
            body = "".join(b.parts)
            out.append(f'<div class="step{" big" if getattr(b, "big", False) else ""}"><div class="sh"><span class="sn">ステップ{sn[0]}</span><span>{tx(b.title)}</span></div><div class="sb">{body}</div></div>')
        else:
            out.append(b)
    return out

def page_html(q, pre="", first=False):
    sn = [0]
    bl = _blocks_html(q["blocks"], sn)
    if q["split"] is not None:
        k = q["split"]
        body = f'<div class="cols"><div>{"".join(bl[:k])}</div><div>{"".join(bl[k:])}</div></div>'
    else:
        body = "".join(bl)
    pf = f'<div class="pf" style="flex:0 0 {q["pfw"]}">{q["probfig"]}</div>' if q["probfig"] else ""
    an = f'<span class="an">{tx(q["ans_note"])}</span>' if q["ans_note"] else ""
    cls = "pg cont" if q.get("cont") else ("pg pg0" if first else "pg")
    zs = f' style="zoom:{q["zoom"]}"' if q.get("zoom") else ""
    mk = f'<span style="font-size:1px;color:#fff">§{q.get("_i", 0)}§</span>'
    return (f'<section class="{cls}"{zs}>{mk}{pre}<div class="hd"><span class="tag">中3 数学</span><span class="tt"><span class="u">{q["unit"]}</span>'
            f'{q["no"]}　{tx(q["title"])}</span></div>'
            f'<div class="prob"><div class="pt">{tx(q["prob"])}</div>{pf}</div>'
            f'<div class="ans"><span class="at">答え</span><span class="av">{tx(q["ans"])}</span>{an}</div>'
            f'{body}</section>')

FIGUNITS = ("確率", "関数 y＝ax²", "1次関数", "空間図形", "規則性")
def _hasfig(b):
    return any(("<svg" in p or "<img" in p or 'class="fig"' in p or 'class="dice"' in p) for p in b.parts)
def merge_nofig(pages):
    """大問Ⅱ以降（と大問Ⅰの確率・関数・空間図形）で、図のないステップを、すぐ前の図のあるステップに入れる。
    2026-12-06 ひろさん：ステップごとに図。計算だけのステップは前の図の続きとして見せる。"""
    for q in pages:
        if q["no"].startswith("大問Ⅰ") and not any(u in q["unit"] for u in FIGUNITS):
            continue
        out = []
        for b in q["blocks"]:
            if isinstance(b, _Step) and not _hasfig(b) and out and isinstance(out[-1], _Step) and _hasfig(out[-1]):
                out[-1] = _Step(out[-1].title, list(out[-1].parts) + [H(b.title)] + list(b.parts)); out[-1].big = True
            else:
                out.append(b)
        # 先頭の図のないステップは、すぐ後の図のあるステップにまとめる
        res = []
        i = 0
        while i < len(out):
            b = out[i]
            if isinstance(b, _Step) and not _hasfig(b) and i + 1 < len(out) and isinstance(out[i + 1], _Step) and _hasfig(out[i + 1]):
                n = out[i + 1]
                res.append(_Step(b.title, list(b.parts) + [H(n.title)] + list(n.parts))); res[-1].big = True
                i += 2
            else:
                res.append(b); i += 1
        q["blocks"] = res
    return pages

def addfig(pages, no, idx, svg, rw="42%", cap=None):
    """no の問題の idx 番目のステップ（0から）の右に図を置く"""
    for q in pages:
        if q["no"] == no:
            sts = [b for b in q["blocks"] if isinstance(b, _Step)]
            st = sts[idx]
            st.parts = [SIDE("".join(st.parts), FIG(svg, cap), rw)]
            return
    raise KeyError(no)

def addfig_below(pages, no, idx, svg, cap=None):
    for q in pages:
        if q["no"] == no:
            st = [b for b in q["blocks"] if isinstance(b, _Step)][idx]
            st.parts = list(st.parts) + [FIG(svg, cap)]
            return
    raise KeyError(no)

def build(meta, pages, out_pdf, keep_html=None, fit=True):
    """fit：1問が次のページに少しだけはみ出したら、その問題だけ少し縮めて1ページに収める（最大3回）"""
    pages = merge_nofig(pages)
    for i, q in enumerate(pages):
        q["_i"] = i
    for _ in range(4):
        _build(meta, pages, out_pdf, keep_html)
        if not fit:
            return out_pdf
        bad = _spill(out_pdf)
        give = [i for i in bad if pages[i].get("zoom", 1) <= 0.8]
        bad = [i for i in bad if pages[i].get("zoom", 1) > 0.8]
        if not bad:
            if give:   # 縮めても入らない → 元の大きさにもどして2ページに分ける
                for i in give:
                    pages[i]["zoom"] = None
                _build(meta, pages, out_pdf, keep_html)
            return out_pdf
        for i in bad:
            pages[i]["zoom"] = round(pages[i].get("zoom", 1) - 0.06, 2)
    return out_pdf

def _spill(pdf):
    """前の問題が少しだけはみ出したページ（問題の印がなく、上 35%% しか使っていない）→ その問題の番号"""
    import pymupdf
    d = pymupdf.open(pdf)
    last, bad = None, []
    for p in d:
        t = p.get_text()
        ms = re.findall(r"§(\d+)§", t)
        if not ms and last is not None:
            ymax = max((b[3] for b in p.get_text("blocks") if b[3] < p.rect.height - 40), default=0)
            if ymax < p.rect.height * 0.35:
                bad.append(last)
        if ms:
            last = int(ms[-1])
    return sorted(set(bad))

def _build(meta, pages, out_pdf, keep_html=None):
    footer = meta["footer"]
    intro = "" if not meta.get("intro") else (f'<h1>{meta["title"]}</h1>'
             f'<div class="cover"><b>使い方</b>　① 問題を読んで、まず自分で解く。② 答えを見て、合っていたら「間違えやすい！」だけ読む。'
             f'③ まちがえたら、途中式やステップを1つずつ読んで、式をノートに写す。緑の「←」は、その式で何をしたかの説明。<br>'
             f'<span style="font-size:9pt;color:#555">［ ］の番号は本番のマークシートの番号。点の名前は説明のためにつけたものがある。'
             f'入試問題の著作権は出題校に帰属します。解説・図の著作権は学習空間 深谷上柴教室に帰属します。</span></div>')
    body = "".join(page_html(q, intro if i == 0 else "", i == 0) for i, q in enumerate(pages))
    links = "".join(f'<link rel="stylesheet" href="file://{FONTCSS}/{w}.css">' for w in ("400", "700"))
    doc = (f'<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>{meta["title"]}</title>{links}'
           f'<style>{css(footer)}</style></head><body>{body}</body></html>')
    doc = _resolve(doc)
    tmp = keep_html or os.path.join(tempfile.mkdtemp(), "k.html")
    open(tmp, "w").write(doc)
    r = subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--virtual-time-budget=20000", "--run-all-compositor-stages-before-draw",
                        f"--print-to-pdf={out_pdf}", f"file://{tmp}"], capture_output=True, text=True, timeout=300)
    if not os.path.exists(out_pdf):
        raise SystemExit(r.stderr[-2000:])
    return out_pdf
