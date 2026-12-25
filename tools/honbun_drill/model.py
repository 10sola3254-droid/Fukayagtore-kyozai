# -*- coding: utf-8 -*-
"""本文読みとりガイド（raw/*.json）→ 問題づくり用のデータ。"""
import json, os, re, glob
import ov

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = {"nh": "NEW HORIZON", "hwg": "Here We Go!"}
KEYS = ["1-nh-u7", "1-nh-u8", "1-nh-u9", "1-nh-u10", "1-hwg-u7", "1-hwg-u8",
        "2-nh-u5", "2-nh-u6", "2-nh-u7", "2-hwg-u5", "2-hwg-u6", "2-hwg-u7", "2-hwg-u8"]

KATA = "ァ-ヶー"
PLACE = {"〜", "～", "…", "A", "B"}
POSS = r"(?:my|your|his|her|its|our|their)"
BE = r"(?:am|is|are|was|were|be)"


def words_of(s):
    return re.findall(r"[A-Za-z][A-Za-z'’\-]*", s)


def norm(s):
    return re.sub(r"[^a-z0-9']+", " ", s.lower().replace("’", "'")).strip()


def find_word(en, w, nth=1):
    """en の中の語句 w（nth 番目）の位置 (start, end)。なければ None。"""
    pat = re.compile(r"(?<![A-Za-z])" + re.escape(w) + r"(?![A-Za-z])")
    ms = list(pat.finditer(en))
    if len(ms) < nth:
        ms = list(re.compile(pat.pattern, re.I).finditer(en))
    return (ms[nth - 1].start(), ms[nth - 1].end()) if len(ms) >= nth else None


def parse_rengo(t):
    out = []
    for piece in re.split(r"。", t):
        piece = piece.strip()
        if not piece:
            continue
        m = re.match(r"^([^" + KATA + r"…]+?)\s*([" + KATA + r"][" + KATA + r" ・/／]*)?\s*…\s*(.+)$", piece)
        if m and re.search(r"[A-Za-z]", m.group(1)):
            out.append(dict(e=m.group(1).strip(), k=(m.group(2) or "").strip(), m=m.group(3).strip(), note=""))
        elif out:
            out[-1]["note"] += piece + "。"
        else:
            out.append(dict(e="", k="", m="", note=piece, bad=True))
    return out


def kana_fix(kana, en):
    """行の折り返しで切れたカタカナをつなぎ直す。語の数と合えば (行, 語ごとの読み)。"""
    ws = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-\.,]*", en)
    parts = kana.split("\n")
    best = None
    for mask in range(1 << max(len(parts) - 1, 0)):
        s = parts[0]
        for i, p in enumerate(parts[1:]):
            s += ("" if mask >> i & 1 else " ") + p
        if len(s.split()) == len(ws):
            best = s
            break
    if best:
        return best, list(zip([re.sub(r"[.,]+$", "", w) for w in ws], best.split()))
    return " ".join(parts) if len(parts) == 1 else "".join(p if i == 0 else p for i, p in enumerate([parts[0]] + [(" " + x) for x in parts[1:]])), None


def fixed_run(e, en):
    """連語 e の決まった語（〜・A・B をのぞく）が、文 en の中で連続して出る所 (start,end,text)。
    動詞の形のちがい（think → thinking、take → taking）、one's → her、be → is なども合わせる。"""
    e = re.sub(r"（.*?）", "", e)
    jp = bool(re.search(r"[ぁ-んァ-ヶ一-龥]", e))
    toks = re.findall(r"[A-Za-z][A-Za-z'’\-]*|〜|～|…|[ぁ-んァ-ヶ一-龥]+", e)
    toks = ["〜" if re.match(r"[ぁ-んァ-ヶ一-龥]", w) or w == "be" else w for w in toks]
    runs, cur = [], []
    for w in toks:
        if w in PLACE:
            if cur:
                runs.append(cur)
            cur = []
        else:
            cur.append(w)
    if cur:
        runs.append(cur)
    runs.sort(key=lambda r: -len(r))
    def wp(w, first, multi):
        if w == "one's":
            return POSS
        if w == "be":
            return BE
        if first and multi and len(w) >= 3:
            stem = w[:-1] if w.endswith("e") else w
            return "(?:" + re.escape(w) + "(?:s|es|ed|d)?|" + re.escape(stem) + w[-1] + "?ing|" + re.escape(stem) + "ing)"
        return re.escape(w)
    for r in runs:
        if jp and len(r) < 2:
            continue
        pat = r"(?<![A-Za-z])" + r"\s+".join(wp(w, i == 0, len(r) > 1) for i, w in enumerate(r)) + r"(?![A-Za-z])"
        m = re.search(pat, en, re.I)
        if m:
            return m.start(), m.end(), en[m.start():m.end()]
    return None


