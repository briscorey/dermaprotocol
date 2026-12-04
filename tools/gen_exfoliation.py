"""Generate the organic SVG + CSS for the exfoliation explainer.
Writes the <svg> block in layouts/partials/explainers/exfoliation.html and the whole of assets/css/ex/exfoliation.css.
Hooks kept for static/js/ex/exfoliation.js: .ex-stage[data-acid=both|gly|lac|man|sal][data-level=0..3] around the svg.

Picture (viewBox 600 x 494): label column x 0-118; drawing x 125-592.
  air 0-90 · stratum corneum 92-210 (5 rows of corneocytes riveted together by corneodesmosomes)
  · living epidermis 212-~330 · dermis below with a sebaceous gland · a follicle (pore) at x ~385-490
  filled with sebum and plugged at the top by stuck cells (a blackhead with a dark tip)."""
import math, random, re, pathlib

R = random.Random(23)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def g(v): return str(int(round(v)))

def loop(pts, prec=g):
    n = len(pts)
    d = [f"M{prec(pts[0][0])} {prec(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{prec(c1[0])} {prec(c1[1])} {prec(c2[0])} {prec(c2[1])} {prec(p2[0])} {prec(p2[1])}")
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

def plate(x0, x1, y, h):
    """A flattened dead cell (corneocyte): long thin plate, blunt tapered ends, slightly wavy edges."""
    w = x1 - x0
    n = max(2, int(w / 24))
    top = [(x0 + 3 + (w - 6) * i / n, y + R.uniform(-.7, .7)) for i in range(n + 1)]
    bot = [(x1 - 3 - (w - 6) * i / n, y + h + R.uniform(-.7, .7)) for i in range(n + 1)]
    return loop(top + [(x1 + .5, y + h / 2)] + bot + [(x0 - .5, y + h / 2)])

XL, XR = 125, 592
PL, PR = 384, 490          # pore mouth (edges of the stratum corneum on either side)
ROW0, PITCH, CH, NROW = 94, 24, 17, 5
def rt(r): return ROW0 + PITCH * r
def wave(x): return 322 + 10 * math.sin(math.pi * (x - 125) / 64)
SC_BOT = rt(NROW - 1) + CH + 3     # ~210

out = []
A = out.append
A('<svg viewBox="0 0 600 494" role="img" aria-labelledby="exfoliation-t exfoliation-d">')
A('  <title id="exfoliation-t">Where AHAs and BHA work</title>')
A('  <desc id="exfoliation-d">A hand-drawn cross-section of the outer skin. Five rows of flat dead cells (the stratum corneum) are held together by small protein rivets (desmosomes); below them are living skin cells with nuclei, then the dermis. On the right a pore (hair follicle) runs down into the skin: an oil gland at its side fills it with oil, and its opening is blocked by a plug of stuck dead cells with a dark tip, a blackhead. Round AHA molecules, which dissolve in water, settle on the surface: the rivets in the top row loosen and old cells curl up and lift away. Ring-shaped salicylic acid (BHA) molecules, which dissolve in oil, travel down into the oily pore and the plug breaks up. With too much exfoliation the dead layer gets thin and the living cells turn red. Not to scale.</desc>')
RIVET = "M-1.8 -3.4H1.8M-1.8 3.4H1.8M0 -3.4V3.4"
A('  <defs><clipPath id="exfoliation-clip"><rect x="125" y="0" width="467" height="404" rx="6"/></clipPath>'
  f'<path id="exfoliation-rv" d="{RIVET}"/>'
  '<path id="exfoliation-bha" d="M0 -7.5L6.5 -3.75V3.75L0 7.5-6.5 3.75V-3.75Z"/>'
  + "".join(f'<g id="exfoliation-k{v}"><path class="exf-kc" d="{blob(0, 0, rx, ry, 7, .13, R.uniform(-.15, .15))}"/><circle class="exf-nuc" cx="{g(R.uniform(-1.5, 1.5))}" r="{nr}"/></g>'
            for v, (rx, ry, nr) in enumerate([(11, 9, 2.8), (11.5, 8.5, 2.8), (12.5, 7, 2.4), (13, 6.5, 2.2)]))
  + '<g id="exfoliation-g"><path class="exf-kg" d="' + blob(0, 0, 14, 4, 8, .1) + '"/>' + "".join(f'<circle class="exf-nuc" cx="{g(R.uniform(-9, 9))}" cy="{f(R.uniform(-1, 1))}" r="1.1"/>' for _ in range(3)) + '</g>'
  + '</defs>')

