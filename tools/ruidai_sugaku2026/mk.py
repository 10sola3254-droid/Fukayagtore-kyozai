# 使い方: python3 mk.py d1 out.html
import sys, importlib
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import rd
mod = importlib.import_module(sys.argv[1])
open(sys.argv[2], 'w').write(rd.build(mod.T, mod.blocks()))
