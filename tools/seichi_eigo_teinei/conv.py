# -*- coding: utf-8 -*-
"""r6 の部品データ → 「とてもていねいな解説」（公立 英語とてもていねいな解説 と同じ形）
1問：問題 → この問題でやること → 使う道具 → 最初の一手 → ステップ（1つずつ） → 答え → ここで間違える"""
import re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "nyushi_eigo_teinei"))
import tk
from tk import qhead, mondai, yaru, dougu, first, step, kotae, machi, pmap, wg as _wg, tiles, dt
import shim
from shim import pieces, REG

LET = "ABCDEFGH"


def clean(s):
    """r6 の書き方 → tk の書き方（[[n:…]] → [[…]]）"""
    s = re.sub(r"\[\[\d+:", "[[", s or "")
    return s


def R(s):
    """中に部品の印があれば表示（ほかの部品の中に入っているもの）"""
    s = s or ""
    out = ""
    for kind, a, k in pieces(s):
        out += render(kind, a, k)
    return out


def M(s):
    return tk.mk(clean(R(s)))


# ---------- 小さい部品の表示 ----------
def r_CH(*opts):
    return "<br><span class='choices'>" + "".join(f"<span>{M(o)}</span>" for o in opts) + "</span>"


def r_chunks(parts):
    return tiles([(clean(R(e)), clean(R(j)), c) for e, j, c in parts])


def r_order_fig(cells):
    return tiles([(clean(R(e)), clean(R(j)), (4 if "{{" in e else c), f"{i}番目") for i, (e, j, c) in enumerate(cells, 1)])


def r_tbl(head, rows, widths=None):
    return dt([clean(R(h)) for h in head], [[clean(R(str(c))) for c in r] for r in rows])


def r_flow(*items):
    o = '<div class="flow">'
    for i, t in enumerate(items):
        if i:
            o += '<span class="ar">→</span>'
        o += f'<span class="bx">{M(t)}</span>'
    return o + "</div>"


def r_link(n, rows, cap=""):
    o = '<div class="lk">'
    for r in rows:
        a = r[4] if len(r) > 4 else "＝"
        lb1 = r[5] if len(r) > 5 else "問題の言葉"
        lb2 = r[6] if len(r) > 6 else "本文の言葉"
        o += (f'<div class="row"><span class="ph p1"><span class="lb">{lb1}</span><span class="e">{M(r[0])}</span><span class="j">{M(r[1])}</span></span>'
              f'<span class="ar">{a}</span><span class="ph p2"><span class="lb">{lb2}</span><span class="e">{M(r[2])}</span><span class="j">{M(r[3])}</span></span></div>')
    return o + "</div>"


def r_note(t):
    return f'<div class="small">{M(t)}</div>'


def r_bub(t):
    return f'<div class="bub2"><b>ポイント</b>　{M(t)}</div>'


def r_steps(items, cap=""):
    o = '<ol class="sl2">'
    for it in items:
        t, fig = (it if isinstance(it, tuple) else (it, None))
        o += f"<li>{M(t)}{R(fig) if fig else ''}</li>"
    return o + "</ol>"


def r_kata(frames, exs=(), cap="この形で書ける（型）", note=""):
    o = f'<div class="kata2"><div class="h">{cap}</div>'
    for fr in frames:
        fr = re.sub(r"___(.*?)___", r'<span class="bl">\1</span>', fr)
        o += f'<div class="fr">{M(fr)}</div>'
    for e, j in exs:
        o += f'<div>{M(e)}　<span class="small">{M(j)}</span></div>'
    if note:
        o += f'<div class="small">{M(note)}</div>'
    return o + "</div>"


def r_raw(s):
    return tk.mk(clean(s))


def r_words(ws, title="この大問の単語"):
    half = (len(ws) + 1) // 2
    L, Rr = ws[:half], ws[half:]
    b = ""
    for i in range(half):
        l = L[i]
        r = Rr[i] if i < len(Rr) else ("", "", "")
        b += (f'<tr><td class="e">{M(l[0])}</td><td class="k">{l[1]}</td><td>{M(l[2])}</td><td class="sp"></td>'
              f'<td class="e">{M(r[0])}</td><td class="k">{r[1]}</td><td>{M(r[2])}</td></tr>')
    return f'<div class="words2"><div class="h">{title}（読み方つき）</div><table>{b}</table></div>'


