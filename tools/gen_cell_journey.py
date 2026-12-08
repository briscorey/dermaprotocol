"""Generate layouts/partials/explainers/cell-journey.html: one keratinocyte's trip from the basal layer to a flake.
Run: python3 tools/gen_cell_journey.py   (writes the whole partial; edit texts here, not in the partial)
Geometry (viewBox 600x500): label column x 0-145, drawing x 150-590.
  surface y 70 | dead outer layer 70-150 | granular 150-182 | spinous 182-300 | basal along wave ~322 | dermis to 405
  day ruler y 420-495 (x 40 = day 0, 12.5 units per day, to day 42).
The highlighted cell rises in a clear lane at x ~420; static/js/ex/cell-journey.js moves it with transform only.
Timings: Weinstein & Van Scott 1965 (about 13 days living layers + 13-14 days outer layer = 26-27 days),
Grove & Kligman 1983 (outer layer ~20 days in young adults, >10 days longer in older adults)."""
import math, random, pathlib, json, html

R = random.Random(11)
X0, X1 = 150, 590
LANE = 420
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def wave(x): return 322 + 11 * math.sin(math.pi * (x - 150) / 62 + 0.6)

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
    g = lambda v: str(round(v))
    d = [f"M{g(pts[0][0])} {g(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{g(c1[0])} {g(c1[1])} {g(c2[0])} {g(c2[1])} {g(p2[0])} {g(p2[1])}")
    return "".join(d) + "Z"

def in_lane(x, half=26): return LANE - half < x < LANE + half

# ---------- stage model (shared with the JS through data-cj) ----------
# b = [end of basal, end of spinous, cornification day, last day in the outer layer, gone]
MODES = {
    "young": {"b": [2, 10, 14, 27, 30], "n": "age 20–30"},
    "older": {"b": [3, 13, 18, 37, 40], "n": "over 50"},
    "ret":   {"b": [1.5, 7.5, 10.5, 21, 24], "n": "with a retinoid (illustrative)"},
    "aha":   {"b": [2, 10, 14, 21, 24], "n": "with an AHA (illustrative)"},
}
# y positions of the cell (centre) at each stage boundary, lane x
Y = {"basal": 318, "sp0": 296, "sp1": 198, "gr0": 178, "gr1": 160, "sc0": 143, "sc1": 77, "out": 36}
STAGES = [  # key, colour family, readout (bold first clause, then So:)
    ("born", "supplement", "<b>A new cell is born in the basal layer.</b> At the bottom of the epidermis a stem cell divides. One daughter stays put to divide again; the other starts the trip up. <i>So:</i> the skin you see today started down here about a month ago."),
    ("rise", "barrier", "<b>Rising through the spinous layer.</b> Newer cells push it up. It fills with keratin, the tough protein in hair and nails, and grips its neighbours with tiny rivets that look like spines under a microscope. <i>So:</i> these living layers are where retinoids and niacinamide do their work."),
    ("gran", "retinoid", "<b>Packing the barrier kit.</b> In the granular layer it flattens and fills with granules: proteins that will become natural moisturising factor, and little parcels of fat it will squirt out as the \"mortar\" between dead cells. <i>So:</i> your barrier fats are made by your own cells; a ceramide cream only tops them up."),
    ("die", "antioxidant", "<b>It dies on purpose.</b> Its nucleus and other contents break down and it becomes a flat, tough bag of keratin called a corneocyte. <i>So:</i> the skin barrier is made of dead cells. That is normal, not damage."),
    ("brick", "antioxidant", "<b>A brick in the wall.</b> For about two to three weeks it rises through the dead outer layer, riveted to its neighbours and wrapped in fatty mortar. This layer keeps water in and most things out. <i>So:</i> if harsh scrubs or too much acid damage it, it takes weeks to fully replace."),
    ("shed", "exfoliant", "<b>Gone, one flake at a time.</b> Enzymes cut the last rivets and it flakes off, too small to see. <i>So:</i> an exfoliant only speeds up this last step. Results need a few full trips, which is why most products take 4 to 12 weeks to show."),
    ("gone", "exfoliant", "<b>This cell is long gone.</b> The cells now at the surface were born after it, and new ones are still starting at the bottom, every day. <i>So:</i> keep going: skin is always rebuilding, which is why consistency beats strength."),
]
MODE_NOTES = {
    "young": "In young adults the whole trip takes roughly 4 weeks (estimates vary, up to about 8): about 2 in the living layers and 2 to 3 in the dead outer layer.",
    "older": "After about 50 it slows down: in one study the outer-layer part alone took more than 10 days longer than in young adults. So older skin can look duller and results take longer.",
    "ret": "A retinoid makes basal cells divide faster and loosens the bonds between dead cells, so the trip speeds up (timing here is illustrative, not measured). The flaking some people get in the first weeks is this change showing.",
    "aha": "An AHA (like glycolic acid) loosens the rivets between dead cells near the surface, so they shed sooner (timing here is illustrative). It does not change how fast new cells are made at the bottom.",
}

