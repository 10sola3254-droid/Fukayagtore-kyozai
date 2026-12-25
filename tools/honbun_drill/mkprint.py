# -*- coding: utf-8 -*-
"""教科書本文 → 問題プリント（本文つき・解答解説つき）の PDF を作る。
使い方：python3 mkprint.py [2-nh-u6 ...]（Unit 1冊）、python3 mkprint.py --parts [2-nh-u6 ...]（Part ごと：…-u6-1-mondai.pdf など）   → out/<id>.html と public/materials/english-honbun-…-mondai*.pdf
必要：/home/claude/build に puppeteer-core、/home/claude/fonts に BIZUDPGothic-*.ttf、pip install pymupdf
"""
import json, os, re, sys, random, html, subprocess
import model, mkdrill, parts

HERE = os.path.dirname(os.path.abspath(__file__))
MAT = os.path.join(HERE, "..", "..", "public", "materials")
E = html.escape
CIRC = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"
KANA = "アイウエオカキクケコサシスセソ"
ABC = "ABCDEFGHIJ"

CSS = r"""
@font-face{font-family:"BIZ";src:url("file:///home/claude/fonts/BIZUDPGothic-Regular.ttf");font-weight:400}
@font-face{font-family:"BIZ";src:url("file:///home/claude/fonts/BIZUDPGothic-Bold.ttf");font-weight:700}
@page{size:A4;margin:11mm 12mm 13mm}
*{box-sizing:border-box}
html{font-family:"Inter","BIZ","Noto Sans CJK JP",sans-serif;font-size:11pt;line-height:1.55;color:#1b1b1b;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0}
.en{font-family:"Inter","BIZ",sans-serif}
h1{margin:0;font-size:15pt;line-height:1.3}
.top{display:flex;gap:8px;align-items:stretch;border:2px solid #1f4e8c;border-radius:8px;overflow:hidden;margin-bottom:6px}
.top .t{flex:1;background:#1f4e8c;color:#fff;padding:7px 12px}
.top .t small{display:block;font-size:9pt;font-weight:400;opacity:.92}
.top .nm{width:62mm;padding:5px 8px;font-size:9pt;display:flex;flex-direction:column;justify-content:space-between}
.top .nm div{border-bottom:1px solid #999;height:9mm}
.how{font-size:9pt;color:#333;background:#eef4fb;border-radius:6px;padding:4px 10px;margin-bottom:6px}
.part{margin-top:10px}
.part.first{margin-top:0}
.part.last{break-before:auto}
.ph{background:#2f6db5;color:#fff;font-weight:700;font-size:12.5pt;border-radius:6px;padding:4px 12px;margin:0 0 6px;display:flex;justify-content:space-between;align-items:baseline}
.ph small{font-size:9pt;font-weight:400}
.pass{border:1.5px solid #555;border-radius:6px;padding:7px 12px 8px;margin-bottom:8px;break-inside:avoid}
.pass .cols{columns:2;column-gap:14px;column-rule:1px solid #bbb}
.pass .cols p{break-inside:avoid}
.ph{break-after:avoid}
.pass .lab{font-size:9pt;font-weight:700;color:#1f4e8c;margin-bottom:2px}
.pass p{margin:0 0 3.5px;font-size:11.5pt;line-height:1.75;display:flex;gap:6px}
.pass .tx{flex:1}
.pass .sp{flex:none;width:var(--sw);font-weight:700;color:#1f4e8c;font-size:9.5pt}
.ul{text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:3px;font-weight:700}
.no{font-size:8pt;font-weight:700;vertical-align:super;color:#c0392b;font-family:"BIZ"}
.bl{display:inline-block;min-width:22mm;text-align:center;border-bottom:1.5px solid #222;font-weight:700;font-family:"BIZ"}
.scr{font-weight:700;background:#f3f3f3;border-radius:4px;padding:0 3px}
.q{break-inside:avoid;margin:0 0 7px}
.qh{display:flex;gap:8px;align-items:baseline;margin-bottom:2px}
.qn{background:#1f4e8c;color:#fff;font-weight:700;border-radius:5px;padding:0 9px;font-size:10.5pt;white-space:nowrap}
.qt{font-weight:700;font-size:10.5pt}
.kind{font-size:8.5pt;color:#fff;background:#c55a11;border-radius:4px;padding:0 6px;white-space:nowrap}
.mk{font-size:1px;color:#fff;letter-spacing:0}
.it{display:flex;gap:6px;align-items:flex-end;margin:3px 0 0 6px;font-size:10.5pt}
.it .k{white-space:nowrap;font-weight:700}
.it .ln{flex:1;border-bottom:1px solid #555;min-height:8.5mm}
.it2{margin:4px 0 0 6px;font-size:10.5pt}
.it2 .ln{border-bottom:1px solid #555;height:9mm;margin-top:1px}
.it2 .ja{color:#444;font-size:9.5pt}
.box{border:1px dashed #555;border-radius:5px;padding:3px 10px;margin:3px 0 2px 6px;font-size:10.5pt;font-weight:700}
.chs{margin-left:1.2em;font-size:10.5pt}
.chs span{display:inline-block;margin-right:1.4em}
.ans1{display:inline-block;border:1.2px solid #555;width:11mm;height:9mm;flex:none;border-radius:3px}
.kq{display:flex;gap:8px;align-items:center;margin:5px 0 0 6px;font-size:10.5pt;break-inside:avoid}
table.rg{border-collapse:collapse;width:100%;font-size:10.5pt}
table.rg td{border:1px solid #777;padding:3px 8px;height:8.6mm}
table.rg td.n{width:9mm;text-align:center;color:#555}
table.rg td.e{width:47%;font-weight:700}
/* ---- 解答・解説 ---- */
.ansbook{break-before:page}
.ah{background:#c0392b;color:#fff;font-weight:700;font-size:14pt;border-radius:6px;padding:5px 12px;margin-bottom:6px}
.aph{background:#2f6db5;color:#fff;font-weight:700;border-radius:6px;padding:2px 12px;margin:8px 0 5px;font-size:11.5pt}
.a{break-inside:avoid;border:1px solid #c9d6e8;border-radius:7px;padding:5px 9px 6px;margin-bottom:6px}
.a .hd{display:flex;gap:8px;align-items:baseline;margin-bottom:3px}
.re{background:#efefef;border-radius:5px;padding:3px 8px;font-size:9.5pt;color:#333;margin-bottom:4px}
.re b.t{color:#555;font-size:8.5pt;margin-right:4px}
.ans{font-weight:700;color:#c0392b;font-size:11.5pt}
.ans .lb{display:inline-block;background:#c0392b;color:#fff;border-radius:4px;padding:0 6px;font-size:9pt;margin-right:6px;font-family:"BIZ"}
.st{display:flex;gap:6px;margin-top:3px;font-size:10pt;align-items:baseline}
.st .s{background:#1f4e8c;color:#fff;border-radius:4px;font-size:8.5pt;padding:0 6px;white-space:nowrap;font-weight:700}
.st .b{flex:1}
.ja{color:#444}
mark{background:#fff3a6;padding:0 2px}
.cks{display:flex;flex-wrap:wrap;gap:3px 2px;align-items:flex-start;margin:2px 0}
.ck{display:inline-flex;flex-direction:column;align-items:center;border-radius:5px;padding:1px 7px 2px;border:1.5px solid;font-weight:700;font-size:10.5pt;background:#fff}
.ck small{font-size:7.5pt;font-weight:400;color:#333;font-family:"BIZ"}
.ar{color:#2f6db5;font-weight:700;align-self:center;padding:0 1px}
.c0{border-color:#2563eb;color:#1e40af}.c1{border-color:#dc2626;color:#991b1b}.c2{border-color:#16a34a;color:#166534}.c3{border-color:#9333ea;color:#6b21a8}.c4{border-color:#ea580c;color:#9a3412}
.tip{background:#fff7e0;border-left:4px solid #f0b400;border-radius:4px;padding:2px 8px;font-size:9.5pt;margin-top:3px}
ruby{ruby-align:center}
rt{font-size:6.3pt;color:#555;font-family:"BIZ";font-weight:400}
.two{display:grid;grid-template-columns:1fr 1fr;gap:5px 8px}
.two .a{margin-bottom:0}
table.ra{border-collapse:collapse;width:100%;font-size:10pt}
table.ra td{border:1px solid #999;padding:2px 7px}
table.ra td.m{color:#c0392b;font-weight:700}
table.ra td.k{font-size:8.5pt;color:#444}
.foot{font-size:8pt;color:#666;margin-top:6px}
"""


