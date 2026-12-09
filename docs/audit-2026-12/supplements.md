# Supplements audit, December 2026

Scope: all 15 pages in `content/supplements/` (front matter and body), their entries in `data/meta.yaml`, and supplement-related message strings in `static/js/stack-checker.js`.
Auditor: audit-supplements branch, 8 December 2026.

Method: every dose, RDA/AI and upper limit was checked against the NIH Office of Dietary Supplements (ODS) fact sheets (vitamin A, zinc, selenium, niacin, magnesium, biotin), the EFSA summary of tolerable upper intake levels (2024 update) and the NHS pregnancy supplements page. Cited studies were checked against their PubMed abstracts (full text where free in PMC). Newer evidence (2023–2026) was searched in PubMed for each supplement.

Limitations: the ODS omega-3 and vitamin D fact sheets and the FDA biotin safety communication could not be fetched (blocked from this environment). Omega-3 safety statements were therefore checked against the primary meta-analyses instead (Javaid 2024, Gencer 2021); vitamin D figures (RDA 600/800 IU, UL 4,000 IU) were checked against the NHS page and the existing Ross 2011 IOM reference.

Summary counts (itemised below):

| | Count |
|---|---|
| Claims checked | 317 (including 15 stack-checker strings) |
| Fixed (error, unsupported or outdated, corrected or removed) | 55 |
| Clarified (misleading or imprecise wording) | 50 |
| Grade changes | 4 (3 downgrades on collagen, 1 new "against" outcome on nicotinamide) |
| Needs owner decision | 9 |
| New references (verified, appended to `data/references.yaml`) | 14 |

## Dose and upper-limit verification

| Supplement | Page value (before) | Verified value | Source | Status |
|---|---|---|---|---|
| Vitamin A RDA | 900 / 700 mcg RAE (3,000 / 2,333 IU) | 900 / 700 mcg RAE; 1 IU retinol = 0.3 mcg RAE | ODS | Correct |
| Vitamin A UL (preformed) | 3,000 mcg RAE (10,000 IU) | 3,000 mcg adults; 2,800 mcg age 14–18; applies to retinol/esters only | ODS; EFSA 3,000 µg RE | Correct; added 14–18 value and scope |
| Vitamin A in pregnancy | "not beyond a standard prenatal vitamin" | NHS: no cod liver oil or any supplement containing vitamin A (retinol); avoid liver | NHS | Fixed |
| Zinc UL | 40 mg | US 40 mg; EFSA 25 mg | ODS; EFSA | Added EFSA value |
| Zinc–copper | "above 40 mg can deplete copper" | 50 mg+/day over weeks inhibits copper absorption | ODS | Clarified |
| Zinc–antibiotics | "separate by at least 2 hours" | antibiotic ≥2 h before or 4–6 h after zinc | ODS | Fixed |
| Zinc–penicillamine | mentioned | ≥1 h apart | ODS | Added timing |
| Zinc elemental content | gluconate 14%, picolinate ~20% | Calculated from molar mass (Zn gluconate 14.3%, Zn picolinate 21%) | Chemistry | Correct |
| Selenium RDA | 55 mcg | 55 mcg; 60 pregnancy; 70 lactation | ODS | Correct; added pregnancy/lactation |
| Selenium UL | 400 mcg | US 400 mcg; EFSA (2023) 255 mcg | ODS; EFSA | Fixed (EFSA value added; 200 mcg supplement + diet can approach it) |
| Brazil nut | 70–90 mcg; "2 a day is ideal" | 68–91 mcg per nut, varies widely; regular intake can be toxic | ODS | Fixed |
| Nicotinamide dose | 500 mg twice daily | As in ONTRAC (Chen 2015) | NEJM | Correct |
| Nicotinamide UL | not mentioned | US UL 35 mg covers nicotinamide (does not apply under medical supervision); EU SCF 900 mg/day adults | ODS; EFSA | Added (safety) |
| Nicotinamide toxicity | "3,000 mg+ may cause liver toxicity" | 3,000 mg/day: nausea, vomiting, liver toxicity; 500–1,500 mg in dialysis: diarrhoea, thrombocytopenia | ODS | Clarified, added dialysis signal |
| Magnesium RDA | 400–420 / 310–320 mg | Same | ODS | Correct |
| Magnesium supplement dose | 200–400 mg | Supplemental UL 350 mg (US); 250 mg (EFSA, dissociable salts) | ODS; EFSA | **Fixed (exceeded UL)** |
| Magnesium–antibiotics | "2 hours apart" | antibiotic ≥2 h before or 4–6 h after | ODS | Fixed |
| Omega-3 dose | 1–4 g "effective" | Studied doses 2 g (Jung) to 4 g EPA (Rhodes); AF risk higher >1 g/day | Gencer 2021 | Clarified, AF added |
| Vitamin D | 400–1,000 IU; UL 4,000 IU; pregnancy "usually 400 IU" | UK 10 mcg (400 IU); US RDA 600 IU (800 IU >70); UL 100 mcg (4,000 IU); NHS pregnancy 10 mcg | NHS; Ross 2011; EFSA 100 µg | Clarified |
| Vitamin C | RDA 90/75 mg, smokers +35, UL 2,000 mg | Same; EFSA sets no UL | Levine 1996; EFSA | Correct |
| Biotin | AI 30 mcg, lactation 35 mcg, no UL; egg 10 mcg; Li 2017 10 mg/day | Same | ODS; Li 2017 abstract | Correct (units on page are mg and mcg as in source) |
| Astaxanthin | "up to 40 mg in short studies" | EFSA: 8 mg/day from supplements safe for adults; not for under-18s at that level | EFSA 2020 | Fixed |
| Collagen, HA, PLE, glutathione | studied doses | Match cited trials | PubMed | Correct |

