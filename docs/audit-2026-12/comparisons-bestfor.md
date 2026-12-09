# Audit, December 2026: comparisons and best-for pages

Branch `audit-comparisons`, 8 December 2026. Scope: the 16 files in `content/comparisons/` (15 pages plus the section index) and the 8 best-for pages in `content/best-for/`. I checked front matter and body: short answers, tables, grades, scenario advice, FAQs, rankings and safety notes. Sources were checked through PubMed (abstracts, and full text where PMC has it) and official web pages (FDA, NHS, MedlinePlus, eMC).

## Totals

| | Count |
|---|---|
| Claims checked | about 210 |
| Fixed (clear errors, or unsupported claims removed or softened) | 41 |
| Clarified (misleading or incomplete wording) | 33 |
| Verdict changes (head-to-head conclusion or badge changed) | 8 |
| Needs owner decision | 7 |
| New references (verified, appended under `# --- added by audit-comparisons ---`) | 8 |

`reviewed:` was set to 2026-12-08 on every page whose substance changed. `salicylic-acid-vs-benzoyl-peroxide` and `mineral-vs-chemical-sunscreen` checked out (one wording clarification on the sunscreen page), so their dates stay as they were. Six pages from March 2026 had never been evidence-reviewed and had no inline citations: `azelaic-acid-vs-benzoyl-peroxide`, `glycolic-acid-vs-salicylic-acid`, `hyaluronic-acid-vs-ceramides`, `niacinamide-vs-vitamin-c`, `oral-collagen-vs-topical-collagen` and `topical-vitamin-c-vs-oral-vitamin-c`. These needed the most work, plus `retinal-vs-retinol`, `retinol-vs-tretinoin` and `vitamin-c-vs-azelaic-acid`. All of them now have inline citations.

## Best-for rankings vs ingredient grades

The best-for picks pull each grade live from the ingredient page (`layouts/partials/best-for-picks.html`, matched on the `outcome` string). So the ranking tables cannot drift from the ingredient pages. Only the prose (short answers, FAQs, `how` notes) can drift. I checked all 61 picks: every `o:` outcome exists, and the prose now matches the live grades. **For the owner:** if another audit renames an `outcome` string on an ingredient page, the best-for build fails with `outcome ... not found`. Keep outcome names stable, or update the `o:` keys at the same time. When I checked the other worktrees (read-only), no grade changes had been made yet.

---

## Per page

### adapalene-vs-tretinoin
- Checked: Cunliffe 1998 pooled analysis (5 trials, 900 people, equivalent lesion reduction, faster at week 1, better tolerated; run by the maker), Millikan 2001, Kakpovbia 2025 NMA (35 RCTs), Kang 2003, Weiss 1988, Martin 1998, Reynolds 2024. All correct.
- **Missing head-to-head evidence:** Bagatin 2018 (PMID 30105991) is an investigator-blinded RCT in which adapalene 0.3% gel was non-inferior to tretinoin 0.05% cream for photoageing over 24 weeks. The page said adapalene had "only a few small trials". It now describes this trial, with the caveat that it is one trial of the prescription strength. The Limited anti-ageing badge stays: one trial, and the ingredient grade is limited.
- OTC status: the FDA approved Differin 0.1% for OTC use (2016 press release, verified). The eMC SmPC lists Differin Gel 0.1% as POM in the UK. The UK is now named, with sources.

### adapalene-vs-retinol
- FAQ "only a few small trials, mostly of the stronger prescription 0.3% gel" was inaccurate: Kang 2003 tested 0.1% and 0.3%. Changed to: a 9-month trial of 0.1% and 0.3%, plus Bagatin 2018 for 0.3%. Strength row now gives OTC (US) and POM (UK) status.
- Kafi 2007 (36 people, mean age 87, 0.4% retinol on one arm, 24 weeks): correct.

