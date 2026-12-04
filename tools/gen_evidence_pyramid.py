"""Generate layouts/partials/explainers/evidence-pyramid.html: the evidence pyramid as a hand-stacked pile of index cards.
Each card is one kind of study; its watercolour wash is the best grade that kind of study can reach on this site.
Hooks kept for static/js/ex/evidence-pyramid.js: .ep-tier[data-i], [data-ep] buttons, [data-ep-out] readout.
Run: python3 tools/gen_evidence_pyramid.py"""
import math, random, pathlib

R = random.Random(23)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

def loop(pts):
    """Closed Catmull-Rom loop through pts."""
    n = len(pts)
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d) + "Z"

def open_path(pts):
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)

def rough_rect(x, y, w, h, j=1.1, step=36, r=5):
    """Hand-cut card outline: a slightly wavy rounded rectangle."""
    pts = []
    def edge(ax, ay, bx, by):
        L = math.hypot(bx - ax, by - ay); n = max(2, int(L / step))
        for k in range(n):
            t = k / n
            pts.append((ax + (bx - ax) * t + R.uniform(-j, j) * (ay != by), ay + (by - ay) * t + R.uniform(-j, j) * (ax != bx)))
    edge(x + r, y, x + w - r, y); edge(x + w, y + r, x + w, y + h - r)
    edge(x + w - r, y + h, x + r, y + h); edge(x, y + h - r, x, y + r)
    return loop(pts)

def wobble_line(x1, y1, x2, y2, j=.8, step=40):
    L = math.hypot(x2 - x1, y2 - y1); n = max(2, int(L / step))
    pts = [(x1 + (x2 - x1) * k / n + (R.uniform(-j, j) if 0 < k < n else 0), y1 + (y2 - y1) * k / n + (R.uniform(-j, j) if 0 < k < n else 0)) for k in range(n + 1)]
    return open_path(pts)

# tiers bottom (0) to top (5): wide label, narrow label, best grade class, hand note
T = [
    ("Lab and animal studies", "Lab &amp; animal", "emerging", "at most emerging"),
    ("Case reports and expert opinion", "Case reports", "emerging", "rarely more than emerging"),
    ("Observational studies", "Observational", "limited", "usually limited at best"),
    ("Randomised controlled trials", "Randomised trials", "moderate", "moderate, or strong"),
    ("Systematic reviews", "Reviews", "strong", "the strongest kind"),
    ("Guidelines", "Guidelines", "strong", "usually strong"),
]
WID = [580, 516, 452, 392, 330, 262]
H, STEP, TOP = 54, 59, 18
CX = 300
ROT = [-.8, 1.1, -1.3, .9, -1.4, 1.6]

