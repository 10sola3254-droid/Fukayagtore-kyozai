# -*- coding: utf-8 -*-
"""東京成徳 英語「1問ずつ学習」のデータを、r6 くわしい解説の原稿から作る。
python3 conv.py 2025  → public/study/tokyoseitoku-2025-eigo-data.js
足りない所（書く問題の選択肢・英文のスラッシュ訳・暗記チェッカーの文法）は extra/yYYYY.py に手で書く。"""
import sys, os, re, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from capture import load, parts

KANA = "アイウエオ"

def txt(s):
    """マーカー記号を HTML に"""
    s = s or ""
    s = re.sub(r"\[\[(\d):(.+?)\]\]", r'<span class="hl">\2</span>', s)
    s = re.sub(r"\[\[(.+?)\]\]", r'<span class="hl">\1</span>', s)
    s = re.sub(r"\{\{(.+?)\}\}", r'<span class="red">\1</span>', s)
    s = re.sub(r"##(.+?)##", r"<b>\1</b>", s)
    return s

def plain(s):
    s = re.sub(r"\[\[\d:", "", s or "").replace("[[", "").replace("]]", "")
    s = re.sub(r"\{\{|\}\}|##", "", s)
    return s

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

def ids_of(s):
    return sorted(set(int(x) for x in re.findall(r"\[\[(\d):", s or "")))

# ---------- 部品 → アプリの HTML ----------
CK = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4}
def html(p):
    if isinstance(p, str):
        return txt(p)
    k = p["kind"]
    if k == "chunks":
        return '<div class="blk">' + "".join(
            f'<div class="c k{CK.get(c, 0)}"><b>{txt(e)}</b><span>{txt(j)}</span></div>' for e, j, c in p["ps"]) + "</div>"
    if k == "steps":
        o = ""
        for i, it in enumerate(p["items"], 1):
            t, fig = it if isinstance(it, tuple) else (it, None)
            o += f'<div class="stp"><div class="n">{i}</div><div class="b">{txt(t)}{render(fig) if fig else ""}</div></div>'
        return o
    if k == "tbl":
        h = "".join(f"<th>{txt(x)}</th>" for x in p["head"])
        b = ""
        for r in p["rows"]:
            ok = str(r[0]).startswith(">")
            cells = [str(r[0]).lstrip(">")] + [str(x) for x in r[1:]]
            tds = ""
            for c in cells:
                cl = ' class="o"' if c.startswith("○") else ' class="x"' if c.startswith("×") else ""
                tds += f"<td{cl}>{txt(c)}</td>"
            b += f'<tr{" class=o" if ok else ""}>{tds}</tr>'
        return f'<table class="vt"><tr>{h}</tr>{b}</table>'
    if k == "link":
        o = '<div class="cmp">'
        for r in p["rows"]:
            a = r[4] if len(r) > 4 else "＝"
            l1 = r[5] if len(r) > 5 else "問題の言葉"; l2 = r[6] if len(r) > 6 else "本文の言葉"
            o += (f'<div><div class="h">{l1}</div><span class="en">{txt(r[0])}</span><br><small>{txt(r[1])}</small></div>'
                  f'<div class="o"><div class="h">{a} {l2}</div><span class="en">{txt(r[2])}</span><br><small>{txt(r[3])}</small></div>')
        return o + "</div>"
    if k == "kata":
        o = '<div class="pt">'
        for fr in p["frames"]:
            o += '<div class="en">' + re.sub(r"___(.*?)___", r'<span class="blank">\1</span>', txt(fr)) + "</div>"
        for e, j in p["exs"]:
            o += f'<div class="en" style="margin-top:4px">{txt(e)}　<small>{txt(j)}</small></div>'
        if p["note"]:
            o += f"<small>{txt(p['note'])}</small>"
        return o + "</div>"
    if k == "gen":
        return '<div class="cmp">' + "".join(f'<div class="x"><div class="h">❌ {txt(a)}</div></div><div class="o"><div class="h">⭕ {txt(b)}</div><small>{txt(c)}</small></div>' for a, b, c in p["rows"]) + "</div>"
    if k == "touan":
        return f'<div class="pt">{txt(p["h"])}<br><span class="en">{p["body"]}</span></div>'
    if k in ("bub", "note", "hint", "askline"):
        return f'<div class="pt">{txt(p["t"])}</div>'
    if k == "howto":
        return f'<div class="pt"><b>{txt(p["title"])}</b>　{txt(p["t"])}</div>'
    return ""

