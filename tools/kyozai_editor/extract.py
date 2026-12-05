# -*- coding: utf-8 -*-
"""教材の元ファイルから「直せる文章」を1つずつ取り出し、PDFのどのページに出ているかを調べる。
出力（編集画面に載せるデータ）:
  OUT/data/<id>.json   … ページごとの文章（元ファイル・行・元の文字列つき）
  OUT/img/<id>/s<k>.webp … ページの画像（10ページずつ縦につないだもの。k=0 が 1〜10ページ）
  OUT/data/index.json  … 教材の一覧
使い方:
  python3 extract.py OUT --root main=/path/to/repo --root seichi-sugaku-r4=/path/to/worktree [id ...]
  python3 extract.py OUT --root main=/path/to/repo --group tokyoseitoku   … その修正画面の教材だけ（materials.py の groups）
  python3 extract.py OUT --root main=/path/to/repo --group koritsu        … 公立入試の修正画面
  OUT は修正画面ごとに別のフォルダにする（data/index.json にその画面の教材だけが入るように）
"""
import ast, html, io, json, os, re, sys
import pymupdf
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from materials import MATERIALS, BY_ID
from srcform import find, fbrace
from txtsrc import literals_txt

BLOCK = re.compile(r"<\s*/?\s*(?:div|p|li|td|th|tr|table|thead|tbody|ol|ul|h[1-6]|br|hr|section|caption)\b[^>]*>", re.I)
TAG = re.compile(r"<[^>]+>")
HAS_TEXT = re.compile(r"[ぁ-んァ-ヶ一-龠ー々A-Za-zＡ-Ｚａ-ｚ0-9０-９①-⑳]")

LABEL = {
    "ask": "何を聞かれている？", "where": "本文のどこを見る？", "think": "どう考える？", "check": "選択肢を確かめる",
    "ans": "正解", "a": "答え", "rule": "次も使える解き方", "kaku": "確認問題", "chk": "確認問題", "prac": "練習",
    "q": "問題", "prob": "問題", "steps": "手順", "fig": "図・表", "miss": "よくある間違い", "terms": "語句",
    "hint": "ヒント", "exp": "解説", "ttl": "見出し", "title": "見出し", "focus": "最初に注目すること",
    "ov": "大問の説明", "intro": "大問の説明", "lead": "表紙の説明", "lead2": "表紙の説明", "sub": "表紙の説明",
    "why": "答えの理由", "made": "注記", "no": "番号", "theme": "見出し", "kind": "種類", "choices_text": "選択肢",
    "body": "本文", "oboe": "覚えること", "kak": "確認問題", "sol": "確認問題の解き方", "text": "本文の引用",
    "label": "見出し", "eq": "式", "choices": "選択肢", "around": "本文の前後", "why_fig": "図・表", "jp": "日本語", "order_en": "並べた英文", "en": "英文", "ja": "訳", "spk": "話す人", "words": "語句", "ttl2": "見出し", "yaku": "訳", "head": "表の見出し", "rows": "表", "items": "流れ",
    # 東京成徳 数学 v3（engine.py の Prob・warn・dm・p）
    "kq": "確認問題", "ka": "確認問題の答え", "where": "まちがえやすい（どこで）", "why_": "まちがえやすい（なぜ）",
    "how": "まちがえやすい（防ぐには）", "tex": "式", "s": "解説", "after": "まちがえやすい",
    # 公立入試（英語 2026・理科・社会）
    "goal": "今日の目標", "point": "問題の要点", "check": "自力で確認", "kata": "使う型", "first": "最初の一手",
    "ss": "ステップ", "touan": "答案の書き方", "pt": "配点", "cap": "図の説明", "alab": "解答の見出し",
    # 英語 定期試験編（english_teiki）
    "kotsu": "コツ", "test": "テストに出る", "topic": "テーマ", "inst": "指示文", "h": "見出し", "explain": "解説", "examples": "例題", "memo": "メモ",
}
# 関数ごとの呼び名（同じ引数名でも意味がちがうもの）
FN_LABEL = {("S", 0): "手順の見出し", ("warn", 1): "まちがえやすい（なぜ）", ("eq", 0): "式（TeX）", ("eq", 1): "SKIP", ("dm", 0): "式（TeX）", ("dm", 1): "式の説明",
            ("note", 0): "注記", ("A", 0): "確認問題の答え"}
