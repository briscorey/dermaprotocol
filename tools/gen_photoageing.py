"""Generate layouts/partials/explainers/photoageing.html: how years of UV fray dermal collagen and crease the surface.
Same organic look as tools/gen_skin_layers.py, with a taller air band for the sun's rays and a deeper dermis.
static/js/ex/photoageing.js sets CSS custom properties on the <svg> from the slider and toggles:
  --d   collagen damage 0..1        --w  deep wrinkle 0..1      --w2 fine line 0..1     --el elastin clumping 0..1
  --ros ROS sparks 0..1             --mmp MMP enzymes 0..1      --pro collagen being made by fibroblasts 0..1
and data-sun / data-ret / data-ao ("1" or "0"). assets/css/ex/photoageing.css turns those into transforms and opacity."""
import math, random, pathlib

R = random.Random(23)
X0, X1 = 150, 590
SURF, SC_B, BOT = 96, 128, 430


def wave(x):
    return 190 + 14 * math.sin(math.pi * (590 - x) / 80)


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


def zig(x, y0, y1, amp, step):
    """A light ray drawn as a zig-zag wave from y0 to y1."""
    pts, y, s = [f"M{x} {y0}"], y0, 1
    while y + step < y1:
        y += step
        pts.append(f"L{f(x + s * amp)} {f(y)}")
        s = -s
    pts.append(f"L{x} {y1}")
    return " ".join(pts)


def spark(cx, cy, r):
    with fine():
        return (f"M{f(cx)} {f(cy - r)} Q{f(cx + r * .18)} {f(cy - r * .18)} {f(cx + r)} {f(cy)} Q{f(cx + r * .18)} {f(cy + r * .18)} {f(cx)} {f(cy + r)} "
            f"Q{f(cx - r * .18)} {f(cy + r * .18)} {f(cx - r)} {f(cy)} Q{f(cx - r * .18)} {f(cy - r * .18)} {f(cx)} {f(cy - r)}Z")


def scribble(cx, cy, rx, ry, turns=9):
    """A tangled clump: a looping random walk that stays inside an ellipse (clumped elastin)."""
    pts = []
    for i in range(turns * 4):
        a = i * 2.3 + R.uniform(-.4, .4)
        k = R.uniform(.35, 1)
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return line(pts)


WAVE_RL = smooth([(x, wave(x)) for x in range(X1, X0 - 1, -20)])
WAVE_LR = smooth([(x, wave(x)) for x in range(X0, X1 + 1, 20)])
CREASE, FINE = 392, 262

out = []
A = out.append
A('<svg viewBox="0 0 600 440" role="img" aria-labelledby="photoageing-t photoageing-d" data-sun="0" data-ret="0" data-ao="0" data-pre="{{ $pre }}" class="pa-run" style="--d:.5;--w:.23;--w2:.58;--el:.29;--ros:1;--mmp:1;--pro:.65">')
A('  <title id="photoageing-t">How years of sun exposure age the skin, in a cross-section</title>')
A('  <desc id="photoageing-d">A hand-drawn cross-section of skin under the sun. Short UVB rays stop in the epidermis; longer UVA rays reach deep '
  'into the dermis. In the dermis, UVA makes reactive oxygen species, drawn as yellow sparks, which switch on collagen-cutting enzymes '
  '(MMPs), drawn as small red cutters on the collagen, while the fibroblasts that make new collagen make less. A slider sets the years of '
  'sun: at 0 years the collagen bundles are long and wavy and the fine elastic fibres are neat; as the years go up the collagen bundles '
  'break into frayed fragments, the elastic fibres clump into tangles (solar elastosis) and the skin surface creases into a fine line and '
  'then a deeper wrinkle. Toggles show a sunscreen film on the surface that stops most of the rays so less damage builds up; a retinoid '
  'soaking in and signalling to fibroblasts, which lay down new collagen while the cutting enzymes fall; and antioxidants mopping up some '
  'of the sparks, a smaller effect. Not to scale.</desc>')
A('  <defs><clipPath id="photoageing-clip"><rect x="150" y="0" width="440" height="430" rx="6"/></clipPath>'
  '<marker id="photoageing-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="pa-ah"/></marker></defs>')

