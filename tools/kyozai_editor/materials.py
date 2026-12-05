# -*- coding: utf-8 -*-
"""編集画面で扱う教材の一覧。
1件 = 1冊（くわしい解説PDF）。src は文章が書いてある元ファイル（リポジトリの中の場所）。
build は作り直しのコマンド（cwd で実行）、out はそのコマンドが作るPDF、pdf は Gトレで公開中のPDF。
branch が main 以外の教材は、まだ Gトレに出ていない（ブランチで作業中）。
groups は、その教材を載せる修正画面（アーティファクト）。EDITORS に画面ごとの slug。
scan があれば、文章を取り出すのはそのファイルだけ（INCLUDE 先は自動で入る）。src は「このファイルを直したらこの教材を作り直す」の一覧。
"""
import glob, os

EDITORS = {
    # 正智深谷（＋東京成徳 英語）の修正画面。別プロジェクトで作ったもの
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

# 東京成徳 国語 v3（2022〜2026）。原稿は行ごとのテキスト content/YEAR.txt（本文は content/passages/YEAR-N.txt）。
for y in range(2022, 2027):
    d = "tools/tokyoseitoku_kokugo_v3"
    pas = sorted(os.path.relpath(p, _ROOT).replace(os.sep, "/") for p in glob.glob(os.path.join(_ROOT, d, "content/passages", f"{y}-*.txt")))
    MATERIALS.append(dict(
        id=f"tokyoseitoku-{y}-kokugo", school="東京成徳大深谷", subject="国語", year=y, kai="", groups=["tokyoseitoku"],
        branch="main", src=[f"{d}/content/{y}.txt"] + pas, scan=[f"{d}/content/{y}.txt"],
        cwd=d, build=f"python3 render.py {y}",
        out=f"{d}/out/tokyoseitoku-{y}-kokugo-kaisetsu-v3.pdf",
        pdf=f"public/materials/tokyoseitoku-{y}-kokugo-kaisetsu-v3.pdf"))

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

BY_ID = {m["id"]: m for m in MATERIALS}
