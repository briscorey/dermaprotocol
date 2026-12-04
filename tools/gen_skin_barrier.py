"""Generate the organic SVG + CSS for the skin-barrier explainer.
Writes the <svg> block inside layouts/partials/explainers/skin-barrier.html and the whole of assets/css/ex/skin-barrier.css.
Hooks kept for static/js/ex/skin-barrier.js: data-sb on <svg> (ok|bad|hum|emo|occ|cer) and the .sb-run restart class.

Picture: label column x 0-140, drawing x 150-590.
  air 0-112 · stratum corneum 112-256 (6 rows of corneocytes in lipid mortar with lamellae) · living epidermis 256-~400 · dermis peek.
Two meandering routes (A, B) run through the mortar joints; in the damaged states they are cracks, water climbs out along them
and irritants climb in. Each moisturiser state shows what it does to those cracks."""
import math, random, re, pathlib

R = random.Random(11)
X0, X1 = 150, 590
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def g(v): return str(int(round(v)))   # integer precision for organic outlines (the ink filter adds its own wobble)

def loop(pts):
    n = len(pts)
    d = [f"M{g(pts[0][0])} {g(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{g(c1[0])} {g(c1[1])} {g(c2[0])} {g(c2[1])} {g(p2[0])} {g(p2[1])}")
    return "".join(d).replace(" -", "-") + "Z"

def smooth(points):
    d = []
    for i in range(len(points) - 1):
        p0 = points[i - 1] if i else points[i]
        p1, p2 = points[i], points[i + 1]
        p3 = points[i + 2] if i + 2 < len(points) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)

def blob(cx, cy, rx, ry, n=9, jit=.12, rot=0):
    c, s_ = math.cos(rot), math.sin(rot)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + R.uniform(-jit, jit)
        x, y = rx * k * math.cos(a), ry * k * math.sin(a)
        pts.append((cx + x * c - y * s_, cy + x * s_ + y * c))
    return loop(pts)

def corneocyte(x0, x1, y, h):
    """Flattened dead cell: long, thin, slightly wavy plate with blunt tapered ends."""
    w = x1 - x0
    n = max(2, int(w / 26))
    top = [(x0 + 3 + (w - 6) * i / n, y + R.uniform(-.7, .7)) for i in range(n + 1)]
    bot = [(x1 - 3 - (w - 6) * i / n, y + h + R.uniform(-.7, .7)) for i in range(n + 1)]
    pts = top + [(x1 + .5, y + h / 2 + R.uniform(-1, 1))] + bot + [(x0 - .5, y + h / 2 + R.uniform(-1, 1))]
    return loop(pts)

DROP = "M0 -9C3.4 -4.4 6.4 -.8 6.4 2.8A6.4 6.4 0 0 1 -6.4 2.8C-6.4 -.8 -3.4 -4.4 0 -9Z"
SPIKE = "M0 -7L2 -2.4 6.6 -3.4 3.4 0 6.4 3.6 1.8 2.6 0 7 -1.8 2.6 -6.4 3.6 -3.4 0 -6.6 -3.4 -2 -2.4Z"

# ---------- geometry ----------
SURF, ROW0, PITCH, CH = 112, 116, 24, 15
NROW = 6
def row_top(r): return ROW0 + PITCH * r
def mid_below(r): return row_top(r) + CH + (PITCH - CH) / 2   # middle of the mortar band under row r
SC_BOT = row_top(NROW - 1) + CH + 5                              # 256
JA = [268, 300, 332, 300, 268, 300]     # route A joint x, row 0 (top) .. 5 (bottom)
JB = [488, 520, 488, 456, 488, 520]

def route(J):
    """Waypoints from the living layer (bottom) up through the joints to just above the surface."""
    pts = [(J[NROW - 1], SC_BOT + 8)]
    for r in range(NROW - 1, -1, -1):
        pts.append((J[r], mid_below(r)))
        top = mid_below(r - 1) if r > 0 else SURF - 2
        pts.append((J[r], top))
        if r > 0:
            pts.append((J[r - 1], top))
    return pts
RA, RB = route(JA), route(JB)

rows = []
prev = []
for r in range(NROW):
    need = sorted([JA[r], JB[r]])
    for _ in range(200):
        js = [134 + (r % 2) * 30 + R.uniform(-6, 6)]
        while js[-1] < 600:
            js.append(js[-1] + R.uniform(58, 82))
        js = [j for j in js if all(abs(j - n) > 34 for n in need)] + need
        js.sort()
        ok = all(b - a >= 34 for a, b in zip(js, js[1:])) and all(abs(j - p) > 15 for j in js for p in prev if 150 < j < 590)
        if ok and all(b - a <= 96 for a, b in zip(js, js[1:])):
            break
    rows.append(js)
    prev = js

