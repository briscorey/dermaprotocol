# Ingredients section audit, December 2026

Scope: all 21 files in `content/ingredients/` (front matter: summary, what it does, use cases, cautions, mistakes, combinations, timeline, disclaimer, evidence grades and notes, safety, FAQs) and the 21 matching entries in `data/meta.yaml`. Every cited reference key was resolved in `data/references.yaml` and its PubMed abstract (and PMC full text where relevant) read. Grading rules taken from `content/pages/methodology.md`.

Audited by: audit-ingredients (Claude), 8 December 2026. Branch `audit-ingredients`.

## Totals

| | Count |
|---|---|
| Factual claims checked (approximate, counted per page below) | 437 |
| Errors fixed (wrong citation, wrong or unsupported claim, outdated statement) | 17 |
| Clarifications added (true but misleading, or missing context) | 27 |
| Grade changes | 2 |
| Needs owner decision | 9 |
| New references added (all verified on PubMed or the official page) | 15 |

`reviewed:` was set to 2026-12-08 on the 19 pages whose content changed (retinal and hyaluronic acid were checked but not changed).

## Grade changes

1. **Sunscreen: "Preventing squamous cell skin cancer": strong → moderate.** The cited source (`green2011`) is the melanoma follow-up paper and does not report squamous cell results. The squamous cell evidence is the Nambour trial (Green 1999, Lancet, PMID 10475183, 1,621 adults): there was no significant difference in the number of *people* who developed SCC (rate ratio 0.88, 0.50–1.56), but the number of *tumours* fell by about 40% (0.61, 0.46–0.81), and the effect persisted at 8 years' follow-up (van der Pols 2006, PMID 17132769: 0.62, 0.38–0.99). That is one randomised trial. The site's rule for "strong" is at least two adequately sized RCTs or a systematic review of RCTs, so this meets "moderate" but not "strong". Guidelines do agree, and the note says so.
2. **Tranexamic acid: "Melasma (topical)": limited → moderate.** Two 2024 meta-analyses of RCTs now exist. Liang 2024 (network meta-analysis, PMID 38059683) found topical TXA significantly better than placebo from week 8, and over longer courses the effect did not depend on the route. Calacattawi 2024 (22 RCTs, 1,280 patients, PMID 38843906) found TXA effective by every route, with oral working best. The trials are small and varied, which fits the site's "moderate" description (some RCTs, generally positive, clear limitations). The summary and two FAQs were updated to match.

## Per page

### Adapalene — 24 claims checked
- Clarified: "now available over-the-counter at 0.1% in many countries" → "the 0.1% strength is available without a prescription in some countries, including the US". OTC status is US-specific. The disclaimer already notes the UK and Australia position.
- Verified: RAR-β/γ selectivity, equal efficacy and better tolerability than tretinoin 0.025% (Cunliffe 1998: 900 patients, 5 trials; Millikan 2001), photostability, BP compatibility, guideline status (AAD 2024: strong recommendation for topical retinoids), adapalene + BP as the top topical combination (Mavranezouli 2022 NMA).

### Alpha arbutin — 22 claims checked
- Fixed (mechanism): "works by slowly releasing hydroquinone at the site of melanin synthesis" → it works mainly by inhibiting tyrosinase while the hydroquinone stays bound. Hydroquinone release during use is a safety concern, not the mechanism (Boo 2021).
- Fixed (overclaim): "without the irritation or safety concerns of hydroquinone" → "much milder than hydroquinone, although products should keep any free hydroquinone to trace levels" (Boo 2021 advises caution because hydroquinone may be generated during product use).
- Softened: "shown in several studies to reduce melanin index" → "in some small human studies, often in products that also contained other brighteners".
- Updated regulation: "European safety regulators consider alpha-arbutin safe at up to 2%" → EU law since 2025 (Regulation (EU) 2024/996): 2% face cream, 0.5% body lotion, free hydroquinone at unavoidable trace levels. Added as `eu2024996`.
- Fixed: "beta is less stable and less effective" (unsupported) → plain arbutin is a different form with its own higher EU limit (7% in face cream).
- Removed "the safety concerns of long-term hydroquinone use" framing from who_benefits and the FAQ.

