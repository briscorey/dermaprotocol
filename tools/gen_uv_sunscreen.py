"""Generate the organic SVG for layouts/partials/explainers/uv-sunscreen.html (replaces the <svg>...</svg> block).
Hooks used by assets/css/ex/uv-sunscreen.css and static/js/ex/uv-sunscreen.js:
  [data-uv-in="a|b"] rays inside the skin (dimmed by --uv-ta / --uv-tb), [data-uv-eff="a|b"] their effects,
  .uv-film-thick / .uv-film-thin (shown by .uv-on / .uv-thin on the figure), .uv-bounce (scattered/absorbed UV at the film).
Layout (viewBox 0 0 640 478): skin panel x 10-440 (UVB ray at x 122, UVA at x 252, layer labels right-aligned at x 432),
window-glass vignette x 458-632. Surface y 152, outer layer to 170, epidermis to wave(x), dermis to 446."""
import math, random, re, pathlib

R = random.Random(11)
X0, X1 = 10, 440
SURF = 152
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def fi(v): return str(round(v))
def wave(x): return 238 + 13 * math.sin(math.pi * (x - 40) / 70)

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

def blob(cx, cy, rx, ry, n=9, jit=.12, rot=0, q=f):
    f = q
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

def sine(x, y0, y1, lam, amp, vertical=True, step=None):
    """A smooth sine wave from y0 to y1 at x (or horizontal from x0=y0 to x1=y1 at height x)."""
    step = step or lam / 5
    n = int(abs(y1 - y0) / step)
    pts = []
    for i in range(n + 1):
        t = y0 + (y1 - y0) * i / n
        o = amp * math.sin(2 * math.pi * (t - y0) / lam)
        pts.append((x + o, t) if vertical else (t, x + o))
    return line(pts)

UVB_X, UVA_X = 122, 252
LAM_B, LAM_A = 15, 34      # drawn wavelengths: UVB shorter, UVA longer (not to scale)
B_END, A_END = 224, 352    # UVB fades out in the epidermis, UVA in the dermis

out = []
A = out.append
A('<svg viewBox="0 0 640 478" role="img" aria-labelledby="uv-sunscreen-t uv-sunscreen-d" class="uv-svg" data-uv-svg>')
A('  <title id="uv-sunscreen-t">How far UVB and UVA reach into skin, and what sunscreen does</title>')
A('  <desc id="uv-sunscreen-d">A hand-drawn cross-section of skin under the sun. Two wavy rays come down from the sun: UVB, drawn with short, tight waves (280 to 315 nm), and UVA, drawn with longer waves (315 to 400 nm). UVB passes the dead outer layer and fades out in the living epidermis, where it causes sunburn (reddened cells) and makes vitamin D. UVA goes on into the dermis and ends at a frayed collagen bundle, the photoageing it drives. When sunscreen is added, a creamy film with filter particles appears on the surface; the rays hitting it are absorbed or bounced back, and only a faint share gets into the skin. A thin, patchy layer leaves gaps that let more through. On the right, window glass stops most UVB but lets some UVA through. Not to scale.</desc>')
A('  <defs>'
  '<clipPath id="uv-sunscreen-clip"><path d="M14 8 H436 Q440 8 440 12 V444 Q440 448 436 448 H14 Q10 448 10 444 V12 Q10 8 14 8Z"/></clipPath>'
  '<linearGradient id="uv-sunscreen-fb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="uv-gb"/><stop offset=".62" class="uv-gb"/><stop offset="1" class="uv-gb uv-g0"/></linearGradient>'
  '<linearGradient id="uv-sunscreen-fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="uv-ga"/><stop offset=".8" class="uv-ga"/><stop offset="1" class="uv-ga uv-g0"/></linearGradient>'
  '<linearGradient id="uv-sunscreen-gb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" class="uv-gb"/><stop offset=".72" class="uv-gb"/><stop offset="1" class="uv-gb uv-g0"/></linearGradient>'
  '<radialGradient id="uv-sunscreen-glow"><stop offset="0" class="uv-gs"/><stop offset="1" class="uv-gs uv-g0"/></radialGradient>'
  '</defs>')

