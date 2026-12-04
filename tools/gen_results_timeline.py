"""Generate layouts/partials/explainers/results-timeline.html: a hand-sketched week-by-week chart.
Highlighter bars (one per stage from each product's page), a pencil axis with hand-lettered weeks, a hatched "first results"
window that draws itself in, and a moving pen marker driven by static/js/ex/results-timeline.js.
The stage data (facts, readout texts, layout numbers) is the JSON block already in the partial: this script reads it back,
so edit the JSON in the partial and re-run. Layout: x = 40 + 20 x week; each item's h gets +30 for the months row.
Run: python3 tools/gen_results_timeline.py"""
import json, math, random, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PART = ROOT / 'layouts/partials/explainers/results-timeline.html'
src = PART.read_text()
m = re.search(r'\{\{ \$items := `(.*?)`\s*\| transform\.Unmarshal \}\}', src, re.S)
items = json.loads(m.group(1))
EXTRA = 30
for it in items:
    it.setdefault('h0', it['h'])
    it['h'] = it['h0'] + EXTRA

R = random.Random(41)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

def open_path(pts):
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]; p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)

def line(x1, y1, x2, y2, j=.7, step=40):
    L = math.hypot(x2 - x1, y2 - y1); n = max(1, int(L / step))
    if n == 1: return f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"
    return open_path([(x1 + (x2 - x1) * k / n + (R.uniform(-j, j) * (y1 != y2) if 0 < k < n else 0), y1 + (y2 - y1) * k / n + (R.uniform(-j, j) * (x1 != x2) if 0 < k < n else 0)) for k in range(n + 1)])

def highlighter(x, y, w, h=18):
    """A highlighter swipe: chisel-tip slanted ends, slightly uneven edges."""
    n = max(1, int(w / 36))
    top = [(x + 3 + (w - 2) * k / n, y + R.uniform(-.9, .9)) for k in range(n + 1)]
    bot = [(x + w - 3 - (w - 2) * k / n, y + h + R.uniform(-.9, .9)) for k in range(n + 1)]
    top[0] = (x + 3, y); top[-1] = (x + w + 1, y + R.uniform(-.5, .5)); bot[0] = (x + w - 3, y + h); bot[-1] = (x - 1, y + h)
    d = "M" + " L".join(f"{f(a)} {f(b)}" for a, b in top) + " L" + " L".join(f"{f(a)} {f(b)}" for a, b in bot) + "Z"
    return d

def diamond(cx, cy, r=10):
    pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    pts = [(a + R.uniform(-1, 1), b + R.uniform(-1, 1)) for a, b in pts]
    return "M" + " L".join(f"{f(a)} {f(b)}" for a, b in pts) + "Z"

def square(x, y, w=14, h=16):
    j = lambda: R.uniform(-.9, .9)
    return f"M{f(x + j())} {f(y + j())}l{f(w + j())} {f(j())} {f(j())} {f(h + j())} {f(-w + j())} {f(j())}z"

def tw(s, px): return len(s) * px * .56  # rough width of Atkinson bold

# "first results" window per product: (from week a, to week b), from the first visible-improvement stage on its page.
# No window for the starting plan (it is a schedule), sunscreen (works at once) or oral nicotinamide (nothing visible).
BAND = {"retinol": (7, 12), "tretinoin": (7, 12), "adapalene": (3, 8), "benzoyl-peroxide": (1, 4), "azelaic-acid": (3, 6),
        "niacinamide": (3, 8), "vitamin-c": (3, 8), "collagen-peptides": (3, 6), "zinc": (3, 6), "acne": (3, 8)}