# ---------------- static artwork ----------------
A('  <g class="pa-art" clip-path="url(#photoageing-clip)" aria-hidden="true">')
A(f'    <rect class="pa-air" x="150" y="0" width="440" height="{SURF + 2}"/>')
A('   <g class="wash">')
A(f'    <rect class="pa-derm" x="150" y="{SC_B}" width="440" height="{BOT - SC_B}"/>')
pap = f"M{X1} {f(wave(X1))} {WAVE_RL} " + "L150 246 " + " ".join(f"L{x} {f(246 + 5 * math.sin(x / 33))}" for x in range(170, X1 + 1, 20)) + "Z"
A(f'    <path class="pa-pap" d="{pap}"/>')
A('   </g>')
A('   <g class="ink">')
A('    <path class="pa-vessel" d="M140 404 C230 398 300 410 380 404 S520 398 600 405"/>')
for px in (270, 510):
    top = wave(px) + 10
    A(f'    <path class="pa-cap" d="M{px - 10} 403 C{px - 12} 330 {px - 8} {f(top + 8)} {px} {f(top)} C{px + 8} {f(top + 8)} {px + 12} 330 {px + 10} 404"/>')
epi = f"M150 {SC_B} H{X1} V{f(wave(X1))} {WAVE_RL} V{SC_B}Z"
A(f'    <path class="pa-epi" d="{epi}"/>')
for x in range(158, 590, 18):
    y = wave(x) - 8
    ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
    A(f'    <ellipse class="pa-kb" cx="{x}" cy="{f(y)}" rx="5.5" ry="7.5" transform="rotate({f(ang)} {x} {f(y)})"/>')
x = 164
while x < 586:
    yy = 150 + R.uniform(-1.5, 1.5)
    if yy + 7 < wave(x) - 14:
        A(f'    <ellipse class="pa-ks" cx="{x}" cy="{f(yy)}" rx="{f(R.uniform(9, 11))}" ry="6.5"/><circle class="pa-nuc" cx="{x}" cy="{f(yy)}" r="2.4"/>')
    x += 22
x = 160
while x < 588:
    A(f'    <ellipse class="pa-kg" cx="{x}" cy="135" rx="{f(R.uniform(11, 13))}" ry="3.2"/>')
    x += 26
A(f'    <rect class="pa-lipid" x="150" y="{SURF}" width="440" height="{SC_B - SURF}"/>')
for r_i, y in enumerate([98.5, 108.5, 118.5]):
    x = 150 - (r_i % 2) * 24 + R.uniform(-3, 3)
    while x < 592:
        w = R.uniform(40, 50)
        A(f'    <rect class="pa-brick" x="{f(x)}" y="{f(y + R.uniform(-.6, .6))}" width="{f(w)}" height="8" rx="4"/>')
        x += w + R.uniform(3, 5)
A(f'    <path class="pa-surface" d="M150 {SURF} H590"/>')
# fibroblasts: spindle cells with nuclei (they make collagen)
FIB = [(214, 300, .1), (338, 270, -.15), (468, 330, .12), (556, 266, -.1), (300, 372, .06)]
for (cx, cy, rot) in FIB:
    A(f'    <g class="pa-fb"><path d="{blob(cx, cy, 19, 5.5, 10, .1, rot)}"/><ellipse class="pa-nuc" cx="{cx}" cy="{cy}" rx="4" ry="2.4" transform="rotate({f(math.degrees(rot))} {cx} {cy})"/></g>')
# hand-drawn sun
A('    <g class="pa-sun"><path d="' + blob(566, 22, 20, 20, 10, .05) + '"/>'
  '<path class="pa-sunr" d="M532 24h-10M540 48l-8 7M566 54v10M538 0l-8-6"/></g>')
A('   </g>')
A('  </g>')

# ---------------- dynamic parts ----------------
A('  <g class="pa-dyn" clip-path="url(#photoageing-clip)" aria-hidden="true">')
# normal elastic fibres (fade as they clump)
A('    <g class="pa-ela">')
with coarse():
    for i, y in enumerate([214, 228, 252]):
        pts = [(x, y + 4 * math.sin(x / 12 + i * 2) + R.uniform(-1, 1)) for x in range(140, 601, 24)]
        A(f'      <path d="{line(pts)}"/>')
