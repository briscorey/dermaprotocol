# Fact-check audit, December 2026: pages, lessons, explainers and tools

Scope: `content/teach/` (5 lessons, hub, curriculum map), `content/pages/` (22 pages) and their page layouts, explainer text (`layouts/partials/explainers/*.html`, matching `tools/gen_*.py` strings, `data/explainer_catalog.yaml`), image captions (`data/micrographs.yaml`, `data/source_photos.yaml`), and user-facing strings in `static/js/*.js` (except `best-for.js`, which belongs to the best-for audit).

Method: each claim was checked against its cited key in `data/references.yaml` / `data/refs_extra/` (PubMed metadata and abstracts), or, if uncited, against an authoritative source: the NGSS performance-expectation pages, the national curriculum in England (science programmes of study), the WHO UV index guidance, the Irish HPRA summary of EU Regulation 2023/1545, and PubMed abstracts. No existing reference entry was edited. No new references were added: the extra sources used (listed at the end) only justify tool strings, which do not show reference lists.

## Totals

| | Count |
|---|---|
| Claims checked | about 520 (lessons about 95, pages and page layouts about 70, explainers and captions about 140, tool strings about 215) |
| Fixed (factually wrong or outdated) | 46 |
| Clarified or softened (overstated, unsupported or misleading) | 152 |
| Needs owner decision | 10 |

Build checks: `hugo --quiet -d /tmp/out-apt` builds cleanly; `tools/seo_check.py /tmp/out-apt` reports 0 errors; Playwright loaded `/sunscreen-helper/`, `/stack-checker/` (with prefilled items), `/interaction-matrix/`, `/timeline-tracker/`, `/meal-guide/` (rosacea plan opened), `/nutrition-scorer/`, `/protocol-generator/`, `/ingredient-decoder/`, `/how-skin-works/` and `/teach/` with no console errors.

---

## content/teach/

**Curriculum codes (verified on nextgenscience.org and gov.uk):**
- MS-LS1-1 ("Conduct an investigation to provide evidence that living things are made of cells…"), MS-LS1-3 ("…the body is a system of interacting subsystems composed of groups of cells") and MS-PS4-2 ("…waves are reflected, absorbed, or transmitted through various materials") are correct and fit the lessons that use them.
- NGSS Science and Engineering Practices 4, 7 and 8 are correctly named.
- England KS3: "cells and organisation" is an exact heading and includes "observe, interpret and record cell structure using a light microscope". The other three labels did not match the programme of study's headings.

### curriculum-map.md
- "Physics: light" → "Physics: waves (light waves)". The KS3 heading is Waves › Light waves.
- "Chemistry: acids and alkalis, the pH scale and indicators" → "Chemistry: chemical reactions (acids and alkalis, the pH scale and indicators)". The pH bullet sits under Chemical reactions.
- "Biology: inheritance and variation" → "Biology: genetics and evolution (variation)". There is no KS3 heading called "inheritance and variation". Variation ("continuous or discontinuous") sits under Genetics and evolution › Inheritance, chromosomes, DNA and genes.

### skin-layers-and-cells.md
- Checked: layers and tissues, keratinocytes, cornification (eckhart2013), stratum corneum about 10–20 µm, bricks and mortar lipids (vansmeden2016, rajkumar2023), the 500 Da rule (bos2000), and microscope safety (stain, eye protection, glass, mirrors and sunlight). All are correct.
- Clarified: "about four weeks" (weinstein1965) now adds "though estimates vary and some are nearer eight". The weinstein1965 abstract is not on PubMed, and grove1983 and hoath2003 give different totals.

### uv-light-and-sunscreen.md
- Checked: UV bands UVC 100–280, UVB 280–315 and UVA 315–400 nm are correct. SPF 30 lets through about 3.3% if applied at 2 mg/cm²; real use is lower (petersen2014: 0.39–1.0 mg/cm²). The stretch answer of 50 mg for 25 cm² is correct. Glass blocks most UVB but lets UVA through, and windscreens block more UVA (almutawa2013). Hughes 2013, Green 2011 and Neale 2019 are cited correctly. The safety notes are sound.
- Clarified: the KS3 note now says "waves: light waves" and adds that ultraviolet is not named until the 14–16 electromagnetic spectrum (the KS4 bullet lists uses and hazards of UV).

