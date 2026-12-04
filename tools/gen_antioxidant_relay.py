"""Generate the organic SVG for layouts/partials/explainers/antioxidant-relay.html (replaces the <svg>...</svg> block).
The scene is a zoomed-in patch of a skin-cell membrane: watery outside (top), a curved lipid bilayer, watery inside (bottom).
The radical's unpaired electron is drawn as a glowing "hot potato" (.ar-pot) that is passed along:
radical -> lipid tails (chain reaction) -> vitamin E (in the membrane) -> vitamin C (in the water).
Hooks: figure[data-step] (set by static/js/ex/antioxidant-relay.js), .ar-g[data-on] groups highlighted per step,
.ar-l1..3 (lipids that turn into radicals), .ar-eused, .ar-cused, .ar-pot, .ar-spf, .ar-bars, .ar-bottle."""
import math, random, re, pathlib

R = random.Random(5)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def mid(x): return 228 + 10 * math.sin(x / 95)        # membrane centre line
UP, LO = 46, 46                                       # head distance above / below the centre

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
def line(points): return f"M{f(points[0][0])} {f(points[0][1])} " + smooth(points)

def blob(cx, cy, rx, ry, n=8, jit=.12, rot=0):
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

def poly(cx, cy, r, n, rot=0, jit=.06):
    """Hand-drawn ring (hexagon/pentagon) for a molecule."""
    pts = []
    for i in range(n):
        a = rot + 2 * math.pi * i / n
        k = 1 + R.uniform(-jit, jit)
        pts.append((cx + r * k * math.cos(a), cy + r * k * math.sin(a)))
    return "M" + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"

def sine(x0, y0, x1, y1, lam, amp):
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L
    n = int(L / (lam / 6)); pts = []
    for i in range(n + 1):
        t = L * i / n; o = amp * math.sin(2 * math.pi * t / lam)
        pts.append((x0 + ux * t - uy * o, y0 + uy * t + ux * o))
    return line(pts)

L1, L2, L3 = 150, 192, 234       # lipids (lower leaflet) that the radical chain runs through
EX, CX, CY = 318, 330, 352       # vitamin E (lower leaflet, head at the inner surface), vitamin C (watery inside)
def lo_head(x): return mid(x) + LO
def tail_pts(x, side, k=0):
    """Two wavy fatty tails from a head toward the membrane centre. side=-1 upper leaflet, +1 lower."""
    hy = mid(x) + side * (UP if side < 0 else LO)
    out = []
    for dx in (-3.2, 3.2):
        pts = []
        for i in range(5):
            t = i / 4
            y = hy - side * (8 + 34 * t)
            xx = x + dx + 1.6 * math.sin(t * 9 + dx + k)
            if k and dx > 0 and 0.4 < t < 0.8: xx += 3.5 * side * -1  # a kink: an unsaturated tail
            pts.append((xx, y))
        out.append(line(pts))
    return " ".join(out)

out = []
A = out.append
A('<svg viewBox="0 0 600 540" role="img" aria-labelledby="antioxidant-relay-t antioxidant-relay-d">')
A('  <title id="antioxidant-relay-t">Vitamin E and vitamin C passing a radical along inside a cell membrane</title>')
A('  <desc id="antioxidant-relay-d">A hand-drawn, zoomed-in patch of a skin cell. At the top is the watery space outside the cell, in the middle a curved fatty membrane made of two rows of lipid molecules with wavy tails, and at the bottom the watery inside of the cell. A wavy UV ray from the sun hits the membrane and makes a radical, drawn as a red spark carrying a glowing dot, its unpaired electron, like a hot potato. Without help the hot potato jumps from one lipid tail to the next, turning each red: a chain reaction. Vitamin E, a ring with a long fatty tail sitting in the membrane, catches it and turns orange because it is used up. Vitamin C, a ring in the watery inside, takes the hot potato from vitamin E, so vitamin E is restored. Below, bars show protection in pig skin: vitamins C plus E about 4-fold, and with ferulic acid added about 8-fold. A serum bottle on the right holds the antioxidants and turns yellow, then brown, as it oxidises. In the sunscreen step a creamy sunscreen film at the top stops most of the UV before it reaches the cell. Not to scale.</desc>')
A('  <defs>'
  '<marker id="antioxidant-relay-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="ar-ah"/></marker>'
  '<radialGradient id="antioxidant-relay-glow"><stop offset="0" class="ar-gs"/><stop offset=".45" class="ar-gs"/><stop offset="1" class="ar-gs ar-g0"/></radialGradient>'
  '</defs>')