def render(s):
    return "".join(html(p) for p in parts(s))

# ---------- 問題文から選択肢を取り出す ----------
def split_choices(t):
    t = re.sub(r"ア[～〜~]([エオ])", r"＊\1", t)
    s = re.sub(r"<span class=['\"]ch['\"]>", "　", t).replace("</span>", "").replace("<br>", "\u2028")
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("\n", "　")
    best = None
    for m in re.finditer(r"(?:^|(?<=[\s　（(]))ア[\s　]+", s):
        rest = s[m.end():]
        pos = [0]
        cur = m.end()
        out = []
        ok = True
        for kk in "イウエ":
            mm = re.search(r"(?:(?<=[\s　]))" + kk + r"[\s　]+", s[cur:])
            if not mm:
                ok = False; break
            out.append(s[cur:cur + mm.start()].strip(" 　"))
            cur = cur + mm.end()
        if not ok:
            continue
        tail = s[cur:]
        mo = re.search(r"(?<=[\s　])オ[\s　]+", tail)
        if mo:
            out.append(tail[:mo.start()].strip(" 　")); out.append(tail[mo.end():].strip(" 　"))
        else:
            out.append(tail.strip(" 　"))
        best = (s[:m.start()], out)
    return best

def first_kana(a):
    m = re.search(r"[アイウエオ]", strip_tags(a))
    return KANA.index(m.group(0)) if m else None

