# -*- coding: utf-8 -*-
"""正智深谷 英語「タブレット学習」（1問ずつ解く＋暗記チェッカー）のデータを作る（2026-12-16 ひろ先生の依頼）
使い方: python3 build.py            # 8セットすべて
        python3 build.py y2026_1    # 1セットだけ
出力: public/study/data/seichi-年-回-eigo.json、public/study/seichi-年-回-eigo.html、public/study/tei.css"""
import sys, os, re, json, random, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import extract, vis
from slash_data import S as SLASH
from kana_dic import kana_of
import tk, cover
PUB = os.path.join(HERE, "..", "..", "public", "study")
BOOKS = ["y2023_1", "y2023_2", "y2024_1", "y2024_2", "y2025_1", "y2025_2", "y2026_1", "y2026_2"]


def txt(s):
    return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def scope_css(css):
    """やさしい解説の CSS を .tei の中だけに効かせる"""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        sel, body = m.group(1).strip(), m.group(2)
        if sel.startswith("@"):
            continue
        sels = []
        for x in sel.split(","):
            x = x.strip()
            if x in ("html", "body", "html, body", "*"):
                x = ".tei" if x != "*" else ".tei *"
            elif x.startswith("body"):
                x = ".tei" + x[4:]
            else:
                x = ".tei " + x
            sels.append(x)
        body = body.replace('"BIZ UDPGothic"', 'inherit')
        out.append(", ".join(sels) + " {" + body + "}")
    return "\n".join(out)


def fill_blank(prob, word):
    lines = re.split(r"<br>", prob)
    # 書きかえは下の文、それ以外は（　）のある行
    for i in range(len(lines) - 1, -1, -1):
        if re.search(r"\(\s*[　 ]?\s*\)|（\s*[　 ]?\s*）", lines[i]):
            lines[i] = re.sub(r"\(\s*[　 ]?\s*\)|（\s*[　 ]?\s*）", f"<span class='ins'>{word}</span>", lines[i], count=1)
            break
    return "<br>".join(lines)


def example(d, en):
    """その語が出てきた本文の文（英文＋訳）。語の所を赤に"""
    keys = []
    e = re.sub(r"\s+", " ", re.sub(r"[～〜]|\(.*?\)|（.*?）", " ", en)).strip()
    e = re.sub(r"^(be|A|B) ", "", e).strip()
    if not e:
        return ""
    keys.append(e)
    if " " in e:
        keys.append(max(e.split(" "), key=len))
    for k in keys:
        pat = re.compile(r"(?<![A-Za-z])(" + re.escape(k) + r")(?![A-Za-z])", re.I)
        for D in d["dai"]:
            for p in D["paras"]:
                for s in p["s"]:
                    if pat.search(s[0]) and len(s[0]) < 160:
                        return "<span class='exl'>本文では</span>" + pat.sub(r"<span class='ins'>\1</span>", H.escape(s[0]), count=1) + f"<br><span class='exj'>{H.escape(s[1])}</span>"
    return ""


def checker(d, book):
    rnd = random.Random(book)
    cards = []
    words = {}
    for D in d["dai"]:
        for en, kana, ja in D["words"]:
            k = txt(en).lower()
            if k and k not in words and txt(ja):
                words[k] = (en, kana, ja)
    for cat in ("単語", "熟語・連語"):
        pool = [(k, v) for k, v in words.items() if (cat == "熟語・連語") == bool(re.search(r"[ ～〜]", txt(v[0])))]
        for k, (en, kana, ja) in pool:
            others = [txt(v[2]) for kk, v in pool if kk != k and txt(v[2]) != txt(ja)]
            if len(others) < 3:
                others += [txt(v[2]) for kk, v in words.items() if kk != k and txt(v[2]) != txt(ja)]
            dis = rnd.sample(sorted(set(others)), 3)
            ex = example(d, txt(en))
            # 答えの画面で、選択肢それぞれの「元の英語と発音」も見せる
            src = {}
            for kk, v in list(pool) + list(words.items()):
                src.setdefault(txt(v[2]), (txt(v[0]), v[1]))
            ow = [[txt(en), kana]] + [list(src[x]) for x in dis]
            cards.append({"cat": cat, "q": en, "say": re.sub(r"[～〜]", "", txt(en)).strip(), "kana": kana,
                          "opts": [txt(ja)] + dis, "a": 0, "ex": ex, "ow": ow,
                          "memo": f"<b>{en}</b>　<span class='kana'>{H.escape(kana)}</span><br>{ja}" + (f"<div class='ex'>{ex}</div>" if ex else "")})
    # 文法（適語選択・書きかえ）：入試問題の文をそのまま
    hints = []
    for D in d["dai"]:
        if D["typ"] in ("tekigo", "kakikae"):
            for q in D["qs"]:
                ai = [o["l"] for o in q["opts"]].index(q["ans"])
                w = q["opts"][ai]["t"]
                cards.append({"cat": "文法", "q": q["prob"], "say": "", "opts": [o["t"] for o in q["opts"]], "a": ai,
                              "memo": f"<div class='pt'>{q['ttl']}</div><div class='fl'>{fill_blank(q['prob'], w)}</div>"})
        if D["typ"] == "narabe":
            for q in D["qs"]:
                h = D.get("ask", {}).get(str(q["n"]))
                if h and h[1]:
                    hints.append((q, h[1]))
    # 並べかえの「使う形」
    hs = [h for _, h in hints]
    for q, h in hints:
        others = sorted({x for x in hs if txt(x) != txt(h)})
        if len(others) < 3:
            continue
        ja = q["ttl"]
        filled = " ".join(next(o["t"] for o in q["opts"] if o["l"] == c["l"]) for c in q["order"])
        en = re.split(r"<br>", q["prob"])[-1]
        en = re.sub(r"\(\s*[　 ]?\s*\)", f"<span class='ins'>{filled}</span>", en, count=1)
        cards.append({"cat": "文法", "q": f"<span class='ja'>{ja}</span><br><small>この文を英語にするときに使う形は？</small>", "say": "",
                      "opts": [h] + rnd.sample(others, 3), "a": 0, "memo": f"<div class='pt'>{h}</div><div class='fl'>{en}</div>"})
    # 文法：英語の選択肢それぞれの発音（カタカナ）
    for c in cards:
        if c["cat"] == "文法":
            ks = []
            for o in c["opts"]:
                k, miss = kana_of(o)
                for w in miss:
                    print("  ⚠ 発音なし:", w, "（kana_dic.py に足す）")
                ks.append(k)
            if any(ks):
                c["ok"] = ks
    for i, c in enumerate(cards):
        c["id"] = i
    return cards


