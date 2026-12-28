"""英語の学校ワーク 中1 三尻中の残り。中身は src/e1m.txt（2026-12-28 先生の指示：答えが載っていないワークに解説・やさしい解説）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中1", "英語", "学校ワーク"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_e1m as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 三尻中": None}
