# -*- coding: utf-8 -*-
"""r6 くわしい解説の原稿（tools/tokyoseitoku_eigo_r6/yYYYY/d1〜d7.py）を、HTML ではなく
部品のデータとして読み出す。core の関数を「部品を登録して ⟦番号⟧ を返す」ものに差しかえて import する。"""
import sys, os, re, types, importlib
R6 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tokyoseitoku_eigo_r6")
REG = []
def tok(kind, **kw):
    REG.append(dict(kind=kind, **kw)); return f"⟦{len(REG)-1}⟧"
def parts(s):
    """'⟦3⟧<b>x</b>⟦4⟧' → [部品, '<b>x</b>', 部品]"""
    out = []
    for p in re.split(r"(⟦\d+⟧)", s or ""):
        if not p: continue
        m = re.fullmatch(r"⟦(\d+)⟧", p)
        out.append(REG[int(m.group(1))] if m else p)
    return out

core = types.ModuleType("core")
c = core.__dict__
c.update(dict(
    QC={i: ("#eee", "#888") for i in range(0, 12)}, IMG="", CSS="", re=re,
    mk=lambda s: s, mkt=lambda s, label="問": s, chip=lambda n, text=None: "",
    sl=lambda en, ja, kana=None, spk=None, label="問": tok("sl", en=en, ja=ja, spk=spk),
    para=lambda t: tok("para", t=t),
    asklist=lambda rows: tok("asklist", rows=rows),
    words=lambda ws, title="": tok("words", ws=ws),
    passage=lambda title, body, how="": tok("passage", title=title, body=body),
    ph=lambda e, j, n, lb="": "", link=lambda n, rows, cap="": tok("link", rows=rows),
    bub=lambda t: tok("bub", t=t), ans=lambda a, note="": tok("ans", a=a, note=note),
    ox=lambda rows, head=None: tok("ox", rows=rows), miss=lambda t: tok("miss", t=t),
    chunks=lambda ps: tok("chunks", ps=ps), steps=lambda items, cap="": tok("steps", items=items, cap=cap),
    kata=lambda frames, exs=(), cap="", note="": tok("kata", frames=frames, exs=exs, note=note),
    touan=lambda h, body: tok("touan", h=h, body=body), gen=lambda rows, cap="": tok("gen", rows=rows),
    pic=lambda name, w="": tok("pic", name=name), pre=lambda t: tok("pre", t=t), lis=lambda title, body: tok("lis", title=title, body=body),
    hint=lambda t: tok("hint", t=t), prob=lambda t: tok("prob", t=t), askline=lambda t: tok("askline", t=t),
    qcard=lambda n, no, pt, ttl, body, color=None: tok("qcard", n=n, no=no, ttl=ttl, body=body),
    daihead=lambda *a, **k: "", page=lambda b: b, grp=lambda *ps: "".join(ps),
))
def ox_wrap(rows, head=("", "", "", "")): return tok("ox", rows=rows, head=head)
c["ox"] = ox_wrap

def load(year):
    sys.modules["core"] = core
    for m in list(sys.modules):
        if m == "common" or re.fullmatch(r"d\d", m): del sys.modules[m]
    sys.path[:0] = [os.path.join(R6, f"y{year}"), R6]
    import common
    common.tbl = lambda head, rows: tok("tbl", head=head, rows=rows)
    common.howto = lambda title, text: tok("howto", title=title, t=text)
    common.note = lambda t: tok("note", t=t)
    DS = []
    for i in range(1, 8):
        try:
            mod = importlib.import_module(f"d{i}")
        except ModuleNotFoundError:
            continue
        DS.append(getattr(mod, f"D{i}"))
    sys.path[:2] = []
    return DS