A('    </g>')
# collagen ribbons in segments that drift apart and shrink as damage builds
A('    <g class="pa-col">')
rows = [238, 266, 296, 328, 362]
for ri, y in enumerate(rows):
    xs = list(range(142, 600, 58))
    for si, xa in enumerate(xs):
        xb = min(xa + 62, 604)
        pts = [(x, y + 6 * math.sin(x / 29 + ri * 1.9) + R.uniform(-1, 1)) for x in range(xa, xb + 1, 20)]
        if pts[-1][0] != xb:
            pts.append((xb, y + 6 * math.sin(xb / 29 + ri * 1.9)))
        dx, dy, rot = R.uniform(-9, 9), R.uniform(-7, 7), R.uniform(-22, 22)
        with coarse():
            A(f'      <path class="pa-seg" style="--x:{f(dx)}px;--y:{f(dy)}px;--r:{f(rot)}deg" d="{line(pts)}"/>')
A('    </g>')
# frayed fibril ends that appear with damage
A('    <g class="pa-fray">')
fr = []
for ri, y in enumerate(rows):
    for xa in range(142 + 58, 600, 58):
        yy = y + 6 * math.sin(xa / 29 + ri * 1.9)
        for k in range(2):
          with coarse():
            a = R.uniform(-.9, .9) + (0 if k % 2 else math.pi)
            l_ = R.uniform(7, 12)
            fr.append(f"M{f(xa)} {f(yy + R.uniform(-2.5, 2.5))} q{f(l_ * .5 * math.cos(a))} {f(l_ * .5 * math.sin(a) - 3)} {f(l_ * math.cos(a))} {f(l_ * math.sin(a))}")
A(f'      <path d="{" ".join(fr)}"/>')  # (rounded below)
A('    </g>')
# clumped, tangled elastin (solar elastosis) in the upper dermis
A('    <g class="pa-elc">')
for (cx, cy, rx, ry) in [(196, 222, 22, 11), (290, 236, 26, 12), (418, 220, 24, 11), (520, 238, 28, 12), (352, 210, 16, 8), (566, 214, 16, 8)]:
    with coarse():
        A(f'      <path d="{scribble(cx, cy, rx, ry, 5)}"/>')
A('    </g>')
# collagen being laid down beside each fibroblast (less with damage, more with a retinoid)
A('    <g class="pa-pro">')
for (cx, cy, rot) in FIB:
    for k in (-1, 1):
        x0 = cx + k * 20
        pts = [(x0 + k * j * 6, cy - 2 + 2.5 * math.sin(j * 1.6) + j * rot * 6) for j in range(5)]
        A(f'      <path d="{line(pts)}"/>')
A('    </g>')
# new collagen from a retinoid (draws itself in)
A('    <g class="pa-new">')
for i, y in enumerate([218, 244]):
    pts = [(x, y + 5 * math.sin(x / 24 + i * 2.4)) for x in range(160, 581, 30)]
    A(f'      <path class="pa-newc" pathLength="1" d="{line(pts)}"/><path pathLength="1" d="{line(pts)}"/>')
A('    </g>')
# retinoid molecules soaking in + signal arrows to fibroblasts
A('    <g class="pa-retm">')
for i, (x_, y_) in enumerate([(232, 150), (330, 160), (448, 146), (540, 158), (390, 172)]):
    A(f'      <circle cx="{x_}" cy="{y_}" r="5" style="animation-delay:{f(i * .3)}s"/>')
for (x_, y_, x2, y2) in [(330, 176, 336, 258), (540, 172, 552, 254), (452, 162, 466, 316)]:
    A(f'      <path class="pa-retsig" d="M{x_} {y_} C{x_ - 6} {(y_ + y2) / 2} {x2 + 6} {(y_ + y2) / 2} {x2} {y2}" marker-end="url(#photoageing-head)"/>')
