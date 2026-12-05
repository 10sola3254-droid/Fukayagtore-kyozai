# -*- coding: utf-8 -*-
"""修正画面の修正リストを反映する。
  mode="src" の教材 … 元ファイルに書きこむ → build で作り直す
  mode="pdf" の教材 … 公開中のPDFに直接書きこむ（pdfedit.py）
そのあと、変わったページ・ページ数を調べる。Gトレへの公開（public/materials の差しかえ）は --publish のときだけ。

使い方:
  python3 reflect.py edits.json --root main=/repo [--root seichi-sugaku-r4=/worktree] [--publish] [--report out.json]
edits.json は修正画面の db（collection "edits"）から status=pending の文書を並べたもの:
  [{"id": "<doc id>", "data": {...}}, ...]  または  [{...data...}, ...]
kind="text"（元ファイルの文字列）/ "pdf"（PDFの1行）/ "request"（自由な依頼。ここでは何もしない。Claude が読んで手で対応する）

公開のとき（CLAUDE.md のルール）:
  ・PDFは別名（-e1, -e2 …）で置き、tools/compress_pdfs.py で軽くし、materials.json・print.json のURLを書きかえ、古いPDFを消す。
  ・同じ名前の .json（数学の○×位置データ・北辰の表）は、PDF直接修正なら位置が変わらないので新しい名前に写す。
    元ファイルから作り直した教材で .json があるときは、写したうえで ⚠ を出す（作り直しが必要か確認）。
  ・.sets.json（理科の まとめ/A/B/C、社会の雨温図 世界/日本）があるとき:
    理科 rika-yoten-* は tools/split_rika.py で新しいPDFから作り直す。それ以外は分けたPDFにも同じ修正を書きこむ。
出力（--report）: 各修正の OK/NG、作り直した教材、変わったページ番号、ページ数の変化、公開したファイル名。
"""
import glob, json, os, re, shutil, subprocess, sys
import pymupdf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from materials import BY_ID, MATERIALS
from apply import apply_one, rebuild_ids
import pdfedit

WORK = "/tmp/kyozai_reflect"


def texts(pdf):
    return [re.sub(r"\s+", "", p.get_text()) for p in pymupdf.open(pdf)]


def next_name(pub_dir, cur):
    """xxx.pdf → xxx-e1.pdf → -e2 …（CLAUDE.md：差しかえは別名にする）"""
    base = re.sub(r"(-e\d+)?\.pdf$", "", cur)
    n = 1
    m = re.search(r"-e(\d+)\.pdf$", cur)
    if m: n = int(m.group(1)) + 1
    while os.path.exists(os.path.join(pub_dir, f"{base}-e{n}.pdf")): n += 1
    return f"{base}-e{n}.pdf"


def current_pdf(root, m):
    """materials.json に載っている、今公開中のファイル名（-eN がついていることもある）。"""
    base = re.sub(r"\.pdf$", "", os.path.basename(m["pdf"]))
    mj = open(os.path.join(root, "public/materials.json"), encoding="utf-8").read()
    hit = re.findall(r"materials/(" + re.escape(base) + r"(?:-e\d+)?\.pdf)\"", mj)
    return hit[0] if hit else None


def compress(root, path):
    subprocess.run([sys.executable, os.path.join(root, "tools/compress_pdfs.py"), path], cwd=root, capture_output=True)


