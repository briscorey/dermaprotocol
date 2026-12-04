"""Generate the organic SVG + CSS for the ph-scale explainer.
Writes the <svg> block in layouts/partials/explainers/ph-scale.html (it contains Hugo template actions, so the
partial must define $p, $x, $free before the svg) and the whole of assets/css/ex/ph-scale.css.
Hooks used by static/js/ex/ph-scale.js: [data-ph-mark] (translateX(48 + 36*pH)), [data-ph-val], [data-ph-mtxt],
[data-ph-mols] with ten .ph-mol children (.is-ion when the acid has let go of its H+), and --dc (dropper colour).

Layout (viewBox 600 x 430): dropper 14-120 · hand-painted indicator strip 128-178 (x = 30 + 36*pH)
· annotations 184-282 · free-acid molecules 296-424."""
import math, random, re, pathlib

R = random.Random(5)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')
def X(ph): return 48 + 36 * ph

def loop(pts):
    n = len(pts)
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return "".join(d).replace(" -", "-") + "Z"

def swatch(x0, y0, w, h):
    """A dab of watercolour: roughly rectangular, soft irregular edges."""
    j = lambda: R.uniform(-1.4, 1.4)
    pts = [(x0 + 3 + j(), y0 + j()), (x0 + w / 2 + j(), y0 + j() - .6), (x0 + w - 3 + j(), y0 + j()),
           (x0 + w + j(), y0 + h * .35 + j()), (x0 + w + j(), y0 + h * .7 + j()), (x0 + w - 3 + j(), y0 + h + j()),
           (x0 + w / 2 + j(), y0 + h + j() + .6), (x0 + 3 + j(), y0 + h + j()), (x0 + j(), y0 + h * .7 + j()), (x0 + j(), y0 + h * .35 + j())]
    return loop(pts)

SY, SH = 128, 50
MOL = ('<path class="ph-body" d="M0 -13L11.3 -6.5V6.5L0 13-11.3 6.5V-6.5Z"/><text class="ph-minus" y="6" text-anchor="middle">−</text>'
       '<g class="ph-h"><g class="ph-hb"><circle cx="15" cy="-14" r="7"/><text x="15" y="-10" text-anchor="middle">H</text><text class="ph-plus" x="24" y="-18">+</text></g></g>')
out = []
A = out.append
A('<svg viewBox="0 0 600 430" role="img" aria-labelledby="ph-scale-t ph-scale-d" data-ph-svg>')
A('  <title id="ph-scale-t">A pH indicator strip from 0 to 14</title>')
A('  <desc id="ph-scale-d">A hand-painted pH indicator strip from 0 to 14, red at the acid end through orange, yellow and green at neutral 7 to blue and purple at the alkaline end. A glass dropper above it drips the chosen product onto its pH. Under the strip: vitamin C serums and acid exfoliants sit around pH 3 to 3.5; skin\'s surface, its acid mantle, sits at about pH 4.7; niacinamide is near neutral at about 6; most bar soap is pH 9 to 10. Below, ten acid molecules show how much of an acid is in its free, uncharged form at the chosen pH: a free molecule still holds its hydrogen, a charged one has let it go. The lower the pH, the more molecules hold on to their hydrogen.</desc>')
A('  <defs>'
  '<path id="ph-scale-dropp" d="M0 -6C2.4 -2.6 4.4 0 4.4 2.4A4.4 4.4 0 0 1 -4.4 2.4C-4.4 0 -2.4 -2.6 0 -6Z"/>'
  '</defs>')

# ---------- the strip ----------
A('  <g class="ph-strip">')
A('   <g class="wash">')
for i in range(15):
    A(f'    <path class="ph-cell" style="--i:{i};fill:var(--ph{i})" d="{swatch(30 + 36 * i + .8, SY + R.uniform(-1, 1), 34.4, SH)}"/>')
A('   </g>')
A(f'   <path class="ph-frame" d="M28 {SY - 2} C150 {SY - 3.5} 420 {SY - .5} 572 {SY - 2.5} C573 {SY + 18} 572 {SY + 36} 572.5 {SY + SH + 2} C420 {SY + SH + 3.5} 160 {SY + SH + 1} 28.5 {SY + SH + 2} C27.5 {SY + 34} 28.5 {SY + 16} 28 {SY - 2}Z"/>')
for i in range(15):
    A(f'   <text class="ph-num" x="{X(i)}" y="{SY + 33}" text-anchor="middle">{i}</text>')
