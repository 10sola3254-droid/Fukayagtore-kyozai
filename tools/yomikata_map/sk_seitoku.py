# -*- coding: utf-8 -*-
"""東京成徳大深谷高校 国語（大問一 論説文・大問二 古文）の読み方マップ。 python3 shk.py seitoku 2026 out.pdf
根拠・傍線・題・解き方（型）は、くわしい解説 v3 の原稿（tools/tokyoseitoku_kokugo_v3/content/年.txt）から読む：
  「問 [[①]]傍線部…」＝傍線（赤わく）、「Q 本文 :: …[[根拠]]…」＝根拠（黄色）、「型 …」＝設問メモの解き方。
大問三（文法・語句）・大問四（漢字）は本文がないので作らない。"""
import os, re
import sk_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.join(HERE, "..", "..", "public", "materials")
KEYS = ["2026", "2025", "2024", "2023", "2022"]
NAME = "東京成徳大深谷"
QRE = r"[問間][一1１]"
QWORD = r"記号で答え|答えなさい|書きなさい|抜き出し|書き抜き|選びなさい"
KIND = C.kinds("22分", "22分", "12分")
for _k in ("論説文", "随筆", "説明文", "小説"):       # 解説の原稿は根拠が1問に1つくらい → 根拠の前後2列ずつ残す（うすくしすぎない）
    KIND[_k] = dict(KIND[_k], ctx=2)
KAN = "一二三四五六"
MINHL = 3            # 根拠の印が3つより少ないページは、うすくしない
CUT = re.compile(r"とありますが|とあるが|の指す|の説明|と「|について|の、ここで|の、|を現代|は誰|の理由|と同じ|の活用|の意味|とは|。")


def src(key):
    return os.path.join(M, "tokyoseitoku-%s-kokugo-mondai-r2.pdf" % key)


def label(key):
    return "%s年度" % key


def _clean(s):
    return re.sub(r"\*\*|__|（＝[^）]*）", "", s).strip()


def load(key):
    dais, cur, q = [], None, None
    for line in open(os.path.join(HERE, "..", "tokyoseitoku_kokugo_v3", "content", key + ".txt"), encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("== "):
            m = re.match(r"== 大問([一二三四五六])\s*(.*)", line)
            q = None
            if not m:
                cur = None
                continue
            cur = dict(n=KAN.index(m.group(1)) + 1, kind=C.kind_of(m.group(2)), title=m.group(2), pages=None, qs=[], memo={})
            dais.append(cur)
        elif line.startswith("@q"):
            m = re.match(r"@q[~!]?\s+大問[一二三四五六]\s+問(\d+)[^|]*\|\s*([^|]*)", line)
            q = int(m.group(1)) if m and cur else None
            if q:
                cur["memo"].setdefault(q, "<b>%s</b>" % _clean(m.group(2)))
        elif line.startswith("@"):
            q = None
        elif q and line.startswith("問 "):
            for m in re.finditer(r"\[\[[①-⑳]\]\]([^\[]+)", line):
                t = _clean(CUT.split(m.group(1))[0])[:16]
                if len(t) >= 4:
                    cur["qs"].append((q, "bs", t, None))
        elif q and line.startswith("Q ") and "::" in line:
            for m in re.finditer(r"\[\[(.+?)\]\]", line.split("::", 1)[1]):
                parts = [p for p in re.split(r"……|…|／", _clean(m.group(1))) if len(p) >= 4]
                if parts:
                    cur["qs"].append((q, "hl", max(parts, key=len), None))
        elif q and line.startswith("型 ") and "<br>" not in cur["memo"][q]:
            cur["memo"][q] += "<br>" + _clean(line[2:])
    return [d for d in dais if d["n"] <= 2 and any(x[1] == "hl" for x in d["qs"])]


def cover(key, dais):
    mins = {"古文": 12, "漢文": 12}
    times = [("大問%d %s" % (d["n"], d["kind"]), mins.get(d["kind"], 22), C.KCOL.get(d["kind"], "2E7D32"), 1) for d in dais]
    used = sum(t[1] for t in times)
    times += [("大問3 文法・語句", 7, "607D8B", 1), ("大問4 漢字", 5, "78909C", 1), ("見直し", max(2, 50 - used - 12), "CFD8DC", 0)]
    return C.cover(NAME, label(key), 50, times, "・".join("大問%d %s" % (d["n"], d["kind"]) for d in dais))