# ---------------- skin panel artwork (static) ----------------
A('  <g class="uv-art" clip-path="url(#uv-sunscreen-clip)" aria-hidden="true">')
A('    <rect class="uv-sky" x="10" y="8" width="430" height="150"/>')
A('   <g>')
A(f'    <rect class="uv-derm" x="10" y="200" width="430" height="250"/>')
pap = [(x, wave(x) + 34 + 5 * math.sin(x / 23)) for x in range(0, 451, 25)]
A(f'    <path class="uv-pap" d="M0 200 H450 V{f(pap[-1][1])} ' + " ".join(f"L{f(x)} {f(y)}" for x, y in reversed(pap)) + 'Z"/>')
A('   </g>')
A('   <g class="ink">')
# collagen bundles (the one under the UVA ray is drawn separately, frayed)
for i, y in enumerate([298, 322, 430]):
    pts = [(x, y + 6 * math.sin(x / 29 + i * 1.9) + R.uniform(-1.2, 1.2)) for x in range(0, 451, 30)]
    A(f'    <path class="uv-col" d="{line(pts)}"/>')
pts = [(x, A_END + 3 + 4 * math.sin(x / 33)) for x in range(0, UVA_X - 50, 30)] + [(UVA_X - 60, A_END + 4)]
A(f'    <path class="uv-col" d="{line(pts)}"/>')
pts = [(UVA_X + 66, A_END + 3)] + [(x, A_END + 3 + 4 * math.sin(x / 33)) for x in range(UVA_X + 90, 451, 30)]
A(f'    <path class="uv-col" d="{line(pts)}"/>')
for i, y in enumerate([276, 288]):
    pts = [(x, y + 3.5 * math.sin(x / 12 + i * 2)) for x in range(0, 451, 19)]
    A(f'    <path class="uv-ela" d="{line(pts)}"/>')
for (cx, cy, rot) in [(60, 312, .12), (180, 336, -.15), (340, 312, .18), (400, 380, -.1), (96, 382, .08)]:
    A(f'    <g class="uv-fb"><path d="{blob(cx, cy, 17, 5, 10, .1, rot)}"/><ellipse class="uv-nuc" cx="{cx}" cy="{cy}" rx="3.6" ry="2.2" transform="rotate({f(math.degrees(rot))} {cx} {cy})"/></g>')
# blood vessel with capillary loops into the dermal papillae (high points of the wave)
A('    <path class="uv-vessel" d="M0 406 C90 400 160 412 240 406 S380 398 450 407"/>')
for px in (75, 215, 355):
    top = wave(px) + 10
    A(f'    <path class="uv-cap" d="M{px-10} 405 C{px-12} 340 {px-8} {f(top+8)} {px} {f(top)} C{px+8} {f(top+8)} {px+12} 340 {px+10} 406"/>')
# living epidermis
wl = [(x, wave(x)) for x in range(X1 + 10, X0 - 21, -10)]
epi = f"M0 170 H450 V{f(wl[0][1])} " + smooth(wl) + " V170Z"
A(f'    <path class="uv-epi" d="{epi}"/>')
for x in range(16, 440, 13):
    y = wave(x) - 8
    ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
    A(f'    <ellipse class="uv-kb" cx="{x}" cy="{fi(y)}" rx="5.4" ry="7.6" transform="rotate({fi(ang)} {x} {fi(y)})"/>')
for row, (yy, rx, ry, step) in enumerate([(206, 9.5, 7, 20), (188, 10.5, 6, 21)]):
    x = 20 + row * 9
    while x < 438:
        if yy + ry < wave(x) - 15:
            A(f'    <path class="uv-ks" d="{blob(x, yy + R.uniform(-1.5, 1.5), rx, ry, 6, .14, R.uniform(-.2, .2), fi)}"/>')
            A(f'    <circle class="uv-nuc" cx="{fi(x + R.uniform(-1, 1))}" cy="{yy}" r="2.4"/>')
        x += step