# ---------- water and membrane (static) ----------
A('  <g class="ar-cell" aria-hidden="true">')
top = [(x, mid(x) - UP - 10) for x in range(0, 601, 30)]
bot = [(x, mid(x) + LO + 10) for x in range(600, -1, -30)]
A('   <g class="wash">')
A(f'    <path class="ar-water ar-out" d="M0 96 H600 V{f(top[-1][1])} ' + " ".join(f"L{f(x)} {f(y)}" for x, y in reversed(top)) + 'Z"/>')
A(f'    <path class="ar-water ar-in" d="M0 388 H600 V{f(bot[0][1])} ' + " ".join(f"L{f(x)} {f(y)}" for x, y in bot) + 'Z"/>')
A(f'    <path class="ar-core" d="M{f(top[0][0])} {f(top[0][1])} ' + smooth(top) + f' L{f(bot[0][0])} {f(bot[0][1])} ' + smooth(bot) + 'Z"/>')
A('   </g>')
# ripples in the water
A('   <g class="ar-ripple">')
for (x, y) in [(40, 122), (250, 112), (440, 132), (90, 362), (470, 372), (210, 378)]:
    A(f'    <path d="M{x} {y} q8 -5 16 0 t16 0"/>')
A('   </g>')
A('   <g class="ink">')
# lipid symbols: a head with two tails, 3 variants, flipped for the lower leaflet
skip = {L1, L2, L3, EX}
for side in (-1, 1):
    x = 6 + (0 if side < 0 else 11)
    while x < 600:
        xi = round(x)
        if side > 0 and any(abs(xi - s) < (24 if s == EX else 12) for s in skip):
            x += 21; continue
        hy = mid(xi) + side * (UP if side < 0 else LO)
        A(f'    <path class="ar-tail" d="{tail_pts(xi, side, k=(1 if R.random() < .3 else 0))}"/>')
        A(f'    <path class="ar-head" d="{blob(xi, hy + R.uniform(-2, 2), 8.4, 7.6, 6, .12)}"/>')
        x += 21 + R.uniform(-1.5, 1.5)
# a membrane protein channel (anatomy, not part of the story)
A(f'    <path class="ar-prot" d="{blob(512, mid(512), 20, 60, 10, .08)}"/>')
A(f'    <path class="ar-protl" d="M500 {f(mid(512)-40)} C506 {f(mid(512)-10)} 498 {f(mid(512)+12)} 504 {f(mid(512)+42)} M523 {f(mid(512)-42)} C517 {f(mid(512)-12)} 526 {f(mid(512)+12)} 520 {f(mid(512)+40)}"/>')
A('   </g>')
# the three lipids the chain runs through (drawn separately so they can turn red)
for i, x in enumerate((L1, L2, L3), 1):
    hy = lo_head(x)
    A(f'    <g class="ar-lip ar-l{i}"><path class="ar-tail" d="{tail_pts(x, 1, k=1)}"/><path class="ar-tail ar-hurt" d="{tail_pts(x, 1, k=1)}"/>'
      f'<path class="ar-head" d="{blob(x, hy, 8.4, 7.6, 7, .1)}"/><path class="ar-head ar-hurt" d="{blob(x, hy, 8.4, 7.6, 7, .1)}"/></g>')
A('  </g>')

