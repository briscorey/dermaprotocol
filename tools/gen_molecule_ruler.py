"""Generate layouts/partials/explainers/molecule-ruler.html: a hand-drawn log ruler of molecular weight with the 500 Da line.
Run: PYTHONPATH=<dir with rdkit> python3 tools/gen_molecule_ruler.py
  (RDKit is only needed to lay out the skeletal formulas: pip install --target /tmp/pylib rdkit). Writes the whole partial
  and the per-molecule CSS rules at the end of assets/css/ex/molecule-ruler.css (between the GENERATED markers).
Weights: PubChem (CID in MOLS). Hyaluronic acid range: Pavicic 2011 trial. Collagen ~300,000 Da: textbook value for one
type I collagen molecule (three chains of ~1,000 amino acids); length ~300 nm from Shoulders & Raines 2009.
viewBox 600x452: top scene y 0-170 (molecule panel x 8-335, 'door test' x 345-590), zoom ruler (50-1,000 Da) axis y 268,
main ruler (50-3,000,000 Da) axis y 400."""
import math, random, pathlib, re
from rdkit import Chem
from rdkit.Chem import rdDepictor
rdDepictor.SetPreferCoordGen(True)
R = random.Random(5)
def f(v): return f"{v:.1f}".rstrip('0').rstrip('.')

