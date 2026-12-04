"""Generate layouts/partials/explainers/itch-scratch.html: the eczema itch-scratch cycle drawn in one organic skin cross-section.
Same layer geometry and look as tools/gen_skin_layers.py (surface 86, outer layer 86-136, epidermis 136-wave, dermis below),
cropped above the fat. The SVG carries data-step (1-4) and data-fix ("", moist, anti, cool); assets/css/ex/itch-scratch.css shows
and animates each part, static/js/ex/itch-scratch.js drives the buttons. Drawing area x 150-590; x 0-145 is the label column."""
import math, random, pathlib

R = random.Random(11)
X0, X1 = 150, 590
H = 440  # bottom of the drawing


def wave(x):
    return 212 + 21 * math.sin(math.pi * (590 - x) / 90)


PREC = [0]  # integers by default; fine() for small shapes


def f(v):
    """Round coordinates: whole units by default (invisible at this scale), 1 decimal inside fine() blocks for small shapes."""
    return f"{v:.{PREC[0]}f}".rstrip('0').rstrip('.') if PREC[0] else str(int(round(v)))


class coarse:
    def __enter__(self): PREC[0] = 0
    def __exit__(self, *a): PREC[0] = 0


class fine:
    def __enter__(self): PREC[0] = 1
    def __exit__(self, *a): PREC[0] = 0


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


def line(points):
    return f"M{f(points[0][0])} {f(points[0][1])} " + smooth(points)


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


def spiky(cx, cy, r, n=10):
    """Pollen-like allergen: a ball with soft spikes."""
    PREC[0] = 1
    pts = []
    for i in range(2 * n):
        a = math.pi * i / n
        rr = r * (1.35 if i % 2 else .9) * (1 + R.uniform(-.06, .06))
        pts.append(f"{f(cx + rr * math.cos(a))} {f(cy + rr * math.sin(a))}")
    PREC[0] = 0
    return "M" + " L".join(pts) + "Z"


def crack(x, w, seed):
    """A zig-zag gap through the outer layer from the surface (86) to the epidermis (136): a closed channel of width w."""
    rr = random.Random(seed)
    ys = [86, 97, 109, 121, 136]
    xs = [x + rr.uniform(-7, 7) for _ in ys]
    left = [(xs[i] - w / 2 * (1.25 if i == 0 else 1), ys[i]) for i in range(len(ys))]
    right = [(xs[i] + w / 2 * (1.25 if i == 0 else 1), ys[i]) for i in range(len(ys))][::-1]
    pts = left + right
    return "M" + " L".join(f"{f(a)} {f(b)}" for a, b in pts) + "Z", xs


WAVE_RL = smooth([(x, wave(x)) for x in range(X1, X0 - 1, -20)])
WAVE_LR = smooth([(x, wave(x)) for x in range(X0, X1 + 1, 20)])
CRACKS = [(318, 1), (472, 2)]  # x of each gap, seed
SCRAPE = (392, 548)            # where the nail scrapes in step 4

out = []
A = out.append
A('<svg viewBox="0 0 600 450" role="img" aria-labelledby="itch-scratch-t itch-scratch-d" data-step="{{ $step }}" data-fix="" class="is-run">')
A('  <title id="itch-scratch-t">The eczema itch-scratch cycle, drawn in a cross-section of skin</title>')
A('  <desc id="itch-scratch-d">A hand-drawn cross-section of skin with eczema, from the air above, through the dead outer layer '
  '(flattened cells stacked like bricks with fatty mortar between them, here with gaps in it), the living epidermis and the dermis, '
  'which holds collagen, small blood vessels, immune cells and a fine itch nerve fibre whose endings reach up into the epidermis. '
  'The cycle has four steps shown in the same drawing. Step 1: through the gaps in the outer layer, water escapes upwards and allergens '
  'and irritants such as pollen get in. Step 2: immune cells in the skin light up and release inflammatory signals; the blood vessels '
  'widen and the dermis flushes red. Step 3: the signals switch on the itch nerve, and pulses run along it towards the brain. '
  'Step 4: a fingernail scratches the surface, scraping off flakes of the outer layer and leaving red scratch marks, so the gaps get '
  'bigger and the cycle starts again. Three buttons show where the cycle can be broken: a moisturiser film filling the gaps in the '
  'outer layer, so allergens stay out and water stays in; a doctor-prescribed anti-inflammatory cream calming the immune cells so they '
  'stop sending signals; and a short nail plus a cool compress, so scratching does less damage and the itch nerve quietens. Not to scale.</desc>')
