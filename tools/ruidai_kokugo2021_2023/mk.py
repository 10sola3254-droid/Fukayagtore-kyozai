# 使い方: python3 mk.py k23_1 out.pdf   （../ruidai_kokugo2026/kk.py で HTML → node render.js で PDF）
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'ruidai_kokugo2026'))
import kk
hp = '/tmp/kk_%s.html' % sys.argv[1]
kk.main(sys.argv[1], hp)
r = subprocess.run(['node', 'render.js', hp, os.path.abspath(sys.argv[2])], cwd='/home/claude/build', capture_output=True, text=True)
print('\n'.join(l for l in r.stdout.splitlines() if 'over=0' not in l), r.stderr[-800:])
