"""ほかの学校ワーク（w_xxx.py）の図の部品だけを読みこむ（sec と setup は動かさない）"""
import ast, pathlib
def defs(name, G):
    p = pathlib.Path(__file__).with_name(f'w_{name}.py'); t = ast.parse(p.read_text())
    t.body = [n for n in t.body if not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Call) and getattr(n.value.func, 'id', '') in ('sec', 'setup'))]
    exec(compile(t, str(p), 'exec'), G)