out = []
A = out.append
A('{{/* Cell journey: one keratinocyte from birth to flake. GENERATED by tools/gen_cell_journey.py - edit there. */}}')
A('{{ $map := dict "retinol" "ret" "retinal" "ret" "tretinoin" "ret" "adapalene" "ret" "retinol-vs-tretinoin" "ret" "retinal-vs-retinol" "ret" "retinol-beginners-guide" "ret" "glycolic-acid" "aha" "lactic-acid" "aha" "mandelic-acid" "aha" }}')
A('{{ $k := index $map (.focus | default "") | default "young" }}')
A('<div class="ex__head">')
A('  <p class="ex__title">A skin cell\'s 4-week journey</p>')
A('  <p class="ex__lede">Every cell on your face started at the bottom of the epidermis roughly a month or more ago. Drag the slider or press play to follow one of them up.</p>')
A('</div>')
A('<svg viewBox="0 0 600 500" role="img" aria-labelledby="cell-journey-t cell-journey-d" class="cj-svg" data-cj-svg data-mode="{{ $k }}" data-stage="die" data-cj=\'' + json.dumps({"modes": {k: v["b"] for k, v in MODES.items()}, "y": Y, "notes": {k: v["n"] for k, v in MODES.items()}}, separators=(',', ':')) + '\'>')
A('  <title id="cell-journey-t">One skin cell rising from the basal layer to the surface over about four weeks</title>')
A('  <desc id="cell-journey-d">A hand-drawn cross-section of the epidermis. At the bottom, a wavy basal layer of upright cells sits on the dermis, which has collagen and small blood vessels. Above it, rounded spinous cells, then a thin granular layer of flattened cells full of dark granules, then the dead outer layer drawn as flat bricks with fatty mortar between them, with a few flakes lifting off the surface. One brightly coloured cell is followed on its way up: it is born from a stem cell in the basal layer, rises and fills with keratin, flattens and fills with granules, loses its nucleus to become a flat dead brick, rises through the outer layer and finally flakes off. A faint dashed path and ghost outlines show the whole route. Below, a day ruler from 0 to 42 days shows coloured bands for each stage: about 28 days in total for young adults, longer after 50. Not to scale.</desc>')
A('  <defs><clipPath id="cell-journey-clip"><rect x="150" y="0" width="440" height="405" rx="6"/></clipPath>'
  '<marker id="cell-journey-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="cj-ah"/></marker></defs>')