## Grade changes

1. **Collagen peptides: skin hydration, moderate → limited.**
2. **Collagen peptides: skin elasticity, moderate → limited.**
3. **Collagen peptides: page `evidence_strength`, moderate → limited.**
   Justification: Myung & Park 2025 (Am J Med, PMID 40324552), a meta-analysis of 23 RCTs (1,474 people), found the pooled benefit for hydration, elasticity and wrinkles disappeared in trials without manufacturer funding and in high-quality trials. A positive pooled effect driven by industry-funded, lower-quality trials does not meet the site's "moderate" bar.
4. **Nicotinamide: new outcome "Skin cancer prevention in organ transplant recipients", graded against.**
   Justification: ONTRANS phase 3 RCT (Allen 2023, NEJM, PMID 36856616), 158 transplant recipients, 207 vs 210 new keratinocyte cancers (rate ratio 1.0, 95% CI 0.8–1.3); no effect on actinic keratoses. Stopped early for poor recruitment, but the confidence interval is narrow enough to exclude a benefit like ONTRAC's. The existing "moderate" grade for high-risk immunocompetent people was kept (one large RCT plus a large observational cohort), with the note updated to mention the null pooled meta-analysis.

## Per-page findings

### Vitamin A (oral) — 24 claims checked; 6 fixed, 4 clarified
Sources: Rothman 1995 (PMID 7477116), Melhus 1998 (PMID 9841582), ATBC 1994, ODS vitamin A, NHS pregnancy page. Study descriptions verified as accurate (22,748 pregnancies, >10,000 IU supplemental threshold; Swedish women, retinol >1.5 mg/day doubled hip fracture risk; 29,000 male smokers, 20 mg beta-carotene).
- Fixed: "Chronic intake above 10,000 IU … causes hypervitaminosis A" → regularly exceeding the UL "can cause" it; bone effect moved to "linked with … in observational studies" (Melhus is observational).
- Fixed: "A standard multivitamin typically provides 750–1,500mcg RAE, which is sufficient" (no source) → check the label for preformed vitamin A; many multivitamins use part beta-carotene.
- Fixed: pregnancy advice "not beyond a standard prenatal vitamin" → NHS advice: no cod liver oil or any supplement containing retinol, avoid liver; added Rothman details.
- Fixed: "If supplementing: retinyl palmitate … at 750–1,500mcg RAE" → only on medical advice, keep total well below UL.
- Fixed: timeline "improvements within 2–4 weeks" (unsupported) → "over weeks to months under medical care".
- Fixed: caution profile acute toxicity wording aligned with ODS (doses >100× requirement; coma or death).
- Clarified: UL scope (retinol/esters only, 14–18 value); CARET population (smokers and asbestos-exposed workers); isotretinoin wording; FAQ "what happens if you take too much".
- meta.yaml: dose "Food first; no high-dose supplements" → "Food first; upper limit 3,000 mcg RAE".

