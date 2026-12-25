"""社会（地理）学校ワーク 中2 藤沢中（p.22〜80）。中身は src/w_g2f.py。くわしい解説だけ（先生の指示：2026-12-25）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中2", "社会", "地理", False
import rk; rk.U.clear()
[sys.modules.pop(m, None) for m in ("w_g2f", "gh", "w_g2m", "kg", "kj")]
import w_g2f as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 藤沢中": None}
