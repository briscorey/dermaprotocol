"""Generate layouts/partials/explainers/mix-clock.html: a hand-drawn 24-hour day dial (sun by day, moon and stars by night)
whose clock hand sweeps from the morning routine round to the evening one, dropping each product into its tray.
The Hugo logic reads the page's how_to steps ([AM] / [PM] tags), as before, with these fixes:
  - "SPF" counts as sunscreen; singular names count ("ceramide moisturiser", "a peptide serum");
  - an untagged step that starts with "Then" belongs to the step before it ("Then niacinamide serum");
  - a product named only as a reference point ("... in the morning before vitamin C") is not placed there;
  - "check" pages (ask a professional first) get their own picture instead of "any time" slots;
  - two-dose spacing pages are numbered 1/2 only when the page says which comes first.
Run: python3 tools/gen_mix_clock.py"""
import math, random, pathlib

R = random.Random(31)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

def loop(pts):
    n = len(pts); d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d) + "Z"

def open_path(pts):
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]; p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return " ".join(d)

def circ(cx, cy, r, n=14, j=.025):
    return loop([(cx + r * (1 + R.uniform(-j, j)) * math.cos(2 * math.pi * k / n), cy + r * (1 + R.uniform(-j, j)) * math.sin(2 * math.pi * k / n)) for k in range(n)])

def rough_rect(x, y, w, h, j=1.1, step=34, r=6):
    pts = []
    def edge(ax, ay, bx, by):
        L = math.hypot(bx - ax, by - ay); n = max(2, int(L / step))
        for k in range(n):
            t = k / n
            pts.append((ax + (bx - ax) * t + R.uniform(-j, j) * (ay != by), ay + (by - ay) * t + R.uniform(-j, j) * (ax != bx)))
    edge(x + r, y, x + w - r, y); edge(x + w, y + r, x + w, y + h - r); edge(x + w - r, y + h, x + r, y + h); edge(x, y + h - r, x, y + r)
    return loop(pts)

def line(x1, y1, x2, y2, j=.7, step=30):
    L = math.hypot(x2 - x1, y2 - y1); n = max(1, int(L / step))
    pts = [(x1 + (x2 - x1) * k / n + (R.uniform(-j, j) if 0 < k < n else 0), y1 + (y2 - y1) * k / n + (R.uniform(-j, j) if 0 < k < n else 0)) for k in range(n + 1)]
    return open_path(pts) if n > 1 else f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"

CX, CY, RD = 300, 128, 98
def at(h, r=RD):  # 24-hour dial: noon at the top, 6am left, 6pm right, midnight at the bottom
    a = math.radians((h - 12) * 15)
    return CX + r * math.sin(a), CY - r * math.cos(a)

def sun(x, y, r=12):
    s = f'<path class="mc-sunbody" d="{circ(x, y, r, 10, .06)}"/>'
    rays = []
    for k in range(9):
        a = 2 * math.pi * k / 9 + R.uniform(-.1, .1)
        r1, r2 = r + 4, r + 10 + R.uniform(-1.5, 1.5)
        rays.append(f"M{f(x + r1 * math.cos(a))} {f(y + r1 * math.sin(a))}L{f(x + r2 * math.cos(a))} {f(y + r2 * math.sin(a))}")
    return s + f'<path class="mc-rays" d="{"".join(rays)}"/>'

def moon(x, y, r=12):
    # crescent: outer arc, then an inner arc of a shifted circle
    return (f'<path class="mc-moonbody" d="M{f(x + r * .35)} {f(y - r * .94)}A{r} {r} 0 1 0 {f(x + r * .35)} {f(y + r * .94)}'
            f'A{f(r * .82)} {f(r * .82)} 0 1 1 {f(x + r * .35)} {f(y - r * .94)}Z"/>')

def star(x, y, s=5):
    return f'<path class="mc-star" d="M{f(x)} {f(y - s)}Q{f(x + s * .2)} {f(y - s * .2)} {f(x + s)} {f(y)}Q{f(x + s * .2)} {f(y + s * .2)} {f(x)} {f(y + s)}Q{f(x - s * .2)} {f(y + s * .2)} {f(x - s)} {f(y)}Q{f(x - s * .2)} {f(y - s * .2)} {f(x)} {f(y - s)}Z"/>'

