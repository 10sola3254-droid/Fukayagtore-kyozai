# 使い方: python3 reflect.py 2026 1 sugaku  … out の ruidai PDF を main に入れ、同じ年・回・教科の tn を置きかえる
import sys, json, os, shutil, glob, subprocess
y, k, subj = sys.argv[1:4]
REPO = os.environ.get("REPO", "/home/claude/fukayagtore-kyozai"); OUT = os.environ.get("OUT", "/home/claude/r5/tools/seichi/ruidai/out")
mj = os.path.join(REPO, "public/materials.json")
d = json.load(open(mj))
new = sorted(glob.glob(f"{OUT}/seichi-{y}-{k}-{subj}-ruidai-*.pdf"))
assert new, "PDF がない"
cnt = 0
for x in d:
    u = x.get("URL", "")
    if u.startswith(f"materials/seichi-{y}-{k}-{subj}-r3-tn"):
        nn = u.split("-tn")[1][:2]
        src = f"{OUT}/seichi-{y}-{k}-{subj}-ruidai-{nn}.pdf"
        assert os.path.exists(src), src
        dst = f"materials/seichi-{y}-{k}-{subj}-ruidai-{nn}.pdf"
        shutil.copy(src, os.path.join(REPO, "public", dst))
        os.remove(os.path.join(REPO, "public", u))
        x["URL"] = dst
        x["細かい単元"] = x["細かい単元"].replace("（基本問題編）", "").replace("（標準問題編）", "").replace("　", "　").strip()
        cnt += 1
assert cnt == len(new), (cnt, len(new))
s = "[\n" + ",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in d) + "\n]\n"
open(mj, "w").write(s)
subprocess.run(["python3", "tools/compress_pdfs.py"] + [os.path.join(REPO, "public", f"materials/seichi-{y}-{k}-{subj}-ruidai-{os.path.basename(p).split('-ruidai-')[1]}") for p in new], cwd=REPO)
print("置きかえ", cnt)