TAGX = {"合う": ("t-ok", "形も意味も合う"), "同じ音": ("t-ok", "同じ音"), "音がちがう": ("t-none", "音がちがう"), "会話": ("t-ok", "会話がつながる"),
        "形が合わない": ("t-rev", "形が合わない"), "意味が合わない": ("t-part", "意味が合わない"), "話に合わない": ("t-none", "話がつながらない"),
        "全体": ("t-ok", "全体の内容"), "順": ("t-ok", "順番が合う")}
tk.TAG.update(TAGX)


def r_ox(rows, head=None):
    b = ""
    for r in rows:
        s, t, m, why, w = r[0], clean(R(r[1])), r[2], r[3], clean(R(r[4]))
        hl = r[5] if len(r) > 5 else (m == "○")
        c, lab = tk.TAG.get(why, ("t-none", why))
        b += (f'<tr{" class=o" if hl else ""}><td class="s">{s}</td><td>{tk.mk(t)}</td>'
              f'<td class="m{"" if m == "○" else " x"}">{m}</td><td class="w"><span class="tagx {c}">{lab}</span>{tk.mk(w)}</td></tr>')
    pk = any(len(r) > 5 and r[5] != (r[2] == "○") for r in rows)
    cap = "<p class='small' style='margin:0'>「当てはまらない」問題：本文と合う（○）ものを消して、<b>残った×が答え</b>（色の行）。</p>" if pk else ""
    return f'{cap}<table class="ox">{b}</table>'


def render(kind, a, k):
    f = globals().get("r_" + kind)
    if f:
        return f(*a, **k)
    if kind in ("prob", "askline", "hint", "pre", "touan"):
        return M(a[-1] if kind == "touan" else a[0])
    if kind == "ans":
        return M(a[0])
    if kind == "miss":
        return M(a[0])
    if kind == "gen":
        return "".join(f"<p>✗ {M(x)} → ○ {M(y)}　<span class='small'>{M(z)}</span></p>" for x, y, z in a[0])
    if kind == "grp":
        return "".join(R(x) for x in a)
    return ""


# ---------- 本文（passage）を読む ----------
def read_passage(s):
    """passage の印 → [段落: {'t': 題, 'sents': [(en, ja, spk)]}]"""
    paras = []
    for kind, a, k in pieces(s):
        if kind == "para":
            paras.append({"t": a[0], "sents": []})
        elif kind == "sl":
            if not paras:
                paras.append({"t": "", "sents": []})
            paras[-1]["sents"].append((a[0], a[1], k.get("spk") or (a[3] if len(a) > 3 else None)))
    return paras


def sent_wg(en, ja, n, spk=None):
    """sl の1文 → wg（問 n の根拠のかたまりを赤、ほかの問の印は消す）"""
    es = [x.strip() for x in en.split(" / ")]
    js = [x.strip() for x in ja.split(" / ")]
    if len(es) != len(js):
        es, js = [" ".join(es)], [" ".join(js)]
    # [[n: … ]] が / をまたぐので、かたまりごとに「中にいるか」をたどる
    cur = None
    E, J = [], []
    for e, j in zip(es, js):
        tag = cur
        mm = re.findall(r"\[\[(\d+):", e)
        if mm:
            tag = int(mm[0])
        opened = e.count("[[") > e.count("]]")
        closed = e.count("]]") > e.count("[[")
        hit = (tag == n) or (cur == n)
        txt = re.sub(r"\[\[(\d+:)?|\]\]", "", e)
        txt = re.sub(r"\{\{|\}\}", "", txt).replace("|", "／")
        E.append(("!" if hit else "") + txt)
        J.append(re.sub(r"\[\[(\d+:)?|\]\]|\{\{|\}\}", "", j).replace("|", "／"))
        if opened:
            cur = int(mm[-1]) if mm else -1
        elif closed:
            cur = None
    return _wg("|".join(E), "|".join(J), spk=spk)


def find_sents(paras, n):
    """問 n の印 [[n: がある文と段落の番号"""
    hits = []
    for pi, p in enumerate(paras):
        for si, (en, ja, spk) in enumerate(p["sents"]):
            if re.search(r"\[\[%d:" % n, en):
                hits.append((pi, si))
    return hits