# 公立入試 理科（nyushi_rika_kaisetsu）の部品関数：位置で渡した文字列の種類
FUNC_LABEL = {"ans": ["答え"], "note": ["注意"], "mem": ["覚えておくこと"], "f": ["式"], "kk": ["確認問題", "確認問題の答え"],
              "h3": ["見出し"], "img": [None, None, "図の説明"]}
# 公立入試 社会（nyushi_shakai_kaisetsu）の body の並び ('h', 見出し) ('p', 文) …
TUPLE_LABEL = {"h": "見出し", "H": "見出し", "p": "説明", "t": "表", "flow": "流れ", "ul": "箇条書き", "miss": "間違えやすい点", "fig": "図の説明"}
NOISE = re.compile(r"[\w\-]*_[\w\-.]*|[\w\-]+\.(?:png|jpe?g|svg|webp|pdf)|\d+(?:\.\d+)?(?:mm|%|pt|px)")  # ファイル名・大きさ


def signatures(path):
    """同じフォルダ（と import 先）の関数・クラスの引数名を集める（位置で渡した引数に名前をつけるため）。"""
    sig = {}
    d = os.path.dirname(path)
    cands = [os.path.join(d, x) for x in os.listdir(d) if x.endswith(".py")]
    cands += [os.path.join(d, "..", "seichi", "seigen.py")]
    for c in cands:
        try: t = ast.parse(open(c, encoding="utf-8").read())
        except Exception: continue
        for n in ast.walk(t):
            if isinstance(n, ast.FunctionDef) and n.name not in sig:
                sig[n.name] = [a.arg for a in n.args.args]
            if isinstance(n, ast.ClassDef) and n.name not in sig:
                init = next((x for x in n.body if isinstance(x, ast.FunctionDef) and x.name == "__init__"), None)
                if init: sig[n.name] = [a.arg for a in init.args.args][1:]
    return sig


def norm(s, txt=False):
    s = html.unescape(TAG.sub("", s))
    s = re.sub(r"\[\[|\]\]|\{\{|\}\}|\*\*|==", "", s)
    s = s.replace("[事]", "資料の事実").replace("[推]", "知識で考える").replace("[○]", "○").replace("[×]", "×")
    if txt:  # 国語 v3 の原稿：__下線__、「，」は「、」で印刷される
        s = s.replace("__", "").replace("，", "、")
    s = re.sub(r"\$[^$]*\$", " ", s)  # 数式（TeX）はPDFの文字にならないので外す
    return re.sub(r"\s+", "", s)


def runs_of(value):
    """1つの文字列を、ブロックのタグ（div・td・br など）で区切った「文章のかたまり」に分ける。"""
    out, pos = [], 0
    for m in list(BLOCK.finditer(value)) + [None]:
        end = m.start() if m else len(value)
        seg = value[pos:end]
        lead = len(seg) - len(seg.lstrip()); seg2 = seg.strip()
        if seg2 and HAS_TEXT.search(TAG.sub("", seg2)):
            out.append((pos + lead, seg2))
        if m: pos = m.end()
    return out