A(f'   <path class="hand-line draw ph-loop" pathLength="1" d="M{f(X(4.7) + 4)} {SY - 7} C{f(X(4.7) + 50)} {SY - 6} {f(X(4.7) + 48)} {SY + SH + 8} {f(X(4.7))} {SY + SH + 8} C{f(X(4.7) - 49)} {SY + SH + 8} {f(X(4.7) - 48)} {SY - 6} {f(X(4.7) + 12)} {SY - 10}"/>')
A('  </g>')

# ---------- annotations under the strip ----------
B = SY + SH + 6   # 184
A('  <g class="ph-notes" aria-hidden="true">')
# acid serums bracket 3-3.5
A(f'   <path class="ph-brk ph-acid" d="M{X(3) - 3} {B} q1 7 4 7 h{X(3.5) - X(3) - 2} q3 0 4 -7"/>')
A(f'   <path class="ph-lead" d="M{f((X(3) + X(3.5)) / 2)} {B + 8} C{X(3.25)} {B + 14} 140 {B + 14} 128 {B + 20}"/>')
# skin: a tiny skin slab with its acid mantle, and a tick
A(f'   <path class="ph-tri" d="M{f(X(4.7))} {B}l-8 13h16z"/>')
A(f'   <path class="ph-lead" d="M{f(X(4.7))} {B + 14} V{B + 38}"/>')
# niacinamide tick at 6
A(f'   <path class="ph-brk" d="M{X(6)} {B} v8"/><path class="ph-lead" d="M{X(6)} {B + 9} V{B + 16}"/>')
# soap bracket 9-10
A(f'   <path class="ph-brk" d="M{X(9)} {B} q1 7 5 7 h{X(10) - X(9) - 10} q4 0 5 -7"/>')
# labels: row 1 = acids, niacinamide; row 2 = skin + acid mantle, soap
A('   <g class="lab-wide">')
A(f'    <text class="ph-l" x="100" y="{B + 34}" text-anchor="middle">acid serums 3–3.5</text>')
A(f'    <text class="ph-l" x="{X(6) + 10}" y="{B + 34}">niacinamide ≈ 6</text>')
A(f'    <text class="ph-skin" x="{f(X(4.7))}" y="{B + 62}" text-anchor="middle">skin ≈ 4.7</text>')
A(f'    <text class="hand ph-mantle" x="{f(X(4.7) + 60)}" y="{B + 62}">the acid mantle</text>')
A(f'    <text class="ph-l" x="570" y="{B + 62}" text-anchor="end">most soap 9–10</text>')
A('   </g>')
A('   <g class="lab-narrow">')
A(f'    <text class="ph-l" x="96" y="{B + 38}" text-anchor="middle">acids 3–3.5</text>')
A(f'    <text class="ph-l" x="{X(6) + 10}" y="{B + 38}">niacinamide 6</text>')
A(f'    <text class="ph-skin" x="{f(X(4.7))}" y="{B + 70}" text-anchor="middle">skin 4.7</text>')
A(f'    <text class="hand ph-mantle" x="{f(X(4.7) + 62)}" y="{B + 70}">acid mantle</text>')
A(f'    <text class="ph-l" x="570" y="{B + 70}" text-anchor="end">soap 9–10</text>')
A('   </g>')
A(f'   <path class="ph-lead" d="M{X(10) - 2} {B + 8} C{X(10) + 30} {B + 14} {X(10) + 66} {B + 26} {X(10) + 80} {B + 42}"/>')
A(f'   <text class="ph-zone" x="30" y="{B + 98}">← more acidic</text>')
A(f'   <text class="ph-zone" x="{X(7)}" y="{B + 98}" text-anchor="middle">neutral</text>')
A(f'   <text class="ph-zone" x="570" y="{B + 98}" text-anchor="end">more alkaline →</text>')
A('  </g>')

