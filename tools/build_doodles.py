#!/usr/bin/env python3
"""Generate the hand-inked icon set in layouts/partials/doodle.html.

Every icon is drawn on a 32x32 grid from simple primitives (circles, strokes, closed shapes),
then given seeded jitter so lines bow, circles overshoot their start and nothing is ruler-perfect.
Same input, same output. Run:  python3 tools/build_doodles.py
"""
import math, random, os, re

def ROUND(v):
    t = ('%.1f' % v).rstrip('0').rstrip('.')
    if t.startswith('0.'): t = t[1:]
    elif t.startswith('-0.'): t = '-' + t[2:]
    return '0' if t in ('', '-0') else t


def J(*vals):
    out = ''
    for v in vals:
        t = ROUND(v)
        out += t if (not out or t.startswith('-') or (t.startswith('.') and '.' in out.split(' ')[-1].split('-')[-1])) else ' ' + t
    return out


def cr_path(pts, closed=False):
    """Catmull-Rom spline through pts -> compact relative cubic bezier path data."""
    if closed:
        P = [pts[-1]] + pts + [pts[0], pts[1]]
    else:
        P = [pts[0]] + pts + [pts[-1]]
    x0, y0 = round(P[1][0], 1), round(P[1][1], 1)
    d = 'M' + J(x0, y0) + 'c'
    cx, cy = x0, y0
    segs = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        e = (round(p2[0], 1), round(p2[1], 1))
        segs.append(J(c1[0] - cx, c1[1] - cy, c2[0] - cx, c2[1] - cy, e[0] - cx, e[1] - cy))
        cx, cy = e
    d += ' '.join(segs).replace(' -', '-')
    return d + ('z' if closed else '')


def q_path(pts, bows):
    """Straight-ish strokes: one relative quadratic per segment with a bowed control point."""
    x0, y0 = round(pts[0][0], 1), round(pts[0][1], 1)
    d = 'M' + J(x0, y0) + 'q'
    cx, cy = x0, y0
    segs = []
    for (a, b), (mx, my) in zip(zip(pts, pts[1:]), bows):
        e = (round(b[0], 1), round(b[1], 1))
        segs.append(J(mx - cx, my - cy, e[0] - cx, e[1] - cy))
        cx, cy = e
    return d + ' '.join(segs).replace(' -', '-')


class Pen:
    def __init__(self, seed, amp=0.45):
        self.r = random.Random(seed)
        self.amp = amp

    def j(self, p, a=None):
        a = self.amp if a is None else a
        return (p[0] + self.r.uniform(-a, a), p[1] + self.r.uniform(-a, a))

    def line(self, *pts, smooth=False):
        """Bowed strokes through pts (each segment gets a gentle bend)."""
        P = [self.j(pts[0], .3)] + [self.j(b, .3) for b in pts[1:]]
        bows = []
        for a, b in zip(P, P[1:]):
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            L = math.hypot(dx, dy) or 1
            bow = self.r.uniform(-.09, .09) * L
            bows.append((mx - dy / L * bow, my + dx / L * bow))
        return q_path(P, bows)

    def curve(self, *pts):
        return cr_path([self.j(p) for p in pts])

    def shape(self, *pts):
        return cr_path([self.j(p) for p in pts], closed=True)

    def poly(self, *pts):
        """Closed polygon with bowed edges, slight gap/overlap at the close like a real pen."""
        pts = list(pts) + [pts[0]]
        d = self.line(*pts)
        return d

    def circle(self, cx, cy, r, over=0.5, n=7):
        a0 = self.r.uniform(0, 2 * math.pi)
        pts = []
        steps = n + 1
        for i in range(steps + 1):
            t = a0 + (2 * math.pi + over) * i / steps
            rr = r * (1 + self.r.uniform(-.06, .06)) * (1 - .05 * i / steps)
            pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t)))
        return cr_path(pts)

    def blob(self, cx, cy, r, n=7, k=.16):
        pts = []
        a0 = self.r.uniform(0, 6.28)
        for i in range(n):
            t = a0 + 2 * math.pi * i / n
            rr = r * (1 + self.r.uniform(-k, k))
            pts.append((cx + rr * math.cos(t), cy + rr * math.sin(t) * .92))
        return cr_path(pts, closed=True)


