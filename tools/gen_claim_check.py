"""Generate the claim-check explainer: layouts/partials/explainers/claim-check.html and assets/css/ex/claim-check.css.
"What the label says vs what the trials found" for six skin supplements. The trial results are NOT written here:
the partial reads each supplement page's own audited front matter (evidence_strength and the evidence list), so the
diagram always matches the page. Only the short claim (what it is sold for, from each page's description) and the
"So:" line are written here, and they paraphrase the pages' summary, who_benefits and timeline fields.
Behaviour: static/js/ex/claim-check.js (hand-written). Hooks: [data-cc] buttons, [data-cc-panel] panels, svg[data-g] (grade 0-4),
[data-cc-name] [data-cc-c1] [data-cc-c2] text, svg[data-kind] (bact|caps|fern) for what is in the bottle.

Picture (viewBox 600 x 340): bottle x 36-176 with a speech bubble (the claim) above it; a hype-o-meter gauge centred at 445,250
with five grade bands (against -> strong); dashed needle = the claim, solid needle = this site's grade."""
import math, random, pathlib

R = random.Random(4)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

def smooth(points, closed=False):
    pts = points + (points[:3] if closed else [])
    d = []
    n = len(points)
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = points[i - 1] if (i or closed) else points[i]
        p1, p2 = points[i], points[(i + 1) % n]
        p3 = points[(i + 2) % n] if (closed or i + 2 < n) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)

def loop(pts): return f"M{f(pts[0][0])} {f(pts[0][1])} " + smooth(pts, True) + "Z"

def rrect(x, y, w, h, r=14, j=1.0):
    pts = []
    for (cx, cy, a0) in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        for k in range(3):
            a = math.radians(a0 + k * 45)
            pts.append((cx + r * math.cos(a) + R.uniform(-j, j), cy + r * math.sin(a) + R.uniform(-j, j)))
    return loop(pts)

GX, GY, RO, RI = 445, 250, 100, 60
def P(r, deg): return (GX + r * math.cos(math.radians(deg)), GY - r * math.sin(math.radians(deg)))
def sector(i):
    a0, a1 = 180 - 36 * i, 180 - 36 * (i + 1)
    o = [P(RO + R.uniform(-1, 1), a0 + (a1 - a0) * t / 6) for t in range(7)]
    n = [P(RI + R.uniform(-.6, .6), a1 + (a0 - a1) * t / 6) for t in range(7)]
    return f"M{f(o[0][0])} {f(o[0][1])} " + smooth(o) + f" L{f(n[0][0])} {f(n[0][1])} " + smooth(n) + "Z"

GR = ['against', 'emerging', 'limited', 'moderate', 'strong']
GN = ['Against', 'Emerging', 'Limited', 'Moderate', 'Strong']

ITEMS = [
 ('probiotics', 'Probiotics', 'bact', 'Clear skin', 'from your gut!',
  'Probiotics are sold to improve skin through the "gut-skin axis", the link between gut bacteria and skin.',
  'Differences in gut bacteria have been found in some skin conditions, but whether changing them helps is not established. Strain matters: a result for one strain does not apply to a blend. Most people would gain more from a varied, fibre-rich diet.'),
 ('biotin', 'Biotin', 'caps', 'Grow hair,', 'skin and nails!',
  'Biotin (vitamin B7) is sold for hair, skin and nails, often at many times the daily need.',
  'Biotin helps only if you are deficient, which is rare on a normal diet. High doses can make some blood tests read wrongly, including a heart attack test: tell your doctor and the lab if you take it.'),
 ('glutathione', 'Glutathione', 'caps', 'Lighter,', 'brighter skin!',
  'Glutathione is sold for skin lightening, as pills, drips and injections.',
  'Small oral trials found slight drops in melanin readings, mostly on sun-exposed skin, and the effect fades when you stop. Injections and drips have no good evidence and real risks. Daily sunscreen matters far more for dark spots.'),
 ('hyaluronic-acid-oral', 'Oral HA', 'caps', 'Hydration', 'in a capsule!',
  'Hyaluronic acid capsules are sold for dry skin and fine lines.',
  'Several small trials at 120 mg a day found modest gains in skin moisture, but they were short, mostly in Asian adults, and most were run by manufacturers. Give it 8 to 12 weeks, and stop if you see no difference.'),
 ('selenium', 'Selenium', 'caps', 'An antioxidant', 'skin shield!',
  'Selenium is sold as an antioxidant mineral for skin.',
  'Correcting a real deficiency matters, but if your selenium status is adequate no skin benefit should be expected, and high doses carry a toxicity risk. It is not a way to protect skin from the sun.'),
 ('polypodium-leucotomos', 'Polypodium', 'fern', 'A sunscreen', 'you swallow!',
  'Polypodium leucotomos, a fern extract, is sold as an "oral sunscreen".',
  'Small, short studies show less sunburn redness after UV, but the protection is much smaller than sunscreen. An extra layer at most, never a replacement.'),
]