### Zinc — 26 claims checked; 4 fixed, 4 clarified
Sources: Dreno 2001 (31.2% vs 63.4%, 332 people, verified), Michaëlsson 1977 (37 people, ~70% fall both arms, verified), Cunliffe 1979 (48 people, verified), Yee 2020, Penttilä 1975, ODS zinc, EFSA ULs.
- Fixed: "Zinc picolinate and bisglycinate have the best absorption data … zinc sulfate has lower bioavailability" → ODS: citrate and gluconate ~61%, oxide ~50%; no good evidence chelated forms matter for skin (body and FAQ).
- Fixed: antibiotic timing "separate by at least 2 hours" → antibiotic ≥2 h before or 4–6 h after (ODS).
- Fixed: "Zinc … may reduce retinoid-induced irritation … some dermatologists recommend" (no evidence) → no known interaction, no trial evidence.
- Fixed: added EFSA zinc UL 25 mg/day (studied acne dose of 30 mg exceeds it).
- Clarified: copper threshold (50 mg+/day per ODS); iron interaction (≥25 mg iron supplements); penicillamine 1 h; thiazides increase zinc loss.
- meta.yaml: watch now includes "40 mg upper limit".

### Nicotinamide — 30 claims checked; 7 fixed, 5 clarified; 1 grade change (new outcome)
Sources: Chen 2015 ONTRAC (verified: 386 people, 23% fewer NMSC, AK 11–20%), Surjana 2012 (research letter reporting phase II RCTs — now described as such), Allen 2023 ONTRANS, Tosti 2023 meta-analysis (PMID 38201930), Breglio 2025 VA cohort (PMID 40960808), Tan & Williams 2026 critique (PMID 41505062), ODS niacin, EFSA ULs.
- Fixed (outdated, safety-relevant): page did not mention ONTRANS; transplant recipients were implied to benefit ("especially if you have had an organ transplant" only in medications). Added study, outcome, FAQ and who-benefits text.
- Fixed: no mention that 1,000 mg/day is far above the US UL (35 mg, covers nicotinamide; not applicable under medical supervision) and the EU SCF level (900 mg/day). Added; meta.yaml dose now "on medical advice".
- Fixed: "Split dosing maintains more stable NAD+ levels" (unsupported) → trial used twice daily; once daily untested.
- Fixed: "250–500mg daily may provide NAD+-boosting benefits" for general skin support (unsupported) → no good evidence.
- Fixed: who_benefits included "outdoor athletes, anyone wanting enhanced photoprotection" (untested populations) → limited to the studied group.
- Fixed: "Safe for long-term use at recommended doses" → long-term safety beyond trials less studied; added ODS dialysis adverse effects.
- Fixed: timeline "NAD+ increases within days … DNA repair enhancement is ongoing" → trial timepoints.
- Clarified: mechanism claims labelled laboratory/small human studies; sunscreen, retinoid and vitamin C interaction text de-hyped; Surjana described as research letter; added Breglio cohort with its limitations; Tosti pooled null result.

### Selenium — 25 claims checked; 7 fixed, 3 clarified
Sources: Clark 1996 (PMID 8971064; no figure on the page depends on the 1997 erratum — the page uses only the qualitative primary result and n=1,312), Duffield-Lillico 2003 (SCC HR 1.25, verified), Lippman 2009, Klein 2011 SELECT follow-up (PMID 21990298), Rayman 2012, ODS selenium, EFSA 2023.
- Fixed: "The SeLECT trial … did NOT reduce skin cancer risk" — SELECT did not report skin cancer as an outcome. Rewritten: NPC trial (skin cancer, SCC increase) and SELECT (prostate and other cancers) correctly attributed; typo "SeLECT" removed.
- Fixed (outdated, safety): EFSA 2023 adult UL of 255 mcg/day added; supplement range 50–200 mcg → 50–100 mcg if genuinely low (200 mcg plus diet can approach 255 mcg, and 200 mcg raised SCC in NPC).
- Fixed: "Two Brazil nuts daily … ideal dose" → content varies widely; one nut covers needs; ODS warns regular intake can be toxic.
- Fixed: "Sodium selenite … lower bioavailability" → ODS: up to ~90% absorbed from all common forms.
- Fixed: "high-dose selenium may affect clotting" for blood thinner users (no source; ODS lists only cisplatin) → removed; thyroid caution kept.
- Fixed: "Chronic intake above [400] causes selenosis" → raises the risk; signs per ODS.
- Fixed: "selenium supports UV damage repair … may protect against some forms of skin cancer" → laboratory only; trial evidence is against.
- Clarified: SELECT type 2 diabetes signal (non-significant) and Klein 2011 follow-up added (coordinator flag 1); "testing recommended before high-dose" removed (high doses not advised).

