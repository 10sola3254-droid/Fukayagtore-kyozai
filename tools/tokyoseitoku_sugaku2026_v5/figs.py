# -*- coding: utf-8 -*-
"""SVG 図の部品（文字は 15px≒11pt 以上）"""
NAVY = '#1f3a5f'; AC = '#c2410c'; GR = '#777'

class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.e = w, h, []
    def add(self, s):
        self.e.append(s); return self
    def line(self, x1, y1, x2, y2, c='#111', w=2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>')
    def poly(self, pts, c='#111', w=2, fill='none', dash=None, close=True):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        tag = 'polygon' if close else 'polyline'
        ps = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        return self.add(f'<{tag} points="{ps}" stroke="{c}" stroke-width="{w}" fill="{fill}"{d}/>')
    def path(self, d, c='#111', w=2, fill='none', dash=None):
        dd = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}"{dd}/>')
    def text(self, x, y, s, size=16, c='#111', anchor='middle', bold=False, italic=False):
        b = ' font-weight="bold"' if bold else ''
        it = ' font-style="italic" font-family="Times New Roman, serif"' if italic else ''
        return self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{anchor}" dominant-baseline="middle"{b}{it}>{s}</text>')
    def dot(self, x, y, r=3.5, c='#111'):
        return self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>')
    def circle(self, x, y, r, c='#111', w=2, fill='none', dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{c}" stroke-width="{w}" fill="{fill}"{d}/>')
    def arrow(self, x1, y1, x2, y2, c=NAVY, w=2):
        import math
        a = math.atan2(y2 - y1, x2 - x1); L = 9
        p1 = (x2 - L * math.cos(a - 0.4), y2 - L * math.sin(a - 0.4))
        p2 = (x2 - L * math.cos(a + 0.4), y2 - L * math.sin(a + 0.4))
        self.line(x1, y1, x2, y2, c, w)
        return self.add(f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{c}"/>')
    def arc(self, cx, cy, r, a1, a2, c=AC, w=2, fill='none'):
        """角の弧（度・数学の向き：反時計回り、y 上向き）"""
        import math
        x1 = cx + r * math.cos(math.radians(a1)); y1 = cy - r * math.sin(math.radians(a1))
        x2 = cx + r * math.cos(math.radians(a2)); y2 = cy - r * math.sin(math.radians(a2))
        large = 1 if (a2 - a1) % 360 > 180 else 0
        if fill != 'none':
            return self.path(f'M{cx:.1f},{cy:.1f} L{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 0 {x2:.1f},{y2:.1f} Z', c, w, fill)
        return self.path(f'M{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 0 {x2:.1f},{y2:.1f}', c, w)
    def svg(self, scale=1.0):
        import re
        body = ''.join(self.e)
        if scale < 1:  # 縮小しても文字は 15px（約11pt）以上に保つ
            body = re.sub(r'font-size="([\d.]+)"', lambda m: f'font-size="{max(float(m.group(1)), 15) / scale:.1f}"', body)
        self.e = [body]
        return (f'<svg width="{self.w*scale:.0f}" height="{self.h*scale:.0f}" viewBox="0 0 {self.w} {self.h}" '
                f'xmlns="http://www.w3.org/2000/svg">' + ''.join(self.e) + '</svg>')

class Plane(Fig):
    """座標平面。x0..x1, y0..y1 の範囲を w×h px に。"""
    def __init__(self, w, h, x0, x1, y0, y1, pad=18, grid=False, ticks=True):
        super().__init__(w, h)
        self.x0, self.x1, self.y0, self.y1, self.pad = x0, x1, y0, y1, pad
        if grid:
            for gx in range(int(x0), int(x1) + 1):
                self.line(self.X(gx), self.Y(y0), self.X(gx), self.Y(y1), '#ccc', 1)
            for gy in range(int(y0), int(y1) + 1):
                self.line(self.X(x0), self.Y(gy), self.X(x1), self.Y(gy), '#ccc', 1)
        self.arrow(self.X(x0), self.Y(0), self.X(x1), self.Y(0), '#111', 1.5)
        self.arrow(self.X(0), self.Y(y0), self.X(0), self.Y(y1), '#111', 1.5)
        self.text(self.X(x1) - 4, self.Y(0) + 14, 'x', 17, italic=True)
        self.text(self.X(0) + 12, self.Y(y1) + 6, 'y', 17, italic=True)
        self.text(self.X(0) - 10, self.Y(0) + 13, 'O', 16)
    def X(self, x):
        return self.pad + (x - self.x0) / (self.x1 - self.x0) * (self.w - 2 * self.pad)
    def Y(self, y):
        return self.h - self.pad - (y - self.y0) / (self.y1 - self.y0) * (self.h - 2 * self.pad)
    def curve(self, f, a, b, c='#111', w=2.2, n=120, dash=None):
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n; y = f(x)
            if self.y0 - 1 <= y <= self.y1 + 1:
                pts.append((self.X(x), self.Y(y)))
        return self.poly(pts, c, w, close=False, dash=dash)
    def seg(self, p, q, c='#111', w=2, dash=None):
        return self.line(self.X(p[0]), self.Y(p[1]), self.X(q[0]), self.Y(q[1]), c, w, dash)
    def pt(self, p, label='', dx=10, dy=-12, c='#111', size=16, r=3.5):
        self.dot(self.X(p[0]), self.Y(p[1]), r, c)
        if label:
            self.text(self.X(p[0]) + dx, self.Y(p[1]) + dy, label, size, c)
        return self
    def lab(self, p, s, dx=0, dy=0, size=16, c='#111', anchor='middle', bold=False):
        return self.text(self.X(p[0]) + dx, self.Y(p[1]) + dy, s, size, c, anchor, bold)
