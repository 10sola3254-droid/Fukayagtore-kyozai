"""数学 冬休みの課題（4月〜12月の総復習） 中1 上柴中。中身は src/xm.py、問題ページは src/mk_x1m.py"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK, EASY = "中1", "数学", "冬休み課題", True
SCHOOLS = {"中1 上柴中": None}
def load(name, U):
    """問題ページの位置（pm/*.pos.json）→ UNITS"""
    import pmk
    P = pmk.pos(name); un = json.load(open(pmk.PM + name + ".un.json")); o = []
    for (no, t, pr, _, L), pg in zip(U, un):
        s = []
        for n, _k in L:
            H = [(j, h["r"]) for j, p in enumerate(pg, 1) for h in P[p - 1]["h"] if h["d"] == n][0]; K = [(j, k) for j, p in enumerate(pg, 1) for k in P[p - 1]["k"] if k["d"] == n]
            lab = lambda l: l[1:].replace(")", "") if len(l) < 5 and l[-1] == ")" else l[1:].replace(")", ".")[:-1] + str("①②③④".index(l[-1]) + 1)
            s.append(f'{n}@{H[0]},{round(H[1][0]) + 8},{round(H[1][1]) + 16} ' + " ".join(f'{lab(k["l"])}:{j},{round(k["r"][0])},{round((k["r"][1] + k["r"][3]) / 2)}' for j, k in K if k["l"]))
        o.append((no, t, [(pmk.F_(name), p) for p in pg], "\n".join(s), pr))
    return o
import xm_units
UNITS = load("x1m", xm_units.UM)