# key, name, short name (phones), weight shown, weight for placement, family, PubChem CID, SMILES, route, readout
MOLS = [
 ("gly", "Glycolic acid", "Glycolic", "76 Da", 76.05, "exfoliant", 757, "C(C(=O)O)O", "in",
  "<b>Glycolic acid, 76 Da: the smallest here, about a sixth of the line.</b> It slips in easily, which is one reason it can sting more than bigger acids such as lactic or mandelic acid. <i>So:</i> start with a low strength a few nights a week."),
 ("nia", "Niacinamide", "Niacinamide", "122 Da", 122.12, "brightener", 936, "C1=CC(=CN=C1)C(=O)N", "in",
  "<b>Niacinamide, 122 Da: well under the line.</b> Small and water-loving, it reaches the living epidermis. In a 12-week trial, 5% niacinamide improved fine lines, blotchiness and dark spots. <i>So:</i> an easy everyday ingredient, but give it 8 to 12 weeks."),
 ("sal", "Salicylic acid", "Salicylic", "138 Da", 138.12, "exfoliant", 338, "C1=CC=C(C(=C1)C(=O)O)O", "in",
  "<b>Salicylic acid, 138 Da: small and oil-loving.</b> Being small gets it in; liking oil lets it into oily pores too. <i>So:</i> the acid to pick for blackheads and clogged pores."),
 ("vc", "Vitamin C", "Vit C", "176 Da", 176.12, "antioxidant", 54670067, "C(C(C1C(=C(C(=O)O1)O)O)O)O", "in",
  "<b>Vitamin C (L-ascorbic acid), 176 Da: small, but size isn't everything.</b> It loves water, and at the skin's normal acidity most of it carries an electric charge, which holds it back. In lab tests on pig skin it only got in from serums more acidic than pH 3.5. <i>So:</i> with vitamin C, the formula matters as much as the molecule."),
 ("aze", "Azelaic acid", "Azelaic", "188 Da", 188.22, "antimicrobial", 2266, "C(CCCC(=O)O)CCCC(=O)O", "in",
  "<b>Azelaic acid, 188 Da: comfortably small.</b> It gets in well enough to calm spots and redness and to even out dark marks. <i>So:</i> a good choice for acne, rosacea and marks; give it a couple of months."),
 ("rol", "Retinol", "Retinol", "287 Da", 286.5, "retinoid", 445354, "CC1=C(C(CCC1)(C)C)C=CC(=CC=CC(=CCO)C)C", "in",
  "<b>Retinol, 287 Da: under the line and oil-loving.</b> It reaches the living epidermis, where skin cells turn it into retinoic acid. <i>So:</i> getting in is not the problem; irritation is, so start slowly."),
 ("tre", "Tretinoin", "Tretinoin", "300 Da", 300.4, "retinoid", 444795, "CC1=C(C(CCC1)(C)C)C=CC(=CC=CC(=CC(=O)O)C)C", "in",
  "<b>Tretinoin, 300 Da: about the same size as retinol.</b> It is retinoic acid itself, so it needs no converting and works faster and more strongly. <i>So:</i> it is prescription-only in many countries; use it with a doctor's advice."),
 ("cer", "Ceramide NP", "Ceramide", "about 580 Da", 584.0, "barrier", 9898642, "CCCCCCCCCCCCCCCCCC(=O)NC(CO)C(C(CCCCCCCCCCCCCC)O)O", "sc",
  "<b>Ceramide NP, about 580 Da: just over the line, and that's fine.</b> It does not need to go deep: its job is to top up the fatty mortar between the dead cells of the outer layer. <i>So:</i> for dry, tight or stinging skin, \"too big\" is not a flaw here."),
 ("pep", "Palmitoyl pentapeptide-4", "Peptide", "802 Da", 802.1, "supplement", 9897237, "CCCCCCCCCCCCCCCC(=O)NC(CCCCN)C(=O)NC(C(C)O)C(=O)NC(C(C)O)C(=O)NC(CCCCN)C(=O)NC(CO)C(=O)O", "sc",
  "<b>Palmitoyl pentapeptide-4, 802 Da: well over the line.</b> A fatty tail is added to help it in, but how much reaches the dermis is uncertain and the trials are small. <i>So:</i> a gentle extra, not a replacement for a retinoid."),
 ("ha", "Hyaluronic acid", "HA", "50,000 to 2,000,000 Da", None, "barrier", None, None, "top",
  "<b>Hyaluronic acid, 50,000 to 2,000,000 Da: 100 to 4,000 times the line.</b> It holds water on the surface. In one trial all sizes improved hydration, but only the smaller ones reduced wrinkle depth. <i>So:</i> put it on damp skin and seal it in with a moisturiser."),
 ("col", "Collagen", "Collagen", "about 300,000 Da", 300000, "limited", None, None, "top",
  "<b>Collagen, about 300,000 Da: some 600 times the line.</b> One collagen molecule is a stiff rope about 300 nanometres long. In a cream it sits on top as a moisturising film; it cannot join the collagen in your dermis. <i>So:</i> judge a collagen cream as a moisturiser."),
]
FOCUS = {"glycolic-acid": "gly", "niacinamide": "nia", "niacinamide-vs-vitamin-c": "nia", "salicylic-acid": "sal", "vitamin-c": "vc",
         "azelaic-acid": "aze", "retinol": "rol", "retinal": "rol", "retinol-vs-tretinoin": "rol", "tretinoin": "tre", "ceramides": "cer",
         "barrier-repair": "cer", "peptides": "pep", "hyaluronic-acid": "ha", "hyaluronic-acid-vs-ceramides": "ha",
         "collagen-peptides": "col", "oral-collagen-vs-topical-collagen": "col"}

# ---------- scales ----------
ZX0, ZX1, ZLO, ZHI = 30, 580, 50, 1000
MX0, MX1, MLO, MHI = 30, 580, 50, 3_000_000
def zx(m): return ZX0 + (math.log10(m) - math.log10(ZLO)) / (math.log10(ZHI) - math.log10(ZLO)) * (ZX1 - ZX0)
def mx(m): return MX0 + (math.log10(m) - math.log10(MLO)) / (math.log10(MHI) - math.log10(MLO)) * (MX1 - MX0)
ZY, MY = 270, 440
BOND = 24 / 1.5  # svg units per RDKit unit (1.5 = one bond); ceramide and the peptide are shrunk to fit

def jit(v, a=.5): return v + R.uniform(-a, a)