### Omega-3 — 27 claims checked; 6 fixed, 5 clarified
Sources: Jung 2014 (PMID 24553997), Khayef 2012 (verified 13 people, 8/4/1), Rhodes 2003 (verified 42 people, 4 g EPA, MED 36→49 mJ/cm², p53 halved), Shields 2023 (verified 42 RCTs), Javaid 2024 (PMID 38742535, previously listed but not used in the text), Gencer 2021 (PMID 34612056).
- Fixed (safety, new evidence): no mention of atrial fibrillation risk. Gencer 2021: HR 1.25 overall, 1.49 at >1 g/day. Added to caution profile, conditions, dosing and meta.yaml "watch".
- Fixed: Jung 2014 "reduced lesions compared with control" — abstract reports significant within-group reductions in both supplement arms (omega-3 and GLA); reworded.
- Fixed: "rTG … approximately 70% greater bioavailability than ethyl ester" (unsourced, context-dependent) → some short-term studies, smaller difference with food.
- Fixed: "ALA converts … typically under 5%" (unsourced figure) → "only small amounts".
- Fixed: "Stop 1–2 weeks before scheduled surgery" (unsupported) → tell surgeon/dentist.
- Fixed: bleeding text updated to Javaid 2024 (no overall increase; small increase with high-dose purified EPA); stack-checker string updated to match.
- Clarified: skin benefit bullets reduced to what trials show; barrier, retinoid and rosacea claims marked unproven; "dramatically reduces absorption" softened; who_benefits.

### Magnesium — 24 claims checked; 8 fixed, 3 clarified
Sources: ODS magnesium, EFSA ULs, Mah 2021 (verified 3 RCTs, 151 people, −17 min sleep latency, low quality), Abbasi 2012 (verified 46 people, 500 mg, 8 weeks), Nielsen 2010 (PMID 21199787), Oyetakin-White 2015.
- **Fixed (safety): supplement dose "200–400mg … in addition to dietary intake" exceeded the US supplemental UL of 350 mg/day.** Now "no more than 350 mg from supplements", EFSA 250 mg noted; meta.yaml dose updated.
- Fixed: duplicate `forms:` key in front matter (YAML silently kept only the second block) → one merged section.
- Fixed: "600+ enzymatic reactions" → ODS "more than 300 enzyme systems"; summary aligned.
- Fixed: "Subclinical deficiency affects 50–80% … depleted soil" (unsupported) → ODS: ~48% of Americans below EAR from food; status data lacking.
- Fixed: Nielsen 2010 misdescribed ("lowered CRP in those who started with low magnesium") → CRP fell in those with CRP >3 mg/L; serum Mg rose in those starting low; sleep improved equally with placebo.
- Fixed: "Magnesium competes with zinc … separate by 2+ hours" and "zinc long-term may deplete magnesium" → only at 142 mg/day zinc (ODS).
- Fixed: antibiotic timing (≥2 h before or 4–6 h after); levothyroxine 4 h; PPIs and diuretics added (ODS).
- Fixed: "magnesium oxide ~4% absorption", "glycinate excellent absorption", "threonate specifically studied" → ODS small-study wording; no evidence for marketed forms.
- Clarified: cortisol and sleep-skin claims reframed as indirect associations; timeline; who_benefits.

