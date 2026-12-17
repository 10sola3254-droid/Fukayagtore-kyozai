# -*- coding: utf-8 -*-
"""公立入試 英語 くわしい解説 r6 のデータ（tools/nyushi_eigo_r6/y20XXg|s）から、
タブレット演習（public/drill/eigo.html）用のデータ JS を作る。

  python3 conv.py y2025g 2025g "2025入試 英語（学力検査）" "2025 学力" AUDIO_PREFIX OUT_DIR
    AUDIO_PREFIX 例: ../listen/audio/nyushi-2025-eigo-   （no1.mp3 などが後ろにつく）
    OUT_DIR 例: ../../public/drill  （data/<id>.js と img/<id>/ を書く）

r6 の部品関数（prob・ans・ox・link・bub・gen・kata…）を「記録する関数」に置きかえてから
大問のモジュールを読みこみ、1問ごとの部品を取り出す。
"""
import sys, os, re, difflib, json, html, importlib, itertools, random

HERE = os.path.dirname(os.path.abspath(__file__))
R6 = os.path.join(HERE, "..", "nyushi_eigo_r6")
sys.path.insert(0, R6)
import core  # noqa

REG = {}
def tok(kind, **kw):
    i = len(REG)
    REG[i] = dict(kind=kind, **kw)
    return f"\x01{i}\x02"
def toks(s):
    return [REG[int(m)] for m in re.findall(r"\x01(\d+)\x02", s or "")]
def raw(s):
    return re.sub(r"\x01\d+\x02", "", s or "")

# ---- 置きかえ ----
P = {}
P["prob"] = lambda t: tok("prob", t=t)
P["askline"] = lambda t: tok("ask", t=t)
P["link"] = lambda n, rows, cap="": tok("link", rows=rows, cap=cap)
P["bub"] = lambda t: tok("bub", t=t)
P["ans"] = lambda a, note="": tok("ans", a=a, note=note)
P["ox"] = lambda rows, head=None: tok("ox", rows=rows)
P["miss"] = lambda t: tok("miss", t=t)
P["chunks"] = lambda parts: tok("chunks", parts=parts)
P["steps"] = lambda items, cap="": tok("steps", items=items, cap=cap)
P["kata"] = lambda frames, exs=(), cap="", note="": tok("kata", frames=frames, exs=list(exs), cap=cap, note=note)
P["touan"] = lambda h, body: tok("touan", h=h, body=body)
P["gen"] = lambda rows, cap="": tok("gen", rows=rows)
P["pic"] = lambda name, w="": tok("pic", name=name)
P["pre"] = lambda t: tok("pre", t=t)
P["hint"] = lambda t: tok("hint", t=t)
P["para"] = lambda t: tok("para", t=t)
P["lis"] = lambda title, body: tok("lis", title=title, body=body)
P["passage"] = lambda title, body, how="": tok("passage", title=title, body=body)
P["sl"] = lambda en, ja, kana=None, spk=None, label="問": tok("sl", en=en, ja=ja, kana=kana, spk=spk)
P["words"] = lambda ws, title="": tok("words", ws=ws)
P["asklist"] = lambda rows: tok("asklist", rows=rows)
P["qcard"] = lambda n, no, pt, ttl, body, color=None: tok("qcard", no=no, pt=pt, ttl=ttl, body=body)
P["grp"] = lambda *parts: "".join(parts)
P["ph"] = lambda e, j, n, lb="": tok("ph", e=e, j=j)
P["mk"] = lambda s: s
P["mkt"] = lambda s, label="問": s
for k, v in P.items():
    setattr(core, k, v)

