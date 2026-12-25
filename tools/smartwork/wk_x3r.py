"""理科 冬休み課題 中1 藤沢中（理科の復習①〜⑥）。中身は src/x3r.py、問題ページは src/mk_x3.py（2026-12-25）"""
from wk_x3m import *
from wk_x3m import load3
import x3r_units
SUBJ = "理科"
UNITS = load3("x3r", x3r_units.UN) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pm/x3r.un.json")) else []