def slash_lines(lines):
    """「英 / 英 = 日 / 日」→ [{spk, ch:[[英, 日, 答えか]]}]。[ ] は答え（かたまりをまたいでもよい）"""
    out = []
    for ln in lines:
        en, ja = ln.split(" = ", 1)
        spk = ""
        m = re.match(r"^([A-Z])：", en)
        if m:
            spk, en = m.group(1), en[m.end():]
        es, js = en.split(" / "), ja.split(" / ")
        inside = False
        ch = []
        for e, j in zip(es, js):
            ans = inside or "[" in e
            h = H.escape(e)
            if inside and "]" not in e:
                h = f"<span class='ins'>{h}</span>"
            else:
                if inside:
                    h = "<span class='ins'>" + h
                h = h.replace("[", "<span class='ins'>").replace("]", "</span>")
                if h.count("<span") > h.count("</span>"):
                    h += "</span>"
            if "[" in e:
                inside = e.rfind("[") > e.rfind("]")
            elif "]" in e:
                inside = False
            jj = H.escape(j).replace("[", "<span class='ins'>").replace("]", "</span>")
            ch.append([h, jj, ans])
        out.append({"spk": spk, "ch": ch})
    return out


ROLE = {0: "n", 1: "s", 2: "o", 3: "m", 4: "x"}


def order_scene(q):
    """並べかえ：完成した文を、かたまりごとに色分け（4番目が答え）"""
    en = re.split(r"<br>", q["prob"])[-1]
    pre, post = re.split(r"\(\s*[　 ]?\s*\)", en, maxsplit=1) if re.search(r"\(\s*[　 ]?\s*\)", en) else ("", "")
    items = []
    if txt(pre):
        items.append([txt(pre), "g", "", False])
    for i, c in enumerate(q["order"]):
        w = next(o["t"] for o in q["opts"] if o["l"] == c["l"])
        lab = (c["j"] or "") + ("（4番目）" if i == 3 else "")
        items.append([w, "x" if i == 3 else ROLE.get(c["c"] if isinstance(c["c"], int) else 0, "n"), lab, i == 3])
    if txt(post):
        items.append([txt(post), "g", "", False])
    return {"k": "blocks", "t": "完成した文（色はかたまり・光っているのが4番目）", "b": items,
            "cap": "うすい字は、はじめから書いてある語（数えない）。（　）の中だけ 1・2・3・<b>4番目</b> と数える。"}


def build(book):
    d = extract.run(book)
    y, k = d["year"], book[-1]
    sid = f"seichi-{y}-{k}-eigo"
    for D in d["dai"]:
        for q in D["qs"]:
            v = list(vis.get(book, D["X"], q["n"]) or [])
            if q.get("order"):
                v.append(order_scene(q))
            if v:
                q["vis"] = v
            q.pop("bub", None)
            sl = SLASH.get((book, D["X"], q["n"]))
            if sl:
                q["slash"] = slash_lines(sl)
    out = {"id": sid, "title": f"{y}年度 {d['kai']} 英語", "school": "正智深谷高校", "dai": d["dai"]}
    # 並べかえの hint を出すために asklist も入れる（checker 用）
    out["cards"] = checker(d, book)
    for D in d["dai"]:
        D.pop("ask", None)
    os.makedirs(os.path.join(PUB, "data"), exist_ok=True)
    json.dump(out, open(os.path.join(PUB, "data", sid + ".json"), "w"), ensure_ascii=False, separators=(",", ":"))
    open(os.path.join(PUB, sid + ".html"), "w").write(f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{out['school']} {out['title']} タブレット学習</title>
<link rel="stylesheet" href="eigo.css"><link rel="stylesheet" href="tei.css">
</head><body><div id="app" data-src="data/{sid}.json"></div><script src="eigo.js"></script></body></html>
""")
    n = sum(len(D["qs"]) for D in d["dai"])
    cats = {}
    for c in out["cards"]:
        cats[c["cat"]] = cats.get(c["cat"], 0) + 1
    nv = sum(1 for D in d["dai"] for q in D["qs"] if q.get("vis"))
    print(sid, "問題", n, "図解", nv, "チェッカー", cats)


if __name__ == "__main__":
    os.makedirs(PUB, exist_ok=True)
    open(os.path.join(PUB, "tei.css"), "w").write(scope_css(tk.CSS + cover.CSS2))
    for b in (sys.argv[1:] or BOOKS):
        build(b)