A('  <defs><clipPath id="itch-scratch-clip"><rect x="150" y="0" width="440" height="440" rx="6"/></clipPath>'
  '<marker id="itch-scratch-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
  '<path d="M0 0L10 5L0 10z" class="is-ah"/></marker></defs>')

# ---------------- static artwork ----------------
A('  <g class="is-art" clip-path="url(#itch-scratch-clip)" aria-hidden="true">')
A('    <rect class="is-air" x="150" y="0" width="440" height="88"/>')
A('   <g class="wash">')
A(f'    <rect class="is-derm" x="150" y="136" width="440" height="{H - 136}"/>')
pap = f"M{X1} {f(wave(X1))} {WAVE_RL} " + "L150 262 " + " ".join(f"L{x} {f(262 + 6 * math.sin(x / 37))}" for x in range(170, X1 + 1, 20)) + "Z"
A(f'    <path class="is-pap" d="{pap}"/>')
A('   </g>')
A('   <g class="ink">')
for i, y in enumerate([300, 320, 342, 410]):
    pts = [(x, y + 7 * math.sin(x / 31 + i * 1.7) + R.uniform(-1.5, 1.5)) for x in range(140, 601, 30)]
    A(f'    <path class="is-col" d="{line(pts)}"/>')
for i, y in enumerate([252, 270]):
    pts = [(x, y + 4 * math.sin(x / 13 + i)) for x in range(140, 601, 14)]
    A(f'    <path class="is-ela" d="{line(pts)}"/>')
for (cx, cy, rot) in [(205, 310, .12), (365, 330, -.15), (560, 352, .1), (250, 402, -.08)]:
    A(f'    <g class="is-fb"><path d="{blob(cx, cy, 18, 5, 10, .1, rot)}"/><ellipse class="is-nuc" cx="{cx}" cy="{cy}" rx="3.8" ry="2.3" transform="rotate({f(math.degrees(rot))} {cx} {cy})"/></g>')
A('    <path class="is-vessel" d="M140 372 C230 366 300 378 380 372 S520 366 600 373"/>')
for px in (275, 455):
    top = wave(px) + 12
    A(f'    <path class="is-cap" d="M{px - 11} 371 C{px - 13} 320 {px - 9} {f(top + 8)} {px} {f(top)} C{px + 9} {f(top + 8)} {px + 13} 320 {px + 11} 372"/>')
# living epidermis + keratinocytes
epi = f"M150 136 H{X1} V{f(wave(X1))} {WAVE_RL} V136Z"
A(f'    <path class="is-epi" d="{epi}"/>')
for x in range(158, 590, 16):
    y = wave(x) - 9
    ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
    A(f'    <ellipse class="is-kb" cx="{x}" cy="{f(y)}" rx="6" ry="8.5" transform="rotate({f(ang)} {x} {f(y)})"/>')
for row, (yy, rx, ry, step) in enumerate([(178, 10, 7.5, 21), (160, 11, 6.5, 22)]):
    x = 162 + row * 10
    while x < 586:
        if yy + ry < wave(x) - 16:
            cy_, a_ = yy + R.uniform(-1.5, 1.5), R.uniform(-12, 12)
            A(f'    <ellipse class="is-ks" cx="{x}" cy="{f(cy_)}" rx="{f(rx * R.uniform(.9, 1.1))}" ry="{f(ry)}" transform="rotate({f(a_)} {x} {f(cy_)})"/>')
            A(f'    <circle class="is-nuc" cx="{f(x + R.uniform(-1, 1))}" cy="{f(yy)}" r="2.6"/>')
        x += step
x = 160
while x < 588:
    A(f'    <ellipse class="is-kg" cx="{x}" cy="144" rx="{f(R.uniform(12, 14))}" ry="3.6"/>')
    x += 27