AMH, PMH = 7.5, 21.5
amx, amy = at(AMH); pmx, pmy = at(PMH)
AMDEG, PMDEG = (AMH - 12) * 15, (PMH - 12) * 15

def dial(mode):
    """mode 'placed' (AM and PM markers, hand sweeps AM -> PM) or 'any' (hand sweeps the whole day)."""
    o = []
    dpts = [at(6 + 12 * k / 16, RD - 1) for k in range(17)]
    npts = [at(18 + 12 * k / 16, RD - 1) for k in range(17)]
    o.append('  <g class="wash" aria-hidden="true">')
    o.append(f'    <path class="mc-day" d="{open_path(dpts)}Z"/>')
    o.append(f'    <path class="mc-night" d="{open_path(npts)}Z"/>')
    o.append('  </g>')
    o.append('  <g class="ink" aria-hidden="true">')
    ticks = []
    for h in range(24):
        big = h % 6 == 0
        x1, y1 = at(h + R.uniform(-.04, .04), RD - (15 if big else 8)); x2, y2 = at(h, RD - 1)
        ticks.append(f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}")
    o.append(f'    <path class="mc-ticks" d="{"".join(ticks)}"/>')
    o.append(f'    <path class="mc-horizon" d="{line(CX - RD + 4, CY, CX + RD - 4, CY, .8, 24)}"/>')
    o.append(f'    <g class="mc-doodle">{sun(252, 84)}{moon(362, 154)}{star(262, 166)}{star(283, 190, 4)}{star(306, 192, 3.5)}{star(240, 146, 3)}</g>')
    o.append('  </g>')
    o.append(f'  <path class="mc-rim draw" pathLength="1" d="{circ(CX, CY, RD, 18, .012)}"/>')
    o.append('  <g class="mc-hours" aria-hidden="true"><text class="hand" x="300" y="56" text-anchor="middle">noon</text>'
             '<text class="hand" x="300" y="216" text-anchor="middle">midnight</text>'
             f'<text class="hand" x="{CX - RD + 18}" y="{CY - 6}">6am</text><text class="hand" x="{CX + RD - 18}" y="{CY - 6}" text-anchor="end">6pm</text></g>')
    if mode == 'placed':
        o.append(f'  <path class="hand-line mc-lead draw d2" pathLength="1" d="{open_path([(amx - 6, amy + 4), (170, 128), (124, 186), (110, 236)])}" marker-end="url(#mix-clock-hd)"/>')
        o.append(f'  <path class="hand-line mc-lead draw d4" pathLength="1" d="{open_path([(pmx + 5, pmy + 5), (412, 222), (462, 226), (480, 238)])}" marker-end="url(#mix-clock-hd)"/>')
        o.append(f'  <circle class="mc-pin mc-pin--am" cx="{f(amx)}" cy="{f(amy)}" r="7"/><circle class="mc-pin mc-pin--pm" cx="{f(pmx)}" cy="{f(pmy)}" r="7"/>')
    else:
        o.append(f'  <path class="hand-line mc-lead draw d2" pathLength="1" d="{open_path([(300, 230), (303, 238), (300, 246)])}" marker-end="url(#mix-clock-hd)"/>')
    hand = f'M{CX} {CY + 12}' + open_path([(CX, CY + 12), (CX + 1, CY - 28), (CX, CY - 60)])[len(f"M{CX} {CY + 12}"):]
    o.append(f'  <g class="mc-hand mc-hand--{mode}" aria-hidden="true"><path d="{hand}"/><path class="mc-hand-tip" d="M{CX - 6} {CY - 52}L{CX} {CY - 65}L{CX + 6} {CY - 52}"/></g>')
    o.append(f'  <circle class="mc-hub" cx="{CX}" cy="{CY}" r="5"/>')
    return "\n".join(o)

