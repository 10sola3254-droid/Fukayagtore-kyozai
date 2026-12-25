"""英語 学校ワーク 中1 三尻中（Here We Go! 準拠。Daily Life 3・4・Unit 7・Unit 8）。中身は src/em1.txt、部品は src/ekm.py（2026-12-25）
 問題ページは english-work-mika1-dl3／dl4／u7／u8.pdf（表は src/em1.src.json）。答えは別冊解答と照合ずみ。別冊解答のページは公開しない。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中1", "英語", "学校ワーク"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_em1 as _w
UNITS, ROWS = rk.units(), rk.rows()
SCHOOLS = {"中1 三尻中": None}