out = []
A = out.append
A('{{/* Claim check: what a supplement is sold for vs what the trials found. GENERATED by tools/gen_claim_check.py: edit that, not this file.')
A('     The grade and the list of findings are read from each supplement page\'s own front matter (evidence_strength, evidence), so they never drift.')
A('     Focus: a supplement page pre-selects itself; otherwise probiotics. */}}')
A('{{ $f := .focus | default "" }}')
A('{{ $items := slice')
for k, b, kind, c1, c2, claim, so in ITEMS:
    A(f'  (dict "k" "{k}" "b" "{b}" "kind" "{kind}" "c1" "{c1}" "c2" "{c2}" "claim" `{claim}` "so" `{so}`)')
A('}}')
A('{{ $sel := "probiotics" }}{{ range $items }}{{ if eq .k $f }}{{ $sel = $f }}{{ end }}{{ end }}')
A('{{ $gi := dict "against" 0 "emerging" 1 "limited" 2 "moderate" 3 "strong" 4 }}')
A('{{ $gn := dict "against" "Evidence against" "emerging" "Emerging" "limited" "Limited" "moderate" "Moderate" "strong" "Strong" }}')
A('{{ $cur := index (where $items "k" $sel) 0 }}')
A('{{ $cpg := site.GetPage (printf "/supplements/%s" $sel) }}')
A('<div class="ex__head">')
A('  <p class="ex__title">The label says… the trials found…</p>')
A('  <p class="ex__lede">Tap a supplement. The dashed needle points where the marketing points; the solid one swings to this site\'s grade for it, from the trials on its page.</p>')
A('</div>')
A('<svg viewBox="0 0 600 340" role="img" aria-labelledby="claim-check-t claim-check-d" data-g="{{ index $gi $cpg.Params.evidence_strength }}" data-kind="{{ $cur.kind }}">')
A('  <title id="claim-check-t">A supplement\'s claim compared with the evidence, on a hype-o-meter</title>')
A('  <desc id="claim-check-d">A hand-drawn supplement bottle with a speech bubble shouting what it is sold for. Next to it, a half-circle meter with five coloured bands, from evidence against on the left, through emerging, limited and moderate, to strong on the right. A dashed needle, labelled the claim, always points to strong. A solid needle points to this site\'s overall evidence grade for the chosen supplement, taken from its page: limited for probiotics, glutathione, oral hyaluronic acid, selenium and polypodium leucotomos, and emerging for biotin. Below the drawing, two cards set the claim beside what the trials found, outcome by outcome, including outcomes where the evidence is against.</desc>')
A('  <defs><clipPath id="claim-check-glass"><path d="' + rrect(44, 128, 124, 170, 18, .4) + '"/></clipPath></defs>')
# bottle
A('  <g class="cc-bottle" aria-hidden="true">')
A('   <g class="ink">')
A(f'    <path class="cc-glass" d="{rrect(44, 128, 124, 170, 18)}"/>')
A(f'    <path class="cc-neck" d="{rrect(70, 112, 72, 22, 6)}"/>')
A(f'    <path class="cc-cap" d="{rrect(62, 86, 88, 30, 7)}"/>')
A('    <path class="cc-ridge" d="M72 92v18M84 92v18M96 92v18M108 92v18M120 92v18M132 92v18M144 92v18"/>')
A('   </g>')
A('   <g clip-path="url(#claim-check-glass)">')
# contents: bacteria rods, capsules, fern
A('    <g class="cc-k cc-k-bact">')
for i in range(9):
    x, y, a = 64 + (i % 3) * 40 + R.uniform(-6, 6), 150 + (i // 3) * 26 + (100 if i >= 3 else 0) * 0, R.uniform(-40, 40)
    if i >= 3: y = 250 + ((i - 3) // 3) * 24
    A(f'     <g transform="translate({f(x)} {f(y)}) rotate({f(a)})"><rect class="cc-rod" x="-13" y="-5.5" width="26" height="11" rx="5.5"/><path class="cc-fl" d="M13 0c5 -3 8 3 13 0"/></g>')
A('    </g>')
A('    <g class="cc-k cc-k-caps">')
for i in range(10):
    x = 62 + (i % 4) * 30 + R.uniform(-4, 4) + (15 if (i // 4) % 2 else 0)
    y = 152 + (i // 4) * 0 if i < 4 else 250 + ((i - 4) // 3) * 24
    if i >= 4: x = 64 + ((i - 4) % 3) * 38 + R.uniform(-4, 4)
    a = R.uniform(-60, 60)
    A(f'     <g transform="translate({f(x)} {f(y)}) rotate({f(a)})"><path class="cc-c1" d="M0 -6h-8a6 6 0 0 0 0 12h8z"/><path class="cc-c2" d="M0 -6h8a6 6 0 0 1 0 12h-8z"/></g>')
A('    </g>')
A('    <g class="cc-k cc-k-fern">')
for (x, y, a) in ((80, 160, -20), (130, 150, 25), (84, 262, 10), (134, 270, -15)):
    leaf = [f'M0 22C0 8 0 -8 0 -22']
    for k in range(-3, 4):
        yy = k * 6
        leaf.append(f'M0 {yy}c-6 -2 -11 -1 -14 3M0 {yy}c6 -2 11 -1 14 3')
    A(f'     <path class="cc-fern" transform="translate({x} {y}) rotate({a})" d="{" ".join(leaf)}"/>')
A('    </g>')
A('   </g>')
A(f'   <path class="cc-label" d="{rrect(40, 180, 132, 60, 6, .6)}"/>')
A('   <text class="cc-name" x="106" y="218" text-anchor="middle" data-cc-name>{{ $cur.b }}</text>')
A('   <path class="cc-shine" d="M56 146 C54 170 54 196 56 214 M56 250 C55 262 55 274 57 284"/>')
A('  </g>')
# bubble
A('  <g class="cc-bub">')
bub = [(170, 14), (250, 8), (330, 16), (346, 50), (330, 86), (250, 92), (196, 88), (176, 108), (178, 86), (162, 50)]
A(f'   <path class="cc-bubp" d="{loop(bub)}"/>')
A('   <text class="hand cc-c" x="254" y="46" text-anchor="middle" data-cc-c1>{{ $cur.c1 }}</text>')
A('   <text class="hand cc-c" x="254" y="76" text-anchor="middle" data-cc-c2>{{ $cur.c2 }}</text>')
for i, (x, y, s) in enumerate(((356, 20, 8), (150, 30, 6), (350, 92, 5), (24, 120, 7), (190, 132, 5))):
    A(f'   <path class="cc-spk" style="--i:{i}" d="M{x} {y - s}L{f(x + s * .28)} {f(y - s * .28)} {x + s} {y} {f(x + s * .28)} {f(y + s * .28)} {x} {y + s} {f(x - s * .28)} {f(y + s * .28)} {x - s} {y} {f(x - s * .28)} {f(y - s * .28)}Z"/>')
A('  </g>')
# gauge
A('  <g class="cc-gauge" aria-hidden="true">')
A('   <g class="ink">')
for i in range(5):
    A(f'    <path class="cc-sec cc-s{i}" d="{sector(i)}"/>')
A('   </g>')
pos = [(162, 'end'), (126, 'end'), (90, 'middle'), (54, 'start'), (18, 'start')]
for i, (a, anc) in enumerate(pos):
    x, y = P(RO + 12, a)
    y += 4 if a != 90 else -2
    if i in (0, 4):  # the end bands: label sits under the band, so nothing runs off the right edge on phones
        x, y, anc = P((RO + RI) / 2, a)[0], GY + 19, 'middle'
    A(f'   <text class="cc-gl cc-gl{i}" x="{f(x)}" y="{f(y)}" text-anchor="{anc}">{GN[i]}</text>')
A(f'   <g class="cc-needle cc-claim" style="--a:72deg"><path d="M{GX - 4} {GY} L{GX} {GY - 92} L{GX + 4} {GY}Z"/></g>')
A(f'   <g class="cc-needle cc-ev"><path d="M{GX - 6} {GY} L{GX} {GY - 90} L{GX + 6} {GY}Z"/></g>')
A(f'   <circle class="cc-hub" cx="{GX}" cy="{GY}" r="10"/>')
A('  </g>')
A(f'  <text class="cc-gt" x="{GX}" y="300" text-anchor="middle">this site\'s grade:</text>')
A(f'  <text class="cc-gv" x="{GX}" y="330" text-anchor="middle" data-cc-gv>{{{{ index $gn $cpg.Params.evidence_strength }}}}</text>')
A('  <g class="cc-key" aria-hidden="true">')
A('   <path class="cc-kc" d="M200 248h34"/><text class="hand" x="240" y="255">the claim</text>')
A('   <path class="cc-ke" d="M200 284h34"/><text class="hand" x="240" y="291">the trials</text>')
A('  </g>')
A('</svg>')
A('<div class="ex__controls" role="group" aria-label="Choose a supplement">')
A('  {{ range $items }}{{ $pg := site.GetPage (printf "/supplements/%s" .k) }}<button type="button" class="ex__btn" data-cc="{{ .k }}" data-kind="{{ .kind }}" data-g="{{ index $gi $pg.Params.evidence_strength }}" data-gv="{{ index $gn $pg.Params.evidence_strength }}" data-c1="{{ .c1 }}" data-c2="{{ .c2 }}" data-b="{{ .b }}" aria-pressed="{{ eq .k $sel }}">{{ .b }}</button>')
A('  {{ end }}')
A('</div>')
A('<div class="cc-panels">')
A('{{ range $items }}{{ $pg := site.GetPage (printf "/supplements/%s" .k) }}')
A('<div class="cc-cards" data-cc-panel="{{ .k }}"{{ if ne .k $sel }} hidden{{ end }}>')
A('  <div class="cc-card cc-card--claim"><p class="cc-h">The claim</p><p>{{ .claim }}</p></div>')
A('  <div class="cc-card cc-card--found"><p class="cc-h">What the trials found</p><ul class="cc-rows">')
A('  {{ range $pg.Params.evidence }}<li><span class="ev-chip ev-chip--{{ .grade }}">{{ index $gn .grade }}</span> <b>{{ .outcome }}</b>{{ with .note }}. {{ . }}{{ end }}</li>')
A('  {{ end }}</ul>{{ if ne $pg $.page }}<a class="cc-more" href="{{ $pg.RelPermalink }}">The full evidence on {{ $pg.Title }} →</a>{{ end }}</div>')
A('  <p class="ex__readout cc-so"><b>So:</b> {{ .so }}</p>')
A('</div>')
A('{{ end }}')
A('</div>')
A('<figcaption>Grades are this site\'s, from the trials on each supplement\'s page; the claims are what each is sold for. A supplement can be sold widely and still have little evidence behind it.')
A('{{ partial "ex-sources.html" (slice "makrgeorgou2018" "boby2024" "patel2017" "li2017" "dilokthornsakul2019" "sarkar2025" "hsu2021" "duffieldlillico2003" "nestor2015") }}</figcaption>')
root = pathlib.Path(__file__).resolve().parent.parent
(root / 'layouts/partials/explainers/claim-check.html').write_text("\n".join(out) + "\n")

css = r"""/* Claim check (generated by tools/gen_claim_check.py). Gauge bands use the site's grade highlighters. */
.ex--claim-check .cc-glass{fill:var(--f-supplement-w,var(--tx-air));stroke:var(--tx-outline);stroke-width:2.4}
.ex--claim-check .cc-neck{fill:var(--paper);stroke:var(--tx-outline);stroke-width:2}
.ex--claim-check .cc-cap{fill:var(--f-brightener);stroke:var(--tx-outline);stroke-width:2}
.ex--claim-check .cc-ridge{stroke:var(--tx-outline);stroke-width:1.4;opacity:.5}
.ex--claim-check .cc-label{fill:var(--paper);stroke:var(--tx-outline);stroke-width:1.8}
.ex--claim-check .cc-name{font-weight:800;font-size:19px;fill:var(--ink)}
.ex--claim-check .cc-shine{fill:none;stroke:var(--paper);stroke-width:4;stroke-linecap:round;opacity:.8}
.ex--claim-check .cc-k{opacity:0;transition:opacity .4s}
.ex--claim-check svg[data-kind="bact"] .cc-k-bact,.ex--claim-check svg[data-kind="caps"] .cc-k-caps,.ex--claim-check svg[data-kind="fern"] .cc-k-fern{opacity:1}
.ex--claim-check .cc-rod{fill:var(--tx-bacteria);stroke:var(--tx-outline);stroke-width:1.2}
.ex--claim-check .cc-fl{fill:none;stroke:var(--tx-outline);stroke-width:1.2}
.ex--claim-check .cc-c1{fill:var(--f-antioxidant);stroke:var(--tx-outline);stroke-width:1.1}
.ex--claim-check .cc-c2{fill:var(--paper);stroke:var(--tx-outline);stroke-width:1.1}
.ex--claim-check .cc-fern{fill:none;stroke:var(--green,#1D7A3E);stroke-width:2.6;stroke-linecap:round}
.ex--live.ex--claim-check .cc-k g{animation:cc-jig 3s ease-in-out infinite}
.ex--live.ex--claim-check .cc-k g:nth-child(2n){animation-delay:-1.4s}
@keyframes cc-jig{50%{translate:1px -3px}}
.ex--claim-check .cc-bubp{fill:var(--hl-against);stroke:var(--ink);stroke-width:2.2;stroke-linejoin:round}
.ex--claim-check svg text.hand.cc-c{font-size:27px;font-weight:700;fill:var(--ink)}
.ex--claim-check .cc-spk{fill:var(--tx-visible);stroke:var(--tx-outline);stroke-width:1;transform-box:fill-box;transform-origin:center}
.ex--live.ex--claim-check .cc-spk{animation:cc-tw 1.6s ease-in-out infinite;animation-delay:calc(var(--i) * -.37s)}
@keyframes cc-tw{50%{transform:scale(.45) rotate(30deg);opacity:.5}}
.ex--claim-check .cc-bub{transform-box:fill-box;transform-origin:10% 100%}
.ex--claim-check .cc-bub.is-pop{animation:cc-pop .45s cubic-bezier(.3,.9,.4,1.5)}
@keyframes cc-pop{from{transform:scale(.6);opacity:.3}}
.ex--claim-check .cc-sec{stroke:var(--ink);stroke-width:1.6;stroke-linejoin:round}
.ex--claim-check .cc-s0{fill:var(--hl-against)}.ex--claim-check .cc-s1{fill:var(--hl-emerging)}.ex--claim-check .cc-s2{fill:var(--hl-limited)}.ex--claim-check .cc-s3{fill:var(--hl-moderate)}.ex--claim-check .cc-s4{fill:var(--hl-strong)}
.ex--claim-check .cc-gl{font-size:15px;font-weight:700;fill:var(--text-muted);transition:fill .3s}
.ex--claim-check svg[data-g="0"] .cc-gl0,.ex--claim-check svg[data-g="1"] .cc-gl1,.ex--claim-check svg[data-g="2"] .cc-gl2,.ex--claim-check svg[data-g="3"] .cc-gl3,.ex--claim-check svg[data-g="4"] .cc-gl4{fill:var(--ink);font-size:17px}
.ex--claim-check .cc-needle{transform-box:view-box;transform-origin:445px 250px;rotate:var(--a);transition:rotate .9s cubic-bezier(.3,1.5,.5,1)}
.ex--claim-check .cc-claim path{fill:none;stroke:var(--redpen);stroke-width:2.4;stroke-dasharray:5 4;stroke-linejoin:round}
.ex--claim-check .cc-ev path{fill:var(--ink);stroke:var(--ink);stroke-width:1.5;stroke-linejoin:round}
.ex--claim-check svg[data-g="0"] .cc-ev{--a:-72deg}.ex--claim-check svg[data-g="1"] .cc-ev{--a:-36deg}.ex--claim-check svg[data-g="2"] .cc-ev{--a:0deg}.ex--claim-check svg[data-g="3"] .cc-ev{--a:36deg}.ex--claim-check svg[data-g="4"] .cc-ev{--a:72deg}
.ex--claim-check.cc-arm .cc-ev{rotate:72deg}
.ex--claim-check .cc-hub{fill:var(--ink)}
.ex--claim-check .cc-gt{font-size:16px;fill:var(--text-muted)}
.ex--claim-check .cc-gv{font-size:24px;font-weight:800;fill:var(--ink)}
.ex--claim-check .cc-kc{stroke:var(--redpen);stroke-width:3;stroke-dasharray:5 4}
.ex--claim-check .cc-ke{stroke:var(--ink);stroke-width:5}
.ex--claim-check .cc-key text.hand{font-size:21px}
/* cards */
.ex--claim-check .cc-cards{display:grid;grid-template-columns:1fr 1.5fr;gap:12px;margin-top:8px;align-items:start}
.ex--claim-check .cc-cards[hidden]{display:none}
.ex--claim-check .cc-card{border:2px solid var(--ink);padding:10px 12px;border-radius:3px 7px 4px 6px/6px 3px 7px 4px;font-size:.95rem}
.ex--claim-check .cc-card p{margin:0}
.ex--claim-check .cc-card--claim{background:var(--hl-against);border-style:dashed;transform:rotate(-.8deg)}
.ex--claim-check .cc-card--found{background:var(--paper)}
.ex--claim-check .cc-h{font-family:var(--font-hand);font-weight:700;font-size:1.25rem;color:var(--hand-ink);margin-bottom:4px!important}
.ex--claim-check .cc-card--claim .cc-h{color:#14213D}.ex--claim-check .cc-card--claim p{color:#14213D}
.ex--claim-check .cc-rows{list-style:none;margin:0;padding:0}
.ex--claim-check .cc-rows li{margin:0 0 8px;line-height:1.4}
.ex--claim-check .cc-rows .ev-chip{font-size:.75rem;margin-right:2px}
.ex--claim-check .cc-more{display:inline-block;margin-top:2px;font-weight:700;color:var(--pen)}
.ex--claim-check .cc-so{grid-column:1/-1;margin-top:0}
[data-theme="dark"] .ex--claim-check .cc-card--claim .cc-h,[data-theme="dark"] .ex--claim-check .cc-card--claim p{color:var(--ink)}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) .ex--claim-check .cc-card--claim .cc-h,:root:not([data-theme="light"]) .ex--claim-check .cc-card--claim p{color:var(--ink)}}
.ex--claim-check .ex__btn{min-height:46px;font-size:1rem}
@media(max-width:560px){.ex--claim-check .cc-cards{grid-template-columns:1fr}.ex--claim-check svg text.hand.cc-c{font-size:30px}.ex--claim-check .cc-gl{font-size:21px}
.ex--claim-check svg[data-g] :is(.cc-gl0,.cc-gl1,.cc-gl2,.cc-gl3,.cc-gl4){font-size:22px}.ex--claim-check .cc-gv{font-size:34px}.ex--claim-check .cc-gt{font-size:23px}.ex--claim-check .cc-key text.hand{font-size:28px}.ex--claim-check .cc-name{font-size:21px}}
"""
(root / 'assets/css/ex/claim-check.css').write_text(css)
print('ok')