def icon(i, x, y):
    """Small ink doodle for each kind of study, centred on x, y (about 34 units)."""
    if i == 0:  # flask with bubbles + mouse tail
        return (f'<path class="ep-ic" d="M{f(x-5)} {f(y-14)}h10M{f(x-3.5)} {f(y-14)}v9l-9 15c-1.5 3 0 5 3 5h19c3 0 4.5-2 3-5l-9-15v-9"/>'
                f'<path class="ep-ic-fill" d="M{f(x-9.5)} {f(y+5)}h19l3.8 6.5c1 2.2 0 3.5-2.5 3.5h-21.6c-2.5 0-3.5-1.3-2.5-3.5z"/>'
                f'<circle class="ep-ic" cx="{f(x+2)}" cy="{f(y-1)}" r="1.6"/><circle class="ep-ic" cx="{f(x-2)}" cy="{f(y+3)}" r="1.1"/>')
    if i == 1:  # speech bubble from one person
        return (f'<circle class="ep-ic" cx="{f(x-9)}" cy="{f(y+1)}" r="4.5"/><path class="ep-ic" d="M{f(x-17)} {f(y+16)}c0-6 4-9 8-9s8 3 8 9"/>'
                f'<path class="ep-ic" d="M{f(x-1)} {f(y-6)}c0-6 4-9 10-9s10 3 10 8-4 8-10 8c-2 0-3.5-.3-5-1l-5 3 1.5-4.5c-1-1.3-1.5-2.8-1.5-4.5z"/>')
    if i == 2:  # magnifying glass over a crowd
        return (''.join(f'<circle class="ep-ic-dot" cx="{f(x+dx)}" cy="{f(y+dy)}" r="2.6"/>' for dx, dy in [(-12, 10), (-5, 12), (2, 10), (9, 12), (-9, 3), (5, 4)])
                + f'<circle class="ep-ic" cx="{f(x-1)}" cy="{f(y-3)}" r="9"/><path class="ep-ic" d="M{f(x+5.5)} {f(y-9.5)}l9-7" stroke-width="3"/>')
    if i == 3:  # coin toss splits people into two groups
        return (f'<ellipse class="ep-ic" cx="{f(x)}" cy="{f(y-10)}" rx="6" ry="6"/><path class="ep-ic" d="M{f(x-3)} {f(y-10)}h6"/>'
                f'<path class="ep-ic" d="M{f(x)} {f(y-3)}v3M{f(x)} {f(y)}l-9 6M{f(x)} {f(y)}l9 6"/>'
                + ''.join(f'<circle class="ep-ic-dot{c}" cx="{f(x+dx)}" cy="{f(y+dy)}" r="2.4"/>' for dx, dy, c in [(-15, 10, ''), (-10, 15, ''), (-5, 10, ''), (5, 10, ' ep-b'), (10, 15, ' ep-b'), (15, 10, ' ep-b')]))
    if i == 4:  # stack of papers pooled into one
        return (f'<path class="ep-ic ep-sheet" d="M{f(x-13)} {f(y-8)}l14-5 12 4-14 5z"/><path class="ep-ic ep-sheet" d="M{f(x-13)} {f(y-2)}l14-5 12 4-14 5z"/>'
                f'<path class="ep-ic ep-sheet" d="M{f(x-13)} {f(y+4)}l14-5 12 4-14 5z"/><path class="ep-ic" d="M{f(x+15)} {f(y+11)}l-4 4M{f(x+15)} {f(y+11)}h-6"/>')
    # clipboard with tick
    return (f'<path class="ep-ic ep-sheet" d="M{f(x-10)} {f(y-11)}h20v26h-20z"/><path class="ep-ic" d="M{f(x-4)} {f(y-13)}h8v4h-8z"/>'
            f'<path class="ep-ic ep-tick" d="M{f(x-5)} {f(y+2)}l4 4 7-9"/>')

out = []; A = out.append
A('{{/* Evidence pyramid as a hand-stacked pile of index cards. GENERATED by tools/gen_evidence_pyramid.py: edit that, not this file. */}}')
A('<div class="ex__head">')
A('  <p class="ex__title">Not all studies count the same</p>')
A('  <p class="ex__lede">Higher up the pile, a study is less likely to be fooled by chance or bias, and there are fewer of them. Tap a card to see what it is and how it affects a grade here.</p>')
A('</div>')
A('<svg viewBox="0 0 600 470" role="img" aria-labelledby="evidence-pyramid-t evidence-pyramid-d">')
A('  <title id="evidence-pyramid-t">The evidence pyramid, drawn as a pile of index cards</title>')
A('  <desc id="evidence-pyramid-d">A hand-drawn pile of six index cards, widest at the bottom. From the bottom: lab and animal studies, '
  'case reports and expert opinion, observational studies, randomised controlled trials, systematic reviews, and clinical guidelines at the top. '
  'Each card is coloured with the best grade that kind of study can reach on this site: lab and animal studies and case reports reach at most emerging (grey), '
  'observational studies usually limited at best (orange), randomised trials moderate or strong (yellow and green), and systematic reviews and guidelines strong (green). '
  'An arrow on the left says higher cards are more trustworthy; an arrow on the right says lower cards are far more common. A key below shows the five grades, including evidence against.</desc>')
A('  <defs><marker id="evidence-pyramid-hd" viewBox="0 0 12 12" refX="7" refY="6" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1.5L8 6L1.5 10.5" class="ep-ah"/></marker></defs>')

# side notes (static, inked)
A('  <g class="ep-notes" aria-hidden="true">')
A(f'    <path class="hand-line draw" pathLength="1" d="{open_path([(34, 236), (29, 180), (31, 125), (38, 78)])}" marker-end="url(#evidence-pyramid-hd)"/>')
A('    <text class="hand ep-hn" x="22" y="38">more</text><text class="hand ep-hn lab-wide" x="22" y="60">trustworthy</text><text class="hand ep-hn lab-narrow" x="22" y="64">reliable</text>')
A(f'    <path class="hand-line ep-down draw d2" pathLength="1" d="{open_path([(566, 78), (571, 130), (569, 185), (562, 236)])}" marker-end="url(#evidence-pyramid-hd)"/>')
A('    <text class="hand ep-hn" x="580" y="38" text-anchor="end">far more</text><text class="hand ep-hn" x="580" y="64" text-anchor="end">common</text>')
A('  </g>')

