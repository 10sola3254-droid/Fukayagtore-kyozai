"""r4（国語プロンプト版）の中身（k2026_N.py）を読みこんで、辞書にする。"""
import sys, os, importlib
R4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'seichi_kokugo_r4')
sys.path.insert(0, R4)
import parts
class EX(tuple): pass
def _ex(label, text, yaku=None): return EX((label, text, yaku))
parts.ex = _ex

def load(name):
    m = importlib.import_module(name)
    m.ex = _ex
    out = {}
    for key in ('ONE', 'TWO', 'THREE', 'FOUR'):
        D = getattr(m, key, None)
        if not D: continue
        for q in D['qs']:
            d = q if isinstance(q, dict) else dict(q.__dict__)
            out[(D['id'], d.get('no'))] = d
    return out

def load_mod(name):
    m = importlib.import_module(name)
    m.ex = _ex
    return m