# ---------- UV coming in, and the sunscreen film (step 5) ----------
A('  <g class="ar-g ar-uv" data-on="1 2 3 5" aria-hidden="true">')
A('    <circle class="ar-sunglow" cx="44" cy="40" r="44"/>')
A(f'    <path class="ar-sun" d="{blob(44, 40, 18, 18, 9, .05)}"/>')
A('    <path class="ar-rays" d="' + " ".join(f"M{f(44+24*math.cos(a))} {f(40+24*math.sin(a))} L{f(44+(31 + 4*(i%2))*math.cos(a))} {f(40+(31 + 4*(i%2))*math.sin(a))}" for i, a in enumerate([2*math.pi*k/10 + .2 for k in range(10)])) + '"/>')
A(f'    <path class="ar-wave ar-wbase" d="{sine(72, 62, L1 - 4, mid(L1) - 6, 18, 6)}"/><path class="ar-wave ar-wpk" pathLength="100" d="{sine(72, 62, L1 - 4, mid(L1) - 6, 18, 6)}"/>')
A('    <text class="lab halo ar-uvl" x="84" y="40">UV</text>')
A('  </g>')
A('  <g class="ar-g ar-spf" data-on="5" aria-hidden="true">')
fp = [(x, 84 + 1.8 * math.sin(x / 19)) for x in range(0, 601, 25)]
A(f'    <path class="ar-film" d="M0 98 V{f(fp[0][1])} ' + smooth(fp) + ' V98Z"/>')
A(f'    <path class="ar-wave ar-bounce" d="{sine(104, 78, 150, 36, 18, 5)}"/>')
A('    <text class="lab halo ar-spft" x="590" y="70" text-anchor="end">sunscreen blocks most UV</text>')
A('  </g>')

# ---------- the radical (spark) and the hot potato ----------
A('  <g class="ar-g ar-radg" data-on="1 2" aria-hidden="true">')
rs = []
for i in range(16):
    a = 2 * math.pi * i / 16; r = 15 if i % 2 == 0 else 6.5
    rs.append((L1 + 4 + r * math.cos(a), mid(L1) - 14 + r * math.sin(a)))
A('    <path class="ar-star" d="M' + " L".join(f"{f(x)} {f(y)}" for x, y in rs) + 'Z"/>')
A(f'    <text class="lab halo" x="{L1 + 26}" y="{f(mid(L1) - 30)}">radical</text>')
A('  </g>')

# ---------- vitamin E in the membrane, vitamin C in the water ----------
eh = lo_head(EX) - 2
A('  <g class="ar-g ar-e" data-on="2 3" aria-hidden="true">')
etail = [(EX + 2, eh - 14)] + [(EX + 4 * math.sin(i * 1.3), eh - 14 - 9 * i) for i in range(1, 7)]
A(f'    <path class="ar-etail" d="{line(etail)}"/>')
A(f'    <path class="ar-ring ar-efresh" d="{poly(EX, eh, 15, 6, .52)}"/>')
A(f'    <path class="ar-ring ar-eox" d="{poly(EX, eh, 15, 6, .52)}"/>')
A(f'    <path class="ar-ring2" d="{poly(EX - 13, eh + 7.5, 10, 6, .52)}"/>')
A(f'    <text class="ar-tt" x="{EX}" y="{f(eh + 7)}" text-anchor="middle">E</text>')
A('  </g>')
A('  <g class="ar-g ar-c" data-on="3" aria-hidden="true">')
A(f'    <path class="ar-ring ar-cfresh" d="{poly(CX, CY, 17, 5, -math.pi/2)}"/>')
A(f'    <path class="ar-ring ar-cused" d="{poly(CX, CY, 17, 5, -math.pi/2)}"/>')
A(f'    <path class="ar-ctail" d="M{CX+15} {CY+6} c8 4 12 0 18 5 m-6 -4 l4 -8"/>')
A(f'    <text class="ar-tt" x="{CX}" y="{CY + 8}" text-anchor="middle">C</text>')
A(f'    <path class="ar-arc" d="M{CX + 22} {CY - 12} C{CX + 50} {CY - 40} {EX + 44} {f(eh + 2)} {EX + 20} {f(eh - 4)}" marker-end="url(#antioxidant-relay-head)"/>')
A(f'    <text class="hand halo ar-restore" x="{CX + 58}" y="{CY - 18}">C restores E</text>')
A('  </g>')
A('  <g class="ar-names">')
A(f'    <text class="lab halo ar-nm" x="{EX + 26}" y="{f(eh + 30)}">vitamin E</text>')
A(f'    <text class="lab halo ar-nm" x="{CX + 26}" y="{CY + 30}">vitamin C</text>')
A('    <text class="ar-zone halo" x="590" y="128" text-anchor="end">watery</text>')
A('    <text class="ar-zone halo" x="590" y="222" text-anchor="end">membrane</text>')
A('    <text class="ar-zone halo" x="590" y="244" text-anchor="end">(fatty)</text>')
A('    <text class="ar-zone halo" x="590" y="378" text-anchor="end">watery</text>')
A('    <text class="hand ar-zoom" x="590" y="30" text-anchor="end">one skin-cell membrane, zoomed in</text>')
A('    <text class="hand halo ar-chain" x="126" y="318">chain reaction</text>')
A('  </g>')

