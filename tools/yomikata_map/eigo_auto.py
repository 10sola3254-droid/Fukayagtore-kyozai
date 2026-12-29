# -*- coding: utf-8 -*-
"""英語：くわしい解説 r6 のデータ（tools/nyushi_eigo_r6/yXXXX/dN.py）から、読み方マップのページを自動で組む。
- 本文の1文ずつ（sl / S の英文）を問題用紙の文字とてらし合わせる（英数字だけでくらべる）。
- 根拠 [[問:…]] が入っている文 → 黄色。段落のはじめの文 → ふつうの字（keep_para=True の大問）。ほか → うすい字。
- ヒントは ASK（聞かれること・見る所）から。d_XXXX.py の OV で、ページごとに書きかえ・足しができる。"""
import ast
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
R6 = os.path.join(HERE, "..", "nyushi_eigo_r6")


def read_r6(key, n):
    """→ (ASK のリスト, [(文（{{ }} はそのまま）, {問}, 段落のはじめか)])"""
    return parse(open(os.path.join(R6, key, "d%d.py" % n), encoding="utf-8").read())


def parse(t):
    """解説データの文字列 → (ASK, 文のリスト)。私立（shi.py）からも使う。"""
    m = re.search(r"ASK\w*\s*=\s*asklist\(\[(.*?)\]\)", t, re.S)
    ask = ast.literal_eval("[" + m.group(1) + "]") if m else []
    sents = []
    first = True
    for mm in re.finditer(r'\b(para|sl|S)\(\s*"((?:[^"\\]|\\.)*)"', t):
        if mm.group(1) == "para":
            first = True
            continue
        en = ast.literal_eval('"' + mm.group(2) + '"')
        en = re.sub(r"［[^］]*］", "", en)
        en = re.sub(r"\[\[(\w+):", lambda x: "\x01%s\x02" % x.group(1), en).replace("]]", "\x03")
        cur, qs, opened = [], set(), None
        for ch in [c.strip() for c in en.split(" / ")]:
            for x in re.finditer(r"\x01(\w+)\x02|\x03", ch):
                if x.group(1):
                    opened = x.group(1)
                    if opened.isdigit():
                        qs.add(int(opened))
                else:
                    opened = None
            if opened and opened.isdigit():
                qs.add(int(opened))
            p = re.sub(r"\x01\w+\x02|\x03", "", ch).strip()
            if re.fullmatch(r"[【〔（\[].{0,6}[】〕）\]]", p) and not cur and sents:      # 【 B 】だけ → 前の文につける
                s0, q0, f0 = sents[-1]
                sents[-1] = (s0 + " " + p, q0 | qs, f0)
                qs = set()
                continue
            cur.append(p)
            tail = re.sub(r"[【〔（][^】〕）]*[】〕）]\s*$", "", re.sub(r"\{\{|\}\}", "", p)).strip()
            if re.search(r"[.?!][\"”’')]*$", tail):
                sents.append((" ".join(cur), qs, first))
                cur, qs, first = [], set(), False
                if opened and opened.isdigit():
                    qs.add(int(opened))
        if cur:
            sents.append((" ".join(cur), qs, first))
            first = False
    return ask, sents


def variants(text):
    """問題用紙では空らんの所・答えが入っている所がある → いくつかの形でさがす。"""
    a = re.sub(r"\{\{|\}\}", "", text)
    b = re.sub(r"\{\{.*?\}\}", "", text)
    nb = lambda t: re.sub(r"[【〔（\[][^】〕）\]]{0,5}[】〕）\]]", "", t)
    out = []
    for v in (a, b, nb(a), nb(b)):
        L = letters(v)
        if L and L not in out:
            out.append(L)
    return out


def letters(s):
    return re.sub(r"[^A-Za-z0-9]", "", s)


def bold_en(s):
    """ヒントの中の英語を太字に。"""
    return re.sub(r"[A-Za-z][A-Za-z0-9'’,.?!]*(?:[ ～][A-Za-z0-9'’,.?!～]+)*", lambda m: "<b>%s</b>" % m.group(0), s)