### Azelaic acid — 18 claims checked
- Fixed: "Safe for use during pregnancy at lower concentrations" (no basis for a concentration cut-off) → "Often considered one of the more pregnancy-compatible acne options because little is absorbed (check with your doctor first)". Matches Ly 2023 and the page's own safety section.
- Citation updated at the coordinator's request: `vanzuuren2011` → `vanzuuren2015rosacea` (Cochrane "Interventions for rosacea", 2015 update, PMID 25919144). The 2015 review rates the evidence that azelaic acid works in papulopustular rosacea as **high quality** (participant-assessed RR 1.46, 1.30–1.63), so it supports the "strong" grade. The old key is left untouched.
- Verified: acne "moderate" (Cochrane 2020: probably less effective than BP, similar to tretinoin, moderate-quality evidence; AAD 2024 conditional recommendation); melasma (McKesey 2020); rosacea (Liu 2006: 5 RCTs, 873 patients).

### Benzoyl peroxide — 26 claims checked
- Fixed: "2.5% as effective as 5–10% … with significantly less irritation" → in Mills 1986 (3 double-blind studies, 153 patients, PMID 2948929), 2.5% matched 5% and 10% for inflamed spots, but it was less irritating than 10% only (irritation was the same as 5%). Added `mills1986` as the source.
- Added (safety update): the FDA's March 2025 benzene testing. Of 95 products, over 90% had undetectable or extremely low benzene, 6 were recalled, and the FDA called the cancer risk very low. Added advice to store products cool and discard out-of-date ones (`fdabenzene2025`).
- Verified: no bacterial resistance to BP, guidelines advise pairing antibiotics with BP (AAD 2024), the fixed-dose adapalene/BP product, and BP's efficacy comparable to oral antibiotics in mild to moderate acne (Ozolins 2004, read but not cited on the page).

### Centella asiatica — 17 claims checked
- Clarified: the collagen, fibroblast, cytokine and wound-healing mechanisms were stated as plain fact. They are now marked as laboratory and animal findings, with uncertain transfer to cosmetic "cica" creams (Bylka 2013 is a review that mixes these sources).
- Fixed: "Universally well tolerated" and "Allergic reactions are very rare" → "Very well tolerated by most people", and allergic contact dermatitis has been reported but is rare.
- Softened: "Calming effects are often immediate" (no source) → "Any calming effect is usually noticed within days".

### Ceramides — 21 claims checked
- Clarified the "strong" outcome (relieving dryness and water loss): it rested only on two narrative reviews. Added the Cochrane review of moisturisers for eczema (`vanzuuren2017`, existing key: 77 RCTs, high-quality evidence that moisturisers reduce severity). The note now says the evidence is for moisturisers in general, with ceramides as one common ingredient.
- Clarified the "limited" outcome (ceramides better than other moisturisers): added Cochrane's conclusion that there is no reliable evidence that one moisturiser beats another.
- Clarified the "moderate" outcome (reducing irritation from acne treatment): it rests mainly on one 12-week RCT (Draelos 2023) run with the skincare maker and compared against a basic face wash. A note now says so. See owner decisions.

### Glycolic acid — 24 claims checked
- Fixed wording: "disrupting the ionic bonds (desmosomes)". Desmosomes are not ionic bonds. Now reads "loosening the connections (desmosomes)".
- Clarified: the collagen and dermal hyaluronic acid stimulation is from laboratory and animal work (Tang 2018 reviews keratinocyte and animal studies).
- Better source: the "moderate" texture/fine lines grade cited only Tang 2018, a mechanistic review. Added Stiller 1996 (22-week double-blind RCT of 8% glycolic and 8% lactic creams, 74 women; 76% vs 40% improved on the face, "modestly useful"), and the note now says so.

### Hyaluronic acid — 19 claims checked
- Verified: Pavicic 2011 (76 women, 0.1% HA in 5 molecular weights, 60 days; hydration and elasticity improved with all, wrinkle depth only with 50 and 130 kDa). Co-authors are from ingredient manufacturers, so "manufacturer-linked" is accurate.
- No change. See owner decision 6 on the "draws water out of the skin" claim.

### Lactic acid — 19 claims checked
- Better sources: both "moderate" outcomes cited only Tang 2018 (mechanistic, animal). Added Stiller 1996 for texture and Dahl 1983 (PMID 6336928: 60 patients, double-blind, 12% lactate lotion vs 5% lactic acid vs plain emollient for xerosis) for hydration.
- Clarified: the hydration evidence is mostly from 5–12% lactate body lotions for very dry skin, not facial serums.

### Mandelic acid — 17 claims checked
- Fixed (overclaim in summary and SEO description): "has evidence for acne, pigmentation, and texture with reduced risk of post-inflammatory hyperpigmentation — particularly valuable for Fitzpatrick IV–VI". The evidence is limited, and a lower PIH risk has never been tested directly. Reworded to say so.
- Fixed (wrong citation): "Dark spots and uneven tone" cited Tang 2018, which does not discuss mandelic acid. Replaced with Sarkar 2016 (PMID 26859648: 90 people with melasma; a 20% salicylic/10% mandelic peel was as effective as a 35% glycolic peel, 61% vs 62% MASI reduction, and better tolerated). The note says this is peel evidence.
- Clarified: "derived from bitter almonds". It was first isolated from them but is now usually synthetic.