# ---------- static anatomy ----------
A('  <g clip-path="url(#exfoliation-clip)" aria-hidden="true">')
A('   <rect class="exf-air" x="125" y="0" width="467" height="200"/>')
A('   <g class="wash"><rect class="exf-derm" x="125" y="300" width="467" height="110"/></g>')
A('   <g class="ink">')
# dermis: collagen bundles and elastic fibres
for i, y in enumerate([350, 372, 394]):
    pts = [(x, y + 5 * math.sin(x / 29 + i * 1.9) + R.uniform(-1.2, 1.2)) for x in range(115, 400, 30)]
    A(f'    <path class="exf-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
for i, y in enumerate([346, 388]):
    pts = [(x, y + 5 * math.sin(x / 29 + i * 1.9)) for x in range(500, 610, 30)]
    A(f'    <path class="exf-col" d="M{f(pts[0][0])} {f(pts[0][1])} {smooth(pts)}"/>')
wpts = [(x, wave(x)) for x in range(XR + 8, XL - 9, -16)]
A(f'    <path class="exf-epi" d="M{XL - 8} {SC_BOT - 2} H{XR + 8} V{f(wave(XR + 8))} {smooth(wpts)} Z"/>')
# living cells: basal (columnar) along the wave, spinous, then granular just under the dead layer
for x in range(XL + 6, XR + 4, 14):
    if PL - 14 < x < PR + 14: continue
    y = wave(x) - 9
    ang = math.degrees(math.atan2(wave(x + 1) - wave(x - 1), 2))
    A(f'    <ellipse class="exf-kb" cx="{x}" cy="{f(y)}" rx="5.5" ry="8" transform="rotate({f(ang)} {x} {f(y)})"/>')
A('    <g class="ex-live-layer">')
for row, (yy, step) in enumerate([(286, 24), (262, 25), (240, 26)]):
    x = XL + 10 + row * 8 + R.uniform(-3, 3)
    while x < XR + 6:
        if not (PL - 16 < x < PR + 16) and yy + 9 < wave(x) - 16:
            A(f'    <use href="#exfoliation-k{min(3, row + R.randint(0, 1))}" x="{g(x)}" y="{g(yy + R.uniform(-1.5, 1.5))}"/>')
        x += step
x = XL + 8
while x < XR + 6:
    if not (PL - 12 < x < PR + 12):
        A(f'    <use href="#exfoliation-g" x="{g(x)}" y="{SC_BOT + 8}"/>')
    x += 29
A('    </g>')
# sebaceous gland (in the dermis, beside the follicle) and its duct
for (gx, gy, r) in [(512, 352, 13), (532, 368, 12), (510, 378, 11), (536, 346, 10), (524, 388, 9)]:
    A(f'    <path class="exf-gland" d="{blob(gx, gy, r, r * .92, 8, .12)}"/>')
A('    <path class="exf-duct" d="M500 360 C492 356 486 352 480 346"/>')
# follicle: funnel-shaped opening, wall of living cells, rounded base
MX = (PL + PR) / 2
def flask(inset, top):
    """Follicle outline: funnel mouth, narrow neck, dilated (sebum-filled) middle, rounded base."""
    L = [(PL - 6 + inset * .8, top), (PL - 1 + inset, 128), (PL - 3 + inset, 174), (PL - 10 + inset, 242), (PL - 6 + inset, 305),
         (PL + 12 + inset, 360), (MX, 394 - inset)]
    Rr = [(2 * MX - x + R.uniform(-1.5, 1.5), y) for x, y in reversed(L[:-1])]
    pts = L + Rr
    return f"M{f(pts[0][0])} {f(pts[0][1])} " + smooth(pts) + "Z"
A(f'    <path class="exf-foll" d="{flask(0, 92)}"/>')
CAN = flask(12, 92)
A(f'    <path class="ex-oil" d="{CAN}"/>')
# sebum droplets glinting in the canal
for (x, y, r) in [(422, 250, 5), (452, 280, 4), (430, 320, 3.5), (458, 226, 3.5), (440, 352, 4)]:
    A(f'    <path class="exf-sebdrop" d="{blob(x, y, r, r, 7, .12)}"/>')
# dead layer: rows of plates with mortar between, interrupted by the pore
for r in range(NROW):
    y0 = 92 if r == 0 else rt(r) - 3.5
    y1 = rt(r) + CH + 3.5 if r < NROW - 1 else SC_BOT
    A(f'    <path class="exf-mortar exf-m{r}" d="M{XL} {f(y0)}H{PL + 4}V{f(y1)}H{XL}Z M{PR - 4} {f(y0)}H{XR}V{f(y1)}H{PR - 4}Z"/>')
# at high exfoliation levels the top rows are gone: hide the follicle mouth above the new, lower surface
A('   </g>')
A(f'   <path class="exf-cover exf-cv2" d="M{PL - 20} 88H{PR + 20}V{rt(1) - 3}H{PL - 20}Z"/><path class="exf-cover exf-cv3" d="M{PL - 20} 88H{PR + 20}V{rt(2) - 3}H{PL - 20}Z"/>')
A('  </g>')

# ---------- cells that move (outside the ink filter so they can animate) ----------
A('  <g clip-path="url(#exfoliation-clip)" aria-hidden="true">')
A('  <g class="ex-sc">')
rivets = []
prev = []
for r in range(NROW):
    for (a, b) in ((XL - 10, PL), (PR, XR + 12)):
        for _ in range(100):
            js = [a + (r % 2) * 22 + R.uniform(-8, 4)] if a < PL else [PR, PR + 10 + (r % 2) * 18 + R.uniform(0, 8)]
            while js[-1] < b - 30:
                js.append(js[-1] + R.uniform(48, 62))
            js[-1] = b
            if all(abs(j - p) > 14 for j in js[1:-1] for p in prev): break
        if a == XL - 10: prevL = js
        else: prevR = js
        for i, (x0, x1) in enumerate(zip(js, js[1:])):
            x0c, x1c = x0 + 2.2, x1 - 2.2
            if x1c - x0c < 14: continue
            d = round(((x0c - XL) / 467) * 2.2 + R.uniform(0, .3), 2)
            A(f'   <path class="ex-c ex-r{r}" style="--d:{d}s" d="{plate(x0c, x1c, rt(r), CH)}"/>')
            # rivets (corneodesmosomes) join this cell to the row below
            if r < NROW - 1:
                for k in (1, 2) if x1c - x0c > 36 else (1,):
                    rx = x0c + (x1c - x0c) * k / (3 if x1c - x0c > 36 else 2)
                    rivets.append((r, rx, rt(r) + CH + 3.5))
    prev = prevL + prevR
A('  </g>')
A('  <g class="ex-rivets">')
for r, x, y in rivets:
    A(f'   <use class="ex-rv ex-v{r}" href="#exfoliation-rv" x="{f(x)}" y="{f(y)}"/>')
A('  </g>')
# the plug: stuck dead cells in the pore mouth, dark (oxidised) at the top = blackhead
A('  <g class="ex-plug">')
plug = [(MX, 99, 30, 7, .04, 1), (MX - 12, 114, 18, 5.5, .25, 0), (MX + 12, 116, 17, 5.5, -.3, 0), (MX - 2, 129, 22, 5.5, .12, 0),
        (MX - 14, 143, 17, 5, -.35, 0), (MX + 13, 145, 17, 5, .3, 0), (MX, 159, 22, 5.5, -.1, 0), (MX - 12, 174, 16, 5, .3, 0), (MX + 12, 176, 15, 5, -.25, 0)]
for i, (x, y, rx, ry, rot, tip) in enumerate(plug):
    A(f'   <path class="exf-pc{" exf-tip" if tip else ""}" style="--d:{i * .35:.2f}s" d="{blob(x, y, rx, ry, 9, .12, rot)}"/>')
A('  </g>')
A('  </g>')

# inflamed living layer (over-exfoliation)
A(f'  <g class="ex-red wash" aria-hidden="true" clip-path="url(#exfoliation-clip)"><path d="{blob(255, 268, 140, 50, 10, .12)}"/><path d="{blob(545, 268, 60, 46, 9, .12)}"/></g>')

A('  <g class="ex-heads" aria-hidden="true">')
A('    <text class="ex-h-aha" x="255" y="28" text-anchor="middle">AHA: surface</text>')
A('    <text class="ex-h-bha" x="470" y="28" text-anchor="middle">BHA: pore</text>')
A('    <text class="hand ex-h-aha ex-hn" x="255" y="50" text-anchor="middle">dissolves in water</text>')
A('    <text class="hand ex-h-bha ex-hn" x="470" y="50" text-anchor="middle">dissolves in oil</text>')
A('  </g>')

# ---------- molecules ----------
A('  <g class="ex-mols ex-m-aha" aria-hidden="true">')
for i, (x, y) in enumerate([(150, 62), (196, 56), (240, 68), (286, 58), (330, 66), (365, 56), (520, 64), (566, 58)]):
    A(f'   <circle cx="{x}" cy="{y + 12}" r="5" style="--i:{i % 3}"/>')
A('  </g>')
A('  <g class="ex-mols ex-m-bha" aria-hidden="true">')
for i, (x, y) in enumerate([(426, 66), (452, 58), (438, 80), (446, 72)]):
    A(f'   <use href="#exfoliation-bha" x="{x}" y="{y}" style="--i:{i}"/>')
A('  </g>')

# ---------- labels ----------
A('  <g class="ex-tags" aria-hidden="true">')
for main, sub, y, ty, nar in [("Dead cells", "stratum corneum", 146, 150, ["Dead", "cells"]),
                              ("Living cells", "epidermis", 264, 268, ["Living", "cells"])]:
    A(f'   <g class="lab-wide"><text class="lab" x="6" y="{y}">{main}</text><text class="lab-sub" x="6" y="{y + 19}">{sub}</text></g>')
    y0 = ty + 8 - 13
    A('   <text class="lab lab-narrow" x="4" y="{}">{}</text>'.format(y0, "".join(f'<tspan x="4" dy="{0 if i == 0 else 27}">{l}</tspan>' for i, l in enumerate(nar))))
    A(f'   <path class="leader" d="M{112} {ty} H{XL + 4}"/>')
A('   <text class="hand halo exf-oilnote" x="437" y="300" text-anchor="middle">oil</text>')
A('   <text class="hand halo exf-glnote" x="584" y="396" text-anchor="end">oil gland</text>')
A('   <text class="hand halo exf-plugnote" x="580" y="80" text-anchor="end">plug</text>')
A(f'   <path class="hand-line exf-plugline" d="M548 76 C530 78 506 86 480 100"/>')
A('   <text class="hand exf-nts" x="133" y="396">not to scale</text>')
A('   <g class="ex-dmg"><path d="M152 230 C200 226 320 226 368 231 C371 244 370 256 366 268 C320 272 200 272 154 268 C150 256 150 242 152 230Z"/><text x="260" y="257" text-anchor="middle">barrier damaged</text></g>')
A('   <use class="ex-rv ex-key-rv" href="#exfoliation-rv" transform="translate(22 428) scale(2.2)"/><text class="exf-key" x="42" y="435">= protein rivet (desmosome)</text>')
A('   <g class="ex-sun exf-sunw"><circle cx="352" cy="428" r="9"/><path d="M352 410v-5M352 446v5M334 428h-5M370 428h5M339 415l-4-4M365 441l4 4M365 415l4-4M339 441l-4 4"/></g>')
A('   <g class="lab-wide"><text class="exf-key exf-spf" x="382" y="420">Exfoliating?</text><text class="exf-key exf-spf" x="382" y="444">Wear SPF every day</text></g>')
A('   <g class="lab-narrow"><g class="ex-sun"><circle cx="22" cy="470" r="9"/><path d="M22 452v-5M22 488v5M4 470h-5M40 470h5M9 457l-4-4M35 483l4 4M35 457l4-4M9 483l-4 4"/></g><text class="exf-key" x="48" y="478">Exfoliating? Wear SPF every day</text></g>')
A('  </g>')
A('</svg>')
svg = "\n".join(out)

S = ".ex--exfoliation"
css = f"""/* Organic exfoliation cross-section (generated by tools/gen_exfoliation.py; edit the generator, not this file). */
{S} svg text{{font-size:21px}}
{S} .ex-heads text{{font-size:22px;font-weight:800;transition:opacity .3s}}
{S} svg text.ex-hn{{font-size:21px;font-weight:600}}
{S} .ex-h-aha:not(.ex-hn){{fill:var(--f-exfoliant)}}{S} .ex-h-bha:not(.ex-hn){{fill:var(--f-antimicrobial)}}
{S} .exf-air{{fill:var(--tx-air)}}
{S} .exf-derm{{fill:var(--tx-dermis)}}
{S} .exf-epi{{fill:var(--tx-epi);stroke:var(--tx-outline);stroke-width:1.6}}
{S} .exf-kb{{fill:var(--tx-cell);stroke:var(--tx-outline);stroke-width:.8}}
.exf-kc{{fill:var(--tx-cell);stroke:var(--tx-outline);stroke-width:.8;fill-opacity:.85}}
.exf-kg{{fill:var(--tx-corneum);stroke:var(--tx-outline);stroke-width:.8}}
.exf-nuc{{fill:var(--tx-nucleus)}}
{S} .exf-gland{{fill:var(--tx-sebum);stroke:var(--tx-outline);stroke-width:1.2}}
{S} .exf-duct{{fill:none;stroke:var(--tx-outline);stroke-width:1.4}}
{S} .exf-foll{{fill:var(--tx-cell);stroke:var(--tx-outline);stroke-width:1.8}}
{S} .ex-oil{{fill:var(--tx-sebum);stroke:var(--tx-outline);stroke-width:1.2}}
{S} .exf-sebdrop{{fill:var(--tx-fat);stroke:var(--tx-fat-line);stroke-width:1}}
{S} .exf-col{{fill:none;stroke:var(--tx-collagen);stroke-width:6;stroke-linecap:round;opacity:.8}}
{S} .exf-mortar{{fill:var(--tx-lipid)}}
{S} .ex-c{{fill:var(--tx-corneum);stroke:var(--tx-outline);stroke-width:1.1;transform-box:fill-box;transform-origin:center;transition:opacity .4s}}
{S} .exf-pc{{fill:var(--tx-corneum);stroke:var(--tx-outline);stroke-width:1.1;transform-box:fill-box;transform-origin:center}}
{S} .exf-tip{{fill:var(--tx-melanin)}}
{S} .ex-rv{{fill:none;stroke:var(--f-antimicrobial);stroke-width:1.8;stroke-linecap:round;transition:opacity .4s}}
{S} .ex-key-rv{{stroke-width:1.2}}
{S} .exf-key{{font-weight:700}}
{S} svg text.exf-nts{{font-size:19px;opacity:.8}}
{S} .ex-mols circle,{S} .ex-mols use{{stroke:var(--tx-outline);stroke-width:1.2;transition:r .3s,opacity .3s}}
{S} .ex-m-aha circle{{fill:var(--f-exfoliant)}}
{S} .ex-m-bha use{{fill:var(--f-antimicrobial-w);stroke:var(--f-antimicrobial);stroke-width:2}}
{S} .ex-sun circle{{fill:var(--hl-moderate);stroke:var(--f-sun);stroke-width:2}}
{S} .ex-sun path{{stroke:var(--f-sun);stroke-width:2.5;stroke-linecap:round}}
{S} .ex-red path{{fill:var(--tx-inflame);opacity:0;transition:opacity .5s}}
{S} .ex-dmg{{display:none}}
{S} .ex-dmg path{{fill:var(--paper);stroke:var(--redpen);stroke-width:2}}
{S} .ex-dmg text{{fill:var(--redpen);font-weight:800}}
/* Which acid: AHA molecules sized by molecule size (glycolic smallest, mandelic largest) */
{S} [data-acid="gly"] .ex-m-aha circle{{r:3.5px}}
{S} [data-acid="lac"] .ex-m-aha circle{{r:5px}}
{S} [data-acid="man"] .ex-m-aha circle{{r:8px}}
{S} [data-acid="sal"] .ex-m-aha,{S} [data-acid="gly"] .ex-m-bha,{S} [data-acid="lac"] .ex-m-bha,{S} [data-acid="man"] .ex-m-bha{{opacity:0}}
{S} [data-acid="sal"] .ex-h-aha,{S} [data-acid="gly"] .ex-h-bha,{S} [data-acid="lac"] .ex-h-bha,{S} [data-acid="man"] .ex-h-bha{{opacity:.3}}
{S} .ex-stage{{--sp:4s}}
{S} [data-acid="gly"]{{--sp:2.8s}}{S} [data-acid="lac"]{{--sp:4s}}{S} [data-acid="man"]{{--sp:6s}}{S} [data-acid="sal"]{{--sp:5s}}
/* Static pose (also the reduced-motion frame): AHA molecules on the surface, loosened top rivets, top cells curling away */
{S} .ex-m-aha circle{{transform:translateY(10px)}}
{S} .ex-m-bha use{{transform:translateY(150px)}}
{S} .ex-m-bha use:nth-child(2){{transform:translateY(205px)}}{S} .ex-m-bha use:nth-child(3){{transform:translateY(250px)}}{S} .ex-m-bha use:nth-child(4){{transform:translateY(100px)}}
{S} .ex-v0{{opacity:.15}}
{S} .ex-r0:nth-of-type(3n+1){{transform:translate(-4px,-12px) rotate(-7deg)}}
{S} [data-level="0"] .ex-v0{{opacity:.5}}
{S} [data-level="2"] .ex-v1,{S} [data-level="3"] .ex-v1,{S} [data-level="3"] .ex-v2,{S} [data-level="3"] .ex-v3{{opacity:.12}}
{S} [data-level="2"] .ex-r0,{S} [data-level="3"] .ex-r0,{S} [data-level="3"] .ex-r1,{S} [data-level="2"] .ex-v0,{S} [data-level="3"] .ex-v0{{opacity:0}}
{S} [data-level="2"] .ex-r1:nth-of-type(3n+1),{S} [data-level="3"] .ex-r2:nth-of-type(3n+1){{transform:translate(-4px,-10px) rotate(-6deg)}}
{S} [data-level="2"] .ex-m-aha circle{{transform:translateY(34px)}}
{S} [data-level="3"] .ex-m-aha circle{{transform:translateY(58px)}}
{S} [data-level="3"] .ex-red path{{opacity:.3}}
{S} .exf-cover{{fill:var(--tx-air);opacity:0;transition:opacity .4s}}{S} [data-level="2"] .exf-cv2,{S} [data-level="3"] .exf-cv3{{opacity:1}}
{S} .exf-mortar{{transition:opacity .4s}}{S} [data-level="2"] .exf-m0,{S} [data-level="3"] .exf-m0,{S} [data-level="3"] .exf-m1{{opacity:0}}
{S} [data-level="3"] .ex-dmg{{display:inline}}
{S} [data-acid="sal"] .exf-pc:nth-child(-n+3),{S} [data-acid="both"] .exf-pc:nth-child(-n+3){{transform:translateY(-14px) rotate(-6deg);opacity:.35}}
/* Motion: molecules arrive, old cells lift off, the plug breaks up */
.ex--live{S} .ex-m-aha circle{{animation:ex-fall 2.4s ease-in infinite;animation-delay:calc(var(--i) * .8s)}}
.ex--live{S} [data-level="2"] .ex-m-aha circle{{animation-name:ex-fall2}}
.ex--live{S} [data-level="3"] .ex-m-aha circle{{animation-name:ex-fall3}}
.ex--live{S} .ex-m-bha use{{animation:ex-dive 3.6s ease-in infinite;animation-delay:calc(var(--i) * .9s)}}
.ex--live{S} .ex-r0{{animation:ex-shed var(--sp) ease-in var(--d) infinite}}
.ex--live{S} .ex-v0{{animation:ex-loosen var(--sp) ease-in infinite}}
.ex--live{S} [data-level="0"] .ex-r0,.ex--live{S} [data-level="0"] .ex-v0{{animation-duration:calc(var(--sp)*2)}}
.ex--live{S} [data-level="2"] .ex-r0,.ex--live{S} [data-level="3"] .ex-r0,.ex--live{S} [data-level="3"] .ex-r1,.ex--live{S} [data-level="2"] .ex-v0,.ex--live{S} [data-level="3"] .ex-v0{{animation:none}}
.ex--live{S} [data-level="2"] .ex-r1,.ex--live{S} [data-level="3"] .ex-r2{{animation:ex-shed var(--sp) ease-in var(--d) infinite}}
.ex--live{S} [data-acid="sal"] .exf-pc,.ex--live{S} [data-acid="both"] .exf-pc{{animation:ex-unplug 4.5s ease-in var(--d) infinite}}
@keyframes ex-fall{{0%{{transform:translateY(-14px);opacity:0}}30%{{opacity:1}}70%,100%{{transform:translateY(10px);opacity:1}}}}
@keyframes ex-fall2{{0%{{transform:translateY(-14px);opacity:0}}30%{{opacity:1}}70%,100%{{transform:translateY(34px);opacity:1}}}}
@keyframes ex-fall3{{0%{{transform:translateY(-14px);opacity:0}}30%{{opacity:1}}70%,100%{{transform:translateY(58px);opacity:1}}}}
@keyframes ex-dive{{0%{{transform:translateY(-6px);opacity:0}}15%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateY(270px);opacity:0}}}}
@keyframes ex-shed{{0%,30%{{transform:none;opacity:1}}80%{{transform:translate(-8px,-30px) rotate(-12deg);opacity:.6}}100%{{transform:translate(-12px,-46px) rotate(-16deg);opacity:0}}}}
@keyframes ex-loosen{{0%,10%{{opacity:1}}40%,100%{{opacity:.12}}}}
@keyframes ex-unplug{{0%,35%{{transform:none;opacity:1}}100%{{transform:translateY(-56px) rotate(-10deg);opacity:0}}}}
{S} .ex-slider{{margin:12px 0 4px}}
{S} .ex-slider label{{display:block;font-size:.95rem;margin-bottom:4px}}
{S} .ex__range{{min-height:40px}}
{S} .ex-scale{{display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:.78rem;color:var(--text-muted)}}
/* Phones: compact labels */
{S} .lab-narrow{{display:none;font-size:27px}}
@media(max-width:560px){{{S} .lab-wide{{display:none}}{S} .lab-narrow{{display:inline}}{S} .ex-tags .leader{{display:none}}{S} .exf-key{{font-size:25px}}{S} .ex-heads text{{font-size:27px}}{S} svg text.ex-hn{{font-size:25px}}{S} .ex-tags text.hand{{font-size:26px}}{S} .exf-sunw{{display:none}}}}
"""
root = pathlib.Path(__file__).resolve().parent.parent
p = root / 'layouts/partials/explainers/exfoliation.html'
s = p.read_text()
assert re.search(r'<svg viewBox="0 0 600 \d+"', s)
s = re.sub(r'<svg viewBox="0 0 600 \d+".*?</svg>', lambda m: svg, s, count=1, flags=re.S)
p.write_text(s)
(root / 'assets/css/ex/exfoliation.css').write_text(css)
print(len(svg), "bytes of SVG,", len(css), "bytes of CSS")
