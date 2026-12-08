#!/usr/bin/env python3
"""Build data/mix_pairs.json for the "Can I mix these?" traffic light (/can-i-mix/).

Every verdict is traced to one of four existing sources. Nothing here is new advice:
  mix      content/mix/*.md front matter (verdict, short_answer, how_to)
  matrix   static/js/interaction-matrix.js  IX entries (read, never modified)
  stack    static/js/stack-checker.js rules, evaluated on each pair (read, never modified);
           only rules that fire for the pair and not for either item alone count
  profile  combines_well / combines_poorly lines in content/ingredients/*.md (FM table below;
           each quoted line must still exist word for word, or the build stops)

Mapping to a light:
  green  = fine together      mix together | matrix synergy/neutral | stack tip/synergy | profile line saying they go together
  amber  = OK if you split    mix separate | matrix caution/conflict (every matrix "conflict" text advises
                              different times or nights) | stack irritation/overlap | profile line saying "same step",
                              "alternate nights", "AM/PM", or a combines_poorly line with no stronger wording
  red    = avoid / ask a pro  mix avoid/check | stack warning/redundancy | profile line saying "never combine"
If the sources covering a pair give different lights, the pair is "unclear" and the tool says
"Not enough evidence to say" and shows what each source says. Pairs no source covers are left out
(the tool shows the same "not enough evidence" panel for them).

Usage:  python3 tools/build_mix_pairs.py        (needs node on PATH)
"""
import glob
import json
import os
import re
import subprocess
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# slug: (display name, kind, stack-checker name or None, interaction-matrix id or None)
ITEMS = {
    "retinol": ("Retinol", "topical", "retinol", "retinol"),
    "tretinoin": ("Tretinoin", "topical", "tretinoin", None),
    "adapalene": ("Adapalene", "topical", "adapalene", None),
    "vitamin-c": ("Vitamin C serum", "topical", "vitamin c", "vitc_top"),
    "niacinamide": ("Niacinamide", "topical", "niacinamide", "niacin_top"),
    "glycolic-acid": ("Glycolic acid (AHA)", "topical", "glycolic acid", "aha"),
    "salicylic-acid": ("Salicylic acid (BHA)", "topical", "salicylic acid", "bha"),
    "azelaic-acid": ("Azelaic acid", "topical", "azelaic acid", "azelaic"),
    "benzoyl-peroxide": ("Benzoyl peroxide", "topical", "benzoyl peroxide", "benzoyl"),
    "ceramides": ("Ceramides", "topical", "ceramides", "ceramides"),
    "hyaluronic-acid": ("Hyaluronic acid", "topical", "hyaluronic acid", "hyaluronic"),
    "sunscreen": ("Sunscreen", "topical", "sunscreen", "spf"),
    "peptides": ("Peptides", "topical", "peptides", None),
    "centella-asiatica": ("Centella (cica)", "topical", "centella asiatica", None),
    "alpha-arbutin": ("Alpha arbutin", "topical", "alpha arbutin", None),
    "tranexamic-acid": ("Tranexamic acid", "topical", "tranexamic acid", None),
    "vitamin-e": ("Vitamin E", "topical", "vitamin e", None),
    "vitamin-c-oral": ("Vitamin C tablets", "supplement", "oral vitamin c", "vitc_oral"),
    "collagen-peptides": ("Collagen", "supplement", "collagen peptides", "collagen"),
    "omega-3": ("Omega-3", "supplement", "omega-3", "omega3"),
    "zinc": ("Zinc tablets", "supplement", "zinc", "zinc_oral"),
    "magnesium": ("Magnesium", "supplement", "magnesium", "magnesium"),
    "vitamin-d": ("Vitamin D", "supplement", "vitamin d", "vitd"),
    "nicotinamide": ("Nicotinamide tablets", "supplement", "nicotinamide", "nicotinamide"),
    "vitamin-a": ("Vitamin A tablets", "supplement", "vitamin a", None),
    "astaxanthin": ("Astaxanthin", "supplement", "astaxanthin", "astaxanthin"),
    "probiotics": ("Probiotics", "supplement", "probiotics", "probiotics"),
    "selenium": ("Selenium", "supplement", "selenium", "selenium"),
    "iron": ("Iron tablets", "supplement", "iron", None),
    "isotretinoin": ("Isotretinoin (Roaccutane)", "medicine", "isotretinoin", None),
    "doxycycline": ("Doxycycline", "medicine", "doxycycline", None),
    "blood-thinners": ("Blood thinners", "medicine", "blood thinners", None),
}

