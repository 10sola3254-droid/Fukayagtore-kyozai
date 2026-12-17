# -*- coding: utf-8 -*-
"""東京農大三 英語「1問ずつ学習」（タブレット用）ページを作る
  python3 build.py 2026_1      → public/study/nousan-2026-1-eigo.html
  python3 build.py all         → 7回分すべて
くわしい解説・とてもていねいな解説のデータ（extract.py）＋ data/y{年}_{回}.py（大問3の英文・図解・チェッカー）。
答えは文字起こしの解説解答.md と照合し、ちがえば止まる。"""
import sys, os, re, json, subprocess, html as _h, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "..", "..", "public", "study")
KEYS = ["2023_1", "2024_1", "2024_2", "2025_1", "2025_2", "2026_1", "2026_2"]
sys.path.insert(0, HERE)
import zu  # noqa
CIRC = "①②③④⑤⑥"


def scope_css(css, sc):
    """印刷用の CSS を .lv1 / .lv2 の中だけに効くようにする"""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    out = []
    for blk in css.split("}"):
        if "{" not in blk:
            continue
        sel, body = blk.split("{", 1)
        sel = sel.strip()
        if not sel or sel.startswith("@"):
            continue
        ss = []
        for s in sel.split(","):
            s = s.strip()
            if s in ("html", "body", "*"):
                ss.append(sc if s != "*" else f"{sc} *")
            elif s.startswith("body "):
                ss.append(sc + s[4:])
            else:
                ss.append(f"{sc} {s}")
        out.append(", ".join(ss) + " {" + body.strip() + "}")
    return "\n".join(out)


def mkchunk(e):
    """本文のかたまり：[[n:..]] → 問n の根拠（あとで色がつく）、[[..]] → そのまま、{{..}} → 赤、##..## → 太字"""
    e = re.sub(r"\[\[(\d):(.+?)\]\]", r'<span class="m m\1">\2</span>', e)
    e = re.sub(r"\[\[(.+?)\]\]", r"\1", e)
    e = re.sub(r"\{\{(.+?)\}\}", r'<b class="ans">\1</b>', e)
    e = re.sub(r"##(.+?)##", r"<b>\1</b>", e)
    return e


def split_sl(en, ja):
    """core.sl と同じく ' / ' で区切り、マーカーを区切りごとに閉じ直す"""
    parts, open_ = [], None
    for p in [x.strip() for x in en.split(" / ")]:
        if open_:
            p = (f"[[{open_}:" if open_ != "y" else "[[") + p
        m = re.findall(r"\[\[(\d):", p)
        if p.count("[[") > p.count("]]"):
            p += "]]"
            open_ = m[-1] if m else "y"
        else:
            open_ = None
        parts.append(p)
    js = [x.strip() for x in ja.split(" / ")]
    assert len(parts) == len(js), (en, ja)
    return [mkchunk(p) for p in parts], [zu.mk(j) for j in js]