### Niacinamide — 16 claims checked
- Fixed (wrong citation): "Oil control" cited Bissett 2005, which did not measure sebum. Replaced with Draelos 2006 (PMID 16766489: 2% niacinamide; sebum excretion fell in 100 Japanese participants over 4 weeks, but in 30 US participants only surface oil, not sebum excretion, fell). Grade stays limited, and a note was added.
- Clarified: the "Dark spots" moderate grade rests on small manufacturer-run trials in Japanese women (Hakozaki 2002: 18 and 120 participants). A note was added.

### Peptides — 17 claims checked
- Fixed (internal contradiction): "expectations should be calibrated to the moderate evidence base" → "limited", matching the grade.
- Softened: "Copper peptides are among the most evidence-backed peptides" → "among the more studied peptides, though trials are still small".

### Retinal — 18 claims checked
- No change. Creidi 1999, Mukherjee 2006, Sorg 2006 and Mambwe 2025 support the claims and the "limited" grades. EU Regulation 2024/996 covers retinol and retinyl esters, not retinal, so no regulatory note was needed.

### Retinol — 18 claims checked
- Updated regulation: since 2025, EU cosmetics are limited to 0.3% retinol equivalent (0.05% in body lotions). Placing non-compliant products on the market has been banned since 1 May 2025, and selling them since 1 May 2026 (Regulation (EU) 2024/996). Added to the caution profile and to `meta.yaml` (strength "0.25–1% (EU max 0.3%)").
- Fixed (wrong citation): "Acne" (limited) cited Milosheska 2022, an anti-ageing review. Now cites the AAD 2024 guideline, with a note that very few trials exist and that guidelines recommend prescription retinoids, not retinol.
- Clarified: the photoageing note now gives the main trial's size (Kafi 2007: 36 adults, mean age 87, 0.4% on the arms for 24 weeks), and Mambwe 2025 was added alongside Milosheska 2022. Milosheska concludes that properly designed trials of cosmetic retinoids are lacking. See owner decision 5.

### Salicylic acid — 30 claims checked
- Fixed (overclaim): "First-line OTC treatment for blackheads" (description, summary, FAQ). The AAD 2024 guideline gives salicylic acid only a conditional recommendation. Now reads "a common over-the-counter treatment … conditionally recommended in acne guidelines" / "a go-to over-the-counter option".
- Verified: Cochrane 2020 (SA vs tretinoin, no difference, 46 participants, low quality), AAD 2024, Arif 2015, Mavranezouli 2022 (peels ranked well but very uncertain).

### Squalane — 15 claims checked
- Fixed (number): "squalene … constitutes 10–12% of skin surface lipids" → "about 13% of human sebum", the figure in the cited source (Kim 2012). "Bioidentical" was also softened to "closely resembles", because squalane is the saturated form, not identical.

### Sunscreen — 30 claims checked
- Fixed (wrong citation) and downgraded (see Grade changes): SCC prevention.
- Updated regulation: "newer-generation filters (Tinosorb S, Tinosorb M, Uvinul A Plus) not yet approved by the FDA". On 9 June 2026 the FDA added bemotrizinol (Tinosorb S) at up to 6%, the first new filter since the late 1990s. The text now says so, and that Tinosorb M and Uvinul A Plus are still not permitted in the US (`fdabemotrizinol2026`).
- Verified: Hughes 2013 (903 adults, 24% less ageing, no detectable increase over 4.5 years), Green 2011 melanoma numbers (11 vs 22, HR 0.50, 0.24–1.02, p = 0.051), Neale 2019 vitamin D.

### Tranexamic acid — 28 claims checked
- Upgraded topical grade (see Grade changes), with the summary and FAQs updated to match.
- Fixed (history): "discovered incidentally when patients receiving oral TXA for bleeding disorders noticed improved melasma". None of the cited sources supports the "bleeding disorders" detail, and the history usually cited (a Japanese report from 1979) describes a patient treated for a different condition. I could not retrieve that report to confirm it, so the wording was made neutral: "began in Japan in the late 1970s, after pigmentation was noticed to improve in people taking it for other reasons".
- Clarified: "tablets (prescription only)" → "taken for melasma only under a doctor's supervision". Melasma use is off-label (Konisky 2023), and the prescription status of TXA tablets varies by country (I believe they are sold from UK pharmacies for heavy periods, but did not verify this). The new wording is true in any case.
- Verified: 250 mg twice daily (Wang 2023 NMA: optimal 750 mg a day for 12 weeks, 6 RCTs, 599 patients), the thrombosis cautions, and Kim 2017 (11 studies, 667 participants).