def publish(root, m, built, edits_for_sets):
    """built（新しいPDF）を Gトレに出す。戻り値 dict(old, new, notes)"""
    pub = os.path.join(root, "public/materials")
    cur = current_pdf(root, m)
    new = next_name(pub, cur or os.path.basename(m["pdf"]))
    shutil.copy(built, os.path.join(pub, new))
    compress(root, os.path.join(pub, new))
    notes = []
    so, sn = (cur or "")[:-4], new[:-4]
    # 位置データ（.json）
    if cur and os.path.exists(os.path.join(pub, so + ".json")):
        shutil.copy(os.path.join(pub, so + ".json"), os.path.join(pub, sn + ".json"))
        os.remove(os.path.join(pub, so + ".json"))
        if m["mode"] == "src": notes.append("⚠ .json（位置データ）は写しただけ。作り直しでレイアウトが変わったなら作り直すこと")
    # まとめ／A／B など
    sets = os.path.join(pub, so + ".sets.json") if cur else ""
    if sets and os.path.exists(sets):
        old_files = [s["file"] for s in json.load(open(sets, encoding="utf-8"))["sets"]]
        if os.path.basename(new).startswith("rika-yoten-"):
            r = subprocess.run([sys.executable, os.path.join(root, "tools/split_rika.py"), os.path.join(pub, new)], cwd=root, capture_output=True, text=True)
            notes.append("split_rika: " + (r.stdout + r.stderr).strip()[-300:])
            if os.path.exists(os.path.join(pub, sn + ".sets.json")):
                for s in json.load(open(os.path.join(pub, sn + ".sets.json"), encoding="utf-8"))["sets"]:
                    compress(root, os.path.join(pub, s["file"]))
        else:
            js = json.load(open(sets, encoding="utf-8"))
            main_t = texts(os.path.join(pub, cur))
            for s in js["sets"]:
                f_old = os.path.join(pub, s["file"])
                st = texts(f_old)
                pmap = {i + 1: main_t.index(t) + 1 for i, t in enumerate(st) if t in main_t}
                f_new = sn + s["file"][len(so):] if s["file"].startswith(so) else re.sub(r"\.pdf$", "-e.pdf", s["file"])
                res = pdfedit.apply_edits(f_old, os.path.join(pub, f_new), edits_for_sets, page_map=pmap)
                bad = [err for _, err in res if err]
                if bad: notes.append(f"⚠ {s['file']} に書けなかった修正: {bad}")
                compress(root, os.path.join(pub, f_new))
                s["file"] = f_new
            json.dump(js, open(os.path.join(pub, sn + ".sets.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        os.remove(sets)
        for f in old_files:
            if os.path.exists(os.path.join(pub, f)): os.remove(os.path.join(pub, f))
    for j in ("public/materials.json", "public/print.json"):
        p = os.path.join(root, j)
        if cur and os.path.exists(p):
            s = open(p, encoding="utf-8").read()
            if "materials/" + cur in s: open(p, "w", encoding="utf-8").write(s.replace("materials/" + cur, "materials/" + new))
    if cur and os.path.exists(os.path.join(pub, cur)): os.remove(os.path.join(pub, cur))
    return dict(old=cur, new=new, notes=notes)


def main():
    args = sys.argv[1:]
    path = args.pop(0)
    roots = {}
    while "--root" in args:
        i = args.index("--root"); k, v = args[i + 1].split("=", 1); roots[k] = v; del args[i:i + 2]
    do_pub = "--publish" in args
    report_path = args[args.index("--report") + 1] if "--report" in args else None
    raw = json.load(open(path, encoding="utf-8"))
    edits = [dict(d.get("data", d), _id=d.get("id", "")) for d in raw]
    rep = dict(edits=[], requests=[], built=[])
    os.makedirs(WORK, exist_ok=True)
    todo = []          # 作り直す（src）
    pdf_edits = {}     # mid → [edit]（pdf）
    for e in edits:
        if e.get("kind") == "request":
            rep["requests"].append(dict(id=e["_id"], mid=e["mid"], page=e["page"], text=e["n"])); continue
        m = BY_ID.get(e["mid"])
        if m is None:
            rep["edits"].append(dict(id=e["_id"], mid=e["mid"], page=e.get("page"), ok=False, err="教材が一覧にない")); continue
        if e.get("kind") == "pdf":
            pdf_edits.setdefault(e["mid"], []).append(e); continue
        err = apply_one(os.path.join(roots[m["branch"]], e["f"]), int(e["l"]), e["o"], e["n"])
        rep["edits"].append(dict(id=e["_id"], mid=e["mid"], page=e["page"], ok=not err, err=err or ""))
        if not err:  # 同じ元ファイルを使う教材はすべて作り直す（共通部品・まとめ版など）
            ids = [x for x in rebuild_ids(e) if BY_ID[x]["branch"] == m["branch"]]
            todo += [x for x in ids if x not in todo]
    jobs = []
    # 1) 元ファイルから作り直す
    done_cmds = {}
    for mid in todo:
        m = BY_ID[mid]; root = roots[m["branch"]]
        before = m["pdf"] if m["pdf"].startswith("/") else os.path.join(root, "public/materials", current_pdf(root, m) or os.path.basename(m["pdf"]))
        key = (m["cwd"], m["build"])
        if key not in done_cmds:  # 同じコマンドで何冊もできるもの（英語 定期試験編など）は1回だけ
            done_cmds[key] = subprocess.run(m["build"], shell=True, cwd=os.path.join(root, m["cwd"]), capture_output=True, text=True)
        r = done_cmds[key]
        out = os.path.join(root, m["out"])
        jobs.append((m, before, out, r.returncode == 0 and os.path.exists(out), (r.stdout + r.stderr)[-600:], []))
    # 2) PDFに直接書きこむ
    for mid, es in pdf_edits.items():
        m = BY_ID[mid]; root = roots[m["branch"]]
        before = os.path.join(root, "public/materials", current_pdf(root, m) or os.path.basename(m["pdf"]))
        out = os.path.join(WORK, mid + ".pdf")
        res = pdfedit.apply_edits(before, out, es)
        okes = []
        for e, err in res:
            rep["edits"].append(dict(id=e["_id"], mid=mid, page=e["page"], ok=not err, err=err or ""))
            if not err: okes.append(e)
        if okes: jobs.append((m, before, out, True, "", okes))
    for m, before, out, ok, log, okes in jobs:
        info = dict(mid=m["id"], mode=m["mode"], ok=ok, log=log)
        if ok:
            ta, tb = texts(before), texts(out)
            info["pages_before"], info["pages_after"] = len(ta), len(tb)
            info["changed_pages"] = [i + 1 for i in range(max(len(ta), len(tb))) if (ta[i] if i < len(ta) else None) != (tb[i] if i < len(tb) else None)]
            if not info["changed_pages"]:
                info["published"] = dict(note="文字の変わったページがないので公開しない")
            elif do_pub and m["branch"] == "main":
                info["published"] = publish(roots["main"], m, out, okes)
            elif do_pub:
                info["published"] = dict(note=f"ブランチ {m['branch']} の教材なので Gトレには出していない（PDFは {m['out']}）")
        rep["built"].append(info)
    s = json.dumps(rep, ensure_ascii=False, indent=1)
    if report_path: open(report_path, "w", encoding="utf-8").write(s)
    print(s)


if __name__ == "__main__":
    main()