A('    </g>')
# UV rays: above the surface, and the part that gets in (fades under sunscreen)
A('    <g class="pa-uv">')
for x_, kind, y_end in [(214, "b", 160), (446, "b", 158), (300, "a", 340), (526, "a", 350)]:
    amp, step = (6, 8) if kind == "b" else (8, 16)
    A(f'      <path class="pa-uv{kind} pa-top" d="{zig(x_, 16, SURF, amp, step)}"/>')
    A(f'      <path class="pa-uv{kind} pa-in" d="{zig(x_, SURF, y_end, amp, step)}"/>')
    A(f'      <path class="pa-uvs pa-uvs{kind}" d="M{x_ - 9} {y_end + 4} H{x_ + 9}"/>')
A('    </g>')
# sunscreen film on the surface
film = f"M150 {SURF - 9} " + " ".join(f"L{x} {f(SURF - 9 + 1.4 * math.sin(x / 15))}" for x in range(160, 591, 10)) + f" L590 {SURF} H150Z"
A(f'    <path class="pa-film" d="{film}"/>')
# reactive oxygen species: sparks along the UVA path and around fibroblasts
A('    <g class="pa-ros">')
for i, (x_, y_, r_) in enumerate([(300, 212, 8), (318, 260, 7), (284, 304, 7), (526, 222, 8), (510, 276, 7), (540, 318, 7), (356, 286, 6), (452, 300, 6), (234, 286, 6)]):
    A(f'      <path d="{spark(x_, y_, r_)}" style="animation-delay:{f(i * .23)}s"/>')
A('    </g>')
# antioxidants mopping up some sparks
A('    <g class="pa-ao">')
for i, (x_, y_) in enumerate([(296, 196), (330, 246), (522, 206), (500, 262), (270, 290), (442, 286)]):
    with fine():
        A(f'      <path d="{blob(x_, y_, 5.5, 5.5, 6, .15)}" style="animation-delay:{f(i * .25)}s"/>')
A('    </g>')
# MMPs: little cutting enzymes with chomping jaws, sitting on the collagen
A('    <g class="pa-mmp">')
for i, (x_, y_, rot) in enumerate([(258, 262, 10), (372, 292, -15), (488, 266, 20), (418, 352, -8), (548, 322, 12), (230, 352, 0), (330, 236, 0)]):
    A(f'      <g transform="translate({x_} {y_}) rotate({rot})"><path class="pa-mb" d="M0 0L11-4C9-11 2-13-4-11C-11-8-12 2-7 7C-2 11 6 10 10 5Z"/>'
      f'<path class="pa-mj" style="animation-delay:{f(i * .17)}s" d="M0 0L11-4C9-11 2-13-4-11C-8-9-9-5-8-2Z"/><circle class="pa-me" cx="-2" cy="-6" r="1.4"/></g>')
A('    </g>')
# wrinkles: grooves cut into the surface that deepen with damage (scaleY from the surface)
for cls, cx, half, depth in [("pa-crease", CREASE, 34, 50), ("pa-fine", FINE, 14, 20)]:
    A(f'    <g class="{cls}">')
    A(f'      <path class="pa-groove" d="M{cx - half} {SURF} C{cx - half * .5} {SURF + 1} {cx - 4} {SURF + depth * .6} {cx} {SURF + depth} C{cx + 4} {SURF + depth * .6} {cx + half * .5} {SURF + 1} {cx + half} {SURF}Z"/>')
    A(f'      <path class="pa-gline" d="M{cx - half} {SURF} C{cx - half * .5} {SURF + 1} {cx - 4} {SURF + depth * .6} {cx} {SURF + depth} C{cx + 4} {SURF + depth * .6} {cx + half * .5} {SURF + 1} {cx + half} {SURF}"/>')
    A('    </g>')
A('  </g>')