x = 18
while x < 440:
    A(f'    <ellipse class="uv-kg" cx="{x}" cy="175.5" rx="{f(R.uniform(10.5, 12))}" ry="3.2"/>')
    x += 25
# melanocyte with dendrites (pigment cell, basal layer)
mx = 52; my = wave(mx) - 7
A(f'    <path class="uv-den" d="M{mx} {f(my)} C{mx-8} {f(my-12)} {mx-16} {f(my-20)} {mx-24} {f(my-27)} M{mx} {f(my)} C{mx+2} {f(my-12)} {mx+3} {f(my-22)} {mx+1} {f(my-32)} M{mx} {f(my)} C{mx+9} {f(my-9)} {mx+18} {f(my-16)} {mx+27} {f(my-19)}"/>')
A(f'    <path class="uv-mel" d="{blob(mx, my, 8.5, 6, 8, .1)}"/>')
for (dx, dy) in [(-23, -26), (1, -31), (26, -18), (-12, -16), (13, -12)]:
    A(f'    <circle class="uv-pig" cx="{f(mx+dx)}" cy="{f(my+dy)}" r="1.6"/>')
# dead outer layer: lipid mortar + bricks
A(f'    <rect class="uv-lipid" x="0" y="{SURF}" width="450" height="18"/>')
for r_i, y in enumerate([154, 162]):
    x = 0 - (r_i % 2) * 20 + R.uniform(-3, 3)
    while x < 450:
        w = R.uniform(34, 44)
        A(f'    <rect class="uv-brick" x="{f(x)}" y="{f(y + R.uniform(-.5, .5))}" width="{f(w)}" height="6.4" rx="3"/>')
        x += w + R.uniform(2.5, 4)
A(f'    <path class="uv-surface" d="M0 {SURF} H450"/>')
A('   </g>')
# sunburn: a few reddened, damaged keratinocytes where UVB stops (dimmed with UVB)
A(f'   <g class="uv-burn" data-uv-eff="b">')
A(f'    <ellipse class="uv-glow" cx="{UVB_X}" cy="{B_END-12}" rx="40" ry="20"/>')
for (dx, dy, r) in [(-16, -14, 7), (13, -18, 6.5), (-3, -3, 7.5), (22, -4, 6), (-26, -2, 5.5)]:
    A(f'    <path class="uv-sbc" d="{blob(UVB_X+dx, B_END+dy, r, r*.8, 7, .15)}"/>')
A('   </g>')
# photoageing: a collagen bundle frayed and broken where UVA ends
fy = A_END
A(f'   <g class="uv-fray" data-uv-eff="a">')
A(f'    <path class="uv-col uv-col-hurt" d="M{UVA_X-60} {fy+4} C{UVA_X-40} {fy-3} {UVA_X-25} {fy+5} {UVA_X-9} {fy}"/>')
A(f'    <path class="uv-col uv-col-hurt" d="M{UVA_X+9} {fy+2} C{UVA_X+25} {fy+7} {UVA_X+45} {fy-3} {UVA_X+66} {fy+3}"/>')
A(f'    <path class="uv-frayl" d="M{UVA_X-10} {fy-3} l6 -5 M{UVA_X-10} {fy+1} l7 1 M{UVA_X-11} {fy+4} l5 5 M{UVA_X+10} {fy-1} l-6 -5 M{UVA_X+10} {fy+3} l-7 1 M{UVA_X+11} {fy+6} l-5 5"/>')
A('   </g>')
A('  </g>')

# ---------------- sun ----------------
A('  <g class="uv-sun" aria-hidden="true">')
A('    <circle class="uv-sunglow" cx="188" cy="44" r="62"/>')
A(f'    <path class="uv-sunc" d="{blob(188, 44, 21, 21, 10, .05)}"/>')
rays = []
for i in range(12):
    a = 2 * math.pi * i / 12 + .13
    r1, r2 = 27, 36 + (5 if i % 2 else 0)
    rays.append(f"M{f(188 + r1*math.cos(a))} {f(44 + r1*math.sin(a))} L{f(188 + r2*math.cos(a))} {f(44 + r2*math.sin(a))}")
