# -*- coding: utf-8 -*-
"""正智深谷高校 国語（大問一〜三）の読み方マップ。 python3 shk.py seichi 2026-1 out.pdf
根拠・傍線・解き方は、くわしい解説 r5 のデータ（tools/seichi_kokugo2026_r5/s年_回.py）をそのまま使う。大問四（国語の知識）は本文がないので作らない。"""
import os, re
import sk_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
KEYS = ["2026-1", "2026-2", "2025-1", "2025-2", "2024-1", "2024-2", "2023-1", "2023-2"]
NAME = "正智深谷"
QRE = r"[問間][一1]"
QWORD = r"記号で答え|答えなさい|書きなさい|抜き出し|選びなさい|解答番号|マークしなさい"
KIND = C.kinds("15分", "15分", "10分")
for _k in ("論説文", "随筆", "説明文", "小説"):       # 根拠の前後2列ずつ残す（うすくしすぎない）
    KIND[_k] = dict(KIND[_k], ctx=2)


def src(key):
    return os.path.join(M, "seichi-%s-kokugo-mondai.pdf" % key)


def label(key):
    y, k = key.split("-")
    return "%s年度 第%s回" % (y, k)


KAN = {k: i + 1 for i, k in enumerate("一二三四五六七八九十")}
MINHL = 4            # 根拠の印が4つより少ないページは、うすくしない
_STR = r'"((?:[^"\\]|\\.)*)"'


def r4marks(key):
    """前の版の解説（tools/seichi_kokugo_r4/k年_回.py）から {大問: {問: (根拠の言葉…, 傍線, 解き方)}}。
    where=[ex("場所", "本文…[[根拠]]…")] の [[ ]] が根拠、問題文の「――線部Ｂ「…」」が傍線、rule= が解き方。"""
    path = os.path.join(HERE, "..", "seichi_kokugo_r4", "k%s.py" % key.replace("-", "_"))
    if not os.path.exists(path):
        return {}
    t = open(path, encoding="utf-8").read()
    secs = [(m.start(), KAN[m.group(1)]) for m in re.finditer(r'^[A-Z]+ = dict\(id="([一二三四五])"', t, re.M)]
    out = {}
    for k, (p0, n) in enumerate(secs):
        sec = t[p0:secs[k + 1][0] if k + 1 < len(secs) else len(t)]
        qs = [(m.start(), m.group(1)) for m in re.finditer(r'\bQ\("問([一二三四五六七八九十])', sec)]
        for j, (q0, qk) in enumerate(qs):
            blk = sec[q0:qs[j + 1][0] if j + 1 < len(qs) else len(sec)]
            hl = []
            for m in re.finditer(r"ex\(\s*" + _STR + r"\s*,\s*" + _STR, blk):
                for x in re.findall(r"\[\[(.+?)\]\]", m.group(2)):
                    parts = [p for p in re.split(r"……|…", re.sub(r"<[^>]+>", "", x)) if len(p) >= 5]
                    if parts:
                        hl.append(max(parts, key=len))
            bs = re.search(r"――線部[^「]{0,3}「([^」]{4,})」", blk)
            rule = re.search(r"rule=" + _STR, blk)
            out.setdefault(n, {})[KAN[qk]] = (hl, bs.group(1)[:16] if bs else None, re.sub(r"\\(.)", r"\1", rule.group(1)) if rule else None)
    return out


def load(key):
    d = os.path.join(HERE, "..", "seichi_kokugo2026_r5")
    k = key.replace("-", "_")
    out = C.load_api(d, "s" + k, src(key), apidir=d, mock=("kobun", "r4load", "kobun_data", "kd" + k))
    out = [x for x in out if x["n"] <= 3]
    r4 = r4marks(key)
    for D in out:                                   # r5 にない根拠・傍線・解き方を、r4 から足す
        for q, (hl, bs, rule) in r4.get(D["n"], {}).items():
            have = [x[2] for x in D["qs"] if x[0] == q]
            for ph in hl:
                if not any(ph[:8] in h or h[:8] in ph for h in have):
                    D["qs"].append((q, "hl", ph, None))
            if bs and not any(x[0] == q and x[1] == "bs" for x in D["qs"]):
                D["qs"].append((q, "bs", bs, None))
            if rule and q in D["memo"] and "<br>" not in D["memo"][q]:
                D["memo"][q] += "<br>" + rule
        D["qs"] = [x for x in D["qs"] if not (x[1] == "bs" and len(x[2]) < 4)]
    return out


def cover(key, dais):
    mins = {"古文": 10, "漢文": 10}
    times = [("大問%d %s" % (d["n"], d["kind"]), mins.get(d["kind"], 15), C.KCOL.get(d["kind"], "2E7D32"), 1) for d in dais]
    used = sum(t[1] for t in times)
    times += [("大問4 国語の知識", 5, "607D8B", 1), ("見直し", 50 - used - 5, "CFD8DC", 0)]
    return C.cover(NAME, label(key), 50, times, "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais))