def para_rows(paras):
    rows = []
    for i, p in enumerate(paras):
        t = p["t"]
        m = re.match(r"(第\d+段落|\S+?)[：:](.*)", t)
        if m:
            rows.append((m.group(1), m.group(2)))
        else:
            rows.append((f"{i + 1}", t))
    return rows


# ---------- 問題の種類 ----------
def dtype(title):
    for k, w in [("oto", "発音|アクセント|強く読む"), ("tekigo", "適語"), ("kakikae", "書きかえ"), ("kaiwa", "会話"), ("narabe", "並べかえ"), ("chobun", "長文")]:
        if re.search(w, title):
            return k
    return "chobun"


FIRST = {
    "oto": ("問題の語の下線部を、小さく声に出して読む。見る所：{h}", "先に「どんな音か」を1つ決めると、あとは同じ音の語をさがすだけになる。"),
    "aku": ("4つの語を1語ずつ、<b>どこを強く読むか</b>に気をつけて声に出す。見る所：{h}", "強く読む所は、声に出すと一番大きく・長くなる。目で見るだけだとまちがえる。"),
    "tekigo": ("（　）の<b>前と後ろの語</b>に線を引く。見る所：{h}", "答えの手がかりは（　）のすぐ近くにある。文全部を訳さなくていい。"),
    "kakikae": ("上の文と下の文をならべて、<b>ちがう所</b>に線を引く。見る所：{h}", "2つの文は同じ意味。形が変わった所だけ考えればよい。"),
    "kaiwa": ("（　）の<b>すぐあとの返事</b>を先に読む。見る所：{h}", "返事（Yes・No・Me too など）を見ると、（　）で何を言ったかがわかる。"),
    "narabe": ("日本文から「<b>だれが</b>」「<b>どうする</b>」を先に決める。使う形：{h}", "英語は「だれが → どうする → 何を」の順。骨組みが決まれば、残りはあとにつなぐだけ。"),
    "chobun": ("問題を読んで、本文で<b>さがす言葉</b>を決める。見る所：{h}", "答えは、その言葉がある1〜2文に書いてある。全部読まなくていい。"),
}
STARS = {"oto": 2, "aku": 2, "tekigo": 3, "kakikae": 2, "kaiwa": 3, "narabe": 2, "chobun": 3}


def ans_word(a):
    """'③　was' → 'was'"""
    m = re.match(r"^[①-⑨⑩]\s*[　 ]\s*(.+)$", a.strip())
    return m.group(1).strip() if m else None


def fill(problem_text, word):
    """問題文の（　）に答えを赤で入れる（選択肢の行は除く）"""
    t = re.split(r"<br>\s*(?=[①-⑨])|\x02", problem_text)[0]
    t = re.sub(r"\(\s*[　 ]?\s*\)|（\s*[　 ]?\s*）", f"<span class='r'>{word}</span>", t, count=1)
    return f"<div class='filled'>{M(t)}</div>"