### Vitamin D — 22 claims checked; 2 fixed, 5 clarified
Sources: Wang 2021, Lim 2016, Ruikchuchit 2024 (PMID 38957412, verified: 44 people, D2 40,000 IU weekly, fewer relapses after stopping, not better during treatment), Neale 2019, Ross 2011, NHS.
- Fixed: mistake "Not getting baseline blood levels tested before supplementing" contradicted UK guidance (10 mcg/day without testing) → refers to high-dose courses.
- Fixed: pregnancy "Usually 400 IU recommended" → NHS 10 mcg (400 IU), not above 100 mcg; meta.yaml updated.
- Clarified: UK vs US maintenance doses; fat/softgel absorption claims softened; Ruikchuchit described (was cited but not described); timeline; who_benefits.

### Vitamin C (oral) — 20 claims checked; 2 fixed, 4 clarified
Sources: Levine 1996 (verified: 200 mg completely absorbed; saturation at 1,000 mg), Pullar 2017, Telang 2013.
- Fixed: "typically reaching the epidermis at 0.5–1.5 mM even at saturation doses" (unsourced figure) removed.
- Fixed: "May enhance efficacy of oral collagen peptide supplementation" / "collagen without vitamin C may be less effective" (no trial) → vitamin C is needed for collagen synthesis; no evidence adding a supplement helps collagen.
- Clarified: who_benefits; timeline (scurvy); mistakes list.

### Collagen peptides — 18 claims checked; 4 fixed, 3 clarified; 3 grade changes
Sources: de Miranda 2021, Proksch 2014 (verified: 69 women, 2.5/5 g, 8 weeks), Myung & Park 2025 (new).
- Fixed: description "more promising than most supplements" and summary "moderate evidence" → reflects null result in independent/high-quality trials.
- Fixed: "Hydrolysed collagen (2,000–6,000 Da) is better absorbed than gelatin or native collagen" (unsourced) → neutral wording.
- Fixed: vitamin C "crosslinking" claim (crosslinking is lysyl oxidase/copper-dependent; vitamin C is needed for hydroxylation) → corrected.
- Fixed: timeline "hydration noticeable within 4–6 weeks" → trial durations.
- Clarified: retinoid combination, who_benefits, disclaimer.

### Astaxanthin — 18 claims checked; 4 fixed, 3 clarified
Sources: Zhou 2021 (verified: moisture SMD 0.53, elasticity 0.77, wrinkles NS), Tominaga 2012, Ito 2018, Camera 2009, EFSA 2020 (PMID 32874213).
- Fixed: "Doses up to 40mg daily … without significant adverse effects" (unsourced) → EFSA: up to 8 mg/day from supplements safe for adults; 12 mg in some trials exceeds this. meta.yaml dose changed from "4–12 mg" to "4–6 mg (as studied); EU safe limit 8 mg".
- Fixed: "At 12mg+ … can produce a subtle warm skin tint" (no source found) → theoretical, not a notable trial finding (body, FAQ, meta.yaml watch).
- Fixed: "accumulates in dermal tissues … over 2–4 weeks" (no human source) removed.
- Fixed: "500x greater than vitamin E" test-tube figure → qualitative statement that lab assays don't predict effects in the body.
- Clarified: synthetic form "Avoid" → less studied; sunscreen text; summary "exceptionally strong".

### Probiotics — 16 claims checked; 2 fixed, 4 clarified
Sources: Fabbrocini 2016 (verified: pilot, 20 adults, 3×10⁹ CFU), Boby 2024, Makrgeorgou 2018 Cochrane (verified: 39 RCTs, little or no difference), Bowe 2011, Shields 2023.
- Fixed: eczema dosing paragraph presented LGG/B. lactis doses as if useful, contradicting the Cochrane "against" grade → now states the Cochrane conclusion.
- Fixed: Fabbrocini described as "a 12-week RCT" → pilot RCT of 20 adults; "L. plantarum promise" (unsourced) removed.
- Clarified: "leaky gut" causal framing; rosacea/hydration bullets; who_benefits; timeline; bacteraemia wording (bacteria or yeasts).