### azelaic-acid-vs-benzoyl-peroxide (largely rewritten)
- **Verdict change.** Before: "Benzoyl peroxide works faster…". No source supports a speed claim. The Cochrane review (Liu 2020) found azelaic acid *probably less effective* than BPO (RR 0.82, 1 trial, 351 people, moderate certainty), and found the side-effect comparison uncertain (1 study, 30 people). After: BPO has the stronger evidence and did somewhat better head to head; azelaic acid is usually gentler.
- AAD 2024: BPO is strongly recommended and azelaic acid conditionally (confirmed in the abstract). This is now stated.
- **Pregnancy errors.** "Azelaic acid safe in pregnancy (low %)" was wrong: the pregnancy view does not depend on strength. "BPO: limited data; consult your doctor" contradicted the BPO ingredient page and Ly 2023 (both are suitable topical options in pregnancy). Both now read "often considered suitable; ask first", in line with the ingredient pages.
- Rosacea "Strong" is now qualified as 15–20% strengths (Liu 2006 included only 15% gel and 20% cream).
- Removed the unsupported "Many dermatologists recommend both".
- BPO Cochrane (Yang 2020): more than 100 trials (120), low certainty, more withdrawals than placebo (RR 2.13) because of redness, itching and burning. Added with citation.

### azelaic-acid-vs-niacinamide
- "Recommended in guidelines" is now "conditionally recommended" (AAD 2024).
- Scenario "Choose azelaic acid 10%… for acne or rosacea bumps": the rosacea trials used prescription 15% gel or 20% cream. Clarified that 10% is a reasonable start but is less tested.

### glycolic-acid-vs-salicylic-acid
- **Error:** "Salicylic acid: minimal, does not significantly increase photosensitivity." The FDA's BHA page says salicylic acid may increase sun sensitivity and advises sun protection with BHA products. Corrected, citing the FDA (new ref `fdabha`).
- Removed unsupported claims: "most effective at 2%", "the only oil-soluble exfoliant", "mandelic is the largest AHA" (citric acid is larger; reworded to "larger than glycolic"), "stimulates collagen at higher concentrations" (softened to lab and peel evidence), and "better evidence for… pigmentation" (glycolic is graded *limited* for dark spots on its ingredient page).
- The acne FAQ now gives salicylic acid's low-certainty evidence and conditional recommendation, and points to adapalene for blackheads.
- Grade badges now carry citations and match the ingredient pages.

### hyaluronic-acid-vs-ceramides
- Removed "binds up to 1,000x its weight in water" (no source).
- "HA alone can draw moisture OUT of skin in dry climates" is not supported by direct evidence. Rajkumar 2023 describes humectants drawing water up from the dermis. Reworded with that caveat.
- "Most effective in ratio with cholesterol and fatty acids" was softened. Added the ceramides ingredient page's own limited finding: ceramide creams are not clearly better than other good moisturisers.
- **Verdict change:** "You probably need both" became "They do different jobs; if you pick one, choose a ceramide moisturiser; many contain both".
- Removed the suggestion to add oral omega-3 "for barrier support" (omega-3 grades are limited and none is for the barrier).
- Pavicic 2011 (76 women, 0.1% HA around the eyes, 60 days, better hydration and elasticity; low-molecular-weight forms reduced wrinkle depth) is now cited. Note: several authors were from an ingredient manufacturer.

### mineral-vs-chemical-sunscreen
- Matta 2020 (48 people, 6 filters, all above 0.5 ng/mL after one application, "should not refrain"): correct. Cole 2016 (4–5% reflection; J&J authors): correct. Ekstein 2023 ("no reports of ACD or PACD to inorganic filters"): the table now says "none reported in a 2023 review" rather than an absolute claim. Hughes 2013 and Green 2011: correct.

### niacinamide-vs-vitamin-c
- **Verdict change.** "Vitamin C is more potent for brightening… using both delivers the strongest results" contradicted the site's own grades: vitamin C is *limited* for dark spots (Correia 2023) and niacinamide is *moderate* (Hakozaki 2002). Corrected. The "both is better" claim was removed: no trial supports it.
- "Vitamin C better for anti-ageing" is now "both moderate".
- "Unique UV protection support" is now limited (grade on the vitamin C ingredient page; Pullar 2017 added).
- "Regulates sebum, improves pores" is now "may reduce shine a little; evidence limited".
- The "1963 study at extreme temperatures" detail could not be verified against a primary source, so the date and temperature were removed. The page now says only that the worry comes from older chemistry research on the two in solution.
- Removed "used by many dermatologists". Added the "no head-to-head trial" statement.

