# 使い方: python3 mk.py 261 出力フォルダ  （2026第1回の大問3・4・5 → nousan-2026-1-eigo-ruidai-{3,4,5}.pdf）
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nk
key, od = sys.argv[1], sys.argv[2]
os.makedirs(od, exist_ok=True)
for d in (sys.argv[3:] or ['3', '4', '5']):
    nk.build(key, int(d), os.path.join(od, 'nousan-20%s-%s-eigo-ruidai-%s.pdf' % (key[:2], key[2], d)))
