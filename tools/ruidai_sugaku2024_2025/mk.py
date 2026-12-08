# 使い方: python3 mk.py y25g1 out.pdf   （HTML を作って node render.js で PDF に）
import sys, importlib, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa  path 設定
mod = importlib.import_module(sys.argv[1])
html = '/tmp/%s.html' % sys.argv[1]
open(html, 'w').write(common.rd.build(mod.T, mod.blocks()))
r = subprocess.run(['node', 'render.js', html, os.path.abspath(sys.argv[2])], cwd='/home/claude/build', capture_output=True, text=True)
print(r.stdout[-1500:], r.stderr[-800:])