ruby = mkdrill.ruby


def shuf(ws, rnd):
    for _ in range(20):
        o = ws[:]
        rnd.shuffle(o)
        if o != ws:
            return o
    return ws[::-1]


def plan(D, P, rnd):
    """本文のどの文に、下線（指示語）・〔 〕（並べかえ）・（ ）（連語）を入れるかを決める。"""
    by = lambda arr: {k: [x for x in arr if x["si"] == k] for k in set(x["si"] for x in arr)}
    sh, na, re_ = by(P["shiji"]), by(P["narabe"]), by([r for r in P["rengo"] if mkdrill.cloze_ok(P["sens"][r["si"]], r)])
    S, N, R = [], [], []
    marks = {}
    for s in P["sens"]:
        i = s["i"]
        ops = []
        if i in sh:
            for x in sh[i]:
                S.append(x); ops.append(("u", x["pos"], len(S)))
            for r in re_.get(i, []):
                if len(R) < 5 and all(r["pos"][1] <= o[1][0] or r["pos"][0] >= o[1][1] for o in ops):
                    R.append(r); ops.append(("b", r["pos"], len(R))); break
        elif i in na and len(N) < 3 and mkdrill.narabe_words(na[i][0], s):
            pre, ws, post, roles = mkdrill.narabe_words(na[i][0], s)
            x = dict(na[i][0], pre_=pre, ws=ws, post_=post, roles=roles, mix=shuf(ws, rnd))
            N.append(x); ops.append(("n", None, len(N)))
        elif i in re_ and len(R) < 5:
            r = re_[i][0]
            R.append(r); ops.append(("b", r["pos"], len(R)))
        marks[i] = ops
    return S, N, R, marks


