"""world-atlas（Natural Earth 50m。ISC／パブリックドメイン）の国の形 → 簡略化して wj.json"""
import json, sys, math
T = json.load(open('node_modules/world-atlas/countries-50m.json')); sc, tr = T['transform']['scale'], T['transform']['translate']
A = []
for a in T['arcs']:
    x = y = 0; P = []
    for dx, dy in a: x += dx; y += dy; P.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
    A.append(P)
def ring(r):
    P = []
    for i in r:
        a = A[i] if i >= 0 else A[~i][::-1]; P += a[(1 if P else 0):]
    return P
def dp(P, e):
    if len(P) < 3: return P
    a, b = P[0], P[-1]; m = 0; k = 0
    for i in range(1, len(P) - 1):
        x, y = P[i]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        d = math.hypot(x - a[0], y - a[1]) if L == 0 else abs(dy * (x - a[0]) - dx * (y - a[1])) / L
        if d > m: m, k = d, i
    return dp(P[:k + 1], e)[:-1] + dp(P[k:], e) if m > e else [a, b]
def simp(P, e):
    n = len(P) // 2; return dp(P[:n + 1], e)[:-1] + dp(P[n:], e)
def area(P): return abs(sum(P[i][0] * P[i + 1][1] - P[i + 1][0] * P[i][1] for i in range(len(P) - 1))) / 2
O = {}
for g in T['objects']['countries']['geometries']:
    n = g['properties']['name']; R = [p[0] for p in g['arcs']] if g['type'] == 'MultiPolygon' else [g['arcs'][0]] if g['type'] == 'Polygon' else []
    L = []
    for r in R:
        P = ring(r); a = area(P)
        if a < .02: continue
        Q = simp(P, .06 if a < 3 else .1)
        if len(Q) >= 4: L.append([[round(x, 2), round(y, 2)] for x, y in Q])
    if L: L.sort(key=lambda q: -area(q)); O[n] = L
json.dump(O, open(sys.argv[1], 'w'), separators=(',', ':'))
print(len(O), sum(len(r) for L in O.values() for r in L), 'pts'); print(sorted(O)[:300])