TRAY_AM = rough_rect(16, 246, 268, 128, 1.2, 36, 8)
TRAY_PM = rough_rect(316, 246, 268, 128, 1.2, 36, 8)
TRAY_ONE = rough_rect(150, 252, 300, 128, 1.2, 36, 8)
CHIP0 = rough_rect(0, 0, 252, 40, .9, 30, 7)
CHIP1 = rough_rect(0, 0, 252, 40, .9, 30, 7)
# little dropper bottle, drawn at the chip's left end
BOTTLE = ('<path class="mc-btl-body" style="fill:var(--fc)" d="M10 15.5c0-2 1.5-3.5 3.5-3.5h7c2 0 3.5 1.5 3.5 3.5v16c0 2-1.5 3.5-3.5 3.5h-7c-2 0-3.5-1.5-3.5-3.5z"/>'
          '<path class="mc-btl-cap" style="fill:var(--ink)" d="M13 12v-4.5c0-1 .8-1.8 1.8-1.8h4.4c1 0 1.8.8 1.8 1.8v4.5z"/><path class="mc-btl-lab" style="fill:var(--paper);opacity:.85" d="M12.5 21h9v8h-9z"/>')
DEFS = (f'  <defs><marker id="mix-clock-hd" viewBox="0 0 12 12" refX="7" refY="6" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1.5L8 6L1.5 10.5" class="mc-ah"/></marker>'
        f'<path id="mix-clock-chip0" d="{CHIP0}"/><path id="mix-clock-chip1" d="{CHIP1}"/><g id="mix-clock-btl">{BOTTLE}</g></defs>')

def chip_tpl(x_expr, y_expr, name_expr, fam_expr, delay_expr, idx_expr="0"):
    return ('<g class="mc-chip" style="--fc:var(--f-{{ ' + fam_expr + ' }});--fw:var(--f-{{ ' + fam_expr + ' }}-w);--d:{{ ' + delay_expr + ' }}s" '
            'transform="translate({{ ' + x_expr + ' }},{{ ' + y_expr + ' }})"><use href="#mix-clock-chip{{ ' + idx_expr + ' }}" class="mc-tag"/>'
            '<use href="#mix-clock-btl" class="mc-btl"/><text x="34" y="28"{{ if gt (len ' + name_expr + ') 14 }} textLength="206" lengthAdjust="spacingAndGlyphs"{{ end }}>{{ ' + name_expr + ' }}</text></g>')

T = []; A = T.append
A('''{{/* Morning or night? GENERATED by tools/gen_mix_clock.py: edit that, not this file.
     Places the two ingredients of a "Can I mix" page into the morning and evening routines, read from the page's how_to steps
     ([AM] / [PM] tags; untagged "Then ..." steps follow the step before). On the hub (no pair page) it shows retinol + vitamin C. */}}
{{ $pg := .page }}
{{ if ne $pg.Section "mix" }}{{ $pg = site.GetPage "/mix/retinol-and-vitamin-c" }}{{ end }}
{{ $p := $pg.Params }}
{{ $names := slice (dict "key" "a" "name" $p.a_name "fam" $p.a_family) (dict "key" "b" "name" $p.b_name "fam" $p.b_family) }}
{{ $am := slice }}{{ $pm := slice }}{{ $prevAM := false }}{{ $prevPM := false }}
{{ range $p.how_to }}{{ $line := lower . }}
  {{ $isAM := or (hasPrefix . "[AM]") (hasPrefix . "[AM or PM]") (hasPrefix . "[AM and/or PM]") }}
  {{ $isPM := or (hasPrefix . "[PM]") (hasPrefix . "[AM or PM]") (hasPrefix . "[AM and/or PM]") }}
  {{ if hasPrefix . "Then " }}{{ $isAM = $prevAM }}{{ $isPM = $prevPM }}{{ end }}
  {{ $prevAM = $isAM }}{{ $prevPM = $isPM }}
  {{ range $names }}{{ $n := lower .name }}{{ $short := index (split $n " ") 0 }}{{ $stem := strings.TrimSuffix "s" $n }}
    {{ $l := replaceRE (printf `(before|after) %s` $n) "" $line }}
    {{ if or (in $l $n) (in $l $stem) (and (gt (len $short) 5) (ne $short "vitamin") (in $l $short)) (and (eq .fam "sun") (in $l "spf")) }}
      {{ if and $isAM (not (in $am .key)) }}{{ $am = $am | append .key }}{{ end }}
      {{ if and $isPM (not (in $pm .key)) }}{{ $pm = $pm | append .key }}{{ end }}
    {{ end }}
  {{ end }}
{{ end }}
{{ $placed := or $am $pm }}
{{ $joined := delimit $p.how_to " " }}
{{ $gapM := findRESubmatch `(\\d+) hours?` $joined 1 }}{{ $gap := "" }}{{ with $gapM }}{{ $gap = index (index . 0) 1 }}{{ end }}
{{ $first := "a" }}{{ $hasFirst := false }}{{ range $p.how_to }}{{ if in (lower .) "first" }}{{ $hasFirst = true }}{{ if in (lower .) (lower $p.b_name) }}{{ $first = "b" }}{{ end }}{{ end }}{{ end }}
{{ $v := $p.verdict }}
{{ $bshort := replace $p.b_name " supplements" "" }}
<div class="ex__head">
  <p class="ex__title">{{ if $placed }}Where each one goes in your day{{ else if $gap }}Keep them at least {{ $gap }} hours apart{{ else if eq $v "avoid" }}These two don't belong in the same day{{ else if eq $v "check" }}Ask before you combine these{{ else }}Timing matters more than the routine{{ end }}</p>
  <p class="ex__lede">{{ $p.a_name }} and {{ $p.b_name }}: {{ lower $p.verdict_label }}. {{ if $placed }}Watch the clock hand move from morning to evening, then read the steps below.{{ else if eq $v "avoid" }}Read why below.{{ else if eq $v "check" }}The steps below explain why.{{ else }}The steps below explain the timing.{{ end }}</p>
</div>''')

