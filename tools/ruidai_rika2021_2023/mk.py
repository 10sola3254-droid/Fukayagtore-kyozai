# 使い方: python3 mk.py r23_1 out.pdf   （HTML を作って node render.js で PDF に。/home/claude/build に render.js）
import sys, importlib, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'ruidai_rika2026'))
import rf
mod = importlib.import_module(sys.argv[1])
html = rf.build(mod.T, mod.blocks()).replace('中3 数学', '中3 理科').replace('</style>', '.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}</style>', 1)
hp = '/tmp/rk_%s.html' % sys.argv[1]
open(hp, 'w').write(html)
r = subprocess.run(['node', 'render.js', hp, os.path.abspath(sys.argv[2])], cwd='/home/claude/build', capture_output=True, text=True)
print(r.stdout[-300:], r.stderr[-800:])
