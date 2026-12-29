"""社会（地理）学校ワーク 中1 幡羅中（p.38〜51・76〜95）。中身は src/w_g1h2.py・w_g1h.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中1", "社会", "地理", True
EZZ = (1, 734)      # やさしい解説のページの倍率・幅（カードを1ページに4枚）
import rk; rk.U.clear()
[sys.modules.pop(m, None) for m in ("w_g1h", "w_g1h2", "kw", "w_g1k", "w_g1k2", "w_g1k3")]
import w_g1h as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 幡羅中": None}