out = []
A = out.append
A('<svg viewBox="0 0 600 530" role="img" aria-labelledby="skin-barrier-t skin-barrier-d" data-sb="{{ $k }}" class="sb-run">')
A('  <title id="skin-barrier-t">Brick-and-mortar model of the skin barrier</title>')
A('  <desc id="skin-barrier-d">A hand-drawn cross-section of the outer skin. Six rows of flat dead skin cells (the bricks) are stacked in a pale mortar of fats, drawn as thin parallel layers (lipid lamellae) made of ceramides, cholesterol and fatty acids. Below are the living skin cells, full of water droplets; above is the outside air with irritant particles. In a healthy barrier the water stays in and the irritants stay on the surface. In a damaged barrier two cracks open through the mortar: water droplets climb out along them into the air (transepidermal water loss) and irritants climb in, and the living layer turns red. Humectants hold extra water in the outer layer but the cracks still leak; emollient oil fills the cracks; an occlusive film seals the top so water collects under it; ceramides, cholesterol and fatty acids rebuild the layered mortar and close the cracks. Not to scale.</desc>')
A('  <defs><clipPath id="skin-barrier-clip"><rect x="150" y="0" width="440" height="424" rx="6"/></clipPath>'
  '<marker id="skin-barrier-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L9 5L0 9z" class="sb-arrowhead"/></marker>'
  f'<path id="skin-barrier-drop" d="{DROP}"/><path id="skin-barrier-spike" d="{SPIKE}"/>'
  # the three mortar lipids as tiny molecules (head + tails), drawn around 0,0
  '<g id="skin-barrier-cer"><path class="sb-tail" d="M-2 2C-3 6 -1 9 -2.5 13M2 2C3 6 1 9 2.5 13"/><circle class="sb-mc" r="3.6"/></g>'
  '<g id="skin-barrier-chol"><path class="sb-tail" d="M0 9C1 11 -1 13 0 15"/><path class="sb-mh" d="M-3.5 -4.5L0 -6.5 3.5 -4.5 3.5 -.5 0 1.5 -3.5 -.5Z M0 1.5L3.5 3.5 3.5 7.5 0 9.5 -3.5 7.5 -3.5 3.5Z"/></g>'
  '<g id="skin-barrier-fa"><path class="sb-tail" d="M0 2C-1 6 1 9 0 14"/><circle class="sb-mf" r="3.2"/></g>'
  + "".join(f'<g id="skin-barrier-k{row}{v}"><path class="sb-kc" d="{blob(0, 0, rx, ry, 7, .13, R.uniform(-.15, .15))}"/><circle class="sb-nuc" cx="{g(R.uniform(-1.5, 1.5))}" r="{nr}"/></g>'
            for row, (rx, ry, nr) in enumerate([(11, 9, 2.8), (12, 8.5, 2.8), (13, 7, 2.2)]) for v in (0, 1))
  + "".join(f'<g id="skin-barrier-g{v}"><path class="sb-kg" d="{blob(0, 0, 14, 3.8, 8, .1)}"/>' + "".join(f'<circle class="sb-gran" cx="{g(R.uniform(-9, 9))}" cy="{f(R.uniform(-1, 1))}" r="1.1"/>' for _ in range(3)) + '</g>' for v in (0, 1))
  + '</defs>')

# ---------- artwork ----------
A('  <g clip-path="url(#skin-barrier-clip)" aria-hidden="true">')
A(f'   <rect class="sb-air" x="150" y="0" width="440" height="{SURF}"/>')
A('   <g class="wash">')
A(f'    <rect class="sb-derm" x="150" y="380" width="440" height="50"/>')
A('   </g>')
A('   <g class="ink">')
# living epidermis with wavy lower edge (rete ridges), keratinocytes that flatten as they rise
def wave(x): return 392 + 14 * math.sin(math.pi * (x - 150) / 110)
wpts = [(x, wave(x)) for x in range(590, 149, -22)]
A(f'    <path class="sb-epi" d="M150 {SC_BOT} H590 V{f(wave(590))} {smooth(wpts)} Z"/>')
for x in range(158, 592, 15):
    y = wave(x) - 9
    ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
    A(f'    <ellipse class="sb-kb" cx="{x}" cy="{f(y)}" rx="6" ry="8.5" transform="rotate({f(ang)} {x} {f(y)})"/>')
for row, (yy, step) in enumerate([(348, 24), (318, 25), (290, 27)]):
    x = 160 + row * 9 + R.uniform(-3, 3)
    while x < 590:
        if yy + 9 < wave(x) - 17:
            A(f'    <use href="#skin-barrier-k{row}{R.randint(0, 1)}" x="{g(x)}" y="{g(yy + R.uniform(-1.5, 1.5))}"/>')
        x += step
x = 158
while x < 594:  # granular layer: flattened cells with keratohyalin granules, just under the dead layer
    A(f'    <use href="#skin-barrier-g{R.randint(0, 1)}" x="{g(x)}" y="{SC_BOT + 8}"/>')
    x += 30
