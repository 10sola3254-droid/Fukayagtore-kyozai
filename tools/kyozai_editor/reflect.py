# -*- coding: utf-8 -*-
"""編集画面の修正リストを反映する（元ファイルに書きこむ → PDFを作り直す → 変わったページを調べる）。
Gトレへの公開（public/materials の差しかえ）は --publish をつけたときだけ行う。

使い方:
  python3 reflect.py edits.json --root main=/repo --root seichi-sugaku-r4=/worktree [--publish] [--report out.json]
edits.json は編集画面の db（collection "edits"）から status=pending の文書を並べたもの:
  [{"id": "<doc id>", "data": {...}}, ...]  または  [{...data...}, ...]
kind="request"（自由な依頼）は、ここでは何もしない（Claude が読んで手で対応する）。

出力（--report）: 各修正の OK/NG、作り直した教材、変わったページ番号、ページ数の変化、公開したファイル名。
"""
import json, os, re, shutil, subprocess, sys
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from materials import BY_ID
from apply import apply_one


def texts(pdf):
    return [re.sub(r"\s+", "", p.get_text()) for p in pymupdf.open(pdf)]


def next_name(pub_dir, cur):
    """seichi-...-kaisetsu.pdf → seichi-...-kaisetsu-e1.pdf → -e2 …（CLAUDE.md：差しかえは別名にする）"""
    base = re.sub(r"(-e\d+)?\.pdf$", "", cur)
    n = 1
    m = re.search(r"-e(\d+)\.pdf$", cur)
    if m: n = int(m.group(1)) + 1
    while os.path.exists(os.path.join(pub_dir, f"{base}-e{n}.pdf")): n += 1
    return f"{base}-e{n}.pdf"


def current_pdf(root, m):
    """materials.json に載っている、今公開中のファイル名（-eN がついていることもある）。"""
    base = os.path.basename(m["pdf"])[:-4]
    mj = open(os.path.join(root, "public/materials.json"), encoding="utf-8").read()
    hit = re.findall(r"materials/(" + re.escape(base) + r"(?:-e\d+)?\.pdf)", mj)
    return hit[0] if hit else None


def main():
    args = sys.argv[1:]
    path = args.pop(0)
    roots = {}
    while "--root" in args:
        i = args.index("--root"); k, v = args[i + 1].split("=", 1); roots[k] = v; del args[i:i + 2]
    publish = "--publish" in args
    report_path = args[args.index("--report") + 1] if "--report" in args else None
    raw = json.load(open(path, encoding="utf-8"))
    edits = [dict(d.get("data", d), _id=d.get("id", "")) for d in raw]
    rep = dict(edits=[], requests=[], built=[])
    todo = []
    for e in edits:
        if e.get("kind") == "request":
            rep["requests"].append(dict(id=e["_id"], mid=e["mid"], page=e["page"], text=e["n"])); continue
        m = BY_ID[e["mid"]]
        err = apply_one(os.path.join(roots[m["branch"]], e["f"]), int(e["l"]), e["o"], e["n"])
        rep["edits"].append(dict(id=e["_id"], mid=e["mid"], page=e["page"], ok=not err, err=err or ""))
        if not err:
            ids = [x for x in BY_ID if e["f"] in BY_ID[x]["src"]] if e["f"].endswith("common.py") else [e["mid"]]
            todo += [x for x in ids if x not in todo]
    for mid in todo:
        m = BY_ID[mid]; root = roots[m["branch"]]
        before = m["pdf"] if m["pdf"].startswith("/") else os.path.join(root, "public/materials", current_pdf(root, m) or os.path.basename(m["pdf"]))
        r = subprocess.run(m["build"], shell=True, cwd=os.path.join(root, m["cwd"]), capture_output=True, text=True)
        out = os.path.join(root, m["out"])
        info = dict(mid=mid, ok=r.returncode == 0 and os.path.exists(out), log=(r.stdout + r.stderr)[-600:])
        if info["ok"]:
            ta, tb = texts(before), texts(out)
            info["pages_before"], info["pages_after"] = len(ta), len(tb)
            info["changed_pages"] = [i + 1 for i in range(max(len(ta), len(tb))) if (ta[i] if i < len(ta) else None) != (tb[i] if i < len(tb) else None)]
            if publish and m["branch"] == "main":
                pub = os.path.join(root, "public/materials")
                cur = current_pdf(root, m)
                new = next_name(pub, cur or os.path.basename(m["pdf"]))
                shutil.copy(out, os.path.join(pub, new))
                subprocess.run([sys.executable, os.path.join(root, "tools/compress_pdfs.py"), os.path.join(pub, new)], cwd=root, capture_output=True)
                for j in ("public/materials.json", "public/print.json"):
                    p = os.path.join(root, j)
                    if cur and os.path.exists(p):
                        s = open(p, encoding="utf-8").read()
                        if cur in s: open(p, "w", encoding="utf-8").write(s.replace("materials/" + cur, "materials/" + new))
                if cur and os.path.exists(os.path.join(pub, cur)): os.remove(os.path.join(pub, cur))
                info["published"] = dict(old=cur, new=new)
            elif publish:
                info["published"] = dict(note=f"ブランチ {m['branch']} の教材なので Gトレには出していない（PDFは {m['out']}）")
        rep["built"].append(info)
    s = json.dumps(rep, ensure_ascii=False, indent=1)
    if report_path: open(report_path, "w", encoding="utf-8").write(s)
    print(s)


if __name__ == "__main__":
    main()