### ph-of-skincare-products.md
- Checked: pH is logarithmic (pH 4 vs 10 = 10⁶). Skin is "on average below 5" (lambers2006). Most soaps are pH 9–10 and most shampoos 6–7 (tarun2014). Vitamin C needs pH below 3.5 (telang2013, pinnell2001). Lemon juice is about pH 2 and bicarbonate solution about pH 8–9. Red cabbage colours are right. Universal indicator contains ethanol and is flammable.
- Clarified: the KS3 note now names Chemical reactions.

### melanin-tanning-and-the-uv-index.md
- Checked: the UV index began in Canada in 1992 and was adopted by WMO and WHO in 1994. Values of 1.5 to 11.5 and up to 20 in Hawaii match fioletov2010 exactly. UVI = erythemal W/m² × 40, so 0.2 W/m² gives UVI 8. Melanocyte numbers are similar across skin colours (brenner2008). The categories and "protection from 3" match WHO.
- Fixed: Fitzpatrick type VI was described as "rarely burns". The original scale says never burns. It now reads "deeply pigmented; on the original scale, never burns, although very dark skin can still be damaged by UV". This keeps the lesson's own point that all skin can be damaged.
- Clarified: "tyrosinase turns tyrosine into melanin" → "starts a chain of reactions that turns…". Tyrosinase catalyses the first steps only.
- Fixed: the KS3 label "inheritance and variation" → "genetics and evolution: inheritance, chromosomes, DNA and genes, which includes continuous and discontinuous variation".

### evidence-or-marketing.md, _index.md
- Checked: the pyramid levels and the wavy-line revision (murad2016). Card D is the Hughes trial (903 adults, 4.5 years, "no detectable increase in skin ageing"). "Four of the five activities work with household equipment" is true: the microscope practical is the exception. No changes.

Teacher-notes PDFs for the four changed lessons were rebuilt with `tools/build_teach_pdfs.py --only` (student sheets unchanged, so reverted).

---

## content/pages/ and page layouts

### sunscreen-helper (md, layout, JS)
- Checked against petersen2014: tested at 2 mg/cm², real use 0.39–1.0 mg/cm², and "apply before sun exposure and reapply once within 1 h". The hero, the reapply card and the "a fifth to a half" calculation all match. Face 600 cm² gives 1.2 ml; the whole body of about 1.7 m² gives about 34 ml ("about 35 ml") and is consistent.
- Fixed, FAQ "What UV index do I need sunscreen at?": it implied that shade is only for UV 8 and above. WHO: at 3–7 "Seek shade during midday hours! Slip on a shirt, slop on sunscreen and slap on hat!", and at 8+ "Avoid being outside during midday hours!". The answer now follows WHO.
- Fixed, JS band advice: Moderate and Very high now include midday shade and avoiding midday sun, as WHO advises. Extreme adds sunglasses. `reviewed` was bumped to 2026-12-08.

### ingredient-decoder (layout)
- Updated: "the 26 fragrance allergens the EU requires" is outdated. Regulation (EU) 2023/1545 expands the list to more than 80 for products placed on the market from 31 July 2026, and existing products have until 31 July 2028 (HPRA). The text now says this and that the checker does not yet include every new name. See owner decision 3.
- Checked: the label-order rule (over 1% listed in descending order, the rest in any order), rabbit-ear comedogenicity, the Malassezia caveat, and the pregnancy flags. All are correct.

### pregnancy-safe-skincare (md, layout)
- Checked: the bozzo2011 summary matches the abstract exactly ("with the exception of hydroquinone… and tretinoin, for which the evidence is controversial…minimal systemic levels"). The retinoid, hydroquinone, azelaic acid, benzoyl peroxide and low-strength salicylic acid advice is consistent with murase2014. No changes.

### methodology, about, contact, corrections, terms, privacy, ask, evidence-scorecard, how-skin-works, cost-per-active, my-routine, skin-diary, routine-builder, protocol-generator, interaction-matrix, meal-guide, nutrition-scorer, stack-checker, timeline-tracker
- Checked: grade definitions, process, sources, independence statements and FAQs. A 30 ml bottle at 0.3 ml a day lasts about 100 days, and about seven weeks used twice a day. Niacinamide trials used 4–5%. Photos should be weekly, with 8–12 weeks to judge a treatment. No factual errors in the markdown. The tool fixes are below.

---

## Explainers (layouts/partials/explainers/*.html, tools/gen_*.py)

