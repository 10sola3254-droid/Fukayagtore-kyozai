"""英語の学校ワーク 中1 藤沢中（NEW HORIZON 1 準拠）。中身は src/e1f.txt（2026-12-25 先生の指示：答えが載っていないワークに解説・やさしい解説）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中1", "英語", "学校ワーク"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_e1f as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 藤沢中": None}