# --- avoid ---
A('{{ if and (eq $v "avoid") (not $placed) }}<svg viewBox="0 20 600 170" role="img" aria-labelledby="mix-clock-t3 mix-clock-d3"><title id="mix-clock-t3">Do not combine {{ $p.a_name }} and {{ $p.b_name }}</title>'
  '<desc id="mix-clock-d3">Two hand-drawn product tags, {{ $p.a_name }} and {{ $bshort }}, crossed through with a red pen: not together.</desc>')
A(DEFS)
A('  ' + chip_tpl('20', '60', '$p.a_name', '$p.a_family', '0'))
A('  ' + chip_tpl('328', '60', '$bshort', '$p.b_family', '0.3', '1'))
A(f'  <path class="mc-x draw d3" pathLength="1" d="{line(282, 48, 318, 116, 1.2, 20)}"/><path class="mc-x draw d4" pathLength="1" d="{line(320, 50, 280, 114, 1.2, 20)}"/>')
A('  <text class="hand mc-xnote" x="300" y="160" text-anchor="middle">not together</text>')
A('</svg>')

# --- placed or any-time dial ---
A('{{ else if $placed }}<svg viewBox="0 0 600 384" role="img" aria-labelledby="mix-clock-t mix-clock-d">')
A('  <title id="mix-clock-t">Morning and evening routine for {{ $p.a_name }} and {{ $p.b_name }}</title>')
A('  <desc id="mix-clock-d">A hand-drawn 24-hour clock face, with the daytime half washed yellow with a sun and the night half washed blue with a moon and stars. '
  'A pin at about 7:30 in the morning leads down to the morning tray, and a pin at about 9:30 at night leads to the evening tray; the clock hand sweeps from one to the other. '
  'Morning: {{ range $i, $k := $am }}{{ if $i }} and {{ end }}{{ if eq $k "a" }}{{ $p.a_name }}{{ else }}{{ $p.b_name }}{{ end }}{{ end }}{{ if not $am }}nothing needed{{ end }}. '
  'Evening: {{ range $i, $k := $pm }}{{ if $i }} and {{ end }}{{ if eq $k "a" }}{{ $p.a_name }}{{ else }}{{ $p.b_name }}{{ end }}{{ end }}{{ if not $pm }}nothing needed{{ end }}.</desc>')
