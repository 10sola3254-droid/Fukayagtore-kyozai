# 使い方: python3 mk.py n261_1 out.pdf   （HTML を作って node render.js で PDF に。/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic と render.js）
import sys, importlib, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nc  # noqa
mod = importlib.import_module(sys.argv[1])
html = '/tmp/nousan_%s.html' % sys.argv[1]
open(html, 'w').write(nc.rd.build(mod.T, mod.blocks()))
r = subprocess.run(['node', 'render.js', html, os.path.abspath(sys.argv[2])], cwd='/home/claude/build', capture_output=True, text=True)
print(r.stdout[-1500:], r.stderr[-800:])