# ---------------- labels ----------------
A('  <g class="pa-lab" aria-hidden="true">')
labs = [("Sunlight", None, 52, 48), ("Outer layer", None, 117, 112), ("Epidermis", None, 165, 160), ("Dermis", "collagen, elastin", 296, 296)]
narrow = {"Sunlight": ["Sun"], "Outer layer": ["Outer"], "Epidermis": ["Epidermis"], "Dermis": ["Dermis"]}
for main, sub, y, ty in labs:
    A('    <g class="lab-wide">')
    A(f'    <text class="lab" x="8" y="{y}">{main}</text>')
    if sub:
        A(f'    <text class="lab-sub" x="8" y="{y + 19}">{sub}</text>')
    A('    </g>')
    ls = narrow[main]
    y0 = ty + 8 - (len(ls) - 1) * 13
    A('    <text class="lab lab-narrow" x="6" y="{}">{}</text>'.format(y0, "".join(f'<tspan x="6" dy="{0 if i == 0 else 26}">{l}</tspan>' for i, l in enumerate(ls))))
    A(f'    <path class="leader" d="M{(112 if main == "Sunlight" else 128) if main != "Dermis" else 82} {ty} H156"/>')
A('    <text class="hand halo pa-uvbl" x="222" y="30">UVB</text>')
A('    <text class="hand halo pa-uval" x="308" y="30">UVA</text>')
A('    <text class="hand halo pa-uvbl" x="454" y="30">UVB</text>')
A('    <text class="hand halo pa-uval pa-uva2" x="536" y="84">UVA</text>')
A(f'    <text class="hand halo pa-wl" x="{CREASE + 30}" y="84">wrinkle</text>')
A('    <text class="hand halo pa-nf" x="584" y="84" text-anchor="end">sunscreen</text>')
A('    <text class="hand halo pa-nn" x="584" y="208" text-anchor="end">new collagen</text>')
A('    <text class="hand pa-nts" x="160" y="424">not to scale</text>')
A('  </g>')
A('</svg>')
SVG = "\n".join(out)

ICON = {
    "ros": f'<path class="pa-k-ros" d="{spark(14, 14, 10)}"/>',
    "mmp": '<g transform="translate(13 16)"><path class="pa-mb" d="M0 0 L11 -4 C9 -11 2 -13 -4 -11 C-11 -8 -12 2 -7 7 C-2 11 6 10 10 5Z"/><circle class="pa-me" cx="-2" cy="-6" r="1.4"/></g>',
    "col": '<path class="pa-k-col" d="M3 18 C9 8 15 22 25 11"/>',
    "elc": '<path class="pa-k-elc" d="M5 15 C3 6 16 4 18 11 C20 18 8 22 8 13 C8 7 22 6 23 15 C24 22 12 23 10 16"/>',
    "fb": '<path class="pa-k-fb" d="M2 15 C8 10 20 10 26 14 C20 18 8 19 2 15Z"/><ellipse class="pa-nuc" cx="14" cy="14.5" rx="3.6" ry="2.2"/>',
}