def sent_html(s, ops, N):
    en = s["en"]
    nar = [o for o in ops if o[0] == "n"]
    if nar:
        x = N[nar[0][2] - 1]
        return (E(x["pre_"]) + " " if x["pre_"] else "") + '<span class="scr">〔 ' + " / ".join(E(w) for w in x["mix"]) + ' 〕</span><span class="no">(' + ABC[nar[0][2] - 1] + ")</span>" + \
               (("" if x["post_"][:1] in ".,!?" else " ") + E(x["post_"]) if x["post_"] else "")
    out, last = "", 0
    for o in sorted([o for o in ops if o[1]], key=lambda o: o[1][0]):
        out += E(en[last:o[1][0]])
        if o[0] == "u":
            out += '<span class="ul">' + E(en[o[1][0]:o[1][1]]) + '</span><span class="no">' + CIRC[o[2] - 1] + "</span>"
        else:
            out += '<span class="bl">（ ' + KANA[o[2] - 1] + " ）</span>"
        last = o[1][1]
    return out + E(en[last:])


def build(key, only=None):
    """only＝Part の番号（parts.codes の番号）。なしなら Unit まるごと。"""
    D, J, _ = mkdrill.build(key)
    unit = "Unit"
    km = J["kana"]
    rnd = random.Random(11)
    hits_all = [r["hit"] for P in D["parts"] for r in P["rengo"] if r.get("hit") and len(r["hit"].split()) >= 2]
    if only is not None:
        P, c = next(x for x in parts.codes(D) if x[1] == only)
        J["words"] = [w for w in J["words"] if P["n"] in w["p"]]
        P["n"], unit = 1, "Part"
        D.update(parts=[P], full="%s %s" % (D["book"], parts.unit_code(D, c)), pages="教科書" + P["pg"].rstrip("〜～"), id="%s-%d" % (D["id"], c))
    Q, A = [], []          # 問題の HTML、解説の HTML
    g = "中%d" % D["grade"]
    title = "%s 教科書本文 問題プリント" % D["full"]
    Q.append('<div class="top"><div class="t"><h1>%s 英語｜%s</h1><small>教科書本文 問題プリント（指示語・並べかえ・連語・英問英答・内容理解・文法）%s</small></div>'
             '<div class="nm"><div>　　年　　組　　番</div><div>名前</div></div></div>' % (g, E(D["full"]), "　" + E(D["pages"]) if D["pages"] else ""))
    Q.append('<div class="how">使い方　① 教科書を見ないで解く → ② 解答・解説で丸つけ → ③ まちがえた問題は、本文を音読してからもう一度。Gトレの「本文チェッカー」（タブレット）でも同じ範囲を1問ずつ練習できます。</div>')
    A.append('<div class="ah">解答・解説　%s 英語｜%s 教科書本文</div>' % (g, E(D["full"])))
    for P in D["parts"]:
        d = P["n"]
        S, N, R, marks = plan(D, P, rnd)
        q = ['<section class="part%s"><div class="ph"><span>%s　%s</span><small>教科書 %s</small></div>' % (" first" if d == 1 else "", E(P["name"]), E(P["sub"]), E(P["pg"]))]
        a = ['<div class="aph">%s　%s</div>' % (E(P["name"]), E(P["sub"]))]
        hassp = any(s["sp"] for s in P["sens"])
        sw = max([len(s["sp"]) for s in P["sens"]] + [1]) * 0.62 + 0.8
        q.append('<div class="pass" style="--sw:%.1fem"><div class="lab">本文　次の英文を読んで、あとの問いに答えなさい。</div>' % sw)
        two = len(P["sens"]) >= 10 and sum(len(s["en"]) for s in P["sens"]) / len(P["sens"]) <= 42
        q.append('<div class="%s">' % ("cols" if two else "one"))
        for s in P["sens"]:
            q.append('<p class="en%s">%s<span class="tx">%s</span></p>' % ("" if hassp else " nosp", ('<span class="sp">%s</span>' % E(s["sp"])) if hassp else "", sent_html(s, marks[s["i"]], N)))
        q.append("</div>")
        q.append("</div>")
        n = 0
        def head(kind, text):
            nonlocal n
            n += 1
            return ('<div class="qh"><span class="qn">問%d<span class="mk">§Q%d-%d§</span></span><span class="kind">%s</span><span class="qt">%s</span></div>' % (n, d, n, kind, text),
                    '<div class="hd"><span class="qn">問%d<span class="mk">§A%d-%d§</span></span><span class="kind">%s</span></div>' % (n, d, n, kind))
        sen = lambda i: P["sens"][i]
        # ---- 指示語 ----
        if S:
            hq, ha = head("指示語", "下線部 %s が指すものを、日本語または英語で答えなさい。" % ("①" if len(S) == 1 else "①〜" + CIRC[len(S) - 1]))
            q.append('<div class="q">' + hq + "".join('<div class="it"><span class="k">%s <span class="en">%s</span> ＝</span><span class="ln"></span></div>' % (CIRC[i], E(x["word"])) for i, x in enumerate(S)) + "</div>")
            for i, x in enumerate(S):
                s, bf = sen(x["si"]), mkdrill.before(P, x)
                a.append('<div class="a">' + (ha if i == 0 else "") +
                         '<div class="re"><b class="t">問題</b>下線部%s <span class="en">%s<span class="ul">%s</span>%s</span></div>' % (CIRC[i], E(s["en"][:x["pos"][0]]), E(x["word"]), E(s["en"][x["pos"][1]:])) +
                         '<div class="ans"><span class="lb">答え</span>%s <span class="en">%s</span> ＝ %s</div>' % (CIRC[i], E(x["word"]), E(x["ans"])) +
                         ('<div class="st"><span class="s">STEP1</span><span class="b">%sを読む：<mark class="en">%s</mark><br><span class="ja">（%s）</span></span></div>' % (bf[2], E(bf[0]), E(bf[1])) if bf else "") +
                         '<div class="st"><span class="s">STEP%d</span><span class="b">「%s」に答えを入れて読む → 意味が通る。<span class="ja">（%s）</span></span></div>' % (2 if bf else 1, E(x["word"]), E(s["ja"])) + "</div>")
        # ---- 連語 ----
        if R:
            hq, ha = head("連語", "（ ア ）%s に入る語句を、下の □ から選んで書きなさい。" % ("" if len(R) == 1 else "〜（ " + KANA[len(R) - 1] + " ）"))
            mine = [r["hit"] for r in R]
            extra = [h for h in dict.fromkeys(hits_all) if h.lower() not in [m.lower() for m in mine] and not any(h.lower() in sen(r["si"])["en"].lower() for r in R)]
            rnd.shuffle(extra)
            pool = [mkdrill.lowfirst(w) for w in mine + extra[:2]]
            pool = sorted(set(pool), key=lambda w: w.lower())
            q.append('<div class="q">' + hq + '<div class="box en">' + "　／　".join(E(w) for w in pool) + "</div>" +
                     '<div class="two" style="grid-template-columns:1fr 1fr 1fr">' + "".join('<div class="it"><span class="k">%s</span><span class="ln"></span></div>' % KANA[i] for i in range(len(R))) + "</div>" +
                     ('<div class="foot">※ 文のはじめに来る語句も小文字で書いてあります。□ の語句は全部使うとはかぎりません。</div>') + "</div>")
            for i, r in enumerate(R):
                s = sen(r["si"])
                a.append('<div class="a">' + (ha if i == 0 else "") +
                         '<div class="re"><b class="t">問題</b>（ %s ） <span class="en">%s<b>（　　）</b>%s</span></div>' % (KANA[i], E(s["en"][:r["pos"][0]]), E(s["en"][r["pos"][1]:])) +
                         '<div class="ans"><span class="lb">答え</span>%s <span class="en">%s</span></div>' % (KANA[i], E(mkdrill.lowfirst(r["hit"]) if r["pos"][0] == 0 else r["hit"])) +
                         '<div class="st"><span class="s">連語</span><span class="b"><b class="en">%s</b>%s ＝ <b>%s</b>%s</span></div>' % (E(r["e"]), ("（" + E(r["k"]) + "）") if r["k"] else "", E(r["m"]), ("<br>" + E(r["note"])) if r["note"] else "") +
                         '<div class="st"><span class="s">本文</span><span class="b">%s<br><span class="ja">（%s）</span></span></div>' % (ruby(s["en"], s["kw"], km), E(s["ja"])) + "</div>")
        # ---- 並べかえ ----
        if N:
            hq, ha = head("並べかえ", "〔 〕(A)%s の語句を、意味が通るように並べかえて書きなさい。" % ("" if len(N) == 1 else "〜(" + ABC[len(N) - 1] + ")"))
            q.append('<div class="q">' + hq + "".join('<div class="it2"><span class="k"><b>(%s)</b></span> <span class="ja">%s</span><div class="ln"></div></div>' % (ABC[i], E(sen(x["si"])["ja"])) for i, x in enumerate(N)) + "</div>")
            for i, x in enumerate(N):
                s = sen(x["si"])
                cards = '<span class="ar">→</span>'.join('<span class="ck c%d en">%s<small>%s</small></span>' % (k % 5, E(c[0]), E(c[1])) for k, c in enumerate(x["roles"]))
                a.append('<div class="a">' + (ha if i == 0 else "") +
                         '<div class="re"><b class="t">問題</b>(%s) <span class="en">%s〔 %s 〕%s</span>　<span class="ja">%s</span></div>' % (ABC[i], E(x["pre_"] + " " if x["pre_"] else ""), E(" / ".join(x["mix"])), E(x["post_"]), E(s["ja"])) +
                         '<div class="ans"><span class="lb">答え</span>(%s) <span class="en">%s</span></div>' % (ABC[i], E(s["en"])) +
                         '<div class="st"><span class="s">STEP1</span><span class="b">かたまりの役わり（下の小さい字）を見て、この順にならべる。<div class="cks">%s</div></span></div>' % cards +
                         '<div class="st"><span class="s">STEP2</span><span class="b">できた文を読む：%s<br><span class="ja">（%s）</span></span></div>' % (ruby(s["en"], s["kw"], km), E(s["ja"])) +
                         ('<div class="tip">%s</div>' % E(x["note"]) if x["note"] else "") + "</div>")
        # ---- 英問英答 ----
        if P["qa"]:
            hq, ha = head("英問英答", "本文の内容に合うように、次の質問に英語で答えなさい。")
            q.append('<div class="q">' + hq + "".join('<div class="it2"><span class="k"><b>(%d)</b></span> <span class="en">%s</span><div class="ln"></div></div>' % (i + 1, E(x["q"])) for i, x in enumerate(P["qa"])) + "</div>")
            for i, x in enumerate(P["qa"]):
                s = sen(x["si"])
                ev = [s] + ([sen(x["si"] + 1)] if s["en"].rstrip().endswith("?") and x["si"] + 1 < len(P["sens"]) else [])
                a.append('<div class="a">' + (ha if i == 0 else "") +
                         '<div class="re"><b class="t">問題</b>(%d) <span class="en">%s</span></div>' % (i + 1, E(x["q"])) +
                         '<div class="ans"><span class="lb">答え</span>(%d) %s</div>' % (i + 1, ruby(x["a"], None, km)) +
                         '<div class="st"><span class="s">STEP1</span><span class="b">%s</span></div>' % mkdrill.qhint(x["q"]) +
                         '<div class="st"><span class="s">STEP2</span><span class="b">本文で答えを探す：%s</span></div>' % " ".join('<mark class="en">%s</mark><span class="ja">（%s）</span>' % (E(v["en"]), E(v["ja"])) for v in ev) +
                         '<div class="st"><span class="s">STEP3</span><span class="b">答えの文は「主語 → 動詞」の順。人や物の名前は he / she / it / they にかえてよい。%s</span></div>' % E(x.get("note") or "") + "</div>")
        # ---- 内容理解 ----
        if P["nq"]:
            hq, ha = head("内容理解", "本文の内容について、次の質問に日本語で答えなさい。")
            q.append('<div class="q">' + hq + "".join('<div class="it2"><span class="k"><b>(%d)</b></span> %s<div class="ln"></div></div>' % (i + 1, E(x["q"])) for i, x in enumerate(P["nq"])) + "</div>")
            for i, x in enumerate(P["nq"]):
                s = sen(x["si"])
                a.append('<div class="a">' + (ha if i == 0 else "") +
                         '<div class="re"><b class="t">問題</b>(%d) %s</div>' % (i + 1, E(x["q"])) +
                         '<div class="ans"><span class="lb">答え</span>(%d) %s</div>' % (i + 1, E(x["ans"])) +
                         '<div class="st"><span class="s">根拠</span><span class="b"><mark class="en">%s</mark><br><span class="ja">（%s）</span></span></div>' % (E(s["en"]), E(s["ja"])) + "</div>")
        q.append("</section>")
        Q += q; A += a
    # ---- 基本文・連語チェック（最後のページ） ----
    dn = len(D["parts"]) + 1
    K = [x for P in D["parts"] for x in P["kihon"] if x.get("blank")]
    rg = [w for w in J["words"] if w["t"] == "連語" and not re.search(r"[ぁ-ん一-龥]", w["e"])][:20]
    Q.append('<section class="part last"><div class="ph"><span>基本文・連語チェック</span><small>この%sの基本文 %d文・連語 %d個</small></div>' % (unit, len(K), len(rg)))
    A.append('<div class="aph">基本文・連語チェック</div>')
    n = 0
    if K:
        n += 1
        body, keys = "", []
        for i, x in enumerate(K):
            ch = [x["blank"]] + x["ds"]
            order = list(range(4)); rnd.shuffle(order)
            keys.append((order.index(0), [ch[o] for o in order]))
            body += '<div class="kq"><span class="ans1"></span><div><b>(%d)</b> <span class="en">%s<b>（　　）</b>%s</span>　<span class="ja">%s</span><div class="chs en">%s</div></div></div>' % (
                i + 1, E(x["en"][:x["pos"][0]]), E(x["en"][x["pos"][1]:]), E(x["ja"]), "".join("<span>%s %s</span>" % (KANA[k], E(ch[o])) for k, o in enumerate(order)))
        Q.append('<div class="q" style="break-inside:auto"><div class="qh"><span class="qn">問%d<span class="mk">§Q%d-%d§</span></span><span class="kind">文法</span><span class="qt">基本文の（　　）に入る語句を選び、記号を □ に書きなさい。</span></div>%s</div>' % (n, dn, n, body))
        for i, x in enumerate(K):
            ai, chs = keys[i]
            A.append('<div class="a">' + ('<div class="hd"><span class="qn">問%d<span class="mk">§A%d-%d§</span></span><span class="kind">文法</span></div>' % (n, dn, n) if i == 0 else "") +
                     '<div class="re"><b class="t">問題</b>(%d) <span class="en">%s<b>（　　）</b>%s</span>　%s</div>' % (i + 1, E(x["en"][:x["pos"][0]]), E(x["en"][x["pos"][1]:]), "　".join("%s %s" % (KANA[k], E(c)) for k, c in enumerate(chs))) +
                     '<div class="ans"><span class="lb">答え</span>(%d) %s <span class="en">%s</span></div>' % (i + 1, KANA[ai], E(x["blank"])) +
                     '<div class="st"><span class="s">わけ</span><span class="b">%s</span></div>' % E(x["why"]) +
                     '<div class="st"><span class="s">基本文</span><span class="b">%s<br><span class="ja">（%s）</span></span></div>' % (ruby(x["en"], None, km), E(x["ja"])) + "</div>")
    if rg:
        n += 1
        half = (len(rg) + 1) // 2
        tb = lambda rows, off: '<table class="rg">' + "".join('<tr><td class="n">%d</td><td class="e en">%s</td><td></td></tr>' % (off + i + 1, E(w["e"])) for i, w in enumerate(rows)) + "</table>"
        Q.append('<div class="q"><div class="qh"><span class="qn">問%d<span class="mk">§Q%d-%d§</span></span><span class="kind">連語</span><span class="qt">次の連語・熟語の意味を、日本語で書きなさい。</span></div><div class="two">%s%s</div></div>' % (n, dn, n, tb(rg[:half], 0), tb(rg[half:], half)))
        A.append('<div class="a"><div class="hd"><span class="qn">問%d<span class="mk">§A%d-%d§</span></span><span class="kind">連語</span></div>' % (n, dn, n))
        A.append('<table class="ra">' + "".join('<tr><td style="width:8mm;text-align:center">%d</td><td class="en" style="font-weight:700">%s</td><td class="k">%s</td><td class="m">%s</td></tr>' % (i + 1, E(w["e"]), E(w["k"]), E(w["m"])) for i, w in enumerate(rg)) + "</table>")
        A.append('<div class="tip">赤い意味をかくして言えるか確かめよう。読みはカタカナを見ながら声に出す。</div></div>')
    Q.append("</section>")
    doc = "<!doctype html><html lang='ja'><head><meta charset='utf-8'><title>%s</title><style>%s</style></head><body>%s<div class='ansbook'>%s</div></body></html>" % (
        E(title), CSS, "".join(Q), "".join(A))
    return D, title, doc


