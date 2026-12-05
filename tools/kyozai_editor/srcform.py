# -*- coding: utf-8 -*-
"""文字列の「中身」と、ソースファイルに書かれている形（エスケープつき）を対応させる。"""


def _quote(seg):
    raw = seg.lstrip("rRbBuUfF")
    return raw[:3] if raw[:3] in ('"""', "'''") else raw[:1]


def _transforms(seg):
    q = _quote(seg)
    israw = seg[:2].lower().find("r") >= 0 and seg.lstrip("rRbBuUfF") != seg
    ts = [lambda s: s]
    if not israw:
        def esc(s, q=q):
            s = s.replace("\\", "\\\\").replace("\n", "\\n")
            return s.replace(q, "\\" + q) if len(q) == 1 else s
        ts.append(esc)
        if len(q) == 1:
            ts.append(lambda s, q=q: s.replace(q, "\\" + q))
    return ts


def find(run, seg):
    """seg（ソース上の文字列リテラル全体）の中で run がちょうど1回出てくる書き方を返す（なければ None）。"""
    for t in _transforms(seg):
        f = t(run)
        if seg.count(f) == 1:
            return f
    return None


def to_src(new, found, run, seg):
    """find が見つけた書き方と同じエスケープで、新しい中身 new をソースに書ける形にする。"""
    ts = _transforms(seg)
    # 元の文字列に特別な文字がなく、そのまま書いてあった場合も、新しい文字列の " や改行はエスケープする
    if len(ts) > 1 and ts[1](run) == run == found:
        return ts[1](new)
    for t in ts:
        if t(run) == found:
            return t(new)
    return new