### oral-collagen-vs-topical-collagen
- **New evidence:** Myung & Park 2025 (Am J Med, PMID 40324552). A meta-analysis of 23 RCTs (1,474 people) found that pooled benefits for hydration, elasticity and wrinkles disappeared in studies without pharmaceutical-company funding and in high-quality studies. The page now says so in the short answer, FAQ, table and body.
- Removed or softened mechanism claims stated as fact: "reaches the dermis", "stimulates fibroblasts", "moderate evidence suggests yes" for new collagen.
- Removed the "Adults 30+" targeting and the "This is why DermaProtocol exists" line.
- The recommended plan now puts sunscreen and a retinoid first, with collagen optional.
- The badge stays **Moderate**, to match `content/supplements/collagen-peptides.md`. See "Needs owner decision".

### retinal-vs-retinol
- **Head-to-head exists.** Kim 2021 (PMID 33569865): a split-face RCT in 23 Korean adults over 8 weeks. A vesicle retinal cream at 0.05/0.1% improved wrinkle depth and other objective measures more than retinol at 0.05/0.1%, and no adverse events were reported on either side. Previously the page said "head-to-head trials are few" with no specifics.
- **Unsupported claim removed (verdict change):** "some evidence suggests retinal gives similar results with less irritation than retinol". In Fluhr 1999 (PMID 10473963), retinol and retinal had equally low irritation in patch tests; retinal caused *more* scaling than retinol, and retinol tended to cause more burning. Retinal's better tolerability is shown against *tretinoin*, not retinol. The FAQ, table and scenario were corrected. The same claim was fixed on retinol-vs-tretinoin, retinol-vs-bakuchiol and the fine-lines best-for FAQ.
- "Faster-acting" was replaced with "may be a little stronger".

### retinol-vs-bakuchiol
- Dhaliwal 2019 (44 people, double-blind, 12 weeks, no significant difference, more scaling and stinging with retinol), Fanning 2024 (15 trials, 12 open-label, 10 combinations, 4 without a stated dose) and Lau 2024 (retinol grade A, bakuchiol grade C): all correct.
- **Misrepresented source.** The page cited Milosheska 2022 as supporting retinol as "the main non-prescription retinoid" and "the most studied". The review actually concludes there is "a lack of evidence from properly designed clinical trials" for cosmetic retinoids, retinol included. Both sentences were corrected.

### retinol-vs-tretinoin
- **Grade mismatch:** retinol acne "Moderate (mild comedonal acne)" became **Limited**, matching `content/ingredients/retinol.md`. Retinol is not in the AAD guidelines.
- "Roughly tenfold" was verified in the Milosheska 2022 full text ("retinol is about tenfold less potent").
- Removed the "supplement angle" box (oral vitamin D "supports keratinocyte differentiation", omega-3 "supports barrier during retinisation", collagen "complements"), which had no evidence. Vitamin D and omega-3 are graded limited, and only for acne or UV. It was replaced with a safety box.
- Removed unsupported specifics: "texture changes at 4–8 weeks", "the transition will be much smoother", "most people do very well here", and "tretinoin works faster" (in two FAQs).

### salicylic-acid-vs-benzoyl-peroxide
- Shalita 1989 (30 people, 4-week crossover, only salicylic acid reduced comedones), Yang 2020 BPO Cochrane (120 trials; 50 industry-funded) and Liu 2020: all correct. No change.