Checked and correct:
- Molecular weights: glycolic 76, niacinamide 122, salicylic 138, ascorbic 176, azelaic 188, retinol 287, tretinoin 300, ceramide NP about 584, Pal-KTTKS 802. HA 50 kDa–2 MDa is 100–4,000 × 500 Da, or 130–5,000 disaccharides. Collagen is about 300 kDa and 300 nm long.
- Vitamin C enters pig skin only below pH 3.5 (pinnell2001). Low-MW HA reduced wrinkle depth (pavicic2011). 5% niacinamide for 12 weeks (bissett2005).
- Skin pH 4.7 (lambers2006). Soap 9–10 (tarun2014). SPF 30 lets through 1 in 30, about 3.3%.
- 56% less collagen I in photodamaged forearm than buttock skin, and +80% with tretinoin (griffiths1993 abstract). Hughes: 24% less ageing. One systematic review of topical vitamin C found 7 trials with 139 people (correia2023).
- Stratum corneum transit about 20 days, more than 10 days longer after 50 (grove1983).
- 77 emollient trials (vanzuuren2017). Zinc reduced tetracycline absorption by about 30% with no significant effect on doxycycline (penttila1975). Vitamin D with fat (dawsonhughes2015). Astaxanthin 1.7–3.7× (merckeodeberg2003). Vitamin C absorption saturates above 200 mg (levine1996). ONTRAC −23% (chen2015). Upper limits: zinc 40 mg, vitamin D 4,000 IU.

Changes:
- **photoageing**: "In a trial, tretinoin…" → "In a small vehicle-controlled study…". griffiths1993 had 15 vs 14 patients and PubMed tags it Comparative Study, not RCT (flag from the reference audit). Mirrored in `tools/gen_photoageing.py`.
- **cell-journey** (hoath2003 flag): hoath2003 is a modelling paper. Its 14-day stratum corneum and 45-day nucleated-layer figures give a total of about 8 weeks. The caption now says "A later modelling estimate puts the whole trip nearer 8 weeks, so treat 4 weeks as a ballpark". The young-adult note adds "(estimates vary, up to about 8)", and the lede says "roughly a month or more ago". The 2–3 weeks in the dead layer is supported by the primary grove1983 (about 20 days). Mirrored in `tools/gen_cell_journey.py`.
- **results-timeline**: already gives a range ("about 4 to 8 weeks… studies differ"). No change.

Captions:
- `data/micrographs.yaml`: "Years of UVA show up deep in the dermis" → "Years of sun, UVA especially…". Solar elastosis is not caused by UVA alone.
- All other micrograph and source-photo captions checked and correct: melanocytes in the basal layer; stratum corneum thinner than paper; salicin to salicylic acid; glycolic acid from sugarcane; beta-arbutin in bearberry; squalane by hydrogenation; *H. pluvialis*; EPA and DHA from algae.
- `data/explainer_catalog.yaml`: titles only; "A skin cell's 4-week journey" is kept, since the diagram now qualifies it.

---

## Tool strings (static/js)

### stack-checker.js
- Fixed: "Hydroquinone + vitamin C: May reduce hydroquinone efficacy" (overlap). There is no evidence for this, and vitamin C is a common stabiliser in hydroquinone creams. It is now a tip: no known problem.
- Fixed: "topical delivers 20-40x higher local skin concentrations". No source supports this number (pinnell2001 does not give it). It now says only that a serum raises skin levels far more than tablets.
- Clarified: the benzoyl peroxide with antibiotics advice now gives the guideline alternatives (a retinoid or benzoyl peroxide with oral antibiotics). Zinc+calcium and zinc+magnesium "compete" now explains that only very high zinc doses matter. Collagen "needs vitamin C for crosslinking, may be less effective" now says diet usually covers it and there is no evidence a supplement helps. The omega-3+ceramides "effective combination" and "triple-layer photoprotection" are softened to match the evidence.

### interaction-matrix.js
- Fixed: "vitamin C (oral) + zinc: high-dose vitamin C may reduce zinc absorption". Human studies found no effect at 0.5–2 g (Solomons 1979, PMID 506973; Sandström 1987, PMID 3583599). It is now neutral, "No conflict".
- Fixed: "Topical reaches 20-40x higher skin levels" (unsourced). Removed, as above.
- Fixed: zinc+selenium text described a zinc–copper issue as a selenium interaction. It now says there is no zinc–selenium interaction, then gives the copper caution and the 40 mg upper limit.
- Clarified: about 30 pair texts reworded from "Excellent", "Ideal", "definitive barrier repair strategy", "Take together" and similar to what the evidence shows. 11 untested "synergy" pairs are now "neutral", for example omega-3 with retinol, collagen or ceramides; zinc with benzoyl peroxide; and nicotinamide with zinc. ONTRAC is now described correctly as 23% fewer non-melanoma skin cancers in high-risk people. Benzoyl peroxide breaks down tretinoin (adapalene is stable).

