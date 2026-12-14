# 立方体の展開図を組み立てる（重なる点・辺・向かい合う面を計算）
import numpy as np
def fold(faces):
    """faces: {名前: (c, r)}。最初の面を底にする"""
    names = list(faces); pos = {faces[k]: k for k in names}
    st = {names[0]: (np.zeros(3), np.array([1., 0, 0]), np.array([0., 1, 0]), np.array([0., 0, -1]))}
    q = [names[0]]
    while q:
        k = q.pop(0); c, r = faces[k]; O, u, v, n = st[k]
        for dc, dr in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = pos.get((c + dc, r + dr))
            if nb is None or nb in st: continue
            if dc == 1: st[nb] = (O + u, -n, v, u)
            elif dc == -1: st[nb] = (O - n, n, v, -u)
            elif dr == 1: st[nb] = (O + v, u, -n, v)
            else: st[nb] = (O - n, u, n, -v)
            q.append(nb)
    return st

def point3(st, faces, k, p):
    O, u, v, n = st[k]; c, r = faces[k]
    return tuple(np.round(O + (p[0] - c) * u + (p[1] - r) * v, 6))

def analyze(faces, labels):
    """labels: {(x,y): 'A'} 展開図の頂点 → 3D の同じ点ごとにまとめる"""
    st = fold(faces)
    centers = {k: tuple(np.round(st[k][0] + 0.5 * st[k][1] + 0.5 * st[k][2], 6)) for k in faces}
    assert len(set(centers.values())) == 6, "立方体にならない"
    P3 = {}
    for (x, y), L in labels.items():
        for k, (c, r) in faces.items():
            if c <= x <= c + 1 and r <= y <= r + 1:
                P3[L] = point3(st, faces, k, (x, y)); break
    opp = {}
    for a in faces:
        for b in faces:
            if a < b and np.allclose(np.array(centers[a]) + np.array(centers[b]), [1, 1, 0]) is False:
                pass
    cen = {k: np.array(v) for k, v in centers.items()}
    for a in faces:
        for b in faces:
            if a != b and np.linalg.norm(cen[a] - cen[b]) > 0.99: opp[a] = b
    return P3, opp