RETINOIDS = ["retinol", "tretinoin", "adapalene"]
TOPICALS = [s for s, v in ITEMS.items() if v[1] == "topical"]

# Stack-checker rules that fire for a pair only because of a broad group, where the rule's own
# message names a different item. Skipped, not reinterpreted.
STACK_SKIP = {
    # "Vitamin C + benzoyl peroxide" fires for vitamin E (same 'antioxidant' group in stack-checker.js)
    ("vitamin-e", "benzoyl-peroxide"),
    # "Oral + topical vitamin C" fires for vitamin E + vitamin C tablets
    ("vitamin-e", "vitamin-c-oral"),
}

# Entries whose own wording contradicts their tag: shown as "not enough evidence", never re-tagged.
SELF_CONTRADICTORY = {
}

# Profile lines: (file, list, exact line, [partner slugs], light).  "*" partners = every other topical.
G, A, R = "green", "amber", "red"
FM = [
    ("adapalene", "well", "Benzoyl peroxide (can be layered — adapalene is not degraded by BP, unlike tretinoin)", ["benzoyl-peroxide"], G),
    ("adapalene", "well", "Niacinamide (reduces irritation, supports barrier)", ["niacinamide"], G),
    ("adapalene", "well", "Ceramide moisturisers (barrier support during retinoid adjustment)", ["ceramides"], G),
    ("adapalene", "well", "Sunscreen (essential)", ["sunscreen"], G),
    ("adapalene", "poorly", "Other retinoids (never combine two retinoids)", ["retinol", "tretinoin"], R),
    ("adapalene", "poorly", "AHA/BHA in the same step during the adjustment period", ["glycolic-acid", "salicylic-acid"], A),
    ("alpha-arbutin", "well", "Niacinamide (complementary brightening mechanisms)", ["niacinamide"], G),
    ("alpha-arbutin", "well", "Vitamin C (different pathways — can be layered in the same routine)", ["vitamin-c"], G),
    ("alpha-arbutin", "well", "Azelaic acid (addresses pigmentation through different mechanism)", ["azelaic-acid"], G),
    ("alpha-arbutin", "well", "Sunscreen (essential for any pigmentation protocol)", ["sunscreen"], G),
    ("azelaic-acid", "well", "Niacinamide", ["niacinamide"], G),
    ("azelaic-acid", "well", "Retinoids (fine together; if your skin is sensitive, azelaic acid in the morning and the retinoid at night)", RETINOIDS, G),
    ("azelaic-acid", "well", "Sunscreen (essential for pigmentation concerns)", ["sunscreen"], G),
    ("benzoyl-peroxide", "well", "Niacinamide (for oil control and barrier support)", ["niacinamide"], G),
    ("benzoyl-peroxide", "well", "Adapalene (prescription combination — FDA-approved fixed-dose product exists)", ["adapalene"], G),
    ("benzoyl-peroxide", "poorly", "Retinol or tretinoin at the same time (benzoyl peroxide can break them down; split AM/PM. Adapalene is stable with it)", ["retinol", "tretinoin"], A),
    ("benzoyl-peroxide", "poorly", "Vitamin C at the same time (BP may oxidise L-ascorbic acid)", ["vitamin-c"], A),
    ("benzoyl-peroxide", "poorly", "AHA/BHA exfoliants in the same step (irritation stacking)", ["glycolic-acid", "salicylic-acid"], A),
    ("centella-asiatica", "well", "Ceramides (complementary barrier repair)", ["ceramides"], G),
    ("centella-asiatica", "well", "Niacinamide (both calming, different mechanisms)", ["niacinamide"], G),
    ("centella-asiatica", "well", "Hyaluronic acid (hydration + calming)", ["hyaluronic-acid"], G),
    ("centella-asiatica", "well", "Retinoids (centella helps manage retinoid irritation)", RETINOIDS, G),
    ("ceramides", "well", "Retinoids (essential for tolerating retinisation)", RETINOIDS, G),
    ("ceramides", "well", "AHA/BHA exfoliants (offsets barrier disruption)", ["glycolic-acid", "salicylic-acid"], G),
    ("ceramides", "well", "Niacinamide (also supports ceramide synthesis)", ["niacinamide"], G),
    ("ceramides", "well", "Hyaluronic acid (ceramides seal in the hydration HA provides)", ["hyaluronic-acid"], G),
    ("ceramides", "well", "Everything — ceramides are universally compatible", ["*"], G),
    ("glycolic-acid", "well", "Hyaluronic acid (apply after glycolic acid to replenish hydration)", ["hyaluronic-acid"], G),
    ("glycolic-acid", "well", "Niacinamide (calming, can be used in the same routine)", ["niacinamide"], G),
    ("glycolic-acid", "well", "Ceramide moisturisers (barrier support after exfoliation)", ["ceramides"], G),
    ("glycolic-acid", "well", "Sunscreen (essential)", ["sunscreen"], G),
    ("glycolic-acid", "poorly", "Retinoids in the same PM step (use on alternate nights)", RETINOIDS, A),
    ("glycolic-acid", "poorly", "Other exfoliating acids in the same step (BHA, lactic acid)", ["salicylic-acid"], A),
    ("glycolic-acid", "poorly", "Benzoyl peroxide in the same step", ["benzoyl-peroxide"], A),
    ("glycolic-acid", "poorly", "Vitamin C at very low pH in the same step (pH conflict and irritation stacking)", ["vitamin-c"], A),
    ("hyaluronic-acid", "well", "Ceramide moisturiser (HA hydrates, ceramides seal it in — the ideal pairing)", ["ceramides"], G),
    ("hyaluronic-acid", "well", "Niacinamide (commonly formulated together)", ["niacinamide"], G),
    ("hyaluronic-acid", "well", "Retinoids (HA counteracts retinoid-induced dryness)", RETINOIDS, G),
    ("hyaluronic-acid", "well", "Vitamin C (HA provides hydration base for L-ascorbic acid serums)", ["vitamin-c"], G),
    ("hyaluronic-acid", "well", "Everything — HA is universally compatible", ["*"], G),
    ("niacinamide", "well", "Hyaluronic acid", ["hyaluronic-acid"], G),
    ("niacinamide", "well", "Ceramides", ["ceramides"], G),
    ("niacinamide", "well", "Retinol (used in the same routine)", ["retinol"], G),
    ("niacinamide", "well", "Sunscreen", ["sunscreen"], G),
    # Listed under combines_poorly, but the line itself says it is generally fine: counted as green.
    ("niacinamide", "poorly", "Vitamin C at very low pH (older concern, generally fine in modern formulations)", ["vitamin-c"], G),
    ("peptides", "well", "Hyaluronic acid (hydration + peptide signalling)", ["hyaluronic-acid"], G),
    ("peptides", "well", "Niacinamide (barrier support + peptide signalling)", ["niacinamide"], G),
    ("peptides", "well", "Retinoids (different collagen pathways; fine in the same routine, or peptides in the morning and the retinoid at night if your skin is sensitive)", RETINOIDS, G),
    ("peptides", "well", "Ceramide moisturisers (seal peptides in)", ["ceramides"], G),
    ("peptides", "poorly", "Strong AHAs/BHAs in the same step (low pH may denature peptide bonds)", ["glycolic-acid", "salicylic-acid"], A),
    ("peptides", "poorly", "Benzoyl peroxide (may degrade some peptide structures)", ["benzoyl-peroxide"], A),
    ("retinol", "well", "Niacinamide (well tolerated together)", ["niacinamide"], G),
    ("retinol", "well", "Hyaluronic acid and ceramides (to support barrier during retinisation)", ["hyaluronic-acid", "ceramides"], G),
    ("retinol", "well", "Sunscreen (essential)", ["sunscreen"], G),
    ("retinol", "poorly", "AHA/BHA exfoliants in the same PM step (use on alternate nights)", ["glycolic-acid", "salicylic-acid"], A),
    ("retinol", "poorly", "Benzoyl peroxide (may degrade retinol on contact)", ["benzoyl-peroxide"], A),
    ("retinol", "poorly", "Vitamin C at low pH in the same step (use AM/PM split instead)", ["vitamin-c"], A),
    ("salicylic-acid", "well", "Niacinamide (oil control plus barrier support)", ["niacinamide"], G),
    ("salicylic-acid", "well", "Benzoyl peroxide (at different times of day, as the pair is drying: for example a BP wash in the morning, salicylic acid at night)", ["benzoyl-peroxide"], A),
    ("salicylic-acid", "well", "Ceramide moisturiser (to offset potential dryness)", ["ceramides"], G),
    ("salicylic-acid", "well", "Sunscreen (essential)", ["sunscreen"], G),
    ("salicylic-acid", "poorly", "AHA exfoliants in the same step (over-exfoliation risk)", ["glycolic-acid"], A),
    ("salicylic-acid", "poorly", "Retinoids in the same PM step (alternate nights instead)", RETINOIDS, A),
    ("sunscreen", "well", "Vitamin C underneath (synergistic photoprotection — vitamin C neutralises free radicals that UV generates)", ["vitamin-c"], G),
    ("sunscreen", "well", "Niacinamide underneath (calming, oil control)", ["niacinamide"], G),
    ("sunscreen", "well", "Every active ingredient (sunscreen protects their work)", ["*"], G),
    ("tranexamic-acid", "well", "Niacinamide (complementary pigmentation pathways)", ["niacinamide"], G),
    ("tranexamic-acid", "well", "Vitamin C (different mechanism — antioxidant vs plasmin inhibition)", ["vitamin-c"], G),
    ("tranexamic-acid", "well", "Azelaic acid (tyrosinase inhibition + anti-inflammatory)", ["azelaic-acid"], G),
    ("tranexamic-acid", "well", "Sunscreen (absolutely essential)", ["sunscreen"], G),
    ("tranexamic-acid", "well", "Alpha arbutin (tyrosinase inhibition via different mechanism)", ["alpha-arbutin"], G),
    ("tretinoin", "well", "Niacinamide (reduces irritation and supports barrier)", ["niacinamide"], G),
    ("tretinoin", "well", "Hyaluronic acid and ceramides (hydration and barrier support during retinisation)", ["hyaluronic-acid", "ceramides"], G),
    ("tretinoin", "well", "Sunscreen (non-negotiable)", ["sunscreen"], G),
    ("tretinoin", "well", "Azelaic acid (fine together for pigmentation and acne; if your skin is sensitive, azelaic acid in the morning and tretinoin at night)", ["azelaic-acid"], G),
    ("tretinoin", "poorly", "AHA/BHA exfoliants in the same PM routine (use on non-tretinoin nights)", ["glycolic-acid", "salicylic-acid"], A),
    ("tretinoin", "poorly", "Benzoyl peroxide at the same time (may degrade tretinoin — use AM/PM split)", ["benzoyl-peroxide"], A),
    ("tretinoin", "poorly", "Vitamin C at low pH in the same step (potential irritation stacking — use vitamin C in AM)", ["vitamin-c"], A),
    ("tretinoin", "poorly", "Other prescription retinoids (never combine)", ["adapalene"], R),
    ("vitamin-c", "well", "Sunscreen (vitamin C boosts photoprotection)", ["sunscreen"], G),
    ("vitamin-c", "well", "Vitamin E and ferulic acid (stabilisation and synergy)", ["vitamin-e"], G),
    ("vitamin-c", "well", "Niacinamide (fine in most modern formulations)", ["niacinamide"], G),
    ("vitamin-c", "poorly", "Other low-pH actives at the same time (AHA, BHA) — can increase irritation", ["glycolic-acid", "salicylic-acid"], A),
    ("vitamin-c", "poorly", "Benzoyl peroxide (may oxidise vitamin C on contact)", ["benzoyl-peroxide"], A),
    ("vitamin-e", "well", "Vitamin C (the two antioxidants support each other; this pairing is the best studied)", ["vitamin-c"], G),
    ("vitamin-e", "well", "Sunscreen (additional antioxidant layer under UV protection)", ["sunscreen"], G),
]