A(f'    <path class="uv-rays" d="{" ".join(rays)}"/>')
A('  </g>')

# ---------------- sunscreen film (thick = test amount; thin = real life, patchy) ----------------
A('  <g class="uv-film uv-film-thick" aria-hidden="true">')
fpts = [(x, 140 + 1.6 * math.sin(x / 17) + R.uniform(-.6, .6)) for x in range(10, 441, 18)]
A(f'    <path class="uv-cream" d="M10 {SURF} V{f(fpts[0][1])} ' + smooth(fpts) + f' V{SURF}Z"/>')
for i in range(26):
    x = 16 + i * 16.5 + R.uniform(-3, 3); y = 146 + R.uniform(-3, 3)
    A(f'    <circle class="uv-part" cx="{f(x)}" cy="{f(y)}" r="{f(R.uniform(1.4, 2.4))}"/>')
A('  </g>')
A('  <g class="uv-film uv-film-thin" aria-hidden="true">')
segs = [(10, 98), (142, 228), (268, 330), (354, 440)]   # gaps over each ray: missed spots let UV straight in
for (a, b) in segs:
    pts = [(x, 147.5 + 1.2 * math.sin(x / 11) + R.uniform(-.5, .5)) for x in range(a, b + 1, 10)]
    if pts[-1][0] != b: pts.append((b, 148))
    A(f'    <path class="uv-cream" d="M{a} {SURF} L{f(pts[0][0])} {f(pts[0][1])} ' + smooth(pts) + f' L{b} {SURF}Z"/>')
    for x in range(a + 6, b - 3, 14):
        A(f'    <circle class="uv-part" cx="{x}" cy="{f(149.5 + R.uniform(-.8, .8))}" r="1.3"/>')
A('  </g>')

# ---------------- rays ----------------
def ray(cls, x, lam, amp, y0, y1, extra=""):
    d = sine(x, y0, y1, lam, amp)
    return d
B_SKY = sine(UVB_X, SURF - 4 - 5 * LAM_B, SURF - 4, LAM_B, 6.5)
A_SKY = sine(UVA_X, SURF - 4 - 3 * LAM_A, SURF - 4, LAM_A, 9)
B_IN = sine(UVB_X, SURF - 4, B_END, LAM_B, 6.5)  # starts where the sky part ends, in phase
A_IN = sine(UVA_X, SURF - 4, A_END, LAM_A, 9)
A('  <defs>'
  f'<path id="uv-sunscreen-rb" pathLength="100" d="{B_SKY}"/><path id="uv-sunscreen-ra" pathLength="100" d="{A_SKY}"/>'
  f'<path id="uv-sunscreen-rbi" pathLength="100" d="{B_IN}"/><path id="uv-sunscreen-rai" pathLength="100" d="{A_IN}"/></defs>')
def use(cls, ref): return f'<use class="{cls}" href="#uv-sunscreen-{ref}"/>'
A('  <g class="uv-rayset" aria-hidden="true">')
A('    ' + use("uv-ray uv-b", "rb") + use("uv-ray uv-a", "ra") + use("uv-pk uv-pk-b", "rb") + use("uv-pk uv-pk-a", "ra"))
A('    <g class="uv-in" data-uv-in="b">' + use("uv-under", "rbi") + use("uv-ray uv-rin-b", "rbi") + use("uv-pk uv-pk-bin", "rbi") + '</g>')
A('    <g class="uv-in" data-uv-in="a">' + use("uv-under", "rai") + use("uv-ray uv-rin-a", "rai") + use("uv-pk uv-pk-ain", "rai") + '</g>')
A('  </g>')
# bounced (scattered) and absorbed UV at the film: only when sunscreen is on
A('  <g class="uv-bounce" aria-hidden="true">')
A(f'    <g class="uv-bb"><path class="uv-ray uv-b" d="{sine(0, 0, 40, LAM_B*.9, 4.5)}" transform="translate({UVB_X-6} {SURF-10}) rotate(150)"/>'
  f'<path class="uv-ray uv-b" d="{sine(0, 0, 34, LAM_B*.9, 4.5)}" transform="translate({UVB_X+8} {SURF-10}) rotate(-145)"/></g>')
