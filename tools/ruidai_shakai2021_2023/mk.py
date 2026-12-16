# 使い方: python3 mk.py s23_1 out.pdf   （../ruidai_shakai2026/sk.py で HTML → node render.js で PDF）
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'ruidai_shakai2026'))
import sk
hp = '/tmp/sk_%s.html' % sys.argv[1]
sk.main(sys.argv[1], hp)
r = subprocess.run(['node', 'render.js', hp, os.path.abspath(sys.argv[2])], cwd='/home/claude/build', capture_output=True, text=True)
print('\n'.join(l for l in r.stdout.splitlines() if 'over=0' not in l), r.stderr[-800:])