# outer layer: mortar + bricks, thinner and patchier than healthy skin, with gaps at the cracks
A('    <rect class="is-lipid" x="150" y="86" width="440" height="50"/>')
for r_i, y in enumerate([89, 101, 113, 125]):
    x = 150 - (r_i % 2) * 25 + R.uniform(-3, 3)
    while x < 592:
        w = R.uniform(38, 50)
        near = any(abs((x + w / 2) - cx) < w / 2 + 6 for cx, _ in CRACKS)
        if not near or R.random() < .25:
            A(f'    <rect class="is-brick" x="{f(x)}" y="{f(y + R.uniform(-.8, .8))}" width="{f(w)}" height="9" rx="4"/>')
        x += w + R.uniform(3, 6)
for cx, seed in CRACKS:
    d, _ = crack(cx, 9, seed)
    A(f'    <path class="is-crack" d="{d}"/>')
A('    <path class="is-surface" d="M150 86 H590"/>')
# dry flakes lifting at the surface (eczema skin is scaly)
for (bx, by, rot) in [(196, 79, -8), (372, 78, 6), (540, 80, -4)]:
    A(f'    <rect class="is-brick is-scale" x="{bx}" y="{by}" width="34" height="7" rx="3.5" transform="rotate({rot} {bx + 17} {by + 3.5})"/>')
A('   </g>')
A('  </g>')

# ---------------- dynamic parts (no ink filter: they animate) ----------------
A('  <g class="is-dyn" clip-path="url(#itch-scratch-clip)" aria-hidden="true">')
# step 2-4: red flush of the inflamed dermis and widened vessels
flush = f"M150 {f(wave(150))} {WAVE_LR} V300 C500 312 300 290 150 306Z"
A(f'    <path class="is-flush" d="{flush}"/>')
A('    <g class="is-dil">')
A('      <path d="M140 372 C230 366 300 378 380 372 S520 366 600 373"/>')
for px in (275, 455):
    top = wave(px) + 12
    A(f'      <path d="M{px - 11} 371 C{px - 13} 320 {px - 9} {f(top + 8)} {px} {f(top)} C{px + 9} {f(top + 8)} {px + 13} 320 {px + 11} 372"/>')
A('    </g>')
# step 4: wider gaps and a scraped patch where the nail went
A('    <g class="is-worse">')
for cx, seed in CRACKS:
    d, _ = crack(cx, 17, seed)
    A(f'      <path class="is-crack" d="{d}"/>')
sx0, sx1 = SCRAPE
scr = f"M{sx0} 84 C{sx0 + 10} 97 {sx0 + 30} 104 {sx0 + 60} 103 S{sx1 - 40} 108 {sx1 - 10} 99 L{sx1} 84Z"
A(f'      <path class="is-scraped" d="{scr}"/>')
A('    </g>')
A('    <g class="is-marks">')
for i, (xa, xb, y) in enumerate([(404, 530, 112), (416, 546, 121), (398, 512, 130)]):
    A(f'      <path class="is-mark" pathLength="1" d="M{xa} {y} C{xa + 40} {y + 3} {xb - 40} {y - 2} {xb} {y + 1}" style="animation-delay:{.4 + i * .5:.1f}s"/>')
A('    </g>')
# moisturiser (fix: moist) - a cream film on the surface that also fills the gaps
A('    <g class="is-cream">')
film = "M150 76 " + " ".join(f"L{x} {f(77 + 1.6 * math.sin(x / 17))}" for x in range(160, 591, 10)) + " L590 88 H150Z"
A(f'      <path d="{film}"/>')
for cx, seed in CRACKS:
    d, _ = crack(cx, 9, seed)
    A(f'      <path d="{d}"/>')
A('    </g>')
# immune cells: a dendritic cell in the epidermis, a mast cell and two T cells in the dermis
imm = [("dc", 392, 172), ("mast", 300, 292), ("t", 432, 302), ("t", 520, 262)]
A('    <g class="is-imm">')
for kind, cx, cy in imm:
    A(f'      <circle class="is-glow" cx="{cx}" cy="{cy}" r="{24 if kind != "dc" else 20}"/>')
