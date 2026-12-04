"""Generate the organic SVG for layouts/partials/explainers/supplement-journey.html (replaces the <svg>...</svg> block).
The SVG keeps Hugo template expressions ({{ ... }}) for the selected supplement, so it is written as a template fragment.
Scene: a torso with mouth, oesophagus, stomach, liver, small intestine and colon; a magnifier on the small-intestine wall
(villi with capillaries and lacteals); a blood vessel carrying the dose up to a patch of skin. Below: the 24-hour clock
(only for zinc and magnesium). Hooks for CSS/JS: svg[data-kind][data-id][data-clock], [data-sj-n1] [data-sj-n2] [data-sj-arrow],
.sj-x-<kind> extras, .sj-dose (travelling dose), .sj-liv (vitamin A store), .sj-clock.
Arrow targets (note sits at x 330, y 422-448): keep in sync with $stom/$gut/$blood/$cap/$liver in the partial."""
import math, random, re, pathlib

R = random.Random(23)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def smooth(points, closed=False):
    pts = points
    n = len(pts)
    d = []
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        if closed:
            p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        else:
            p0 = pts[i - 1] if i else pts[i]
            p1, p2 = pts[i], pts[i + 1]
            p3 = pts[i + 2] if i + 2 < n else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)
def line(p): return f"M{f(p[0][0])} {f(p[0][1])} " + smooth(p)
def loop(p): return f"M{f(p[0][0])} {f(p[0][1])} " + smooth(p, True) + "Z"
def blob(cx, cy, rx, ry, n=8, jit=.12, rot=0):
    c, s_ = math.cos(rot), math.sin(rot); pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; k = 1 + R.uniform(-jit, jit)
        x, y = rx * k * math.cos(a), ry * k * math.sin(a)
        pts.append((cx + x * c - y * s_, cy + x * s_ + y * c))
    return loop(pts)

out = []
A = out.append
A('<svg viewBox="0 0 600 {{ cond $clock 770 470 }}" role="img" aria-labelledby="supplement-journey-t supplement-journey-d" data-sj-svg data-kind="{{ $s.kind }}" data-id="{{ $s.id }}" data-clock="{{ cond $clock 1 0 }}">')
A('  <title id="supplement-journey-t">The route from capsule to skin</title>')
A('  <desc id="supplement-journey-d">A hand-drawn body. A capsule is swallowed at the mouth, travels down the gullet and opens in the stomach, then passes into the coiled small intestine, framed by the large intestine; the liver sits beside the stomach. A magnifying circle shows the small-intestine wall: finger-like villi, each with a red capillary and a pale lymph vessel (lacteal), where the dose crosses into the body. A blood vessel then carries it up to a patch of skin, into the dermis. The chosen supplement adds its own detail: collagen broken into small peptides; fat-soluble vitamins riding with fat droplets from a meal into the lacteals; iron crowding out zinc at the gut wall; magnesium clumping with an antibiotic; vitamin C carriers filling up so extra is lost; vitamin A stored in the liver. A handwritten note and arrow mark the step that matters. For zinc and magnesium, a 24-hour clock shows the antibiotic taken first and minerals at least 2 hours later. Not to scale.</desc>')
A('  <defs><marker id="supplement-journey-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="sj-ah"/></marker>'
  '<clipPath id="supplement-journey-zoom"><circle cx="410" cy="300" r="86"/></clipPath></defs>')