def skeletal(smi, cx, cy, maxw=300, maxh=80):
    m = Chem.MolFromSmiles(smi)
    Chem.Kekulize(m, clearAromaticFlags=True)
    rdDepictor.Compute2DCoords(m)
    c = m.GetConformer()
    raw = [(c.GetAtomPosition(i).x, -c.GetAtomPosition(i).y) for i in range(m.GetNumAtoms())]
    w = max(p[0] for p in raw) - min(p[0] for p in raw); h = max(p[1] for p in raw) - min(p[1] for p in raw)
    sc = min(BOND, maxw / w, maxh / max(h, .01))
    P = [(x * sc, y * sc) for x, y in raw]
    xs = [p[0] for p in P]; ys = [p[1] for p in P]
    ox, oy = cx - (min(xs) + max(xs)) / 2, cy - (min(ys) + max(ys)) / 2
    P = [(x + ox, y + oy) for x, y in P]
    ri = m.GetRingInfo()
    het = {a.GetIdx(): a for a in m.GetAtoms() if a.GetSymbol() != 'C'}
    single, dbl = [], []
    for b in m.GetBonds():
        i, j = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
        (x1, y1), (x2, y2) = P[i], P[j]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        s1 = 5.5 if i in het else 0; s2 = 5.5 if j in het else 0
        a1 = (x1 + ux * s1, y1 + uy * s1); a2 = (x2 - ux * s2, y2 - uy * s2)
        single.append(f"M{f(jit(a1[0]))} {f(jit(a1[1]))}L{f(jit(a2[0]))} {f(jit(a2[1]))}")
        if b.GetBondType() == Chem.BondType.DOUBLE:
            nx, ny = -uy, ux
            rings = [r for r in ri.AtomRings() if i in r and j in r]
            if rings:
                rc = rings[0]; rcx = sum(P[k][0] for k in rc) / len(rc); rcy = sum(P[k][1] for k in rc) / len(rc)
                mxp, myp = (x1 + x2) / 2, (y1 + y2) / 2
                if (rcx - mxp) * nx + (rcy - myp) * ny < 0: nx, ny = -nx, -ny
            else:
                # put the second line on the side away from most neighbours
                nb = [P[k.GetIdx()] for k in m.GetAtomWithIdx(i).GetNeighbors() if k.GetIdx() != j] + [P[k.GetIdx()] for k in m.GetAtomWithIdx(j).GetNeighbors() if k.GetIdx() != i]
                if nb:
                    sx = sum((p[0] - (x1 + x2) / 2) * nx + (p[1] - (y1 + y2) / 2) * ny for p in nb)
                    if sx > 0: nx, ny = -nx, -ny
            off = 3.6; sh = .18 * L
            b1 = (a1[0] + nx * off + (ux * sh if not s1 else 0), a1[1] + ny * off + (uy * sh if not s1 else 0))
            b2 = (a2[0] + nx * off - (ux * sh if not s2 else 0), a2[1] + ny * off - (uy * sh if not s2 else 0))
            dbl.append(f"M{f(b1[0])} {f(b1[1])}L{f(b2[0])} {f(b2[1])}")
    o = [f'<path class="mr-bond" d="{"".join(single + dbl)}"/>']
    for i, a in het.items():
        h = a.GetTotalNumHs(); sym = a.GetSymbol()
        hs = "H" if h == 1 else "H₂" if h == 2 else ""
        cls = "mr-o" if sym == "O" else "mr-n"
        if sc < BOND: cls += " mr-tiny"
        fs = 9 if sc < BOND else 12
        nbx = [P[n.GetIdx()][0] for n in a.GetNeighbors()]
        left = nbx and sum(nbx) / len(nbx) > P[i][0] + 1  # bonds come from the right: write HO / H2N
        x, y = P[i][0], P[i][1] + fs * .36
        if not hs:
            o.append(f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="middle">{sym}</text>')
        elif left:
            o.append(f'<text class="{cls}" x="{f(x + fs * .4)}" y="{f(y)}" text-anchor="end">{hs}{sym}</text>')
        else:
            o.append(f'<text class="{cls}" x="{f(x - fs * .4)}" y="{f(y)}">{sym}{hs}</text>')
    return "".join(o), sc / BOND

out = []
A = out.append
A('{{/* Molecule ruler: is it small enough to get in? GENERATED by tools/gen_molecule_ruler.py - edit there. */}}')
A('{{ $map := dict ' + " ".join(f'"{k}" "{v}"' for k, v in FOCUS.items()) + ' }}')
A('{{ $k := index $map (.focus | default "") | default "nia" }}')
A('<div class="ex__head">')
A('  <p class="ex__title">Is it small enough to get in?</p>')
A('  <p class="ex__lede">The dead outer layer of skin lets small molecules through and keeps big ones out. Tap an ingredient to see where it sits on a ruler of molecular weight.</p>')
A('</div>')
A('<svg viewBox="0 0 600 496" role="img" aria-labelledby="molecule-ruler-t molecule-ruler-d" class="mr-svg mr-run" data-mr-svg data-m="{{ $k }}">')
A('  <title id="molecule-ruler-t">A ruler of molecular weight with the 500 dalton line, and common skincare molecules placed on it</title>')
A('  <desc id="molecule-ruler-d">Top left: the chosen ingredient drawn as a hand-sketched chemical structure, all at the same scale, with its weight in daltons. Top right: a small piece of skin with a brick wall of dead cells; dots of the ingredient either slip down through the fatty mortar into the living skin, stop in the outer layer, or sit on the surface. Middle: a zoomed-in ruler from 50 to 1,000 daltons with a red dashed line at 500 daltons. From small to large: glycolic acid 76, niacinamide 122, salicylic acid 138, vitamin C 176, azelaic acid 188, retinol 287 and tretinoin 300, all left of the line; ceramide NP about 580 and palmitoyl pentapeptide-4 802, right of the line. Bottom: the full ruler from 50 to 3,000,000 daltons, green left of 500 (small enough to get in) and pink beyond it (too big to get far), with hyaluronic acid as a long band from 50,000 to 2,000,000 and collagen at about 300,000.</desc>')
A('  <defs><clipPath id="molecule-ruler-clip"><rect x="345" y="6" width="245" height="164" rx="6"/></clipPath>'
  '<marker id="molecule-ruler-head" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" class="mr-ah"/></marker></defs>')

# ---------- panel frames ----------
A('  <g class="ink-soft" aria-hidden="true">')
A('    <path class="mr-frame" d="M9 7 C90 5 250 8 334 6 C336 60 333 120 335 169 C250 171 90 168 8 170 C6 120 9 60 9 7Z"/>')
A('  </g>')

# ---------- molecule drawings (one shown at a time) ----------
A('  <g class="mr-mols" aria-hidden="true">')
for key, name, short, wt, mw, fam, cid, smi, route, txt in MOLS:
    A(f'   <g class="mr-mol" data-d="{key}">')
    A(f'    <text class="lab mr-name" x="20" y="30">{name}</text>')
    A(f'    <text class="hand mr-wt mr-c-{fam}" x="20" y="60">{wt.replace(" to ", " – ")}</text>')
    if smi:
        g, k = skeletal(smi, 172, 108)
        A(f'    <g class="ink-soft">{g}</g>')
        if key == "pep":
            A('    <text class="hand mr-sm" x="22" y="162">fatty tail + 5 amino acids, shrunk to fit</text>')
        elif key == "cer":
            A('    <text class="hand mr-sm" x="22" y="162">two long fatty tails, shrunk to fit</text>')
        else:
            assert k == 1
            A('    <text class="hand mr-sm" x="22" y="162">small ones are all sketched at one scale</text>')
        if k < 1: print(key, "shrunk to", round(k, 2))
    elif key == "ha":
        # repeating sugar pairs running off the panel (same scale as the others)
        ch, br = [], []
        x, k = -6, 0
        while x < 340:
            cx, cy = x + 19, 104 + (6 if k % 2 else -6)
            pts = [(cx + 17 * math.cos(i * math.pi / 3), cy + 17 * math.sin(i * math.pi / 3)) for i in range(6)]
            ch.append(f'<path class="mr-ring{" mr-ring2" if k % 2 else ""}" d="M' + "L".join(f"{f(jit(px, .6))} {f(jit(py, .6))}" for px, py in pts) + 'Z"/>')
            nx, ny = cx + 58 - 17, 104 + (-6 if k % 2 else 6)
            ox, oy = (cx + 17 + nx) / 2, (cy + ny) / 2 - 6
            br.append(f"M{f(cx + 17)} {f(cy)}L{f(ox - 4)} {f(oy + 3)}M{f(ox + 4)} {f(oy + 3)}L{f(nx)} {f(ny)}")
            ch.append(f'<text class="mr-o" x="{f(ox)}" y="{f(oy + 4)}" text-anchor="middle">O</text>')
            x += 58; k += 1
        A('    <g clip-path="url(#molecule-ruler-pclip)" class="ink-soft"><path class="mr-bond" d="' + "".join(br) + '"/>' + "".join(ch) + '</g>')
        A('    <text class="hand mr-sm" x="22" y="140">a sugar pair repeated 130 to 5,000 times</text>')
        A('    <text class="hand mr-sm" x="22" y="162">at this scale: up to hundreds of metres</text>')
    elif key == "col":
        st = []
        for i, cls in enumerate(["mr-rope1", "mr-rope2", "mr-rope3"]):
            pts = [(x, 98 + 9 * math.sin(x / 15 + i * 2.09)) for x in range(0, 341, 8)]
            st.append(f'<path class="mr-rope {cls}" d="M{f(pts[0][0])} {f(pts[0][1])}' + "".join(f"L{f(px)} {f(py)}" for px, py in pts[1:]) + '"/>')
        A('    <g clip-path="url(#molecule-ruler-pclip)" class="ink-soft">' + "".join(st) + '</g>')
        A('    <text class="hand mr-sm" x="22" y="140">three protein chains twisted into a rope</text>')
        A('    <text class="hand mr-sm" x="22" y="162">at this scale: more than ten metres long</text>')
    A('   </g>')
A('  </g>')
A('  <clipPath id="molecule-ruler-pclip"><rect x="10" y="66" width="324" height="70"/></clipPath>')

# ---------- door test: a tiny piece of skin ----------
LANES = [398, 468, 538]
A('  <g class="mr-door" clip-path="url(#molecule-ruler-clip)" aria-hidden="true">')
A('    <rect class="mr-air" x="345" y="6" width="245" height="66"/>')
A('    <rect class="mr-living" x="345" y="127" width="245" height="45"/>')
A('   <g class="ink">')
A('    <rect class="mr-lipid" x="345" y="70" width="245" height="58"/>')
for r_i, y in enumerate([72, 87, 102, 117]):
    gaps = [L if r_i % 2 == 0 else L + 22 for L in LANES]
    x = 336 + R.uniform(0, 8) - (r_i % 2) * 18
    edges = sorted(gaps)
    cur = x
    for gx in edges + [612]:
        right = gx - 4
        while cur < right - 6:
            w = min(R.uniform(34, 48), right - cur)
            if right - (cur + w) < 14: w = right - cur
            A(f'    <rect class="mr-brick" x="{f(cur)}" y="{y}" width="{f(w)}" height="9" rx="3.5"/>')
            cur += w + 3.5
        cur = gx + 4
for x in range(352, 590, 26):
    A(f'    <ellipse class="mr-cell" cx="{x + R.uniform(-2, 2)}" cy="{f(144 + R.uniform(-1, 1))}" rx="11" ry="8"/>')
    A(f'    <ellipse class="mr-cell" cx="{x + 13 + R.uniform(-2, 2)}" cy="{f(163 + R.uniform(-1, 1))}" rx="11" ry="8"/>')
A('    <path class="mr-surface" d="M345 70H590"/>')
A('   </g>')
A('   <g class="mr-toks">')
for i, L in enumerate(LANES):
    A(f'    <circle class="mr-tok" cx="{L}" cy="40" r="4"/>')
A('   </g>')
A('    <text class="hand halo mr-dl" x="586" y="26" text-anchor="end">can it get in?</text>')
A('    <text class="hand halo mr-dl2" x="352" y="64">surface</text>')
A('    <text class="hand halo mr-dl2" x="586" y="166" text-anchor="end">living skin</text>')
A('  </g>')
A('  <path class="mr-dframe" d="M345 6H590V170H345Z" fill="none"/>')

# ---------- zoom ruler 50-1,000 Da ----------
A('  <g class="mr-zoom" aria-hidden="true">')
x500 = zx(500)
A(f'    <rect class="mr-zone-ok" x="{ZX0}" y="{ZY - 6}" width="{f(x500 - ZX0)}" height="12" rx="3"/>')
A(f'    <rect class="mr-zone-big" x="{f(x500)}" y="{ZY - 6}" width="{f(ZX1 - x500)}" height="12" rx="3"/>')
A(f'    <path class="mr-axis" d="M{ZX0} {ZY}H{ZX1}"/>')
t = []
for dec in (10, 100, 1000):
    for k in range(1, 10):
        v = dec * k
        if ZLO <= v <= ZHI:
            big = v in (50, 100, 200, 500, 1000)
            t.append(f"M{f(zx(v))} {ZY - (7 if big else 4)}v{14 if big else 8}")
A(f'    <path class="mr-tick" d="{"".join(t)}"/>')
for v in (100, 200):
    A(f'    <text class="mr-tl" x="{f(zx(v))}" y="{ZY + 26}" text-anchor="middle">{v}</text>')
A(f'    <text class="mr-tl" x="{ZX1}" y="{ZY - 14}" text-anchor="end">1,000</text>')
A(f'    <text class="mr-tl" x="{ZX0}" y="{ZY + 26}" text-anchor="start">50 Da</text>')
small = [m for m in MOLS if m[4] and m[4] < 1000]
above = {"gly", "sal", "aze", "tre"}
for key, name, short, wt, mw, fam, *_ in small:
    x = zx(mw); up = key in above
    r = 1.15 * mw ** (1 / 3)
    dy = -20 if up else 20
    A(f'    <g class="mr-pt" data-d="{key}">')
    A(f'     <path class="mr-stalk" d="M{f(x)} {ZY}V{ZY + dy}"/>')
    A(f'     <circle class="mr-dot mr-f-{fam}" cx="{f(x)}" cy="{ZY + dy}" r="{f(r)}"/>')
    ly = ZY + dy + (-r - 4 if up else r + 10)
    lx = x + (3 if up else -2)
    anchor = "start" if up else "end"
    disp = name if key != "pep" else "Pentapeptide-4"
    A(f'     <text class="mr-ml lab-wide" x="{f(lx)}" y="{f(ly)}" text-anchor="{anchor}" transform="rotate(-40 {f(lx)} {f(ly)})">{disp}</text>')
    A(f'     <text class="mr-ml lab-narrow" x="{f(lx)}" y="{f(ly)}" text-anchor="{anchor}" transform="rotate(-40 {f(lx)} {f(ly)})">{short}</text>')
    A('    </g>')
A(f'    <path class="mr-500" d="M{f(x500)} {ZY - 72}V{ZY + 18}"/>')
A(f'    <text class="hand halo mr-500t" x="{f(x500 + 6)}" y="{ZY - 58}">500 Da</text>')
A(f'    <text class="hand halo mr-500s" x="{f(x500 + 6)}" y="{ZY - 40}">rule of thumb</text>')
A(f'    <g class="mr-off"><path class="hand-line" d="M{f(x500 + 12)} {ZY - 31}H{ZX1 - 2}" marker-end="url(#molecule-ruler-head)"/><text class="hand halo" x="{f(x500 + 8)}" y="{ZY - 39}">far off this scale</text></g>')
A('  </g>')

# ---------- main ruler 50 - 3,000,000 Da ----------
A('  <g class="mr-main" aria-hidden="true">')
m500 = mx(500)
A(f'    <rect class="mr-zone-ok" x="{MX0}" y="{MY - 10}" width="{f(m500 - MX0)}" height="20" rx="4"/>')
A(f'    <rect class="mr-zone-big" x="{f(m500)}" y="{MY - 10}" width="{f(MX1 - m500)}" height="20" rx="4"/>')
A(f'    <text class="hand mr-zt" x="{f((MX0 + m500) / 2)}" y="{MY + 6}" text-anchor="middle">gets in</text>')
A(f'    <text class="hand mr-zt" x="{f(m500 + 14)}" y="{MY + 6}">too big to get far</text>')
A(f'    <path class="mr-axis" d="M{MX0} {MY + 10}H{MX1}"/>')
t = []
for e in range(1, 7):
    for k in range(1, 10):
        v = k * 10 ** e
        if MLO <= v <= MHI:
            big = k == 1
            t.append(f"M{f(mx(v))} {MY + 10}v{8 if big else 4}")
A(f'    <path class="mr-tick" d="{"".join(t)}"/>')
for v, nl in ((100, "100"), (1000, "1k"), (10_000, "10k"), (100_000, "100k"), (1_000_000, "1M")):
    A(f'    <text class="mr-tl lab-wide" x="{f(mx(v))}" y="{MY + 34}" text-anchor="middle">{v:,}</text>')
    A(f'    <text class="mr-tl lab-narrow" x="{f(mx(v))}" y="{MY + 38}" text-anchor="middle">{nl}</text>')
A(f'    <text class="mr-tl mr-tlu lab-wide" x="{MX1}" y="{MY + 50}" text-anchor="end">daltons (log scale)</text>')
# HA range band and collagen rope above the axis
h0, h1 = mx(50_000), mx(2_000_000)
A(f'    <g class="mr-pt" data-d="ha"><path class="mr-haband" d="M{f(h0)} {MY - 26} C{f(h0 + 40)} {MY - 30} {f(h1 - 40)} {MY - 23} {f(h1)} {MY - 27}"/>'
  f'<text class="hand halo mr-bl" x="{f(h0 - 8)}" y="{MY - 20}" text-anchor="end">hyaluronic acid</text></g>')
cx = mx(300_000)
A(f'    <g class="mr-pt" data-d="col"><path class="mr-colmk" d="M{f(cx - 9)} {MY - 52} C{f(cx - 3)} {MY - 58} {f(cx + 3)} {MY - 46} {f(cx + 9)} {MY - 52}M{f(cx - 9)} {MY - 48} C{f(cx - 3)} {MY - 42} {f(cx + 3)} {MY - 54} {f(cx + 9)} {MY - 48}"/>'
  f'<path class="mr-stalk" d="M{f(cx)} {MY - 44}V{MY - 10}"/><text class="hand halo mr-bl" x="{f(cx + 14)}" y="{MY - 50}">collagen</text></g>')
for key, name, short, wt, mw, fam, *_ in small:
    A(f'    <circle class="mr-mdot mr-f-{fam}" cx="{f(mx(mw))}" cy="{MY - 18}" r="3"/>')
A(f'    <path class="mr-500" d="M{f(m500)} {MY - 26}V{MY + 16}"/>')
A(f'    <path class="mr-brace" d="M{MX0} {MY - 30} C{MX0} {MY - 36} {f(mx(1000))} {MY - 34} {f(mx(1000))} {MY - 30}"/>')
A(f'    <text class="hand halo mr-bl" x="{MX0}" y="{MY - 40}">zoomed in above</text>')
# pointer (moved by CSS per molecule)
A('    <g class="mr-ptr"><path d="M-7 -12H7L0 0Z"/></g>')
A('  </g>')
A('</svg>')

# ---------- controls / readout / caption ----------
A('<div class="ex__controls" role="group" aria-label="Choose a molecule">')
for key, name, short, wt, *_ in MOLS:
    lab = {"pep": "Peptide (Pal-KTTKS)", "cer": "Ceramide NP", "vc": "Vitamin C"}.get(key, name)
    A(f'  <button type="button" class="ex__btn" data-mr-k="{key}" aria-pressed="{{{{ eq $k "{key}" }}}}">{lab}</button>')
A('</div>')
A('<p class="ex__readout" aria-live="polite">' + "".join(f'<span data-mr-t="{m[0]}"{{{{ if ne $k "{m[0]}" }}}} hidden{{{{ end }}}}>{m[9]}</span>' for m in MOLS) + '</p>')
A('<figcaption>The 500 dalton (Da) line is a rule of thumb, not a wall: getting in also depends on how well a molecule mixes with both oil and water, its electric charge, the formula and the state of your skin. Weights are from PubChem and rounded; hyaluronic acid and collagen are huge chains whose size varies, so their figures are approximate.')
# New reference keys (proposed in the handoff): rerun with --with-new-refs once they are in data/references.yaml
import sys
NEW_REFS = "--with-new-refs" in sys.argv
ALL_REFS = ['bos2000', 'bissett2005', 'arif2015', 'tang2018', 'pinnell2001', 'liu2006', 'kafi2007', 'vansmeden2016', 'imhof2021', 'pavicic2011', 'shoulders2009']
NEW_KEYS = ['pinnell2001', 'shoulders2009']
refs = ALL_REFS if NEW_REFS else [k for k in ALL_REFS if k not in NEW_KEYS]
if not NEW_REFS:
    A('{{/* When ' + ", ".join(NEW_KEYS) + ' are added to data/references.yaml, rerun this generator with --with-new-refs (or add them to the slice below). */}}')
A('{{ partial "ex-sources.html" (slice ' + " ".join(f'"{k}"' for k in refs) + ') }}</figcaption>')

doc = "\n".join(out) + "\n"
root = pathlib.Path(__file__).resolve().parent.parent
(root / 'layouts/partials/explainers/molecule-ruler.html').write_text(doc)

# ---------- per-molecule CSS (pointer positions, visible drawing, door route, token colour/size) ----------
css = []
for key, name, short, wt, mw, fam, cid, smi, route, txt in MOLS:
    if key == "ha": px = (mx(50_000) + mx(2_000_000)) / 2; py = MY - 30
    elif key == "col": px = mx(300_000); py = MY - 58
    else: px = mx(mw); py = MY - 24
    rr = {"ha": 11, "col": 13}[key] if key in ("ha", "col") else max(3.6, round(.7 * mw ** (1 / 3), 1))
    col = "var(--hl-limited)" if fam == "limited" else f"var(--f-{fam})"
    css.append(f'.ex--molecule-ruler [data-m="{key}"] .mr-ptr{{transform:translate({f(px)}px,{f(py)}px)}}')
    css.append(f'.ex--molecule-ruler [data-m="{key}"] .mr-mol[data-d="{key}"]{{display:inline}}')
    css.append(f'.ex--molecule-ruler [data-m="{key}"]{{--mc:{col}}}.ex--molecule-ruler [data-m="{key}"] .mr-tok{{r:{rr}px}}')
    css.append(f'.ex--molecule-ruler .mr-run[data-m="{key}"] .mr-tok{{animation-name:mr-{route}}}.ex--molecule-ruler [data-m="{key}"] .mr-tok{{transform:var(--end-{route})}}')
on = ",".join(f'[data-m="{m[0]}"] .mr-pt[data-d="{m[0]}"]' for m in MOLS)
css.append(f'.ex--molecule-ruler :is({on}) .mr-dot{{stroke-width:3;transform:scale(1.35)}}')
css.append(f'.ex--molecule-ruler :is({on}) .mr-ml{{font-weight:700;fill:var(--ink);opacity:1}}')
css.append(f'.ex--molecule-ruler :is({on}) .mr-haband,.ex--molecule-ruler :is({on}) .mr-colmk{{stroke-width:9}}')
css.append(f'.ex--molecule-ruler :is({on}) .mr-bl{{fill:var(--ink)}}')
cp = root / 'assets/css/ex/molecule-ruler.css'
s = cp.read_text() if cp.exists() else ""
block = "/* GENERATED by tools/gen_molecule_ruler.py */\n" + "\n".join(css) + "\n/* END GENERATED */\n"
if "/* GENERATED" in s: s = re.sub(r"/\* GENERATED.*?/\* END GENERATED \*/\n", lambda m: block, s, flags=re.S)
else: s += block
cp.write_text(s)
svg = doc[doc.index('<svg'):doc.index('</svg>') + 6]
print(len(svg), "bytes of SVG,", len(doc), "bytes total")
