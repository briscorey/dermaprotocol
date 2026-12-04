"""Generate the organic epidermis SVG for layouts/partials/explainers/melanin-pathway.html.
Run: python3 tools/gen_melanin_pathway.py   (rewrites the <svg viewBox="0 0 600 520" ...> block in place)

Drawing area x 0-428: UV and other triggers above the skin; stratum corneum with pigmented flakes shedding; living epidermis whose
keratinocytes carry melanin caps over their nuclei; one dendritic melanocyte in the basal layer handing melanosomes up its
branches; dermis; and a magnified inset of the chemistry inside the melanocyte (tyrosine -> tyrosinase -> melanin in melanosomes).
x 436-594 is the step column. Hooks for static/js/ex/melanin-pathway.js: .mp-zone[data-s], .mp-step[data-s], .mp-block[data-b].
On phones the JS switches the viewBox to 0 0 430 610 and adds .mp-narrow, which moves the step boxes into a grid under the inset."""
import math, random, re, pathlib

R = random.Random(11)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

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
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d) + "Z"

def qblob(cx, cy, rx, ry, n=7, jit=.12, rot=0):
    """Compact organic outline for small cells: quadratic curves through edge midpoints, whole-unit coordinates."""
    c, s_ = math.cos(rot), math.sin(rot)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + R.uniform(-jit, jit)
        x, y = rx * k * math.cos(a), ry * k * math.sin(a)
        pts.append((cx + x * c - y * s_, cy + x * s_ + y * c))
    g = lambda v: str(round(v))
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    m0 = mid(pts[-1], pts[0])
    d = f"M{g(m0[0])} {g(m0[1])}"
    for i in range(n):
        m = mid(pts[i], pts[(i + 1) % n])
        d += f"Q{g(pts[i][0])} {g(pts[i][1])} {g(m[0])} {g(m[1])}"
    return d + "Z"

def ring(cx, cy, rx, ry, start=-2.2, sweep=6.9, n=10):
    """A loose hand-drawn circling stroke that overlaps itself a little (like a teacher circling something)."""
    pts = []
    for i in range(n + 1):
        a = start + sweep * i / n
        k = 1 + .05 * math.sin(i * 1.7) + (i / n) * .06
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return f"M{f(pts[0][0])} {f(pts[0][1])} " + smooth(pts)

def wobrect(x, y, w, h, r=10, j=1.6):
    """Hand-ruled card outline: a rounded rectangle whose sides bow very slightly."""
    jj = lambda: R.uniform(-j, j)
    return (f"M{f(x+r)} {f(y+jj())} Q{f(x+w/2)} {f(y+jj()*1.5)} {f(x+w-r)} {f(y+jj())} Q{f(x+w)} {f(y)} {f(x+w+jj())} {f(y+r)} "
            f"Q{f(x+w+jj()*1.5)} {f(y+h/2)} {f(x+w+jj())} {f(y+h-r)} Q{f(x+w)} {f(y+h)} {f(x+w-r)} {f(y+h+jj())} "
            f"Q{f(x+w/2)} {f(y+h+jj()*1.5)} {f(x+r)} {f(y+h+jj())} Q{f(x)} {f(y+h)} {f(x+jj())} {f(y+h-r)} "
            f"Q{f(x+jj()*1.5)} {f(y+h/2)} {f(x+jj())} {f(y+r)} Q{f(x)} {f(y)} {f(x+r)} {f(y)}Z")

R = random.Random(23)
W = 428
SURF = 112
def surf(x): return SURF + 1.2 * math.sin(x / 21)
def wave(x): return 326 + 9 * math.sin(x / 34 + .9)
MX = 214                       # melanocyte
MY = wave(MX) - 13
PATCH = (96, 336)              # the dark spot spans these x