A(f'    <g class="uv-ba"><path class="uv-ray uv-a" d="{sine(0, 0, 44, LAM_A*.8, 6)}" transform="translate({UVA_X+8} {SURF-10}) rotate(-140)"/></g>')
A(f'    <g class="uv-heat"><path d="M{UVB_X-30} 136 q3 -5 0 -10 t0 -10 M{UVB_X+30} 138 q3 -5 0 -10 t0 -10 M{UVA_X-28} 136 q3 -5 0 -10 t0 -10"/></g>')
A('  </g>')

# ---------------- labels (skin panel) ----------------
A('  <g class="uv-labs">')
A(f'    <text class="lab halo" x="{UVB_X-16}" y="70" text-anchor="end">UVB</text>')
A(f'    <text class="lab-sub halo uv-nm" x="{UVB_X-16}" y="92" text-anchor="end">280–315 nm</text>')
A(f'    <text class="lab halo" x="{UVA_X+18}" y="70">UVA</text>')
A(f'    <text class="lab-sub halo uv-nm" x="{UVA_X+18}" y="92">315–400 nm</text>')
A(f'    <text class="hand halo uv-short" x="{UVB_X-16}" y="116" text-anchor="end">short waves</text>')
A(f'    <text class="hand halo uv-short" x="{UVA_X+18}" y="116">longer waves</text>')
A('    <text class="lab halo uv-filmlab" x="432" y="134" text-anchor="end" data-uv-filmlab>sunscreen</text>')
A('    <text class="lab halo uv-layer" x="432" y="214" text-anchor="end">epidermis</text>')
A('    <text class="lab halo uv-layer" x="432" y="324" text-anchor="end">dermis</text>')
A(f'    <text class="lab halo uv-eff" x="{UVB_X+32}" y="198" data-uv-eff="b">vitamin D</text>')
A(f'    <text class="lab halo uv-eff uv-burnlab" x="{UVB_X+32}" y="232" data-uv-eff="b">sunburn</text>')
A(f'    <text class="lab halo uv-eff uv-agelab" x="{UVA_X}" y="{A_END+36}" text-anchor="middle" data-uv-eff="a">photoageing</text>')
A('  </g>')