### timeline-tracker.js
- Clarified: about 29 phase texts. Examples: vitamin C "Photoprotection from day one" → "not a sunscreen"; "Measurable collagen density increase" → small-trial wording. The zinc phase said "Meta-analyses show significant… reduction" although the tracker grades zinc Limited; it now says "fell modestly… less than with antibiotics". Collagen "Take with vitamin C for optimal hydroxylation" (unsupported) is removed. Sunscreen "Visible reversal" → Hughes result. Retinol "Collagen remodelling" → kafi2007 result.

### meal-guide.js
- Fixed: walnuts were "highest plant omega-3"; flax and chia are higher, so they are now "the richest common nut". Brown rice is medium GI, not low. Spinach was tagged as a zinc source (about 0.3 mg per serving). Red pepper was "the single most vitamin C-dense common food" and is now "one of the richest". Olive oil "oleic acid is the primary monounsaturated fat in human sebum" was wrong (that is sapienic acid). Chia 2 tbsp: 2,400 mg → about 4 g ALA. Caffeine "diuretic" is now limited to very large amounts. Avocado was tagged as an omega-3 source. "Vitamin D3 if wearing daily SPF" contradicted the site's own vitamin D text and is now "if you get little sun or have tested low" (3 places). Nicotinamide was listed for rosacea, where there is no evidence, and has been removed.
- Fixed: green tea "Consistent evidence for photoprotection". A 12-week RCT of green tea catechins found no significant protection against UV erythema (Farrar 2015, PMID 26178731).
- Clarified: about 45 mechanism claims (lab-only effects of curcumin, EGCG, resveratrol, ellagic acid, sulforaphane and oleocanthal; "gut inflammation drives PIH"; "alkalising"; water and TEWL) now say "in lab studies" or were trimmed to the nutrients present. Alcohol "#1 trigger" → "a common trigger".

### nutrition-scorer.js
- Fixed: the vitamin D daily target was 800 IU. The adult RDA the other targets follow is 600 IU (800 IU applies over 70). Chia omega-3 is 2,400 → 4,000 mg.
- Clarified: the omega-3, selenium, silicon and polyphenol explanations. Silicon and polyphenols have no official target, and the selenium text now warns about too many Brazil nuts.

### protocol-generator.js
- Fixed: nutrition evidence labels were overstated: protein "Strong", vitamin C foods for pigmentation "Strong", hydration "Moderate" and others. Seven are now "Limited". Protein "1.2–1.6 g/kg" → "about 0.8 g/kg; more hasn't been shown to help skin". ALA conversion is reworded (EPA small, DHA very little).

### sunscreen-helper.js
- See the page section above.

Not changed after checking: my-routine.js, routine-builder.js, skin-diary.js, cost-per-active.js and label-checker.js. Their strings are general and consistent with the site.

---

## Needs owner decision

1. **Omega-3 in the nutrition scorer** counts plant ALA (walnuts, chia, flax, avocado, olive oil) as "EPA+DHA" against a 1,000 mg target. EFSA's adequate intake for EPA+DHA is 250 mg a day. Options: score ALA separately, or apply a conversion factor and lower the target. This needs a scoring change rather than a text fix.
2. **Nutrition targets** use adult-male US RDAs: vitamin A 900 µg, vitamin C 90 mg, zinc 11 mg, protein 56 g. Silicon (25 mg) and the polyphenol "score" have no official basis. Decide whether to show a sex choice or use UK/EU values.
3. **Fragrance allergens**: `data/inci.yaml` and label-checker cover about the original 26 EU allergens. Expanding to the more than 80 in Regulation 2023/1545 is a data task. The page text now discloses the gap.
4. **Generators have drifted**: running `tools/gen_cell_journey.py` or `tools/gen_photoageing.py` now writes shorter source lists than the committed partials. For example, it drops weinstein1965, grove1983, griffiths1993 and fisher1997. The text edits were mirrored in both, but do not rerun the generators until their source slices are updated.
5. **Combined PDF** `static/teach/pdf/skin-science-lessons-all-teacher-notes.pdf` was not rebuilt. Run `python3 tools/build_teach_pdfs.py` in full before release.
6. **Corrections log**: not edited here, to avoid merge clashes with parallel audits. Suggested entries for `data/corrections.yaml`:
   ```yaml
   - date: '2026-12-08'
     page: /interaction-matrix/
     what: 'Removed an incorrect warning that vitamin C reduces zinc absorption (human studies found no effect) and an unsourced "20-40x" skin-level figure; untested pairs relabelled neutral.'
   - date: '2026-12-08'
     page: /meal-guide/
     what: 'Corrected food facts (walnut, brown rice GI, spinach zinc, red pepper, sebum fatty acid, chia omega-3), removed a green tea photoprotection claim contradicted by a trial, and stopped linking vitamin D supplements to sunscreen use.'
   - date: '2026-12-08'
     page: /sunscreen-helper/
     what: 'UV index advice now follows WHO: seek shade around midday from UV 3, avoid midday sun from UV 8.'
   - date: '2026-12-08'
     page: /teach/curriculum-map/
     what: 'England KS3 links renamed to the programme of study headings (waves: light waves; chemical reactions; genetics and evolution).'
   ```
