"""GKT2026 学力アップ問題集 中2 数学（問題17・18・30・31・32）。中身は src/w_gkt2s.py。位置は gktw.xy（元のスキャン110dpi）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
import gktw
GRADE, SUBJ, BOOK = "中2", "数学", "学力アップ問題集"
WHOLE0, WHOLE0P = "まるごと", "表紙・p.18〜19・p.52〜63・模範解答"          # 単元0：1冊まるごと（gkt_zen.py）
SCHOOLS = {s: None for s in gktw.CHU2}          # 中2の全部の学校（冬休みの宿題。2026-12-23 先生の指示）
A = gktw.FILE["math"]
def u(no, title, pr, pp, d, *items):
    f = lambda p, x, y: "%d,%d,%d" % (pp.index(p) + 1, *gktw.xy("math", p, x, y))
    return (no, title, [(A, gktw.no("math", p)) for p in pp], f"大問{no}@{f(*d)} " + " ".join(f"{n}:{f(p, x, y)}" for n, p, x, y in items), pr)
UNITS = [
 u("17", "累積度数", "p.18", [14], (14, 222, 196)),
 u("18", "相対度数", "p.19", [15], (15, 188, 176)),
 u("30", "三角形を切ってできる四角形", "p.52〜55", [2, 3, 4, 5], (2, 186, 190), (1, 3, 188, 227), (2, 4, 152, 196), (3, 5, 188, 586)),
 u("31", "2つの直線が平行になるわけ", "p.56〜59", [6, 7, 8, 9], (6, 182, 189), (1, 7, 186, 850), (2, 8, 178, 190)),
 u("32", "平行四辺形になることの証明", "p.60〜63", [10, 11, 12, 13], (10, 180, 153), (1, 10, 165, 860), (2, 11, 178, 170), (3, 12, 178, 153)),
]
