# 作業用：くわしい解説のデータを短く表示する
import sys, re
from src import Src, clean
key = sys.argv[1]
def strip(t): return re.sub(r"<[^>]+>", "", clean(t))
for n in range(1, 6):
    s = Src(key, n)
    print(f"=== 大問{n} {s.D['title']}")
    if s.lt:
        for no, qe, qj, cs, a, p in s.lt:
            print(f" No.{no} {qe}｜{qj}｜" + " ".join(f"{x}{e}({j})" for x, e, j in cs) + f"｜答{a}｜{strip(p)}")
        continue
    for i, t in enumerate(s.paras): print(" 段", i, t)
    for x in s.sls: print(f"  [{x['para']}] {clean(x['en'])}" + (f" ＜{x['spk']}＞" if x.get('spk') else ""))
    for i, c in enumerate(s.cards, 1):
        print(f" Q{i} {c['no']} {c['ttl']}｜{strip(s.prob(i))}")
        if "ox" in c:
            for r in s.ox(i): print("    ", r[0], strip(r[1]), r[2], r[3], strip(r[4]))
        if "ans" in c: print("    答", strip(s.ans(i)))
        for nm in ("bub", "miss", "askline"):
            for a, k in c.get(nm, []): print(f"    {nm}:", strip(a[0])[:160])