7. **weinstein1965** has no abstract on PubMed, so the "about four weeks" figure could not be checked against the paper itself. It is kept with a range. Consider checking the full text.
8. **hoath2003** is a modelling paper. It is now described as such. A standard primary source for whole-epidermis transit could replace it. Halprin 1972 (PMID 4551262) exists, but it has no abstract and was not added.
9. **Reference metadata (for the metadata auditors, not edited):** griffiths1993 is typed RCT in references.yaml but PubMed lists it as Comparative Study. bozzo2011 has no DOI; PMC3114665 could be used.
10. **Meal guide portions**: the kale "2 cups raw" values match about 1 cup (67 g) in USDA data. Fish omega-3 figures vary by species, and the salmon text now gives a range. A fuller USDA recheck of every portion is suggested if the guide stays.

## Extra sources used (not added to references.yaml)
- NGSS MS-LS1-1, MS-LS1-3, MS-PS4-2 pages (nextgenscience.org).
- National curriculum in England: science programmes of study (gov.uk), KS3 subject content.
- WHO Q&A "Radiation: the ultraviolet (UV) index".
- HPRA, "Labelling of cosmetic fragrance allergens" (Regulation (EU) 2023/1545).
- Farrar MD et al. 2015, Am J Clin Nutr, doi:10.3945/ajcn.115.107995 (PMID 26178731).
- Solomons NW et al. 1979, Am J Clin Nutr, doi:10.1093/ajcn/32.12.2495 (PMID 506973).
- Sandström B, Cederblad A 1987, Int J Vitam Nutr Res (PMID 3583599).

## Decisions made 2026-12-09

1. **Omega-3 in the nutrition scorer: fixed.** Plant ALA no longer counts as EPA+DHA. The scorer now has two bars: "Omega-3 EPA+DHA (oily fish)", target 250 mg a day (EFSA adequate intake), and "Omega-3 ALA (plants)", target 1,100 mg (EFSA 0.5% of energy on 2,000 kcal). Walnuts, chia, flax, avocado and olive oil now feed ALA only. The gap advice for EPA+DHA now says plant ALA is not a substitute and mentions algae oil and the atrial fibrillation risk above 1 g a day. The page says "12 nutrients". Also removed a stale "collagen: moderate evidence" tip and a 15–30 mg zinc suggestion that could exceed the EU upper level.
2. **Nutrition targets (US adult-male RDAs, silicon, polyphenol score):** product decision (sex choice or UK/EU values); left for the owner.
3. **Fragrance allergens (Regulation 2023/1545):** not done. The annex list could not be retrieved from EUR-Lex in this environment, and adding 50+ names without the primary text would risk errors. The page already discloses the gap. Data task for the owner.
4. **Generator drift:** maintenance; not rerun. `tools/gen_pore_anatomy.py` was edited in step with its partial.
5. **Combined teacher-notes PDF:** done. `python3 tools/build_teach_pdfs.py --hugo /tmp/hugo` rebuilt all lesson PDFs, including both combined files.
6. **Corrections-log suggestions:** already added on 2026-12-08.
7. **weinstein1965, hoath2003:** need full-text reading; left for the owner.
8. **Reference labels:** `griffiths1993` relabelled Comparative Study (PubMed has no RCT tag and the abstract does not mention randomisation). `bozzo2011`: no change needed; its PMID link works.
9. **Meal-guide portions:** a full USDA recheck is a data task; left for the owner.
10. **Label checker grades:** `data/inci.yaml` grades are synced with the pages (salicylic acid moderate → limited; tranexamic acid limited → moderate, which the 8 December TXA regrade had missed).