# ---------- static tissue ----------
A('  <g clip-path="url(#cell-journey-clip)" aria-hidden="true">')
A('    <rect class="cj-air" x="150" y="0" width="440" height="72"/>')
A('   <g class="wash">')
A('    <rect class="cj-derm" x="150" y="300" width="440" height="110"/>')
A('   </g>')
A('   <g class="ink">')
# dermis: papillary band + collagen + capillary loops into the papillae (wave minima = dermis reaching up)
for i, y in enumerate([372, 392]):
    pts = [(x, y + 5 * math.sin(x / 29 + i * 1.9) + R.uniform(-1, 1)) for x in range(140, 601, 30)]
    A(f'    <path class="cj-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
for (cx, cy, rot) in [(232, 360, .12), (515, 356, -.15)]:
    A(f'    <g class="cj-fb"><path d="{blob(cx, cy, 17, 5, 10, .1, rot)}"/><ellipse class="cj-nuc" cx="{cx}" cy="{cy}" rx="3.6" ry="2.2" transform="rotate({f(math.degrees(rot))} {cx} {cy})"/></g>')
# find wave minima (papillae tips)
xs = list(range(150, 591))
tips = [x for x in xs[1:-1] if wave(x) < wave(x - 1) and wave(x) <= wave(x + 1)]
for px in tips:
    if in_lane(px, 30): continue
    top = wave(px) + 9
    A(f'    <path class="cj-cap" d="M{px-8} 386 C{px-10} 360 {px-7} {f(top+7)} {px} {f(top)} C{px+7} {f(top+7)} {px+10} 360 {px+8} 386"/>')
# living epidermis fill (surface of granular layer down to the wave)
wl = [(x, wave(x)) for x in range(X1, X0 - 1, -10)]
epi = f"M150 150 H{X1} V{f(wave(X1))} {smooth(wl)} Z"
A(f'    <path class="cj-epi" d="{epi}"/>')
# basal cells: columnar along the wave
x = 157
while x < 588:
    if not in_lane(x, 14):
        y = wave(x) - 11
        ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
        A(f'    <g transform="rotate({f(ang)} {x} {f(y)})"><ellipse class="cj-kb" cx="{x}" cy="{f(y)}" rx="7" ry="11.5"/><ellipse class="cj-nuc" cx="{x}" cy="{f(y + 1)}" rx="3.4" ry="5"/></g>')
    x += 16
# melanocyte with dendrites (anatomy context) at x 236
mx = 236; my = wave(mx) - 12
A(f'    <path class="cj-den" d="M{mx} {f(my)} C{mx-8} {f(my-14)} {mx-16} {f(my-20)} {mx-24} {f(my-28)} M{mx} {f(my)} C{mx+3} {f(my-14)} {mx+4} {f(my-22)} {mx+1} {f(my-34)} M{mx} {f(my)} C{mx+10} {f(my-9)} {mx+18} {f(my-15)} {mx+27} {f(my-20)}"/>')
A(f'    <path class="cj-mel" d="{blob(mx, my, 8.5, 6.5, 8, .1)}"/>')
# spinous cells: polygonal rows (merged into single paths to keep the SVG small)
ks, dots, gdots = [], [], []
for row, yy in enumerate([284, 259, 234, 209]):
    x = 162 + (row % 2) * 16 + R.uniform(-3, 3)
    while x < 590:
        if not in_lane(x, 30) and yy + 12 < wave(x) - 18:
            ks.append(blob(x, yy + R.uniform(-1.5, 1.5), 15, 11, 7, .14, R.uniform(-.25, .25)))
            dots.append(f"M{round(x + R.uniform(-1.5, 1.5))} {round(yy + R.uniform(-1, 1))}h0")
        x += 32 + R.uniform(-2, 2)
A(f'    <path class="cj-ks" d="{"".join(ks)}"/>')
A(f'    <path class="cj-dotnuc" d="{"".join(dots)}"/>')
# granular cells: flattened, with keratohyalin granules
kg = []
for row, yy in enumerate([174, 160]):
    x = 166 + row * 18
    while x < 590:
        if not in_lane(x, 32):
            kg.append(blob(x, yy, 19, 5.6, 8, .1, R.uniform(-.06, .06)))
            for _ in range(4):
                gdots.append(f"M{f(x + R.uniform(-12, 12))} {f(yy + R.uniform(-1.6, 1.6))}h0")
        x += 40 + R.uniform(-2, 2)
A(f'    <path class="cj-kg" d="{"".join(kg)}"/>')
A(f'    <path class="cj-gdot" d="{"".join(gdots)}"/>')
# dead outer layer: lipid mortar + staggered bricks
A('    <rect class="cj-lipid" x="150" y="71" width="440" height="80"/>')
for r_i, y in enumerate([74, 87, 100, 113, 126, 139]):
    x = 150 - (r_i % 2) * 24 + R.uniform(-3, 3)
    while x < 592:
        w = R.uniform(40, 52)
        if not (LANE - 30 < x + w and x < LANE + 30):
            A(f'    <rect class="cj-brick" x="{f(x)}" y="{f(y + R.uniform(-.6, .6))}" width="{f(w)}" height="10" rx="4"/>')
        x += w + R.uniform(3, 5)
# loose flakes at the surface (away from the lane)
A('   </g>')
A('   <g class="cj-flakes">')
for (bx, by, rot) in [(312, 60, -6), (500, 58, 5), (548, 64, -3)]:
    A(f'    <rect class="cj-brick" x="{bx}" y="{by}" width="40" height="8" rx="3.5" transform="rotate({rot} {bx+20} {by+4})"/>')
A('   </g>')
# AHA: loosened top rows (shown only in aha mode); retinoid: purple molecules in living layers
A('   <g class="cj-aha">')
for (bx, by, rot) in [(286, 64, -9), (338, 66, 7), (466, 64, 8), (516, 70, -6), (552, 62, 5)]:
    A(f'    <rect class="cj-brick cj-loose" x="{bx}" y="{by}" width="40" height="9" rx="4" transform="rotate({rot} {bx+20} {by+4})"/>')
for (dx, dy) in [(300, 50), (352, 54), (476, 50), (530, 54), (574, 48)]:
    A(f'    <circle class="cj-acid" cx="{dx}" cy="{dy}" r="4"/>')
A('   </g>')
A('   <g class="cj-ret">')
for (dx, dy) in [(176, 196), (262, 222), (322, 248), (352, 290), (488, 205), (540, 238), (566, 280), (500, 296), (300, 184), (205, 270)]:
    A(f'    <circle class="cj-rmol" cx="{dx}" cy="{dy}" r="3.6"/>')
A('   </g>')
A('    <path class="cj-surface" d="M150 71 H590"/>')
A('  </g>')

# ---------- "you are here" layer washes (driven by data-stage) ----------
A('  <g class="cj-hls" clip-path="url(#cell-journey-clip)" aria-hidden="true">')
A(f'    <path class="cj-L" data-l="born" d="M150 {f(wave(150) - 26)} ' + " ".join(f"L{x} {f(wave(x) - 26)}" for x in range(160, 591, 10)) + f' L590 {f(wave(590) + 3)} ' + " ".join(f"L{x} {f(wave(x) + 3)}" for x in range(580, 149, -10)) + 'Z"/>')
A(f'    <path class="cj-L" data-l="rise" d="M150 182 H590 V{f(wave(590) - 24)} ' + " ".join(f"L{x} {f(wave(x) - 24)}" for x in range(580, 149, -10)) + 'Z"/>')
A('    <rect class="cj-L" data-l="gran" x="150" y="151" width="440" height="31"/>')
A('    <rect class="cj-L" data-l="brick" x="150" y="71" width="440" height="80"/>')
A('    <rect class="cj-L" data-l="shed" x="150" y="0" width="440" height="84"/>')
A('  </g>')
# ---------- route: dashed path + ghost outlines ----------
A('  <g class="cj-route" aria-hidden="true">')
for gy in [284, 259, 234, 209]:
    A(f'    <path class="cj-ghost" d="{blob(LANE + R.uniform(-3, 3), gy, 15, 11, 7, .12)}"/>')
for gy in [174, 160]:
    A(f'    <path class="cj-ghost" d="{blob(LANE, gy, 19, 5.6, 8, .1)}"/>')
for gy in [74, 87, 100, 113, 126, 139]:
    A(f'    <rect class="cj-ghost" x="{LANE - 22}" y="{gy}" width="44" height="10" rx="4"/>')
A(f'    <path class="cj-trail" d="M{LANE} 304 C{LANE-6} 260 {LANE+6} 220 {LANE} 180 S{LANE-4} 110 {LANE} 80 C{LANE+4} 60 {LANE+16} 44 {LANE+34} 30" marker-end="url(#cell-journey-head)"/>')
A('  </g>')

# ---------- the stem cell (stays) and the travelling cell ----------
by = Y["basal"]
A('  <g class="cj-stem" aria-hidden="true">')
A(f'    <ellipse cx="{LANE-9}" cy="{by+2}" rx="7.5" ry="12"/><ellipse class="cj-hnuc" cx="{LANE-9}" cy="{by+3}" rx="3.6" ry="5.4"/>')
A('  </g>')

def spines(rx, ry, n=12):
    s = []
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n
        x1, y1 = (rx - 1) * math.cos(a), (ry - 1) * math.sin(a)
        x2, y2 = (rx + 4) * math.cos(a), (ry + 4) * math.sin(a)
        s.append(f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}")
    return "".join(s)

A(f'  <g class="cj-cell" data-cj-cell aria-hidden="true" style="transform:translate({LANE}px,{Y["sc0"] - 2}px)">')
A('   <g class="cj-cell-in" data-cj-rot><g transform="scale(1.3)">')
A('    <ellipse class="cj-glow breathe" cx="0" cy="0" rx="26" ry="20"/>')
A('    <g class="cj-sh cj-sh-basal"><ellipse class="cj-hb" cx="0" cy="0" rx="8" ry="12.5"/><ellipse class="cj-hnuc" cx="0" cy="1" rx="4" ry="5.8"/></g>')
A(f'    <g class="cj-sh cj-sh-sp"><path class="cj-spine" d="{spines(15, 11)}"/><path class="cj-hb" d="{blob(0, 0, 15, 11, 7, .1)}"/><circle class="cj-hnuc" cx="0" cy="0" r="4.2"/></g>')
gr = "".join(f'<circle class="cj-hgran" cx="{f(gx)}" cy="{f(gy)}" r="1.7"/>' for gx, gy in [(-14, -1), (-9, 2), (-4, -2), (6, 2), (11, -1), (15, 1)])
A(f'    <g class="cj-sh cj-sh-gr"><path class="cj-hb" d="{blob(0, 0, 21, 6.4, 8, .08)}"/><ellipse class="cj-hnuc" cx="1" cy="0" rx="3.6" ry="2.4"/>{gr}</g>')
A('    <g class="cj-sh cj-sh-br"><rect class="cj-hb" x="-23" y="-5.5" width="46" height="11" rx="4.5"/><path class="cj-ker" d="M-17 -1.5H15M-15 2H17"/><circle class="cj-ghostnuc" cx="1" cy="0" r="3.4"/></g>')
A('   </g></g>')
A('  </g>')

# ---------- labels ----------
A('  <g class="cj-lab" aria-hidden="true">')
labs = [  # main, sub, y, leader y, narrow lines, stage
    ("Dead outer layer", "stratum corneum", 100, 104, ["Dead", "layer"], "brick"),
    ("Granular layer", None, 172, 167, ["Granular"], "gran"),
    ("Spinous layer", None, 240, 236, ["Spinous"], "rise"),
    ("Basal layer", "where cells are born", 316, 318, ["Basal"], "born"),
    ("Dermis", None, 384, 380, ["Dermis"], None),
]
for main, sub, y, ty, nl, st in labs:
    if st:
        A(f'    <path class="cj-sw lab-wide" data-l="{st}" d="M3 {y - 13} C30 {y - 16} 70 {y - 12} 104 {y - 14} L105 {y + 5} C70 {y + 3} 30 {y + 6} 2 {y + 4}Z"/>')
        A(f'    <path class="cj-sw lab-narrow" data-l="{st}" d="M1 {ty - 10 - (len(nl) - 1) * 13} H130 V{ty + 14 + (len(nl) - 1) * 13} H1Z"/>')
    A('    <g class="lab-wide">')
    A(f'    <text class="lab" x="6" y="{y}">{main.split(" ")[0]}</text>')
    rest = " ".join(main.split(" ")[1:])
    if rest:
        A(f'    <text class="lab" x="6" y="{y + 19}">{rest}</text>')
        if sub: A(f'    <text class="lab-sub" x="6" y="{y + 36}">{sub}</text>')
    elif sub:
        A(f'    <text class="lab-sub" x="6" y="{y + 19}">{sub}</text>')
    A('    </g>')
    y0 = ty + 8 - (len(nl) - 1) * 13
    A('    <text class="lab lab-narrow" x="4" y="{}">{}</text>'.format(y0, "".join(f'<tspan x="4" dy="{0 if i == 0 else 26}">{l}</tspan>' for i, l in enumerate(nl))))
    A(f'    <path class="leader" d="M{128 if main != "Dermis" else 76} {ty} H156"/>')
A(f'    <text class="hand halo cj-note-stem" x="{LANE-14}" y="{by+38}" text-anchor="end">stem cell stays</text>')
A(f'    <text class="hand halo" x="{LANE+40}" y="30">flakes off</text>')
A('    <text class="hand cj-nts" x="586" y="398" text-anchor="end">not to scale</text>')
A('    <text class="hand cj-daybig" x="162" y="46" data-cj-daytxt>Day 14</text>')
A('    <text class="hand cj-mode" x="164" y="64" data-cj-modetxt>age 20–30</text>')
A('  </g>')

# ---------- day ruler ----------
RX0, RS = 40, 12.5
def rx(d): return RX0 + d * RS
A('  <g class="cj-ruler" aria-hidden="true">')
b = MODES["young"]["b"]
segs = [(0, b[0], "supplement"), (b[0], b[1], "barrier"), (b[1], b[2], "retinoid"), (b[2], b[3], "antioxidant"), (b[3], b[4], "exfoliant")]
for i, (a, e, fam) in enumerate(segs):
    A(f'    <rect class="cj-band cj-f-{fam}" data-cj-band="{i}" x="{f(rx(a))}" y="430" width="{f(rx(e) - rx(a))}" height="16" rx="3"/>')
A(f'    <path class="cj-axis" d="M{RX0} 452 H{f(rx(42) + 6)}"/>')
ticks = []
for d in range(0, 43):
    h = 10 if d % 7 == 0 else 4
    ticks.append(f"M{f(rx(d))} 452v{h}")
A(f'    <path class="cj-tick" d="{"".join(ticks)}"/>')
for d in range(0, 43, 7):
    A(f'    <text class="cj-tl" x="{f(rx(d))}" y="480" text-anchor="middle">{d}</text>')
A(f'    <text class="hand cj-tw" x="{f(rx(42) + 6)}" y="497" text-anchor="end">days</text>')
A(f'    <text class="hand cj-tw cj-wk" x="{f(rx(3.5))}" y="497" text-anchor="middle">week 1</text>')
A(f'    <text class="hand cj-tw cj-wk" x="{f(rx(24.5))}" y="497" text-anchor="middle">week 4</text>')
A(f'    <g class="cj-mk" data-cj-mk style="transform:translateX({f(rx(14))}px)"><path d="M0 424V462"/><path class="cj-mk-h" d="M-6 418H6L0 427Z"/></g>')
A('  </g>')
A('</svg>')

# ---------- controls ----------
A('<div class="ex__controls" role="group" aria-label="Whose skin?">')
for k, lab in [("young", "Age 20–30"), ("older", "Over 50"), ("ret", "With a retinoid"), ("aha", "With an AHA")]:
    A(f'  <button type="button" class="ex__btn" data-cj-mode="{k}" aria-pressed="{{{{ eq $k "{k}" }}}}">{lab}</button>')
A('</div>')
A('<div class="cj-play">')
A('  <button type="button" class="ex__btn" data-cj-play aria-pressed="false">Play</button>')
A('  <label class="cj-rl"><span>Day <b data-cj-day>14</b></span><input type="range" class="ex__range" min="0" max="42" step="1" value="14" data-cj-range aria-label="Day of the cell\'s journey"></label>')
A('</div>')
A('<p class="ex__readout" aria-live="polite" data-cj-out>')
for key, fam, t in STAGES:
    A(f'  <span data-cj-t="{key}"{"" if key == "die" else " hidden"}>{t}</span>')
for k, t in MODE_NOTES.items():
    A(f'  {{{{ if eq $k "{k}" }}}}<span class="cj-mnote" data-cj-n="{k}">{t}</span>{{{{ else }}}}<span class="cj-mnote" data-cj-n="{k}" hidden>{t}</span>{{{{ end }}}}')
A('</p>')
A('<figcaption>Not to scale. The 4-week figure is an average from classic measurements: about 2 weeks through the living layers and 2 to 3 weeks through the dead outer layer, longer after 50. A later modelling estimate puts the whole trip nearer 8 weeks, so treat 4 weeks as a ballpark, not a fixed number. The retinoid and AHA timings are illustrative: both speed shedding, but nobody has measured one tidy number. Because each full trip takes about a month, give a new routine at least 4 to 12 weeks before judging it.')
# New reference keys (proposed in the handoff): rerun with --with-new-refs once they are in data/references.yaml
import sys
NEW_REFS = "--with-new-refs" in sys.argv
ALL_REFS = ['weinstein1965', 'hoath2003', 'grove1983', 'eckhart2013', 'vanscott1984', 'mukherjee2006', 'tang2018']
NEW_KEYS = ['weinstein1965', 'grove1983', 'eckhart2013', 'vanscott1984']
refs = ALL_REFS if NEW_REFS else [k for k in ALL_REFS if k not in NEW_KEYS]
if not NEW_REFS:
    A('{{/* When ' + ", ".join(NEW_KEYS) + ' are added to data/references.yaml, rerun this generator with --with-new-refs (or add them to the slice below). */}}')
A('{{ partial "ex-sources.html" (slice ' + " ".join(f'"{k}"' for k in refs) + ') }}</figcaption>')

doc = "\n".join(out) + "\n"
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/cell-journey.html'
p.write_text(doc)
svg = doc[doc.index('<svg'):doc.index('</svg>') + 6]
print(len(svg), "bytes of SVG,", len(doc), "bytes total")