# ---------- the dropper (moves) ----------
A('  <g class="ph-mark" data-ph-mark style="transform:translateX({{ $x }}px);--dc:var(--ph{{ int (math.Round $p.ph) }})">')
A('   <g class="ph-dropper">')
A('    <path class="ph-bulb" d="M-10 44C-14 30 -13 16 -6 12C-2 9.5 2 9.5 6 12C13 16 14 30 10 44Z"/>')
A('    <path class="ph-collar" d="M-11 43.5C-4 42.5 4 42.5 11 43.5L10.5 50C4 49 -4 49 -10.5 50Z"/>')
A('    <path class="ph-glass" d="M-6.5 50L-6 94C-6 98 -2.5 102 -1.6 112H1.6C2.5 102 6 98 6 94L6.5 50Z"/>')
A('    <path class="ph-liquid" d="M-4.2 74L-4 94C-4 97.5 -1.2 101 -.9 109H.9C1.2 101 4 97.5 4 94L4.2 74Z"/>')
A('    <path class="ph-shine" d="M-3 56V88"/>')
A('   </g>')
A('   <use class="ph-drop" href="#ph-scale-dropp" y="118"/>')
A(f'   <ellipse class="ph-ripple" cx="0" cy="{SY + 2}" rx="12" ry="3.5"/>')
A('   <text class="ph-val" x="16" y="74" data-ph-val>pH {{ $p.ph }}</text>')
A('  </g>')

# ---------- free acid: ten molecules ----------
MY = 360
A('  <g class="ph-meter">')
A('   <text class="ph-mtxt" x="30" y="312" data-ph-mtxt>{{ if $p.acid }}Free (uncharged) {{ $p.acid }}: about {{ $free }}%{{ else }}{{ $p.mnote }}{{ end }}</text>')
A('   <g class="ph-mols{{ if not $p.acid }} is-off{{ end }}" data-ph-mols>')
for i in range(10):
    x = 52 + 54 * i
    A(f'    <g class="ph-mol{{{{ if ge {i} $nfree }}}} is-ion{{{{ end }}}}" transform="translate({x} {MY + R.uniform(-3, 3):.0f})">{MOL}</g>')
A('   </g>')
A('   <g class="ph-key">')
A('    <g class="ph-mol" transform="translate(44 410) scale(.62)">' + MOL + '</g><text class="ph-k" x="66" y="416"><tspan class="lab-wide">free acid: holds its H, crosses into skin, can sting</tspan><tspan class="lab-narrow">free acid</tspan></text>')
A('   </g>')
A('   <g class="ph-key ph-key2">')
A('    <g class="ph-mol is-ion" transform="translate(500 410) scale(.62)">' + MOL + '</g><text class="ph-k" x="522" y="416"><tspan class="lab-wide">charged</tspan><tspan class="lab-narrow">charged</tspan></text>')
A('   </g>')
A('  </g>')
A('</svg>')
svg = "\n".join(out)

S = ".ex--ph-scale"
pal = ["--tx-vessel-wall", "--tx-vessel", "--tx-inflame", "--tx-uvb", "--hl-limited", "--tx-visible", "--hl-moderate",
       "--hl-strong", "--f-barrier", "--tx-water", "--f-supplement", "--f-antimicrobial", "--tx-bacteria", "--tx-uva", "--f-retinoid"]
