"""Generate the organic pilosebaceous-unit SVG for layouts/partials/explainers/acne-pathway.html.
Run: python3 tools/gen_acne_pathway.py   (rewrites the <svg viewBox="0 0 600 400" ...> block in place)

Drawing area x 0-338 (a cross-section of an acne-prone "sebaceous follicle": wide pore, big multilobed oil glands,
tiny vellus hair); x 350-592 is the four-step card column that static/js/ex/acne-pathway.js drives (.ap-step/.ap-st).
Hooks used by CSS/JS: .ap-stage[data-t][data-m1..4] (on the wrapper div), .ap-gland, .ap-sebum, .ap-oils/.ap-oil,
.ap-plug, .ap-bacs/.ap-bac, .ap-infl, .ap-wbc, .ap-ring[data-s], .ap-drops, .ap-blood, .ap-step[data-s]."""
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

X1 = 338            # right edge of the drawing
FX = 150            # follicle centre line
SURF = 72           # skin surface
def surf(x): return SURF + 1.4 * math.sin(x / 19)
def wave(x): return 122 + 7 * math.sin(x / 26 + .6)     # dermal-epidermal junction
def lum(y):         # half-width of the follicle canal (lumen): a funnel that narrows into the canal
    d = 6.5 * math.exp(-((y - 138) / 36) ** 2)          # a microcomedone stretches the canal
    if y < 112: return 15 + 11 * ((112 - y) / 40) ** 1.6 + d
    return 15 - 1.2 * (y - 112) / 200 + d
SH = 12             # thickness of the follicle wall (outer root sheath, continuous with the epidermis)
LBOT = 318          # lumen bottom (hair root)

out = []
A = out.append
A('<svg viewBox="0 0 600 400" role="img" aria-labelledby="acne-pathway-t acne-pathway-d">')
A('  <title id="acne-pathway-t">Inside a pore: the four steps of acne</title>')
A('  <desc id="acne-pathway-d">A hand-drawn cross-section of one pore on acne-prone skin: a hair follicle with a wide opening, a tiny hair, '
  'and large oil glands (sebaceous glands) on both sides, set in the dermis with a blood vessel below. '
  'Step 1: the oil glands pour extra oil (sebum) into the pore, shown as yellow droplets rising up the canal. '
  'Step 2: dead cells shed by the pore lining stick together in layers and plug the opening (a microcomedone); its open top darkens, making a blackhead, or a closed one makes a whitehead. '
  'Step 3: rod-shaped C. acnes bacteria multiply in the blocked, oily canal. '
  'Step 4: the dermis around the pore turns red and swollen as white blood cells leave the blood vessel and gather around it. '
  'Choosing a treatment circles the step or steps it acts on and fades what it blocks; a list on the right says, for each step, whether the treatment acts there, has some effect or does not target it. Not to scale.</desc>')
A('  <defs><clipPath id="acne-pathway-clip"><path d="M0 0H338V400H0Z"/></clipPath></defs>')