def item_svg(it):
    o = []; A = o.append
    ax, top = it['ax'], it['top']
    A(f'  <g class="tl-item{{{{ if eq $sel "{it["id"]}" }}}} is-on{{{{ end }}}}" data-id="{it["id"]}">')
    if it['id'] in BAND:
        a, b = BAND[it['id']]; x1, x2 = 40 + 20 * a, 40 + 20 * b
        A(f'    <g class="tl-band"><rect class="tl-hatch" x="{x1}" y="{top - 2}" width="{x2 - x1}" height="{ax - top + 2}"/>'
          f'<path class="tl-bedge" d="{line(x1, top - 2, x1, ax, .8, 70)}{line(x2, top - 2, x2, ax, .8, 70)}"/></g>')
        lab = f"first results: weeks {a + 1}–{b}"
        cx = min(max((x1 + x2) / 2, 138), 462)
        A(f'    <text class="hand tl-blab" x="{f(cx)}" y="{top - 8}" text-anchor="middle">{lab}</text>')
    if it.get('grid'):
        for i, n in enumerate(it['grid']):
            for jj in range(7):
                on = ' on' if jj < n else ''
                st = f' style="animation-delay:{f(i * .08)}s"' if on else ''
                A(f'    <path class="tl-sq{on}" d="{square(43 + 20 * i, 50 + 20 * jj)}"{st}/>')
        A('    <text class="hand tl-gn" x="300" y="98">one square =</text><text class="hand tl-gn" x="300" y="126">one retinol night</text>')
        A(f'    <path class="hand-line" d="M296 104C284 108 278 112 272 116"/>')
    for i, r in enumerate(it['rows']):
        y = r['y']
        A(f'    <g class="tl-row tl-{r["k"]}">')
        A(f'      <text class="tl-l lab-wide" x="{r["tx"]}" y="{y + 20}" text-anchor="{r["ta"]}">{r["l"]}</text>')
        # phone label: larger; flip to right-aligned if it would run off the edge
        nx, na = r['tx'], r['ta']
        if na == 'start' and nx + tw(r['l'], 27) > 594: nx, na = 594, 'end'
        if na == 'end' and nx - tw(r['l'], 27) < 2: nx, na = 2, 'start'
        A(f'      <text class="tl-l lab-narrow" x="{nx}" y="{y + 19}" text-anchor="{na}">{r["l"]}</text>')
        if r.get('pt'):
            A(f'      <path class="tl-bar" d="{diamond(r["x"] + 8, y + 36)}" style="animation-delay:{f(i * .15)}s"/>')
        else:
            A(f'      <path class="tl-bar" d="{highlighter(r["x"], y + 25, r["w"], 22)}" style="animation-delay:{f(i * .15)}s"/>')
            pw = min(16, r['w'] * .35)
            A(f'      <path class="tl-pass" d="{highlighter(r["x"], y + 26, pw, 20)}" style="animation-delay:{f(i * .15)}s"/>')
        end = r['x'] + r['w']
        if r['xc'] > end:
            arrow = ' marker-end="url(#results-timeline-hd)"' if r['xc'] >= 576 else ''
            A(f'      <path class="tl-tail" d="{line(end + 2, y + 36, r["xc"], y + 36, .6, 30)}"{arrow}/>')
        elif r['b'] >= 27:
            A(f'      <path class="tl-open" d="M576 {y + 36}h8" marker-end="url(#results-timeline-hd)"/>')
        A('    </g>')
    A('  </g>')
    return "\n".join(o)

def axis_svg():
    o = []; A = o.append
    A('  <g class="tl-ax" data-tl-ax transform="translate(0 {{ $cur.ax }})" aria-hidden="true">')
    A(f'    <path class="tl-axis" d="{line(36, 0, 586, 0, .9, 36)}" marker-end="url(#results-timeline-hd)"/>')
    ticks = "".join(f"M{f(40 + 20 * t + R.uniform(-.6, .6))} -3l{f(R.uniform(-.6, .6))} {f(11 + R.uniform(-1, 1))}" for t in range(0, 27))
    big = "".join(f"M{40 + 20 * t} -6v15" for t in (0, 4, 8, 12, 16, 20, 24))
    A(f'    <path class="tl-tick" d="{ticks}"/><path class="tl-tick tl-big" d="{big}"/>')
    A('    ' + "".join(f'<text class="hand tl-num" x="{40 + 20 * t}" y="32" text-anchor="middle">{t}</text>' for t in (0, 4, 8, 12, 16, 20, 24)))
    A('    <text class="hand tl-mo" x="127" y="58" text-anchor="middle">~1 month</text><text class="hand tl-mo" x="300" y="58" text-anchor="middle">~3 months</text><text class="hand tl-mo" x="582" y="58" text-anchor="end">6 months +</text>')
    A('    <text class="hand tl-axl" x="300" y="86" text-anchor="middle">weeks since starting</text>')
    A('  </g>')
    return "\n".join(o)

