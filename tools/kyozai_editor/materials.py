# -*- coding: utf-8 -*-
"""編集画面で扱う教材の一覧。
mode="src"（元ファイルを直して build で作り直す。下に並べた教材）と mode="pdf"（元ファイルがない。PDFを直接直す）がある。
mode="pdf" の教材は public/materials.json から自動で足す（_load）。gsubj・folder・unit・title は Gトレでの場所。
1件 = 1冊（くわしい解説PDF）。src は文章が書いてある元ファイル（リポジトリの中の場所）。
build は作り直しのコマンド（cwd で実行）、out はそのコマンドが作るPDF、pdf は Gトレで公開中のPDF。
branch が main 以外の教材は、まだ Gトレに出ていない（ブランチで作業中）。
groups は、その教材を載せる修正画面（アーティファクト）。EDITORS に画面ごとの slug。
scan があれば、文章を取り出すのはそのファイルだけ（INCLUDE 先は自動で入る）。src は「このファイルを直したらこの教材を作り直す」の一覧。
"""
import glob, json, os, re

EDITORS = {
    # Gトレ 全教材の修正画面（2026-12-05 に正智深谷の画面を広げた。materials.json のPDFすべて＋正智 数学新版）。
    # extract.py --gtore で作る（pack 形式）。groups には入れない（全部の教材が載る）
    "gtore": "0e50a648-20eb-4d67-adfc-9b5071594d99",
    # 「seichi」は前の名前（同じ画面）。--group seichi は使わず --gtore を使う
    "seichi": "0e50a648-20eb-4d67-adfc-9b5071594d99",
    # 東京成徳大深谷 英語・数学・国語 の修正画面（東京成徳深谷高校プロジェクト）
    "tokyoseitoku": "a67be925-4032-48a1-96cc-a1a359ef7004",
    # 埼玉県公立入試（公立入試対策プロジェクト）英語2026・理科・社会のくわしい解説
    "koritsu": "963c32ff-8a78-4dec-9e22-bb3daf99c791",
}
_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


MATERIALS = []

for y in range(2023, 2027):
    for k in (1, 2):
        kai = "第1回（単願）" if k == 1 else "第2回（併願）"
        MATERIALS.append(dict(
            id=f"seichi-{y}-{k}-kokugo", school="正智深谷", subject="国語", year=y, kai=kai, groups=["seichi"],
            branch="main", src=[f"tools/seichi_kokugo_r4/k{y}_{k}.py"],
            cwd="tools/seichi_kokugo_r4", build=f"python3 build.py k{y}_{k}",
            out=f"tools/seichi_kokugo_r4/out/seichi-{y}-{k}-kokugo-r4-kaisetsu.pdf",
            pdf=f"public/materials/seichi-{y}-{k}-kokugo-r4-kaisetsu.pdf"))
        MATERIALS.append(dict(
            id=f"seichi-{y}-{k}-eigo", school="正智深谷", subject="英語", year=y, kai=kai, groups=["seichi"],
            branch="main", src=[f"tools/seichi/e{y}_{k}.py"],
            cwd="tools/seichi_eigo_r4", build=f"python3 conv.py e{y}_{k}",
            out=f"tools/seichi_eigo_r4/out/seichi-{y}-{k}-eigo-r4-kaisetsu.pdf",
            pdf=f"public/materials/seichi-{y}-{k}-eigo-r4-kaisetsu.pdf"))
        MATERIALS.append(dict(
            id=f"seichi-{y}-{k}-sugaku", school="正智深谷", subject="数学", year=y, kai=kai, groups=["seichi"],
            branch="seichi-sugaku-r4", src=[f"tools/seichi/r4/s{y}_{k}.py"],
            cwd="tools/seichi/r4", build=f"python3 build4.py s{y}_{k}",
            out=f"tools/seichi/r4/out/seichi-{y}-{k}-sugaku-r4-kaisetsu.pdf",
            pdf=f"/mnt/project-files/sugaku-kaisetsu-seichi-r4/seichi-{y}-{k}-sugaku-r4-kaisetsu.pdf"))

