"""社会（歴史）学校ワーク 中1 幡羅中。中身は src/w_h1h.py（くわしい解説だけ）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中1", "社会", "歴史", True
EZZ = (1, 734)      # やさしい解説のページの倍率・幅（カードを1ページに4枚）
import rk; rk.U.clear()
sys.modules.pop('w_h1h', None)
import w_h1h as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 幡羅中": None}