### Tretinoin — 26 claims checked
- Fixed (outdated safety guidance): "Not recommended while breastfeeding" (in two places). LactMed (revised 15 October 2024, PMID 30000479) says topical tretinoin is considered low risk to the nursing infant because it is poorly absorbed: don't apply it to the nipple or areola, and keep the infant's skin off treated areas. Updated and cited (`lactmedtretinoin`). Pregnancy advice unchanged.
- Coordinator note: `griffiths1993` is not cited by any ingredient page, so no change was needed in this section.

### Vitamin C — 14 claims checked
- Clarified: "139 people across seven trials" → "one review found seven, with 139 people in total, covering photoageing and melasma" (Correia 2023 included both conditions).

### Vitamin E — 18 claims checked
- Fixed (animal result stated generally): "The classic Duke University study showed this combination increased UV protection eightfold". Lin 2005 (PMID 16185284) was done on pig skin: 15% vitamin C + 1% vitamin E gave about 4-fold protection against UV redness, and adding ferulic acid gave about 8-fold. The text now says this, adds that it is not an SPF and that human trials are scarce, and cites `lin2005` (existing key). The trade-name and patent wording was also replaced with "a formula developed at Duke University".
- Fixed: duplicated phrase "(a small subset of people (a small minority of people))" and a confusing breakout sentence.

### Index page (`_index.md`)
- No factual claims.

### data/meta.yaml
- `retinol.facts.strength`: "0.25–1%" → "0.25–1% (EU max 0.3%)".
- All other key facts (strengths, timing, irritation, pregnancy flags) were checked against the page text and sources, and are consistent.

## New references (appended under `# --- added by audit-ingredients ---`)
draelos2006niacinamide (PMID 16766489), green1999 (10475183), vanderpols2006 (17132769), stiller1996 (8651713), dahl1983 (6336928), mills1986 (2948929), sarkar2016 (26859648), calacattawi2024 (38843906), liang2024txa (38059683), lactmedtretinoin (30000479, NBK501419), vanzuuren2015rosacea (25919144), fdabenzene2025 (FDA page), fdabemotrizinol2026 (FDA press release), eu2024996 (EUR-Lex). Existing keys reused: `vanzuuren2017`, `lin2005`, `mambwe2025`.

## Needs owner decision

1. **Salicylic acid, "Blackheads and whiteheads" = moderate.** The evidence behind it is low certainty: AAD 2024 gives a conditional recommendation, and Cochrane 2020 rates its evidence low or very low quality. By the site's own rules this could be "limited". The grade was left as is because it drives several other pages.
2. **Benzoyl peroxide, "Reducing antibiotic resistance when used with antibiotics" = strong.** This rests on a guideline good-practice statement and mechanism rather than trials of resistance outcomes. "Moderate" may fit the site's rules better.
3. **Ceramides, "Reducing irritation from acne treatments" = moderate.** It rests on one manufacturer-linked RCT. "Moderate" requires "some RCTs", so "limited" may fit better.
4. **Sunscreen, "Preventing photoageing" = strong.** Like SCC, this rests on a single RCT (Hughes 2013). The methodology page names it explicitly as an example of "strong", so it was left. The owner may want to reword the methodology or accept the inconsistency with the SCC downgrade.
5. **Retinol, "Fine wrinkles and rough texture" = moderate.** The flagship trial is small (36 people, arms only), and Milosheska 2022 concludes that well-designed trials of cosmetic retinoids are lacking. Mambwe 2025 is more positive. Kept as moderate.
6. **Hyaluronic acid "can draw water from deeper skin layers … increasing TEWL", with sealing "essential".** This is widely repeated but I could not find direct human evidence for it. Consider rewording it as a theoretical concern.
7. **UK status of retinol strengths.** The EU 0.3% limit is stated. I did not verify whether the UK has adopted an equivalent limit, so the page mentions only the EU.
8. **Adapalene "purging settles by around week 8" and tretinoin "continued improvement up to 2 years"** are plausible, but the page cites no source for either. Consider citing or softening them.
9. **Sunscreen "most commonly avobenzone or oxybenzone" for contact allergy.** The literature often names octocrylene and benzophenones. Consider citing or broadening this.

