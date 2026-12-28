"""英語の学校ワーク 中2 上柴中（＝藤沢中の Unit 6）。中身は src/e2k.txt（2026-12-25 先生の指示：答えが載っていないワークに解説・やさしい解説）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"))
GRADE, SUBJ, BOOK = "中2", "英語", "学校ワーク"
import rk; rk.U.clear()      # 学校ワークごとに単元表を分ける
import w_e2k as _w
UNITS, ROWS = rk.units(), rk.rows()
# 学校ごとに入れる単元。None＝全部。藤沢中は Unit 6（p.78〜98）だけ同じワーク。Let's Read 2（p.96〜97）は2026-12-28に追加（教科書の本文がないと決まらない所は、さがし方をのせた）
SCHOOLS = {"中2 上柴中": None, "中2 藤沢中": [u[0] for u in UNITS if int(u[0]) >= 78]}