### Hyaluronic acid (oral) — 14 claims checked; 2 clarified
Sources: Kawada 2015 (full text, PMC4306664), Oe 2017 (PMID 28761365), Hsu 2021, Amin 2025.
- Clarified: Kawada 2015 "Skin moisture rose more with HA than placebo" → between-group difference was significant only for the 300k group at 2 weeks after stopping (full text Fig. 1); participants were Japanese women 35–60. The 2015 erratum (J Clin Biochem Nutr 2015;57:88–9) could not be retrieved; the figures now used (61 participants, 120 mg/day, 6 weeks, the post-treatment significance) come from the PMC full text.
- Clarified: "In the trials that compared two sizes, both did better than placebo" → significant differences mainly with 300k (Kawada, Oe).

### Biotin — 14 claims checked; no changes
AI 30/35 mcg, no UL, egg 10 mcg, 35–70 mcg average intake, "at least a third of pregnant women" marginal deficiency, anticonvulsants, FDA death report: all match ODS. Li 2017 figures (6 adults, 10 mg/day, 1 week, 9 of 23 assays) match the abstract; units on the page are mg/mcg as in the source (coordinator flag 5). The FDA "650 times" and "20 mg / 100 mg" figures could not be re-verified because the FDA page was unreachable; they were added in the 5 December review — see owner decisions.

### Glutathione — 10 claims checked; no changes
Arjinpathana 2012, Weschawalit 2017, Richie 2015, Dilokthornsakul 2019, Sarkar 2025, Davids 2016 descriptions are consistent with their abstracts as cited. Safety messaging on IV use appropriate.

### Polypodium leucotomos — 14 claims checked; no changes
Tanew 2012 is correctly described as "Open study … No placebo group" and graded under "Open, uncontrolled studies only" (coordinator flag 2). Kohli 2017 correctly notes no placebo group. Doses match the cited trials.

### Stack checker (`static/js/stack-checker.js`, text strings only) — 15 strings checked; 3 fixed, 5 clarified
- Fixed: tetracycline + minerals timing → "at least 2 hours before or 4 to 6 hours after" (ODS zinc and magnesium).
- Fixed: "Zinc + magnesium compete for absorption. Take at different times" → only at ~140 mg zinc (ODS magnesium).
- Fixed: "topical delivers 20-40x higher local skin concentrations" (unsourced number) removed.
- Clarified: omega-3 + blood thinner (Javaid 2024); collagen + retinoid; collagen without vitamin C ("crosslinking" error, overstated need); omega-3 + ceramides ("Effective combination" unsupported); astaxanthin "triple-layer photoprotection".

## Needs owner decision

1. **Which upper limits to headline.** The site uses British spelling and cites the NHS, but headline ULs are US (zinc 40 mg, selenium 400 mcg, magnesium 350 mg). EFSA values are lower (zinc 25 mg, selenium 255 mcg, supplemental magnesium 250 mg). I added EFSA values alongside; the FAQ and meta.yaml still lead with US values. The 30 mg zinc acne dose exceeds the EFSA UL.
2. **Stack-checker message types.** Four rules are still typed `synergy` (oral + topical vitamin C, collagen + retinoid, omega-3 + ceramides, astaxanthin + vitamin C + SPF) but their corrected text now says "no interaction"/limited evidence. Changing the type to `tip` is a one-word code change I left alone.
3. **Hyaluronic acid (oral) hydration grade "moderate".** All trials small and manufacturer-run; Kawada 2015's between-group difference was only significant after stopping. By the logic applied to collagen, "limited" may be more consistent. No independent-funding analysis exists yet, so I did not change it.
4. **Astaxanthin moisture/elasticity grade "moderate".** Same concern (9 small, mostly industry trials; I² 52–75%). Left unchanged.
5. **Nicotinamide "moderate" for high-risk immunocompetent people.** Kept (one large positive RCT plus the VA cohort), but the 2023 pooled meta-analysis was null and Tan & Williams 2026 argue the jury is still out. Owner may prefer "limited".
6. **Biotin FDA figures** ("up to 650 times", "20mg … or even 100mg") need re-checking against the FDA page, which was unreachable from this environment.
7. **ODS omega-3 and vitamin D fact sheets** were unreachable; the ALA conversion figure was replaced with qualitative wording rather than verified.
8. **Glutathione page:** the Philippines FDA warning is stated without a reference key; consider adding the advisory as a reference.
9. **Possible duplicate reference keys on merge.** New keys (e.g. `gencer2021`, `efsaul2024`, `odsselenium`) may also be added by other audit branches; check `data/references.yaml` for duplicate keys when merging.

