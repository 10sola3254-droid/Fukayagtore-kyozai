# -*- coding: utf-8 -*-
"""私立（スキャンの問題用紙）の国語 読み方マップ。 python3 shk.py nousan 2026-1 out.pdf   # 学校のデータ＝sk_<学校>.py
- 問題用紙は画像だけ → 縦書き OCR（jpn_vert）の語の位置を使う。
- 根拠（黄色）と傍線部（赤わく）は、くわしい解説のデータ（sk_*.py の load が返す）を、OCR の文字とあいまい一致でさがす。
- 根拠のない列はうすくする。下に「設問メモ」（その問題の題と解き方の1行）。"""
import importlib
import json
import os
import re
import sys

import pymupdf

from ym import Sheet, write_daimon, nz
from shi import WSrc, CJK
import eigo
import kokugo

KAN = {c: i for i, c in enumerate("一二三四五六七八九十", 1)}


class VSrc(WSrc):
    """縦書きの OCR。ふりがな・線のごみ（細い語）は入れない。あいまい一致つき。"""

    def __init__(self, path, **kw):
        kw.setdefault("lang", "jpn_vert")
        kw.setdefault("psm", "5")
        super().__init__(path, **kw)
        self.mode = {}                 # ページ → "b"（ページ全体で読む）／"c"（列のかたまりごとに読む）

    def use(self, pi, mode):
        if self.mode.get(pi, "b") != mode:
            self.mode[pi] = mode
            self._c.pop(pi, None)
            self.words.pop(pi, None)

    def chars(self, pi):
        if pi in self._c:
            return self._c[pi]
        st, rs = super().chars(pi)
        ws = self.words[pi]
        wd = sorted(w[3].width for w in ws if CJK.search(w[2]))
        med = wd[len(wd) // 2] if wd else 9                       # 本文の字のはば（ふりがなは半分くらい）
        H = self.doc[pi].rect.height
        ws = [w for w in ws if w[3].y1 < H * 0.945 and (w[3].y0 + w[3].y1) / 2 < H * 0.93]      # 下の帯（学校名・ページ）は入れない
        keep = [w for w in ws if (w[3].width >= med * 0.66 or not CJK.search(w[2])) and (CJK.search(w[2]) or re.search(r"[A-Za-z0-9「」『』（）。、]", w[2]))
                and not re.fullmatch(r"[|｜!！lI1\]\[」「]+", w[2])]
        s2, r2, w2 = [], [], []
        for c0, c1, t, r in keep:
            n0 = len(s2)
            s2.extend(st[c0:c1])
            r2.extend(rs[c0:c1])
            w2.append((n0, len(s2), t, r))
        s2 = [c.translate(str.maketrans("　", " ")) for c in s2]
        self._c[pi] = ("".join(s2), r2)
        self.words[pi] = w2
        return self._c[pi]

    def fuzzy(self, pi, phrase, start=0):
        """いちばん似ている所 (一致率, i0, i1)。同じ字のならびが多い場所だけくらべる（速くするため）。"""
        import difflib
        s, _ = self.chars(pi)
        ph = nz(phrase)
        n = len(ph)
        if not n or len(s) < 2:
            return None
        pos = {}
        for j, ch in enumerate(ph):
            pos.setdefault(ch, []).append(j)
        vote = {}
        for i in range(start, len(s)):
            for j in pos.get(s[i], ()):
                for d in (-1, 0, 1):
                    vote[i - j + d] = vote.get(i - j + d, 0) + 1
        best = None
        sm = difflib.SequenceMatcher(None, autojunk=False)
        sm.set_seq2(ph)
        for k, _v in sorted(vote.items(), key=lambda x: -x[1])[:8]:
            k = max(start, k)
            for dn in (0, -1, 1, -2, 2, 3):
                w = s[k:k + n + dn]
                if len(w) < max(1, n - 2):
                    continue
                sm.set_seq1(w)
                r = sm.ratio()
                if best is None or r > best[0]:
                    best = (r, k, k + len(w))
        return best


def best_marks(src, qs, pis, qre, qword=None):
    """ページごとに、読み方 b（ページ全体）／c（列のかたまりごと）のうち印が多く見つかるほうを選んでから、印をさがす。
    → (印, 見つからない数, 本文のページ)"""
    import contextlib
    import io
    res = {}
    for mode in ("b", "c"):
        for pi in pis:
            src.use(pi, mode)
        pp, lim = passage_pages(src, pis, qre, qword)
        with contextlib.redirect_stdout(io.StringIO()):
            mk, miss = find_marks(src, qs, pp, lim)
        res[mode] = (mk, miss, pp)
        if mode == "b" and miss == 0:
            break
    if len(res) == 2:
        cnt = {m: {} for m in res}
        for m, (mk, _x, _p) in res.items():
            for q, kind, p, i0, i1 in mk:
                cnt[m][p] = cnt[m].get(p, 0) + 1
        for pi in pis:
            src.use(pi, "c" if cnt["c"].get(pi, 0) > cnt["b"].get(pi, 0) else "b")
        pp, lim = passage_pages(src, pis, qre, qword)
        with contextlib.redirect_stdout(io.StringIO()):
            mk, miss = find_marks(src, qs, pp, lim)
        if miss > min(res["b"][1], res["c"][1]):                  # まぜるとかえって減る → 少ないほうにそろえる
            mode = "b" if res["b"][1] <= res["c"][1] else "c"
            for pi in pis:
                src.use(pi, mode)
    else:
        for pi in pis:
            src.use(pi, "b")
    pp, lim = passage_pages(src, pis, qre, qword)
    mk, miss = find_marks(src, qs, pp, lim)
    if any(src.mode.get(pi, "b") == "c" for pi in pis):
        print("  ・読み方 %s" % "".join(src.mode.get(pi, "b") for pi in pp))
    return mk, miss, pp


def passage_pages(src, pis, qre, qword=None):
    """大問のページのうち本文があるページ（設問が始まるページまで）と、そのページごとの本文の終わり。"""
    out, lim = [], {}
    for n, pi in enumerate(pis):
        st, _ = src.chars(pi)
        skip = 0
        if n == 0:
            skip = head_end(st) + 30
        q = qstart(src, pi, qre, skip, qword)
        if q is None:
            out.append(pi)
            lim[pi] = len(st)
            continue
        if q > 40:
            out.append(pi)
            lim[pi] = q
        break
    return out, lim


def find_marks(src, qs, pis, lim=None):
    """→ [(問, 種類 'hl'/'bs', ページ, i0, i1)]。ぴったり → あいまい（0.62 以上、短い言葉は 0.75 以上）。前のページを優先。"""
    out, miss = [], 0
    for q, kind, phrase, hint in qs:
        tgt = None
        if "｜" in phrase:                                        # 「印をつける言葉｜そのあとに続く文」：同じ言葉が何回も出るとき、続きの文で場所を決める
            tgt, phrase = phrase.split("｜", 1)[0], phrase.replace("｜", "")
        ph = nz(re.sub(r"<[^>]+>", "", phrase))
        if len(ph) < 2:
            continue
        hit = None
        cand = [hint] if hint in pis else pis
        for pi in cand:
            s, _ = src.chars(pi)
            k = s.find(ph, 0, (lim or {}).get(pi, len(s)))
            if k >= 0:
                hit = (1.0, pi, k, k + len(ph))
                break
        need = 0.55 if len(ph) >= 10 else 0.62 if len(ph) >= 8 else 0.75
        if not hit:
            for pi in cand:
                r = src.fuzzy(pi, ph)
                if r and r[2] > (lim or {}).get(pi, 10 ** 9) + 2:  # 設問の中（引用）は使わない
                    r = None
                if r and (hit is None or r[0] > hit[0]):
                    hit = (r[0], pi, r[1], r[2])
                if hit and hit[0] >= max(need, 0.8):               # 設問の中の引用より、先に出てくる本文を使う
                    break
        if not hit or hit[0] < need:
            miss += 1
            print("  %s 見つからない 問%d %s「%s」%s" % ("⚠" if kind == "hl" else "△", q, "根拠" if kind == "hl" else "傍線", ph[:22], " (%.2f)" % hit[0] if hit else ""))
            continue
        if hit[0] < 0.8 and os.environ.get("YM_LAB"):
            print("    %.2f 問%d %s「%s」→「%s」" % (hit[0], q, kind, ph[:24], src.chars(hit[1])[0][hit[2]:hit[3]][:24]))
        if tgt:
            hit = hit[:3] + (min(hit[3], hit[2] + len(nz(tgt))),)
        out.append((q, kind) + hit[1:])
    return out, miss


QWORD = re.compile(r"解答番号|マークしなさい|次から選|次の中から|記号で答え|答えなさい|抜き出し|書きなさい")


def head_end(st):
    """大問の最初のページで、本文が始まる文字の番号。前の大問の設問がページのはじめに残っているときは、
    ページの途中にある「次の文章を読んで、…答えなさい。」のあと。"""
    k = max((m.end() for m in re.finditer(r"なさい[。.]?|答えよ[。.]?", st[:260])), default=0)
    hs = [m for m in re.finditer(r"(文章|古文|漢文|文)を?読(んで|み)[、,]?[^。]{0,30}(なさい|答えよ)[。.]?", st) if m.start() > 260]
    if hs and not re.search(r"(文章|古文|漢文|文)を?読(んで|み)", st[:260]):
        k = hs[0].end()
    return k


def qstart(src, pi, qre, skip=0, qword=None):
    """このページで設問が始まる文字の番号（なければ None）。①列の上にある「問一」 ②設問の決まり文句（解答番号・次から選び…）のある列。"""
    st, rs = src.chars(pi)
    if not rs:
        return None
    top = min(r.y0 for r in rs)
    for x in re.finditer(qre, st):
        if x.start() >= skip and rs[x.start()].y0 < top + 70:
            return x.start()
    e = re.search(r"による[)）]|[（(]注[)）記]", st[skip:])          # 出典「（○○『…』による）」・（注）＝本文の終わり
    if e:
        return skip + (e.end() if e.group(0).startswith("による") else e.start())
    m = (qword or QWORD).search(st, skip)
    if not m:
        return None
    k = m.start()
    starts = [0]                                                  # 列のはじめ
    for i in range(1, len(st)):
        if abs((rs[i].x0 + rs[i].x1) - (rs[i - 1].x0 + rs[i - 1].x1)) > 10:
            starts.append(i)
    cs = [s for s in starts if s <= k]
    c0 = cs[-1]
    if len(cs) > 1 and not re.match(r"[問間]", st[c0:c0 + 2]) and re.match(r"[問間]", st[cs[-2]:cs[-2] + 2]):
        c0 = cs[-2]
    return c0 if c0 >= skip else k


def body_range(src, pi, first, mk, qre, qword=None):
    """このページの本文の範囲。はじめ：大問の最初のページは「…答えなさい。」のあと。終わり：列の上のほうにある「問一」の前。"""
    st, rs = src.chars(pi)
    if not rs:
        return 0, 0
    top = min(r.y0 for r in rs)
    b0, b1 = 0, len(st)
    if first:
        b0 = head_end(st)
    q = qstart(src, pi, qre, b0 + 30, qword)
    if q is not None:
        b1 = q
    return b0, b1


def build(school, key, out):
    d = importlib.import_module("sk_" + school)
    src = VSrc(d.src(key), **getattr(d, "OCR", {}))
    src.vmerge = getattr(d, "VMERGE", 0)
    dj = json.load(open(d.src(key).replace(".pdf", ".daimon.json"), encoding="utf-8"))
    dais = d.load(key)          # [dict(n=1, kind='論説文', title, pages=[0はじまり…] or None, qs=[(問, 種類, 言葉, ページ or None)], memo={問: 文})]
    wide = src.doc[0].rect.width > src.doc[0].rect.height          # 問題用紙が横長 → マップも横向き
    S = Sheet(land=wide)
    if wide:
        import sk_common
        kokugo.cover_land(S, sk_common.land(d.cover(key, dais), dais), 1)
    else:
        eigo.cover(S, d.cover(key, dais), 1)
    pageno, dm, tot_miss = 1, [], 0
    for D in dais:
        allp = [i for i, x in enumerate(dj["pages"]) if x == D["n"]]
        pis = [p for p in (D.get("pages") or allp) if 0 <= p < len(src.doc)]
        qword = re.compile(d.QWORD) if hasattr(d, "QWORD") else None
        mk, miss, pages = best_marks(src, D["qs"], pis, d.QRE, qword)
        tot_miss += miss
        if not mk:
            print("  ⚠ 大問%d：印が1つもない" % D["n"])
            continue
        meta = d.KIND[D["kind"]]
        nhl = sum(1 for m in mk if m[1] == "hl")
        if nhl < max(3, 0.6 * len(D["memo"])) and meta.get("fade", True):
            # 解説データの根拠が少ない大問：うすくすると「読まなくてよい」とまちがえる → 印だけ出す
            print("  ・大問%d：根拠の印が少ない（%d）→ うすくしない" % (D["n"], nhl))
            meta = dict(meta, fade=False, legend=[x for x in meta["legend"] if x[0] != "s"])
        home = {}
        for q, kind, p, i0, i1 in mk:                             # 設問メモを出すページ：傍線のページ、なければ最後の根拠
            if kind == "bs" and q not in home:
                home[q] = p
        for q, kind, p, i0, i1 in mk:
            if q not in home or (kind == "hl" and not any(m[0] == q and m[1] == "bs" for m in mk)):
                home[q] = max(home.get(q, 0), p)
        n = -1
        npg = 0
        for p in pages:
            _b0, _b1 = body_range(src, p, p == pages[0] and p == pis[0], mk, d.QRE, qword)
            shown = not (_b1 - _b0 < 220 and not any(m[2] == p for m in mk))
            npg += shown
            if shown and getattr(d, "MEMOALL", False):          # 印のない問の設問メモは、本文の最後のページ（作るページのうち最後）に
                lastp = p
        if getattr(d, "MEMOALL", False):
            for q in D["memo"]:
                home.setdefault(q, lastp)
        for pi in pages:
            st, rs = src.chars(pi)
            b0, b1 = body_range(src, pi, pi == pages[0] and pi == pis[0], mk, d.QRE, qword)
            if pi == pages[-1] and b1 == len(st) and len(pis) > len(pages):
                # 本文の最後のページなのに終わりが読めない → 最後の印の2列先までを本文とする（その先は、うすくしない）
                last = max((m[4] for m in mk if m[2] == pi), default=0)
                k, ncol = last, 0
                while k < len(st) - 1 and ncol < 3:
                    if abs((rs[k + 1].x0 + rs[k + 1].x1) - (rs[k].x0 + rs[k].x1)) > 10:
                        ncol += 1
                    k += 1
                b1 = max(b0, min(b1, k))
            if b1 - b0 < 220 and not any(m[2] == pi for m in mk):   # 本文の残りが数行だけで、印もないページは作らない
                continue
            good = [r for r in rs]
            x0, x1 = min(r.x0 for r in good), max(r.x1 for r in good)
            y0, y1 = min(r.y0 for r in good), max(r.y1 for r in good)
            W, H = src.doc[pi].rect.width, src.doc[pi].rect.height
            keep = []
            if pi == pages[0] and b1 > b0:                         # 大問の最初のページ：はじめの5列は、うすくしない（話題・場面をつかむ）
                xs, k = [], b0
                while k < b1 and len(xs) < 6:
                    xc = round((rs[k].x0 + rs[k].x1) / 2)
                    if not xs or abs(xs[-1] - xc) > 5:
                        xs.append(xc)
                    k += 1
                keep = [("#", b0, max(b0 + 1, k - 1))]
            memo = [(q, D["memo"][q]) for q in sorted(D["memo"]) if home.get(q) == pi]
            rows = (len(memo) + 1) // 2
            c = dict(dai=D["n"], pno=pi, time=meta["time"], sub="本文 %dページ" % npg if npg > 1 else None,
                     title="読み方マップ　大問%d %s%s" % (D["n"], D["kind"], " " + "①②③④⑤⑥⑦⑧⑨⑩"[min(n + 1, 9)] if npg > 1 else ""),
                     clip=(max(0, x0 - 10), max(0, y0 - 10), min(W, x1 + 12), min(H, y1 + 10)),
                     body=("#", b0, b1), keep=keep, cards=meta["cards"], legend=meta["legend"], conj=meta.get("conj", []),
                     allring=meta.get("allring", []), fade=meta.get("fade", True), ctx=meta.get("ctx", 1), minread=getattr(d, "MINREAD", None),
                     memo=memo, memo_cols=2, memo_wide=True, memo_size=7.8, bottom=22 + 46 * rows if memo else 8)
            if sum(1 for m in mk if m[2] == pi and m[1] == "hl") < getattr(d, "MINHL", 1):   # 根拠の印がない（少ない）ページ：うすくしない（「読まなくてよい」とまちがえる）
                c["fade"] = False
            if wide:
                c.update(memo_cols=3 if len(memo) > 3 else None, memo_wide=False, bottom=(30 + 44 * (-(-len(memo) // 3)) if len(memo) > 3 else 100) if memo else 10)
                if not c["memo_cols"]:
                    c.pop("memo_size")
            pageno += 1
            n += 1
            kokugo.kokugo_page(S, src, c, mk, pageno)
            dm.append((D["n"], [q for q, _h in memo]))
    S.save(out)
    write_daimon(out, dm)
    return tot_miss


if __name__ == "__main__":
    build(*sys.argv[1:4])
