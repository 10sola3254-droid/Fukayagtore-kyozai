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


def main():
    args = sys.argv[1:]
    out = args.pop(0)
    roots = {}
    while "--root" in args:
        i = args.index("--root"); k, v = args[i + 1].split("=", 1); roots[k] = v; del args[i:i + 2]
    noimg = "--noimg" in args
    if noimg: args.remove("--noimg")
    group = None
    if "--group" in args:
        i = args.index("--group"); group = args[i + 1]; del args[i:i + 2]
    ids = args or [m["id"] for m in MATERIALS if group is None or group in m.get("groups", [])]
    os.makedirs(f"{out}/data", exist_ok=True)
    idx_path = f"{out}/data/index.json"
    index = {m["id"]: m for m in json.load(open(idx_path))} if os.path.exists(idx_path) else {}
    for mid in ids:
        m = BY_ID[mid]; root = roots[m["branch"]]
        if m["pdf"].startswith("/"): pdf = m["pdf"]
        else:  # 反映で -e1, -e2 … と名前が変わるので、materials.json に載っている今のファイルを使う
            from reflect import current_pdf
            pdf = os.path.join(root, "public/materials", current_pdf(root, m) or os.path.basename(m["pdf"]))
        doc = pymupdf.open(pdf)
        fields = []
        for s in m.get("scan", m["src"]):
            if s.endswith(".txt"):  # 行ごとの原稿（国語 v3 など）。INCLUDE 先も本の順に入る
                fields += literals_txt(root, s)
                continue
            for f in literals(os.path.join(root, s)):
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
            pages[f["p"]].append(dict(id=f"{mid}:{f['f']}:{f['pos']}", f=f["f"], l=f["l"], o=f["o"],
                                      k=f["k"][1:] if (f["k"] or "").startswith("@") else LABEL.get(f["k"], f["k"] or ""), g=f["g"] or "", ok=f["ok"],
                                      r=f.get("r"), guess=f.get("guess", False), many=f.get("many", False)))
        unplaced = sum(1 for f in fields if f["p"] is None)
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


if __name__ == "__main__":
    main()