# stratum corneum: mortar, lamellae, then the bricks
A(f'    <rect class="sb-mortar" x="150" y="{SURF}" width="440" height="{SC_BOT - SURF}"/>')
lam = []
for r in range(-1, NROW):
    yb = (row_top(r) + CH) if r >= 0 else SURF
    yt = row_top(r + 1) if r + 1 < NROW else SC_BOT
    for k in (1, 2) if yt - yb > 6 else (1,):
        yy = yb + (yt - yb) * k / (3 if yt - yb > 6 else 2)
        pts = [(x, yy + .5 * math.sin(x / 9 + r + k)) for x in range(146, 610, 33)]
        lam.append(f"M{f(pts[0][0])} {f(pts[0][1])}" + "".join(f"Q{f(a)} {f(b+.8)} {f(c)} {f(d)}" for (a,b),(c,d) in zip(pts[1::2], pts[2::2])))
A(f'    <path class="sb-lam" d="{" ".join(lam)}"/>')
for r, js in enumerate(rows):
    y = row_top(r)
    for a, b in zip(js, js[1:]):
        x0, x1 = a + 3.6, b - 3.6
        if x1 < 140 or x0 > 600: continue
        A(f'    <path class="sb-brick" d="{corneocyte(x0, x1, y + R.uniform(-.4, .4), CH)}"/>')
A(f'    <path class="sb-surface" d="M146 {SURF} {smooth([(x, SURF + .6 * math.sin(x / 23)) for x in range(146, 600, 25)])}"/>')
A('   </g>')
# water held in the living layer (static, gently drifting)
A('   <g class="sb-water">')
for (x, y) in [(176, 334), (226, 302), (262, 360), (352, 330), (404, 296), (430, 356), (560, 318), (578, 362), (204, 368), (470, 322)]:
    A(f'    <use href="#skin-barrier-drop" x="{x}" y="{y}"/>')
A('   </g>')
# inflammation: a red flush in the living layer (damaged states)
A(f'   <g class="sb-inflame wash"><path d="{blob(300, 320, 90, 52, 10, .15)}"/><path d="{blob(505, 322, 85, 50, 10, .15)}"/></g>')

# cracks along the two routes (damaged states) and their repairs
def poly(pts): return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts)
for nm, rt in (("a", RA), ("b", RB)):
    seg = rt[1:]
    A(f'   <path class="sb-crack" d="{poly(seg)}"/>')
    A(f'   <path class="sb-crackline" d="{poly(seg)}"/>')
    A(f'   <path class="sb-oilfill" d="{poly(seg)}"/>')
    A(f'   <path class="sb-refill" d="{poly(seg)}"/>')
    off = [(x, y - 1.6) for x, y in seg], [(x, y + 1.6) for x, y in seg]
    A(f'   <path class="sb-relam" pathLength="1" d="{poly(off[0])} {poly(off[1])}"/>')
A('  </g>')

# ---------- state-specific actors ----------
# occlusive film on top
film = [(x, SURF - 12 + 2.6 * math.sin(x / 29) + R.uniform(-.8, .8)) for x in range(150, 591, 20)]
A(f'  <g class="sb-film" aria-hidden="true"><path class="sb-film__f" d="M150 {SURF + 1} V{f(film[0][1])} {smooth(film)} V{SURF + 1}Z"/>'
  f'<path class="sb-film__shine" d="M180 {SURF - 9} C200 {SURF - 10} 240 {SURF - 10} 262 {SURF - 9} M330 {SURF - 9} H380 M440 {SURF - 9} C470 {SURF - 10} 500 {SURF - 10} 540 {SURF - 9}"/>'
  + "".join(f'<use class="sb-pool" href="#skin-barrier-drop" x="{x}" y="{SURF - 2}" style="--i:{i}"/>' for i, x in enumerate([JA[0] - 9, JA[0] + 9, JB[0] - 9, JB[0] + 9])) + '</g>')
# humectant: little bead-chains (hyaluronic acid / glycerin) in the dead layer, each holding a cluster of water
A('  <g class="sb-hum" aria-hidden="true">')
for i, (cx, cy) in enumerate([(205, 163), (395, 211), (560, 139)]):
    beads = "".join(f'<circle cx="{f(cx - 14 + 7 * k)}" cy="{f(cy + 2.2 * math.sin(k * 1.4))}" r="2.6"/>' for k in range(5))
    drops = "".join(f'<use href="#skin-barrier-drop" x="{f(cx + dx)}" y="{f(cy + dy)}" style="--i:{j}"/>' for j, (dx, dy) in enumerate([(-15, -9), (0, -11), (15, -8), (-7, 11), (9, 11)]))
    A(f'   <g class="sb-hm">{beads}</g><g class="sb-hw">{drops}</g>')
