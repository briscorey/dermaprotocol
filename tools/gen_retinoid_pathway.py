"""Generate the organic keratinocyte SVG for layouts/partials/explainers/retinoid-pathway.html.
Run: python3 tools/gen_retinoid_pathway.py   (rewrites the <svg viewBox=... data-rp-svg ...> block in place)

One skin cell (keratinocyte), much enlarged, under the outer layer of the skin. Retinoids are converted step by step at stations
down its left side (retinyl palmitate -> retinol -> retinal -> retinoic acid), each drawn with a small skeletal formula, until
retinoic acid is carried into the nucleus, binds the RAR/RXR receptor pair on the DNA and switches genes on. Adapalene goes straight
to the receptor. Below, the dermis with a fibroblast that lays down new collagen; above, the outer layer that turns over faster.
Hooks for static/js/ex/retinoid-pathway.js: [data-rp-svg][data-sel][data-rp], .rp-node[data-n], .rp-step[data-s], .rp-nuc,
.rp-out[data-o], .rp-dot (six molecules). Dot positions in the JS: XY below (printed when run)."""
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

R = random.Random(5)
W, H = 600, 600
CT, CB = 62, 452              # cell top / bottom
NUC = (462, 262, 116, 94)     # nucleus centre and radii

def skel(x, y, end):
    """Tiny skeletal formula: ring + polyene chain + end group (simple shapes are fine for molecules)."""
    r = 7
    hexa = "M" + " L".join(f"{f(x + r + r * math.cos(math.pi / 6 + k * math.pi / 3))} {f(y + r * math.sin(math.pi / 6 + k * math.pi / 3))}" for k in range(6)) + "Z"
    chain = f"M{f(x + 2 * r)} {y} " + " ".join(f"L{f(x + 2 * r + 8 * (k + 1))} {y + (-4 if k % 2 == 0 else 0)}" for k in range(8))
    return f'<path class="rp-skel" d="{hexa} {chain}"/><text class="rp-eg" x="{f(x + 2 * r + 68)}" y="{y + 5}">{end}</text>'

out = []
A = out.append
A('<svg viewBox="0 0 600 600" role="img" aria-labelledby="retinoid-pathway-t retinoid-pathway-d" data-rp-svg data-sel="{{ $sel }}" data-rp="{{ $P | jsonify }}">')
A('  <title id="retinoid-pathway-t">How retinoids are converted in the skin</title>')
A('  <desc id="retinoid-pathway-d">A hand-drawn skin cell (keratinocyte), much enlarged, lying under the outer layer of the skin, with the dermis below. '
  'Down the left side of the cell are four stations, each with a small chemical sketch: retinyl palmitate, a stored form of vitamin A (an ester), is converted to retinol; retinol to retinal, a slow step that can run backwards; '
  'and retinal to retinoic acid, a one-way step. Retinoic acid is the same molecule as the prescription medicine tretinoin. At each step only part of the molecules is converted, so the more steps a product needs, the gentler and slower it is. '
  'Retinoic acid is carried into the nucleus, where it fits into a retinoic acid receptor (RAR) paired with a retinoid X receptor (RXR) sitting on the DNA, and switches genes on. '
  'Adapalene, a lab-made retinoid, goes straight to the receptor without conversion. The results: in the epidermis, faster cell turnover, so the outer layer renews sooner; in the dermis, a fibroblast makes more collagen. '
  'Choosing a product lights up its route and sends a group of molecules along it; molecules drop out at each conversion step.</desc>')
A('  <defs><clipPath id="retinoid-pathway-clip"><path d="M0 0H600V600H0Z"/></clipPath><marker id="retinoid-pathway-head" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="rp-ah"/></marker></defs>')

# ---------- tissue ----------
A('  <g class="rp-art" clip-path="url(#retinoid-pathway-clip)" aria-hidden="true">')
A('   <g class="wash">')
A(f'    <rect class="rp-epiback" x="0" y="0" width="{W}" height="460"/>')
A(f'    <rect class="rp-derm" x="0" y="458" width="{W}" height="142"/>')
A('   </g>')
A('   <g class="ink">')
# outer layer: bricks along the top, a few lifting off
bricks = []
for r_i, y in enumerate([4, 15, 26, 37]):
    x = -24 + (r_i % 2) * 22 + R.uniform(-3, 3)
    while x < W:
        w = R.uniform(40, 52)
        bricks.append(f"M{f(x+4)} {f(y)}h{f(w-8)}q4 0 4 4q0 4-4 4h-{f(w-8)}q-4 0-4-4q0-4 4-4z")
        x += w + R.uniform(3, 5)