for y in range(2022, 2027):
    MATERIALS.append(dict(
        id=f"tokyoseitoku-{y}-eigo", school="東京成徳大深谷", subject="英語", year=y, kai="", groups=["seichi", "tokyoseitoku"],
        branch="main",
        src=["tools/tokyoseitoku_eigo2026/" + ("content.py" if y == 2026 else f"content{y}.py"),
             "tools/tokyoseitoku_eigo2026/common.py"],
        cwd="tools/tokyoseitoku_eigo2026",
        build="python3 build.py" if y == 2026 else f"python3 build_year.py {y}",
        out=f"tools/tokyoseitoku_eigo2026/out/tokyoseitoku-{y}-eigo-kaisetsu.pdf",
        pdf=f"public/materials/tokyoseitoku-{y}-eigo-kaisetsu-v4.pdf"))

# 東京成徳 数学 v3（2022〜2025）。2026年度の公開中は v4 で、元ファイルが見つかっていないので載せていない。
# 作り直しには Node 22・Playwright（/opt/node22/lib/node_modules）・Google Chrome と、このフォルダで npm install（KaTeX）が要る。
for y in range(2022, 2026):
    d = "tools/tokyoseitoku_sugaku_v3"
    MATERIALS.append(dict(
        id=f"tokyoseitoku-{y}-sugaku", school="東京成徳大深谷", subject="数学", year=y, kai="", groups=["tokyoseitoku"],
        branch="main", src=[f"{d}/y{y}.py", f"{d}/engine.py", f"{d}/figs.py"], scan=[f"{d}/y{y}.py"],
        cwd=d, build=f"python3 y{y}.py",
        out=f"{d}/out/tokyoseitoku-{y}-sugaku-kaisetsu-v3.pdf",
        pdf=f"public/materials/tokyoseitoku-{y}-sugaku-kaisetsu-v3.pdf"))

# 東京成徳 国語 2022〜2025 v4（2026と同じ1問1ページのカード）。解説の文は v3 の content/YEAR.txt、マーカーの位置は tools/tokyoseitoku_kokugo_card/yYEAR/spec.py。
# 作り直しには問題用紙 /mnt/project-files/tokyoseitoku-mondai/東京成徳大学YEAR.pdf が要る（README を参照）。
for y in range(2022, 2026):
    d = "tools/tokyoseitoku_kokugo_card"
    MATERIALS.append(dict(
        id=f"tokyoseitoku-{y}-kokugo", school="東京成徳大深谷", subject="国語", year=y, kai="", groups=["tokyoseitoku"],
        branch="main", src=[f"tools/tokyoseitoku_kokugo_v3/content/{y}.txt", f"{d}/y{y}/spec.py"], scan=[f"tools/tokyoseitoku_kokugo_v3/content/{y}.txt"],
        cwd=d, build=f"TSY={y} python3 prep.py && TSY={y} python3 mkshots.py && TSY={y} python3 build.py tokyoseitoku-{y}-kokugo-kaisetsu-v4.pdf",
        out=f"{d}/y{y}/out/tokyoseitoku-{y}-kokugo-kaisetsu-v4.pdf",
        pdf=f"public/materials/tokyoseitoku-{y}-kokugo-kaisetsu-v4.pdf"))

# 東京成徳 国語 2026 v4（1問1ページのカード・問題用紙のスキャンにマーカー）。解説の文は v3 の content/2026.txt、マーカーの位置は spec.py。
# 作り直しには問題用紙 /mnt/project-files/tokyoseitoku-mondai/東京成徳大学2026.pdf が要る（prep.py → mkshots.py → build.py）。
_K4 = "tools/tokyoseitoku_kokugo2026_v4"
MATERIALS.append(dict(
    id="tokyoseitoku-2026-kokugo", school="東京成徳大深谷", subject="国語", year=2026, kai="", groups=["tokyoseitoku"],
    branch="main", src=["tools/tokyoseitoku_kokugo_v3/content/2026.txt", f"{_K4}/spec.py"], scan=["tools/tokyoseitoku_kokugo_v3/content/2026.txt"],
    cwd=_K4, build="python3 prep.py && python3 mkshots.py && python3 build.py tokyoseitoku-2026-kokugo-kaisetsu-v6.pdf",
    out=f"{_K4}/out/tokyoseitoku-2026-kokugo-kaisetsu-v6.pdf",
    pdf="public/materials/tokyoseitoku-2026-kokugo-kaisetsu-v6.pdf"))