A('   <path class="hand-line sb-humarrow" d="M240 300 C236 278 232 250 222 186" marker-end="url(#skin-barrier-head)"/>')
A('  </g>')
# emollient: oil blobs sitting in the cracks
A('  <g class="sb-emo" aria-hidden="true">')
for rt in (RA, RB):
    for k in (2, 5, 8, 11, 14):
        x, y = rt[k]
        A(f'   <path style="--i:{k % 5}" d="{blob(x, y, 4.2, 3.6, 7, .15)}"/>')
A('  </g>')
# ceramide repair: the three lipids drop into the cracks
A('  <g class="sb-lip" aria-hidden="true">')
mol = ["cer", "chol", "fa"]
for ri, rt in enumerate((RA, RB)):
    for j, k in enumerate((3, 7, 11, 15)):
        x, y = rt[k]
        A(f'   <g transform="translate({f(x)} {f(y - 8)}) scale(1.45)"><use href="#skin-barrier-{mol[(j + ri) % 3]}" style="--i:{j + ri}"/></g>')
A('  </g>')
# moving water droplets and irritants along the routes
A('  <g class="sb-move" aria-hidden="true">')
for nm, rt in (("a", RA), ("b", RB)):
    x, y = rt[0]
    A(f'   <g transform="translate({f(x)} {f(y)})"><use class="sb-w sb-w{nm}" href="#skin-barrier-drop"/><use class="sb-w sb-w{nm} sb-late" href="#skin-barrier-drop"/></g>')
for nm, rt in (("a", RA), ("b", RB)):
    x, y = rt[-1][0], 70
    A(f'   <g transform="translate({f(x)} {f(y)})"><use class="sb-i sb-i{nm}" href="#skin-barrier-spike"/></g>')
for i, (x, y) in enumerate([(300, 90), (250, 70), (512, 92), (470, 64), (286, 46), (530, 40)]):
    A(f'   <use class="sb-gone" href="#skin-barrier-drop" x="{x}" y="{y}" style="--i:{i}"/>')
# irritants that just sit up in the air
for (x, y) in [(178, 58), (232, 82), (392, 48), (432, 88), (560, 66), (330, 72)]:
    A(f'   <use class="sb-i sb-i0" href="#skin-barrier-spike" x="{x}" y="{y}"/>')
A('  </g>')

# ---------- labels ----------
A('  <g class="sb-lab" aria-hidden="true">')
labs = [("Outside air", None, 58, 56, ["Air"]),
        ("Dead layer", "stratum corneum", 178, 184, ["Dead", "layer"]),
        ("Living skin", "full of water", 322, 326, ["Living", "skin"])]
for main, sub, y, ty, nar in labs:
    A(f'    <g class="lab-wide"><text class="lab" x="8" y="{y}">{main}</text>' + (f'<text class="lab-sub" x="8" y="{y + 19}">{sub}</text>' if sub else '') + '</g>')
    y0 = ty + 8 - (len(nar) - 1) * 13
    A('    <text class="lab lab-narrow" x="6" y="{}">{}</text>'.format(y0, "".join(f'<tspan x="6" dy="{0 if i == 0 else 26}">{l}</tspan>' for i, l in enumerate(nar))))
    A(f'    <path class="leader" d="M{132 if main != "Outside air" else 120} {ty} H156"/>')
# per-state handwritten notes (top right of the air)
notes = {"ok": "water stays in, irritants stay out", "bad": "water out, irritants in",
         "hum": "holds water in… but the cracks still leak", "emo": "oil fills the cracks: less leaks",
         "occ": "film on top: water collects under it", "cer": "new mortar: cracks closed"}
for k, t in notes.items():
    A(f'    <text class="hand halo sb-note sb-n-{k}" x="582" y="24" text-anchor="end">{t}</text>')
A('    <text class="hand halo sb-tewl" x="300" y="56" text-anchor="middle">water escapes</text>')
A('    <text class="hand halo sb-humnote" x="246" y="240">pulled up</text>')
A('    <text class="hand halo sb-sting" x="400" y="404" text-anchor="middle">irritated: dry, tight, stinging</text>')
A('    <text class="hand sb-nts" x="160" y="418">not to scale</text>')
A('  </g>')

# ---------- key: what the mortar is made of ----------
A('  <g class="sb-key" aria-hidden="true">')
A('    <text class="lab" x="8" y="455">The mortar is three kinds of fat:</text>')
kx = [(18, "cer", "ceramides"), (210, "chol", "cholesterol"), (410, "fa", "fatty acids")]
for x, m, t in kx:
    A(f'    <use href="#skin-barrier-{m}" transform="translate({x} 476) scale(1.5)"/><text class="sb-kt" x="{x + 16}" y="491">{t}</text>')
