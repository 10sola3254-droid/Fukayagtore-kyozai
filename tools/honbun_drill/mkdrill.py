# -*- coding: utf-8 -*-
"""教科書本文 → タブレット演習（drill/eigo.html）のデータ public/drill/data/<id>.js を作る。
使い方：python3 mkdrill.py            （13単元すべて）
        python3 mkdrill.py 2-nh-u6    （その単元だけ）
"""
import json, os, re, sys, random, html
import model

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "eigo_drill"))
import kana as KN

OUT = os.path.join(HERE, "..", "..", "public", "drill", "data")
E = html.escape
LOW = set("""the a an we you he she it they this that these those there what which how do does did is are was were please my our your
his her their some many more in on at according as then now so when if let's however also both one seven six thank who why where can will""".split())
ICON = ["📗", "📘", "📙", "📕", "📓", "📔"]
QW = [("how many", "数（いくつ・何人）"), ("how much", "ねだん・量"), ("how long", "長さ・期間"), ("how old", "年れい"), ("what time", "時刻"),
      ("how", "ようす・方法"), ("what", "もの・こと"), ("who", "人"), ("whose", "だれのもの"), ("when", "時"), ("where", "場所"),
      ("why", "理由（Because 〜. で答える）"), ("which", "どちら・どれ")]


PROPER = set()


def lowfirst(s):
    """文のはじめの語を小文字にする（I と、人・場所の名前はそのまま）。"""
    w = s.split(" ")[0]
    core = re.sub(r"['’].*$", "", w).strip(",.!?")
    if core == "I" or core in PROPER or not w[0].isupper():
        return s
    return s[0].lower() + s[1:]


def u_mark(en, pos):
    return E(en[:pos[0]]) + "<u><b>" + E(en[pos[0]:pos[1]]) + "</b></u>" + E(en[pos[1]:])


def blank(en, pos):
    return E(en[:pos[0]]) + "（　　）" + E(en[pos[1]:])


def sp(s):
    return ('<b style="color:#2563eb">' + E(s["sp"]) + "：</b>") if s["sp"] else ""


def ctx(P, si, n=2):
    """前の n 文（会話の流れ）"""
    return "".join('<span style="display:block;color:#555;font-size:.92em">' + sp(s) + E(s["en"]) + "</span>" for s in P["sens"][max(0, si - n):si])


def yesno_ds(a):
    m = re.match(r"^(Yes|No), (\w+) (\w+?)(n't| not)?\.$", a.replace("can't", "cann't").replace("won't", "willn't").replace("I'm not", "I am not"))
    if not m:
        return None
    yn, pr, aux, neg = m.groups()
    pos, lp, aux = yn == "Yes", pr.lower(), aux.lower()
    if lp in ("he", "she", "it"):
        ALT = {"does": "is", "is": "does", "did": "was", "was": "did", "can": "does", "will": "does"}
    elif lp == "i":
        ALT = {"do": "am", "am": "do", "did": "was", "was": "did", "can": "do", "will": "do"}
    elif lp == "there":
        ALT = {"is": "are", "are": "is", "was": "were", "were": "was"}
    else:
        ALT = {"do": "are", "are": "do", "did": "were", "were": "did", "can": "do", "will": "do"}
    def mk(p, pr_, aux_):
        if p:
            return "Yes, %s %s." % (pr_, aux_)
        if aux_ == "am":
            return "No, I'm not."
        return "No, %s %s." % (pr_, {"will": "won't", "can": "can't"}.get(aux_, aux_ + "n't"))
    a2 = ALT.get(aux)
    if not a2:
        return None
    cand = [mk(not pos, pr, aux), mk(pos, pr, a2)]
    if lp in ("he", "she"):
        cand.append(mk(pos, "she" if lp == "he" else "he", aux))
    cand.append(mk(not pos, pr, a2))
    out = []
    for c in cand:
        if c != a and c not in out:
            out.append(c)
    return out[:3]


def before(P, x):
    """指示語の答えをさがす所：下線より前に同じ文の中で2語以上あればそこ、なければ前の文。(英語, 日本語) または None。"""
    s = P["sens"][x["si"]]
    head = s["en"][:x["pos"][0]].strip()
    if len(head.split()) >= 2:
        return head, s["ja"], "同じ文の、下線より前"
    if x["si"] > 0:
        pv = P["sens"][x["si"] - 1]
        return pv["en"], pv["ja"], "すぐ前の文"
    return None


