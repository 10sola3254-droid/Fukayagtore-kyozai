# -*- coding: utf-8 -*-
"""くわしい解説（tools/nousan_eigo）・とてもていねいな解説（tools/nousan_eigo_teinei）のデータから、
1問ずつ学習ページに使う部品を取り出す。
  python3 extract.py 2026_1 out.json
大問3〜5 の各問：問題文・選択肢・答え・解説1（くわしい解説の中身）・解説2（とてもていねいな解説の中身）
大問4・5：本文（スラッシュ訳）HTML・単語表 HTML・単語リスト"""
import sys, os, re, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
KW = os.path.join(HERE, "..", "nousan_eigo")
KT = os.path.join(HERE, "..", "nousan_eigo_teinei")
key = sys.argv[1]
MARK = "\x00"


def load(dir_, name, modname):
    spec = importlib.util.spec_from_file_location(modname, os.path.join(dir_, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------- くわしい解説 ----------
sys.path.insert(0, KW)
import core, common  # noqa
out = {"key": key, "daimon": {}}
orig = {k: getattr(common, k) for k in dir(common) if not k.startswith("_")}
for n in (3, 4, 5):
    for k, v in orig.items():
        setattr(common, k, v)
    rec = {"words": [], "words_html": "", "passage_html": "", "qs": [], "cur": {}}
    cur = rec["cur"]

    def ch(*xs):
        cur["choices"] = list(xs)
        return MARK
    def prob(t):
        cur["prob"] = t
        return ""
    def ans(a, note=""):
        cur.setdefault("ans", []).append(a)
        return orig["ans"](a, note)
    def ox(rows, head=None):
        cur.setdefault("ox", [list(r) for r in rows])
        return orig["ox"](rows) if head is None else orig["ox"](rows, head)
    def qcard(nn, no, pt, ttl, body, color=None):
        p = cur.pop("prob")
        chs = cur.pop("choices", None)
        if chs is None:
            # 選択肢が文の中に ①…②… と書いてあるとき
            i = p.index("①")
            chs = [x.strip().rstrip("　").strip() for x in re.split(r"(?=[①②③④⑤⑥])", re.sub(r"<br>", " ", p[i:])) if x.strip()]
            p = p[:i]
        p = re.sub(r"(<br>\s*)+$", "", p.split(MARK)[0])
        q = dict(no=no, ttl=ttl, color=color or nn, prob=core.mk(p).strip(), choices=chs,
                 ans=cur.pop("ans"), lv1=body, ox=cur.pop("ox", []))
        rec["qs"].append(q)
        return ""
    def words(ws, title="この大問の単語"):
        rec["words"] = [list(w) for w in ws]
        h = orig["words"](ws, title)
        rec["words_html"] = h
        return h
    def sl(en, ja, kana=None, spk=None, label="問"):
        rec.setdefault("sents", []).append(dict(en=en, ja=ja, para=len(rec.setdefault("paras", [])) - 1))
        return orig["sl"](en, ja, kana, spk, label)
    def para(t):
        rec.setdefault("paras", []).append(t)
        return orig["para"](t)
    def note(t):
        rec["note"] = t
        return orig["note"](t)
    def passage(title, body, how=None):
        h = orig["passage"](title, body) if how is None else orig["passage"](title, body, how)
        rec["passage_html"] = h
        rec["ptitle"] = title
        return h
    for k, v in dict(ox=ox, ch=ch, chl=ch, prob=prob, ans=ans, qcard=qcard, words=words, passage=passage, sl=sl, para=para, note=note).items():
        setattr(common, k, v)
    D = getattr(load(os.path.join(KW, f"y{key}"), f"d{n}", f"_kw{n}"), f"D{n}")
    rec.pop("cur")
    rec["title"] = D["title"]
    out["daimon"][n] = rec
for k, v in orig.items():
    setattr(common, k, v)
out["css1"] = core.CSS + common.CSS_ADD

# ---------- とてもていねいな解説 ----------
sys.path.insert(0, KT)
import nt, tk  # noqa
nt.KEY = key
for mod in (nt, tk):
    mod.mondai = lambda t, ja="": ""
    mod.qhead = lambda no, title, pt, first=False: ""
for n in (3, 4, 5):
    m = load(os.path.join(KT, f"y{key}"), f"d{n}", f"_kt{n}")
    cards = m.CARDS[1:]
    qs = out["daimon"][n]["qs"]
    assert len(cards) == len(qs), (n, len(cards), len(qs))
    for q, c in zip(qs, cards):
        q["lv2"] = c
    out["daimon"][n]["head2"] = m.CARDS[0]
out["css2"] = tk.CSS + "\n" + nt.tk.CSS[len(tk.CSS):] if False else tk.CSS
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for n in (3, 4, 5):
    d = out["daimon"][n]
    print(n, d["title"], len(d["qs"]), "問", [q["ans"] for q in d["qs"]], len(d["words"]), "語")