# ---------------- body ----------------
A('  <g class="sj-body" aria-hidden="true">')
torso = [(150, 96), (196, 104), (236, 120), (246, 170), (240, 240), (234, 300), (244, 372), (250, 452), (52, 452), (58, 372), (66, 300), (60, 240), (54, 170), (64, 120), (104, 104)]
A(f'    <path class="sj-skin wash" d="{loop(torso)}"/>')
A(f'    <path class="sj-skin" d="{blob(150, 44, 31, 37, 10, .04)}"/>')
A('    <path class="sj-neck" d="M137 76 C138 86 137 94 134 102 M163 76 C162 86 163 94 166 102"/>')
A('   <g class="ink">')
A(f'    <path class="sj-outline" d="{line(torso[1:8])} M{f(torso[8][0])} {f(torso[8][1])} {smooth(torso[8:15])}"/>')
A('    <path class="sj-lips" d="M140 60 C146 64 154 64 160 60 C154 58 146 58 140 60Z"/>')
# liver (viewer's left = the person's right), behind the stomach
liver = [(66, 152), (112, 138), (170, 146), (186, 158), (164, 176), (126, 198), (88, 206), (70, 190)]
A(f'    <path class="sj-liver" d="{loop(liver)}"/>')
# colon frame
colon = [(92, 412), (84, 360), (82, 300), (88, 262), (120, 252), (160, 250), (204, 252), (226, 266), (228, 320), (226, 372), (204, 398), (172, 410), (156, 440)]
A(f'    <path class="sj-colon" d="{line(colon)}"/>')
A(f'    <path class="sj-haustra" d="{line(colon)}"/>')
# oesophagus
oes = [(150, 66), (150, 96), (153, 128), (164, 152), (182, 164)]
A(f'    <path class="sj-oes" d="{line(oes)}"/><path class="sj-oesin" d="{line(oes)}"/>')
# stomach (J-shape, on the viewer's right)
stom = [(180, 160), (196, 146), (222, 150), (238, 174), (236, 206), (220, 228), (194, 238), (170, 236), (164, 226), (182, 218), (196, 204), (192, 180)]
A(f'    <path class="sj-stom" d="{loop(stom)}"/>')
A('    <path class="sj-rugae" d="M200 166 C210 176 206 190 216 200 M212 160 C224 172 220 188 228 198 M188 222 C198 216 210 220 220 212"/>')
# small intestine: one long tube winding through the abdomen, from the pylorus
si = [(166, 232), (150, 246), (130, 262), (108, 270), (110, 288), (150, 284), (196, 278), (208, 296), (184, 306), (132, 304), (104, 312), (108, 332), (150, 330), (198, 326), (210, 344), (180, 356), (130, 354), (106, 366), (126, 384), (170, 386), (196, 396)]
A(f'    <path class="sj-si" d="{line(si)}"/><path class="sj-siin" d="{line(si)}"/>')
A('   </g>')
A('    <text class="hand halo sj-hn" x="112" y="182" text-anchor="middle">liver</text>')
A('    <text class="hand halo sj-hn" x="186" y="34">mouth</text>')
A('  </g>')
# vitamin A store in the liver (shown for vitamin A)
A('  <g class="sj-liv" aria-hidden="true">')
for (x, y) in [(90, 168), (106, 160), (128, 158), (146, 164), (98, 188), (140, 178), (118, 196)]:
    A(f'    <circle cx="{x}" cy="{y}" r="4"/>')
A('  </g>')

# ---------------- magnifier on the gut wall ----------------
A('  <g class="sj-zoomlines" aria-hidden="true"><path d="M206 296 L336 254 M206 322 L340 350"/><circle class="sj-zring0" cx="206" cy="309" r="16"/></g>')
A('  <g class="sj-zoom" clip-path="url(#supplement-journey-zoom)" aria-hidden="true">')
A('    <rect class="sj-lumen" x="320" y="210" width="180" height="180"/>')
A('   <g class="ink">')
A('    <path class="sj-wall" d="M320 334 C360 330 380 338 410 334 S470 330 500 336 V390 H320Z"/>')
VX = [352, 391, 430, 469]
for i, x in enumerate(VX):
    tip = 262 + (i % 2) * 8
    v = [(x - 15, 336), (x - 16, 300), (x - 12, tip + 10), (x, tip), (x + 12, tip + 10), (x + 16, 300), (x + 15, 336)]
    A(f'    <path class="sj-villus" d="{line(v)}"/>')
    A(f'    <path class="sj-vcap" d="M{x-8} 340 C{x-10} 310 {x-7} {tip+14} {x} {tip+8} C{x+7} {tip+14} {x+10} 310 {x+8} 340"/>')
    A(f'    <path class="sj-lac" d="M{x} 340 V{tip+18}"/>')
    for k in range(6):  # epithelial cells along the villus surface
        yy = 330 - k * 11
        A(f'    <path class="sj-epc" d="M{x-15} {yy} l5 -1 M{x+15} {yy} l-5 -1"/>')