def hint_for(a, meta, last):
    """ASK（番号, 聞かれること, 見る所）→ ヒント。並べかえ・英作文は、答えの形を書かずに「どこを読むか」だけにする。"""
    n, what, where = a[0], a[1], a[2]
    if "〔" in what or "並べかえ" in what:
        return "〔　〕のある<b>1文だけ</b>読む。前後の語とつながる形を考える。"
    if last and meta["name"] == "会話文":
        return "<b>問題の中の会話だけ</b>読めば書ける。本文は読まなくてOK。"
    if "3文以上" in what or "文以上" in what:
        return "<b>下線の質問だけ</b>読めば書ける。本文より先に書いてもOK。"
    if re.search(r"」の[2-9２-９]語|の[2-9２-９]語$|[2-9]語ずつ", what):
        return "下線・空らんのある<b>1文だけ</b>読む。日本語の意味に合う形を考える。"
    return bold_en(where)


def make_pages(src, d):
    dj = json.load(open(d.SRC.replace(".pdf", ".daimon.json"), encoding="utf-8"))
    pages = []
    for dai, meta in d.DAI.items():
        ask, sents = read_r6(d.R6, dai)
        pis = [i for i, x in enumerate(dj["pages"]) if x == dai]
        # 問題用紙の英数字だけの列（ページごと）
        idx = {}
        for pi in pis:
            st, _ = src.chars(pi)
            pos = [i for i, c in enumerate(st) if c.isascii() and c.isalnum()]
            idx[pi] = ("".join(st[i] for i in pos), pos)
        found = {pi: [] for pi in pis}
        k, cur = 0, 0
        miss = []
        for text, qs, first in sents:
            hit = None
            for L in variants(text):
                if len(L) < 3:
                    continue
                for kk in range(k, len(pis)):
                    s, pos = idx[pis[kk]]
                    a = s.find(L, cur if kk == k else 0)
                    if a < 0 and len(L) > 30:                       # 途中に番号などが入るとき：はじめと終わりでさがす
                        a0 = s.find(L[:14], cur if kk == k else 0)
                        a1 = s.find(L[-14:], a0 + 14) if a0 >= 0 else -1
                        if a0 >= 0 and 0 < a1 - a0 < len(L) * 1.35:
                            hit = (kk, a0, a1 + 14)
                            break
                    if a >= 0:
                        hit = (kk, a, a + len(L))
                        break
                if hit:
                    break
            if not hit:
                miss.append((re.sub(r"[{}]", "", text)[:60], sorted(qs)))
                continue
            k, a, b = hit
            cur = b
            s, pos = idx[pis[k]]
            found[pis[k]].append((pos[a], pos[b - 1] + 1, qs, first))
        for t, q in miss:
            print("  %s 大問%d：見つからない文 %s%s" % ("⚠" if q else "△", dai, t, " ← 根拠の文！問%s" % q if q else ""))
        npage = sum(1 for pi in pis if found[pi] or pi in pis)
        part = 0
        for pi in pis:
            st, rs = src.chars(pi)
            fs = found[pi]
            c = dict(pno=pi, dai=dai, time=meta["time"], sub=meta.get("sub"))
            part += 1
            c["title"] = "読み方マップ　大問%d %s" % (dai, meta["name"]) + (" %s" % "①②③④⑤"[part - 1] if len(pis) > 1 else "")
            order = []
            b0 = b1 = 0
            if fs:
                b0, b1 = min(f[0] for f in fs), max(f[1] for f in fs)
                # 文の終わりの 【 C 】 なども本文に入れる
                m = re.match(r"[【〔（]?[A-Za-z]?[】〕）]", st[b1:b1 + 3])
                c["body"] = ("#", b0, b1)
                c["read"] = [(tuple(sorted(f[2])), "#", f[0], f[1]) for f in fs if f[2]]
                if meta.get("keep_para"):
                    c["keep"] = [("#", f[0], f[1]) for f in fs if f[3] and not f[2]]
                    c["keep_t"] = meta.get("keep_t", "段落のはじめの文（話の流れ）")
            # 1ページに場面が2つあるとき：場面の間の〔注〕・設問は、うすくしない
            lab_all = [m.start() for m in re.finditer(r"問[1-9１-９]", st) if rs[m.start()].x0 < 84]
            fss = sorted(fs)
            nof = []
            for (a0, a1, _q, _f), (n0_, n1_, _q2, _f2) in zip(fss, fss[1:]):
                if n0_ - a1 > 12 and ("〔注〕" in st[a1:n0_] or any(a1 <= x < n0_ for x in lab_all)):
                    nof.append(("#", a1, n0_))
            if nof:
                c["nofade"] = nof
            head = st[:b0] if fs else st[:200]
            # 日本語の説明（リード文）／〈 〉の場面
            e = head.find("点）")
            if e >= 0 and not fs and pi != pis[0]:              # 設問だけのページ：「（4点）」は説明の文ではない
                e = -1
            if e >= 0:
                s0 = 0
                mm = re.search(r"次[はの]", head)
                if mm:
                    s0 = mm.start()
                c["lead"] = ("#", s0, e + 2)
                c["lead_t"] = meta.get("lead_t", "<b>だれが・何について</b>話す？ 日本語なので5秒で。")
                order.append("lead")
            elif fs and "〈" in head and "〉" in head:
                c["lead"] = ("#", head.index("〈"), head.index("〉") + 1)
                c["lead_title"] = "〈　〉の場面を読む"
                c["lead_t"] = "〈　〉の中は<b>場面の説明</b>。だれが・何の話をするかがわかる。"
                order.append("lead")
            # 設問の番号（左はしの 問N）
            qlab = [(m.start(), int(m.group(1).translate(str.maketrans("１２３４５６７８９", "123456789"))))
                    for m in re.finditer(r"問([1-9１-９])", st) if rs[m.start()].x0 < 84
                    and (m.start() >= b1 or any(a <= m.start() < b for _h, a, b in nof))]
            # 〔注〕
            n0 = st.find("〔注〕", b1)
            if n0 >= 0 and rs[n0].x0 > 110:                     # リード文の中の「〔注〕があります」ではない
                n0 = st.find("〔注〕", n0 + 1)
            if n0 >= 0:
                n1 = min([q[0] for q in qlab if q[0] > n0] or [len(st)])
                while n1 > n0 and rs[n1 - 1].y1 > 782 and st[n1 - 1].isdigit():
                    n1 -= 1
                c["notes"] = ("#", n0, n1)
                c["notes_t"] = "<b>日本語だけ</b>上から見る。話の中身が見えてくる。"
                order.append("notes")
            qnums = [q for _, q in qlab]
            c["qnums"] = qnums
            ev = sorted(set(q for f in fs for q in f[2]))
            show = sorted(set(qnums) | set(ev)) or [a[0] for a in ask]
            hints = [(a[0], hint_for(a, meta, a is ask[-1])) for a in ask if a[0] in show]
            c["hints"] = hints
            if not fs and "notes" in order:
                c["notes_t"] = "本文の前に、<b>日本語だけ</b>上から見る。"
            order.append("qs")
            if not qnums:
                c["qs_title"] = "設問を先に見る（次のページ）"
            c["qs_t"] = meta.get("qs_t", "何を聞かれるかを見て、さがす言葉に○。")
            if fs:
                order.append("body")
                c["body_t"] = meta.get("body_t", "札（問1 など）の所で、その問題を解く。")
            else:
                c["qs_t"] = "本文を読む前に、ここを見る。"
            c["order"] = order
            c["tip"] = meta.get("tip_last") if (pi == pis[-1] and meta.get("tip_last")) else meta.get("tip")
            if fs and not c.get("read"):
                c["tip"] = "この場面には、設問の答えの根拠がありません。<b>〈　〉と最初の1文</b>で話をつかんだら、すぐ設問へ進みます。"
            ov = getattr(d, "OV", {}).get(pi, {})
            for kk, v in ov.items():
                if kk.startswith("+"):
                    c[kk[1:]] = list(c.get(kk[1:], [])) + list(v)
                elif kk == "hint":                              # {問: 文}
                    c["hints"] = [(q, v.get(q, h)) for q, h in c["hints"]]
                else:
                    c[kk] = v
            pages.append(c)
    return pages


def digest(key):
    """確かめ用：ページごとに、黄色の文・うすい文のはじめを出す。"""
    import importlib
    from ym import Src
    d = importlib.import_module("d_" + key)
    src = Src(d.SRC, sort_h=True)
    for c in make_pages(src, d):
        st, _ = src.chars(c["pno"])
        print("== p%d %s  order=%s" % (c["pno"] + 1, c["title"][6:], c["order"]))
        for q, h in c["hints"]:
            print("   問%d %s" % (q, re.sub("<[^>]+>", "", h)))
        if c.get("body"):
            for qs, _x, i0, i1 in c.get("read", []):
                print("   黄 問%s: %s" % (",".join(map(str, qs)), st[i0:i1][:90]))


if __name__ == "__main__":
    import sys
    digest(sys.argv[1])
