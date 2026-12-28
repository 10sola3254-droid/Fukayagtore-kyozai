# 図の寸法線の自動変換（sunpo_svg.convert_html）を止める。英語・本庄東の類題では使わない
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import sunpo_svg
sunpo_svg.convert_html = lambda h, *a, **k: (h, 0, [])