for kind, cx, cy in imm:
    if kind == "dc":
        arms = []
        for a in (-150, -100, -35, 20, 80, 140, 200):
            r_ = R.uniform(17, 24)
            ax, ay = cx + r_ * math.cos(math.radians(a)), cy + r_ * .7 * math.sin(math.radians(a))
            mx, my = cx + r_ * .5 * math.cos(math.radians(a + 12)), cy + r_ * .35 * math.sin(math.radians(a + 12))
            arms.append(f"M{cx} {cy} Q{f(mx)} {f(my)} {f(ax)} {f(ay)}")
        A(f'      <path class="is-dcarm" d="{" ".join(arms)}"/>')
        A(f'      <path class="is-cellb" d="{blob(cx, cy, 8, 6.5, 8, .12)}"/><circle class="is-cnuc" cx="{cx}" cy="{cy}" r="3.2"/>')
    elif kind == "mast":
        A(f'      <path class="is-cellb" d="{blob(cx, cy, 14, 12, 9, .1)}"/><circle class="is-cnuc" cx="{cx - 2}" cy="{cy}" r="4.5"/>')
        for _ in range(9):
            a, r_ = R.uniform(0, 6.28), R.uniform(6, 10)
            A(f'      <circle class="is-gr" cx="{f(cx + r_ * math.cos(a))}" cy="{f(cy + r_ * .85 * math.sin(a))}" r="1.6"/>')
    else:
        A(f'      <path class="is-cellb" d="{blob(cx, cy, 10, 10, 8, .08)}"/><circle class="is-cnuc" cx="{cx + 1}" cy="{cy}" r="6.4"/>')
A('    </g>')
# inflammatory signals radiating from each immune cell
A('    <g class="is-sig">')
for kind, cx, cy in imm:
    for j in range(6):
        a = 2 * math.pi * j / 6 + R.uniform(-.3, .3)
        d = R.uniform(30, 40)
        A(f'      <circle cx="{cx}" cy="{cy}" r="3" style="--dx:{f(d * math.cos(a))}px;--dy:{f(d * .8 * math.sin(a))}px;animation-delay:{f(j * .25)}s"/>')
A('    </g>')
# itch nerve: trunk from deep right, branching into free endings in the epidermis
trunk = [(600, 430), (548, 414), (506, 382), (480, 342), (456, 292), (430, 256)]
br = [[(430, 256), (414, 222), (404, 190), (398, 160)],
      [(430, 256), (446, 220), (462, 186), (470, 156)],
      [(430, 256), (396, 238), (366, 210), (350, 182)]]
A('    <g class="is-nerve">')
nd = line(trunk) + " " + " ".join(line(b) for b in br)
A(f'      <path class="is-nvc" d="{nd}"/>')
A(f'      <path class="is-nv" d="{nd}"/>')
for b in br:
    ex, ey = b[-1]
    A(f'      <circle class="is-nend" cx="{ex}" cy="{ey}" r="3"/>')
A('    </g>')
# pulses running from the endings down the nerve towards the brain
A('    <g class="is-pulse">')
for b in br:
    path = list(reversed(b)) + trunk[::-1][1:]
    A(f'      <path pathLength="100" d="{line(path)}"/>')
for b in br:
    ex, ey = b[-1]
    A(f'      <path class="is-zap" d="M{ex - 7} {ey - 6} l4 3 -3 2 5 3 M{ex + 6} {ey - 7} l-2 4 3 1 -2 5"/>')
A('    </g>')
# allergens/irritants: drawn where they end up (inside the epidermis) and animated in from the air through the gaps
A('    <g class="is-al">')
for i, (cx, x_end, y_end, kind) in enumerate([(318, 312, 166, "p"), (322, 330, 190, "i"), (472, 478, 170, "p"), (468, 458, 196, "i"), (314, 300, 148, "i")]):
    shape = spiky(x_end, y_end, 6.5) if kind == "p" else blob(x_end, y_end, 7, 5, 6, .25)
    A(f'      <path class="is-{kind}" d="{shape}" style="animation-delay:{f(i * .45)}s"/>')
