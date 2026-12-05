# -*- coding: utf-8 -*-
# 使い方: python3 register3.py e2026_1 eigo 英語 -r3（build3.py で作った out3/ のPDFを登録し、古い版を消す）
import sys, os, json, shutil, subprocess, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
mod = importlib.import_module(sys.argv[1]); code = sys.argv[2]; subj = sys.argv[3]
suf = sys.argv[4] if len(sys.argv) > 4 else ""
m = mod.META; y = m["year"]; k = 1 if "第1回" in m["kai"] else 2
REPO = "/home/claude/fukayagtore-kyozai"; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out3")
base0 = f"seichi-{y}-{k}-{code}"; base = base0 + suf
unit = f"{y}年度 第{k}回（単願）"
rows = []
files = [(f"{base}-kaisetsu.pdf", f"くわしい解説", "くわしい解説（全大問・使う型・最初の一手・ステップごとの図）")]
for i, d in enumerate(mod.DAIMON, 1):
    files.append((f"{base}-tn{i:02d}.pdf", "解き直しプリント", f"{d['id']} {d['title']}"))
for fn, kind, topic in files:
    dst = f"{REPO}/public/materials/{fn}"
    shutil.copy(f"{OUT}/{fn}", dst)
    subprocess.run(["python3", f"{REPO}/tools/compress_pdfs.py", dst], capture_output=True)
    rows.append({"教科": "私立入試対策", "フォルダ": f"正智深谷高校/{y}年度/{kind}/{subj}", "単元": unit, "細かい単元": topic, "URL": f"materials/{fn}"})
p = f"{REPO}/public/materials.json"
lines = open(p, encoding="utf-8").read().rstrip().split("\n")
assert lines[-1] == "]"
body = lines[:-1]
urls = {r["URL"] for r in rows}
body = [l for l in body if not any(f'"{u}"' in l for u in urls)]
if suf:
    old = [l for l in body if f'"materials/{base0}-' in l]
    body = [l for l in body if l not in old]
    for l in old:
        fn = json.loads(l.strip().rstrip(","))["URL"]
        fp = f"{REPO}/public/{fn}"
        if os.path.exists(fp): os.remove(fp)
if not body[-1].endswith(","):
    body[-1] += ","
new = [ "  " + json.dumps(r, ensure_ascii=False) + "," for r in rows]
new[-1] = new[-1][:-1]
open(p, "w", encoding="utf-8").write("\n".join(body + new + ["]"]) + "\n")
json.load(open(p, encoding="utf-8"))
print("registered", len(rows))