def ruby(en, kw=None, km=None):
    """英文の1語ずつの上に発音カタカナ。kw＝その文の（語, 読み）の組、km＝単元の読みの表。"""
    out, i = [], 0
    pairs = list(kw) if kw else None
    for tok in re.split(r"(\s+)", en):
        if not tok or tok.isspace():
            out.append(tok); continue
        m = re.match(r"^([^A-Za-z0-9]*)([A-Za-z0-9][A-Za-z0-9'’\-\.,]*?)([^A-Za-z0-9]*)$", tok)
        k = ""
        if pairs is not None:
            if i < len(pairs):
                k = pairs[i][1]
            i += 1
        elif km and m:
            k = (km.get(re.sub(r"[.,]+$", "", m.group(2)).lower().replace("’", "'")) or "").replace("*", "")
        out.append("<ruby>" + E(tok) + "<rt>" + E(k) + "</rt></ruby>" if k else E(tok))
    return '<span class="en">' + "".join(out) + "</span>"


WRONG_KANA = {"goed": "ゴウド", "buyed": "バイド", "interestinger": "インタレスティンガー", "interestingest": "インタレスティンゲスト",
              "excitinger": "イクサイティンガー", "importanter": "インポータンター", "importantest": "インポータンテスト", "tireder": "タイアダー"}


def cloze_ok(s, r):
    """連語を（　）にしてよい文か（2語以上の連語で、（　）の外に2語以上残る）。"""
    if not r.get("hit") or len(r["hit"].split()) < 2:
        return False
    rest = s["en"][:r["pos"][0]] + " " + s["en"][r["pos"][1]:]
    return len(re.findall(r"[A-Za-z]+", rest)) >= 2


def qhint(q):
    lq = q.lower()
    for k, v in QW:
        if lq.startswith(k):
            return "質問のはじめが <b>%s</b> →「<b>%s</b>」を答える。" % (E(q[:len(k)]), v)
    return "質問のはじめが <b>%s</b>（be動詞・do / does / did・can など）→ <b>Yes / No</b> で答える。質問と同じ語（%s）を使う。" % (E(q.split(" ")[0]), E(q.split(" ")[0].lower()))


def clean_ans(a):
    a = re.sub(r"\s*\((\S+(?:\s+\S+)+)\)", "", a)      # 2語以上のかっこは省く
    a = re.sub(r"\((\S+)\)", r"\1", a)                 # 1語のかっこは語を残す
    return re.sub(r"\s+", " ", a).strip()


def narabe_words(x, s):
    """並べかえの問題にする語（かたまり）。(前につく語句, かたまり, 後ろにつく語句, [かたまり, 役わり, 番号])。作れないときは None。"""
    if x.get("ok"):
        merged = []
        for c in [c[:] for c in x["chunks"]]:
            if re.fullmatch(r"[,.!?]+", c[0]) and merged:      # 「,」だけのかたまりは前のかたまりにつける
                merged[-1][0] += c[0]
            else:
                merged.append(c)
        ws = [c[0] for c in merged]
        pre, post = x["pre"], x["post"]
        body_end = re.search(r"[.,!?]+$", x["body"])           # 文の終わりの記号は外に出す
        ws[-1] = re.sub(r"[.,!?]+$", "", ws[-1])
        if body_end:
            post = (body_end.group(0) + " " + post).strip()
        if not pre or pre[-1] in '.!?"”':
            ws[0] = lowfirst(ws[0])
        roles = [[ws[i], merged[i][1] or "　", i] for i in range(len(ws))]
    else:
        toks = s["en"].split(" ")
        if not (4 <= len(toks) <= 8):
            return None
        last = re.search(r"[.!?]+$", toks[-1])
        post = last.group(0) if last else ""
        toks[-1] = re.sub(r"[.!?]+$", "", toks[-1])
        toks[0] = lowfirst(toks[0])
        ws, pre = toks, ""
        roles = [[w, "　", i] for i, w in enumerate(ws)]
    if len(set(ws)) < len(ws) or len(ws) < 3:
        return None
    return pre, ws, post, roles