A(f'    <path class="rp-brick" d="{"".join(bricks)}"/>')
# neighbouring cells peeking in at the sides
A(f'    <path class="rp-nb" d="{blob(-30, 250, 44, 150, 9, .06)}"/>')
A(f'    <path class="rp-nb" d="{blob(632, 250, 44, 150, 9, .06)}"/>')
# basement membrane + dermis
bm = [(x, 458 + 6 * math.sin(x / 40)) for x in range(-10, W + 31, 30)]
A(f'    <path class="rp-bm" d="M{f(bm[0][0])} {f(bm[0][1])} {smooth(bm)}"/>')
for i, y in enumerate([500, 530, 572]):
    pts = [(x, y + 6 * math.sin(x / 33 + i * 2) + R.uniform(-1, 1)) for x in range(-10, W + 31, 30)]
    A(f'    <path class="rp-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
A('    <path class="rp-cap" d="M70 600 C66 560 70 520 82 516 C94 520 98 560 94 600"/>')
# the keratinocyte: double membrane line, cytoplasm, keratin filaments, mitochondria
cell = blob(300, (CT + CB) / 2, 290, (CB - CT) / 2, 14, .025)
A(f'    <path class="rp-cell" d="{cell}"/>')
fil = []
for k in range(7):
    pts = [(x, 100 + k * 52 + 10 * math.sin(x / 47 + k)) for x in range(30, 571, 45)]
    fil.append(f"M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}")
A(f'    <path class="rp-fil" d="{" ".join(fil)}"/>')
for (x, y, a) in [(320, 120, .3), (300, 210, -.4), (330, 440, .1), (566, 330, -.3), (210, 448, .2)]:
    A(f'    <g class="rp-mito"><path d="{blob(x, y, 13, 6, 8, .08, a)}"/><path class="rp-cris" d="M{x-7} {y-2} q2 5 4 0 q2 -5 4 0 q2 5 4 0"/></g>')
A(f'    <path class="rp-drop" d="{blob(306, 160, 9, 8, 7, .08)}"/><path class="rp-drop" d="{blob(320, 178, 6, 6, 7, .08)}"/>')
# nucleus with DNA
cx, cy, rx, ry = NUC
A('   </g>')
A('  </g>')
A('  <g class="rp-nuc">')
A(f'    <path class="rp-nucb" d="{blob(cx, cy, rx, ry, 12, .04)}"/>')
A(f'    <path class="rp-nucin" d="{blob(cx, cy, rx - 7, ry - 7, 12, .04)}"/>')
A(f'    <text class="rp-lab" x="{cx}" y="{cy - 50}" text-anchor="middle">Nucleus</text>')
s1 = [(x, 300 + 7 * math.sin((x - 360) / 11)) for x in range(358, 569, 6)]
s2 = [(x, 300 - 7 * math.sin((x - 360) / 11)) for x in range(358, 569, 6)]
rungs = " ".join(f"M{x} {f(300 + 7 * math.sin((x - 360) / 11))}V{f(300 - 7 * math.sin((x - 360) / 11))}" for x in range(364, 566, 9))
A(f'    <path class="rp-rung" d="{rungs}"/>')
A(f'    <path class="rp-dna" d="M{s1[0][0]} {f(s1[0][1])} {smooth(s1)} M{s2[0][0]} {f(s2[0][1])} {smooth(s2)}"/>')
A('    <rect class="rp-gene" x="486" y="288" width="58" height="24" rx="8"/>')
A(f'    <path class="rp-rxr" d="{blob(398, 278, 22, 16, 9, .08)}"/>')
A(f'    <path class="rp-rar" d="M420 262 C432 254 452 256 458 266 C462 274 458 290 446 294 C436 296 424 294 418 288 L428 282 C432 278 432 272 426 270Z"/>')
A('    <text class="rp-rt" x="398" y="284" text-anchor="middle">RXR</text><text class="rp-rt" x="466" y="270">RAR</text>')
A('    <text class="hand halo rp-nnote" x="462" y="336" text-anchor="middle">switches genes on</text>')
A('    <g class="rp-mrna">')
for k, (x, y) in enumerate([(500, 284), (516, 280), (532, 284)]):
    A(f'      <path class="rp-mrna rp-m{k+1}" d="M{x} {y} q4 -6 0 -12 q-4 -6 0 -12"/>')
A('    </g>')
A('  </g>')

# ---------- stations ----------
nodes = {  # id: (x, y, w, h, name, end group, sub)
    0: (34, 82, 250, 62, "Retinyl palmitate", "O–ester", None),
    1: (34, 176, 250, 62, "Retinol", "OH", None),
    2: (34, 270, 250, 62, "Retinal", "CHO", None),
    3: (34, 364, 296, 74, "Retinoic acid", "COOH", "= tretinoin"),
    5: (368, 82, 182, 62, "Adapalene", None, "lab-made"),
}
for n, (x, y, w, h, name, eg, sub) in nodes.items():
    A(f'  <g class="rp-node" data-n="{n}"><path class="rp-nbox" d="{wobrect(x, y, w, h, 14, 1.4)}"/><text class="rp-nn" x="{x+14}" y="{y+27}">{name}</text>'
      + (skel(x + 16, y + 47, eg) if eg else '') + (f'<text class="rp-sub" x="{x+w-14}" y="{y+(60 if n == 3 else 52)}" text-anchor="end">{sub}</text>' if sub else '') + '</g>')
# conversion steps
steps = {1: (144, 176, "esterase splits off the fat"), 2: (238, 270, "slow, can reverse"), 3: (332, 364, "one-way step")}
for s_, (y0, y1, note) in steps.items():
    A(f'  <g class="rp-step" data-s="{s_}"><path d="M76 {y0+3} C70 {y0+12} 82 {y1-14} 76 {y1-4}" marker-end="url(#retinoid-pathway-head)"/>'
      f'<text class="mono" x="94" y="{y0+23}">step {s_}</text><text class="hand lab-wide" x="160" y="{y0+23}">{note}</text>'
      f'<text class="hand lab-narrow" x="172" y="{y0+24}">only part converts</text></g>')
A('  <g class="rp-step" data-s="4"><path d="M318 366 C334 330 380 312 414 300" marker-end="url(#retinoid-pathway-head)"/></g>')
A('  <g class="rp-step" data-s="6"><path d="M452 146 C452 190 446 226 442 252" marker-end="url(#retinoid-pathway-head)"/><text class="mono" x="372" y="172">direct</text></g>')
A('  <text class="hand rp-gentle lab-wide" x="344" y="404">only part converts at each step,</text>')
A('  <text class="hand rp-gentle lab-wide" x="344" y="428">so: gentler, but slower</text>')
A('  <text class="hand rp-gentle lab-narrow" x="346" y="414">gentler, slower</text>')

# ---------- outcomes ----------
A('  <g class="rp-out" data-o="0">')
A('    <path class="rp-sig" d="M574 250 C598 190 596 110 560 52" marker-end="url(#retinoid-pathway-head)"/>')
A('    <path class="rp-chev" d="M140 60 l8 -9 l8 9 M260 60 l8 -9 l8 9 M380 60 l8 -9 l8 9"/>')
A('    <text class="rp-ol halo" x="10" y="30"><tspan class="rp-ok">Epidermis:</tspan> faster cell turnover</text>')
A('  </g>')
A('  <g class="rp-out" data-o="1">')
A('    <path class="rp-sig" d="M562 352 C574 410 540 478 494 512" marker-end="url(#retinoid-pathway-head)"/>')
A(f'    <g class="rp-fb"><path d="{blob(440, 524, 40, 10, 11, .08, -.08)}"/><ellipse class="rp-fbn" cx="440" cy="524" rx="9" ry="5" transform="rotate(-5 440 524)"/></g>')
nc = []
for k, y in enumerate([540, 556]):
    pts = [(x, y + 5 * math.sin(x / 22 + k)) for x in range(380, 601, 25)]
    nc.append(f'<path class="rp-newcol" pathLength="1" d="M{pts[0][0]} {f(pts[0][1])} {smooth(pts)}"/>')
A('    ' + "".join(nc))
A('    <text class="rp-ol halo" x="590" y="590" text-anchor="end"><tspan class="rp-ok">Dermis:</tspan> more collagen made</text>')
A('  </g>')
A('  <text class="hand halo" x="392" y="512" text-anchor="end">fibroblast</text>')
A('  <text class="hand rp-nts" x="14" y="588">one skin cell, much enlarged · not to scale</text>')
A('  <g class="rp-dots" aria-hidden="true">' + "".join('<circle class="rp-dot" r="6" cx="0" cy="0"/>' for _ in range(6)) + '</g>')
A('</svg>')

svg = "\n".join(out)
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/retinoid-pathway.html'
s = p.read_text()
pat = r'<svg viewBox="0 0 600 \d+"[^>]*data-rp-svg.*?</svg>'
assert re.search(pat, s, re.S), "svg block not found"
p.write_text(re.sub(pat, lambda m: svg, s, count=1, flags=re.S))
print(len(svg), "bytes of SVG")