A(f'  <g class="ar-pot" aria-hidden="true"><circle class="ar-potglow" cx="0" cy="0" r="15"/><circle class="ar-potdot" cx="0" cy="0" r="5.5"/></g>')

# ---------- bars: protection in pig skin ----------
A('  <g class="ar-g ar-bars" data-on="3 4">')
A('    <text class="lab" x="20" y="420">Protection in pig skin</text>')
A('    <text class="ar-bl" x="20" y="458">C + E</text>')
def rough_bar(x, y, w, h):
    return (f"M{x} {y+1} C{x+w*.3} {y-1} {x+w*.7} {y+1.5} {x+w} {y} L{x+w+1} {y+h} C{x+w*.6} {y+h+1.5} {x+w*.3} {y+h-1} {x-1} {y+h+.5}Z")
A(f'    <path class="ar-bar ar-b1" d="{rough_bar(130, 438, 140, 28)}"/>')
A('    <path class="ar-hatch" d="' + " ".join(f"M{x} 466 L{x+10} 438" for x in range(134, 268, 12)) + '"/>')
A('    <text class="ar-bl" x="280" y="459">4×</text>')
A('    <text class="ar-bl" x="20" y="500">+ ferulic</text>')
A(f'    <g class="ar-b2g"><path class="ar-bar ar-b2" d="{rough_bar(130, 480, 280, 28)}"/>')
A('    <path class="ar-hatch" d="' + " ".join(f"M{x} 508 L{x+10} 480" for x in range(134, 408, 12)) + '"/></g>')
A('    <text class="ar-bl" x="420" y="501">≈8×</text>')
A('  </g>')

# ---------- serum bottle (with ferulic acid, oxidising in step 6) ----------
A('  <g class="ar-g ar-bottle" data-on="4 6" aria-hidden="true">')
A('    <path class="ar-liq ar-liq0" d="M498 446 C498 440 562 440 562 446 L561 504 C561 510 499 510 499 504Z"/>')
A('    <path class="ar-liq ar-liq1" d="M498 446 C498 440 562 440 562 446 L561 504 C561 510 499 510 499 504Z"/>')
A('    <path class="ar-liq ar-liq2" d="M498 446 C498 440 562 440 562 446 L561 504 C561 510 499 510 499 504Z"/>')
for (x, y) in [(512, 462), (544, 470), (526, 490), (548, 494)]:
    A(f'    <path class="ar-fer" d="{poly(x, y, 5.5, 6, .5, .08)}"/>')
A('    <g class="ink-soft"><path class="ar-glass" d="M500 428 C496 434 492 440 492 450 L493 506 C493 514 567 514 567 506 L568 450 C568 440 564 434 560 428Z"/>'
  '<path class="ar-cap" d="M512 428 L512 410 C512 404 548 404 548 410 L548 428Z"/><path class="ar-bulb" d="M519 404 C516 384 544 384 541 404Z"/>'
  '<path class="ar-pip" d="M528 428 L528 470 C528 476 532 476 532 470 L532 428"/></g>')
A('    <text class="lab" x="530" y="536" text-anchor="middle">serum</text>')
A('    <text class="hand ar-fertxt" x="470" y="532" text-anchor="end">ferulic keeps C and E fresher</text>')
A('  </g>')
A('</svg>')

def squeeze(l):
    """Round artwork coordinates to whole units (text and the UV wave keep decimals) to keep the SVG small."""
    if '<text' in l or 'ar-wave' in l: return l
    return re.sub(r'(\d+)\.(\d)', lambda m: str(int(m.group(1)) + (1 if int(m.group(2)) >= 5 else 0)), l)
out = [squeeze(l) for l in out]
svg = "\n".join(out)
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/antioxidant-relay.html'
s = p.read_text()
assert re.search(r'<svg viewBox="0 0 600 \d+"', s), "svg block not found"
p.write_text(re.sub(r'<svg viewBox="0 0 600 \d+".*?</svg>', lambda m: svg, s, count=1, flags=re.S))
print(len(svg), "bytes of SVG")
