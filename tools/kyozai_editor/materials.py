# -*- coding: utf-8 -*-
"""編集画面で扱う教材の一覧。
1件 = 1冊（くわしい解説PDF）。src は文章が書いてある元ファイル（リポジトリの中の場所）。
build は作り直しのコマンド（cwd で実行）、out はそのコマンドが作るPDF、pdf は Gトレで公開中のPDF。
branch が main 以外の教材は、まだ Gトレに出ていない（ブランチで作業中）。
"""

MATERIALS = []

for y in range(2023, 2027):
    for k in (1, 2):
        kai = "第1回（単願）" if k == 1 else "第2回（併願）"
        MATERIALS.append(dict(
            id=f"seichi-{y}-{k}-kokugo", school="正智深谷", subject="国語", year=y, kai=kai,
            branch="main", src=[f"tools/seichi_kokugo_r4/k{y}_{k}.py"],
            cwd="tools/seichi_kokugo_r4", build=f"python3 build.py k{y}_{k}",
            out=f"tools/seichi_kokugo_r4/out/seichi-{y}-{k}-kokugo-r4-kaisetsu.pdf",
            pdf=f"public/materials/seichi-{y}-{k}-kokugo-r4-kaisetsu.pdf"))
        MATERIALS.append(dict(
            id=f"seichi-{y}-{k}-eigo", school="正智深谷", subject="英語", year=y, kai=kai,
            branch="main", src=[f"tools/seichi/e{y}_{k}.py"],
            cwd="tools/seichi_eigo_r4", build=f"python3 conv.py e{y}_{k}",
            out=f"tools/seichi_eigo_r4/out/seichi-{y}-{k}-eigo-r4-kaisetsu.pdf",
            pdf=f"public/materials/seichi-{y}-{k}-eigo-r4-kaisetsu.pdf"))
        MATERIALS.append(dict(
            id=f"seichi-{y}-{k}-sugaku", school="正智深谷", subject="数学", year=y, kai=kai,
            branch="seichi-sugaku-r4", src=[f"tools/seichi/r4/s{y}_{k}.py"],
            cwd="tools/seichi/r4", build=f"python3 build4.py s{y}_{k}",
            out=f"tools/seichi/r4/out/seichi-{y}-{k}-sugaku-r4-kaisetsu.pdf",
            pdf=f"/mnt/project-files/sugaku-kaisetsu-seichi-r4/seichi-{y}-{k}-sugaku-r4-kaisetsu.pdf"))

for y in range(2022, 2027):
    MATERIALS.append(dict(
        id=f"tokyoseitoku-{y}-eigo", school="東京成徳大深谷", subject="英語", year=y, kai="",
        branch="main",
        src=["tools/tokyoseitoku_eigo2026/" + ("content.py" if y == 2026 else f"content{y}.py"),
             "tools/tokyoseitoku_eigo2026/common.py"],
        cwd="tools/tokyoseitoku_eigo2026",
        build="python3 build.py" if y == 2026 else f"python3 build_year.py {y}",
        out=f"tools/tokyoseitoku_eigo2026/out/tokyoseitoku-{y}-eigo-kaisetsu.pdf",
        pdf=f"public/materials/tokyoseitoku-{y}-eigo-kaisetsu-v4.pdf"))

BY_ID = {m["id"]: m for m in MATERIALS}