def build(key, seed=7):
    D = model.load(key)
    rnd = random.Random(seed)
    PROPER.clear()
    for P in D["parts"]:
        for s_ in P["sens"]:
            if s_["sp"]:
                PROPER.update(s_["sp"].split())
            for m_ in re.finditer(r"(?<=[a-z,;] )([A-Z][A-Za-z]+)", s_["en"]):
                PROPER.add(m_.group(1))
    PROPER.update(["Mt", "Mr", "Ms", "Coco", "Kota", "Tina", "Eri", "Hajin", "Nick", "Eddy", "Anna", "Mina", "Jun", "Riko", "London", "Japan", "English", "Japanese"])
    qs, words, passages, daimon = [], [], {}, []
    # 連語（文の中で見つかったもの）→ まちがいの選択肢の候補
    hits = []
    for P in D["parts"]:
        for r in P["rengo"]:
            if r.get("hit") and len(r["hit"].split()) >= 2:
                hits.append((r["hit"], r["m"], r["e"]))
    import parts
    code = {P["n"]: c for P, c in parts.codes(D)}          # U5-1 の「1」
    allqa = [clean_ans(x["a"]) for P in D["parts"] for x in P["qa"]]
    for P in D["parts"]:
        d = P["n"]
        daimon.append(dict(n=d, name=P["name"] + ("　" + P["sub"] if P["sub"] else ""), icon=ICON[(d - 1) % len(ICON)], c=code[d], u="%s-%d" % (D["unit"][5:], code[d])))
        passages["p%d" % d] = dict(t=P["name"] + "　" + P["sub"], h="".join("<p>" + sp(s) + E(s["en"]) + "</p>" for s in P["sens"]))
        items = []   # (文の番号, 種類の順, 問題)
        # --- 文法（基本文の（　）） ---
        for x in P["kihon"]:
            if not x.get("blank"):
                continue
            en = x["en"]
            q = dict(tag="文法", gram=True, mix=True, q='<span style="color:#555">' + E(x["ja"]) + "</span><br><b>" + blank(en, x["pos"]) + "</b>",
                     ch=[x["blank"]] + x["ds"], a=0, kai=E(x["why"]) + "<br>→ <b class=\"r\">" + E(x["blank"]) + "</b>", _rd=(en, None),
                     more=[dict(h="基本文をまるごと見る", l=[[en, x["ja"]]]),
                           dict(h="どうしてその形？", p=E(x["why"])),
                           dict(h="選択肢をくらべる", ox=[[c, i == 0, "これが正しい形" if i == 0 else "この文では使えない"] for i, c in enumerate([x["blank"]] + x["ds"])],
                                tip="基本文は、そのまま声に出して覚えよう。")])
            items.append((-1, 0, q))
            words.append(dict(t="文法", q=en[:x["pos"][0]] + "(　)" + en[x["pos"][1]:], ch=[x["blank"]] + x["ds"], a=0, m=x["why"], ex=E(x["ja"]), p=[d]))
        # --- 指示語 ---
        for x in P["shiji"]:
            s = P["sens"][x["si"]]
            bf = before(P, x)
            q = dict(tag="指示語", mix=True, **{"pass": "p%d" % d},
                     q="下線の語は、何を指している？<br>" + ctx(P, x["si"]) + '<span style="display:block">' + sp(s) + "<b>" + u_mark(s["en"], x["pos"]) + "</b></span>",
                     ch=[x["ans"]] + x["ds"], a=0,
                     kai="指示語（it・that・them など）は、<b>下線より前</b>から探す。<br>" + (("<mark>" + E(bf[0]) + "</mark>（" + E(bf[1]) + "）<br>") if bf else "") +
                         "→ <b>" + E(x["word"]) + "</b> ＝ <b class=\"r\">" + E(x["ans"]) + "</b>",
                     more=[dict(h=(bf[2] if bf else "前") + "を読む", l=[[bf[0], bf[1]]] if bf else [], p="指示語の答えは、ほとんどが下線より前にある。"),
                           dict(h="下線のある文を読む", l=[[s["en"], s["ja"]]]),
                           dict(h="あてはめて確かめる", p="「" + E(x["word"]) + "」の所に答えを入れて読んでみる。意味が通れば正解。", tip=E(x["raw"]))])
            items.append((x["si"], 1, q))
        # --- 並べかえ ---
        for x in P["narabe"]:
            s = P["sens"][x["si"]]
            nw = narabe_words(x, s)
            if not nw:
                continue
            pre, ws, post, roles = nw
            q = dict(tag="並べかえ", gram=True, type="order", _rd=(s["en"], s["kw"]),
                     q='<span style="color:#555">' + E(s["ja"]) + "</span><br>の意味になるように、語（かたまり）をならべよう。",
                     pre=pre, post=post, words=ws, ans=ws[:],
                     kai="正しい文：<b class=\"r\">" + E(s["en"]) + "</b><br>" + E(x["note"] or "主語 → 動詞 → そのほか の順にならべる。"),
                     more=[dict(h="かたまりの役わりを見る", ck=[roles]),
                           dict(h="日本語とくらべる", l=[[s["en"], s["ja"]]], p="英語は「だれが → どうする → 何を」の順。場所・時は最後。"),
                           dict(h="ここがポイント", tip=E(x["note"] or "主語 → 動詞 の順をまず決める。"))])
            items.append((x["si"], 2, q))
        # --- 連語（文の（　）に入る語句） ---
        for r in P["rengo"]:
            s = P["sens"][r["si"]]
            if not cloze_ok(s, r):
                continue
            cap = r["hit"][0].isupper() and r["pos"][0] == 0
            pool = [h for h in hits if h[0].lower() != r["hit"].lower() and h[0].lower() not in s["en"].lower()]
            uniq = {}
            for h in pool:
                uniq.setdefault(h[0].lower(), h)
            pool = list(uniq.values())
            rnd.shuffle(pool)
            n = len(r["hit"].split())
            pool.sort(key=lambda h: abs(len(h[0].split()) - n))
            ds = pool[:3]
            if len(ds) < 3:
                continue
            def fm(t):
                if cap:
                    return t[0].upper() + t[1:]
                w = t.split(" ")[0]
                return lowfirst(t)
            q = dict(tag="連語", mix=True, _rd=(s["en"], s["kw"]),
                     q='<span style="color:#555">' + E(s["ja"]) + "</span><br>" + sp(s) + "<b>" + blank(s["en"], r["pos"]) + "</b>",
                     ch=[r["hit"]] + [fm(h[0]) for h in ds], a=0,
                     kai="<b>" + E(r["e"]) + "</b>" + ("（" + E(r["k"]) + "）" if r["k"] else "") + " ＝ <b class=\"r\">" + E(r["m"]) + "</b>" + ("<br>" + E(r["note"]) if r["note"] else ""),
                     more=[dict(h="連語はセットで覚える", ck=[[[r["e"], r["m"], 1]]]),
                           dict(h="本文の文で覚える", l=[[s["en"], s["ja"]]]),
                           dict(h="ほかの選択肢の意味", ox=[[r["hit"], True, r["m"]]] + [[fm(h[0]), False, h[1]] for h in ds])])
            items.append((r["si"], 3, q))
        # --- 英問英答 ---
        for x in P["qa"]:
            s = P["sens"][x["si"]]
            a = clean_ans(x["a"])
            base = dict(tag="英問英答", _rd=(a, None), **{"pass": "p%d" % d})
            ev = [s]
            if s["en"].rstrip().endswith("?") and x["si"] + 1 < len(P["sens"]):
                ev.append(P["sens"][x["si"] + 1])
            kai = qhint(x["q"]) + "<br>本文：" + " ".join("<mark>" + E(v["en"]) + "</mark>（" + E(v["ja"]) + "）" for v in ev) + "<br>→ <b class=\"r\">" + E(a) + "</b>" + ("<br>" + E(x["note"]) if x.get("note") else "")
            more = [dict(h="何を聞かれている？", p=qhint(x["q"])),
                    dict(h="本文で答えの場所を探す", l=[[v["en"], v["ja"]] for v in ev]),
                    dict(h="答え方", l=[[x["q"], a]], tip="答えの文は「主語 → 動詞」の順。人や物の名前は he / she / it / they にかえてよい。" + (E(x["note"]) if x.get("note") else ""))]
            yn = yesno_ds(a)
            toks = a.split(" ")
            if yn and len(yn) == 3:
                q = dict(base, mix=True, q="質問に英語で答えよう。<br><b>Q. " + E(x["q"]) + "</b>", ch=[a] + yn, a=0, kai=kai, more=more)
            elif 3 <= len(toks) <= 9 and "..." not in a and len(set(toks)) == len(toks):
                post = re.search(r"[.!?]+$", toks[-1])
                ws = toks[:]
                ws[-1] = re.sub(r"[.!?]+$", "", ws[-1])
                ws[0] = lowfirst(ws[0])
                q = dict(base, type="order", q="質問に英語で答えよう。語をならべて答えの文を作る。<br><b>Q. " + E(x["q"]) + "</b>",
                         pre="A.", post=post.group(0) if post else "", words=ws, ans=ws[:], kai=kai, more=more)
            else:
                others = [o for o in dict.fromkeys(allqa) if o != a and not o.startswith(("Yes", "No"))]
                rnd.shuffle(others)
                if len(others) < 3:
                    continue
                q = dict(base, mix=True, q="質問に合う答えを選ぼう。<br><b>Q. " + E(x["q"]) + "</b>", ch=[a] + others[:3], a=0, kai=kai, more=more)
            items.append((x["si"], 4, q))
        # --- 内容理解（日本語で答える） ---
        for x in P["nq"]:
            s = P["sens"][x["si"]]
            q = dict(tag="内容理解", mix=True, **{"pass": "p%d" % d}, q="本文の内容に合う答えを選ぼう。<br><b>" + E(x["q"]) + "</b>", ch=[x["ans"]] + x["ds"], a=0,
                     kai="本文：<mark>" + E(s["en"]) + "</mark><br>（" + E(s["ja"]) + "）<br>→ <b class=\"r\">" + E(x["ans"]) + "</b>",
                     more=[dict(h="質問のキーワードを本文で探す", p="質問：" + E(x["q"])),
                           dict(h="答えが書いてある文", l=[[s["en"], s["ja"]]]),
                           dict(h="日本語でまとめる", tip="理由を聞かれたら「〜から。」、何かを聞かれたら「〜こと。」で終わる。")])
            items.append((x["si"], 5, q))
        items.sort(key=lambda t: (t[0], t[1]))
        cnt = {}
        for _, _, q in items:
            cnt[q["tag"]] = cnt.get(q["tag"], 0) + 1
            q["d"] = d
            q["no"] = q["tag"] + "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"[cnt[q["tag"]] - 1]
            q["id"] = "%d-%d" % (d, len([x for x in qs if x["d"] == d]) + 1)
            qs.append(q)
    # --- 覚えるチェッカー：連語・単語 ---
    seen = set()
    def ex_of(word_or_hit, e):
        for P in D["parts"]:
            for s in P["sens"]:
                pos = model.find_word(s["en"], word_or_hit) if word_or_hit else None
                if pos:
                    return E(s["en"][:pos[0]]) + "<b>" + E(s["en"][pos[0]:pos[1]]) + "</b>" + E(s["en"][pos[1]:]) + "<br><small>" + E(s["ja"]) + "</small>"
        return ""
    def add_word(e, k, m, hit=None, note=""):
        e = e.strip()
        key2 = model.norm(e)
        if not e or key2 in seen:
            return
        seen.add(key2)
        m1 = re.sub(r"（[^）]*）$", "", m).strip() or m
        t = "連語" if (" " in e.strip() or "〜" in e) else "単語"
        words.append(dict(t=t, e=e, k=k, m=m1, ex=ex_of(hit or (e if t == "単語" else None), e) + (("<br><small>" + E(note or (m[len(m1):] if m != m1 else "")) + "</small>") if (note or m != m1) else "")))
    for P in D["parts"]:
        for r in P["rengo"]:
            add_word(r["e"], r["k"], r["m"], r.get("hit"), r["note"])
    for row in D["table"]:
        if len(row) >= 4 and re.search(r"[A-Za-z]", row[0]):
            add_word(row[0], row[2].replace(" ", ""), row[3].replace(" ", ""))
    import ov
    for w, m in ov.W.get(key, []):
        add_word(w, "", m)
    # --- 出てくる Part（U5-1 のように分けたときに使う） ---
    own = {}
    for P in D["parts"]:
        for r in P["rengo"]:
            own.setdefault(model.norm(r["e"]), []).append(P["n"])
    for w in words:
        if "p" not in w:
            w["p"] = sorted(set(own.get(model.norm(w["e"])) or PART_HAND.get(w["e"]) or parts.where(D, w["e"])))
            if not w["p"]:
                raise SystemExit("⚠ どの Part の語か決まらない（mkdrill.py の PART_HAND に足す）: %s %s" % (key, w["e"]))
    # --- 発音カタカナ ---
    base = {}
    for P in D["parts"]:
        for s in P["sens"]:
            for w, k in (s["kw"] or []):
                if re.fullmatch(r"[A-Za-z'’\-]+", w) and re.fullmatch(r"[ァ-ヿー]+", k):
                    base.setdefault(w.lower().replace("’", "'"), k)
    toks = set()
    for w in words:
        for x in ([w["q"]] + w["ch"] if w["t"] == "文法" else [w["e"]]):
            toks.update(re.findall(r"[A-Za-z][A-Za-z'’]*", x))
    for P in D["parts"]:                       # 本文・基本文・英問英答の語も読みの表に入れる（解説のふりがな用）
        for t_ in [s_["en"] for s_ in P["sens"]] + [x_["en"] for x_ in P["kihon"]] + [x_["a"] + " " + x_["q"] for x_ in P["qa"]]:
            toks.update(re.findall(r"[A-Za-z][A-Za-z'’]*", t_))
    km = KN.build(toks, base)
    for w_, k_ in WRONG_KANA.items():
        if w_ in {t.lower() for t in toks}:
            km[w_] = k_
    # 問題チャレンジの解説にも、答えの英文の読み（1語ずつ）を入れる
    RD = '<div style="margin-top:6px;line-height:2.1"><small style="color:#666">読み方</small><br>%s</div>'
    for q in qs:
        src = q.pop("_rd", None)
        if src:
            q["kai"] += RD % ruby(src[0], src[1], km)
    miss = sorted(t for w in words if w["t"] == "文法" or True for t in re.findall(r"[A-Za-z][A-Za-z'’]*", w["q"] + " " + " ".join(w["ch"]) if w["t"] == "文法" else w["e"]) if t.lower().replace("’", "'") not in km)
    for w in words:
        if w["t"] != "文法" and not w["k"]:
            ks = [km.get(x.lower().replace("’", "'"), "") for x in re.findall(r"[A-Za-z][A-Za-z'’]*", w["e"])]
            w["k"] = " ".join(k.replace("*", "") for k in ks if k)
    title = D["full"]
    out = dict(title=title + " 教科書本文", short="%d年 %s" % (D["grade"], D["unit"]), kind="honbun", dname="",
               txtA="教科書本文の問題を1問ずつ（全%d問）。指示語・並べかえ・連語・英問英答・文法" % len(qs),
               txtB="このUnitの単語・連語・文法（%d個）。まちがえたら最後に覚えて再テスト" % len(words),
               txtD="Part ごとにチャレンジ（短く終わる）",
               copy="学習空間　深谷上柴教室（教科書本文の著作権は出版社および各原著作者に帰属します）",
               audioBase="", img="", daimon=daimon, passages=passages, qs=qs, words=words, kana=km)
    return D, out, miss