def literals(path):
    src = open(path, encoding="utf-8").read()
    lines = src.splitlines(keepends=True)
    offs = [0]
    for ln in lines: offs.append(offs[-1] + len(ln))
    def at(line, col):  # ast の列はバイト数なので文字数に直す
        return offs[line - 1] + len(lines[line - 1].encode("utf-8")[:col].decode("utf-8", "ignore"))
    sig = signatures(path)
    fnl = "tokyoseitoku_sugaku" in path  # FN_LABEL は東京成徳 数学の engine.py 用
    rika = "nyushi_rika_kaisetsu" in path  # FUNC_LABEL は公立入試 理科用
    tree = ast.parse(src)
    parent = {}
    for n in ast.walk(tree):
        for c in ast.iter_child_nodes(n): parent[c] = n
    fparts = {}  # f文字列の中の文字の部分 → f文字列全体のソース
    for n in ast.walk(tree):
        if isinstance(n, ast.JoinedStr):
            js = src[at(n.lineno, n.col_offset):at(n.end_lineno, n.end_col_offset)]
            for c in n.values:
                if isinstance(c, ast.Constant): fparts[id(c)] = js
    res = []
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Constant) and isinstance(n.value, str)): continue
        if isinstance(parent.get(n), ast.Expr) and n.col_offset == 0 and n.lineno <= 3: continue  # docstring
        a = at(n.lineno, n.col_offset); b = at(n.end_lineno, n.end_col_offset)
        seg = src[a:b]
        kw, grp, child, p = None, None, n, parent.get(n)
        pp = parent.get(n)
        if isinstance(pp, ast.Tuple) and pp.elts and isinstance(pp.elts[0], ast.Constant) and pp.elts[0].value in TUPLE_LABEL:
            if pp.elts[0] is n: continue  # ('h', …) の 'h' そのもの
            kw = "@" + TUPLE_LABEL[pp.elts[0].value]
        elif isinstance(pp, ast.Tuple) and isinstance(parent.get(pp), ast.keyword) and parent[pp].arg == "check" and pp.elts.index(n) == 1:
            kw = "@確認の答え"  # 社会 check=(問い, 答え)
        while p is not None:
            if kw is None and isinstance(p, ast.keyword): kw = p.arg
            if kw is None and rika and isinstance(p, ast.Call) and child in p.args and getattr(p.func, "id", "") in FUNC_LABEL:
                labs = FUNC_LABEL[p.func.id]; i = p.args.index(child)
                if i < len(labs) and labs[i]: kw = "@" + labs[i]
            if kw is None and isinstance(p, ast.Call) and child in p.args:
                fn0 = getattr(p.func, "id", getattr(p.func, "attr", ""))
                names = sig.get(fn0, [])
                i = p.args.index(child)
                if fn0 == "EQ": kw = "eq"
                elif fnl and (fn0, i) in FN_LABEL: kw = FN_LABEL[(fn0, i)]
                elif i < len(names) and names[i] in LABEL: kw = names[i]
            if grp is None and isinstance(p, ast.Call):
                fn = getattr(p.func, "id", getattr(p.func, "attr", ""))
                first = p.args[0] if p.args else None
                kno = next((k.value for k in p.keywords if k.arg in ("no", "id")), None)
                lab = None
                if isinstance(kno, ast.Constant) and isinstance(kno.value, str): lab = kno.value
                elif fn in ("Q", "K", "Prob") and isinstance(first, ast.Constant) and isinstance(first.value, str): lab = first.value
                elif fn == "Q" and len(p.args) > 1 and isinstance(first, ast.Constant) and isinstance(first.value, int) \
                        and isinstance(p.args[1], ast.Constant) and isinstance(p.args[1].value, str):
                    lab = f"大問{first.value} {p.args[1].value}"  # 理科 Q(5, '問5', …)
                if lab and len(lab) <= 12: grp = lab
            child, p = p, parent.get(p)
        if kw == "SKIP": continue  # 文字の大きさの指定など、紙面の文章ではないもの
        qseg = fparts.get(id(n))
        for off, run in runs_of(n.value):
            if NOISE.fullmatch(run): continue  # ファイル名・CSSの大きさなど（文章ではない）
            raw_ok = find(fbrace(run) if qseg else run, seg, qseg) is not None
            res.append(dict(f=path, l=n.lineno + n.value[:off].count("\n"), o=run, k=kw, g=grp, ok=raw_ok, pos=a + off))
    res.sort(key=lambda r: r["pos"])
    return res


def page_texts(doc):
    return [re.sub(r"\s+", "", p.get_text()) for p in doc]