# ---------------- artwork ----------------
A('  <g class="ap-art" clip-path="url(#acne-pathway-clip)" aria-hidden="true">')
A(f'    <rect class="ap-air" x="0" y="0" width="{X1}" height="{SURF+4}"/>')
A('    <g class="wash">')
A(f'      <rect class="ap-derm" x="0" y="100" width="{X1}" height="300"/>')
pap = [(x, wave(x) + 18 + 4 * math.sin(x / 15)) for x in range(0, X1 + 21, 20)]
A(f'      <path class="ap-pap" d="M0 {f(wave(0))} ' + " ".join(f"L{x} {f(wave(x))}" for x in range(10, X1 + 1, 10)) + f' L{X1} {f(pap[-1][1])} ' + smooth(list(reversed(pap))) + 'Z"/>')
A('    </g>')
# inflammation: a red watercolour bloom in the dermis around the lower follicle (step 4)
A('    <g class="ap-infl"><g class="wash">')
A(f'      <path class="ap-infl-a" d="{blob(FX + 6, 236, 136, 118, 11, .1)}"/>')
A(f'      <path class="ap-infl-b" d="{blob(FX + 2, 232, 84, 92, 9, .12)}"/>')
A('    </g></g>')
A('    <g class="ink">')
# collagen bundles
for i, y in enumerate([170, 206, 268, 300, 334]):
    pts = [(x, y + 6 * math.sin(x / 27 + i * 1.9) + R.uniform(-1.5, 1.5)) for x in range(-10, X1 + 31, 28)]
    A(f'      <path class="ap-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
for (cx, cy, rot) in [(36, 186, .2), (292, 300, -.15), (56, 330, -.1), (262, 160, .12)]:
    A(f'      <g class="ap-fb"><path d="{blob(cx, cy, 16, 4.6, 9, .1, rot)}"/><ellipse class="ap-nuc" cx="{cx}" cy="{cy}" rx="3.4" ry="2" transform="rotate({f(math.degrees(rot))} {cx} {cy})"/></g>')
# blood vessel with a capillary loop
A(f'      <path class="ap-vessel" d="M-10 372 C80 366 160 380 240 372 S320 366 {X1+10} 374"/>')
A('      <path class="ap-cap" d="M262 372 C258 340 262 320 272 318 C282 320 286 340 282 372"/>')
A('      <path class="ap-cap" d="M24 370 C20 344 24 330 32 328 C40 330 44 344 40 370"/>')
A('    </g>')

# oil glands (sebaceous lobules): peripheral small dividing cells, central lipid-filled cells that burst into sebum
A('    <g class="ap-gland">')
lobes = [(214, 200, 22, 19), (246, 216, 24, 21), (222, 244, 21, 18), (258, 250, 17, 15),
         (90, 206, 19, 17), (74, 236, 18, 16), (100, 252, 15, 13)]
A('     <g class="ink">')
A(f'      <path class="ap-duct" d="M{FX+SH+12} 196 C{FX+SH+20} 200 {FX+SH+28} 204 198 206 L198 220 C{FX+SH+24} 218 {FX+SH+16} 214 {FX+SH+12} 214Z"/>')
A(f'      <path class="ap-duct" d="M{FX-SH-12} 206 C{FX-SH-18} 208 {FX-SH-24} 212 108 214 L108 228 C{FX-SH-22} 226 {FX-SH-16} 222 {FX-SH-12} 222Z"/>')
for (cx, cy, rx, ry) in lobes:
    A(f'      <path class="ap-lobe" d="{blob(cx, cy, rx, ry, 9, .1)}"/>')
A('     </g>')
sebo, sebc = [], []
for (cx, cy, rx, ry) in lobes:
    n = 7 if rx > 18 else 6
    for k in range(n):
        a = 2 * math.pi * k / n + R.uniform(-.2, .2)
        x, y = cx + (rx - 5) * math.cos(a), cy + (ry - 5) * math.sin(a)
        sebo.append(f"M{f(x-2.6)} {f(y)}a2.6 2.6 0 1 0 5.2 0a2.6 2.6 0 1 0-5.2 0")
    sebc.append(qblob(cx + R.uniform(-2, 2), cy + R.uniform(-2, 2), rx * .45, ry * .45, 7, .14))
A(f'      <path class="ap-sebo" d="{"".join(sebo)}"/>')
A(f'      <path class="ap-sebc" d="{"".join(sebc)}"/>')
A('    </g>')

# follicle wall + epidermis as one living sheet (the pore lining is continuous with the skin surface)
def outer(y): return lum(min(y, LBOT)) + SH
ys = list(range(int(wave(FX) - 6), LBOT + 1, 14))
right = [(FX + outer(y), y) for y in ys]
left = [(FX - outer(y), y) for y in reversed(ys)]
bulb = f"C{FX+outer(LBOT)+4} {LBOT+30} {FX+18} {LBOT+44} {FX} {LBOT+44} C{FX-18} {LBOT+44} {FX-outer(LBOT)-4} {LBOT+30} {FX-outer(LBOT)} {LBOT}"
wR = [(x, wave(x)) for x in range(X1, int(FX + outer(ys[0])), -16)] + [(FX + outer(ys[0]), ys[0])]
wL = [(FX - outer(ys[0]), ys[0])] + [(x, wave(x)) for x in range(int(FX - outer(ys[0]) - 10), -1, -16)] + [(0, wave(0))]
epi = (f"M0 {f(surf(0))} " + smooth([(x, surf(x)) for x in range(0, X1 + 1, 15)] + [(X1, surf(X1))]) + f" L{X1} {f(wave(X1))} " + smooth(wR)
       + " " + smooth(right) + " " + bulb + " " + smooth(left) + " " + smooth(wL) + "Z")
A('    <g class="ink">')
A(f'      <path class="ap-epi" d="{epi}"/>')
# basal cells along the junction and down the follicle wall
kb = []
for x in range(6, X1, 13):
    if abs(x - FX) < outer(130) + 6: continue
    kb.append(qblob(x, wave(x) - 6, 4.6, 6.2, 6, .1))
for y in range(132, LBOT, 15):
    for s in (-1, 1):
        kb.append(qblob(FX + s * (lum(y) + SH - 5), y, 4, 5.6, 6, .1))
A(f'      <path class="ap-kb" d="{"".join(kb)}"/>')
# stratum corneum: two staggered rows of flat dead cells on top
for r_i, y in enumerate([73.5, 79.5]):
    x = -12 + r_i * 14 + R.uniform(-3, 3)
    while x < X1:
        w = R.uniform(24, 32)
        if x + w < FX - lum(y) - 1 or x > FX + lum(y) + 1:
            A(f'      <rect class="ap-brick" x="{f(x)}" y="{f(y + 1.4 * math.sin(x / 19))}" width="{f(w)}" height="5" rx="2.5"/>')
        x += w + R.uniform(2, 3.5)
# spinous cells in the upper epidermis
ks = []
for row, yy in enumerate([106, 93]):
    x = 8 + row * 9
    while x < X1:
        if abs(x - FX) > lum(yy) + 10 and yy < wave(x) - 12:
            ks.append(qblob(x, yy + R.uniform(-1, 1), 8.5, 5.6, 6, .14, R.uniform(-.2, .2)))
        x += 18
A(f'      <path class="ap-ks" d="{"".join(ks)}"/>')
A('    </g>')
# canal (lumen) open to the air at the top
lr = [(FX + lum(y), y) for y in range(SURF - 2, LBOT, 12)]
ll = [(FX - lum(y), y) for y in reversed(range(SURF - 2, LBOT, 12))]
lumen = f"M{f(lr[0][0])} {f(lr[0][1])} " + smooth(lr) + f" C{FX+13} {LBOT+12} {FX-13} {LBOT+12} {f(ll[0][0])} {f(ll[0][1])} " + smooth(ll) + "Z"
A(f'    <path class="ap-lumen" d="{lumen}"/>')
# sebum filling the canal (fades when oil is cut)
sr = [(FX + lum(y) - 1.5, y) for y in range(120, LBOT, 12)]
sl = [(FX - lum(y) + 1.5, y) for y in reversed(range(120, LBOT, 12))]
A(f'    <path class="ap-sebum" d="M{f(sr[0][0])} 120 ' + smooth(sr) + f' C{FX+11} {LBOT+9} {FX-11} {LBOT+9} {f(sl[0][0])} {f(sl[0][1])} ' + smooth(sl) + 'Z"/>')
A(f'    <path class="ap-lumen-line" d="{lumen}"/>')
# hair bulb + tiny vellus hair
A(f'    <path class="ap-bulb" d="{blob(FX, LBOT + 26, 13, 11, 8, .08)}"/>')
A(f'    <path class="ap-hair" d="M{FX+1} {LBOT+18} C{FX-1} 250 {FX+3} 160 {FX-2} 90 C{FX-4} 60 {FX+4} 40 {FX+14} 26"/>')
A('  </g>')

# ---------------- moving / state-driven parts ----------------
# step 1: oil droplets travelling from the glands, through the duct, up the canal
A('  <g class="ap-oils" aria-hidden="true">')
for i, (x, y) in enumerate([(200, 212), (106, 220), (200, 212), (106, 220)]):
    A(f'    <circle class="ap-oil ap-oil--{"r" if x > FX else "l"}" cx="{x}" cy="{y}" r="4.6"/>')
A('  </g>')
# step 3: C. acnes rods in the oily canal below the plug
A('  <g class="ap-bacs" aria-hidden="true">')
rods = [(144, 162, 20), (156, 172, -30), (146, 186, 70), (157, 200, 10), (143, 212, -55), (154, 226, 35),
        (145, 240, -10), (156, 252, 60), (146, 266, 15), (155, 280, -40), (147, 294, 80), (152, 154, -70)]
for i, (x, y, a) in enumerate(rods):
    A(f'    <g class="ap-bac"><rect x="{x-6}" y="{y-2.6}" width="12" height="5.2" rx="2.6" transform="rotate({a} {x} {y})"/></g>')
A('  </g>')
# step 2: the plug of sticky shed cells (lamellar), dark open top = blackhead
A('  <g class="ap-plug" aria-hidden="true"><g class="ink-soft">')
for k, y in enumerate(range(78, 152, 8)):
    w = lum(y) - 1.2
    bow = 2.5 + k * .25
    cls = "ap-cor ap-cor--top" if k < 2 else "ap-cor"
    A(f'    <path class="{cls}" d="M{f(FX-w)} {y} Q{FX} {f(y+bow)} {f(FX+w)} {y} L{f(FX+w-1)} {y+5.6} Q{FX} {f(y+5.6+bow)} {f(FX-w+1)} {y+5.6}Z"/>')
A('  </g>')
# two cells peeling off the canal wall and sticking to the plug
A(f'    <path class="ap-flk ap-flk--l" d="M{FX-14} 160 q5 -2 9 1 l-1 4 q-4 -2 -8 -1z"/>')
A(f'    <path class="ap-flk ap-flk--r" d="M{FX+13} 172 q-5 -2 -9 1 l1 4 q4 -2 8 -1z"/>')
A('  </g>')
# step 4: white blood cells leaving the vessel and gathering round the pore
A('  <g class="ap-wbc" aria-hidden="true">')
for i, (x, y) in enumerate([(98, 360), (196, 362), (128, 352), (230, 356)]):
    A(f'    <g class="ap-wb ap-wb{i+1}"><path d="{blob(x, y, 7.5, 6.5, 8, .12)}"/><path class="ap-wbn" d="M{x-3.5} {y+1} q1.5 -4 3.5 -1 q2 -3 3.5 1"/></g>')
A('  </g>')
# treatment particles: topical drops entering the pore / tablets arriving from the blood
A('  <g class="ap-drops" aria-hidden="true">')
for i, x in enumerate([139, 147, 155, 162, 143, 158]):
    A(f'    <circle class="ap-drop" cx="{x}" cy="{30 + (i % 3) * 7}" r="4.4"/>')
A('  </g>')
A('  <g class="ap-blood" aria-hidden="true">')
for i, (x, y) in enumerate([(232, 370), (250, 372), (96, 368), (80, 370)]):
    A(f'    <circle class="ap-pill ap-pill--{"r" if x > FX else "l"}" cx="{x}" cy="{y}" r="4.6"/>')
A('    <text class="hand halo" x="334" y="398" text-anchor="end">tablets arrive via the blood</text>')
A('  </g>')
# "acts here" rings, inked on when a treatment is chosen
A('  <g class="ap-rings" aria-hidden="true">')
A(f'    <path class="ap-ring" data-s="1" pathLength="1" d="{ring(238, 226, 44, 42)}"/>')
A(f'    <path class="ap-ring" data-s="2" pathLength="1" d="{ring(FX, 112, 36, 46)}"/>')
A(f'    <path class="ap-ring" data-s="3" pathLength="1" d="{ring(FX, 226, 28, 84, -1.9)}"/>')
A(f'    <path class="ap-ring" data-s="4" pathLength="1" d="{ring(FX + 4, 240, 134, 120, -2.6)}"/>')
A('  </g>')

# ---------------- labels ----------------
A('  <g class="ap-tags" aria-hidden="true">')
A('    <text class="hand halo" x="200" y="44">pore</text>')
A(f'    <path class="hand-line" d="M197 38 C188 40 182 50 178 62"/>')
A('    <text class="hand halo" x="92" y="40">hair</text>')
A(f'    <path class="hand-line" d="M128 34 C136 32 142 34 148 40"/>')
A('    <text class="hand halo" x="236" y="290">oil gland</text>')
A('    <text class="hand halo ap-wbc-note" x="188" y="344">white blood cells</text>')
A('    <text class="hand ap-nts" x="334" y="20" text-anchor="end">not to scale</text>')
A('    <path class="leader" d="M287 182 L264 200 M190 101 L172 108 M60 168 L138 200"/>')
for n, (x, y) in enumerate([(300, 172), (200, 98), (46, 162), (30, 316)], 1):
    A(f'    <g class="ap-num"><circle cx="{x}" cy="{y}" r="15"/><text x="{x}" y="{y+7}" text-anchor="middle">{n}</text></g>')
A('  </g>')

# ---------------- step cards (driven by JS) ----------------
cards = [("More oil", "More oil", "sebum"), ("Pore plugs", "Plugs", "comedone"),
         ("Bacteria thrive", "Bacteria", "C. acnes"), ("Inflammation", "Redness", "red, swollen")]
A('  <g class="ap-list">')
for i, (wide, narrow, sub) in enumerate(cards):
    y = 12 + 96 * i
    A(f'    <g class="ap-step" data-s="{i+1}"><path class="ap-card" d="{wobrect(350, y, 242, 86)}"/>'
      f'<text class="ap-n" x="366" y="{y+36}">{i+1}</text>'
      f'<text class="ap-lab lab-wide" x="390" y="{y+36}">{wide}</text><text class="ap-lab lab-narrow" x="390" y="{y+38}">{narrow}</text>'
      f'<text class="ap-st" x="390" y="{y+70}">{sub}</text>')
    ix, iy = 570, y + 62
    if i == 0:
        A(f'      <path class="ap-ico ap-ico1" d="M{ix} {iy-14} C{ix+3} {iy-7} {ix+8} {iy-2} {ix+8} {iy+3} a8 8 0 0 1 -16 0 C{ix-8} {iy-2} {ix-3} {iy-7} {ix} {iy-14}Z"/>')
    elif i == 1:
        A(f'      <g class="ap-ico ap-ico2"><path d="M{ix-11} {iy-10} q11 3 22 0 v5 q-11 3 -22 0z"/><path d="M{ix-11} {iy-2} q11 3 22 0 v5 q-11 3 -22 0z"/><path d="M{ix-11} {iy+6} q11 3 22 0 v5 q-11 3 -22 0z"/></g>')
    elif i == 2:
        A(f'      <g class="ap-ico ap-ico3"><rect x="{ix-13}" y="{iy-8}" width="13" height="6" rx="3" transform="rotate(-25 {ix-6} {iy-5})"/><rect x="{ix}" y="{iy-4}" width="13" height="6" rx="3" transform="rotate(30 {ix+6} {iy-1})"/><rect x="{ix-8}" y="{iy+5}" width="13" height="6" rx="3" transform="rotate(5 {ix-2} {iy+8})"/></g>')
    else:
        A(f'      <path class="ap-ico ap-ico4" d="{blob(ix, iy, 11, 10, 8, .12)}"/>')
    A('    </g>')
A('  </g>')
A('</svg>')

svg = "\n".join(out)
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/acne-pathway.html'
s = p.read_text()
assert re.search(r'<svg viewBox="0 0 600 400"', s), "svg block not found"
p.write_text(re.sub(r'<svg viewBox="0 0 600 400".*?</svg>', lambda m: svg, s, count=1, flags=re.S))
print(len(svg), "bytes of SVG")