### topical-vitamin-c-vs-oral-vitamin-c (largely rewritten)
- **Fabricated-looking attribution removed.** "Research (Telang, 2013) demonstrates topical achieves 20–40x higher skin concentrations". The Telang 2013 full text contains no such figure, and I found no source for it. Removed.
- **Error:** "plasma saturation from oral intake (~200–400 mg daily)". Levine 1996 (the page's own reference) shows the plateau begins around 200 mg and complete saturation is at 1,000 mg/day. Corrected.
- **Verdict change.** The page's own reference, Pullar 2017, says skin vitamin C rises with oral intake only in people below saturation, and that topical application appears *not* to raise skin content when plasma is saturated (citing Nusgens 2001). The old page claimed the opposite ("far more vitamin C into the skin than tablets can"). The page now separates the two questions. Adequate oral intake is essential. Topical serums are the form tested in skin trials (moderate for photoageing). How much a serum adds in well-nourished people is uncertain. Pinnell 2001 (pig skin: pH below 3.5, best absorption at up to 20%) is now cited.

### tretinoin-vs-isotretinoin
- NHS page verified: contraception from at least 1 month before to 1 month after; prescribed by a skin specialist; regular check-ups and blood tests; mental-health side effects.
- MedlinePlus verified: no blood donation during treatment or for 1 month after; never share.
- **Update:** the FDA iPLEDGE page records the modifications implemented on 15 November 2026 (home pregnancy tests allowed during and after treatment at the prescriber's discretion; pre-treatment tests still in a medical setting; 19-day lockout removed). One sentence was added.
- Costa 2018 Cochrane: correct.

### vitamin-c-vs-azelaic-acid
- **Verdict change.** The old page called both "strong options for pigmentation" and led the short answer with vitamin C for "brightening". Vitamin C is *limited* for dark spots; azelaic acid is *moderate* for melasma and dark marks. The short answer now leads with azelaic acid for pigment.
- Removed "work synergistically… stronger brightening than either alone" (no evidence), the claim that azelaic acid is "safe during pregnancy" (now "often considered suitable; ask first"), and invented timelines ("4–8 weeks for brightness", "4–6 weeks for acne").

### Best-for pages
- **blackheads, oily-skin:** "Adapalene… you can buy without a prescription" and "sold over the counter as a 0.1% gel" were true in the US but wrong for the UK (POM). Both pages now say so (sources: FDA, eMC).
- **oily-skin:** "Isotretinoin is the only treatment shown to substantially reduce oil" was overstated. Geissler 2003, the page's own reference, says anti-androgens are the next most effective option in women. Corrected. Geissler 2003 is now described accurately as a small uncontrolled study (11 people; sebum down by up to 64%).
- **large-pores:** the same Geissler clarification.
- **acne-marks:** Dreno 2017 compared the treated side with a *vehicle* side, not an "untreated" side, and was run with Galderma. Corrected, with the real result (scar count stable vs about 25% rise).
- **redness:** "Azelaic acid has the strongest evidence you can start yourself" was misleading: the strong rosacea evidence is for prescription 15% gel and 20% cream (Liu 2006). The short answer, FAQ and `how` note were clarified.
- **fine-lines:** retinal FAQ corrected (see retinal-vs-retinol). "Keep improving for a year or more" softened. The collagen note now mentions Myung 2025.
- **dry-skin:** the collagen note now mentions industry funding.
- **dark-spots:** "Vitamin C adds antioxidant protection under sunscreen" became limited evidence for dark spots. "Mandelic… often better tolerated on darker skin" had no source and was softened.
- Checked and unchanged: Kashetsky 2024 (complete clearance with topicals in 5.4%; partial response in 72%), Kalantari 2022 (PAE: lasers most used; oxymetazoline, tranexamic acid and brimonidine promising), Roh 2006 (60 volunteers; sebum, then male sex and age; ovulation phase), and Hughes 2013 (no detectable increase in ageing with daily sunscreen; 24% less).

---

## Cross-page inconsistencies found (now fixed in my pages)
1. Retinal "less irritating than retinol" appeared on 4 pages; the evidence does not support it.
2. Retinol acne evidence: "Moderate" on retinol-vs-tretinoin vs "Limited" on the retinol ingredient page.
3. Vitamin C for dark spots was presented as strong or better than niacinamide on 2 comparisons, but is graded limited on the ingredient page.
4. Pregnancy wording for BPO and azelaic acid on azelaic-vs-BPO contradicted both ingredient pages.
5. Adapalene OTC status was stated without the UK exception on 3 pages.

## Needs owner decision
1. **Collagen peptides grade** (`content/supplements/collagen-peptides.md`, hydration and elasticity both *moderate*). Myung 2025 found no effect in independent or high-quality trials. I have kept the badge at Moderate on my pages, to stay aligned, and added the caveat. Consider downgrading to limited; this is the supplements audit's call. The fine-lines and dry-skin picks will follow automatically.
2. **Retinol photoageing grade** (*moderate*, citing kafi2007 and milosheska2022). Milosheska 2022 is cited as support but concludes that properly designed trials of cosmetic retinoids are lacking. Kafi 2007 is a single small trial on arms, in people averaging 87. Moderate is defensible (Lau 2024 gives retinol grade A), but the ingredients audit should look at the citation.
3. **Azelaic acid rosacea outcome** is graded strong without naming strength. The OTC 10% product is not what the trials tested. Consider renaming the outcome to "Rosacea bumps and pustules (15–20%)". That needs the best-for `o:` key changed at the same time.
4. **Rosacea protocol** (outside my section; edited only at the coordinator's request). The short answer repeats "Azelaic acid 10–15%… strongest evidence of the options you can start yourself", the same issue fixed on the redness page. It also says brimonidine "can cause rebound redness", while the 2015 Cochrane review found no rebound after stopping in trials (post-marketing reports exist). This is for the protocols audit.
5. **`vanzuuren2011`** is still cited in `content/ingredients/azelaic-acid.md` (ingredients audit). It is superseded by the 2015 update.
6. **Adapalene ingredient page** outcome "Photoageing (fine lines, texture)" cites only milosheska2022. Bagatin 2018 and Kang 2003 are the primary trials; consider adding them.
7. **Best-for picks with no inline citations** (blackheads, fine-lines, redness, dark-spots). Their reference lists now exist for the new claims, but the body has no superscripts. This is stylistic; the owner may want inline cites.

## Coordinator requests handled
- `content/protocols/rosacea.md`: `vanzuuren2011` was replaced with `vanzuuren2015protocols` (Cochrane CD003262.pub5, PMID 25919144, verified). The page cites it only in its reference list. The 2015 review supports the page's treatment claims: high-quality evidence for azelaic acid, ivermectin, brimonidine and doxycycline; moderate for metronidazole. The coordinator will deduplicate the key against the ingredients audit's.
- `mah2021` (sensitive-skin protocol): the 2024 correction (PMID 39702257, full text read) changes only PRISMA record counts, one database name, the abbreviation "MeSH" and one deleted phrase. The protocol's claim ("trials are small and low quality") still holds: 3 RCTs, 151 older adults, low to very-low certainty. No change made.

## Reference metadata problems (not edited; for the reference audits)
- `pavicic2011` and `dong2016pores` have no DOI (Pavicic 2011 is in J Drugs Dermatol, PMID 22052267).
- `kakpovbia2025`: the print year is 2025, but the article was published online in June 2024; the "2025 network meta-analysis" wording on pages is fine.

## New references (all verified in PubMed or by fetching the page)
`vanzuuren2015protocols` (25919144), `bagatin2018` (30105991), `kim2021retinal` (33569865), `fluhr1999` (10473963), `myung2025` (40324552), `fdabha` (FDA BHA page), `fdadifferinotc` (FDA 2016 OTC approval release), `emcdifferin` (eMC SmPC, legal category POM).

## Verification
`/tmp/hugo --quiet -d /tmp/out-acmp` builds clean. `tools/seo_check.py /tmp/out-acmp` reports 0 errors. The one description outside 120–160 characters was there before this audit and is not on one of my pages. Every inline `#ref-N` on my pages is within its page's reference list.

## Decisions made 2026-12-09

1. **Collagen grade:** already resolved (limited) before this pass. Two stale "moderate" labels were found and fixed in `static/js/protocol-generator.js`, `static/js/timeline-tracker.js`, `static/js/routine-builder.js` and `static/js/nutrition-scorer.js`.
2. **Retinol photoageing:** kept moderate; Bellemère 2009 added (see ingredients.md decision 5).
3. **Azelaic acid rosacea outcome:** outcome name kept as "Rosacea (bumps and pustules)" so best-for `o:` keys stay stable; a note on the grade now says the trials used prescription 15% gel and 20% cream and that 10% products have not been tested the same way.
4. **Rosacea protocol:** already resolved (short answer and brimonidine wording checked; no change).
5. **`vanzuuren2011`:** already resolved (no page cites it).
6. **Adapalene photoageing:** now cites `kang2003adapalene` (PMID 12833014, verified: 90 people, 9 months, vehicle-controlled) and `bagatin2018`. Grade kept limited: wrinkles were a retrospective photo assessment in Kang 2003, and Bagatin 2018 is a non-inferiority trial of the 0.3% prescription gel.
7. **Inline citations on best-for pages:** stylistic; left for the owner.
8. **Knock-on grade changes:** salicylic acid (limited) and sunscreen photoageing (moderate) changed badges on glycolic-vs-salicylic, salicylic-vs-BPO and mineral-vs-chemical-sunscreen, and prose on the blackheads, oily-skin and fine-lines pages.