css = f"""/* Hand-painted pH strip (generated by tools/gen_ph_scale.py; edit the generator, not this file).
   Universal-indicator colours built from the tissue and site palettes, so dark mode follows automatically. */
{S}{{{";".join(f"--ph{i}:var({c})" for i, c in enumerate(pal))}}}
{S} svg text{{font-size:20px}}
{S} .ph-cell{{fill-opacity:.62;stroke:none}}
{S} .ph-frame{{fill:none;stroke:var(--tx-outline);stroke-width:2}}
{S} .ph-num{{font-weight:800;font-size:21px;pointer-events:none}}
{S} .ph-brk{{fill:none;stroke:var(--ink);stroke-width:2;stroke-linecap:round}}
{S} .ph-brk.ph-acid{{stroke:var(--f-exfoliant)}}
{S} .ph-lead{{fill:none;stroke:var(--ink);stroke-width:1.2;stroke-dasharray:2 3;opacity:.7}}
{S} .ph-tri{{fill:var(--pen)}}
{S} .ph-l{{font-weight:700;font-size:18px}}
{S} .ph-skin{{fill:var(--pen);font-weight:800;font-size:20px}}
{S} svg text.ph-mantle{{font-size:22px}}
{S} .ph-zone{{fill:var(--text-muted);font-size:18px}}
/* dropper */
{S} .ph-mark{{transition:transform .45s ease}}
{S} .ph-bulb{{fill:var(--f-brightener);stroke:var(--tx-outline);stroke-width:1.6}}
{S} .ph-collar{{fill:var(--tx-outline);opacity:.85}}
{S} .ph-glass{{fill:var(--paper);fill-opacity:.7;stroke:var(--tx-outline);stroke-width:1.6;stroke-linejoin:round}}
{S} .ph-liquid,{S} .ph-drop{{fill:var(--dc);transition:fill .45s}}
{S} .ph-drop{{stroke:var(--tx-outline);stroke-width:.8;opacity:0}}
{S} .ph-shine{{fill:none;stroke:var(--text-inverse);stroke-width:1.6;stroke-linecap:round;opacity:.8}}
{S} .ph-ripple{{fill:none;stroke:var(--tx-outline);stroke-width:1.2;opacity:0;transform-box:fill-box;transform-origin:center}}
{S} .ph-val{{font-weight:800;font-size:22px;fill:var(--ink)}}
/* molecules: hexagon body (the acid) holding a hydrogen; charged ones have let it go */
{S} .ph-mtxt{{font-weight:700}}
{S} .ph-body{{fill:var(--f-exfoliant-w);stroke:var(--f-exfoliant);stroke-width:2;stroke-linejoin:round}}
{S} .ph-minus{{font-size:22px;font-weight:800;fill:var(--f-exfoliant);opacity:0;transition:opacity .4s}}
{S} .ph-h{{transition:transform .5s ease,opacity .5s}}
{S} .ph-hb circle{{fill:var(--hl-moderate);stroke:var(--tx-outline);stroke-width:1.2}}
{S} .ph-hb text{{font-size:11px;font-weight:800;fill:#14213D}}
{S} .ph-hb .ph-plus{{font-size:13px;fill:var(--ink);opacity:0;transition:opacity .4s}}
{S} .is-ion .ph-minus{{opacity:1}}
{S} .is-ion .ph-h{{transform:translate(9px,-15px);opacity:.75}}
{S} .is-ion .ph-plus{{opacity:1}}
{S} .ph-mols{{transition:opacity .4s}}
{S} .ph-mols.is-off{{opacity:.18}}
{S} .ph-k{{font-size:17px;fill:var(--text-secondary)}}
{S} .lab-narrow{{display:none}}
/* motion: swatches paint in, the dropper drips onto the strip, free hydrogens bob loose */
.ex--live{S} .ph-cell{{animation:ph-in .4s ease-out both;animation-delay:calc(var(--i) * 50ms)}}
.ex--live{S} .ph-drop{{animation:ph-drip 2.4s ease-in 1s infinite}}
.ex--live{S} .ph-ripple{{animation:ph-rip 2.4s ease-out 1s infinite}}
.ex--live{S} .ph-mols .is-ion .ph-hb{{animation:ph-bob 2.6s ease-in-out infinite}}
.ex--live{S} .ph-mol:nth-child(2n) .ph-hb{{animation-delay:-1.1s}}
@keyframes ph-in{{from{{opacity:0;transform:translateY(-10px)}}to{{opacity:1;transform:none}}}}
@keyframes ph-drip{{0%{{opacity:0;transform:translateY(-4px)}}15%{{opacity:1}}55%{{opacity:1;transform:translateY(12px)}}62%,100%{{opacity:0;transform:translateY(14px)}}}}
@keyframes ph-rip{{0%,55%{{opacity:0;transform:scale(.3)}}60%{{opacity:.9}}100%{{opacity:0;transform:scale(1.6)}}}}
@keyframes ph-bob{{50%{{transform:translate(2px,-3px)}}}}
{S} .ph-lab{{display:block;margin-top:10px;font-weight:700}}
{S} .ph-lab output{{font-family:var(--font-mono)}}
@media(max-width:560px){{{S} .lab-wide{{display:none}}{S} .lab-narrow{{display:inline}}{S} .ph-l{{font-size:25px}}{S} .ph-skin{{font-size:26px}}{S} svg text.ph-mantle{{font-size:27px}}{S} .ph-zone{{font-size:23px}}{S} .ph-num{{font-size:24px}}{S} .ph-mtxt{{font-size:23px}}{S} .ph-k{{font-size:23px}}{S} .ph-val{{font-size:27px}}}}
"""
root = pathlib.Path(__file__).resolve().parent.parent
p = root / 'layouts/partials/explainers/ph-scale.html'
s = p.read_text()
assert re.search(r'<svg viewBox="0 0 600 \d+"', s)
s = re.sub(r'<svg viewBox="0 0 600 \d+".*?</svg>', lambda m: svg, s, count=1, flags=re.S)
p.write_text(s)
(root / 'assets/css/ex/ph-scale.css').write_text(css)
print(len(svg), "bytes of SVG,", len(css), "bytes of CSS")
