"""社会（地理）学校ワーク 中2 三尻中（p.66〜80）。中身は src/w_g2m.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中2", "社会", "地理", True
EZZ = (1, 734)      # やさしい解説のページの倍率・幅（カードを1ページに4枚）
import rk; rk.U.clear()
sys.modules.pop("w_g2m", None); [sys.modules.pop(m, None) for m in ("kg", "kj")]
import w_g2m as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 三尻中": None}
