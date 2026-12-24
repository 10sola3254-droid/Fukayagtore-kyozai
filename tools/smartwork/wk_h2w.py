"""社会（歴史）学校ワーク 中2 川本中。中身は src/w_h2w.py（くわしい解説だけ）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中2", "社会", "歴史", True
EZZ = (1, 734)      # やさしい解説のページの倍率・幅（カードを1ページに4枚）
import rk; rk.U.clear()
sys.modules.pop('w_h2w', None)
import w_h2w as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中2 川本中": None}