out = []
A = out.append
A('<svg viewBox="0 0 600 520" role="img" aria-labelledby="melanin-pathway-t melanin-pathway-d" data-mp-svg>')
A('  <title id="melanin-pathway-t">How a dark spot forms</title>')
A('  <desc id="melanin-pathway-d">A hand-drawn cross-section of the epidermis. Above it, the sun sends UV rays onto the skin, and a dashed signal runs down to a melanocyte, '
  'a pigment cell sitting in the bottom (basal) layer among the skin cells. Step 1: a trigger such as UV light, inflammation or hormones switches the melanocyte on. '
  'Step 2, shown in a magnified bubble: inside the melanocyte the copper-containing enzyme tyrosinase turns tyrosine into melanin, which fills small packets called melanosomes that darken as they fill. '
  'Step 3: the melanocyte\'s long branches (dendrites) reach up between the skin cells (keratinocytes) and hand melanosomes over; in each skin cell the melanin settles as a dark cap over the nucleus, like a parasol. '
  'Step 4: the skin cells rise towards the surface, flatten, and shed as pigmented dead flakes; above the melanocyte this column of pigmented cells shows as a dark patch. '
  'Choosing a brightener marks the step it blocks: sunscreen as a film on the surface, tranexamic acid as a cross on the signal, tyrosinase blockers as a cross in the bubble, niacinamide as crosses at the branch tips, and retinoids and AHAs as arrows speeding up shedding. Not to scale.</desc>')
A('  <defs><clipPath id="melanin-pathway-clip"><path d="M0 0H428V416H0Z"/></clipPath>'
  '<marker id="melanin-pathway-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" class="mp-ah"/></marker>'
  '<marker id="melanin-pathway-uvh" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="mp-uvh"/></marker></defs>')