A('    </g>')
# water: drawn where it ends up (escaped above the surface), animated up out of the epidermis
A('    <g class="is-wat">')
for i, (x_, y_) in enumerate([(328, 54), (308, 30), (482, 50), (464, 24), (340, 22)]):
    k = 1.45
    A(f'      <path d="M{x_} {f(y_ - 8 * k)} C{f(x_ + 2 * k)} {f(y_ - 4 * k)} {f(x_ + 6 * k)} {y_} {f(x_ + 5.5 * k)} {f(y_ + 3 * k)} C{f(x_ + 5 * k)} {f(y_ + 7 * k)} {f(x_ - 5 * k)} {f(y_ + 7 * k)} {f(x_ - 5.5 * k)} {f(y_ + 3 * k)} C{f(x_ - 6 * k)} {y_} {f(x_ - 2 * k)} {f(y_ - 4 * k)} {x_} {f(y_ - 8 * k)}Z" style="animation-delay:{f(.3 + i * .45)}s"/>')
A('    </g>')
# anti-inflammatory (fix: anti): prescribed cream molecules soaking in and calming the cells
A('    <g class="is-calm">')
for i, (x_, y_) in enumerate([(300, 270), (330, 250), (420, 280), (446, 322), (510, 240), (392, 196), (540, 284), (282, 316)]):
    A(f'      <path d="M{x_} {y_ - 5} L{x_ + 5} {y_} L{x_} {y_ + 5} L{x_ - 5} {y_}Z" style="animation-delay:{f(i * .2)}s"/>')
A('    </g>')
# flakes scraped off by the nail (step 4)
A('    <g class="is-flk">')
for i, (x_, y_, dx, dy, rot) in enumerate([(430, 84, -26, -40, -40), (470, 84, -10, -54, 30), (505, 84, 12, -38, -25), (450, 84, -40, -24, 50), (520, 84, 24, -50, 20)]):
    A(f'      <rect x="{x_}" y="{y_ - 4}" width="18" height="6" rx="3" style="--dx:{dx}px;--dy:{dy}px;--r:{rot}deg;animation-delay:{f(i * .3)}s"/>')
A('    </g>')
# cool compress (fix: cool) lying on the skin at the left
A('    <g class="is-cool">')
A(f'      <path class="is-cloth" d="M160 86 C166 70 182 62 214 63 C250 64 282 60 300 66 C310 70 312 80 306 86Z"/>')
A('      <path class="is-clothl" d="M176 76 C204 71 240 74 292 71 M184 70 C214 66 250 68 286 65"/>')
for (x_, y_) in [(196, 76), (250, 74), (288, 78)]:
    A(f'      <path class="is-snow" d="M{x_ - 4} {y_}h8M{x_} {y_ - 4}v8M{x_ - 3} {y_ - 3}l6 6M{x_ + 3} {y_ - 3}l-6 6"/>')
A('    </g>')
# the finger and nail (step 4 and fix: cool). Drawn pointing down-left with the nail edge on the skin at (0,0) after translate.
A('    <g class="is-fing" transform="translate(470 86)"><g class="is-fmove">')
fing = "M0 -6 C-4 -18 4 -34 22 -46 L120 -120 L160 -80 L56 -6 C40 6 14 8 0 -6Z"
A(f'      <path class="is-skin" d="{fing}"/>')
A('      <path class="is-nail is-nail-long" d="M-14 2 C-6 -14 12 -32 34 -44 L52 -22 C36 -10 14 0 -14 2Z"/>')
A('      <path class="is-nail is-nail-short" d="M6 -10 C10 -20 22 -32 34 -40 L48 -22 C36 -14 22 -8 6 -10Z"/>')
A('      <path class="is-knk" d="M82 -60 C88 -54 94 -50 100 -48 M90 -70 C95 -64 101 -60 107 -58"/>')
A('    </g></g>')
A('  </g>')

# ---------------- labels ----------------
A('  <g class="is-lab" aria-hidden="true">')
labs = [("Skin surface", None, 72, 70), ("Outer layer", "the barrier", 106, 111), ("Living", "epidermis", 166, 170), ("Dermis", "immune cells, nerves", 300, 300)]
narrow = {"Skin surface": ["Surface"], "Outer layer": ["Barrier"], "Living": ["Living", "epidermis"], "Dermis": ["Dermis"]}
for main, sub, y, ty in labs:
    A('    <g class="lab-wide">')
    A(f'    <text class="lab" x="8" y="{y}">{main}</text>')
    if sub:
        A(f'    <text class="{"lab" if main == "Living" else "lab-sub"}" x="8" y="{y + 19}">{sub}</text>')
    A('    </g>')
    ls = narrow[main]
    y0 = ty + 8 - (len(ls) - 1) * 13
    A('    <text class="lab lab-narrow" x="6" y="{}">{}</text>'.format(y0, "".join(f'<tspan x="6" dy="{0 if i == 0 else 26}">{l}</tspan>' for i, l in enumerate(ls))))
    A(f'    <path class="leader" d="M{136 if main != "Dermis" else 80} {ty} H156"/>')