# ---------- 年度 ----------
def build(year):
    DS = load(year)
    ex = {}
    exp = os.path.join(HERE, "extra", f"y{year}.py")
    if os.path.exists(exp):
        spec = importlib.util.spec_from_file_location(f"extra{year}", exp)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); ex = m.__dict__
    WRITE = ex.get("WRITE", {}); TR = ex.get("TR", {}); GRAM = ex.get("GRAM", []); SLFIX = ex.get("SLFIX", {})
    daimon = []; vocab = []; seen = set()
    for D in DS:
        head = parts(D["head"])
        d = {"n": D["n"], "title": D["title"], "qs": []}
        lead = [p for p in head if isinstance(p, dict) and p["kind"] == "howto"]
        if lead: d["lead"] = strip_tags(txt(lead[0]["t"]))[:160]
        for p in head:
            if not isinstance(p, dict): continue
            if p["kind"] == "words":
                d["words"] = [[plain(w[0]), w[1], plain(w[2])] for w in p["ws"]]
            if p["kind"] == "passage":
                lines = []
                for q in parts(p["body"]):
                    if isinstance(q, str):
                        h = q.strip()
                        if not h: continue
                        if "note2" in h: continue
                        h2 = re.sub(r"\[\[(\d):(.+?)\]\]", r'<span class="mq" data-q="\1">\2</span>', h)
                        h2 = re.sub(r"\[\[(.+?)\]\]", r"\1", h2)
                        h2 = re.sub(r'style="margin:[^"]*"', "", h2).replace('class="ox"', 'class="vt"')
                        lines.append({"html": '<div class="ptbl">' + h2 + "</div>", "id": ids_of(h)})
                    elif q["kind"] == "para":
                        lines.append({"p": strip_tags(plain(q["t"]))})
                    elif q["kind"] == "sl":
                        en, ja = q["en"], q["ja"]
                        k = plain(en)
                        if k in SLFIX: en, ja = SLFIX[k]
                        lines.append({"en": plain(en), "ja": plain(ja), "spk": q.get("spk") or "", "id": ids_of(q["en"])})
                    elif q["kind"] in ("tbl",):
                        lines.append({"html": html(q), "id": []})
                d["passage"] = {"title": strip_tags(p["title"]).replace("本文", "").strip("（）() ") or "本文", "lines": lines}
        is_order = "並べ" in D["title"]
        for qi, qs in enumerate(D["qs"]):
            card = parts(qs)[0]
            ps = [p for p in parts(card["body"]) if isinstance(p, dict)]
            get = lambda k: [p for p in ps if p["kind"] == k]
            prob = get("prob")[0]["t"]
            ans = get("ans")[0]
            key = f"{D['n']}-{qi + 1}"
            q = {"s": card["no"]}
            sc = split_choices(prob)
            touan = get("touan")
            if is_order:
                m = re.search(r"[（(]\s*ア", prob)
                pre_html = prob[:m.start()]
                body = prob[m.start():]
                close = body.find("）") if "）" in body else body.find(")")
                post = strip_tags(body[close + 1:]).strip()
                inner = strip_tags(body[1:close])
                q["order"] = [x.strip(" 　") for x in re.split(r"[アイウエオ][\s　]+", inner) if x.strip(" 　")]
                q["a"] = [KANA.index(x) for x in re.findall(r"[アイウエ]", strip_tags(ans["a"]))]
                q["q"] = txt(pre_html) + "（　　　　）" + (f" <span class='en'>{post}</span>" if post else "")
                if post: q["tail"] = post
                q["g"] = True
            elif sc and len(sc[1]) >= 4 and key not in WRITE:
                q["q"] = txt(sc[0].strip()).replace("＊エ", "ア～エ").replace("＊オ", "ア～オ")
                q["q"] = re.sub(r"を?次の(?:英文の中で|.{0,12}を、?)?ア～[エオ](?:の中から|から)1つ選び、記号で答えなさい。?",
                                lambda m: "は？" if m.group(0).startswith("を") else "", q["q"])
                q["q"] = re.sub(r"^[\s\u2028　]+|[\s\u2028　]+$", "", q["q"])
                q["q"] = re.sub(r"[\u2028]+", "<br>", q["q"])
                q["ch"] = [re.sub(r"\s+", " ", c).strip() for c in sc[1]]
                q["a"] = first_kana(ans["a"])
            else:
                w = WRITE[key]
                q["q"] = txt(prob) + '<div style="font-size:14px;color:#8a5a00;margin-top:6px">本番は（　）に<b>書く</b>問題。ここでは選んで答えよう。答えのつづりも覚えよう！</div>'
                import random
                ch = list(w[0]); ok_ = ch[w[1]]
                random.Random(f"{year}-{key}").shuffle(ch)
                q["ch"] = ch; q["a"] = ch.index(ok_)
            assert q.get("a") is not None, (year, key, prob)
            if D["n"] >= 5 or re.search(r"[（(]\s*[①-⑨]\s*[）)]", prob) and get("steps"):
                q["g"] = True
            # 解説
            kai = {}
            pts = [txt(p["t"]) for p in get("askline")]
            if pts: pts[0] = "聞かれていること：" + pts[0]
            pts += [txt(p["t"]) for p in get("bub")]
            kai["pt"] = "<br>".join(pts)
            if touan:
                kai["done"] = strip_tags(touan[0]["body"].split("<br>")[0])
            oxr = get("ox")
            if oxr and not is_order:
                rows = oxr[0]["rows"]; arr = [""] * len(q["ch"])
                for sym, t, mm, why, ev in rows:
                    if sym in KANA and KANA.index(sym) < len(arr):
                        tag = {"逆": "本文と逆", "ない": "本文にない", "時": "時がちがう", "人": "人がちがう", "一部": "一部だけ合う", "話": "話に出ない", "○": "正解"}.get(why, why)
                        arr[KANA.index(sym)] = f"{txt(t)}　<small>（{txt(tag)}{'：' + txt(ev) if ev else ''}）</small>"
                kai["ox"] = arr
            mi = get("miss")
            if mi: kai["miss"] = txt(mi[0]["t"])
            q["kai"] = kai
            more = "".join(html(p) for p in ps if p["kind"] in ("steps", "link", "tbl", "kata", "gen", "note"))
            more += ex.get("MORE", {}).get(key, "")
            if more: q["more"] = more
            q["tr"] = []
            for ti, t in enumerate(TR.get(key, [])):
                if len(t) > 2: q["tr"].append(list(t)); continue
                if D["n"] == 5: lab = ["上の文", "答えを入れた文"][min(ti, 1)]
                else: lab = ["答えを入れた文", "返事"][min(ti, 1)]
                q["tr"].append([t[0], t[1], lab])
            norm = lambda x: re.sub(r"[^a-z0-9]", "", plain(x).replace(" / ", " ").lower())
            for en_, ja_ in ex.get("TRQ", {}).get(key, []):
                n_ = norm(en_); lab = ""
                for ci, c in enumerate(q.get("ch") or []):
                    if norm(c) == n_: lab = KANA[ci]
                if not lab and n_ in norm(strip_tags(q["q"])): lab = "問題"
                if not lab: lab = "答えを入れた文"
                q["tr"].append([en_, ja_, lab])
            if not q["tr"] and touan:
                tb = touan[0]["body"]
                en_ = strip_tags(tb.split("<br>")[0]).replace("（ ", "").replace(" ）", "").replace("（", "").replace("）", "")
                jm = re.search(r"<span class='wc'>(.*?)</span>", tb)
                if jm: q["tr"] = [[en_, jm.group(1), "答えの文"]]
            d["qs"].append(q)
        daimon.append(d)
        for w in d.get("words", []):
            en, kana, ja = w
            if en in seen or not en: continue
            seen.add(en)
            cat = "熟語" if (" " in en.strip() or "～" in en) else "単語"
            exs = ""
            key = re.sub(r"[～(（].*", "", en).strip().lower()
            for dd in daimon:
                for l in dd.get("passage", {}).get("lines", []):
                    if l.get("en") and key and re.search(r"\b" + re.escape(key) + (r"\b" if " " in key else r"\w{0,3}\b"), plain(l["en"]).replace(" / ", " ").lower()):
                        exs = re.sub(r"^[^A-Za-z\"'(]+", "", plain(l["en"]).replace(" / ", " ")); break
                if exs: break
            vocab.append({"c": cat, "en": en, "kana": kana, "ja": ja, "ex": exs})
    for g in GRAM:
        q, ch, a, tip, exs = g
        vocab.append({"c": "文法", "q": q, "ch": ch, "a": a, "tip": tip, "ex": exs, "short": re.sub(r"<[^>]+>", "", q)[:16] + "…"})
    for v in ex.get("VOCAB", []):
        vocab.append(dict(zip(("c", "en", "kana", "ja", "ex"), v)))
    return {"id": f"tokyoseitoku-{year}-eigo", "title": f"東京成徳深谷 {year}年度 英語", "short": f"東京成徳 {year} 英語",
            "daimon": daimon, "vocab": vocab}

if __name__ == "__main__":
    year = int(sys.argv[1])
    A = build(year)
    out = os.path.join(HERE, "..", "..", "public", "study", f"tokyoseitoku-{year}-eigo-data.js")
    js = ("/* 東京成徳大学深谷高校 %d年度 英語 — 1問ずつ学習のデータ（tools/tokyoseitoku_eigo_study/conv.py で作成。手で直さない） */\n" % year +
          "window.APP = " + json.dumps(A, ensure_ascii=False, indent=0) + ";\n")
    open(out, "w").write(js)
    n = sum(len(d["qs"]) for d in A["daimon"])
    print(year, "問題", n, "チェッカー", len(A["vocab"]), "→", os.path.relpath(out))