A('  <g class="mp-art" clip-path="url(#melanin-pathway-clip)" aria-hidden="true">')
A(f'    <rect class="mp-air" x="0" y="0" width="{W}" height="{SURF+2}"/>')
A('    <g class="wash">')
A(f'      <rect class="mp-derm" x="0" y="300" width="{W}" height="120"/>')
A('    </g>')
A('    <g class="ink">')
for i, y in enumerate([356, 378, 400]):
    pts = [(x, y + 5 * math.sin(x / 26 + i * 2.1) + R.uniform(-1, 1)) for x in range(-10, W + 31, 28)]
    A(f'      <path class="mp-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
A('      <path class="mp-cap" d="M300 420 C296 380 300 352 312 348 C324 352 328 380 324 420"/>')
A('      <path class="mp-cap" d="M60 420 C56 386 60 360 70 356 C80 360 84 386 80 420"/>')
for (cx, cy, rot) in [(160, 372, .12), (380, 362, -.15), (250, 396, .08)]:
    A(f'      <g class="mp-fb"><path d="{blob(cx, cy, 15, 4.4, 9, .1, rot)}"/></g>')
# living epidermis sheet
wpts = [(x, wave(x)) for x in range(W + 10, -11, -16)]
A(f'      <path class="mp-epi" d="M-10 {f(surf(-10))} ' + smooth([(x, surf(x)) for x in range(-10, W + 11, 16)]) + f' L{W+10} {f(wave(W+10))} ' + smooth(wpts) + 'Z"/>')

# keratinocytes: basal (columnar) along the wave, spinous polygons, flattening granular cells near the top
cells, nucs, caps = [], [], []
def cell(x, y, rx, ry, rot=0, cap=0):
    cells.append(qblob(x, y, rx, ry, 6, .14, rot))
    ny = y + ry * .15
    r = round(min(rx, ry) * .36, 1)
    nucs.append(f"M{f(x-r)} {f(ny)}a{r} {r} 0 1 0 {f(2*r)} 0a{r} {r} 0 1 0-{f(2*r)} 0")
    if cap:   # melanin cap: an arc of granules (a dotted stroke) over the nucleus on its sun-facing side
        w = r + 2.2 + cap
        caps.append(f"M{f(x-w)} {f(ny-1)}Q{f(x)} {f(ny-2*w-1)} {f(x+w)} {f(ny-1)}")
def inpatch(x, pad=0): return PATCH[0] - pad < x < PATCH[1] + pad
for x in range(4, W, 14):
    if abs(x - MX) < 15: continue
    y = wave(x) - 8
    cell(x, y, 5.5, 8, math.atan2(wave(x + 1) - wave(x - 1), 2), cap=1 if inpatch(x) else 0)
rows = [(294, 13, 10.5, 27), (268, 13.5, 10, 28), (243, 14, 9.5, 29), (219, 14.5, 9, 30), (196, 15, 8, 31), (175, 15.5, 7, 32), (156, 16, 5.5, 33)]
for ri, (yy, rx, ry, step) in enumerate(rows):
    x = 8 + (ri % 2) * step / 2 + R.uniform(-2, 2)
    while x < W + 6:
        if yy + ry < wave(x) - 14:
            capk = (1.1 - ri * .1) if inpatch(x) else 0
            k = R.uniform(.9, 1.1)
            cell(x, yy + R.uniform(-1.5, 1.5), rx * k, ry * R.uniform(.92, 1.08), R.uniform(-.2, .2), cap=capk)
        x += step * k + R.uniform(-2, 2)
A(f'      <path class="mp-kc" d="{"".join(cells)}"/>')
A('    </g><g class="wash">')
A(f'      <path class="mp-patch" d="M{PATCH[0]+20} {SURF+30} C{PATCH[0]-6} 200 {PATCH[0]-14} 280 {PATCH[0]-4} {f(wave(PATCH[0])-4)} L{PATCH[1]+4} {f(wave(PATCH[1])-4)} C{PATCH[1]+14} 280 {PATCH[1]+6} 200 {PATCH[1]-20} {SURF+30}Z"/>')
A('    </g><g class="ink">')
A(f'      <path class="mp-kn" d="{"".join(nucs)}"/>')
A(f'      <path class="mp-capd" d="{"".join(caps)}"/>')
# stratum corneum: lipid mortar + flat dead cells; over the patch they carry melanin dust
A(f'      <rect class="mp-lipid" x="0" y="{SURF}" width="{W}" height="30"/>')
bricks, pbricks = [], []
for r_i, y in enumerate([114, 122, 130, 138]):
    x = -20 + (r_i % 2) * 18 + R.uniform(-3, 3)
    while x < W:
        w = R.uniform(32, 40)
        d = f"M{f(x+3)} {f(y)}h{f(w-6)}q3 0 3 3.2q0 3.2-3 3.2h-{f(w-6)}q-3 0-3-3.2q0-3.2 3-3.2z"
        (pbricks if inpatch(x + w / 2) else bricks).append(d)
        x += w + R.uniform(2, 4)
A(f'      <path class="mp-brick" d="{"".join(bricks)}"/>')
A(f'      <path class="mp-brick mp-brick--pig" d="{"".join(pbricks)}"/>')
A(f'      <path class="mp-surface" d="M0 {f(surf(0))} ' + smooth([(x, surf(x)) for x in range(0, W + 1, 16)] + [(W, surf(W))]) + '"/>')
A('    </g>')
A('  </g>')

# highlight zones (JS toggles .is-on), drawn over the art as a highlighter wash
A('  <g class="mp-zones" aria-hidden="true">')
A('    <rect class="mp-zone" data-s="1" x="4" y="6" width="420" height="98" rx="10"/>')
A(f'    <path class="mp-zone" data-s="2" d="{blob(MX, MY, 30, 20, 9, .08)}"/>')
A('    <rect class="mp-zone" data-s="2" x="8" y="424" width="416" height="90" rx="14"/>')
A(f'    <path class="mp-zone" data-s="3" d="{blob(MX, 262, 112, 46, 10, .06)}"/>')
A(f'    <rect class="mp-zone" data-s="4" x="{PATCH[0]}" y="{SURF-4}" width="{PATCH[1]-PATCH[0]}" height="78" rx="10"/>')
A('  </g>')

# step 1: sun, UV rays onto the skin, signal down to the melanocyte
A('  <g class="mp-sun" aria-hidden="true">')
A(f'    <path class="mp-sunc" d="{blob(46, 48, 19, 19, 9, .05)}"/>')
A('    <g class="mp-rays"><path d="M46 18v-9M46 78v9M16 48h-9M76 48h9M25 27l-6-6M67 69l6 6M67 27l6-6M25 69l-6 6"/></g>')
A('  </g>')
A('  <g class="mp-uv" aria-hidden="true">')
for k, (x0, y0, x1) in enumerate([(70, 78, 150), (82, 66, 206), (96, 56, 262)]):
    pts = []
    n = 9
    for i in range(n + 1):
        t = i / n
        x, y = x0 + (x1 - x0) * t, y0 + (SURF - 4 - y0) * t
        nx, ny = -(SURF - 4 - y0), (x1 - x0)
        L = math.hypot(nx, ny)
        w = 4.5 * math.sin(i * math.pi / 1.5)
        pts.append((x + nx / L * w, y + ny / L * w))
    A(f'    <path class="mp-ray" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}" marker-end="url(#melanin-pathway-uvh)"/>')
A('  </g>')
A('  <text x="128" y="40" class="mp-lab">UV, inflammation,</text>')
A('  <text x="128" y="66" class="mp-lab">hormones</text>')
A(f'  <path class="mp-signal" d="M236 {SURF+4} C232 170 246 230 230 {f(MY-14)}" marker-end="url(#melanin-pathway-head)"/>')

# the melanocyte: dendrites first, then the cell body (pale cytoplasm, dark melanosomes)
dends = {  # endpoints of the three branches reaching up between skin cells
    'l': [(MX - 6, MY - 6), (MX - 30, MY - 30), (MX - 58, MY - 52), (MX - 88, MY - 70)],
    'u': [(MX, MY - 8), (MX + 4, MY - 40), (MX - 2, MY - 72), (MX + 2, MY - 100)],
    'r': [(MX + 6, MY - 6), (MX + 32, MY - 26), (MX + 60, MY - 50), (MX + 86, MY - 64)],
}
A('  <g class="mp-mel" aria-hidden="true"><g class="ink-soft">')
dd = " ".join(f"M{f(p[0][0])} {f(p[0][1])} " + smooth(p) for p in dends.values())
tw = f"M{MX-58} {f(MY-52)} q-6 -16 -2 -30 M{MX+60} {f(MY-50)} q8 -14 4 -28 M{MX-2} {f(MY-72)} q-12 -8 -20 -8"
A(f'    <path class="mp-dend" d="{dd}"/><path class="mp-dend mp-dend--twig" d="{tw}"/>')
A(f'    <path class="mp-dend-in" d="{dd}"/><path class="mp-dend-in mp-dend--twig" d="{tw}"/>')
A(f'    <path class="mp-body" d="{blob(MX, MY, 21, 13, 9, .08)}"/>')
A(f'    <path class="mp-bnuc" d="{blob(MX, MY + 2, 8, 6, 7, .08)}"/>')
A('  </g>')
for (dx, dy) in [(-13, -4), (12, -5), (-8, 6), (14, 5), (3, -9)]:
    A(f'    <ellipse class="mp-in" cx="{MX+dx}" cy="{f(MY+dy)}" rx="2.6" ry="1.8"/>')
# melanosomes already parked at the branch tips
for p in dends.values():
    x, y = p[-1]
    A(f'    <ellipse class="mp-in" cx="{f(x)}" cy="{f(y)}" rx="2.6" ry="1.8"/>')
A('  </g>')
# moving melanosomes: travel up each branch to the tip, then are taken into a skin cell (the travel vectors live in the CSS)
A('  <g class="mp-moving" aria-hidden="true">')
for k in ('l', 'u', 'r', 'l', 'u', 'r'):
    A(f'    <ellipse class="mp-go mp-go--{k}" cx="{MX}" cy="{f(MY-4)}" rx="3.4" ry="2.4"/>')
A('  </g>')
# shedding: pigmented flakes lift off the top of the patch
A('  <g class="mp-flakes" aria-hidden="true">')
for i, x in enumerate([118, 190, 262, 160, 300]):
    A(f'    <path class="mp-flake" d="M{x} {SURF-1}h30q3 0 3 3.2q0 3.2-3 3.2h-30q-3 0-3-3.2q0-3.2 3-3.2z"/>')
A('  </g>')

# step 2 inset: inside the melanocyte
A('  <g class="mp-inset" aria-hidden="true">')
A(f'    <path class="mp-zoom" d="M{MX-18} {f(MY+12)} L60 426 M{MX+18} {f(MY+12)} L372 426"/>')
A(f'    <path class="mp-bubble" d="{wobrect(10, 426, 412, 90, 30, 2)}"/>')
A('    <text class="hand" x="28" y="452">inside the melanocyte</text>')
A('    <text x="24" y="489" class="mp-lab">tyrosine</text>')
A('    <path class="mp-react" d="M116 482 H 252" marker-end="url(#melanin-pathway-head)"/>')
A(f'    <path class="mp-enzb" d="{blob(184, 482, 22, 14, 9, .1)}"/>')
A('    <circle class="mp-cu" cx="190" cy="479" r="4"/>')
A('    <text class="hand mp-cut" x="198" y="470">Cu</text>')
A('    <text x="184" y="512" class="mp-lab mp-enz" text-anchor="middle">tyrosinase</text>')
A('    <circle cx="122" cy="482" r="5" class="mp-tick"/>')
A('    <text x="262" y="489" class="mp-lab">melanin</text>')
# melanosomes maturing: pale striped -> fully dark
for i, x in enumerate([352, 372, 392, 410]):
    A(f'    <ellipse class="mp-ms mp-ms{i+1}" cx="{x}" cy="482" rx="7.5" ry="11" transform="rotate(20 {x} 482)"/>')
A('    <text class="hand" x="410" y="506" text-anchor="end">melanosomes fill up</text>')
A('  </g>')

# step labels column
A('  <g class="mp-col-labels">')
steps = [(1, "1 Trigger", 36), (4, "4 Rise, shed", 110), (3, "3 Pass on", 236), (2, "2 Make", 452)]
for s_, t, y in steps:
    A(f'    <g class="mp-step" data-s="{s_}"><path class="mp-box" d="{wobrect(436, y, 158, 34, 8, 1.2)}"/><text x="446" y="{y+25}">{t}</text></g>')
A('    <path class="leader mp-lead" d="M434 53 H 300 M434 127 H 340 M434 253 H 312 M434 469 H 424"/>')
A('  </g>')
A(f'  <text class="hand halo" x="{MX+28}" y="{f(MY+30)}">melanocyte</text>')
A('  <text class="hand halo" x="18" y="210">skin cells</text>')
A('  <text class="hand halo mp-capnote" x="340" y="300">melanin caps</text>')
A('  <path class="hand-line" d="M9 300 V178" marker-end="url(#melanin-pathway-head)"/>')
A('  <text class="hand halo mp-rise" x="22" y="272">cells rise</text>')

# block marks (JS toggles .is-on)
A('  <g class="mp-block" data-b="sun"><path d="M6 107 H 422" class="mp-shield"/><text x="418" y="96" text-anchor="end" class="mp-note halo">sunscreen film</text></g>')
A('  <g class="mp-block" data-b="sig"><path d="M224 152 l26 -20 M224 132 l26 20" class="mp-x"/><text x="256" y="160" class="hand halo">plasmin</text></g>')
A('  <g class="mp-block" data-b="tyr"><path d="M168 500 l32 -36 M168 464 l32 36" class="mp-x"/></g>')
tips = " ".join(f"M{f(p[-1][0]-9)} {f(p[-1][1]-9)} l18 18 M{f(p[-1][0]-9)} {f(p[-1][1]+9)} l18 -18" for p in dends.values())
A(f'  <g class="mp-block" data-b="tra"><path d="{tips}" class="mp-x mp-x--sm"/></g>')
A(f'  <g class="mp-block" data-b="shed"><path d="M140 100 l10 -10 l10 10 M140 88 l10 -10 l10 10 M240 100 l10 -10 l10 10 M240 88 l10 -10 l10 10 M310 100 l10 -10 l10 10 M310 88 l10 -10 l10 10" class="mp-chev"/></g>')
A('  <text x="590" y="516" text-anchor="end" class="hand mp-nts">not to scale</text>')
A('</svg>')

svg = "\n".join(out)
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/melanin-pathway.html'
s = p.read_text()
pat = r'<svg viewBox="0 0 600 (?:500|520)".*?</svg>'
assert re.search(pat, s, re.S), "svg block not found"
p.write_text(re.sub(pat, lambda m: svg, s, count=1, flags=re.S))
print(len(svg), "bytes of SVG")
print({k: [tuple(round(c) for c in v[-1])] for k, v in dends.items()}, round(MY))