## Metadata problems spotted (not edited; for the reference-metadata auditors)
- `wang2023txa` is typed "Review", but it is a network meta-analysis of 6 RCTs.
- `keen2016` and `schaller2020` have no `type`.
- `tang2018` is a mechanistic review of keratinocyte and animal studies, but it was the only source for several human-outcome grades. Those now have human trials added.
- `kim2012squalane` is a food/nutrition-science review of squalene bioactivities (mostly animal and in vitro). It is weak support for any human outcome, but the page note already says few trials exist.
- `weiss1988` and `pavicic2011` have no DOI. The DOIs were not looked up in this audit.
- `creidi1999` has an abstract of only four short sentences (it reports open and controlled studies). It is fine as one of three sources.

## Decisions made 2026-12-09

Each decision applies the rules in `content/pages/methodology.md` (strong: at least two adequately sized RCTs or a systematic review of RCTs; moderate: some RCTs with clear limitations; limited: few studies or small pilot trials). Where the rules were borderline, the more conservative grade was chosen.

1. **Salicylic acid, "Blackheads and whiteheads": moderate → limited.** Cochrane (Liu 2020, PMID 32356369, re-read) has no placebo-controlled PGA result for salicylic acid; every salicylic acid comparison is low or very low quality, in trials of 41–86 people. AAD 2024 is conditional. That is "few, small trials", i.e. limited. Page `evidence_strength` is now limited. Updated: ingredient page (summary, SEO description, FAQs), comparison badges (glycolic-vs-salicylic, salicylic-vs-BPO), blackheads and oily-skin best-for prose, pore-anatomy explainer (partial and `tools/gen_pore_anatomy.py`), acne-pathway explainer JS, `data/inci.yaml` (label checker grade). Best-for rankings re-sort live.
2. **Benzoyl peroxide, "Reducing antibiotic resistance when used with antibiotics": strong → moderate.** No trial measures resistance-driven treatment failure. The direct evidence is small RCTs of resistant bacterial counts, e.g. Cunliffe 2002 (PMID 12182256, verified: 79 patients, 16 weeks, clindamycin-resistant *C. acnes* fell with clindamycin/BPO and rose >1,600% with clindamycin alone). Guideline advice plus surrogate-outcome RCTs fits moderate. `cunliffe2002` added. Body wording changed from "prevent" to "reduce" resistance.
3. **Ceramides, "Reducing irritation from acne treatments": moderate → limited.** One RCT (Draelos 2023, PMID 37276158, re-read), maker-linked, against a basic face wash. "Moderate" requires some RCTs; one small industry trial is limited. Mix page `retinol-and-ceramides` updated; redness best-for re-sorts live.
4. **Sunscreen, "Preventing photoageing": strong → moderate.** PubMed search for RCTs of sunscreen and skin ageing found one trial with a visible-ageing outcome (Hughes 2013, PMID 23732711: 903 adults, relative odds 0.76, 0.59–0.98; the authors note modest power) and one small biopsy trial (Boyd 1995, PMID 7490363: 46 people, 24 months, less solar elastosis only). This fails the two-RCT rule, exactly as the SCC outcome did. Page `evidence_strength` is now moderate (no outcome is strong). The methodology page now uses azelaic acid for rosacea as a strong example and sunscreen as a moderate example. Updated: fine-lines best-for, mineral-vs-chemical badges, two mix pages, sunscreen helper text, protocol generator, timeline tracker, and the evidence-or-marketing lesson (PDFs rebuilt). `boyd1995` added.
5. **Retinol, "Fine wrinkles and rough texture": kept moderate.** Two small placebo-controlled RCTs: Kafi 2007 (36 people, arms) and Bellemère 2009 (PMID 19648781, verified: 48 people, 9 months, 0.1% face product, maker-run). Small, maker-run trials are exactly the site's moderate description. `bellemere2009` added; the note now names both and keeps Milosheska's caveat.
6. **Hyaluronic acid "draws water out of skin":** reworded as a theory with no direct human evidence (body, caution profile, common mistakes, SEO description). Advice to follow with a moisturiser kept.
7. **UK retinol limit:** not decided. The UK position could not be verified (a 2026 GB restriction draft found online covers other substances). The page keeps the EU limit only. For the owner.
8. **Adapalene purging "by around week 8" and tretinoin "up to 2 years":** both unsourced; softened ("usually settles within a few weeks"; "benefits can keep building with continued use").
9. **Sunscreen allergens:** Ekstein 2023 (PMID 36279254, abstract re-read) names oxybenzone (benzophenone-3) as the most frequently reported contact and photocontact allergen. Wording changed to that, with `ekstein2023` added. Octocrylene was not named because the abstract does not support it.