def locate(fields, doc):
    pt = page_texts(doc)
    prev = 0
    for f in fields:
        key = norm(f["o"], f["f"].endswith(".txt"))
        f["p"] = None
        if len(key) < 3: continue
        k = key[:24]
        hits = [i for i, t in enumerate(pt) if k in t]
        if not hits and len(key) > 12:
            hits = [i for i, t in enumerate(pt) if key[:10] in t]
        if hits:
            f["p"] = min(hits, key=lambda i: (i < prev, abs(i - prev)))
            f["many"] = len(hits) > 1
            prev = f["p"]
    # 見つからなかった文章（短い・数式など）は、同じ問題の前後の文章と同じページにする
    last = None
    for f in fields:
        if f["p"] is not None: last = f
        elif last is not None and last.get("g") == f.get("g") and f.get("g"): f["p"] = last["p"]; f["guess"] = True
    nxt = None
    for f in reversed(fields):
        if f["p"] is not None and not f.get("guess"): nxt = f
        elif f["p"] is None and nxt is not None and nxt.get("g") == f.get("g") and f.get("g"): f["p"] = nxt["p"]; f["guess"] = True
    # ページ上の位置（ハイライト用）
    for f in fields:
        if f["p"] is None or f.get("guess"): continue
        vis = re.sub(r"\s+", " ", html.unescape(TAG.sub("", re.sub(r"\[\[|\]\]|\{\{|\}\}", "", f["o"])))).strip()
        if f["f"].endswith(".txt"): vis = vis.replace("**", "").replace("__", "").replace("，", "、")
        probe = vis[:12]
        if len(probe) < 2: continue
        pg = doc[f["p"]]
        rs = pg.search_for(probe)
        if rs:
            r = rs[0]; W, H = pg.rect.width, pg.rect.height
            f["r"] = [round(r.x0 / W, 4), round(r.y0 / H, 4), round(r.x1 / W, 4), round(r.y1 / H, 4)]


PER = 10  # 1枚の画像にまとめるページ数（ファイル数を減らすため、10ページを縦につなげる）


def render(doc, outdir, dpi=100):
    """ページ画像を 10ページずつ縦につないだ WebP（s0.webp, s1.webp …）にする。足りない分は白。"""
    os.makedirs(outdir, exist_ok=True)
    for f in os.listdir(outdir): os.remove(os.path.join(outdir, f))
    ims = []
    for p in doc:
        pix = p.get_pixmap(dpi=dpi)
        ims.append(Image.frombytes("RGB", (pix.width, pix.height), pix.samples))
    W, H = ims[0].size
    for k in range(0, len(ims), PER):
        sheet = Image.new("RGB", (W, H * PER), "white")
        for j, im in enumerate(ims[k:k + PER]):
            sheet.paste(im.resize((W, H)) if im.size != (W, H) else im, (0, H * j))
        sheet.save(os.path.join(outdir, f"s{k // PER}.webp"), "WEBP", quality=60, method=4)
    return W, H


def pdf_path(root, m):
    if m["pdf"].startswith("/"): return m["pdf"]
    from reflect import current_pdf  # 反映で -e1, -e2 … と名前が変わるので、materials.json に載っている今のファイルを使う
    return os.path.join(root, "public/materials", current_pdf(root, m) or os.path.basename(m["pdf"]))