# step headline in the air, and per-step / per-fix handwritten notes (shown by CSS)
A('    <text class="hand halo is-ttl" x="160" y="34" data-s="1">1 · the barrier leaks</text>')
A('    <text class="hand halo is-ttl" x="160" y="34" data-s="2">2 · the immune alarm</text>')
A('    <text class="hand halo is-ttl" x="160" y="34" data-s="3">3 · itch nerves fire</text>')
A('    <text class="hand halo is-ttl" x="160" y="34" data-s="4">4 · scratching</text>')
A('    <text class="hand halo is-fttl" x="160" y="34" data-f="moist">break it: refill the barrier</text>')
A('    <text class="hand halo is-fttl" x="160" y="34" data-f="anti">break it: calm the alarm</text>')
A('    <text class="hand halo is-fttl" x="160" y="34" data-f="cool">break it: blunt the scratch</text>')
notes = [
    ("n1", '<text class="hand halo" x="356" y="64">allergens in</text><text class="hand halo" x="500" y="40">water out</text>'
           '<path class="hand-line" d="M348 58 C340 60 334 64 330 72" marker-end="url(#itch-scratch-head)"/>'),
    ("n2", '<text class="hand halo" x="226" y="252" text-anchor="middle">immune cells</text><text class="hand halo" x="580" y="324" text-anchor="end">inflammatory</text><text class="hand halo" x="580" y="346" text-anchor="end">signals</text>'
           '<path class="hand-line" d="M262 258 C276 266 282 274 286 282" marker-end="url(#itch-scratch-head)"/>'),
    ("n3", '<text class="hand halo" x="582" y="300" text-anchor="end">itch nerve</text><text class="hand halo" x="560" y="426" text-anchor="end">to the brain: “itch!”</text>'
           '<path class="hand-line" d="M540 306 C520 316 504 330 494 346" marker-end="url(#itch-scratch-head)"/>'),
    ("n4", '<text class="hand halo" x="160" y="64">nails scrape it off</text>'),
    ("nm", '<text class="hand halo" x="164" y="64">cream film</text><text class="hand halo" x="500" y="66">blocked</text>'),
    ("na", '<text class="hand halo" x="226" y="252" text-anchor="middle">calmed</text><text class="hand halo" x="580" y="336" text-anchor="end">fewer signals</text>'),
    ("nc", '<text class="hand halo" x="236" y="58" text-anchor="middle">cool compress</text><text class="hand halo" x="466" y="52" text-anchor="end">short nail</text>'),
]
for k, body in notes:
    A(f'    <g class="is-note" data-n="{k}">{body}</g>')
A('    <text class="hand is-nts" x="160" y="432">not to scale</text>')
A('  </g>')
A('</svg>')
SVG = "\n".join(out)

