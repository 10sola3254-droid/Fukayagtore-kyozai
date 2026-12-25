# -*- coding: utf-8 -*-
"""単元を Part ごとに分けるときの共通部分（2026-12-25 先生の指示：U5-1・U5-2 のように分割）。
番号のつけ方：Part 1 → -1、Part 2 → -2 …（教科書の Part の番号のまま）。Read and Think・Goal・Daily Life などは、すぐ前の番号の次。"""
import re
import model


def codes(D):
    """[(Part, 番号)]。例：Part 1→1、Part 2→2、Read and Think→3。Here We Go! 1 Unit 7 の Part 4→4。"""
    out, last = [], 0
    for P in D["parts"]:
        m = re.match(r"Part (\d+)$", P["name"])
        last = int(m.group(1)) if m else last + 1
        out.append((P, last))
    return out


def short(P):
    return re.sub(r"（.*?）", "", P["name"])


def unit_code(D, c):
    return "%s-%d" % (D["unit"], c)


def part_title(D, P, c):
    """教材名のはじめ。app.js の HONBUN_RE・honPart が読む形：NEW HORIZON 2 Unit 5-1〔Part 1｜p.60〕題名"""
    return "%s %s〔%s｜%s〕%s" % (D["book"], unit_code(D, c), short(P), P["pg"].rstrip("〜～"), P["sub"])


def where(D, e, hit=None):
    """語・連語 e が出てくる Part の番号（P["n"]）。"""
    def inn(P, f):
        return any(f(t) for t in [s["en"] for s in P["sens"]] + [k["en"] for k in P["kihon"]])
    for f in (lambda t: bool(model.find_word(t, hit or e)), lambda t: bool(model.fixed_run(e, t))):
        r = [P["n"] for P in D["parts"] if inn(P, f)]
        if r:
            return r
    return []