def pages_of(m, root, doc):
    """1冊分の修正欄（ページごとのリスト）と、場所がわからなかった数を返す。"""
    mid = m["id"]
    if m.get("mode") == "pdf":
        from pdfedit import extract_fields
        return extract_fields(doc, mid), 0
    fields = []
    for s in m.get("scan", m["src"]):
        if s.endswith(".txt"):  # 行ごとの原稿（国語 v3 など）。INCLUDE 先も本の順に入る
            fields += literals_txt(root, s)
            continue
        rng = None
        if m.get("only") and m["only"][0] == s:  # 1つのファイルに何冊分も入っているとき（英語 定期試験編）、この冊の dict(...) だけ
            _, kw, val = m["only"]
            for n in ast.walk(ast.parse(open(os.path.join(root, s), encoding="utf-8").read())):
                if isinstance(n, ast.Call) and any(k.arg == kw and isinstance(k.value, ast.Constant) and k.value.value == val for k in n.keywords):
                    rng = (n.lineno, n.end_lineno)
        for f in literals(os.path.join(root, s)):
            if rng and not (rng[0] <= f["l"] <= rng[1]): continue
            f["f"] = s; fields.append(f)
    locate(fields, doc)
    # 見出し（理科の h3、社会の ('h', …)）のあとの「本文」は、その見出しの名前で呼ぶ
    head, hg = None, None
    for f in fields:
        k = f["k"]
        if f["g"] != hg: head, hg = None, f["g"]
        if k == "@見出し": head = re.sub(r"<[^>]+>", "", f["o"])[:14]
        elif k in (None, "body") and head: f["k"] = "@" + head
    pages = [[] for _ in range(len(doc))]
    for n, f in enumerate(fields):
        if f["p"] is None: continue
        if f.get("guess") and not re.search(r"[ぁ-んァ-ヶ一-龠]", f["o"]): continue  # 場所が推定で日本語のない文字列は出さない
        pages[f["p"]].append(dict(id=f"{mid}:{f['f']}:{f['pos']}", f=f["f"], l=f["l"], o=f["o"],
                                  k=f["k"][1:] if (f["k"] or "").startswith("@") else LABEL.get(f["k"], f["k"] or ""), g=f["g"] or "", ok=f["ok"],
                                  r=f.get("r"), guess=f.get("guess", False), many=f.get("many", False)))
    return pages, sum(1 for f in fields if f["p"] is None)


