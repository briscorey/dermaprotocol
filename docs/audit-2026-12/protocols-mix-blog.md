# Audit: protocols, "Can I mix…?" pages and blog (December 2026)

Branch `audit-protocols-mix-blog`. Scope: `content/protocols/` (10 routines + index), `content/mix/` (38 pages + index), `content/blog/` (13 posts + index), front matter and body.

Method: every factual, numeric, interaction and safety claim was read against its cited reference. Cited references were checked in PubMed (abstract, or PMC full text where available); product-label facts against official sources (UK SmPC on the eMC for doxycycline, NHS isotretinoin page, EU Regulation 2024/996 via secondary summaries, FDA biotin safety communication). Searches for newer evidence (2023–2026) covered collagen, nicotinamide, tretinoin/benzoyl peroxide combinations and visible-light protection for melasma.

## Totals

| | Count |
|---|---|
| Pages reviewed | 61 content pages (+3 section indexes) |
| Claims checked | ~490 (mix ~190, protocols ~150, blog ~150) |
| Existing references checked against PubMed / official source | 34 |
| Claims corrected (factual error, wrong number, misattributed source) | 14 |
| Claims softened, removed or relabelled as unsupported | 41 |
| Claims clarified (basis, population or caveat added) | 27 |
| Safety corrections / additions | 16 |
| Mix verdict changes | 0 (5 evidence notes relabelled to their true basis) |
| New references added (verified) | 6 |
| Needs owner decision | 9 |

`reviewed:` set to 2026-12-08 on every page whose substance changed (34 pages). Build clean; `tools/seo_check.py` 0 errors; title/description length counts unchanged from main.

## Most important corrections

1. **Pregnancy wording gaps (safety).** Several pages recommended a retinoid with no pregnancy caution, or called a routine "suitable in pregnancy" while listing retinal as an option. Added "not in pregnancy or while trying to conceive" to: sensitive-skin (safety box and retinal step), general-maintenance (retinoid upgrade), pigmentation (retinol upgrade), how-to-build-skincare-routine (anti-ageing step), retinol-vs-tretinoin-guide (had no pregnancy statement at all), retinol-beginners-guide (added "trying to conceive"; breastfeeding now "check with your doctor" rather than an unsourced "contraindicated"), acne protocol safety box ("or while trying to conceive"). Tranexamic acid mix pages now say topical TXA hasn't been studied in pregnancy; ask first.
2. **Zinc and tetracycline absorption overstated.** best-supplements-for-acne said zinc "blocks" / "sharply reduces" antibiotic absorption, citing Penttilä 1975. That study (7 volunteers) found tetracycline absorption fell ~30% and doxycycline was *not* significantly affected. Corrected, and spacing aligned with the UK doxycycline SmPC ("2 to 3 hours" after doxycycline) on the zinc-and-doxycycline mix page, the acne blog, the men's guide and the supplements guide.
3. **Collagen evidence updated (2025).** Myung & Park 2025 (Am J Med, 23 RCTs) found benefit only in industry-funded and low-quality trials; none in independent or high-quality trials. "Moderate evidence" statements and "synergy with retinol" claims on anti-ageing, retinol-beginners, retinol-vs-tretinoin, men's guide, supplements guide, acne-supplements post and the collagen+vitamin C mix page were rewritten to say this.
4. **Benzoyl peroxide and retinoids: basis made honest, product facts updated.** "BPO degrades retinol on contact" (what-not-to-mix, retinol-beginners) was unsupported: Martin 1998 is a manufacturer's in-vitro study of *tretinoin* 0.025% gel + 10% BPO lotion under light; retinol was never tested. Pages now say so. tretinoin-and-benzoyl-peroxide and what-not-to-mix now mention the microencapsulated tretinoin 0.1%/BPO 3% cream with two phase 3 RCTs (Del Rosso 2023), which is designed to be applied together.
5. **Unsupported "supplement layer" claims removed.** how-to-build, men's guide and supplements guide said omega-3 "supports barrier lipids", "reduces systemic inflammation", has "moderate evidence" and an "inside-out synergy more effective than either alone". None of this is supported; the site's own omega-3 grade is Limited. Rewritten as optional, limited evidence, with a blood-thinner check. Men's guide no longer advises "three to four supplements" daily for everyone. how-to-build now starts acne with benzoyl peroxide/adapalene (guideline-backed and consistent with the Acne Protocol) rather than azelaic acid.

## Per page

### Protocols

