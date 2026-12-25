"""社会（地理）学校ワーク 中2 川本中（p.42〜80）。中身は src/w_g2f.py（藤沢中と同じワーク）。くわしい解説だけ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中2", "社会", "地理", False
import rk; rk.U.clear()
[sys.modules.pop(m, None) for m in ("w_g2w", "w_g2f", "gh", "w_g2m", "kg", "kj")]
import w_g2w as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 川本中": None}