def icons():
    I = {}

    def mk(name, fn):
        p = Pen('dp-' + name)
        I[name] = fn(p)

    # Each returns (wash_paths, ink_paths, extra) ; wash = colour dab under the ink, ink = strokes
    mk('droplet', lambda p: ([p.blob(16.5, 20.5, 8)], [p.curve((16, 3.5), (12.5, 10.5), (8.5, 18), (9.5, 24.5), (16, 28.5)), p.curve((16, 3.5), (19.5, 10.5), (23.5, 18), (22.5, 24.5), (16, 28.5)), p.curve((11.5, 19.5), (12, 23), (14.5, 25))], ''))
    mk('sun', lambda p: ([p.blob(16, 16, 8.5)], [p.circle(16, 16, 6)] + [p.line((16 + 9.5 * math.cos(a), 16 + 9.5 * math.sin(a)), (16 + (13.5 if i % 2 == 0 else 12) * math.cos(a), 16 + (13.5 if i % 2 == 0 else 12) * math.sin(a))) for i, a in enumerate([k * math.pi / 4 + .2 for k in range(8)])], ''))
    mk('moon', lambda p: ([p.blob(14, 17, 8.5)], [p.shape((19, 4.5), (10.5, 7.5), (6.5, 16), (9.5, 24.5), (17.5, 27.5), (25.5, 23.5), (21, 22.5), (15.5, 19), (14, 12)), p.line((25, 6), (25, 11)), p.line((22.5, 8.5), (27.5, 8.5))], ''))
    mk('flask', lambda p: ([p.shape((9.5, 19.5), (22.5, 19), (25, 25), (23.5, 27.5), (8.5, 27.5), (7, 25))], [p.line((11, 4), (21, 4)), p.line((13.5, 4.5), (13.5, 12), (6.5, 24.5)), p.curve((6.5, 24.5), (7, 27.5), (16, 28), (25, 27.5), (25.5, 24.5)), p.line((25.5, 24.5), (18.5, 12), (18.5, 4.5)), p.curve((9.5, 19.5), (13, 18.5), (16, 20), (19.5, 18.8), (22.5, 19.5)), p.circle(14, 23.5, 1.3, .2, 5), p.circle(18.5, 25, .9, .2, 4)], ''))
    mk('leaf', lambda p: ([p.blob(17, 15, 8)], [p.shape((6, 26.5), (7.5, 15), (15, 7), (26.5, 4.5), (25, 15), (17.5, 23.5)), p.curve((4, 28.5), (11, 20), (19, 12), (23, 8)), p.line((12, 17), (11.5, 11.5)), p.line((16, 13.5), (21.5, 14))], ''))
    mk('shield', lambda p: ([p.blob(16, 15, 8.5)], [p.shape((16, 3.5), (21, 6), (26.5, 7), (25.5, 17), (16, 28.5), (6.5, 17), (5.5, 7), (11, 6)), p.line((11, 15.5), (15, 19.5), (21.5, 11))], ''))
    mk('sparkle', lambda p: ([p.blob(15, 16, 7)], [p.curve((16, 3.5), (17, 12), (27, 15.5)), p.curve((27, 15.5), (17.5, 18), (15.5, 28.5)), p.curve((15.5, 28.5), (14, 18.5), (4.5, 16)), p.curve((4.5, 16), (14.5, 13), (16, 3.5)), p.line((25.5, 3.5), (25.5, 9)), p.line((22.8, 6.3), (28.2, 6.3))], ''))
    def pill(p):
        c1, c2, w = (9, 23), (23, 9), 5
        ang = math.atan2(c2[1] - c1[1], c2[0] - c1[0])
        pts = []
        for k in range(7):
            t = ang + math.pi / 2 + math.pi * k / 6
            pts.append((c1[0] + w * math.cos(t), c1[1] + w * math.sin(t)))
        for k in range(7):
            t = ang - math.pi / 2 + math.pi * k / 6
            pts.append((c2[0] + w * math.cos(t), c2[1] + w * math.sin(t)))
        half = [pts[i] for i in range(0, 7)] + [(19.5, 19.5), (12.5, 12.5)]
        return ([cr_path([p.j(q, .3) for q in half], True)], [cr_path([p.j(q, .35) for q in pts], True), p.line((12.5, 12.5), (19.5, 19.5)), p.curve((20, 8.5), (22.5, 8), (24.5, 10))], '')
    I['pill'] = pill(Pen('dp-pill'))
    mk('magnifier', lambda p: ([p.blob(13, 13, 7)], [p.circle(13, 13, 8.5), p.curve((8.5, 10.5), (10, 8), (13, 7.5))], '<path d="%s" stroke-width="3.6"/>' % p.line((19.5, 19.5), (27, 27))))
    mk('clock', lambda p: ([p.blob(16, 16, 9.5)], [p.circle(16, 16, 11.5), p.line((16, 8.5), (16, 16.5), (21.5, 19.5)), p.line((16, 5.5), (16, 6.8)), p.line((26.5, 16), (25.2, 16)), p.line((5.5, 16), (6.8, 16)), p.line((16, 26.5), (16, 25.2))], ''))
    def molecule(p):
        cx, cy, r = 13, 17.5, 6.5
        hexp = [(cx + r * math.cos(math.pi / 6 + k * math.pi / 3), cy + r * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        return ([p.blob(13, 17.5, 6.5)], [p.poly(*hexp), p.line(hexp[5], (21, 7)), p.circle(23, 5.8, 2.4, .3, 6), p.line(hexp[0], (24.5, 23)), p.circle(26.2, 24, 2, .3, 6), p.line((cx - 2.5, cy - 2.5), (cx - 3.6, cy + 1.5))], '')
    I['molecule'] = molecule(Pen('dp-molecule'))
    mk('warning', lambda p: ([p.blob(16, 19, 7.5)], [p.poly((16, 4), (28.5, 26.5), (3.5, 26.5)), p.line((16, 11.5), (16.3, 19))], '<circle cx="16.2" cy="22.6" r="1.3" fill="currentColor" stroke="none"/>'))
    mk('check', lambda p: ([p.blob(15, 18, 7)], [p.line((5.5, 16.5), (12.5, 24.5)), p.curve((12.5, 24.5), (18, 15), (27.5, 6))], ''))
    mk('cross', lambda p: ([p.blob(16, 16, 7)], [p.curve((7, 7), (16, 16.5), (25, 25.5)), p.curve((25.5, 6.5), (15.5, 16), (7, 25))], ''))
    mk('heart', lambda p: ([p.blob(16, 16, 8.5)], [p.shape((16, 27.5), (6, 18), (4.5, 11), (9.5, 5.5), (16, 10), (22.5, 5.5), (27.5, 11), (26, 18))], ''))
    mk('book', lambda p: ([p.shape((16, 9), (10, 7), (5, 8), (5, 24), (10, 23.5), (16, 25.5))], [p.curve((16, 9), (10, 6.5), (4, 7.5)), p.line((4, 7.5), (4, 24.5)), p.curve((4, 24.5), (10, 23.5), (16, 26)), p.curve((16, 9), (22, 6.5), (28, 7.5)), p.line((28, 7.5), (28, 24.5)), p.curve((28, 24.5), (22, 23.5), (16, 26)), p.line((16, 9), (16, 25.5)), p.line((19, 12), (25, 11.5)), p.line((19, 16), (25, 15.5)), p.line((19, 20), (23.5, 19.5))], ''))
    mk('bricks', lambda p: ([p.shape((5, 7), (27, 7), (27, 25), (5, 25))], [p.poly((4, 6.5), (28, 6.5), (28, 25.5), (4, 25.5)), p.line((4, 12.8), (28, 12.8)), p.line((4, 19.2), (28, 19.2)), p.line((12, 6.5), (12, 12.8)), p.line((20.5, 6.5), (20.5, 12.8)), p.line((8, 12.8), (8, 19.2)), p.line((16.5, 12.8), (16.5, 19.2)), p.line((24, 12.8), (24, 19.2)), p.line((12.5, 19.2), (12.5, 25.5)), p.line((20.5, 19.2), (20.5, 25.5))], ''))
    mk('gem', lambda p: ([p.shape((5, 12), (27, 12), (16, 27))], [p.poly((9, 5), (23, 5), (28, 12), (16, 28), (4, 12)), p.line((4.5, 12), (27.5, 12)), p.line((9, 5), (12, 12), (16, 5), (20, 12), (23, 5)), p.line((12, 12), (16, 27)), p.line((20, 12), (16, 27))], ''))
    mk('microbe', lambda p: ([p.blob(16, 16, 7)], [p.shape((9, 11), (16, 8), (23.5, 10.5), (25, 17), (21, 23.5), (13, 24), (7.5, 19)), p.line((16, 8), (15, 4)), p.line((24.5, 10), (27.5, 7.5)), p.line((25, 18), (28.5, 19.5)), p.line((13, 24), (11.5, 28)), p.line((7.5, 18.5), (4, 19.5)), p.line((9, 11), (6, 8))], '<circle cx="13.5" cy="14.5" r="1.6" fill="currentColor" stroke="none"/><circle cx="19" cy="18.5" r="1.2" fill="currentColor" stroke="none"/>'))
    mk('citrus', lambda p: ([p.blob(16, 16, 9)], [p.circle(16, 16, 11.5), p.circle(16, 16, 8, .3)] + [p.line((16 + 2 * math.cos(a), 16 + 2 * math.sin(a)), (16 + 7 * math.cos(a), 16 + 7.2 * math.sin(a))) for a in [k * math.pi / 3 + .3 for k in range(6)]], ''))
    mk('flame', lambda p: ([p.blob(16, 21, 6.5)], [p.curve((14.5, 3.5), (13.5, 9.5), (9, 15), (8.5, 22.5), (16, 28.5)), p.curve((14.5, 3.5), (20, 9.5), (24, 15.5), (23.5, 23), (16, 28.5)), p.curve((16, 26), (13, 22.5), (15.5, 17.5), (18.5, 22), (16, 26))], ''))
    mk('waves', lambda p: ([p.blob(16, 16, 8)], [p.curve((3.5, 9), (9, 6), (16, 10), (22.5, 7), (28.5, 9.5)), p.curve((3.5, 16), (9, 13), (16, 17), (22.5, 14), (28.5, 16.5)), p.curve((3.5, 23), (9, 20), (16, 24), (22.5, 21), (28.5, 23.5))], ''))
    mk('spots', lambda p: ([p.blob(16, 16, 9)], [p.circle(16, 16, 11.5)], '<circle cx="11.5" cy="12.5" r="2" fill="currentColor" stroke="none"/><circle cx="19.5" cy="11" r="1.4" fill="currentColor" stroke="none"/><circle cx="17.5" cy="20.5" r="2.4" fill="currentColor" stroke="none" opacity=".75"/>'))
    mk('scales', lambda p: ([p.shape((3.5, 18), (12.5, 18), (8, 23)), p.shape((19.5, 18), (28.5, 18), (24, 23))], [p.line((16, 5), (16, 27)), p.line((10, 27.5), (22, 27.5)), p.curve((5, 9), (16, 7.5), (27, 9)), p.line((8, 9), (3.5, 18)), p.line((8, 9), (12.5, 18)), p.curve((3.5, 18), (8, 23), (12.5, 18)), p.line((24, 9), (19.5, 18)), p.line((24, 9), (28.5, 18)), p.curve((19.5, 18), (24, 23), (28.5, 18))], ''))
    mk('glass', lambda p: ([p.shape((9, 15), (23, 14.5), (21.5, 27), (10.5, 27))], [p.line((7.5, 5), (10, 27.5), (22, 27.5), (24.5, 5)), p.curve((9, 15), (13, 13.5), (17, 15.5), (23.5, 14.5)), p.line((19, 3), (16.5, 22))], ''))
    mk('question', lambda p: ([p.blob(16, 16, 9)], [p.circle(16, 16, 11.5), p.curve((11.5, 12.5), (13, 9), (17, 8.5), (20, 11.5), (18, 15), (16, 17), (16, 19.5))], '<circle cx="16.1" cy="23" r="1.4" fill="currentColor" stroke="none"/>'))
    mk('flasks', lambda p: ([p.shape((7, 17), (13, 17), (12.5, 25), (7.5, 25)), p.shape((19, 14), (25, 14), (24.5, 25), (19.5, 25))], [p.line((6.5, 5), (7, 24)), p.curve((7, 24), (10, 27.5), (13, 24)), p.line((13, 24), (13.5, 5)), p.line((5, 5), (15, 5)), p.line((18.5, 5), (19, 24)), p.curve((19, 24), (22, 27.5), (25, 24)), p.line((25, 24), (25.5, 5)), p.line((17, 5), (27, 5)), p.line((7, 17), (13, 17)), p.line((19, 14), (25, 14))], ''))
    mk('layers', lambda p: ([p.shape((4, 11), (16, 5), (28, 11), (16, 17))], [p.poly((4, 11), (16, 5), (28, 11), (16, 17)), p.line((4, 16), (16, 22), (28, 16)), p.line((4, 21), (16, 27), (28, 21))], ''))
    mk('grid', lambda p: ([p.shape((5, 5), (15, 5), (15, 15), (5, 15)), p.shape((17, 17), (27, 17), (27, 27), (17, 27))], [p.poly((4.5, 4.5), (14.5, 4.5), (14.5, 14.5), (4.5, 14.5)), p.poly((17.5, 4.5), (27.5, 4.5), (27.5, 14.5), (17.5, 14.5)), p.poly((4.5, 17.5), (14.5, 17.5), (14.5, 27.5), (4.5, 27.5)), p.poly((17.5, 17.5), (27.5, 17.5), (27.5, 27.5), (17.5, 27.5))], ''))
    mk('coin', lambda p: ([p.blob(16, 16, 9.5)], [p.circle(16, 16, 11.5), p.curve((20, 11), (17, 9.5), (12.5, 11), (13, 14.5), (19, 17), (19.5, 21), (15, 22.5), (11.5, 21)), p.line((16, 6.5), (16, 9)), p.line((16, 23), (16, 25.5))], ''))
    mk('camera', lambda p: ([p.blob(16, 18, 7)], [p.poly((4, 10), (10, 10), (12.5, 6), (19.5, 6), (22, 10), (28, 10), (28, 26), (4, 26)), p.circle(16, 17.5, 5)], ''))
    mk('list', lambda p: ([p.shape((7, 5), (25, 5), (25, 28), (7, 28))], [p.poly((6.5, 5), (25.5, 5), (25.5, 28), (6.5, 28)), p.line((12, 3), (20, 3), (20, 7), (12, 7), (12, 3)), p.line((10.5, 13), (21.5, 13)), p.line((10.5, 18), (21.5, 18)), p.line((10.5, 23), (17, 23))], ''))
    mk('funnel', lambda p: ([p.shape((5, 6), (27, 6), (18, 17), (14, 17))], [p.poly((4, 5.5), (28, 5.5), (18.5, 17), (18.5, 26.5), (13.5, 29), (13.5, 17))], ''))
    return I


def int_path(d):
    """Round a compact path to whole units (the colour dab doesn't need precision)."""
    out = ''
    for cmd, nums in re.findall(r'([MmCcQqLlZz])([^MmCcQqLlZz]*)', d):
        vals = [str(round(float(v))) for v in re.findall(r'-?(?:\d+(?:\.\d+)?|\.\d+)', nums)]
        seg = ''
        for v in vals:
            seg += v if (not seg or v.startswith('-')) else ' ' + v
        out += cmd + seg
    return out


def main():
    I = icons()
    rows = []
    for name in sorted(I):
        wash, ink, extra = I[name]
        w = ''.join(wash)
        w = int_path(w)
        k = '<path d="%s"/>' % ''.join(ink) + extra
        w = '<path class="w" d="%s"/>' % w
        rows.append('  "%s" (slice `%s` `%s`)' % (name, w, k))
    head = '''{{- /* Path data for the hand-inked doodle icons. GENERATED by tools/build_doodles.py: edit there, not here.
  Returns dict name -> (slice wash ink). Used by partials/doodle-sprite.html. */ -}}
{{- return dict
'''
    tail = "\n-}}\n"
    out = head + '\n'.join(rows) + tail
    path = os.path.join(os.path.dirname(__file__), '..', 'layouts', 'partials', 'doodle-paths.html')
    open(path, 'w').write(out)
    print('wrote', path, len(out), 'bytes,', len(I), 'icons')


if __name__ == '__main__':
    main()