def plain(s):
    s = re.sub(r"\[\[(\d:)?(.+?)\]\]", r"\2", s)
    s = re.sub(r"\{\{(.+?)\}\}|##(.+?)##", lambda m: m.group(1) or m.group(2), s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.replace(" / ", " ")


def trans(n, i, q, ch, d, D):
    """解説といっしょに出す「英文と和訳」：その問題の英文（大問3）／本文の問の色の文（長文）＋英語の選択肢の意味"""
    if n == 3:
        sents = [i - 1]
    else:
        sents = [j for j, s in enumerate(d.get("sents", [])) if re.search(rf"\[\[{i}:", s["en"])]
    chs = []
    oxm = {r[0]: r[1] for r in q.get("ox", [])}
    for j, c in enumerate(ch):
        if not re.search(r"[A-Za-z]{2}", re.sub(r"<[^>]+>", "", c)):
            continue
        m = re.sub(r"<[^>]+>", "", oxm.get(CIRC[j], ""))
        en0 = re.sub(r"<[^>]+>", "", c).strip()
        # 「Monday 月曜日」のように英語が先にあれば取る
        if m.lower().startswith(en0.lower()[:max(3, len(en0) // 2)]) and re.match(r"[A-Za-z(]", m):
            m = re.sub(r"^[A-Za-z0-9'’().,!?\-–—…/ ]+", "", m).strip()
        if m and not re.search(r"[ぁ-んァ-ン一-龥]", m):
            m = ""
        chs.append([CIRC[j], c, zu.mk(m)])
    return dict(s=sents, ch=chs)


def official(year, kai):
    t = open(f"/mnt/project-files/農三_文字起こし/{year}/{year}_第{kai}回_解説解答.md").read()
    t = t[t.index("### 英語解答"):]
    rows = re.findall(r"\| ［枠：(\d)］ \| (.+?) \|", t)[:5]
    return {int(n): re.findall(r"[①②③④⑤⑥]", r) for n, r in rows}


def load_data(key):
    spec = importlib.util.spec_from_file_location(f"data_{key}", os.path.join(HERE, "data", f"y{key}.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def build(key):
    year, kai = key.split("_")
    ex = f"/tmp/nousan_study_{key}.json"
    subprocess.run([sys.executable, os.path.join(HERE, "extract.py"), key, ex], check=True, capture_output=True)
    X = json.load(open(ex))
    D = load_data(key)
    off = official(year, kai)
    secs = []
    for n in (3, 4, 5):
        d = X["daimon"][str(n)]
        qs = []
        mine = []
        for i, q in enumerate(d["qs"], 1):
            assert all(c.strip()[0] == CIRC[j] for j, c in enumerate(q["choices"])), q["choices"]
            ch = [re.sub(r"^[①②③④⑤⑥]\s*", "", c).strip() for c in q["choices"]]
            no = f"大問{n} ({i})" if n == 3 else f"大問{n} {q['no']}"
            zh = D.ZU.get((n, i), "")
            hint = i if n != 3 and re.search(rf"\[\[{i}:", "".join(s["en"] for s in d.get("sents", []))) else 0
            tr = trans(n, i, q, ch, d, D)
            for k, an in enumerate(q["ans"]):
                a = CIRC.index(an.strip()[0])
                mine.append(CIRC[a])
                part = re.search(r"[（(]([あいうえ])[）)]", an) if len(q["ans"]) > 1 else None
                pr = q["prob"] + (f"<br><b>→ （{part.group(1)}）に入るものを選ぼう。</b>" if part else "")
                qs.append(dict(id=f"{n}-{i}" + (f"-{k + 1}" if part else ""), no=no + (f"（{part.group(1)}）" if part else ""), ttl=q["ttl"], prob=pr, ch=ch, a=a,
                               lv1=q["lv1"], lv2=q["lv2"], zu=zh, hint=hint, tr=tr))
        if mine != off[n]:
            sys.exit(f"{key} 大問{n} 正答とちがう: {mine} {off[n]}")
        sec = dict(n=n, title=d["title"], qs=qs)
        if n == 3:
            sec["paras"] = ["大問3の英文（答えを入れた形）"]
            sec["sents"] = []
            for en, ja in D.S3:
                e, j = split_sl(en, ja)
                sec["sents"].append(dict(p=0, en=e, ja=j))
            sec["words"] = [list(w) for w in D.W3]
        else:
            sec["paras"] = d["paras"]
            sec["sents"] = []
            for s in d["sents"]:
                e, j = split_sl(s["en"], s["ja"])
                sec["sents"].append(dict(p=s["para"], en=e, ja=j))
            sec["note"] = d.get("note", "")
            sec["ptitle"] = d.get("ptitle", "")
            sec["words"] = d["words"]
        secs.append(sec)
    # 覚えるチェッカー
    chk = []
    allsents = [(plain(s["en"]), plain(s["ja"])) for n in (4, 5) for s in X["daimon"][str(n)].get("sents", [])]
    allsents += [(plain(e), plain(j)) for e, j in D.S3]
    for sec in secs:
        pool = [w for w in sec["words"]]
        for w in pool:
            e, k, j = w
            base = re.sub(r"\s*～.*$", "", re.sub(r"<[^>]+>", "", e)).strip() or re.sub(r"[～\s]+", " ", e).strip()
            base = re.split(r"\s+-\s+", base)[0]
            exs = [s for s in allsents if re.search(r"\b" + re.escape(base.split()[0]), s[0], re.I)] if base else []
            exs = [s for s in exs if base.lower() in s[0].lower()] or exs
            chk.append(dict(cat="単語", q=e, kana=k, a=j, pool=sec["n"], ex=exs[0][0] if exs else "", exja=exs[0][1] if exs else "", tip=""))
    for c in D.CHK:
        cat, q, a, ds, ex_, exja, tip = c
        assert a not in ds and len(ds) == 3, c
        chk.append(dict(cat=cat, q=q, a=a, ds=ds, ex=ex_, exja=exja, tip=tip))
    # 覚えるチェッカーの答えで、英語の1語ずつに発音（カタカナ）を出す（2026-12-17 先生の指示）
    KD = json.load(open(os.path.join(HERE, "kana_dict.json")))
    kana = {}
    for c in chk:
        for f in ("q", "a", "ex"):
            for w in re.findall(r"[A-Za-z][A-Za-z'’\-]*", re.sub(r"<[^>]+>", "", c.get(f, ""))):
                n = w.replace("’", "'").lower().strip("'-")
                if n in KD:
                    kana[n] = KD[n]
                elif not re.fullmatch(r"[AB]|ing|s|th", w):
                    raise SystemExit(f"カタカナ発音がない語: {w}（tools/nousan_study/kana_dict.json に足す）")
    data = dict(key=key, year=year, kai=kai, secs=secs, chk=chk, kana=kana)
    title = f"{year}年度 第{kai}回 東京農大三 英語 1問ずつ学習"
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = f"""<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{_h.escape(title)}</title>
<link rel="stylesheet" href="lv.css?v=1">
<link rel="stylesheet" href="study.css?v=3">
</head><body>
<div id="app"></div>
<script>var DATA = {js};</script>
<script src="study.js?v=3"></script>
</body></html>
"""
    os.makedirs(PUB, exist_ok=True)
    out = os.path.join(PUB, f"nousan-{year}-{kai}-eigo.html")
    open(out, "w").write(page)
    css = "/* 自動生成（tools/nousan_study/build.py）：くわしい解説・とてもていねいな解説の見た目を、画面の .lv1 / .lv2 の中だけに */\n"
    css += scope_css(X["css1"], ".lv1") + "\n" + scope_css(X["css2"], ".lv2") + "\n"
    open(os.path.join(PUB, "lv.css"), "w").write(css)
    nz = sum(1 for s in secs for q in s["qs"] if q["zu"])
    print(f"{key}: 照合OK {sum(len(s['qs']) for s in secs)}問（図解 {nz}）・チェッカー {len(chk)}（単語 {sum(1 for c in chk if c['cat'] == '単語')}） → {out}")


for k in (KEYS if sys.argv[1] == "all" else sys.argv[1:]):
    build(k)