def build_one(m, root, out, noimg=False):
    pdf = pdf_path(root, m)
    doc = pymupdf.open(pdf)
    pages, unplaced = pages_of(m, root, doc)
    r = doc[0].rect
    info = dict(id=m["id"], mode=m["mode"], subject=m.get("gsubj", ""), folder=m.get("folder", ""), unit=m.get("unit", ""),
                title=m.get("title", ""), branch=m["branch"], pdf=os.path.basename(pdf), n=len(doc),
                fields=sum(len(p) for p in pages), unplaced=unplaced, w=round(r.width), h=round(r.height))
    json.dump(dict(info, src=m["src"], legend=m.get("legend", ""), pages=pages),
              open(f"{out}/data/{m['id']}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    if m["branch"] != "main" and not noimg: render(doc, f"{out}/img/{m['id']}")  # ブランチの教材は前の形の画像
    return info


NPACK = 48  # 修正画面に載せるデータは、ファイル数を減らすため 48個の pack/p<k>.json にまとめる（教材の id で決まる）
# アーティファクトは1つで512ファイル・合計256MBまでなので、ページ画像も pack ごとに「24ページ＝1枚」（2列×12段）のWebPにまとめ、
# 64dpi・画質40にする（全部で約8000ページ）。データも短い形（compact）にして入れる。
COLS, ROWS = 2, 12
CW, CH = 529, 749  # 1マス（A4縦・64dpi）
QA = 40


def pack_of(mid):
    import zlib
    return zlib.crc32(mid.encode("utf-8")) % NPACK


def write_index(out, roots):
    """教材の一覧（data/index.json）を、materials.py とPDFから作り直す（ページ数・大きさ・pack番号）。"""
    idx = []
    for m in MATERIALS:
        e = dict(id=m["id"], mode=m["mode"], subject=m.get("gsubj", ""), folder=m.get("folder", ""), unit=m.get("unit", ""),
                 title=m.get("title", ""), branch=m["branch"])
        if m["branch"] == "main":
            doc = pymupdf.open(pdf_path(roots["main"], m))
            r = doc[0].rect
            e.update(pdf=os.path.basename(doc.name), n=len(doc), w=round(r.width), h=round(r.height), pk=pack_of(m["id"]))
        else:  # ブランチの教材（正智 数学新版）は data/<id>.json を個別に置いている
            e.update(n=m.get("n"), w=595, h=842)
        idx.append(e)
    json.dump(idx, open(f"{out}/data/index.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


def compact(d):
    """pack に入れるデータを短くする（修正画面の index.html の expand() で元の形にもどす）。
    pdf: pages=[[[o, k, g番号, ok, why, x0, y0, x1, y1], …], …]、G=見出しの表、ps=[[ページ幅, 高さ], …]
    src: pages=[[[o, k, g, ok, f番号, l, pos, r, guess], …], …]、F=ファイルの表"""
    out = {k: v for k, v in d.items() if k != "pages"}
    if d["mode"] == "pdf":
        G, gi = [], {}
        pages = []
        for fs in d["pages"]:
            row = []
            for f in fs:
                if f["g"] not in gi: gi[f["g"]] = len(G); G.append(f["g"])
                row.append([f["o"], f["k"], gi[f["g"]], 1 if f["ok"] else 0, f.get("why", "")] + f["bb"])
            pages.append(row)
        ps = []
        for fs in d["pages"]:  # ページの大きさ（r を bb から計算するため）
            f = next((f for f in fs if f.get("r") and f["r"][2] > f["r"][0]), None)
            ps.append([round(f["bb"][2] / f["r"][2], 1), round(f["bb"][3] / f["r"][3], 1)] if f else [d["w"], d["h"]])
        out.update(pages=pages, G=G, ps=ps)
    else:
        F, fi = [], {}
        pages = []
        for fs in d["pages"]:
            row = []
            for f in fs:
                if f["f"] not in fi: fi[f["f"]] = len(F); F.append(f["f"])
                pos = f["id"].rsplit(":", 1)[1]; pos = int(pos) if pos.isdigit() else pos  # 国語 v3（行ごとの原稿）は「行.番号」
                row.append([f["o"], f["k"], f["g"], 1 if f["ok"] else 0, fi[f["f"]], f["l"], pos, f.get("r"), 1 if f.get("guess") else 0])
            pages.append(row)
        out.update(pages=pages, F=F)
    out["cz"] = 1
    return out


def write_packs(out, roots, packs, img=True):
    """pack k に入る教材のデータを pack/p<k>.json にまとめ、ページ画像を img/a<k>-<j>.webp（24ページずつ）にまとめる。
    各教材のデータに im=[[画像番号j, マス番号, x, y, w, h], …]（ページがマスのどこにあるか。0〜1）を入れる。"""
    os.makedirs(f"{out}/pack", exist_ok=True); os.makedirs(f"{out}/img", exist_ok=True)
    per = COLS * ROWS
    for k in sorted(packs):
        d, pages = {}, []
        for m in MATERIALS:
            if m["branch"] != "main" or pack_of(m["id"]) != k: continue
            p = f"{out}/data/{m['id']}.json"
            if not os.path.exists(p): build_one(m, roots["main"], out, noimg=True)
            d[m["id"]] = compact(json.load(open(p, encoding="utf-8")))
            doc = pymupdf.open(pdf_path(roots["main"], m))
            d[m["id"]]["ps"] = [[round(pg.rect.width, 1), round(pg.rect.height, 1)] for pg in doc]
            im = []
            for i, pg in enumerate(doc):
                n = len(pages); W, H = pg.rect.width, pg.rect.height
                s = min(CW / W, CH / H); w, h = W * s, H * s
                im.append([n // per, n % per, round((CW - w) / 2 / CW, 4), round((CH - h) / 2 / CH, 4), round(w / CW, 4), round(h / CH, 4)])
                pages.append((m, i, s))
            d[m["id"]]["im"] = im
        json.dump(d, open(f"{out}/pack/p{k}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        if img:
            for f in os.listdir(f"{out}/img"):
                if re.fullmatch(rf"a{k}-\d+\.webp", f): os.remove(f"{out}/img/{f}")
            docs = {}
            for j in range(0, len(pages), per):
                chunk = pages[j:j + per]
                rows = (len(chunk) + COLS - 1) // COLS if j + per >= len(pages) else ROWS
                sheet = Image.new("RGB", (CW * COLS, CH * ROWS), "white")
                for c, (m, i, s) in enumerate(chunk):
                    if m["id"] not in docs: docs[m["id"]] = pymupdf.open(pdf_path(roots["main"], m))
                    pg = docs[m["id"]][i]
                    pix = pg.get_pixmap(matrix=pymupdf.Matrix(s, s))
                    im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                    x = (c % COLS) * CW + (CW - pix.width) // 2; y = (c // COLS) * CH + (CH - pix.height) // 2
                    sheet.paste(im, (x, y))
                sheet.save(f"{out}/img/a{k}-{j // per}.webp", "WEBP", quality=QA, method=6)
        print(f"pack/p{k}.json: {len(d)}冊 {len(pages)}ページ", flush=True)


def main():
    """使い方:
      python3 extract.py OUT --root main=/repo --gtore (id ... | --all)   … Gトレ 全教材の修正画面（pack 形式。下の write_packs）
      python3 extract.py OUT --root main=/repo --group tokyoseitoku [id ...] … 東京成徳・公立入試の画面（教材ごとの data/<id>.json と img/<id>/）
    """
    args = sys.argv[1:]
    out = args.pop(0)
    roots = {}
    while "--root" in args:
        i = args.index("--root"); k, v = args[i + 1].split("=", 1); roots[k] = v; del args[i:i + 2]
    noimg = "--noimg" in args
    if noimg: args.remove("--noimg")
    if "--gtore" in args:
        args.remove("--gtore")
        return main_gtore(out, roots, args, noimg)
    group = None
    if "--group" in args:
        i = args.index("--group"); group = args[i + 1]; del args[i:i + 2]
    ids = args or [m["id"] for m in MATERIALS if group is None or group in m.get("groups", [])]
    os.makedirs(f"{out}/data", exist_ok=True)
    idx_path = f"{out}/data/index.json"
    index = {m["id"]: m for m in json.load(open(idx_path))} if os.path.exists(idx_path) else {}
    for mid in ids:
        m = BY_ID[mid]; root = roots[m["branch"]]
        doc = pymupdf.open(pdf_path(root, m))
        pages, unplaced = pages_of(m, root, doc)
        info = dict(id=mid, school=m["school"], subject=m["subject"], year=m["year"], kai=m["kai"],
                    branch=m["branch"], src=m["src"], pdf=os.path.basename(m["pdf"]), n=len(doc),
                    fields=sum(len(p) for p in pages), unplaced=unplaced)
        json.dump(dict(info, pages=pages), open(f"{out}/data/{mid}.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        r = doc[0].rect
        info["w"], info["h"] = round(r.width), round(r.height)
        index[mid] = info
        if not noimg: render(doc, f"{out}/img/{mid}")
        print(f"{mid}: {len(doc)}p 文章{info['fields']} 場所不明{unplaced}")
    order = {m["id"]: i for i, m in enumerate(MATERIALS)}
    index = {k: v for k, v in index.items() if k in order}
    json.dump(sorted(index.values(), key=lambda x: order[x["id"]]), open(idx_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)


def main_gtore(out, roots, args, noimg):
    """Gトレ 全教材の修正画面：指定した教材のデータを作り、その教材が入っている pack と index.json を作り直す。
    公開するのは OUT/index.html・OUT/data/index.json・OUT/pack/p<k>.json・OUT/img/a<k>-*.webp（変わった pack の分だけ）"""
    ids = [m["id"] for m in MATERIALS if m["branch"] == "main"] if "--all" in args else [a for a in args if a != "--all"]
    os.makedirs(f"{out}/data", exist_ok=True)
    packs = set()
    for mid in ids:
        m = BY_ID[mid]
        if m["branch"] not in roots: print(f"{mid}: ブランチ {m['branch']} の場所がないのでとばす"); continue
        try:
            info = build_one(m, roots[m["branch"]], out, noimg)
        except Exception as e:
            print(f"{mid}: ⚠ {type(e).__name__}: {e}"); continue
        if m["branch"] == "main": packs.add(pack_of(mid))
        print(f"{mid}: {info['n']}p 文章{info['fields']} 場所不明{info['unplaced']}" + ("" if m["branch"] == "main" else f"（ブランチ：data/{mid}.json を個別に置く）"), flush=True)
    write_packs(out, roots, packs, img=not noimg)
    write_index(out, roots)
    print("pack:", " ".join(f"p{k}" for k in sorted(packs)))


if __name__ == "__main__":
    main()