BY_ID = {m["id"]: m for m in MATERIALS}

# ---- 埼玉県公立入試（公立入試対策）: 元ファイルがリポジトリにあるものだけ（2026-12-05 時点）
# 英語2026（学力検査）: くわしい解説と大問2〜5のマスタープリント。d2〜d5.py は解説とマスタープリントの両方に使われる。
_E = "tools/nyushi_eigo2026"
MATERIALS.append(dict(
    id="nyushi-2026-eigo-kaisetsu", groups=["koritsu"], school="埼玉県公立入試", subject="英語", year=2026, kai="くわしい解説",
    branch="main", src=[f"{_E}/d{i}.py" for i in range(1, 6)] + [f"{_E}/build.py"],
    cwd=_E, build="python3 build.py k", out=f"{_E}/out/kaisetsu.pdf",
    pdf="public/materials/nyushi-2026-eigo-kaisetsu-r5.pdf"))
for _n in (2, 3, 4, 5):
    MATERIALS.append(dict(
        id=f"nyushi-2026-eigo-master{_n}", groups=["koritsu"], school="埼玉県公立入試", subject="英語", year=2026, kai=f"マスタープリント 大問{_n}",
        branch="main", src=[f"{_E}/d{_n}.py", f"{_E}/build.py"],
        cwd=_E, build=f"python3 build.py {_n}", out=f"{_E}/out/master{_n}.pdf",
        pdf=f"public/materials/nyushi-2026-eigo-master-dai{_n}-r4.pdf"))
# 理科 くわしい解説 2024〜2026（Chrome headless。y20XX.py の Q(...) が1問）
_R = "tools/nyushi_rika_kaisetsu"
for _y, _r in ((2024, "r3"), (2025, "r4"), (2026, "r6")):
    MATERIALS.append(dict(
        id=f"nyushi-{_y}-rika-kaisetsu", groups=["koritsu"], school="埼玉県公立入試", subject="理科", year=_y, kai="くわしい解説",
        branch="main", src=[f"{_R}/y{_y}.py"], cwd=_R, build=f"mkdir -p out && python3 y{_y}.py out",
        out=f"{_R}/out/nyushi-{_y}-rika-kaisetsu-{_r}.pdf", pdf=f"public/materials/nyushi-{_y}-rika-kaisetsu-{_r}.pdf"))
# 社会 くわしい解説 2024〜2026（WeasyPrint。a2X.py の QS の dict(...) が1問）
_S = "tools/nyushi_shakai_kaisetsu"
for _y, _r in ((2024, "r3"), (2025, "r3"), (2026, "r7")):
    MATERIALS.append(dict(
        id=f"nyushi-{_y}-shakai-kaisetsu", groups=["koritsu"], school="埼玉県公立入試", subject="社会", year=_y, kai="くわしい解説",
        branch="main", src=[f"{_S}/a{str(_y)[2:]}.py"], cwd=_S, build=f"python3 build.py {_y} out/{_y}.pdf",
        out=f"{_S}/out/{_y}.pdf", pdf=f"public/materials/nyushi-{_y}-shakai-kaisetsu-{_r}.pdf"))

# 修正欄の記号の説明（教材の種類ごと）
LEG_SEIGEN = "<code>**太字**</code> は太字、<code>[[ ]]</code> は答えの根拠（マーカー・赤）、<code>{{ }}</code> は答え・強調、<code>$ $</code> は数式（TeX）"
LEG_HTML = "<code>&lt;b&gt; &lt;span …&gt;</code> などのタグ（色・太字・マーカー）や <code>**太字**</code> はそのまま残してください"
LEG_TEIKI = "<code>{ }</code> は赤字、<code>[[ ]]</code> は太字、<code>/</code> は語の区切り"
LEG_SHAKAI = "<code>**太字**</code> は太字、<code>[事]</code>（資料の事実）<code>[推]</code>（知識で考える）は札になります"
LEG_TXT = "<code>**太字**</code>、<code>__下線__</code>。<code>|</code> <code>;;</code> <code>::</code> <code>→</code> <code>||</code> の区切りは消さないでください"
LEG_PDF = "PDFの文字を1行ずつ直します。<code>&lt;s1&gt;…&lt;/s1&gt;</code> は色や太さがちがう文字（赤字・太字など）の目印です。目印は消さずに、中の言葉だけ直してください。1行に入りきらないと文字が小さくなります（大きく増やすときは依頼欄へ）"