A('    <path class="sj-zves" d="M320 364 C360 358 400 368 440 362 S490 358 500 360"/>')
A('    <path class="sj-zlym" d="M320 350 C370 346 420 352 500 348"/>')
A('   </g>')
for (x, y) in [(340, 232), (372, 222), (420, 228), (452, 238), (396, 246)]:
    A(f'    <path class="sj-chyme" d="{blob(x, y, 4, 3, 6, .2)}"/>')
A('  </g>')
A('  <circle class="sj-zring" cx="410" cy="300" r="86"/>')
A('  <text class="hand halo sj-hn" x="412" y="324" text-anchor="middle">villi</text>')

# ---------------- blood vessel up to the skin ----------------
A('  <g class="sj-vein" aria-hidden="true">')
ves = [(478, 352), (520, 346), (552, 330), (562, 280), (560, 220), (552, 176), (540, 148)]
A(f'    <path class="sj-ves" d="{line(ves)}"/><path class="sj-vesin" d="{line(ves)}"/>')
A('  </g>')
# skin patch
A('  <g class="sj-skinpatch" aria-hidden="true">')
A('    <path class="sj-derm" d="M470 60 H592 V168 C560 172 500 166 470 170Z"/>')
A('   <g class="ink">')
A('    <path class="sj-epi" d="M470 40 H592 V74 C580 72 572 86 560 86 C548 86 540 70 528 70 C516 70 508 86 496 86 C484 86 478 74 470 74Z"/>')
for x in range(476, 592, 12):
    A(f'    <rect class="sj-brick" x="{x}" y="{40 + (x // 12) % 2}" width="10" height="5" rx="2"/>')
A('    <path class="sj-scap" d="M532 160 C530 130 532 100 540 92 C548 100 552 130 548 156"/>')
A(f'    <path class="sj-col" d="M470 120 C500 112 520 128 550 118 S580 112 592 118 M470 146 C500 140 530 152 560 144 S584 140 592 144"/>')
A('   </g>')
A('  </g>')

# ---------------- kind-specific extras ----------------
A('  <g class="sj-x sj-x-pep" aria-hidden="true">')
chain = [(186, 188), (196, 180), (206, 188), (216, 180), (226, 188), (214, 200)]
A('    ' + "".join(f'<circle cx="{x}" cy="{y}" r="4.5"/>' for x, y in chain))
A('    <path class="sj-snip" d="M201 178 l0 14 M221 178 l0 14"/>')
for (x, y) in [(350, 238), (408, 230), (444, 246)]:
    A(f'    <circle cx="{x}" cy="{y}" r="4.5"/><circle cx="{x+9}" cy="{y-3}" r="4.5"/>')
for (x, y) in [(522, 346), (558, 300), (561, 240)]:
    A(f'    <circle cx="{x}" cy="{y}" r="3.6"/><circle cx="{x+6}" cy="{y-5}" r="3.6"/>')
A('    <text class="hand halo sj-xt" x="406" y="204" text-anchor="middle">digested to small pieces</text>')
A('  </g>')
A('  <g class="sj-x sj-x-fat" aria-hidden="true">')
for (x, y, r) in [(206, 194, 8), (220, 214, 6), (192, 214, 5)]:
    A(f'    <circle class="sj-oil" cx="{x}" cy="{y}" r="{r}"/><circle class="sj-shine" cx="{x - r*.35:.1f}" cy="{y - r*.35:.1f}" r="{r*.3:.1f}"/>')
for (x, y) in [(346, 236), (382, 226), (426, 236), (458, 230)]:
    A(f'    <circle class="sj-mic" cx="{x}" cy="{y}" r="7"/><circle class="sj-micc" cx="{x}" cy="{y}" r="2.6"/>')