MIX_LIGHT = {"together": G, "separate": A, "avoid": R, "check": R}
MATRIX_LIGHT = {"synergy": G, "neutral": G, "caution": A, "conflict": A}
STACK_LIGHT = {"tip": G, "synergy": G, "irritation": A, "overlap": A, "warning": R, "redundancy": R}


def front_matter(path):
    txt = open(path, encoding="utf-8").read()
    return yaml.safe_load(txt.split("---", 2)[1])


def key(a, b):
    return "|".join(sorted([a, b]))


def plain(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = re.sub(r"\[(AM|PM|AM or PM|AM and/or PM)\]\s*", lambda m: m.group(1) + ": ", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s.replace("**", "").strip()


def main():
    pairs = {}

    def add(a, b, src):
        if a == b or a not in ITEMS or b not in ITEMS:
            return
        pairs.setdefault(key(a, b), []).append(src)

    # 1. /mix/ pages
    for f in sorted(glob.glob(os.path.join(ROOT, "content/mix/*.md"))):
        if f.endswith("_index.md"):
            continue
        fm = front_matter(f)
        slug = os.path.basename(f)[:-3]
        add(fm["a"], fm["b"], {
            "src": "mix", "ref": "content/mix/%s.md" % slug, "url": "/mix/%s/" % slug,
            "light": MIX_LIGHT[fm["verdict"]], "label": fm["verdict_label"],
            "text": plain(fm["short_answer"]), "how": [plain(h) for h in fm.get("how_to") or []],
        })

    # 2 and 3. interaction-matrix.js and stack-checker.js, read by node
    names = {s: v[2] for s, v in ITEMS.items()}
    out = subprocess.run(["node", os.path.join(ROOT, "tools/mix_pairs_extract.js"), ROOT, json.dumps(names)],
                         capture_output=True, text=True, check=True).stdout
    js = json.loads(out)
    missing = [s for s, ok in js["known"].items() if not ok]
    if missing:
        sys.exit("stack-checker.js does not know: %s" % missing)
    mid = {v[3]: s for s, v in ITEMS.items() if v[3]}
    for k, ix in js["IX"].items():
        a, b = k.split("|")
        if a in mid and b in mid:
            add(mid[a], mid[b], {"src": "matrix", "ref": "static/js/interaction-matrix.js IX[\"%s\"]" % k,
                                 "url": "/interaction-matrix/?add=%s,%s" % (mid[a], mid[b]),
                                 "light": MATRIX_LIGHT[ix["type"]], "label": ix["title"], "text": ix["desc"]})
    for k, hits in js["stack"].items():
        a, b = k.split("|")
        if (a, b) in STACK_SKIP or (b, a) in STACK_SKIP:
            continue
        for h in hits:
            add(a, b, {"src": "stack", "ref": "static/js/stack-checker.js rules[%d]" % h["rule"],
                       "url": "/stack-checker/?add=%s,%s" % (names[a], names[b]),
                       "light": STACK_LIGHT[h["type"]], "label": h["type"], "text": h["msg"]})

    # 4. combines_well / combines_poorly
    for owner, lst, line, partners, light in FM:
        fm = front_matter(os.path.join(ROOT, "content/ingredients/%s.md" % owner))
        field = "combines_well" if lst == "well" else "combines_poorly"
        if line not in (fm.get(field) or []):
            sys.exit("Line not found in %s %s: %r" % (owner, field, line))
        targets = [t for t in TOPICALS if t != owner] if partners == ["*"] else partners
        for t in targets:
            add(owner, t, {"src": "profile", "ref": "content/ingredients/%s.md %s" % (owner, field),
                           "url": "/ingredients/%s/" % owner, "light": light,
                           "label": ITEMS[owner][0] + (" combines well with" if lst == "well" else " combines poorly with"),
                           "text": line, "generic": partners == ["*"]})

    # Decide each pair
    result = {}
    for k, srcs in sorted(pairs.items()):
        # A blanket "universally compatible" line only counts when nothing more specific covers the pair.
        specific = [s for s in srcs if not s.get("generic")]
        use = specific or srcs
        lights = sorted({s["light"] for s in use})
        verdict = lights[0] if len(lights) == 1 else "unclear"
        result[k] = {"v": verdict, "s": srcs}
        if k in SELF_CONTRADICTORY:
            result[k] = {"v": "unclear", "s": srcs, "note": SELF_CONTRADICTORY[k]}

    meta = yaml.safe_load(open(os.path.join(ROOT, "data/meta.yaml"), encoding="utf-8"))
    items = {}
    for s, (name, kind, _, _) in ITEMS.items():
        page = None
        for sec in ("ingredients", "supplements"):
            if os.path.exists(os.path.join(ROOT, "content/%s/%s.md" % (sec, s))):
                page = sec
        fm = front_matter(os.path.join(ROOT, "content/%s/%s.md" % (page, s))) if page else {}
        m = meta.get(s) or {}
        items[s] = {
            "n": name, "k": kind, "url": "/%s/%s/" % (page, s) if page else None,
            "fam": m.get("family") or ("supplement" if kind == "supplement" else None),
            "preg": m.get("preg"), "pregText": (m.get("facts") or {}).get("pregnancy"),
            "sum": plain(fm.get("summary") or fm.get("description") or ""),
            "ev": fm.get("evidence_strength"),
        }
    data = {"_about": "Generated by tools/build_mix_pairs.py from content/mix, interaction-matrix.js, "
                      "stack-checker.js and ingredient combines_well/combines_poorly. Do not edit by hand.",
            "items": items, "pairs": result}
    with open(os.path.join(ROOT, "data/mix_pairs.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1, sort_keys=True)
        fh.write("\n")
    counts = {}
    for p in result.values():
        counts[p["v"]] = counts.get(p["v"], 0) + 1
    print("pairs:", len(result), counts)
    for k, p in result.items():
        if p["v"] == "unclear":
            print("UNCLEAR", k, [(s["src"], s["light"]) for s in p["s"] if not s.get("generic")])


if __name__ == "__main__":
    main()