def load(key):
    U = json.load(open(os.path.join(HERE, "raw", key + ".json"), encoding="utf-8"))
    g, bk, un = key.split("-")
    head = U["head"]
    m = re.match(r"(Unit \d+)\s*(.*?)\s*本文", head[1])
    D = dict(key=key, id=bk + g + un, grade=int(g), book=BOOK[bk] + " " + g, unit=un.upper().replace("U", "Unit "),
             uname=(m.group(2) if m else ""), pages=head[3].split("\u3000")[-1] if len(head) > 3 else "",
             topic=head[4] if len(head) > 4 else "", patterns=U["patterns"], parts=[], table=U["rengo"])
    D["title"] = D["book"] + " " + D["unit"]
    mj = json.load(open(os.path.join(HERE, "..", "..", "public", "materials.json"), encoding="utf-8"))
    nm = next(x["細かい単元"] for x in mj if x.get("URL") == "materials/english-honbun-%s-sp.pdf" % key)
    D["full"], _, par = nm.partition(" 本文読みとりガイド")
    D["paren"] = par
    cnt = dict(S=0, N=0, K=0)
    oS, oN, oK = ov.S.get(key, {}), ov.N.get(key, {}), ov.K.get(key, {})
    warn = []
    for pi, p in enumerate(U["parts"]):
        name = re.sub(r"^Unit \d+\s*", "", p["title"]).strip() or p["title"]
        sub = re.sub(r"^教科書p[\.\d〜～\-]+\s*", "", p["sub"]).strip()
        pg = re.match(r"^教科書(p[\.\d〜～\-]+)", p["sub"])
        P = dict(n=pi + 1, name=name, sub=sub, pg=pg.group(1) if pg else "", kihon=[], sens=[],
                 shiji=[], narabe=[], rengo=[], qa=[], nq=[], bunpo=[])
        D["parts"].append(P)
        for q in p["kihon"]:
            cnt["K"] += 1
            o = oK.get(cnt["K"])
            en = q["en"]
            item = dict(n=cnt["K"], en=en, ja=q["ja"])
            if o:
                src = en.split(" — ")[0] if o[0] in en.split(" — ")[0] else en
                pos = find_word(en, o[0])
                if not pos:
                    warn.append("K%d 空らんの語がない: %s / %s" % (cnt["K"], o[0], en))
                else:
                    item.update(blank=o[0], ds=list(o[1:4]), why=o[4], pos=pos)
            P["kihon"].append(item)
        for si, s in enumerate(p["sens"]):
            kl, kw = kana_fix(s["kana"], s["en"])
            S = dict(i=si, sp=s["sp"], en=s["en"], ja=s["ja"], kana=kl, kw=kw)
            P["sens"].append(S)
            for a in s["ann"]:
                k, t = a["k"], a["t"]
                if k == "指示語":
                    cnt["S"] += 1
                    o = oS.get(cnt["S"], "x")
                    if o is None:
                        continue
                    lhs, _, rhs = t.partition("＝")
                    lhs = re.sub(r"^\d+つ目の\s*", "", lhs.strip())
                    rhs = re.split(r"[。／]", rhs.strip())[0].strip()
                    if o == "x":
                        warn.append("S%d の選択肢がない" % cnt["S"])
                        continue
                    tgt, nth = lhs, 1
                    if len(o) > 4:
                        tgt = o[4]
                        if "#" in tgt:
                            tgt, nth = tgt.split("#")[0], int(tgt.split("#")[1])
                    pos = find_word(s["en"], tgt, nth)
                    if not pos:
                        warn.append("S%d 下線の語がない: %s / %s" % (cnt["S"], tgt, s["en"]))
                        continue
                    P["shiji"].append(dict(n=cnt["S"], si=si, word=s["en"][pos[0]:pos[1]], pos=pos, ans=o[0] or rhs, ds=list(o[1:4]), raw=t))
                elif k == "並べかえ":
                    ch = [c for c in a["chunks"]]
                    joined = norm(" ".join(c[0] for c in ch))
                    full = norm(s["en"])
                    item = dict(si=si, chunks=ch, note=a["note"])
                    ix = full.find(joined)
                    if ix >= 0 and len(ch) >= 3:
                        # もとの文の中での位置（語の数で数える）
                        fw = re.findall(r"\S+", s["en"])
                        nw = [norm(w) for w in fw]
                        jw = joined.split()
                        st = None
                        flat, own = [], []
                        for wi, w in enumerate(nw):
                            for x in w.split():
                                flat.append(x); own.append(wi)
                        for b in range(len(flat) - len(jw) + 1):
                            if flat[b:b + len(jw)] == jw:
                                st = (own[b], own[b + len(jw) - 1]); break
                        if st:
                            item.update(ok=True, pre=" ".join(fw[:st[0]]), post=" ".join(fw[st[1] + 1:]), body=" ".join(fw[st[0]:st[1] + 1]))
                    P["narabe"].append(item)
                elif k == "連語":
                    for r in parse_rengo(t):
                        if r.get("bad"):
                            warn.append("連語が読めない: " + t); continue
                        r["si"] = si
                        fr = fixed_run(r["e"], s["en"])
                        if fr:
                            r["pos"] = (fr[0], fr[1]); r["hit"] = fr[2]
                        P["rengo"].append(r)
                elif k == "答え方":
                    m2 = re.match(r"^Q\.\s*(.+?)\s*A\.\s*(.+)$", t)
                    if not m2:
                        warn.append("答え方が読めない: " + t); continue
                    a2 = m2.group(2).strip()
                    ans, note = a2, ""
                    for mm in reversed(list(re.finditer(r"[.!?)](?=\s|$)", a2))):
                        pre_, rest = a2[:mm.end()], a2[mm.end():].strip()
                        if re.fullmatch(r"[\x00-\x7f’…—]*", pre_) and (not rest or re.search(r"[^\x00-\x7f’…—]", rest)):
                            ans, note = pre_.strip(), rest
                            break
                    P["qa"].append(dict(si=si, q=m2.group(1).strip(), a=ans, note=note))
                elif k == "日本語で答える":
                    cnt["N"] += 1
                    o = oN.get(cnt["N"])
                    m2 = re.match(r"^Q\.\s*(.+?)\s*A\.\s*(.+)$", t)
                    if not (o and m2):
                        warn.append("N%d が読めない/選択肢がない" % cnt["N"]); continue
                    P["nq"].append(dict(n=cnt["N"], si=si, q=m2.group(1).strip(), ans=o[0], ds=list(o[1:4])))
                else:
                    P["bunpo"].append(dict(si=si, k=k, t=t))
    D["warn"] = warn
    return D