# 本文からは Part が決まらない語（型の名前など）→ Part の順番（P["n"]）
PART_HAND = {"look ＋形容詞": [3], "show A to 人": [2], "There is / are 〜": [3], "比較級 ＋ than 〜": [1], "the 最上級 of [in] 〜": [1]}


def main(keys):
    os.makedirs(OUT, exist_ok=True)
    for key in keys:
        D, out, miss = build(key)
        f = os.path.join(OUT, D["id"] + ".js")
        head = "/* %s 教科書本文　タブレット演習・覚えるチェッカー用データ（tools/honbun_drill/mkdrill.py で作る。手で直さない）\n   学習空間 深谷上柴教室（教科書本文の著作権は出版社および各原著作者に帰属します） */\n" % out["title"]
        open(f, "w", encoding="utf-8").write(head + "window.DRILL = window.DRILL || {};\nwindow.DRILL[%s] = %s;\n" % (json.dumps(D["id"]), json.dumps(out, ensure_ascii=False, indent=1)))
        tags = {}
        for q in out["qs"]:
            tags[q["tag"]] = tags.get(q["tag"], 0) + 1
        wt = {}
        for w in out["words"]:
            wt[w["t"]] = wt.get(w["t"], 0) + 1
        print(D["id"], "問題", len(out["qs"]), tags, "| チェッカー", wt, ("| ⚠読みなし " + " ".join(miss)) if miss else "")


if __name__ == "__main__":
    main(sys.argv[1:] or model.KEYS)
