"""英語 冬休み課題 中1 藤沢中（単語48・英文18）。中身は src/x3e.py・x3e_data.py、問題ページは src/mk_x3.py、チェッカーは src/mk_x3e_drill.py（2026-12-25）"""
from wk_x3m import *
from wk_x3m import load3
import x3e_units
SUBJ = "英語"
UNITS = load3("x3e", x3e_units.UN) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pm/x3e.un.json")) else []