## Reference metadata problems (logged, not edited)

- `surjana2012` is a research letter (PubMed type "Letter"), listed as `Randomized Controlled Trial`.
- `kawada2014` (Nutr J review) is in the oral HA `references` list but is not cited in the page text.
- `mattozzi2016` (vitamin D) is in the references list but not cited in the text.

## New references added (all verified on PubMed or the source site)

`odsvitamina`, `odsselenium`, `odsniacin`, `odsmagnesium`, `efsaul2024`, `nhspregnancy`, `allen2023` (PMID 36856616), `tosti2023` (38201930), `breglio2025` (40960808), `tan2026` (41505062), `klein2011` (21990298), `gencer2021` (34612056), `myung2025` (40324552), `efsa2020astaxanthin` (32874213).

## Verification

- `hugo --quiet -d /tmp/out-asup`: builds clean.
- `tools/seo_check.py /tmp/out-asup`: 0 errors (warning counts unchanged from main).

## Decisions made 2026-12-09

1. **Upper limits: one sitewide convention.** Where US (NIH ODS/IOM) and EU (EFSA) tolerable upper intake levels differ, pages give the lower, more protective figure first and name both. Values re-checked: EFSA overview (version 11, August 2025): zinc 25 mg, selenium 255 µg, supplemental magnesium 250 mg, vitamin A 3,000 µg RE, vitamin D 100 µg, no UL for vitamin C, biotin or EPA/DHA; ODS zinc 40 mg (food and supplements). Applied to: zinc, selenium and magnesium pages, `data/meta.yaml` (60-second cards), best-supplements-for-acne and skincare-for-men blogs, `mix/zinc-and-iron`, stack checker, interaction matrix, timeline tracker and nutrition scorer. The 30 mg acne dose is now flagged as above the EU level. Nicotinamide already gave the lower (US 35 mg) figure first. Vitamin A and D are the same in both systems. The convention is stated on the methodology page.
2. **Stack-checker message types:** already resolved (the four rules are now `tip`).
3. **Oral hyaluronic acid hydration: kept moderate.** Amin 2025 (PMID 40911749, verified) pooled 7 RCTs with significant hydration gains; the trials are small and several are maker-run (Kawada 2015's authors are from Kewpie). The methodology lists manufacturer reliance as a moderate-level limitation. Collagen was downgraded because a meta-analysis showed the effect vanished in independent trials; no such analysis exists for HA. The note now says this.
4. **Astaxanthin moisture/elasticity: kept moderate.** Zhou 2021 (PMID 34578794, verified): 9 RCTs, moisture SMD 0.53 (0.05–1.01, I² 52%), elasticity SMD 0.77 (0.19–1.35, I² 75%). Positive pooled RCTs with clear limitations = moderate. Note now mentions the variation between trials.
5. **Nicotinamide (high-risk immunocompetent): kept moderate.** One adequately sized phase 3 RCT (ONTRAC, 386 people) plus a large cohort. Tosti 2023 (PMID 38201930, verified) was null, but it pooled immunocompetent and transplant patients; transplant recipients are graded separately as "against". One large RCT is moderate, the same standard applied to sunscreen for SCC.
6. **Biotin FDA figures:** verified against the FDA communication as republished by Drugs.com (5 November 2019 update: "up to 650 times the recommended daily intake", "many supplements containing 20mg of biotin, and some containing up to 100mg per pill"). No change. The `fda2019biotin` URL (regulations.gov PDF) could not be opened from here; the owner should click it once.
7. **ODS omega-3 sheet:** not needed for the scorer fix, which uses EFSA values (EPA+DHA adequate intake 250 mg a day; ALA 0.5% of energy). The supplement page keeps its qualitative ALA wording.
8. **Glutathione Philippines FDA warning:** source added as `inquirer2019glutathione` (news report of the 5 July 2019 advisory; the FDA Philippines page has no title or date to cite).
9. **Duplicate reference keys:** checked; `data/references.yaml` has 228 unique keys.