A('    <text class="hand halo sj-xt" x="406" y="204" text-anchor="middle">rides in with fat, into the lymph</text>')
A('  </g>')
A('  <g class="sj-x sj-x-fe" aria-hidden="true">')
for i, (x, y) in enumerate([(338, 262), (376, 250), (414, 242), (446, 258), (482, 270), (396, 228)]):
    A(f'    <g class="sj-fe"><circle cx="{x}" cy="{y}" r="9"/><text x="{x}" y="{y + 4.5}" text-anchor="middle">Fe</text></g>')
A('    <g class="sj-zn"><circle cx="356" cy="232" r="9"/><text x="356" y="236.5" text-anchor="middle">Zn</text></g>')
A('    <text class="hand halo sj-xt" x="406" y="204" text-anchor="middle">iron crowds out zinc</text>')
A('  </g>')
A('  <g class="sj-x sj-x-abx" aria-hidden="true">')
A('    <path class="sj-pill" d="M380 232 h30 a9 9 0 0 1 0 18 h-30 a9 9 0 0 1 0 -18Z"/><path class="sj-pillh" d="M395 232 v18"/>')
for (x, y) in [(372, 226), (420, 226), (368, 254), (424, 256), (396, 224), (396, 258)]:
    A(f'    <circle class="sj-mg" cx="{x}" cy="{y}" r="5"/>')
A('    <text class="hand halo sj-xt" x="406" y="204" text-anchor="middle">magnesium grabs the antibiotic</text>')
A('  </g>')
A('  <g class="sj-x sj-x-sat" aria-hidden="true">')
for x in VX:
    A(f'    <path class="sj-gate" d="M{x-6} {270 + (VX.index(x) % 2) * 8 - 2} a6 6 0 0 0 12 0"/><circle class="sj-c" cx="{x}" cy="{264 + (VX.index(x) % 2) * 8}" r="4"/>')
for (x, y) in [(340, 236), (366, 228), (392, 238), (418, 230), (444, 240), (470, 232)]:
    A(f'    <circle class="sj-c sj-cx" cx="{x}" cy="{y}" r="4"/>')
A('    <path class="sj-lost" d="M440 222 C470 214 488 220 498 230" marker-end="url(#supplement-journey-head)"/>')
A('    <text class="hand halo sj-xt" x="406" y="204" text-anchor="middle">carriers full: the extra is lost</text>')
A('  </g>')
A('  <g class="sj-x sj-x-easy" aria-hidden="true">')
for (x, y) in [(350, 250), (392, 244), (432, 252), (470, 258), (372, 290), (412, 300), (452, 296)]:
    A(f'    <circle class="sj-n" cx="{x}" cy="{y}" r="4"/>')
A('    <text class="hand halo sj-xt" x="406" y="204" text-anchor="middle">dissolves in water, easily absorbed</text>')
A('  </g>')

# ---------------- labels, note, arrow ----------------
A('  <g class="sj-labs">')
A('    <text class="lab halo" x="250" y="150">1 Stomach</text>')
A('    <path class="leader" d="M248 156 L232 168"/>')
A('    <text class="lab halo" x="410" y="186" text-anchor="middle">2 Small intestine</text>')
A('    <text class="lab halo" x="592" y="404" text-anchor="end">3 Blood</text>')
A('    <text class="lab halo" x="531" y="28" text-anchor="middle">4 Skin</text>')
A('  </g>')
A('  <g class="sj-note">')
A('    <text class="hand halo" x="330" y="424" data-sj-n1>{{ $s.n1 }}</text>')
A('    <text class="hand halo" x="330" y="452" data-sj-n2>{{ $s.n2 }}</text>')
A('    <path class="sj-arrow" d="{{ $s.arrow }}" marker-end="url(#supplement-journey-head)" data-sj-arrow/>')
A('  </g>')
A('  <text class="hand sj-nts" x="592" y="462" text-anchor="end">not to scale</text>')