**acne.md** — Checked: BPO/adapalene guideline status (Reynolds 2024), combination superiority (Mavranezouli 2022), adapalene stability with BPO (Martin 1998), supplement grades (Shields 2023), tetracycline spacing, isotretinoin cautions, see-a-doctor signposting (present, good). Change: pregnancy line now includes "trying to conceive".

**anti-ageing.md** — Before → after:
- "UV responsible for up to 80% of visible facial ageing" (unsourced) → attributed to Flament 2013 (298 white French women, L'Oréal study) as "about 80% of visible facial ageing signs"; new ref `flament2013`.
- "collagen production ~1% per year after age 20" (unsourced; the classic figure is about collagen *content*) → "gradual decline", no number.
- Protein "aim for 1.2–1.6 g/kg" (athlete range, no skin evidence; unsuitable in kidney disease) → "eat enough protein (adults need roughly 0.75–0.8 g/kg); no evidence more helps skin".
- Glycation "moderate-quality evidence" → "mostly lab and observational evidence".
- Hydration, alcohol, omega-3 food claims softened to what is known.
- "Supplement effects are building", "combined protocol shows real results", "neglecting supplements" as a mistake → removed/reworded.
- Collagen: added 2025 meta-analysis caveat (ref `myung2025collagen`).
- Nicotinamide: added 2025 VA cohort (Breglio 2025, 14% lower skin-cancer risk, observational) and the 2026 critique (Tan & Williams: "jury still out").

**barrier-repair.md** — Survey figures verified against Poelhekken 2026 full text (168 respondents = 146 dermatologists + 22 residents; 88.1% any problem; irritant eczema 69.6%; retinoids OR 4.3 for irritant eczema). Clarified "168 dermatologists" → "dermatologists and trainees"; "retinoids and exfoliating acids often to blame" → "retinoids most strongly linked". Squalane is not an occlusive → occlusive step now petrolatum, with squalane as lighter.

**eczema.md** — Cochrane 2017 figures verified (77 trials; flares RR 0.33; 180 vs 30 days; moisturiser + active better). AAD 2023 verified: strong for moisturisers/TCS/TCI/PDE-4/JAK; conditional for bathing/wet wraps; conditional *against* antimicrobials, antiseptics, antihistamines → "Not recommended" reworded to "advised against (conditional, adult guideline)". "Nearly 1 in 10 people" (no source cited) removed. "Moisturiser within 3 minutes" → "within a few minutes" (no evidence for 3). Urea/glycerol sentence corrected to what the review found for each.

**general-maintenance.md** — "80/20 rule: 80% of skin outcomes" (invented figure) removed. "Most people underapply by 50%" → people apply roughly a fifth to a half of the test amount (Petersen & Wulf 2014: 0.39–1.0 vs 2 mg/cm²). Vitamin C "works synergistically… most valuable addition" softened. Sleep claim now describes the one small study it rests on (Oyetakin-White 2015, n=60). Hydration, stress/cortisol and smoking claims softened. Added pregnancy line to retinoid upgrade and a `see_a_doctor` field (changing moles; rash that doesn't settle).

**perioral-dermatitis.md** — Hall 2010 verified: evidence "most strongly supports zero therapy, topical pimecrolimus, oral tetracycline and topical erythromycin"; metronidazole weaker. "Reviews of every published treatment found the strongest evidence for zero therapy" → accurate summary. Survey sentence clarified as above; "increasingly seen" (not measured) reworded.

**pigmentation.md** — Added tinted iron-oxide sunscreen for melasma/PIH (visible light), citing existing `lyons2021` review. Added pregnancy note to the retinol upgrade. Pregnancy box (avoid retinoids, hydroquinone, oral TXA) is conservative and kept.

**rosacea.md** — Outdated "subtype 1/2" labels explained (current guidance uses features/phenotypes). Azelaic acid "best-tolerated" → best-studied self-started active; 10% OTC vs 15% usually prescription; can sting. "Zinc is anti-inflammatory" in sunscreen step removed. Centella "genuine calming evidence" → limited. Metronidazole "requires a dermatologist" → GP or dermatologist. "Mindfulness has measurable effects on flares" (unsupported) softened. Probiotics/gastroenterologist line removed.

**seborrheic-dermatitis.md** — All figures verified (Okokon 2015: 51 trials, 9,052 people, RR 0.69, side effects RR 0.56 vs steroids; Polaskey 2024: 4.38% overall, 5.64% adults). No change.

**sensitive-skin.md** — Patch test "48 hours behind the ear" → twice daily on the same small area for about a week (reactions can take days). Retinal "better tolerated than retinol" (unsupported) → low-strength retinal or retinol, tolerance varies; pregnancy caution added to the step and safety box. Zinc "anti-inflammatory", centella "calming", "ratio that mimics" claims softened.

### Mix pages

All 38 verdicts were checked against the evidence; none needed changing. Basis labels corrected where the boilerplate note ("No trial… irritation seen with each one alone") was wrong:

| Page | Change |
|---|---|
| adapalene-and-benzoyl-peroxide | Stability source identified as a manufacturer's lab test. Verdict "together" confirmed (Martin 1998; fixed combinations at 0.1%/2.5% and 0.3%/2.5%, Dréno 2022; AAD 2024). |
| tretinoin-and-benzoyl-peroxide | Martin 1998 numbers verified (>50% at ~2 h, 95% at 24 h; tretinoin 0.025% gel + 10% BPO lotion under light). Added microencapsulated tretinoin 0.1%/BPO 3% cream (two phase 3 RCTs, n=858; `delrosso2023ebpo`). Evidence note now "lab stability study; combination cream tested in trials". Verdict "separate" kept for ordinary products. |
| retinol-and-benzoyl-peroxide | Evidence note → "based on a lab study with tretinoin, not retinol; separating them is a precaution". |
| vitamin-c-and-benzoyl-peroxide | Basis relabelled "formulation chemistry; not tested on skin". Removed citation of the acne guideline for "BPO is an oxidising agent" (it doesn't say that). |
| vitamin-c-and-niacinamide | Evidence note → "formulation chemistry and the many products that combine them". Myth correction kept. |
| zinc-and-doxycycline | Penttilä 1975 verified. Spacing aligned with UK SmPC: 2–3 hours after doxycycline, for zinc, iron, calcium, magnesium, antacids. Description, seo_description and short_answer updated consistently. |
| omega-3-and-blood-thinners | Javaid 2024 verified (11 RCTs, 120,643 people; RR 1.09; high-dose EPA +50% relative, +0.6% absolute). Clarified the analysis covered antiplatelets, not anticoagulants such as warfarin/apixaban. |
| isotretinoin-and-vitamin-a | Basis now the medicine information (NHS page lists vitamin A supplements and tetracyclines as not mixing well; ref `nhsisotretinoin`). Added tetracycline caution. |
| collagen-peptides-and-vitamin-c-oral | Collagen "moderate evidence" → 2021 meta-analysis positive, 2025 meta-analysis no benefit in independent/high-quality trials. Vitamin C stomach upset threshold "over 1,000 mg" → "around 2,000 mg a day or more". Evidence note fixed (was about skin irritation). |
| centella-asiatica-and-retinol | "Centella is calming and pairs well" → no known interaction; calming evidence limited. Milosheska 2022 no longer cited for "no interaction" (it doesn't address centella). seo_description updated to match. |
| retinol-and-niacinamide | "Doesn't change retinol's pH or stability" (unsourced) → "no known chemical interaction". "Above 10% causes flushing" → higher strengths more likely to irritate; 4–5% is the studied strength. |
| retinol-and-peptides | Imhof 2021 no longer cited for "don't react with retinol". |
| ceramides-and-glycolic-acid | FAQ "moisturiser has no meaningful effect on the acid" → no evidence it does. |
| niacinamide-and-tranexamic-acid, vitamin-c-and-tranexamic-acid | Added pregnancy caution; oral TXA risk now names blood clots. |

Pages checked with no change needed: azelaic-acid-and-salicylic-acid, benzoyl-peroxide-and-azelaic-acid, benzoyl-peroxide-and-salicylic-acid, glycolic-acid-and-salicylic-acid, niacinamide-and-azelaic-acid, niacinamide-and-hyaluronic-acid, niacinamide-and-salicylic-acid, retinol-and-azelaic-acid, retinol-and-ceramides (Draelos 2023 verified: ceramide cleanser + lotion reduced dryness/erythema with adapalene/BPO), retinol-and-glycolic-acid, retinol-and-hyaluronic-acid, retinol-and-salicylic-acid, retinol-and-sunscreen, retinol-and-vitamin-c, vitamin-c-and-alpha-arbutin, vitamin-c-and-azelaic-acid, vitamin-c-and-glycolic-acid, vitamin-c-and-hyaluronic-acid, vitamin-c-and-salicylic-acid, vitamin-c-and-sunscreen, vitamin-c-and-vitamin-e (Lin 2003/2005 pig-skin basis already stated), vitamin-d-and-magnesium, zinc-and-iron (Whittaker 1998 verified: effect in solution, not with meals).

### Blog

**best-supplements-for-acne** — Verified: Shields 2023 (42 RCTs), Yee 2020, Dréno 2001 (332 people, 31.2% vs 63.4%), Jung 2014 (45 people, 2 g EPA+DHA, 10 weeks), Khayef 2012 (13 people), ONTRAC. Corrected zinc–tetracycline claim (see top). "Already had several" → "at least two". Troponin interference was attributed to Li 2017, which did not test troponin → now cited to the FDA 2019 safety communication (`fda2019biotin`). Collagen caveat added.

**beta-glucan-skincare-hype-check** — Cao 2022 (64 women, 128 sides; subject-rated benefit; laser better) and Fusté 2019 (cells + mice) verified. No change.

**ectoin-skincare-hype-check** — Heinrich 2007 (104 women, 2% ectoin vs vehicle) and Hon 2019 (30 children, 4 weeks) verified. Added that SCORAD improved in Hon 2019 and that comparison was only with historical data on other emollients (which did about as well). Removed unsourced "searches have climbed sharply".

**exosomes-skincare-hype-check** — Haykal 2025 (no FDA-approved exosomes; 30–150 nm) and Nahm 2025 verified. "One of the most-searched terms of 2026" (unsourced) → "most talked-about trends".

**how-to-build-skincare-routine** — Acne first step changed from azelaic acid to BPO/adapalene (guideline, consistent with Acne Protocol); azelaic kept as gentler/pregnancy option. "Sunscreen prevents the majority of…" → reduces, with Hughes 2013. Supplement section rewritten (see top). Pregnancy caution added.

**pdrn-skincare-hype-check** — Lampridou 2025 (9 studies, 219 patients, low/moderate quality) and Ye 2026 (0.1% PDRN vs 0.1% retinol, split-face, 28 days, ~2-fold, company-affiliated authors) verified. No change.

**retinol-beginners-guide** — Retinol evidence "strong, decades" → moderate (consistent with the site's own retinol-vs-tretinoin comparison). Sandwich method "dramatically reduces irritation while maintaining efficacy" → may reduce; untested; may reduce penetration. "Wait 20 minutes" → fully dry. BPO, vitamin C ("pH conflict") and niacinamide ("reduces irritation") claims corrected. Collagen "synergy" removed. Added EU limit: retinol capped at 0.3% in face products (new products from November 2025, all from May 2027; `eu2024996`).

**retinol-vs-tretinoin-guide** — Claimed the comparison page rates retinol "Strong"; it rates it Moderate → corrected. "Step up after 6+ months" → about 3 months (matches the page's own short answer and the comparison page). "Retinol available OTC worldwide" → note EU 0.3% cap. Omega-3 for retinoid dryness removed. Added a pregnancy section (there was none).

**skincare-for-men** — Unsourced market stats ("52% of men", "68% increase") removed. "UV causes ~80% of facial ageing" attributed to Flament 2013. "Bar soap" → traditional soap (syndet bars fine). Vitamin C "boosts UV protection" → may add antioxidant protection, doesn't raise SPF. Supplement section rewritten; zinc now includes doxycycline spacing and the 40 mg upper limit.

**skincare-for-teens-parents-guide** — All Poelhekken 2026 figures verified against full text (89.3%, 81.0%, 23.2%, 12.5%, median start age 15.5). Clarified respondents included trainees. Hughes 2013 claim verified.

**sunscreen-vitamin-d-paradox** — Neale 2019 verified (4 experimental, 3 field trials incl. 2 RCTs at SPF ~16, 69 observational). Vitamin D/eczema/psoriasis sentence was cited to an acne-only meta-analysis → citation now applies to acne only.

**supplements-for-skin-health-evidence-guide** — "$150 billion" (unsourced) removed. Omega-3 "moderate evidence… inside-out approach more effective than either alone" → limited, untested combination. Collagen section updated (Myung 2025; mechanism labelled lab/animal). Zinc "moderate" → limited, with Dréno 2001 head-to-head result; "particularly in people with low zinc" removed (not what Yee 2020 showed). Nicotinamide: added Breglio 2025 and Tan & Williams 2026. Short answer and bottom line reordered so collagen isn't presented as the best-supported.

**what-not-to-mix-skincare** — BPO + retinol, BPO + vitamin C and copper + vitamin C now labelled with their real basis (tretinoin lab study; solution chemistry). Added microencapsulated tretinoin/BPO cream. "1963 chemistry study" → "old chemistry" (could not verify the citation). HA "modern formulations prevent this" (unsupported) → no study shows HA dries skin in real use; follow with moisturiser.

## New references (appended under `# --- added by audit-protocols-mix-blog ---`)

All verified in PubMed or at the official source: `myung2025collagen` (PMID 40324552), `delrosso2023ebpo` (37356627), `breglio2025` (40960808), `tan2026nicotinamide` (41505062), `flament2013` (24101874), `eu2024996` (EU regulation, URL).

## Reference-metadata problems noticed (not edited)

- `middelkamphup2004`: key says 2004, entry has year 2016, a 2016 title and PMID 26431814, but a 2004 JAAD DOI. Key, DOI and PMID appear to describe different papers.
- `poelhekken2026`: fine, but pages called respondents "dermatologists"; 22 of 168 were residents (content fixed, metadata OK).
- `martin1998`: OK; worth noting in metadata that authors are Galderma (adapalene manufacturer) staff.

## Needs owner decision

1. **Collagen grade.** The supplement profile (`content/supplements/collagen-peptides.md`, outside this section) still says `evidence_strength: moderate`, and the anti-ageing protocol still shows a "Moderate" badge, now with a caveat. Given Myung 2025, consider downgrading to Limited site-wide.
2. **Benzene in benzoyl peroxide products (2024–25).** Not mentioned anywhere in this section. Consider a short, sourced note on the BPO ingredient page (storage away from heat; FDA testing and recalls) and a link from the Acne Protocol and teens guide.
3. **"1963 chemistry study"** for niacinamide + vitamin C is still stated on `content/comparisons/niacinamide-vs-vitamin-c.md` (outside this section). I could not find the primary source; it should be cited or reworded.
4. **"Tretinoin FDA-approved for acne since 1971"** (retinol-vs-tretinoin-guide) left in place; plausible but not verified against Drugs@FDA (pre-1982 records).
5. **Breastfeeding stance on topical retinoids.** Pages now say "check with your doctor"; decide a single site-wide wording.
6. **Mix-page evidence_note boilerplate.** About 25 pages still use "No trial has tested this exact pair… irritation seen with each one alone", which fits topical pairs but not, say, retinol + sunscreen. Consider a small set of standard notes (formulation chemistry / mechanism / lab study / clinical trial).
7. **`watch_out` items are HTML-escaped by `layouts/mix/single.html`**, so they can't carry citations; I moved one citation into `why`. A layout change (`safeHTML`/`markdownify`) would allow sourcing cautions.
8. **Brand-voice lines removed** ("This is where DermaProtocol differs from every other skincare site") in men's and how-to guides, because they introduced unsupported supplement claims. Reinstate a toned-down version if wanted.
9. **EU alpha-arbutin limits** in Regulation 2024/996 may affect strength advice on vitamin-c-and-alpha-arbutin and the pigmentation/sensitive-skin pages (sensitive-skin suggests 1–2%). Not verified in detail here.

## Decisions made 2026-12-09

1. **Collagen grade:** already resolved (limited).
2. **Benzene in BPO:** the ingredient page note already existed. Added storage advice and a link to it on the acne protocol and in the teens guide, both citing `fdabenzene2025`.
3. **"1963 chemistry study":** already removed from niacinamide-vs-vitamin-c; no mention left on the site.
4. **"Tretinoin FDA-approved for acne since 1971":** verified against Drugs@FDA (NDA 016921, Retin-A, original approval 20 October 1971). No change.
5. **Breastfeeding stance on topical retinoids:** not decided. The stack checker and protocol generator say "don't use"; the tretinoin page follows LactMed (low risk). Settling one sitewide wording is a clinical judgement best made with the medical reviewer. For the owner.
6. **Mix `evidence_note` boilerplate:** editorial; left for the owner.
7. **`watch_out` escaping:** decided to allow sourcing: `layouts/mix/single.html` now runs `watch_out` items through `markdownify` (no current item contains markdown characters, so output is unchanged).
8. **Brand-voice lines:** business/voice decision; left for the owner.
9. **EU alpha-arbutin limits:** checked; every strength on the site is 1–2% in face products, within the 2% EU limit. No change.
10. **Mix pages changed by other decisions:** `vitamin-c-and-sunscreen`, `retinol-and-sunscreen` (sunscreen now moderate), `retinol-and-ceramides` (ceramide acne-irritation now limited), `zinc-and-iron` (upper-limit convention). `data/mix_pairs.json` rebuilt.