# cards: drawn top-down in the DOM? No: bottom first so upper cards overlap lower ones
A('  <g class="ep-pile">')
for i, (wide, narrow, grade, note) in enumerate(T):
    w = WID[i]; x0 = CX - w / 2; y0 = TOP + (5 - i) * STEP
    cyy = y0 + H / 2
    A(f'    <g class="ep-tier ep-g-{grade}" data-i="{i}" style="--r:{ROT[i]}deg;--d:{f(i * .14)}s">')
    A(f'      <path class="ep-shadow" d="{rough_rect(x0 + 4, y0 + 5, w, H)}"/>')
    A(f'      <path class="ep-card" d="{rough_rect(x0, y0, w, H)}"/>')
    if i == 3:  # randomised trials can reach moderate or strong: second wash on the right third
        A(f'      <path class="ep-wash2" d="{rough_rect(x0 + w * .66, y0 + 3, w * .34 - 3, H - 6, .8, 30, 4)}"/>')
    # index-card rule lines (one red margin, faint blue rules)
    A(f'      <path class="ep-rule" d="{wobble_line(x0 + 8, y0 + 36, x0 + w - 8, y0 + 36, .5)}"/>')
    A(f'      <path class="ep-margin" d="{wobble_line(x0 + 50, y0 + 4, x0 + 50, y0 + H - 4, .4, 20)}"/>')
    A(f'      <g class="ep-icon">{icon(i, x0 + 26, cyy)}</g>')
    A(f'      <text class="ep-lab lab-wide" x="{f(x0 + 60)}" y="{f(y0 + 25)}">{wide}</text>')
    A(f'      <text class="hand ep-sub lab-wide" x="{f(x0 + 60)}" y="{f(y0 + 49)}">&#8594; {note}</text>')
    A(f'      <text class="ep-lab lab-narrow" x="{f(CX + 22)}" y="{f(cyy + 9)}" text-anchor="middle">{narrow}</text>')
    A('    </g>')
A('  </g>')

# grade key
ky = TOP + 6 * STEP + 22
A(f'  <g class="ep-key" aria-hidden="true">')
A(f'    <text class="hand ep-kh" x="300" y="{ky}" text-anchor="middle">best grade each card can reach on this site</text>')
keys = [("strong", "Strong"), ("moderate", "Moderate"), ("limited", "Limited"), ("emerging", "Emerging"), ("against", "Against")]
kx = 22
for g, name in keys:
    A(f'    <path class="ep-sw ep-g-{g}" d="{rough_rect(kx, ky + 12, 104, 30, .9, 26, 6)}"/>')
    A(f'    <text class="ep-kl" x="{kx + 52}" y="{ky + 34}" text-anchor="middle">{name}</text>')
    kx += 114
A(f'    <text class="hand ep-kn" x="586" y="{ky + 66}" text-anchor="end">against = good studies found it doesn\'t work</text>')
A('  </g>')
A('</svg>')
A('''<div class="ex__controls" role="group" aria-label="Choose a level">
  <button type="button" class="ex__btn" data-ep="5">Guidelines</button>
  <button type="button" class="ex__btn" data-ep="4">Systematic reviews</button>
  <button type="button" class="ex__btn" data-ep="3" aria-pressed="true">Randomised trials</button>
  <button type="button" class="ex__btn" data-ep="2">Observational</button>
  <button type="button" class="ex__btn" data-ep="1">Case reports</button>
  <button type="button" class="ex__btn" data-ep="0">Lab and animal</button>
</div>
<p class="ex__readout" aria-live="polite" data-ep-out>Randomised controlled trial: people are split at random between the treatment and a comparison, so the groups differ only by chance. Good trials of the same outcome can earn a moderate or strong grade here.</p>
<figcaption>How the grades on this site use these levels is set out below. Strong usually needs a guideline or a systematic review of good trials that agree.</figcaption>''')
p = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/evidence-pyramid.html'
p.write_text("\n".join(out) + "\n")
print(p, len("\n".join(out)), "bytes")
