# -*- coding: utf-8 -*-
"""正智深谷 英語 r6data → タブレット学習用の JSON（問題・選択肢・答え・解説・やさしい解説・単語）
使い方: python3 extract.py y2026_1 out.json"""
import sys, os, importlib, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, "..", "seichi_eigo_teinei")
sys.path.insert(0, T)
sys.path.insert(0, os.path.join(T, "r6data"))
import shim
sys.modules["sg"] = shim
sys.modules["core"] = shim
import conv, tk
from shim import pieces, REG

CIRC = "①②③④⑤⑥⑦⑧⑨"


def M(s):
    return conv.M(s)


def strip_choices(prob_raw):
    """prob の文字列から CH の部品を取り出す → (本文HTML, 選択肢のリスト)"""
    chs, txt = [], ""
    for kind, a, k in pieces(prob_raw):
        if kind == "CH":
            chs = list(a)
        else:
            txt += conv.render(kind, a, k)
    return txt, chs


def opt_label(o):
    m = re.match(r"^\s*([①-⑨ア-エ])\s*(.*)$", o)
    return (m.group(1), m.group(2)) if m else ("", o)


def card_data(reg, ctx):
    kind, a, k = reg
    n, ttl, body = a[0], a[1], a[2]
    P = {}
    for pk, pa, pkw in pieces(body):
        P.setdefault(pk, []).append((pa, pkw))
    prob_raw = P["prob"][0][0][0] if "prob" in P else ""
    ptxt, chs = strip_choices(prob_raw)
    ans_raw = conv.clean(conv.R(P["ans"][0][0][0])) if "ans" in P else ""
    rows = P["ox"][0][0][0] if "ox" in P else []
    opts = []
    for o in chs:
        lab, t = opt_label(conv.clean(conv.R(o)))
        opts.append({"l": lab, "t": tk.mk(t)})
    if not opts:
        # 選択肢が問題文の中に書いてあるとき（会話文の共通の選択肢・並べかえ）
        m = re.search(r"(<div[^>]*>|<br>)\s*(①[^<]*(?:<br>[^<]*)*)(</div>)?\s*$", ptxt)
        if m:
            seg = re.sub(r"<br>", "　", m.group(2))
            for part in re.findall(r"([①-⑨])\s*([^①-⑨]+)", seg):
                opts.append({"l": part[0], "t": tk.mk(part[1].strip(" 　"))})
            ptxt = ptxt[:m.start()]
    if not opts and rows:
        for r in rows:
            opts.append({"l": r[0], "t": ""})
    # 正解：答えの先頭の記号
    al = re.match(r"^\s*([①-⑨ア-エ])", re.sub("<[^>]+>", "", ans_raw))
    correct = al.group(1) if al else None
    if correct is None:
        for r in rows:
            if r[2] == "○" and not (len(r) > 5 and r[5] is False):
                correct = r[0]
        for r in rows:
            if len(r) > 5 and r[5]:
                correct = r[0]
    ox = []
    for r in rows:
        why = r[3]
        ox.append({"l": r[0], "t": tk.mk(conv.clean(conv.R(r[1]))), "m": r[2],
                   "why": conv.TAGX.get(why, (None, why))[1] if why in conv.TAGX else why,
                   "w": tk.mk(conv.clean(conv.R(r[4]))), "hl": bool(r[5]) if len(r) > 5 else (r[2] == "○")})
    miss = [tk.mk(conv.clean(conv.R(pa[0]))) for pa, _ in P.get("miss", [])]
    ask = tk.mk(conv.clean(conv.R(P["askline"][0][0][0]))) if "askline" in P else ""
    bub = [tk.mk(conv.clean(conv.R(pa[0]))) for pa, _ in P.get("bub", [])]
    teinei = conv.build_card(reg, ctx)
    order = None
    if "order_fig" in P:
        order = []
        for e, j, c in P["order_fig"][0][0][0]:
            e = re.sub(r"<[^>]+>|\{\{|\}\}", "", conv.clean(conv.R(e))).strip()
            mm = re.match(r"([①-⑨])", e)
            order.append({"l": mm.group(1) if mm else "", "j": tk.mk(conv.clean(conv.R(j))), "c": c if "{{" not in str(c) else 4})
    hits = conv.find_sents(ctx["paras"], n) if ctx["paras"] else []
    chunks = []
    for pa, _ in P.get("chunks", []):
        for e, j, c in pa[0]:
            chunks.append([tk.mk(conv.clean(conv.R(e))), tk.mk(conv.clean(conv.R(j))), c])
    return {"chunks": chunks, "n": n, "ttl": tk.mk(conv.clean(ttl)), "prob": tk.mk(conv.clean(ptxt)), "opts": opts, "ans": correct,
            "ansText": tk.mk(ans_raw), "ask": ask, "ox": ox, "miss": miss, "bub": bub, "teinei": teinei,
            "hits": [[p, s] for p, s in hits], "order": order}


def run(book):
    M_ = importlib.import_module(book)
    try:
        EX = importlib.import_module("extra." + book).__dict__
    except ModuleNotFoundError:
        EX = {}
    out = {"year": M_.YEAR, "kai": M_.KAI, "dai": []}
    for i, D in enumerate(M_.DAI):
        X = D["n"]
        typ = conv.dtype(D["title"])
        ask, paras, words = {}, [], []
        for pk, pa, pkw in pieces(D["head"]):
            if pk == "asklist":
                for r in pa[0]:
                    ask[r[0]] = (r[1], r[2])
            if pk == "passage":
                paras = conv.read_passage(pa[1])
            if pk == "words":
                words += [[tk.mk(conv.clean(conv.R(w[0]))), w[1], tk.mk(conv.clean(conv.R(w[2])))] for w in pa[0]]
        ctx = dict(X=X, typ=typ, ask=ask, paras=paras, title=D["title"], first=False,
                   story=EX.get("STORY", {}).get(X, ""), ov=EX.get("OV", {}).get(X, {}))
        qs = []
        for q in D["qs"]:
            idx = int(shim.MARK.fullmatch(q).group(1))
            qs.append(card_data(REG[idx], ctx))
        P = []
        for p in paras:
            ss = []
            for e, j, sp in p["sents"]:
                ce = re.sub(r"\[\[(\d+:)?|\]\]|\{\{|\}\}", "", e).replace("|", "／")
                cj = re.sub(r"\[\[(\d+:)?|\]\]|\{\{|\}\}", "", j).replace("|", "／")
                es, js = [x.strip() for x in ce.split(" / ")], [x.strip() for x in cj.split(" / ")]
                ch = [[a, b] for a, b in zip(es, js)] if len(es) == len(js) else [[" ".join(es), " ".join(js)]]
                ss.append([" ".join(es), " ".join(js), sp, ch])
            P.append({"t": p["t"], "s": ss})
        out["dai"].append({"X": X, "title": tk.mk(D["title"]), "typ": typ, "story": ctx["story"] or conv.DEFSTORY.get(typ, ""),
                           "paras": P, "words": words, "qs": qs, "ask": {str(k): [v[0], v[1]] for k, v in ask.items()}})
    return out


if __name__ == "__main__":
    d = run(sys.argv[1])
    json.dump(d, open(sys.argv[2], "w"), ensure_ascii=False)
    for D in d["dai"]:
        bad = [q["n"] for q in D["qs"] if not q["ans"] or not q["opts"]]
        print(D["X"], D["typ"], re.sub("<[^>]+>", "", D["title"]), len(D["qs"]), "words", len(D["words"]), "paras", len(D["paras"]), "BAD" if bad else "", bad)