A(f'    <use class="sb-kw" href="#skin-barrier-drop" transform="translate(18 516) scale(1.3)"/><text class="sb-kt" x="34" y="522">water</text>')
A(f'    <use class="sb-ki" href="#skin-barrier-spike" transform="translate(222 516) scale(1.2)"/><text class="sb-kt" x="238" y="522">irritant</text>')
A(f'    <path class="sb-brick" d="M412 510 C440 508 470 508 492 510 C496 512 496 518 492 520 C470 522 440 522 412 520 C408 518 408 512 412 510Z"/><text class="sb-kt" x="502" y="522">dead cell</text>')
A('  </g>')
A('</svg>')
svg = "\n".join(out)

# ---------- CSS ----------
def kf(name, pts, end_extra=None, hold=None, fade=False, t_end=80):
    """Keyframes moving along pts (relative to pts[0]); proportional to path length."""
    x0, y0 = pts[0]
    L = [0]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        L.append(L[-1] + math.hypot(c - a, d - b))
    tot = L[-1]
    fr = ["0%{transform:translate(0,0);opacity:0}", "4%{opacity:1}"]
    for (x, y), l in zip(pts[1:], L[1:]):
        pc = 4 + (t_end - 4) * l / tot
        fr.append(f"{f(pc)}%{{transform:translate({f(x - x0)}px,{f(y - y0)}px)}}")
    xe, ye = pts[-1]
    if fade:
        fr.append(f"{t_end + 12}%,100%{{transform:translate({f(xe - x0)}px,{f(ye - y0 - 26)}px);opacity:0}}")
    else:
        fr.append(f"{t_end}%,100%{{transform:translate({f(xe - x0)}px,{f(ye - y0)}px);opacity:1}}")
    return f"@keyframes {name}{{{''.join(fr)}}}"

def rel(pts, i): return f"translate({f(pts[i][0] - pts[0][0])}px,{f(pts[i][1] - pts[0][1])}px)"