def build_card(reg, ctx):
    kind, a, k = reg
    n, ttl, body = a[0], a[1], a[2]
    ck = k.get("ck")
    P = {}
    order = []
    for pk, pa, pkw in pieces(body):
        order.append((pk, pa, pkw))
        P.setdefault(pk, []).append((pa, pkw))
    typ = ctx["typ"]
    if typ == "oto" and re.search("アクセント|強く", ctx["title"]):
        typ = "aku"
    X = ctx["X"]
    ask = ctx["ask"].get(n, ("", ""))
    hint = ask[1] or ""
    is_narabe = "order_fig" in P
    is_cq = (not ck) and "link" in P and not is_narabe
    o = qhead(f"大問{X} ({n})", M(ttl), "", first=ctx.get("firstq", False))
    prob_t = P["prob"][0][0][0] if "prob" in P else ""
    o += mondai(R(prob_t).replace("[[", "").replace("]]", "") if False else clean(R(prob_t)))
    if "askline" in P:
        o += yaru(clean(R(P["askline"][0][0][0])))
    how = "".join(render(pk, pa, pkw) for pk, pa, pkw in order if pk in ("chunks", "tbl", "link", "flow", "kata", "note", "hint", "raw") and not (pk == "raw" and not pa[0].strip()))
    bubs = "".join(r_bub(pa[0]) for pa, _ in P.get("bub", []))
    a_txt = clean(R(P["ans"][0][0][0])) if "ans" in P else ""
    rows = P["ox"][0][0][0] if "ox" in P else []
    ov = ctx["ov"].get(n, {})
    fd, fw = FIRST["kaiwa" if is_cq else typ]
    fd = ov.get("first", fd.format(h=hint) if hint else re.sub(r"見る所：\{h\}|使う形：\{h\}", "", fd))
    fw = ov.get("why", fw)
    steps_ = []
    if is_narabe:
        o += dougu(ov.get("dougu", (M(hint) if hint else "並べかえの手順")),
                   "骨組み（だれが・どうする）→ 何を・だれに → 説明のかたまり の順にならべる。<br>全部ならべてから、（　）の中の<b>4番目</b>を数える。（　）の外の語は数えない。")
        o += first(fd, fw)
        for it in (P["steps"][0][0][0] if "steps" in P else []):
            t = it[0] if isinstance(it, tuple) else it
            steps_.append(("", M(t)))
        cells = P["order_fig"][0][0][0]
        fs = ""
        segs = re.split(r"<br>", clean(R(prob_t)))
        en = next((x for x in segs if re.search(r"\(\s*[　 ]?\s*\)", x) and re.search(r"[A-Za-z]", x)), "")
        if en:
            ws = []
            for i, (e, j, c) in enumerate(cells, 1):
                w = re.sub(r"^[①-⑨]\s*", "", re.sub(r"\{\{|\}\}", "", clean(R(e)))).strip()
                ws.append(f"<span class='r'><u>{w}</u></span>" if i == 4 else w)
            fs = "<div class='filled'>" + tk.mk(re.sub(r"\(\s*[　 ]?\s*\)", " ".join(ws), en, count=1)) + "</div>"
        steps_.append(("全部ならべて、4番目を数える", r_order_fig(cells) + fs))
    elif ck == "G":
        o += dougu(M(ov.get("dougu", ttl)), how or M(ask[0]))
        o += first(fd, fw)
        steps_.append(("選択肢を1つずつ入れてみる" if typ not in ("oto", "aku") else "4つの語を1語ずつ声に出してくらべる", r_ox(rows) + bubs))
        w = ans_word(a_txt)
        if w and typ in ("tekigo", "kakikae", "kaiwa") and re.search(r"\(\s*[　 ]?\s*\)|（\s*[　 ]?\s*）", prob_t):
            steps_.append(("答えを入れて、もう一度読む", fill(prob_t, w)))
    else:
        paras = ctx["paras"]
        hits = find_sents(paras, n) if paras else []
        if is_cq and paras:
            for pi, p in enumerate(paras):
                for si, (en_, ja_, sp_) in enumerate(p["sents"]):
                    if re.search(r"\(\s*%d\s*\)" % n, en_) and (pi, si) not in hits:
                        hits.append((pi, si))
            hits.sort()
        dt_ = "（　）の前後のせりふをつなぐ" if is_cq else ("問題の言葉 ＝ 本文の言葉（同じか言いかえ）" if "link" in P else M(ttl))
        o += dougu(ov.get("dougu", dt_), how or "問題の言葉が、本文のどこにあるかをさがす。")
        o += first(fd, fw)
        on = sorted({pi for pi, si in hits})
        rows_p = para_rows(paras) if paras else []
        if on and len(rows_p) > 1 and any(r[1].strip() for r in rows_p):
            steps_.append(("本文の地図で、読む場所を決める", pmap(rows_p, set(on), "ここを読む")))
        if hits:
            ws = ""
            for pi, si in hits[:3]:
                en, ja, spk = paras[pi]["sents"][si]
                ws += sent_wg(en, ja, n, spk)
            steps_.append(("その文を、かたまりごとに読む" if not is_cq else "（　）のまわりのせりふを読む", ws))
        steps_.append(("選択肢を1つずつくらべて消す", r_ox(rows) + bubs) if rows else ("答えを決める", bubs))
    for i, (t, b) in enumerate(steps_, 1):
        o += step(i, t or "", b) if t else step(i, b, "")
    # 答え：記号だけなら意味をつける
    note = ""
    if rows and re.fullmatch(r"[①-⑨⑩ア-エ]", a_txt.strip()):
        for r in rows:
            if r[0] == a_txt.strip():
                note = clean(R(r[1]))
    if "ans" in P and len(P["ans"][0][0]) > 1:
        note = clean(R(P["ans"][0][0][1])) or note
    o += kotae(a_txt, note=note)
    ms = [clean(R(pa[0])) for pa, _ in P.get("miss", [])] + ov.get("miss", [])
    if ms:
        o += machi(ms)
    return o


