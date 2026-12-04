"""Generate the organic skin cross-section SVG for layouts/partials/explainers/skin-layers.html.
Keeps every hook the CSS/JS uses: data-sl on <svg>, .sl-run, [data-l] highlight shapes, .sl-film, .sl-sig, .sl-dots/.sl-dot(.sl-a/.sl-b), .sl-oral.
Layer geometry is unchanged (surface 44-86, outer layer 86-136, epidermis 136-wave, dermis to 380, fat 380-450) so the dot travel
distances in skin-layers.css still land in the right layer. Drawing area x 150-590; x 0-145 is the label column."""
import math, random, re, pathlib

R = random.Random(7)
X0, X1 = 150, 590
def wave(x):  # bottom of the living epidermis (rete ridges)
    return 212 + 21 * math.sin(math.pi * (590 - x) / 90)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

def smooth(points):
    """Catmull-Rom through points -> cubic Bezier path segments (no leading M)."""
    d = []
    for i in range(len(points) - 1):
        p0 = points[i - 1] if i else points[i]
        p1, p2 = points[i], points[i + 1]
        p3 = points[i + 2] if i + 2 < len(points) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)

wpts = [(x, wave(x)) for x in range(X1, X0 - 1, -20)]  # right to left
WAVE_RL = smooth(wpts)
wpts_lr = list(reversed(wpts))
WAVE_LR = smooth(wpts_lr)

def blob(cx, cy, rx, ry, n=9, jit=.12, rot=0):
    """Closed, slightly irregular organic outline (smooth Catmull-Rom loop)."""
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

out = []
A = out.append
A('<svg viewBox="0 0 600 470" role="img" aria-labelledby="skin-layers-t skin-layers-d" data-sl="{{ $k }}" class="sl-run">')
A('  <title id="skin-layers-t">Cross-section of skin with an ingredient travelling in</title>')
A('  <desc id="skin-layers-d">A hand-drawn cross-section of skin. From the top: the skin surface; the dead outer layer (stratum corneum), drawn as flattened cells stacked like bricks with fatty mortar between them; the living epidermis, whose cells flatten as they rise and which contains a pigment cell (melanocyte); the dermis with wavy collagen bundles, fibroblasts, a hair follicle with its oil gland and a blood vessel sending loops up towards the surface; and fat cells at the bottom. Coloured dots show how far the chosen ingredient gets. Not to scale.</desc>')
A('  <defs><clipPath id="sl-clip"><rect x="150" y="0" width="440" height="452" rx="6"/></clipPath>'
  '<marker id="skin-layers-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="sl-arrowhead"/></marker></defs>')

