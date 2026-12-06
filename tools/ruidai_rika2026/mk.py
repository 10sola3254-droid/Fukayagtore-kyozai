import sys, importlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rf
mod = importlib.import_module(sys.argv[1])
html = rf.build(mod.T, mod.blocks()).replace('中3 数学', '中3 理科').replace('</style>', '.box{border:1.2px solid #777;border-radius:2mm;padding:1.5mm 3mm;margin:1.5mm 0;background:#fff}</style>', 1)
open(sys.argv[2], 'w').write(html)