# little epidermis column for the "skin renews itself" companion (viewBox 0 0 120 150)
def cyc_svg():
    o = []; A = o.append
    A('<svg class="tl-cyc" viewBox="0 0 120 150" aria-hidden="true" focusable="false">')
    A('  <rect class="tl-cy-derm" x="4" y="122" width="112" height="26" rx="3"/>')
    base = [(x, 124 + 4 * math.sin(x / 9)) for x in range(4, 117, 8)]
    A(f'  <path class="tl-cy-epi" d="M4 44H116V{f(base[-1][1])}' + "".join(f"L{f(a)} {f(b)}" for a, b in reversed(base)) + 'Z"/>')
    # living cells, flatter as they rise
    for row, (yy, rx, ry) in enumerate([(114, 6, 7), (100, 7.5, 6), (86, 8.5, 5.2), (72, 9.5, 4.4), (58, 10.5, 3.6)]):
        x = 10 + (row % 2) * 8
        while x < 114:
            if not (48 < x < 72):
                A(f'  <ellipse class="tl-cy-cell" cx="{f(x)}" cy="{yy}" rx="{rx}" ry="{ry}"/>')
            x += 2 * rx + 3
    for r_i, y in enumerate([22, 29, 36]):
        x = 4 - (r_i % 2) * 10
        while x < 116:
            A(f'  <rect class="tl-cy-brick" x="{f(max(x, 4))}" y="{y}" width="{f(min(22, 116 - max(x, 4)))}" height="5.5" rx="2.5"/>')
            x += 25
    A('  <path class="tl-cy-surf" d="M4 21H116"/>')
    A('  <path class="tl-cy-path" d="M60 118V30"/>')
    A('  <g class="tl-cy-mv" data-tl-cell><g class="tl-cy-sq"><ellipse class="tl-cy-me" cx="60" cy="118" rx="9" ry="8"/><circle class="tl-cy-nuc" cx="60" cy="118" r="2.6"/></g></g>')
    A('  <text class="tl-cy-t" x="6" y="15">surface</text><text class="tl-cy-t" x="6" y="145">base</text>')
    A('</svg>')
    return "\n".join(o)

data_json = json.dumps(items, ensure_ascii=False, separators=(',', ':'))
out = []; A = out.append
A('''{{/* Results timeline: what the site's own pages say to expect, week by week. GENERATED by tools/gen_results_timeline.py from the JSON below
     (edit the JSON here, then re-run the script). Data mirrors the `timeline:` front matter and protocol text (retinol, tretinoin, adapalene,
     benzoyl peroxide, azelaic acid, niacinamide, vitamin C, sunscreen, collagen, zinc, nicotinamide, the retinol beginners' guide schedule and
     the acne protocol). Layout numbers are precomputed (x = 40 + 20 x week). */}}''')