A(DEFS)
A(dial('placed'))
A(f'  <path class="mc-tray mc-tray--am" d="{TRAY_AM}"/><path class="mc-tray mc-tray--pm" d="{TRAY_PM}"/>')
A(f'  <g class="mc-traylab" aria-hidden="true"><g class="mc-mini">{sun(38, 268, 7)}</g><text class="mc-lab" x="58" y="277">Morning</text>'
  f'<g class="mc-mini">{moon(338, 268, 9)}</g><text class="mc-lab" x="356" y="277">Evening</text></g>')
A('''  {{ $slots := dict "am" $am "pm" $pm }}
  {{ range $si, $slot := slice "am" "pm" }}{{ $list := index $slots $slot }}{{ $x0 := cond (eq $slot "am") 24 324 }}
    {{ range $i, $k := $list }}{{ $nm := cond (eq $k "a") $p.a_name $p.b_name }}{{ $fam := cond (eq $k "a") $p.a_family $p.b_family }}{{ $y := add 290 (mul $i 44) }}{{ $d := add (cond (eq $slot "am") 0.5 3.1) (mul $i 0.22) }}
    ''' + chip_tpl('$x0', '$y', '$nm', '$fam', '$d', '$i') + '''{{ end }}
    {{ if not $list }}<text class="hand mc-empty" x="{{ add $x0 126 }}" y="330" text-anchor="middle">nothing needed</text>{{ end }}
  {{ end }}''')
A(f'  {{{{ if eq $v "avoid" }}}}<path class="mc-x" d="{line(150, 40, 450, 220, 1.5, 40)}"/><path class="mc-x" d="{line(450, 40, 150, 220, 1.5, 40)}"/>{{{{ end }}}}')
A('</svg>')

# --- gap: two doses at least N hours apart ---
A('{{ else if $gap }}{{ $n1 := cond (eq $first "a") $p.a_name $p.b_name }}{{ $n2 := cond (eq $first "a") $p.b_name $p.a_name }}{{ $f1 := cond (eq $first "a") $p.a_family $p.b_family }}{{ $f2 := cond (eq $first "a") $p.b_family $p.a_family }}'
  '{{ $g := float $gap }}{{ $hrs := add (mul (int $gap) 2) 1 }}{{ $s := div 480.0 $hrs }}{{ $bx := add 60 (mul $g $s) }}'
  '{{ if $hasFirst }}{{ $n1 = printf "1. %s" $n1 }}{{ $n2 = printf "2. %s" $n2 }}{{ end }}')
A('<svg viewBox="0 20 600 270" role="img" aria-labelledby="mix-clock-t2 mix-clock-d2"><title id="mix-clock-t2">{{ if $hasFirst }}Take {{ cond (eq $first "a") $p.a_name $p.b_name }} first, then {{ cond (eq $first "a") $p.b_name $p.a_name }} at least {{ $gap }} hours later{{ else }}Keep {{ $p.a_name }} and {{ $p.b_name }} at least {{ $gap }} hours apart, in either order{{ end }}</title>')
A('  <desc id="mix-clock-d2">A hand-drawn timeline in hours. The first product is taken at hour 0; a green highlighter band covers the first {{ $gap }} hours, the minimum wait; the second product can be taken any time after the band ends.</desc>')
A(DEFS)
A('  ' + chip_tpl('16', '40', '$n1', '$f1', '0'))
A('  ' + chip_tpl('332', '40', '$n2', '$f2', '0.9', '1'))
A('  <g class="mc-band-g"><path class="mc-band" d="M60 {{ 174 }}h{{ sub $bx 60 }}v24h-{{ sub $bx 60 }}z"/></g>')
A(f'  <g class="ink" aria-hidden="true"><path class="mc-axis" d="{line(52, 200, 566, 200, .8, 30)}"/></g>')
A('  <g class="mc-hticks" aria-hidden="true">{{ range $h := seq 0 $hrs }}{{ $x := add 60 (mul $h $s) }}<path d="M{{ $x }} 194v12"/><text class="hand" x="{{ $x }}" y="230" text-anchor="middle">{{ $h }}h</text>{{ end }}</g>')
A('  <path class="hand-line mc-lead draw" pathLength="1" d="M58 84C62 112 56 140 60 168" marker-end="url(#mix-clock-hd)"/>')
A('  <path class="hand-line mc-lead draw d3" pathLength="1" d="M360 84C340 130 {{ add $bx 30 }} 140 {{ add $bx 2 }} 168" marker-end="url(#mix-clock-hd)"/>')
A('  <path class="mc-after draw d4" pathLength="1" d="M{{ add $bx 8 }} 186H556" marker-end="url(#mix-clock-hd)"/><text class="hand mc-afterlab" x="{{ add $bx 120 }}" y="176">any time after</text>')
hg = ('<path class="mc-glass" d="M-11 -18h22M-11 18h22M-9 -18c0 12 9 12 9 18s-9 6-9 18M9 -18c0 12-9 12-9 18s9 6 9 18"/>'
      '<path class="mc-sand" d="M-6 -10h12c-2 5-6 6-6 9-0-3-4-4-6-9zM-7 16c2-6 7-8 7-12 0 4 5 6 7 12z"/>')