if __name__ == "__main__":
    import sys
    for key in KEYS:
        D = load(key)
        c = lambda f: sum(len(p[f]) for p in D["parts"])
        nar = sum(1 for p in D["parts"] for x in p["narabe"] if x.get("ok"))
        ren = sum(1 for p in D["parts"] for x in p["rengo"] if x.get("pos"))
        kk = sum(1 for p in D["parts"] for x in p["kihon"] if x.get("blank"))
        print(D["id"], D["title"], D["uname"], D["pages"], "| 指示語", c("shiji"), "並べかえ", nar, "/", c("narabe"), "連語", ren, "/", c("rengo"), "QA", c("qa"), "日本語", c("nq"), "基本文", kk)
        for w in D["warn"]:
            print("   ⚠", w)
        if len(sys.argv) > 1:
            for p in D["parts"]:
                print("  ", p["n"], p["name"], "|", p["sub"], p["pg"])
                for x in p["qa"]: print("      QA", x["q"], "→", x["a"])
                for x in p["rengo"]: print("      連", x["e"], "|", x["k"], "|", x["m"], "|", x.get("hit"), "|", x["note"])
                for x in p["narabe"]:
                    if not x.get("ok"): print("      ×並", [c[0] for c in x["chunks"]], "∥", p["sens"][x["si"]]["en"])