HEAD = '''{{/* How the sun ages skin (photoageing). Generated by tools/gen_photoageing.py: edit the generator, not this file.
     static/js/ex/photoageing.js maps the slider and toggles to CSS custom properties on the <svg>. */}}
{{ $y := 15 }}
{{ $pre := index (dict "retinol" "ret" "tretinoin" "ret" "retinal" "ret" "adapalene" "ret" "retinol-vs-tretinoin" "ret" "retinal-vs-retinol" "ret" "vitamin-c" "ao" "vitamin-e" "ao") (.focus | default "") | default "" }}
{{ $stages := slice
  (dict "k" "0" "t" `<b>No sun damage yet.</b> Collagen bundles in the dermis are long and wavy, and fine elastic fibres keep skin springy. Fibroblasts keep making new collagen. <i>So:</i> this is what sun protection keeps.`)
  (dict "k" "1" "t" `<b>Early damage, out of sight.</b> UVA reaches the dermis and makes reactive oxygen species (ROS). These switch on MMPs, enzymes that cut collagen, and slow down the making of new collagen. <i>So:</i> photoageing starts long before you can see it.`)
  (dict "k" "2" "t" `<b>Collagen frays.</b> Each dose of UV cuts a little collagen, and the repair is imperfect, so bundles break into fragments. Elastic fibres start to clump. <i>So:</i> skin feels less firm, and fine lines appear.`)
  (dict "k" "3" "t" `<b>Wrinkles and solar elastosis.</b> The dermis is full of broken collagen and tangled clumps of damaged elastin, and the surface creases. In one study, sun-damaged forearm skin made 56% less new collagen than skin from the buttocks. <i>So:</i> skin you keep covered ages more slowly.`)
}}
{{ $tog := slice
  (dict "k" "sun" "b" "Sunscreen" "t" `<b>Sunscreen blocks the start.</b> Less UV gets in, so fewer ROS and fewer collagen-cutting enzymes. In a 4.5-year trial, people who used sunscreen every day showed no detectable increase in skin ageing, and 24% less ageing than people who used it when they felt like it. <i>So:</i> wear it every day, not just on sunny holidays.`)
  (dict "k" "ret" "b" "Retinoid" "t" `<b>Retinoids rebuild from below.</b> In a small vehicle-controlled study, tretinoin cream for 10 to 12 months raised new collagen formation in sun-damaged skin by 80%, and in another study it blunted the surge of MMPs after UV. Retinol also raised collagen in older skin. <i>So:</i> a repair step at night, alongside daily sunscreen.`)
  (dict "k" "ao" "b" "Antioxidant" "t" `<b>Antioxidants mop up some ROS.</b> Vitamin C and E can soak up some of the reactive oxygen species. Small trials suggest topical vitamin C makes photoaged skin a little smoother, but the evidence is limited: one review found only seven trials with 139 people. <i>So:</i> an optional extra under sunscreen, not a substitute.`)
}}
<div class="ex__head">
  <p class="ex__title">How the sun ages skin</p>
  <p class="ex__lede">UVA light reaches deep into the skin. Drag the years to see what it does to collagen over time, then switch on sunscreen, a retinoid or an antioxidant.</p>
</div>
'''
TAIL = '''
<div class="pa-ctl">
  <label class="pa-sl" for="photoageing-years">Years of unprotected sun: <output id="photoageing-out" for="photoageing-years">{{ $y }}</output>
    <input class="ex__range" id="photoageing-years" type="range" min="0" max="30" step="1" value="{{ $y }}" aria-valuetext="{{ $y }} years">
  </label>
  <button type="button" class="ex__btn pa-play" data-play><span aria-hidden="true">▶</span> Play 30 years</button>
</div>
<div class="ex__controls" role="group" aria-label="What helps">
{{ range $tog }}  <button type="button" class="ex__btn pa-tog pa-tog--{{ .k }}" data-k="{{ .k }}" aria-pressed="false">{{ .b }}</button>
{{ end }}</div>
<ul class="pa-key" aria-label="Key">
%s
</ul>
<div class="ex__readout" aria-live="polite">{{ range $stages }}<p data-t="{{ .k }}"{{ if ne .k "2" }} hidden{{ end }}>{{ .t | safeHTML }}</p>{{ end }}{{ range $tog }}<p data-t="{{ .k }}" hidden>{{ .t | safeHTML }}</p>{{ end }}</div>
<figcaption>A simplified drawing, not to scale; the years are illustrative, since how fast skin ages depends on how much sun it gets and on skin colour. UVB also causes sunburn and skin cancer.
{{ partial "ex-sources.html" (slice "hughes2013" "weiss1988" "kafi2007" "correia2023"%s) }}</figcaption>
'''
KEY = [("ros", "ROS (reactive oxygen species)"), ("mmp", "MMP: a collagen-cutting enzyme"), ("col", "collagen bundle"),
       ("elc", "clumped elastin (solar elastosis)"), ("fb", "fibroblast: makes collagen")]
NEW_REFS = ["battie2014", "fisher1997", "fisher2002", "griffiths1993", "uitto2008"]

if __name__ == "__main__":
    import sys
    extra = "".join(f' "{k}"' for k in NEW_REFS) if "--with-new-refs" in sys.argv else ""
    key = "\n".join(f'  <li><svg viewBox="0 0 28 28" aria-hidden="true">{ICON[k]}</svg>{t}</li>' for k, t in KEY)
    p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/photoageing.html'
    p.write_text(HEAD + SVG + TAIL % (key, extra))
    print(len(SVG), "bytes of SVG ->", p)