A('  <g class="mc-hg" transform="translate(438 122)" aria-hidden="true">' + hg + '</g>')
A('  {{ if not $hasFirst }}<text class="hand mc-order" x="462" y="128">either one first</text>{{ end }}')
A('  <text class="mc-lab" x="{{ div (add 60 $bx) 2 }}" y="268" text-anchor="middle">at least {{ $gap }} hours</text>')
A('</svg>')

# --- check: ask a professional ---
A('{{ else if eq $v "check" }}<svg viewBox="0 20 600 170" role="img" aria-labelledby="mix-clock-t4 mix-clock-d4"><title id="mix-clock-t4">Check before combining {{ $p.a_name }} and {{ $p.b_name }}</title>'
  '<desc id="mix-clock-d4">Two hand-drawn product tags, {{ $p.a_name }} and {{ $p.b_name }}, with a big question mark between them and a note: ask your doctor or pharmacist first.</desc>')
A(DEFS)
A('  ' + chip_tpl('16', '60', '$p.a_name', '$p.a_family', '0'))
A('  ' + chip_tpl('332', '60', '$p.b_name', '$p.b_family', '0.3', '1'))
A('  <path class="mc-q draw d2" pathLength="1" d="M288 64c0-12 24-14 24 0 0 10-12 10-12 24"/><circle class="mc-qdot" cx="300" cy="106" r="3.5"/>')
A('  <text class="hand mc-qnote" x="300" y="160" text-anchor="middle">ask your doctor or pharmacist first</text>')
A('</svg>')

# --- together, no set time ---
A('{{ else }}<svg viewBox="0 0 600 390" role="img" aria-labelledby="mix-clock-t mix-clock-d">')
A('  <title id="mix-clock-t">{{ $p.a_name }} and {{ $p.b_name }}: no set time of day</title>')
A('  <desc id="mix-clock-d">A hand-drawn 24-hour clock face, day half yellow with a sun, night half blue with a moon. The clock hand sweeps all the way round: there is no set morning or evening slot. Below, one tray holds {{ $p.a_name }} and {{ $p.b_name }}. {{ $p.verdict_label }}.</desc>')
A(DEFS)
A(dial('any'))
A(f'  <path class="mc-tray mc-tray--one" d="{TRAY_ONE}"/><text class="mc-lab" x="300" y="281" text-anchor="middle">When it suits you</text>')
A('  ' + chip_tpl('174', '292', '$p.a_name', '$p.a_family', '0.6'))
A('  ' + chip_tpl('174', '336', '$p.b_name', '$p.b_family', '0.8', '1'))
A('  <text class="hand mc-see" x="458" y="372">steps below</text>')
A('</svg>{{ end }}')
A('''<p class="ex__readout" aria-live="polite">{{ $p.short_answer }}</p>
<figcaption>Based on the steps on this page. {{ with $p.evidence_note }}{{ . }}{{ end }}</figcaption>''')

pth = pathlib.Path(__file__).resolve().parent.parent / 'layouts/partials/explainers/mix-clock.html'
pth.write_text("\n".join(T) + "\n")
print(pth, len("\n".join(T)), "bytes")