def render(key, only=None):
    import pymupdf
    D, title, doc = build(key, only)
    if only is not None:
        key = "%s-%d" % (key, only)
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    hp = os.path.join(HERE, "out", D["id"] + ".html")
    open(hp, "w", encoding="utf-8").write(doc)
    base = "english-honbun-%s-mondai" % key
    whole = os.path.join(MAT, base + ".pdf")
    foot = "学習空間 深谷上柴教室｜%s" % title
    subprocess.check_call(["node", os.path.join(HERE, "render.js"), hp, whole, foot], cwd="/home/claude/build")
    pdf = pymupdf.open(whole)
    if only is not None:                   # 解説の最後のページがほとんど空になるときは、解説だけ少し小さくしてページを減らす
        for z in (0.96, 0.93):
            n0 = len(pdf)
            open(hp, "w", encoding="utf-8").write(doc.replace("<div class='ansbook'>", "<div class='ansbook' style='zoom:%s'>" % z))
            subprocess.check_call(["node", os.path.join(HERE, "render.js"), hp, whole + ".tmp", foot], cwd="/home/claude/build")
            if len(pymupdf.open(whole + ".tmp")) < n0:
                os.replace(whole + ".tmp", whole)
                pdf = pymupdf.open(whole)
                break
            os.remove(whole + ".tmp")
    # 解答・解説のはじまりのページ
    first_a = next(i for i, p in enumerate(pdf) if p.search_for("§A1-1§"))
    out = {}
    for tag, rng in (("Q", (0, first_a - 1)), ("A", (first_a, len(pdf) - 1))):
        part = pymupdf.open()
        part.insert_pdf(pdf, from_page=rng[0], to_page=rng[1])
        fn = os.path.join(MAT, "%s-%s.pdf" % (base, tag))
        part.save(fn, garbage=4, deflate=True)
        marks, nav = [], []
        for pi, p in enumerate(part):
            for m in re.finditer(r"§%s(\d+)-(\d+)§" % tag, p.get_text()):
                d, n = int(m.group(1)), int(m.group(2))
                r = p.search_for(m.group(0))
                if not r:
                    continue
                y = round(max(0, (r[0].y0 - 14)) / p.rect.height, 4)
                lab = ("まとめ 問%d" % n if d > len(D["parts"]) else D["parts"][d - 1]["name"].replace("Read and Think", "R&T").replace("Part ", "P").replace("Daily Life", "DL")[:6] + " 問%d" % n)
                marks.append([pi + 1, y, d, n]); nav.append([pi + 1, y, d, n, lab])
        marks.sort(key=lambda m: (m[2], m[3])); nav.sort(key=lambda m: (m[2], m[3]))
        json.dump(dict(keep=True, marks=marks, nav=nav), open(fn[:-4] + ".daimon.json", "w", encoding="utf-8"), ensure_ascii=False)
        out[tag] = (len(part), [(m[2], m[3]) for m in marks])
    if out["Q"][1] != out["A"][1]:
        print("  ⚠ 問題と解説で番号が合わない", key, set(out["Q"][1]) ^ set(out["A"][1]))
    sets = dict(sets=[dict(key="Q", name="問題", desc="問題プリント（本文つき）", file=base + "-Q.pdf", pages=out["Q"][0], print=True),
                      dict(key="A", name="解答・解説", desc="解答・解説（問題文つき）", file=base + "-A.pdf", pages=out["A"][0], print=True, of="Q")])
    json.dump(sets, open(os.path.join(MAT, base + ".sets.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(D["id"], "全", len(pdf), "ページ（問題", out["Q"][0], "＋解説", out["A"][0], "）問", len(out["Q"][1]))


if __name__ == "__main__":
    ks = [a for a in sys.argv[1:] if a != "--parts"] or model.KEYS
    for k in ks:
        if "--parts" in sys.argv:
            for _, c in parts.codes(model.load(k)):
                render(k, c)
        else:
            render(k)