S = '.ex--skin-barrier'
css = [f"/* Organic brick-and-mortar barrier (generated by tools/gen_skin_barrier.py; edit the generator, not this file). */",
f"{S} .sb-ctl{{align-self:center;font-weight:700;font-size:.9rem;color:var(--text-secondary);margin-right:2px}}",
f"{S} .sb-air{{fill:var(--tx-air)}}",
f"{S} .sb-derm{{fill:var(--tx-dermis)}}",
f"{S} .sb-epi{{fill:var(--tx-epi);stroke:var(--tx-outline);stroke-width:1.6}}",
f"{S} .sb-kb{{fill:var(--tx-cell);stroke:var(--tx-outline);stroke-width:.8}}",
f".sb-kc{{fill:var(--tx-cell);stroke:var(--tx-outline);stroke-width:.8;fill-opacity:.8}}",
f".sb-kg{{fill:var(--tx-corneum);stroke:var(--tx-outline);stroke-width:.8}}",
f".sb-nuc,.sb-gran{{fill:var(--tx-nucleus)}}",
f"{S} .sb-mortar{{fill:var(--tx-lipid)}}",
f"{S} .sb-lam{{fill:none;stroke:var(--tx-fat-line);stroke-width:1}}",
f"{S} .sb-brick{{fill:var(--tx-corneum);stroke:var(--tx-outline);stroke-width:1.1}}",
f"{S} .sb-surface{{fill:none;stroke:var(--tx-outline);stroke-width:2}}",
f"{S} .sb-arrowhead{{fill:var(--hand-ink)}}",
f"{S} .sb-water use,{S} .sb-w,{S} .sb-hw use,{S} .sb-kw{{fill:var(--tx-water);stroke:var(--tx-outline);stroke-width:.8}}",
f"{S} .sb-water use{{animation:dp-drift 5s ease-in-out infinite}}{S} .sb-water use:nth-child(2n){{animation-delay:-2s}}{S} .sb-water use:nth-child(3n){{animation-delay:-3.5s}}",
f"{S} .sb-i,{S} .sb-ki{{fill:var(--tx-inflame);stroke:var(--tx-outline);stroke-width:.8}}",
f"{S} .sb-i0{{animation:dp-drift 4s ease-in-out infinite}}{S} .sb-i0:nth-child(2n){{animation-delay:-1.5s}}",
f".sb-tail{{fill:none;stroke:var(--tx-outline);stroke-width:1.1;stroke-linecap:round}}",
f".sb-mc{{fill:var(--f-barrier);stroke:var(--tx-outline);stroke-width:.8}}",
f".sb-mh{{fill:var(--tx-fat-line);stroke:var(--tx-outline);stroke-width:.8;stroke-linejoin:round}}",
f".sb-mf{{fill:var(--tx-elastin);stroke:var(--tx-outline);stroke-width:.8}}",
f"{S} .sb-kt{{font-size:20px;font-weight:700}}",
f"{S} .sb-inflame path{{fill:var(--tx-inflame);opacity:0;transition:opacity .6s}}",
# cracks
f"{S} .sb-crack,{S} .sb-crackline,{S} .sb-oilfill,{S} .sb-refill,{S} .sb-relam{{fill:none;stroke-linecap:round;stroke-linejoin:round}}",
f"{S} .sb-crack{{stroke:var(--paper);stroke-width:7}}",
f"{S} .sb-crackline{{stroke:var(--tx-inflame);stroke-width:1.4;stroke-dasharray:4 4}}",
f"{S} .sb-oilfill{{stroke:var(--tx-sebum);stroke-width:7;opacity:0}}",
f"{S} .sb-refill{{stroke:var(--tx-lipid);stroke-width:7.5;opacity:0}}",
f"{S} .sb-relam{{stroke:var(--tx-fat-line);stroke-width:.9;stroke-dasharray:1;stroke-dashoffset:1}}",
f"{S} .sb-film,{S} .sb-hum,{S} .sb-emo,{S} .sb-lip,{S} .sb-note,{S} .sb-tewl,{S} .sb-sting{{display:none}}",
f"{S} .sb-film__f{{fill:var(--tx-sebum);fill-opacity:.55;stroke:var(--tx-outline);stroke-width:1.4}}",
f"{S} .sb-gone,{S} .sb-pool{{fill:var(--tx-water);stroke:var(--tx-outline);stroke-width:.8;display:none}}",
f"{S} [data-sb=\"bad\"] .sb-gone,{S} [data-sb=\"hum\"] .sb-gone{{display:inline;opacity:.75}}",
f"{S} [data-sb=\"occ\"] .sb-pool{{display:inline}}",
f"@keyframes sb-rise{{0%{{transform:translate(0,30px);opacity:0}}30%{{opacity:.9}}100%{{transform:translate(4px,-40px);opacity:0}}}}",
f"{S} .sb-run .sb-gone{{animation:sb-rise 4s ease-out infinite;animation-delay:calc(var(--i) * -.7s)}}",
f"{S} .sb-pool{{transform-box:fill-box;transform-origin:center bottom}}",
f"{S} .sb-run .sb-pool{{animation:sb-pop .5s ease-out both;animation-delay:calc(3.6s + var(--i) * .3s)}}",
f"{S} .sb-film__shine{{fill:none;stroke:var(--text-inverse);stroke-width:2.2;stroke-linecap:round;opacity:.85}}",
f"{S} .sb-hm circle{{fill:var(--f-supplement);stroke:var(--tx-outline);stroke-width:.7}}",
f"{S} .sb-emo path{{fill:var(--tx-sebum);stroke:var(--tx-outline);stroke-width:.8}}",
f"{S} svg text.sb-nts{{font-size:19px;opacity:.8}}",
f"{S} .sb-humnote{{display:none}}",
# visibility per state
f"{S} [data-sb=\"ok\"] .sb-crack,{S} [data-sb=\"ok\"] .sb-crackline,{S} [data-sb=\"ok\"] .sb-relam{{display:none}}",
f"{S} [data-sb=\"cer\"] .sb-crackline,{S} [data-sb=\"emo\"] .sb-crackline{{display:none}}",
f"{S} [data-sb=\"emo\"] .sb-oilfill{{opacity:.95}}",
f"{S} [data-sb=\"cer\"] .sb-refill{{opacity:1}}{S} [data-sb=\"cer\"] .sb-relam{{stroke-dashoffset:0}}",
f"{S} [data-sb=\"bad\"] .sb-inflame path,{S} [data-sb=\"hum\"] .sb-inflame path{{opacity:.2}}",
f"{S} [data-sb=\"occ\"] .sb-film,{S} [data-sb=\"hum\"] .sb-hum,{S} [data-sb=\"emo\"] .sb-emo,{S} [data-sb=\"cer\"] .sb-lip{{display:inline}}",
f"{S} [data-sb=\"bad\"] .sb-tewl,{S} [data-sb=\"hum\"] .sb-tewl,{S} [data-sb=\"bad\"] .sb-sting{{display:inline}}",
f"{S} [data-sb=\"hum\"] .sb-humnote{{display:inline}}",
] + [f"{S} [data-sb=\"{k}\"] .sb-n-{k}{{display:inline}}" for k in notes]

