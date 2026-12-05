import os,sys,importlib; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from core import build
# 使い方: python3 build.py 2026 [出力PDF]（省略時 /tmp/w/out2026.pdf）
y=sys.argv[1]; m=importlib.import_module('a'+y[2:])
out=sys.argv[2] if len(sys.argv)>2 else f'/tmp/w/out{y}.pdf'
os.makedirs(os.path.dirname(os.path.abspath(out)),exist_ok=True)
intro={'2026':'令和8年度（2026年春実施）','2025':'令和7年度（2025年春実施）','2024':'令和6年度（2024年春実施）'}[y]
n,info=build(int(y),m.PDF,m.QS,out,intro=f'{intro}の埼玉県公立高校 学力検査問題 社会（大問1〜6・全{len(m.QS)}問）の解説です。')
print(n, len(m.QS)); print([x for x in info if x[1]>1])
