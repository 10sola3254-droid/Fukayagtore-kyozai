"""数学 冬休み課題 中1 藤沢中（補充プリント4枚・冬休み明け実力テスト過去問2回）。中身は src/x3.py、問題ページは src/mk_x3.py（2026-12-25）"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK, EASY = "中1", "数学", "冬休み課題", True
SCHOOLS = {"中1 藤沢中": None}
def load3(name, U):
    """pm/*.pos.json → UNITS。番号は (1)・(1)①〜⑧・(48) まで"""
    import pmk
    P = pmk.pos(name); un = json.load(open(pmk.PM + name + ".un.json")); o = []; M = "①②③④⑤⑥⑦⑧"
    lab = lambda l: l[1:-1] if l[-1] == ")" else l[1:-2] + "." + str(M.index(l[-1]) + 1)
    for (no, t, pr, _, L), pg in zip(U, un):
        s = []
        for n, _k in L:
            H = [(j, h["r"]) for j, p in enumerate(pg, 1) for h in P[p - 1]["h"] if h["d"] == n][0]; K = [(j, k) for j, p in enumerate(pg, 1) for k in P[p - 1]["k"] if k["d"] == n]
            s.append(f'{n}@{H[0]},{round(H[1][0]) + 8},{round(H[1][1]) + 16} ' + " ".join(f'{lab(k["l"])}:{j},{round(k["r"][0])},{round((k["r"][1] + k["r"][3]) / 2)}' for j, k in K if k["l"]))
        o.append((no, t, [(pmk.F_(name), p) for p in pg], "\n".join(s), pr))
    return o
import x3_units
UNITS = load3("x3m", x3_units.UN) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pm/x3m.un.json")) else []
