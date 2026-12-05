import os
from core import build_kaisetsu, build_master
from d1 import D1
from d2 import D2
from d3 import D3
from d4 import D4
from d5 import D5
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"); os.makedirs(O, exist_ok=True)
LEAD = ("この1冊だけで、本番の問題と答えの出し方がわかるようにしています。どの問題も「聞かれていること → 問題 → 答え → この問題で使う型 → 最初の一手の理由 → ステップ（図つき）」の順です。"
        "英文はスラッシュ（／）で区切り、下に日本語訳をのせています。<span class='mk'>黄色</span>が答えの根拠、<span class='r'>赤</span>が答えです。")
LEAD2 = ("例題（本番の問題）の解説を読んだら、すぐ下の「練習」を解きましょう。練習の答えは点線の下にあります。解いてから見ること。"
         "英文はスラッシュ（／）で区切り、下に日本語訳をのせています。<span class='mk'>黄色</span>が答えの根拠、<span class='r'>赤</span>が答えです。")
import sys
which = sys.argv[1:] or ["k", "2", "3", "4", "5"]
if "k" in which: build_kaisetsu([D1, D2, D3, D4, D5], LEAD, f"{O}/kaisetsu.pdf")
for d in [D2, D3, D4, D5]:
    if str(d["n"]) in which: build_master(d, LEAD2, f"{O}/master{d['n']}.pdf")
print("ok")