# ---------------- window glass vignette ----------------
GX = 540
A('  <g class="uv-win" aria-hidden="true">')
A('    <path class="uv-winbg" d="M462 30 C520 26 590 28 630 31 L631 446 C580 449 520 447 461 445Z"/>')
A('   <g class="ink">')
A(f'    <path class="uv-frame" d="M{GX-11} 48 L{GX+11} 48 L{GX+11} 430 L{GX-11} 430Z"/>')
A(f'    <path class="uv-pane" d="M{GX-4} 56 L{GX+4} 56 L{GX+4} 422 L{GX-4} 422Z"/>')
A(f'    <path class="uv-glint" d="M{GX-1} 90 L{GX-1} 130 M{GX-1} 142 L{GX-1} 152"/>')
A('   </g>')
WB = sine(166, 468, GX - 9, LAM_B, 6, vertical=False)
WA1 = sine(298, 468, GX - 9, LAM_A, 8.5, vertical=False)
WA2 = sine(298, GX + 9, 628, LAM_A, 8.5, vertical=False)
A(f'    <defs><path id="uv-sunscreen-wb" pathLength="100" d="{WB}"/><path id="uv-sunscreen-wa1" pathLength="100" d="{WA1}"/><path id="uv-sunscreen-wa2" pathLength="100" d="{WA2}"/></defs>')
A('    ' + use("uv-ray uv-b", "wb") + use("uv-pk uv-pk-wb", "wb"))
A('    ' + use("uv-ray uv-a", "wa1") + use("uv-ray uv-a uv-through", "wa2") + use("uv-pk uv-pk-wa1", "wa1") + use("uv-pk uv-pk-wa2 uv-through", "wa2"))
A('  </g>')
A('  <g class="uv-winlabs">')
A('    <text class="hand uv-wintitle" x="546" y="28" text-anchor="middle">window glass</text>')
A('    <text class="hand uv-side" x="470" y="70">outside</text>')
A('    <text class="hand uv-side" x="624" y="70" text-anchor="end">inside</text>')
A('    <text class="lab halo" x="470" y="142">UVB</text>')
A('    <text class="lab-sub halo uv-wsub" x="556" y="196">mostly</text>')
A('    <text class="lab-sub halo uv-wsub" x="556" y="218">stopped</text>')
A('    <text class="lab halo" x="470" y="274">UVA</text>')
A('    <text class="lab-sub halo uv-wsub" x="556" y="336">some</text>')
A('    <text class="lab-sub halo uv-wsub" x="556" y="358">gets in</text>')
A('  </g>')
A('  <text class="hand uv-nts" x="632" y="472" text-anchor="end">not to scale</text>')
A('</svg>')
# phone version of the window vignette: wide and short (the main SVG drops its right-hand vignette below 560px)
A('<svg class="uv-glass-sm" viewBox="0 0 450 164" aria-hidden="true" focusable="false">')
A('  <path class="uv-winbg" d="M8 8 C120 5 330 6 442 9 L443 158 C330 161 120 160 7 157Z"/>')
A('  <g class="ink"><path class="uv-frame" d="M214 12 L236 12 L236 154 L214 154Z"/><path class="uv-pane" d="M221 18 L229 18 L229 148 L221 148Z"/></g>')
SB = sine(70, 22, 212, LAM_B, 6, vertical=False)
SA1 = sine(132, 22, 212, LAM_A, 8.5, vertical=False)
SA2 = sine(132, 238, 438, LAM_A, 8.5, vertical=False)
A(f'  <defs><path id="uv-sunscreen-sb" pathLength="100" d="{SB}"/><path id="uv-sunscreen-sa1" pathLength="100" d="{SA1}"/><path id="uv-sunscreen-sa2" pathLength="100" d="{SA2}"/></defs>')
A('  ' + use("uv-ray uv-wb", "sb") + use("uv-pk uv-pk-wb", "sb"))
A('  ' + use("uv-ray uv-a", "sa1") + use("uv-ray uv-a uv-through", "sa2") + use("uv-pk uv-pk-wa1", "sa1") + use("uv-pk uv-pk-wa2 uv-through", "sa2"))
A('  <text class="lab halo" x="22" y="48">UVB</text><text class="lab halo" x="22" y="110">UVA</text>')
A('  <text class="hand uv-side" x="206" y="40" text-anchor="end">outside</text><text class="hand uv-side" x="246" y="40">inside</text>')
A('  <text class="lab-sub uv-wsub" x="248" y="78">mostly stopped</text><text class="lab-sub uv-wsub" x="248" y="112">some gets in</text>')
A('  <text class="hand uv-wintitle" x="436" y="40" text-anchor="end">window glass</text>')
A('</svg>')

def squeeze(l):
    """Round tissue coordinates to whole units (rays and labels keep their decimals): keeps the SVG under ~40 KB."""
    if 'id="uv-sunscreen-' in l or '<text' in l or 'uv-ray' in l: return l
    l = re.sub(r'(\d+)\.(\d)', lambda m: str(int(m.group(1)) + (1 if int(m.group(2)) >= 5 else 0)), l)
    return l
out = [squeeze(l) for l in out]
svg = "\n".join(out)
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/uv-sunscreen.html'
s = p.read_text()
pat = r'<svg viewBox="0 0 640 4\d\d".*?</svg>(\s*<svg class="uv-glass-sm".*?</svg>)?'
assert re.search(pat, s, flags=re.S), "svg block not found"
p.write_text(re.sub(pat, lambda m: svg, s, count=1, flags=re.S))
print(len(svg), "bytes of SVG")