# ---------- artwork ----------
A('  <g class="sl-art" clip-path="url(#sl-clip)" aria-hidden="true">')
A('    <rect class="sl-air" x="150" y="0" width="440" height="88"/>')
A('   <g class="wash">')
A('    <rect class="sl-derm" x="150" y="136" width="440" height="246"/>')
# papillary dermis band following the wave
pap = f"M{X1} {f(wave(X1))} {WAVE_RL} " + "L150 262 " + " ".join(f"L{x} {f(262 + 6*math.sin(x/37))}" for x in range(170, X1 + 1, 20)) + "Z"
A(f'    <path class="sl-pap" d="{pap}"/>')
A('    <rect class="sl-fatbg" x="150" y="378" width="440" height="80"/>')
A('   </g>')
A('   <g class="ink">')
# collagen bundles: thick wavy ribbons
for i, y in enumerate([282, 300, 318, 360]):
    pts = [(x, y + 7 * math.sin(x / 31 + i * 1.7) + R.uniform(-1.5, 1.5)) for x in range(140, 601, 30)]
    A(f'    <path class="sl-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
# elastic fibres: thin wiggly lines higher up
for i, y in enumerate([248, 268]):
    pts = [(x, y + 4 * math.sin(x / 13 + i)) for x in range(140, 601, 14)]
    A(f'    <path class="sl-ela" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
# fibroblasts: spindle cells with nuclei
for (cx, cy, rot) in [(262, 300, .14), (362, 276, -.2), (455, 268, .17), (540, 292, -.14), (410, 352, .1)]:
    A(f'    <g class="sl-fb"><path d="{blob(cx, cy, 19, 5.5, 10, .1, rot)}"/><ellipse class="sl-nuc" cx="{cx}" cy="{cy}" rx="4" ry="2.4" transform="rotate({f(math.degrees(rot))} {cx} {cy})"/></g>')
# blood vessel with capillary loops rising into the dermal papillae (shallow points of the wave)
A('    <path class="sl-vessel" d="M140 337 C230 331 300 343 380 337 S520 331 600 338"/>')
for px in (275, 455):
    top = wave(px) + 12
    A(f'    <path class="sl-cap" d="M{px-11} 336 C{px-13} 300 {px-9} {f(top+8)} {px} {f(top)} C{px+9} {f(top+8)} {px+13} 300 {px+11} 337"/>')
# fat: lobules of adipocytes packed together, with thin septa
fat = []
y_rows = [394, 418, 442]
for ri, y in enumerate(y_rows):
    x = 150 + (ri % 2) * 14 + R.uniform(-4, 4)
    while x < 600:
        r = R.uniform(11, 14)
        A(f'    <path class="sl-adip" d="{blob(x + r, y + R.uniform(-2, 2), r, r * R.uniform(.85, 1), 8, .1)}"/>')
        x += 2 * r + R.uniform(1, 3)
A('    <path class="sl-septum" d="M330 380 C326 400 336 420 330 452 M478 380 C484 404 472 428 480 452"/>')
# hair follicle with oil gland
fx = 205
A(f'    <path class="sl-foll" d="M{fx-14} 86 C{fx-15} 160 {fx-16} 260 {fx-19} 352 C{fx-22} 374 {fx+22} 374 {fx+19} 352 C{fx+16} 260 {fx+15} 160 {fx+14} 86 Z"/>')
A(f'    <path class="sl-bulb" d="M{fx-19} 352 C{fx-24} 380 {fx+24} 380 {fx+19} 352 C{fx+10} 362 {fx-10} 362 {fx-19} 352Z"/>')
A(f'    <path class="sl-hair" d="M{fx+1} 356 C{fx} 260 {fx-1} 120 {fx+2} 60 C{fx+4} 36 {fx+12} 18 {fx+22} 6"/>')
for (gx, gy, r) in [(fx+30, 214, 11), (fx+42, 230, 10), (fx+29, 238, 9), (fx+44, 212, 8)]:
    A(f'    <path class="sl-seb" d="{blob(gx, gy, r, r, 8, .12)}"/>')
A(f'    <path class="sl-sebduct" d="M{fx+22} 222 C{fx+18} 214 {fx+16} 206 {fx+14} 198"/>')
# living epidermis
epi = f"M150 136 H{X1} V{f(wave(X1))} {WAVE_RL} V136Z"
A(f'    <path class="sl-epi" d="{epi}"/>')
# keratinocytes: basal (columnar) along the wave, spinous (polygonal), granular (flattened with granules)
for x in range(158, 590, 15):
    if fx - 22 < x < fx + 22: continue
    y = wave(x) - 9
    ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
    A(f'    <ellipse class="sl-kb" cx="{x}" cy="{f(y)}" rx="6" ry="8.5" transform="rotate({f(ang)} {x} {f(y)})"/>')
for row, (yy, rx, ry, step) in enumerate([(178, 10, 7.5, 21), (160, 11, 6.5, 22)]):
    x = 162 + row * 10
    while x < 586:
        if not (fx - 26 < x < fx + 26) and yy + ry < wave(x) - 16:
            A(f'    <path class="sl-ks" d="{blob(x, yy + R.uniform(-1.5, 1.5), rx, ry, 7, .14, R.uniform(-.2, .2))}"/>')
            A(f'    <circle class="sl-nuc" cx="{f(x + R.uniform(-1, 1))}" cy="{f(yy)}" r="2.6"/>')
        x += step
x = 160
while x < 588:
    if not (fx - 24 < x < fx + 24):
        A(f'    <path class="sl-kg" d="{blob(x, 144, 13, 3.6, 8, .1, R.uniform(-.06, .06))}"/>')
        for _ in range(2):
            A(f'    <circle class="sl-gran" cx="{f(x + R.uniform(-8, 8))}" cy="{f(144 + R.uniform(-1, 1))}" r="1.1"/>')
    x += 27
# melanocyte with dendrites delivering pigment
mx, my = 330, wave(330) - 8
A(f'    <path class="sl-den" d="M{mx} {f(my)} C{mx-8} {f(my-14)} {mx-18} {f(my-22)} {mx-26} {f(my-30)} M{mx} {f(my)} C{mx+2} {f(my-14)} {mx+4} {f(my-24)} {mx+2} {f(my-36)} M{mx} {f(my)} C{mx+10} {f(my-10)} {mx+20} {f(my-18)} {mx+30} {f(my-22)}"/>')
A(f'    <path class="sl-mel" d="{blob(mx, my, 9, 6.5, 8, .1)}"/>')
for (dx, dy) in [(-25, -29), (2, -35), (29, -21), (-14, -18), (14, -14), (-6, -40)]:
    A(f'    <circle class="sl-pig" cx="{f(mx+dx)}" cy="{f(my+dy)}" r="1.7"/>')
# outer layer: lipid mortar + staggered flattened corneocytes ("bricks"), a couple lifting off at the top
A('    <rect class="sl-lipid" x="150" y="86" width="440" height="50"/>')
for r_i, y in enumerate([89, 101, 113, 125]):
    x = 150 - (r_i % 2) * 25 + R.uniform(-3, 3)
    while x < 592:
        w = R.uniform(40, 50)
        if not (fx - 16 < x + w / 2 < fx + 16) and not (x < fx < x + w and r_i < 4):
            A(f'    <rect class="sl-brick" x="{f(x)}" y="{f(y + R.uniform(-.6, .6))}" width="{f(w)}" height="9" rx="4"/>')
        x += w + R.uniform(3, 5)
for (bx, by, rot) in [(420, 79, -7), (476, 74, 5), (520, 81, -3)]:
    A(f'    <rect class="sl-brick sl-flake" x="{bx}" y="{by}" width="38" height="7.5" rx="3.5" transform="rotate({rot} {bx+19} {by+4})"/>')
A('    <path class="sl-surface" d="M150 86 H590"/>')
A('   </g>')
A('  </g>')

# ---------- highlight overlays (driven by data-sl in skin-layers.css) ----------
A('  <g class="sl-hls" clip-path="url(#sl-clip)" aria-hidden="true">')
A('    <rect class="sl-L" data-l="top" x="150" y="44" width="440" height="42"/>')
A('    <rect class="sl-L" data-l="sc" x="150" y="86" width="440" height="50"/>')
A(f'    <path class="sl-L" data-l="epi" d="{epi}"/>')
derm = f"M150 {f(wave(150))} {WAVE_LR} V380 H150Z"
A(f'    <path class="sl-L" data-l="dermis" d="{derm}"/>')
A('    <rect class="sl-L" data-l="fat" x="150" y="380" width="440" height="72"/>')
A('  </g>')

# ---------- moving parts (unchanged hooks) ----------
A('  <rect class="sl-film" x="300" y="80" width="290" height="6"/>')
A('  <g class="sl-sig" aria-hidden="true">')
A('    <path d="M362 196 V262" marker-end="url(#skin-layers-head)"/>')
A('    <path d="M455 200 V252" marker-end="url(#skin-layers-head)"/>')
A('    <path d="M540 200 V270" marker-end="url(#skin-layers-head)"/>')
A('  </g>')
A('  <g class="sl-dots" aria-hidden="true">')
A('    <circle class="sl-dot sl-a" cx="345" cy="56" r="6"/><circle class="sl-dot sl-b" cx="385" cy="56" r="6"/><circle class="sl-dot sl-a" cx="425" cy="56" r="6"/><circle class="sl-dot sl-b" cx="465" cy="56" r="6"/><circle class="sl-dot sl-a" cx="505" cy="56" r="6"/><circle class="sl-dot sl-b" cx="545" cy="56" r="6"/>')
A('  </g>')
A('  <g class="sl-oral" aria-hidden="true">')
A('    <circle cx="340" cy="337" r="6"/><circle cx="430" cy="337" r="6"/><circle cx="515" cy="337" r="6"/>')
A('    <text class="hand halo" x="584" y="374" text-anchor="end">from the gut, via the blood</text>')
A('  </g>')

# ---------- labels: left column with hand-drawn ticks, plus handwritten notes ----------
A('  <g class="sl-lab" aria-hidden="true">')
labs = [  # (main, sub, label y, leader target y)
    ("Skin surface", None, 70, 66),
    ("Outer layer", "stratum corneum", 106, 111),
    ("Living", "epidermis", 160, 166),
    ("Dermis", "collagen, fibroblasts", 262, 262),
    ("Blood vessel", None, 340, 337),
    ("Fat", None, 420, 418),
]
narrow = {"Skin surface": ["Surface"], "Outer layer": ["Dead layer"], "Living": ["Living", "epidermis"],
          "Dermis": ["Dermis"], "Blood vessel": ["Blood", "vessel"], "Fat": ["Fat"]}
for main, sub, y, ty in labs:
    A('    <g class="lab-wide">')
    A(f'    <text class="lab" x="8" y="{y}">{main}</text>')
    if sub:
        cls = "lab" if main == "Living" else "lab-sub"
        A(f'    <text class="{cls}" x="8" y="{y + 19}">{sub}</text>')
    A('    </g>')
    lines = narrow[main]
    y0 = ty + 8 - (len(lines) - 1) * 13
    A('    <text class="lab lab-narrow" x="6" y="{}">{}</text>'.format(y0, "".join(f'<tspan x="6" dy="{0 if i == 0 else 26}">{l}</tspan>' for i, l in enumerate(lines))))
    A(f'    <path class="leader" d="M{132 if main != "Fat" else 44} {ty} H156"/>')
A(f"    <text class=\"hand halo\" x=\"{fx+30}\" y=\"272\">oil gland</text>")
A(f"    <path class=\"hand-line\" d=\"M{fx+40} 254 C{fx+42} 250 {fx+42} 246 {fx+40} 243\"/>")
A(f'    <text class="hand" x="{fx+18}" y="30">hair</text>')
A('    <text class="hand sl-nts" x="590" y="28" text-anchor="end">not to scale</text>')
A('  </g>')
A('</svg>')

svg = "\n".join(out)
p = pathlib.Path(__file__).resolve().parent.parent.joinpath('layouts/partials/explainers/skin-layers.html')
s = p.read_text()
s2 = re.sub(r'<svg viewBox="0 0 600 470".*?</svg>', lambda m: svg, s, count=1, flags=re.S)
assert re.search(r"<svg viewBox=\"0 0 600 470\"", s), "svg block not found"
p.write_text(s2)
print(len(svg), "bytes of SVG")