# ---------------- travelling dose ----------------
A('  <g class="sj-dose" aria-hidden="true">')
A('    <g class="sj-dcap"><path class="sj-dcap1" d="M-13 -6 h13 v12 h-13 a6 6 0 0 1 0 -12Z"/><path class="sj-dcap2" d="M0 -6 h13 a6 6 0 0 1 0 12 h-13Z"/></g>')
A('    <g class="sj-ddot"><circle class="sj-dglow" r="11"/><circle class="sj-dcore" r="5.5"/><circle class="sj-dpep" cx="7" cy="-3" r="4.5"/><circle class="sj-dring" r="9"/></g>')
A('  </g>')

# ---------------- 24-hour clock (zinc, magnesium) ----------------
CY0 = 625
A('  <g class="sj-clock">')
A('    <path class="sj-rule" d="M20 482 C200 478 400 484 580 480"/>')
A(f'    <path class="sj-face" d="{blob(140, CY0, 105, 105, 14, .015)}"/>')
A(f'    <path class="sj-gap" d="M140 {CY0} L230.9 {CY0+52.5} A105 105 0 0 1 192.5 {CY0+90.9}Z"/>')
ticks = []
for h in range(24):
    a = h * math.pi / 12; r1 = 95 if h % 6 else 88
    ticks.append(f"M{f(140 + r1*math.sin(a))} {f(CY0 - r1*math.cos(a))} L{f(140 + 104*math.sin(a))} {f(CY0 - 104*math.cos(a))}")
A(f'    <path class="sj-tick ink-soft" d="{" ".join(ticks)}"/>')
A(f'    <text x="140" y="{CY0-62}" text-anchor="middle" class="sj-num">0</text><text x="206" y="{CY0+8}" text-anchor="middle" class="sj-num">6</text><text x="140" y="{CY0+78}" text-anchor="middle" class="sj-num">12</text><text x="74" y="{CY0+8}" text-anchor="middle" class="sj-num">18</text>')
A(f'    <line class="sj-hand" x1="140" y1="{CY0}" x2="140" y2="{CY0-84}"/>')
A(f'    <circle class="sj-pin" cx="140" cy="{CY0}" r="5"/>')
A(f'    <circle class="sj-mA" cx="230.9" cy="{CY0+52.5}" r="16"/><text x="230.9" y="{CY0+59}" text-anchor="middle" class="sj-mt">A</text>')
A(f'    <circle class="sj-mZ" cx="112.8" cy="{CY0+101.4}" r="16"/><text x="112.8" y="{CY0+108}" text-anchor="middle" class="sj-mt">M</text>')
y = CY0 - 101
A(f'    <text x="270" y="{y}" class="sj-lbl">Antibiotic + minerals</text>')
A(f'    <text x="270" y="{y+38}"><tspan class="sj-lbl">A</tspan>&#160;&#160;antibiotic first,</text>')
A(f'    <text x="300" y="{y+66}">e.g. 08:00</text>')
A(f'    <text x="270" y="{y+104}">then wait at least 2 h</text>')
A(f'    <text x="270" y="{y+142}"><tspan class="sj-lbl">M</tspan>&#160;&#160;zinc, iron, calcium,</text>')
A(f'    <text x="300" y="{y+170}">magnesium: later,</text>')
A(f'    <text x="300" y="{y+198}">e.g. with lunch</text>')
A('  </g>')
A('</svg>')

def squeeze(l):
    if '<text' in l or '{{' in l: return l
    return re.sub(r'(\d+)\.(\d)', lambda m: str(int(m.group(1)) + (1 if int(m.group(2)) >= 5 else 0)), l)
svg = "\n".join(squeeze(l) for l in out)
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/supplement-journey.html'
s = p.read_text()
pat = r'<svg viewBox="0 0 600 \{\{ cond \$clock \d+ \d+ \}\}".*?</svg>'
assert re.search(pat, s, flags=re.S), "svg block not found"
p.write_text(re.sub(pat, lambda m: svg, s, count=1, flags=re.S))
print(len(svg), "bytes of SVG")
