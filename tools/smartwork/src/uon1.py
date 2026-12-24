"""気候帯プリントの雨温図（もとのプリントのグラフから読みとって、かき直したもの。年平均・年降水量は印刷の値と一致）"""
D = [((-30, 30, -20, 500, -9.3, 404), [-26, -27, -24, -14, -3, 5, 8, 7, 2, -6, -14, -20], [20, 20, 22, 24, 30, 34, 53, 73, 53, 33, 24, 18]),
 ((-20, 30, -20, 500, .9, 479), [-17.5, -14, -6, 3, 10, 16, 18, 15, 8.5, 1, -8, -15], [15, 9, 12, 20, 37, 80, 110, 95, 50, 20, 17, 14]),
 ((-20, 30, -20, 500, 15.6, 717), [8.4, 9, 10.9, 13.2, 17.6, 21.6, 24.4, 24.1, 20.9, 16.4, 11.9, 9], [74, 73, 58, 60, 35, 21, 14, 33, 75, 98, 93, 83]),
 ((-20, 40, -20, 600, 29.6, 509), [24.5, 27.5, 31.5, 34.5, 34.3, 31.8, 29, 28.3, 29.5, 31, 28.5, 25], [0, 0, 3, 8, 27, 77, 140, 165, 83, 6, 0, 0]),
 ((-20, 30, -20, 500, 26.5, 2712), [26.9, 26.9, 27, 26.9, 26.6, 26.2, 25.9, 25.9, 26.1, 26.4, 26.5, 26.6], [420, 357, 330, 205, 197, 141, 101, 99, 128, 139, 231, 364]),
 ((-20, 30, -20, 500, 12.4, 745), [13, 13.1, 13, 12.4, 11.7, 11.1, 10.8, 11.5, 12.4, 13.3, 13.4, 13.1], [162, 130, 108, 45, 10, 4, 4, 7, 22, 51, 80, 122])]
def svg(k, z=1.0):
    (lo, hi, base, pm, am, ap), T, P = D[k]; W, H = 168, 176; Y = lambda t: 14 + (hi - t) / (hi - lo) * H; b = Y(base); s = (b - 14) / pm; X = lambda i: 34 + (i + .5) * W / 12
    assert abs(sum(T) / 12 - am) < .06 and abs(sum(P) - ap) < 1, (k, sum(T) / 12, sum(P))
    t_ = lambda x, y, v, a='end', z=10.5, w='', c='#222': f'<text x="{x:.1f}" y="{y:.1f}" font-size="{z}" text-anchor="{a}" font-weight="{w}" fill="{c}" dominant-baseline="central">{v}</text>'
    o = f'<rect x="34" y="14" width="{W}" height="{H}" fill="#fff" stroke="#333" stroke-width="1.3"/>'
    for v in range(lo, hi + 1, 10): o += f'<line x1="34" x2="{34 + W}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{"#333" if v == base else "#bbb"}" stroke-width="{1 if v == base else .7}"/>' + t_(30, Y(v), str(v).replace('-', '−'))
    for v in range(0, pm + 1, 100): o += t_(34 + W + 4, b - v * s, v, 'start')
    for i, p in enumerate(P): o += f'<rect x="{X(i) - 6.2:.1f}" y="{b - p * s:.1f}" width="12.4" height="{p * s:.1f}" fill="#9CC3E6" stroke="#1F4E79" stroke-width=".9"/>'
    o += '<polyline points="' + ' '.join(f'{X(i):.1f},{Y(t):.1f}' for i, t in enumerate(T)) + '" fill="none" stroke="#C00000" stroke-width="2"/>'
    o += t_(16, 5, '(℃)') + t_(34 + W + 6, 5, '(mm)', 'start') + t_(X(0), 14 + H + 10, '1月', 'middle') + t_(X(6), 14 + H + 10, '7', 'middle') + t_(X(11), 14 + H + 10, '12', 'middle')
    c = f'年平均気温 <tspan font-weight="bold">{am}℃</tspan>　年降水量 <tspan font-weight="bold">{ap}mm</tspan>'.replace('-', '−')
    c = c.replace('font−weight', 'font-weight'); o += t_(34 + W / 2, 14 + H + 27, c, 'middle', 11.5)
    return f'<svg viewBox="0 -4 240 228" width="{240 * z:.0f}" height="{228 * z:.0f}" font-family="BIZ UDPGothic">{o}</svg>'
