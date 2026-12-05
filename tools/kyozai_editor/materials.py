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