# water droplets: static end states (also the reduced-motion frame), then the animations
ea = len(RA) - 1
up_a, up_b = RA + [(RA[-1][0], 34)], RB + [(RB[-1][0], 34)]
# how far water gets: held states stop it in the first mortar band; occlusive lets it reach the film; emollient stops A half way
stop_ok = 2           # waypoint index: first horizontal band
stop_emo = 6
css += [
f"{S} .sb-w{{opacity:0}}",
f"{S} [data-sb=\"bad\"] .sb-wa,{S} [data-sb=\"hum\"] .sb-wa{{opacity:1;transform:translate({f(RA[-1][0] - RA[0][0])}px,-{f(RA[0][1] - 80)}px)}}",
f"{S} [data-sb=\"bad\"] .sb-wb,{S} [data-sb=\"hum\"] .sb-wb{{opacity:1;transform:translate({f(RB[-1][0] - RB[0][0])}px,-{f(RB[0][1] - 80)}px)}}",
f"{S} [data-sb=\"occ\"] .sb-wa{{opacity:1;transform:{rel(RA, ea)}}}{S} [data-sb=\"occ\"] .sb-wb{{opacity:1;transform:{rel(RB, len(RB)-1)}}}",
f"{S} [data-sb=\"ok\"] .sb-w,{S} [data-sb=\"cer\"] .sb-w{{opacity:1;transform:{rel(RA, 1)}}}",
f"{S} [data-sb=\"ok\"] .sb-wb,{S} [data-sb=\"cer\"] .sb-wb{{transform:{rel(RB, 1)}}}",
f"{S} [data-sb=\"emo\"] .sb-wa{{opacity:1;transform:{rel(RA, stop_emo)}}}",
f"{S} [data-sb=\"emo\"] .sb-wb{{opacity:1;transform:translate({f(RB[-1][0] - RB[0][0])}px,-{f(RB[0][1] - 80)}px)}}",
f"{S} .sb-late{{animation-delay:3s!important}}",
kf("sb-esc-a", up_a, fade=True, t_end=78), kf("sb-esc-b", up_b, fade=True, t_end=78),
kf("sb-occ-a", RA, t_end=84), kf("sb-occ-b", RB, t_end=84),
kf("sb-emo-a", RA[:stop_emo + 1], t_end=70),
kf("sb-hold-a", RA[:stop_ok + 1], t_end=40), kf("sb-hold-b", RB[:stop_ok + 1], t_end=40),
f"{S} .sb-run[data-sb=\"bad\"] .sb-wa,{S} .sb-run[data-sb=\"hum\"] .sb-wa{{animation:sb-esc-a 6s linear infinite}}",
f"{S} .sb-run[data-sb=\"bad\"] .sb-wb,{S} .sb-run[data-sb=\"hum\"] .sb-wb{{animation:sb-esc-b 6s linear .8s infinite}}",
f"{S} .sb-run[data-sb=\"emo\"] .sb-wb{{animation:sb-esc-b 12s linear infinite}}",
f"{S} .sb-run[data-sb=\"emo\"] .sb-wa{{animation:sb-emo-a 4s linear both}}",
f"{S} .sb-run[data-sb=\"occ\"] .sb-wa{{animation:sb-occ-a 5s linear both}}{S} .sb-run[data-sb=\"occ\"] .sb-wb{{animation:sb-occ-b 5s linear .6s both}}",
f"{S} .sb-run[data-sb=\"ok\"] .sb-wa,{S} .sb-run[data-sb=\"cer\"] .sb-wa{{animation:sb-hold-a 3s ease-out both}}",
f"{S} .sb-run[data-sb=\"ok\"] .sb-wb,{S} .sb-run[data-sb=\"cer\"] .sb-wb{{animation:sb-hold-b 3s ease-out .5s both}}",
f"{S} .sb-run[data-sb=\"occ\"] .sb-late,{S} .sb-run[data-sb=\"emo\"] .sb-wa.sb-late,{S} .sb-run[data-sb=\"ok\"] .sb-late,{S} .sb-run[data-sb=\"cer\"] .sb-late{{display:none}}",
f"{S} .sb-run[data-sb=\"emo\"] .sb-wb.sb-late{{animation-delay:6s!important}}",
]
# irritants: descend the routes in bad/hum; bounce off elsewhere
down_a = [(RA[-1][0], 70)] + list(reversed(RA))[0:] + [(RA[0][0], 300)]
down_b = [(RB[-1][0], 70)] + list(reversed(RB))[0:] + [(RB[0][0], 300)]
css += [
f"{S} .sb-i{{transform-box:fill-box}}",
f"{S} [data-sb=\"bad\"] .sb-ia,{S} [data-sb=\"hum\"] .sb-ia{{transform:translate({f(RA[0][0] - RA[-1][0])}px,230px)}}",
f"{S} [data-sb=\"bad\"] .sb-ib,{S} [data-sb=\"hum\"] .sb-ib{{transform:translate({f(RB[0][0] - RB[-1][0])}px,230px)}}",
f"{S} [data-sb=\"occ\"] .sb-ia,{S} [data-sb=\"occ\"] .sb-ib{{transform:translate(0,20px)}}",
f"{S} [data-sb=\"ok\"] .sb-ia,{S} [data-sb=\"ok\"] .sb-ib,{S} [data-sb=\"cer\"] .sb-ia,{S} [data-sb=\"cer\"] .sb-ib,{S} [data-sb=\"emo\"] .sb-ia,{S} [data-sb=\"emo\"] .sb-ib{{transform:translate(0,33px)}}",
kf("sb-in-a", down_a, t_end=85), kf("sb-in-b", down_b, t_end=85),
f"@keyframes sb-bounce{{0%{{transform:translate(0,0)}}45%{{transform:translate(0,var(--to))}}60%{{transform:translate(0,calc(var(--to) - 9px))}}75%,100%{{transform:translate(0,var(--to))}}}}",
f"{S} .sb-run[data-sb=\"bad\"] .sb-ia,{S} .sb-run[data-sb=\"hum\"] .sb-ia{{animation:sb-in-a 7s linear 1s infinite both}}",
f"{S} .sb-run[data-sb=\"bad\"] .sb-ib,{S} .sb-run[data-sb=\"hum\"] .sb-ib{{animation:sb-in-b 7s linear 2.5s infinite both}}",
f"{S} .sb-ia,{S} .sb-ib{{--to:33px}}{S} [data-sb=\"occ\"] .sb-ia,{S} [data-sb=\"occ\"] .sb-ib{{--to:20px}}",
f"{S} .sb-run[data-sb=\"ok\"] .sb-ia,{S} .sb-run[data-sb=\"ok\"] .sb-ib,{S} .sb-run[data-sb=\"cer\"] .sb-ia,{S} .sb-run[data-sb=\"cer\"] .sb-ib,{S} .sb-run[data-sb=\"emo\"] .sb-ia,{S} .sb-run[data-sb=\"emo\"] .sb-ib,{S} .sb-run[data-sb=\"occ\"] .sb-ia,{S} .sb-run[data-sb=\"occ\"] .sb-ib{{animation:sb-bounce 1.6s ease-in both}}",
f"{S} .sb-run .sb-ib{{animation-delay:.4s}}",
# state actors
f"@keyframes sb-pop{{from{{transform:scale(0);opacity:0}}}}",
f"@keyframes sb-fall{{from{{transform:translate(0,-75px) rotate(-40deg);opacity:0}}20%{{opacity:1}}}}",
f"@keyframes sb-fadein{{from{{opacity:0}}}}",
f"@keyframes sb-grow{{from{{transform:scaleX(0)}}}}",
f"@keyframes sb-relam{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}",
f"{S} .sb-hw use,{S} .sb-emo path{{transform-box:fill-box;transform-origin:center}}",
f"{S} .sb-run .sb-hw use{{animation:sb-pop .5s ease-out both;animation-delay:calc(.6s + var(--i) * .25s)}}",
f"{S} .sb-run .sb-hm{{animation:sb-fadein .6s ease-out both}}",
f"{S} .sb-run .sb-humarrow{{animation:sb-fadein .8s ease-out .3s both}}",
f"{S} .sb-run .sb-emo path{{animation:sb-pop .6s ease-out both;animation-delay:calc(var(--i) * .18s)}}",
f"{S} .sb-run[data-sb=\"emo\"] .sb-oilfill{{animation:sb-fadein 1.2s ease-out both}}",
f"{S} .sb-film{{transform-box:fill-box;transform-origin:left center}}",
f"{S} .sb-run .sb-film{{animation:sb-grow 1.1s cubic-bezier(.5,.1,.3,1) both}}",
f"{S} .sb-run .sb-lip use{{animation:sb-fall 1.3s ease-out both;animation-delay:calc(var(--i) * .25s)}}",
f"{S} .sb-run[data-sb=\"cer\"] .sb-refill{{animation:sb-fadein .9s ease-out 1.1s both}}",
f"{S} .sb-run[data-sb=\"cer\"] .sb-relam{{animation:sb-relam 1.2s ease-out 1.6s both}}",
f"{S} .sb-run[data-sb=\"bad\"] .sb-crack,{S} .sb-run[data-sb=\"bad\"] .sb-crackline{{animation:sb-fadein .8s ease-out both}}",
# phones
f"{S} .lab-narrow{{display:none;font-size:28px}}",
f"{S} svg text.sb-note{{font-size:24px}}",
f"@media(max-width:560px){{{S} .lab-wide{{display:none}}{S} .lab-narrow{{display:inline}}{S} .sb-lab .leader{{display:none}}{S} svg text.sb-note{{font-size:27px}}{S} .sb-kt{{font-size:23px}}{S} .sb-key>.lab{{font-size:23px}}{S} svg text.sb-tewl,{S} svg text.sb-humnote{{font-size:26px}}{S} svg text.sb-sting{{font-size:24px}}}}",
]
css_s = "\n".join(c for c in css if not c.endswith("{}"))

root = pathlib.Path(__file__).resolve().parent.parent
p = root / 'layouts/partials/explainers/skin-barrier.html'
s = p.read_text()
assert re.search(r'<svg viewBox="0 0 600 \d+"', s)
s = re.sub(r'<svg viewBox="0 0 600 \d+".*?</svg>', lambda m: svg, s, count=1, flags=re.S)
p.write_text(s)
(root / 'assets/css/ex/skin-barrier.css').write_text(css_s + "\n")
print(len(svg), "bytes of SVG,", len(css_s), "bytes of CSS")
