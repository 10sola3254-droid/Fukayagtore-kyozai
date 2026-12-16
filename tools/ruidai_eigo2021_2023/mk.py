# 使い方: python3 mk.py e23g2 out.pdf
import sys, os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, '..', 'ruidai_eigo2026'))
import ek
html = '/tmp/%s.html' % sys.argv[1]
ek.main(sys.argv[1], html)
r = subprocess.run(['node', 'render.js', html, os.path.abspath(sys.argv[2])], cwd='/home/claude/build', capture_output=True, text=True)
print(r.stdout[-800:], r.stderr[-800:])