# 英語 定期試験編（1単元 = 1冊。g1a.py などに数単元ずつ入っている）
_T = "tools/english_teiki/"
for g in sorted(os.listdir(os.path.join(_ROOT, _T))):
    if not re.fullmatch(r"g\d\w*\.py", g): continue
    for fn in re.findall(r'file="([^"]+)"', open(os.path.join(_ROOT, _T, g), encoding="utf-8").read()):
        MATERIALS.append(dict(id=re.sub(r"-r\d+$", "", fn), school="", subject="英語", year=0, kai="", branch="main", groups=[],
             src=[_T + g, _T + "common.py"], cwd=_T, build=f"python3 build.py {g[:-3]}",
             out=_T + f"out/{fn}.pdf", pdf=f"public/materials/{fn}.pdf", legend=LEG_TEIKI,
             only=(_T + g, "file", fn)))  # g1a.py の中の、この単元（file=…）の dict(...) の文字列だけを使う



# ---- Gトレ 全教材の修正画面のための一覧：上の教材（元ファイルあり）に Gトレでの場所をつけ、
# それ以外の materials.json のPDFは mode="pdf"（PDFを直接直す。pdfedit.py）で足す
REPO = os.path.abspath(_ROOT)
def base_of(fname):
    """公開PDFの名前から、反映でつく -e1, -e2 … を外した名前"""
    return re.sub(r"(-e\d+)?\.pdf$", "", os.path.basename(fname))


def _load():
    rows = [r for r in json.load(open(os.path.join(REPO, "public/materials.json"), encoding="utf-8"))
            if r.get("URL", "").startswith("materials/") and r["URL"].endswith(".pdf")]
    by_base = {}
    for i, r in enumerate(rows):
        by_base.setdefault(base_of(r["URL"]), (i, r))
    out, used = [], set()
    for m in MATERIALS:
        b = re.sub(r"\.pdf$", "", os.path.basename(m["pdf"]))
        hit = by_base.get(b)
        m.setdefault("mode", "src")
        if m["mode"] == "src" and "legend" not in m:
            m["legend"] = LEG_TXT if m["src"][0].endswith(".txt") else LEG_TEIKI if "english_teiki" in m["src"][0] else LEG_SHAKAI if "shakai" in m["src"][0] \
                else LEG_SEIGEN if ("seichi" in m["src"][0] or "tokyoseitoku_eigo" in m["src"][0]) else LEG_HTML
        if hit:  # Gトレでの場所（全教材の修正画面の「教科 → まとまり → 教材」）
            i, r = hit; used.add(b)
            m["gsubj"] = r["教科"]; m["folder"] = r.get("フォルダ", ""); m["unit"] = r.get("単元", ""); m["title"] = r.get("細かい単元", ""); m["order"] = i
        else:  # ブランチの教材（正智 数学新版）
            m["gsubj"] = "私立入試対策"; m["folder"] = f"{m.get('school', '')}（{m.get('subject', '')} 新版・Gトレ未反映）"
            m["unit"] = f"{m.get('year', '')}年度 {m.get('kai', '')}"; m["title"] = f"{m.get('subject', '')} くわしい解説（新版）"; m["order"] = 10 ** 6
        out.append(m)
    for b, (i, r) in by_base.items():
        if b in used: continue
        out.append(dict(id=b, mode="pdf", branch="main", src=[], groups=[], pdf="public/materials/" + b + ".pdf",
                        school="", subject=r["教科"], year=0, kai="",
                        gsubj=r["教科"], folder=r.get("フォルダ", ""), unit=r.get("単元", ""), title=r.get("細かい単元", ""),
                        order=i, legend=LEG_PDF))
    out.sort(key=lambda m: m["order"])
    return out


MATERIALS = _load()
BY_ID = {m["id"]: m for m in MATERIALS}