def daimon_head(D, ctx):
    X, typ = ctx["X"], ctx["typ"]
    rows = ""
    for n, (w, h) in ctx["ask"].items():
        st = ctx["ov"].get(n, {}).get("stars", STARS["aku" if (typ == "oto" and re.search("アクセント|強く", D["title"])) else typ])
        rows += f'<tr><td><b>({n})</b></td><td>{M(w)}</td><td class="small">{M(h)}</td><td class="star">{"★" * st}{"☆" * (3 - st)}</td></tr>'
    story = ctx["story"]
    o = (f'<div class="dbar{"" if ctx["first"] else " np"}">大問{X}　{M(D["title"])}</div>'
         f'<div class="dmap"><div class="h">何の話？（先に日本語で知っておく）</div><div class="story">{tk.mk(story)}</div>'
         f'<table class="ql"><tr><th>問題</th><th>やること</th><th>見る所</th><th>とりやすさ</th></tr>{rows}</table>'
         f'<div class="small" style="margin-top:0.8mm">★★★ ＝ 英語が苦手でも、このプリントのやり方で必ずとれる問題。ここから先にとろう。</div></div>')
    extra = ""
    for pk, pa, pkw in pieces(D["head"]):
        if pk == "raw" and pa[0].strip():
            extra += r_raw(pa[0]) if "\x02" not in pa[0] else ""
        elif pk in ("words", "tbl", "chunks", "flow", "note", "hint"):
            extra += render(pk, pa, pkw)
        elif pk == "raw":
            pass
    # raw と部品がまざった「lead」をそのまま表示
    lead = "".join(render(pk, pa, pkw) for pk, pa, pkw in pieces(D["head"]) if pk not in ("asklist", "passage", "words"))
    words = "".join(render(pk, pa, pkw) for pk, pa, pkw in pieces(D["head"]) if pk == "words")
    o += (f'<div class="lead2">{lead}</div>' if lead.strip() else "") + words
    if ctx["paras"] and len(ctx["paras"]) > 1:
        o += dougu("本文の地図（日本語で）", pmap(para_rows(ctx["paras"]), set(), "") +
                   "<p>問題を読んだら、この地図で<b>どの段落を見ればいいか</b>を決める。読むのはその段落の1〜2文だけ。</p>")
    return o


def build_dai(D, i, extra):
    X = D["n"]
    typ = dtype(D["title"])
    ask = {}
    paras = []
    for pk, pa, pkw in pieces(D["head"]):
        if pk == "asklist":
            for r in pa[0]:
                ask[r[0]] = (r[1], r[2])
        if pk == "passage":
            paras = read_passage(pa[1])
    ctx = dict(X=X, typ=typ, ask=ask, paras=paras, title=D["title"], first=(i == 0),
               story=extra.get("STORY", {}).get(X, ""), ov=extra.get("OV", {}).get(X, {}))
    if not ctx["story"]:
        ctx["story"] = DEFSTORY.get(typ, "")
    o = daimon_head(D, ctx)
    for q in D["qs"]:
        idx = int(shim.MARK.fullmatch(q).group(1))
        o += build_card(REG[idx], ctx)
    return o


DEFSTORY = {
    "oto": "下線の文字（または強く読む所）が同じ音の語を選ぶ問題。<b>1語ずつ小さく声に出す</b>のがいちばん大事。",
    "tekigo": "（　）に入る語を選ぶ文法の問題。<b>（　）の前後の2〜3語</b>だけ見れば答えが決まる問題が多い。",
    "kakikae": "上の文と同じ意味になるように、下の文の（　）に入る語を選ぶ問題。<b>セットで覚える言いかえ</b>が毎年出る。",
    "kaiwa": "会話の（　）に入るせりふを選ぶ問題。<b>（　）のすぐあとの返事</b>がいちばんのヒント。",
    "narabe": "日本文に合うように語をならべて、（　）の中の<b>4番目</b>の語を答える問題。骨組み（だれが・どうする）から作る。",
    "chobun": "",
}
