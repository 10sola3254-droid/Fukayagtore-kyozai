# python3 mk.py 2026_1 [1 2 …] → public/materials/honjo-2026-1-sugaku-ruidai-N.pdf（/home/claude/build に puppeteer-core・katex・@fontsource/biz-udpgothic）
import sys, os, subprocess, importlib, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import hc
import sunpo_svg   # 文から長さを読んで図に寸法線を足すしくみは使わない（となりの問題の数が入ることがある）。長さは図の関数で書く
sunpo_svg.convert_html = lambda h: (h, 0, [])
key = sys.argv[1]; y, k = key.split('_')
M = importlib.import_module('h' + key)
shutil.copy(hc.R('nyushi_sugaku2026_r4', 'render.js'), '/home/claude/build/render.js')
CSS = '<style>.calc tr:has(.mfrac) td{padding-top:1mm;padding-bottom:1mm}.ans:has(.mfrac){margin:2mm 0}</style>'
for n in [int(a) for a in sys.argv[2:]] or sorted(M.D):
    T, blocks = M.D[n]()
    h = '/tmp/honjo_%s_%d.html' % (key, n); open(h, 'w').write(hc.rd.build(T, blocks).replace('</head>', CSS + '</head>'))
    out = hc.R('..', 'public', 'materials', 'honjo-%s-%s-sugaku-ruidai-%d.pdf' % (y, k, n))
    r = subprocess.run(['node', 'render.js', h, out], cwd='/home/claude/build', capture_output=True, text=True)
    print(n, r.stdout[-300:].strip(), r.stderr[-300:].strip())
import json
p = os.path.join(hc.HERE, 'titles.json'); t = json.load(open(p)) if os.path.exists(p) else {}
t[key] = {str(n): v for n, v in M.TITLES.items()}; json.dump(t, open(p, 'w'), ensure_ascii=False, indent=1, sort_keys=True)
