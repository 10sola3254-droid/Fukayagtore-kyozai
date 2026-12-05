import sys,importlib; sys.path.insert(0,'/home/claude/shakai')
from core import build
y=sys.argv[1]; m=importlib.import_module('a'+y[2:])
intro={'2026':'令和8年度（2026年春実施）','2025':'令和7年度（2025年春実施）','2024':'令和6年度（2024年春実施）'}[y]
n,info=build(int(y),m.PDF,m.QS,f'/tmp/w/out{y}.pdf',intro=f'{intro}の埼玉県公立高校 学力検査問題 社会（大問1〜6・全{len(m.QS)}問）の解説です。')
print(n, len(m.QS)); print([x for x in info if x[1]>1])
