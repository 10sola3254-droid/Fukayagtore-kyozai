"""社会（地理）学校ワーク 中1 上柴中＝岡部中（同じワーク。p.38〜）。中身は src/w_g1k.py。問題ページは上柴中のスキャンを使う"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, KIND, EASY = "中1", "社会", "地理", True
EZZ = (1, 734)      # やさしい解説のページの倍率・幅（カードを1ページに4枚）
import rk; rk.U.clear()
sys.modules.pop('w_g1k', None); sys.modules.pop('w_g1k2', None); sys.modules.pop('w_g1k3', None)
import w_g1k as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 上柴中": None, "中1 岡部中": None}