A('{{ $items := `' + data_json + '\n` | transform.Unmarshal }}')
A('''{{ $f := .focus | default "" }}
{{ $alias := dict "retinol-beginners-guide" "rsched" "azelaic-acid-vs-benzoyl-peroxide" "acne" "best-supplements-for-acne" "zinc" "retinol-vs-tretinoin" "tretinoin" "retinol-vs-tretinoin-guide" "tretinoin" "oral-collagen-vs-topical-collagen" "collagen-peptides" }}
{{ $sel := "retinol" }}
{{ range $items }}{{ if eq .id $f }}{{ $sel = $f }}{{ end }}{{ end }}
{{ with index $alias $f }}{{ $sel = . }}{{ end }}
{{ $cur := index (where $items "id" $sel) 0 }}
<div class="ex__head">
  <p class="ex__title">What to expect, week by week</p>
  <p class="ex__lede">Choose a product, then drag the slider (or press play) to move through the weeks. Each highlighter stroke is a stage described on that product's page.</p>
</div>
<div class="ex__controls tl-ctl">
  <label class="tl-lab">Product <select class="tl-sel" data-tl-sel>
    {{ range $g := slice (slice "skin" "On the skin") (slice "supp" "Supplements") (slice "rout" "Routines") }}<optgroup label="{{ index $g 1 }}">{{ range where $items "g" (index $g 0) }}<option value="{{ .id }}"{{ if eq .id $sel }} selected{{ end }}>{{ .n }}</option>{{ end }}</optgroup>{{ end }}
  </select></label>
</div>
<svg viewBox="0 0 600 {{ $cur.h }}" role="img" aria-labelledby="results-timeline-t results-timeline-d" data-tl-svg data-tl="{{ $items | jsonify }}" data-sel="{{ $sel }}">
  <title id="results-timeline-t">Timeline of expected results</title>
  <desc id="results-timeline-d">A hand-sketched chart with a pencil axis from the start to week 26 and beyond, marked in weeks and months. For the chosen product, highlighter strokes show when each stage happens: orange for an early adjustment period such as dryness, pink for purging, yellow for improvement, green for best results or the time to judge it, and lilac for ongoing benefits. Dashed pencil lines show stages that can last longer. A pencil-hatched band marks the weeks when the first visible results are expected. A blue pen line marks the chosen week. Stages are taken from the product's page on this site.</desc>
  <defs><marker id="results-timeline-hd" viewBox="0 0 12 12" refX="7" refY="6" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1.5L8 6L1.5 10.5" class="tl-ah"/></marker>
  <pattern id="results-timeline-hatch" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)"><path d="M0 4.5H9" class="tl-hl"/></pattern></defs>
  <g class="tl-mk" data-tl-mk><path d="M0 34V{{ $cur.ax }}"/><text class="hand" x="0" y="24" text-anchor="middle">Week 12</text></g>''')
for it in items:
    A(item_svg(it))
A(axis_svg())
A('</svg>')
A('<div class="tl-play">')
A('  <button type="button" class="ex__btn" data-tl-play aria-pressed="false">Play weeks</button>')
A('  <label class="tl-rl"><span>Week <b data-tl-wk>12</b></span><input type="range" class="ex__range" min="1" max="26" step="1" value="12" data-tl-range aria-label="Week since starting"></label>')
A('</div>')
A('<div class="tl-renew">')
A(cyc_svg())
A('  <p class="tl-cyc-l"><span class="tl-cyc-h">Why it takes weeks:</span> new skin cells start at the base of the epidermis and take about 4 to 8 weeks to rise, flatten and reach the surface (studies differ, and it slows with age). This cell is <b data-tl-cyc>4 weeks</b> into its trip.</p>')
A('</div>')
A('''<p class="ex__readout" aria-live="polite" data-tl-out>{{ $cur.src }}: {{ $cur.sum }}</p>
<p class="tl-sum" data-tl-sum hidden></p>
<p class="tl-doc"><b>Watch for:</b> <span data-tl-doc>{{ $cur.doc }}</span></p>
<p class="tl-key" aria-hidden="true"><span class="tl-adj">adjusting</span> <span class="tl-purge">purging</span> <span class="tl-imp">improving</span> <span class="tl-full">best results / judge it</span> <span class="tl-keep">ongoing</span> <span class="tl-win">first results</span></p>
<figcaption>Most changes take weeks, not days, and an early rough patch with retinoids is expected. Give a product the time its page suggests before judging it, and see a doctor sooner if the warning signs above appear.
{{ partial "ex-sources.html" (slice "weinstein1965" "hoath2003" "kafi2007" "weiss1988" "millikan2001" "reynolds2024" "bissett2005" "humbert2003" "hughes2013" "proksch2014" "dreno2001" "chen2015") }}</figcaption>''')
PART.write_text("\n".join(out) + "\n")
print(PART, len("\n".join(out)), "bytes")