HEAD = '''{{/* Eczema itch-scratch cycle. Generated by tools/gen_itch_scratch.py: edit the generator, not this file.
     data-step 1-4 and data-fix on the <svg> drive assets/css/ex/itch-scratch.css; static/js/ex/itch-scratch.js wires the buttons. */}}
{{ $step := "1" }}
{{ $steps := slice
  (dict "k" "1" "b" "Leaky barrier" "t" `<b>1. The barrier leaks.</b> In eczema the outer layer of skin has gaps. Some people with eczema carry changes in the gene for filaggrin, a protein the skin needs to build this layer. Water escapes out, and irritants and allergens such as pollen get in. <i>So:</i> dry skin is part of the problem, not just a symptom.`)
  (dict "k" "2" "b" "Immune alarm" "t" `<b>2. The immune system sounds the alarm.</b> Immune cells in the skin react to what got in and release inflammatory signals. Small blood vessels widen, so the skin goes red, hot and swollen. <i>So:</i> eczema is inflammation, not just dryness.`)
  (dict "k" "3" "b" "Itch nerves" "t" `<b>3. Itch nerves fire.</b> The inflammatory signals switch on fine itch nerve fibres whose endings reach up into the epidermis. They send an "itch!" message to the brain. <i>So:</i> the itch is real, and it comes from the inflammation.`)
  (dict "k" "4" "b" "Scratching" "t" `<b>4. Scratching breaks the barrier more.</b> Scratching brings a moment of relief, but nails scrape off the outer layer and make the gaps bigger. More gets in, so more inflammation and more itch, and the cycle starts again. <i>So:</i> you can break the cycle at more than one step. Try the buttons below.`)
}}
{{ $fixes := slice
  (dict "k" "moist" "s" "1" "b" "Moisturiser" "t" `<b>Moisturiser refills the barrier.</b> An emollient or ceramide moisturiser fills the gaps in the outer layer, so less water escapes and less gets in. In a review of 77 trials, people who moisturised had milder eczema and fewer flares. <i>So:</i> moisturise generously at least twice a day, even when skin looks clear.`)
  (dict "k" "anti" "s" "2" "b" "Prescribed anti-inflammatory" "t" `<b>Anti-inflammatory treatment calms the alarm.</b> Creams prescribed by a doctor, such as topical steroids, quieten the immune cells, so fewer itch signals are made. Guidelines strongly recommend them for flares. <i>So:</i> if moisturiser alone is not enough, see a doctor, and use what they prescribe exactly as directed.`)
  (dict "k" "cool" "s" "4" "b" "Short nails, cool compress" "t" `<b>Interrupt the scratching.</b> Short nails do less damage when you do scratch, and cooling, such as a cool damp compress, can take the edge off the itch. Itch specialists also teach ways to break the scratching habit. <i>So:</i> these help, but treat the inflammation too: see a doctor if the itch stops you sleeping.`)
}}
<div class="ex__head">
  <p class="ex__title">The eczema itch–scratch cycle</p>
  <p class="ex__lede">Itch leads to scratching, and scratching leads to more itch. Step through the four stages, then see where each treatment breaks the loop.</p>
</div>
'''
TAIL = '''
<div class="ex__controls is-steps" role="group" aria-label="Steps of the cycle">
{{ range $steps }}  <button type="button" class="ex__btn" data-k="{{ .k }}" aria-pressed="{{ eq .k $step }}"><span class="is-num" aria-hidden="true">{{ .k }}</span> {{ .b }}</button>
{{ end }}  <button type="button" class="ex__btn is-next" data-next>Next step <span aria-hidden="true">→</span></button>
</div>
<div class="ex__controls is-fixes" role="group" aria-label="Break the cycle">
  <span class="is-fixlab">Break the cycle:</span>
{{ range $fixes }}  <button type="button" class="ex__btn" data-fix="{{ .k }}" data-s="{{ .s }}" aria-pressed="false">{{ .b }}</button>
{{ end }}</div>
<p class="ex__readout" aria-live="polite">{{ range $steps }}<span data-t="{{ .k }}"{{ if ne .k $step }} hidden{{ end }}>{{ .t | safeHTML }}</span>{{ end }}{{ range $fixes }}<span data-t="{{ .k }}" hidden>{{ .t | safeHTML }}</span>{{ end }}</p>
<figcaption>A simplified drawing of atopic eczema, not to scale. It explains the cycle; it is not treatment advice. See a doctor if your skin is weeping, crusted or painful, if eczema is widespread, or if the itch stops you sleeping.
{{ partial "ex-sources.html" (slice "vansmeden2016" "vanzuuren2017" "sidbury2023"%s) }}</figcaption>
'''
NEW_REFS = ["palmer2006", "mack2018", "weisshaar2019"]

if __name__ == "__main__":
    import sys
    with_new = "--with-new-refs" in sys.argv
    extra = "".join(f' "{k}"' for k in NEW_REFS) if with_new else ""
    p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/itch-scratch.html'
    p.write_text(HEAD + SVG + TAIL % extra)
    print(len(SVG), "bytes of SVG ->", p)