# ---- 文字の整え ----
def mk(s):
    """r6 の印 → アプリ用の HTML"""
    s = raw(str(s))
    s = re.sub(r"\[\[\d:(.+?)\]\]", r"<mark>\1</mark>", s)
    s = re.sub(r"\[\[(.+?)\]\]", r"<mark>\1</mark>", s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<b class="r">\1</b>', s)
    s = re.sub(r"##(.+?)##", r"<b>\1</b>", s)
    s = re.sub(r"<span class=['\"]fill['\"]>(.*?)</span>", r'<b class="r">\1</b>', s)
    s = re.sub(r"<span class=['\"]en['\"]>(.*?)</span>", r"\1", s, flags=re.S)
    s = re.sub(r"<(?!/?(b|mark|br|u|i)\b)[^>]+>", "", s)
    return s.strip()
def plain(s):
    s = mk(s)
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()

def balance(parts):
    """かたまりをまたぐ [[n: … ]] / {{ … }} を、かたまりごとに閉じ直す"""
    out = []; op = []
    for p in parts:
        p = "".join(op) + p
        st = []
        for m in re.finditer(r"\[\[(?:\d:)?|\{\{|\]\]|\}\}", p):
            t = m.group(0)
            if t.startswith("[[") or t == "{{": st.append(t)
            elif st: st.pop()
        p += "".join("]]" if t.startswith("[[") else "}}" for t in reversed(st))
        op = st; out.append(p)
    return out

def sl_html(t):
    es = [x.strip() for x in t["en"].split(" / ")]
    js = [x.strip() for x in t["ja"].split(" / ")]
    spk = f'<span class="spk">{html.escape(t["spk"])}</span>' if t.get("spk") else ""
    es = balance(es); js = balance(js)
    cells = "".join(f'<span class="ck"><span class="e">{mk(e)}</span><span class="j">{mk(j)}</span></span>' for e, j in zip(es, js))
    return f'<div class="sl">{spk}{cells}</div>'
def body_html(body):
    out = ""
    for t in toks(body):
        if t["kind"] == "sl": out += sl_html(t)
        elif t["kind"] == "para": out += f'<div class="para">{mk(t["t"])}</div>'
        elif t["kind"] == "hint": out += f'<div class="tip">{mk(t["t"])}</div>'
        elif t["kind"] == "pic": out += f'<img class="qimg" src="@IMG@{img_name(t["name"])}" alt="">'
    note = re.search(r'<div class="note2">(.*?)</div>', body or "", re.S)
    if note: out += f'<div class="para">{mk(note.group(1))}</div>'
    return out
def sl_en(t):
    return re.sub(r"\s+", " ", plain(" ".join(x.strip() for x in t["en"].split(" / "))))

IMGS = set()
def img_name(n):
    IMGS.add(n)
    return re.sub(r"\.png$", ".jpg", n)

# ---- 選択肢を問題文から読む ----
def parse_opts(text, syms):
    """text の中から syms（['ア','イ',...]）の順に並ぶ選択肢を、いちばん後ろから探す"""
    t = mk(text)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</?(mark|b|u|i)[^>]*>", "", t)
    pos = []
    end = len(t)
    for s in reversed(syms):
        best = None
        for m in re.finditer(r"(?:(?<=^)|(?<=[\s　>（(]))" + re.escape(s) + r"[\s　]+", t[:end]):
            best = m
        if not best: return None
        pos.append(best); end = best.start()
    pos.reverse()
    opts = []
    for i, m in enumerate(pos):
        e = pos[i + 1].start() if i + 1 < len(pos) else len(t)
        o = t[m.end():e]
        o = o.split("\n")[0] if i + 1 == len(pos) else o
        o = re.sub(r"\s+", " ", o).strip(" 　")
        if not o or len(o) > 160: return None
        opts.append(html.unescape(o))
    return opts

WHYL = {"逆": "本文と逆", "ない": "本文にない", "時": "時がちがう", "人": "人がちがう", "一部": "一部だけ合う", "話": "話に出ない", "○": "本文と同じ"}

GRAM_WORDS = re.compile(r"形|ing|過去|複数|単数|3単現|三単現|s を|s は|原形|比較|受け身|前置詞|不定詞|動名詞|関係|語順|主語|動詞|a のあと|the|冠詞|to ")

# ---- 文法の型（アプリの GRAM と同じ名前） ----
GP = [
    ("perfect", r"\b(has|have|had)\s+(not\s+|never\s+|already\s+|just\s+|ever\s+)?(been|[a-z]+ed|made|done|seen|gone|eaten|written|taken|become|had|known|met|read|heard|left|lost|found|come|given|grown|kept|run|sung|bought|taught|thought|told|said|won)\b"),
    ("passive", r"\b(is|are|was|were|be|been|being)\s+(not\s+)?([a-z]+ed|made|built|written|spoken|chosen|known|seen|sold|held|taken|called|given|covered|found|loved|used|eaten|grown|born)\b"),
    ("make_adj", r"\b(make|makes|made|making)\s+(me|him|her|us|them|you|people|it|everyone|[a-z]+s)\s+(happy|proud|sad|angry|nervous|excited|interested|famous|better|easier|easy|popular|surprised|tired|comfortable|healthy|strong|clean|warm|cool)\b"),
    ("tell_that", r"\b(told|tell|tells|teach|teaches|taught|show|showed|shows)\s+(me|him|her|us|them|you|people|everyone)\s+(that|how|what|where|when|why|about)\b"),
    ("want_to", r"\b(want|wants|wanted|ask|asks|asked|tell|told|would like)\s+(me|him|her|us|them|you|people|everyone|[A-Z][a-z]+)\s+to\s+[a-z]+"),
    ("help_do", r"\b(help|helps|helped)\s+(me|him|her|us|them|you|people|everyone|[a-z]+s)\s+(to\s+)?[a-z]+"),
    ("how_to", r"\b(how|what|where|which|when)\s+(place\s+)?to\s+[a-z]+"),
    ("comparative", r"\b([a-z]+er|more\s+[a-z]+|better|worse|less)\s+than\b"),
    ("superlative", r"\bthe\s+(most\s+[a-z]+|[a-z]+est|best)\b"),
    ("relative", r"\b[a-z]+\s+(who|which)\s+[a-z]+|\b(something|thing|things|place|people|person|one|ones|pencil|product|technology|book|man|woman|boy|girl|items|food|dishes|vegetables)\s+that\s+[a-z]+"),
    ("contact", r"\b(something|the [a-z]+)\s+(he|she|I|we|they|you)\s+(is|was|are|am|were|have|had|made|bought|grew|grow|wrote|took|saw|like|liked|want|wanted|learned|found|got)\b"),
    ("indirect", r"\b(know|knows|knew|tell|told|ask|asked|wonder|understand|imagine|show|decide|learn|remember)\s+(me\s+|him\s+|her\s+|us\s+)?(what|where|why|how|when|who|which)\s+(?!to\b)[a-z]+\s+[a-z]+"),
    ("gerund", r"\b(about|for|of|in|at|without|by|before|after|enjoy|enjoyed|finish|finished|stop|stopped|like|likes|love|loves|started|start|began)\s+[a-z]+ing\b"),
    ("it_to", r"\b[Ii]t\s+(is|was|will be)\s+[a-z]+\s+(for\s+[a-z]+\s+)?to\s+[a-z]+"),
    ("there_is", r"\b[Tt]here\s+(is|are|was|were|will be)\b"),
    ("takes", r"\bit\s+takes\s+"),
    ("request", r"^(Can|Could|Will|Would)\s+you\b|\b(Can|Could|Will|Would) you\b"),
    ("modal", r"\b(can|will|should|must|may|could|would)\s+(not\s+)?[a-z]+"),
    ("be_going", r"\b(am|is|are)\s+going\s+to\s+[a-z]+"),
    ("conj", r"(^|\s)(When|If|Because|Though)\s|,\s*(because|so|but)\s|\b(because|if|when)\s+(I|you|he|she|we|they|it)\b"),
]
def detect_gp(text, reasons=""):
    found = []
    for k, rx in GP:
        if re.search(rx, text):
            found.append(k)
    if re.search(r"複数|3単現|三単現|s をつけ|s はつけ", reasons) and "s3" not in found: found.insert(0, "s3")
    if re.search(r"原形", reasons) and "modal" not in found: found.append("modal")
    if re.search(r"ing", reasons) and "gerund" not in found: found.append("gerund")
    # 具体的なものを先に、ゆるいもの（modal・conj）は2つ目以降
    pri = ["perfect", "passive", "make_adj", "tell_that", "want_to", "help_do", "how_to", "comparative", "superlative", "relative", "contact",
           "indirect", "it_to", "takes", "there_is", "gerund", "s3", "request", "be_going", "modal", "conj"]
    found = sorted(set(found), key=pri.index)
    if len(found) > 2: found = found[:2]
    return found

def ans_words(ans, words):
    """答えの文字列から、並べかえの語（かたまり）の順番を取り出す"""
    a = " " + re.sub(r"\s+", " ", plain(ans)) + " "
    out = []; rest = list(words); i = 0
    al = a.lower()
    while rest:
        best = None
        for w in rest:
            j = al.find(" " + w.lower() + " ", i - 1 if i else 0)
            if j >= 0 and (best is None or j < best[0] or (j == best[0] and len(w) > len(best[1]))):
                best = (j, w)
        if not best: break
        out.append(best[1]); rest.remove(best[1]); i = best[0] + len(best[1]) + 1
    return out

def short_name(t):
    m = re.match(r"(.{4,18}?)[（(：:、]", t)
    if m: return m.group(1)
    return t if len(t) <= 18 else t[:17] + "…"

def split_parts(s):
    """'(1) xxx　(2) yyy' → {1:'xxx',2:'yyy'}"""
    p = re.split(r"[（(]([1-9])[)）]\s*", plain(s))
    if len(p) < 3: return None
    return {int(p[i]): p[i + 1].strip(" 　\n") for i in range(1, len(p) - 1, 2)}

BLANK = r"[（(]\s*[　 ]+\s*[）)]|〔\s*[　 ]*\s*〕|【\s*[①-⑤A-C]?\s*】"
def gram_q(qh, qid):
    """チェッカー用：問題の中の『空欄のある英文』だけを取り出す"""
    k = re.search(r"^\d+-\d+-(\d)$", qid)
    lines = [l.strip() for l in plain(re.sub(r'<b>\(\d\) に入るのは？</b><br>', "", qh)).split("\n") if l.strip()]
    out = None
    for i, l in enumerate(lines):
        if not re.search(r"[A-Za-z]{2,}", l) or re.search(r"[ぁ-んァ-ヶ一-龠]{4,}", l): continue
        if k and re.search(r"[（(]\s*" + k.group(1) + r"\s*[)）]", l):
            sents = re.split(r"(?<=[.?!])\s+", l)
            ss = [x for x in sents if re.search(r"[（(]\s*" + k.group(1) + r"\s*[)）]", x)]
            out = re.sub(r"[（(]\s*" + k.group(1) + r"\s*[)）]", "(　)", ss[0] if ss else l); break
        if not k and re.search(BLANK, l):
            out = re.sub(BLANK, "(　)", l)
            if l.startswith("Answer") and i and lines[i - 1].startswith("Question"): out = lines[i - 1] + " / " + out
            break
    if out:
        out = re.sub(r"\s*\(　\)\s*", " (　) ", out).strip()
        out = re.sub(r" \(　\)\s+([.,?!])", r" (　)\1", out)
    if out and len(out) <= 200: return out
    return None

# ---- 1問を作る ----
def build_q(qc, dn, sid, qi, passages, scripts):
    parts = toks(qc["body"])
    def all_of(kind): return [t for t in parts if t["kind"] == kind]
    prob = " ".join(t["t"] for t in all_of("prob"))
    pics = [t["name"] for t in toks(prob) if t["kind"] == "pic"] + [t["name"] for t in all_of("pic")]
    qpic = [p for p in pics if not re.search(r"a\.png$", p)]
    ans = all_of("ans"); oxs = all_of("ox"); gens = all_of("gen"); katas = all_of("kata")
    lises = all_of("lis")
    bubs = [mk(t["t"]) for t in all_of("bub")]
    asks = [mk(t["t"]) for t in all_of("ask")]
    misses = [mk(t["t"]) for t in all_of("miss")]
    ansA = plain(ans[0]["a"]) if ans else ""
    no = qc["no"]; ttl = qc["ttl"]
    audio = None
    m = re.match(r"No\.\s*(\d)", no)
    if dn == 1 and m: audio = "no" + m.group(1)

    # もっとくわしい解説（共通）
    more = []
    for t in all_of("link"):
        rows = [[plain(r[0]) + (("（" + plain(r[1]) + "）") if r[1] else ""), plain(r[2]) + (("（" + plain(r[3]) + "）") if r[3] else "")] for r in t["rows"]]
        more.append({"h": plain(t["cap"]) if t["cap"] else "問題の言葉 ⇄ 本文の言葉", "l": rows})
    for t in all_of("steps"):
        st = {"h": plain(t["cap"]) or "答えの作り方", "ps": []}
        for it in t["items"]:
            txt, fig = (it if isinstance(it, tuple) else (it, None))
            st["ps"].append(mk(txt))
            for c in toks(fig or ""):
                if c["kind"] == "chunks":
                    st.setdefault("ck", []).append([[plain(e), plain(j), cc] for e, j, cc in c["parts"]])
        more.append(st)
    for t in all_of("chunks"):
        more.append({"h": "かたまりで見る", "ck": [[[plain(e), plain(j), cc] for e, j, cc in t["parts"]]]})
    for t in katas:
        more.append({"h": plain(t["cap"]) or "この形で書ける（型）", "kt": [plain(re.sub(r"___(.*?)___", r"［\1］", f)) for f in t["frames"]],
                     "ex": [[mk(e), mk(j)] for e, j in t["exs"]], "p": mk(t["note"]) if t["note"] else ""})
    for t in gens:
        more.append({"h": "減点されやすいミス", "gen": [[plain(a), plain(b), plain(c)] for a, b, c in t["rows"]]})
    for t in all_of("touan"):
        more.append({"h": plain(t["h"]), "p": mk(t["body"])})
    if misses: more.append({"h": "まちがえやすい！", "tip": "<br>".join(misses)})
    script = ""
    for t in lises: script += body_html(t["body"])

    base = dict(d=dn, no=no, ttl=plain(ttl), audio=audio, img=[img_name(p) for p in qpic] or None)
    kai = "<br>".join(bubs) or (asks[0] if asks else "")
    reasons = " ".join(" ".join(map(str, r)) for g in gens for r in g["rows"])
    out = []

    qtext_html = mk(prob)
    qtext_html = re.sub(r"(<br>\s*)+$", "", qtext_html)

    # ① 並べかえ
    mbr = re.search(r"〔([^〕]+[/／][^〕]+)〕", plain(prob))
    if mbr and ans:
        words = [w.strip() for w in re.split(r"[/／]", mbr.group(1)) if w.strip()]
        order = ans_words(ansA, words)
        if len(order) >= 3:
            pre, post = order_ctx(words, passages + scripts, prob)
            q = dict(base, id=f"{dn}-{qi}", type="order", tag="文法", gram=True, q=qtext_lead(qtext_html),
                     words=words, ans=order, pre=pre, post=post, kai=kai, more=more,
                     gp=detect_gp(" ".join([pre] + order + [post]), reasons))
            return [q]

    # ② 記号を選ぶ（ox あり）
    if oxs:
        rows = [r for t in oxs for r in t["rows"]]
        groups = {}
        for r in rows:
            sym = str(r[0]).strip()
            mm = re.match(r"[（(]([1-9])[)）]\s*(.+)", sym)
            key = int(mm.group(1)) if mm else 0
            groups.setdefault(key, []).append((mm.group(2).strip() if mm else sym, r))
        for key, rs in sorted(groups.items()):
            syms = [s for s, _ in rs]
            okc = [i for i, (_, r) in enumerate(rs) if r[2] == "○"]
            if len(okc) != 1 or len(rs) < 2: continue
            seg = prob
            if key:
                pp = re.split(r"[（(]([1-9])[)）]", mk(prob).replace("\n", " "))
                segs = {int(pp[i]): pp[i + 1] for i in range(1, len(pp) - 1, 2)} if len(pp) > 2 else {}
                seg = segs.get(key, prob)
            opts = None
            if all(re.fullmatch(r"[ア-エオA-DＡ-Ｄ]", s) for s in syms):
                opts = parse_opts(seg, syms)
            letters = False
            if opts:
                ch = opts
            elif all(re.fullmatch(r"【\s*[A-DＡ-Ｄ]\s*】|[A-DＡ-Ｄ]|[ア-エ]", s) for s in syms) and (qpic or re.fullmatch(r"【.*】", syms[0])):
                ch = syms; letters = True
            else:
                ch = [plain(r[1]) for _, r in rs]
            oxl = [[f"{s} {plain(r[1])}", r[2] == "○", (WHYL.get(r[3], r[3]) + "：" if r[3] else "") + plain(r[4])] for s, r in rs]
            m2 = [x for x in more]
            m2.insert(0, {"h": "選択肢を ○× にする", "ox": oxl})
            qq = qtext_lead(qtext_html) if not key else question_for(key, scripts, prob)
            if not opts and not letters:
                qq = qtext_lead(qtext_html)
            q = dict(base, id=f"{dn}-{qi}" + (f"-{key}" if key else ""), no=no + (f" ({key})" if key else ""),
                     type="choice", tag=tag_of(dn, ttl), q=qq, ch=ch, a=okc[0], letters=letters,
                     lab=[x.translate(str.maketrans("ＡＢＣＤ", "ABCD")) for x in syms] if opts else None,
                     kai=(mk(ox_reason(rs[okc[0]][1])) + ("<br>" + kai if kai and not key else "")) if key else kai,
                     ansText=f"{syms[okc[0]]}" + (f"　{ch[okc[0]]}" if not letters and ch[okc[0]] != syms[okc[0]] else ""),
                     more=m2, script=script or None)
            out.append(q)
        if out: return out

    # ③ 書く問題 → 選ぶ形（減点ミスを選択肢に）
    if ans and gens and ansA and len(ansA) <= 60 and re.search(r"[A-Za-z]", ansA):
        pa = split_parts(ansA)
        wr = {}
        for g in gens:
            for a, b, c in g["rows"]:
                mm = re.match(r"\s*[（(]([1-9])[)）]\s*(.+)", plain(a))
                k = int(mm.group(1)) if mm else 0
                for w in re.split(r"\s*[／/]\s*", mm.group(2) if mm else plain(a)):
                    w = w.strip(" ×")
                    if w: wr.setdefault(k, []).append(w)
        items = sorted(pa.items()) if pa else [(0, ansA)]
        qparts = split_parts(prob) if pa else None
        for k, right in items:
            right = right.strip()
            ds = [w for w in wr.get(k, []) if w.lower() != right.lower()]
            if len(right.split()) >= 4 and re.match(r"^[A-C]\s", right):
                # 「A Sunday B child C also」のような組 → まちがいを1か所入れた組を選択肢に
                tk = right.split(); full = []
                for w in ds:
                    if len(w.split()) != 1: continue
                    best = max(range(len(tk)), key=lambda i: difflib.SequenceMatcher(None, tk[i].lower(), w.lower()).ratio() if not re.fullmatch(r"[A-C]", tk[i]) else -1)
                    t2 = tk[:]; t2[best] = w; full.append(" ".join(t2))
                ds = full
            if pa: ds += [v for kk, v in items if kk != k]
            ds = list(dict.fromkeys(ds))[:3]
            if len(ds) < 2 or len(right) > 50: continue
            ch = [right] + ds
            if k:
                qq = "<b>(" + str(k) + ") に入るのは？</b><br>" + re.sub(r"[（(]" + str(k) + r"[)）]", '<span class="hl">（ ' + str(k) + ' ）</span>', qtext_lead(qtext_html))
            else:
                qq = qtext_lead(qtext_html)
            q = dict(base, id=f"{dn}-{qi}" + (f"-{k}" if k else ""), no=no + (f" ({k})" if k else ""), type="choice", mix=True,
                     tag="文法" if GRAM_WORDS.search(reasons) and dn != 1 else tag_of(dn, ttl), gram=bool(GRAM_WORDS.search(reasons)) and dn != 1,
                     q=qq, ch=ch, a=0, kai=kai or "", ansText=right, more=more, script=script or None,
                     gp=detect_gp(right + " " + plain(prob), reasons) if GRAM_WORDS.search(reasons) and dn != 1 else [])
            out.append(q)
        if out: return out

    # ③' 答えが記号1つ（絵・地図・年表など）→ 記号を選ぶ
    sym1 = re.sub(r"[\s　。]", "", plain(ans[0]["a"])) if ans else ""
    if re.fullmatch(r"[ア-エ]|[A-DＡ-Ｄ]", sym1):
        sym1 = sym1.translate(str.maketrans("ＡＢＣＤ", "ABCD"))
        syms = list("アイウエ") if sym1 in "アイウエ" else list("ABCD")
        opts = parse_opts(prob, syms) if syms[0] == "ア" else None
        ch = opts or syms
        q = dict(base, id=f"{dn}-{qi}", type="choice", tag=tag_of(dn, ttl), q=qtext_lead(qtext_html), ch=ch,
                 a=syms.index(sym1), letters=not opts, lab=syms if opts else None, kai=kai, ansText=sym1 + (("　" + ch[syms.index(sym1)]) if opts else ""),
                 more=more, script=script or None)
        return [q]

    # ④ 自分で考えて答え合わせ（英作文・日本語で書く問題など）
    if ans:
        tou = all_of("touan")
        model = mk(tou[0]["body"]) if tou else mk(ans[0]["a"])
        isw = bool(katas) or "英作文" in ttl or "英文" in ttl
        q = dict(base, id=f"{dn}-{qi}", type="self", tag="英作文" if isw else tag_of(dn, ttl), gram=isw,
                 q=qtext_lead(qtext_html), model=model, kai=kai, more=more, script=script or None,
                 gp=detect_gp(plain(model), reasons) if isw else [])
        return [q]
    return []

def ox_reason(r):
    return f"{r[0]} {r[1]} → <b>{r[4]}</b>"

def question_for(key, scripts, prob):
    # リスニング No.6 などの「Question N: …」を放送台本から
    for s in scripts:
        for t in toks(s):
            if t["kind"] == "sl":
                e = sl_en(t)
                m = re.match(rf"Question {key}\s*:\s*(.+)", e)
                if m: return f"<b>Question {key}:</b> " + html.escape(m.group(1))
    return f"<b>({key})</b>"

def qtext_lead(h):
    h = re.sub(r"<br>\s*(ア|イ|ウ|エ|A|B|C|D)[\s　].*$", "", h, flags=re.S) if h.count("<br>") > 2 else h
    return h.strip()

def tag_of(dn, ttl):
    if dn == 1: return "リスニング"
    if re.search(r"会話|せりふ|空欄.*文", ttl): return "会話"
    if re.search(r"単語|語を|1語", ttl): return "単語"
    if re.search(r"並べ|形|文法", ttl): return "文法"
    return "読解"

def order_ctx(words, sources, prob):
    pat = None
    for s in sources:
        for t in toks(s):
            if t["kind"] == "sl":
                e = sl_en(t)
                m = re.search(r"〔([^〕]+)〕", e)
                if m and set(w.strip().lower() for w in re.split(r"[/／]", m.group(1)) if w.strip()) == set(w.lower() for w in words):
                    pre = e[:m.start()].strip(); post = e[m.end():].strip()
                    pre = re.split(r"(?<=[.!?])\s+", pre)[-1] if pre else ""
                    post = re.split(r"(?<=[.!?])\s", post)[0] if post else ""
                    return pre, post
    # 問題文の2つ目の〔　〕
    t = plain(prob)
    m = list(re.finditer(r"([A-Za-z][^〔\n]{0,80})?〔[\s　]*〕([^\n]{0,80})", t))
    if m:
        return (m[-1].group(1) or "").strip(), (m[-1].group(2) or "").strip()
    return "", ""

# ---- 単語の例文 ----
def find_ex(e, sents):
    key = re.sub(r"～|人|\(.*?\)|（.*?）|\bbe\b|\bA\b|\bB\b|\bor\b", " ", e).strip()
    key = re.sub(r"\s+", " ", key)
    cands = [key] + sorted(key.split(" "), key=len, reverse=True)[:1]
    for k in cands:
        if len(k) < 2: continue
        stem = k if " " in k else (k[:-1] if len(k) > 5 and k.endswith("e") else k)
        rx = re.compile(r"\b" + re.escape(stem).replace(r"\ ", r"\s+") + r"[a-z]*", re.I)
        for s in sents:
            m = rx.search(s)
            if m and len(s) < 200:
                return html.escape(s[:m.start()]) + "<b>" + html.escape(m.group(0)) + "</b>" + html.escape(s[m.end():])
    return ""

def kind_of(e):
    if re.search(r"～|人|\bA\b", e) or re.match(r"(be|get|take|look|go|come|make|have|put|give|stand|according|thanks|in|at|on|for|a lot|more and|such as|as )\b", e): return "熟語"
    if " " in e.strip(): return "連語"
    return "単語"

# ---- 1冊ぶん ----
def main():
    d, sid, title, short, audio_prefix, outdir = sys.argv[1:7]
    sys.path.insert(0, os.path.join(R6, d))
    mods = sorted(m[:-3] for m in os.listdir(os.path.join(R6, d)) if re.match(r"d\d\.py$", m))
    qs, passages_all, words_all, daimon = [], {}, [], []
    sents = []
    for m in mods:
        D = getattr(importlib.import_module(m), m.upper())
        dn = D["n"]
        head = toks(D["head"])
        passages = [t for t in head if t["kind"] == "passage"]
        scripts = []
        for qc_tok in D["qs"]:
            for t in toks(qc_tok):
                for u in toks(t.get("body", "")):
                    if u["kind"] == "passage": passages.append(u)
                    if u["kind"] == "lis": scripts.append(u["body"])
        for t in head:
            if t["kind"] == "words": words_all += [(w, dn) for w in t["ws"]]
        pkey = None
        if passages:
            pkey = f"p{dn}"
            passages_all[pkey] = {"t": f"大問{dn}　" + plain(passages[0]["title"]), "h": "".join(f'<h4>{mk(p["title"])}</h4>' + body_html(p["body"]) for p in passages)}
        for p in passages:
            for t in toks(p["body"]):
                if t["kind"] == "sl": sents.append(sl_en(t))
        for s in scripts:
            for t in toks(s):
                if t["kind"] == "sl": sents.append(sl_en(t))
        daimon.append({"n": dn, "name": short_name(plain(D["title"])), "icon": ["🎧", "📝", "🎤", "💬", "📖", "✏️"][min(dn - 1, 5)]})
        for qi, qc_tok in enumerate(D["qs"], 1):
            qc = toks(qc_tok)[0]
            for q in build_q(qc, dn, sid, qi, [p["body"] for p in passages], scripts):
                if pkey and dn != 1: q["pass"] = pkey
                qs.append(q)
    # 単語・熟語・連語
    seen = set(); W = []
    for (e, k, mng), dn in words_all:
        e2 = plain(e); key = e2.lower()
        if key in seen or not e2 or not plain(mng): continue
        seen.add(key)
        W.append({"t": kind_of(e2), "e": e2, "k": plain(k), "m": plain(mng), "ex": find_ex(e2, sents)})
    # 文法（問題から）
    G = []
    for q in qs:
        if q["type"] == "order":
            right = " ".join(q["ans"])
            rnd = random.Random(q["id"])
            wrongs = set()
            for _ in range(200):
                p = q["ans"][:]; rnd.shuffle(p)
                s = " ".join(p)
                if s != right: wrongs.add(s)
                if len(wrongs) >= 3: break
            ch = [right] + sorted(wrongs)[:3]
            G.append({"t": "文法", "q": re.sub(r"\s+([.,?!])$", r"\1", (q["pre"] + " (　) " + q["post"]).strip()), "ch": ch, "a": 0,
                      "m": "〔 " + " / ".join(q["words"]) + " 〕を正しい順に", "ex": html.escape(q["pre"]) + " <b>" + html.escape(right) + "</b> " + html.escape(q["post"]), "gp": q.get("gp", [])})
        elif q["type"] == "choice" and q.get("gram") and q.get("mix"):
            gq = gram_q(q["q"], q["id"])
            if not gq: continue
            G.append({"t": "文法", "q": gq, "ch": q["ch"], "a": 0, "m": re.sub(r"<[^>]+>", "", q["kai"])[:90] or "答えの形を覚えよう", "ex": "<b>" + html.escape(q["ch"][0]) + "</b>", "gp": q.get("gp", [])})
    G = [g for g in G if g]
    data = {"title": title, "short": short, "audioBase": audio_prefix, "img": f"img/{sid}/", "daimon": daimon,
            "passages": passages_all, "qs": qs, "words": W + G, "auto": True}
    os.makedirs(os.path.join(outdir, "data"), exist_ok=True)
    js = (f"/* {title} タブレット演習・覚えるチェッカー用データ（tools/eigo_drill/conv.py で {d} から自動で作成）\n"
          f"   学習空間 深谷上柴教室（入試問題の著作権は出題者および各原著作者に帰属します） */\n"
          f"window.DRILL = window.DRILL || {{}};\nwindow.DRILL[{json.dumps(sid)}] = " + json.dumps(data, ensure_ascii=False, indent=0) + ";\n")
    js = js.replace("@IMG@", f"img/{sid}/")
    open(os.path.join(outdir, "data", sid + ".js"), "w").write(js)
    # 画像
    from PIL import Image
    idir = os.path.join(outdir, "img", sid); os.makedirs(idir, exist_ok=True)
    for n in sorted(IMGS):
        src = os.path.join(R6, "imgs", n)
        if not os.path.exists(src): print("⚠ 画像なし", n); continue
        im = Image.open(src).convert("RGB")
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.save(os.path.join(idir, img_name(n)), quality=82)
    kinds = {}
    for q in qs: kinds[q["type"]] = kinds.get(q["type"], 0) + 1
    print(sid, "問題", len(qs), kinds, "文法", sum(1 for q in qs if q.get("gram")), "単語など", len(W), "文法チェッカー", len(G), "画像", len(IMGS))

if __name__ == "__main__":
    main()
