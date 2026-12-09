# Reference audit, part B (94 keys), December 2026

Scope: the 94 keys in share B of `data/references.yaml`: 90 PubMed entries and 4 URL entries.
Method: we pulled every PMID from PubMed (E-utilities efetch XML) and compared the title, every listed author, the journal (ISO abbreviation), the year, the DOI and the publication types. We checked the CommentsCorrections links for Retraction, Erratum, Update and Expression of Concern. We also searched PubMed for newer versions of each Cochrane review (by CD number). Where an entry's `type` was not backed by a PubMed publication type, we read the abstract. We fetched each URL entry to confirm it loads.

**Summary:** 87 OK · 2 fixed (both also flagged) · 7 flagged in total (1 major, 2 type changes, 4 minor errata) · 0 unverified.
No retractions or expressions of concern. Every PMID resolves to the paper the entry describes. Every title, author list, journal, year and DOI matches PubMed.

## Needs attention

### Major
- **`vanzuuren2011`**: *Interventions for rosacea* (Cochrane CD003262.pub4) is a **superseded Cochrane review**. PubMed links "Update in": van Zuuren EJ et al., Cochrane Database Syst Rev 2015;(4):CD003262, doi:10.1002/14651858.CD003262.pub5, PMID 25919144. That 2015 version has no further update in PubMed. The claims should be checked against the 2015 version, and the citation may need to change to it, which needs a new key. Cited by:
  - `content/ingredients/azelaic-acid.md` (rosacea outcome, line 36 `refs`, and the references list)
  - `content/protocols/rosacea.md` (references list)

### Study type changed (affects the evidence snapshot rank)
- **`wang2023txa`**: type changed from `Review` to `Meta-Analysis`. PubMed indexes the paper as Network Meta-Analysis, and the title says so too. The strongest-study-type snapshot can go up from "Systematic review" to "Meta-analysis". Cited by: `content/ingredients/tranexamic-acid.md` and `layouts/partials/explainers/melanin-pathway.html`.
- **`weisshaar2019`**: type changed from `Guideline` to `Practice Guideline`, which is PubMed's publication type and the site's top-ranked label. Cited by: `layouts/partials/explainers/itch-scratch.html`.

### Corrections (errata) – minor; claim auditors should check that any quoted figures match the corrected versions
- **`mah2021`**: Erratum in BMC Complement Med Ther 2024;24:418 (PMID 39702257). It corrects PRISMA flow counts, the database name and some wording. The pooled results are not reported as changed. Cited by: `content/protocols/sensitive-skin.md`, `content/supplements/magnesium.md`.
- **`matta2020`**: Erratum in JAMA 2020;323(11):1098 (PMID 32181830), "Errors in Table 1, Figure 3, and Results Section". Cited by: `content/comparisons/mineral-vs-chemical-sunscreen.md`.
- **`reynolds2024`**: Erratum in J Am Acad Dermatol 2026;95(1):347 (PMID 41999378). We did not verify what the correction changes. Cited by 34 files: content/best-for/acne-marks.md; content/blog/{best-supplements-for-acne, how-to-build-skincare-routine, skincare-for-teens-parents-guide, what-not-to-mix-skincare}.md; content/comparisons/{adapalene-vs-retinol, adapalene-vs-tretinoin, azelaic-acid-vs-benzoyl-peroxide, azelaic-acid-vs-niacinamide, glycolic-acid-vs-salicylic-acid, retinol-vs-tretinoin, salicylic-acid-vs-benzoyl-peroxide, tretinoin-vs-isotretinoin}.md; content/ingredients/{adapalene, azelaic-acid, benzoyl-peroxide, niacinamide, salicylic-acid, tretinoin}.md; content/mix/{adapalene-and-benzoyl-peroxide, benzoyl-peroxide-and-azelaic-acid, benzoyl-peroxide-and-salicylic-acid, retinol-and-benzoyl-peroxide, tretinoin-and-benzoyl-peroxide, vitamin-c-and-benzoyl-peroxide, zinc-and-doxycycline}.md; content/protocols/acne.md; content/supplements/zinc.md; layouts/partials/explainers/{acne-pathway, exfoliation, results-timeline, retinoid-pathway}.html.
- **`weiss1988`**: two errata, JAMA 1988;259(22):3274 and 1988;260(7):926. We did not verify what they change. Cited by: content/blog/retinol-vs-tretinoin-guide.md; content/comparisons/{adapalene-vs-tretinoin, retinol-vs-tretinoin, tretinoin-vs-isotretinoin}.md; content/ingredients/tretinoin.md; content/protocols/anti-ageing.md; layouts/partials/explainers/{photoageing, results-timeline, retinoid-pathway}.html.

### Notes for claim auditors (no action on metadata)
- `tanew2012` (`content/supplements/polypodium-leucotomos.md`): the abstract describes "an open, uncontrolled bicenter study". Any claim it supports should not be presented as controlled evidence.
- `lippman2009` (`content/supplements/selenium.md`): this is the original SELECT report. The later follow-up (Klein EA et al., JAMA 2011) reported a higher prostate-cancer risk with vitamin E. PubMed does not link it as a formal update.
- `surjana2012` (`content/supplements/nicotinamide.md`): published as a research letter. PubMed indexes it as Phase II RCTs.
- `sidbury2023` (`content/protocols/eczema.md`, `itch-scratch.html`) and `michaelsson1977` (`content/supplements/zinc.md`): their type labels (`Guideline`, `Double-blind trial`) are not in the rank list in `layouts/partials/snapshot.html`, so they rank as "individual studies". We left both unchanged. PubMed indexes sidbury2023 as Systematic Review, not Practice Guideline, and michaelsson1977 as Randomized Controlled Trial. The owner may want to standardise these labels.

## All keys

| Key | Identifier | Type (after audit) | Status |
|---|---|---|---|
| `lippman2009` | PMID 19066370 | Clinical Trial, Phase III | OK (note: SELECT later follow-up, Klein 2011 JAMA, reported higher prostate cancer risk with vitamin E; not a formal update link) |
| `liu2006` | PMID 16924055 | Systematic Review | OK |
| `liu2020cochrane` | PMID 32356369 | Meta-Analysis | OK |
| `ly2023` | PMID 36447117 | Review | OK |
| `lyons2021` | PMID 32335182 | Review | OK |
| `mack2018` | PMID 30471983 | Review | OK |
| `mah2021` | PMID 33865376 | Meta-Analysis | FLAG (minor): Erratum in BMC Complement Med Ther 2024;24:418 (PMID 39702257) - PRISMA counts/wording corrected |
| `makrgeorgou2018` | PMID 30480774 | Meta-Analysis | OK |
| `mambwe2025` | PMID 39128883 | Review | OK |
| `martin1998` | PMID 9990414 | - | OK |
| `matta2020` | PMID 31961417 | Randomized Controlled Trial | FLAG (minor): Erratum in JAMA 2020;323(11):1098 (PMID 32181830) - errors in Table 1, Figure 3 and Results |
| `mattozzi2016` | PMID 26971536 | Review | OK |
| `mavranezouli2022` | PMID 35789996 | Systematic Review | OK |
| `mckesey2020` | PMID 31802394 | Systematic Review | OK |
| `medlineplusisotretinoin` | url | Patient information | OK (URL live: "Isotretinoin: MedlinePlus Drug Information"; page last revised 2018) |
| `meixiong2022` | PMID 35373155 | Systematic Review | OK (PubMed pub type Review, but abstract describes a systematic review) |
| `melhus1998` | PMID 9841582 | - | OK |
| `michaelsson1977` | PMID 145237 | Double-blind trial | OK (note: PubMed indexes as Randomized Controlled Trial; label "Double-blind trial" is outside the snapshot rank list, left unchanged) |
| `middelkamphup2004` | PMID 15583582 | Clinical Trial | OK |
| `middelkamphup2007` | PMID 17659004 | Randomized Controlled Trial | OK |
| `millikan2001` | PMID 11843229 | Review | OK |
| `milosheska2022` | PMID 36220974 | Review | OK |
| `mokos2015` | PMID 26415314 | Review | OK |
| `mukherjee2006` | PMID 18046911 | Review | OK |
| `murad2016` | PMID 27339128 | - | OK |
| `murase2014` | PMID 24528911 | Review | OK |
| `nahm2025` | PMID 40533901 | Review | OK |
| `natarelli2025` | PMID 39804624 | Systematic Review | OK |
| `neale2019` | PMID 30945275 | Systematic Review | OK |
| `nestor2015` | PMID 25741399 | Randomized Controlled Trial | OK (RCT confirmed from abstract; PubMed has no RCT pub type) |
| `nhsisotretinoin` | url | Patient information | OK (URL live: "Isotretinoin: a medicine for severe acne - NHS") |
| `nielsen2010` | PMID 21199787 | Randomized Controlled Trial | OK |
| `odsbiotin` | url | Fact sheet | OK (URL live: NIH ODS biotin fact sheet for health professionals) |
| `odszinc` | url | Fact sheet | OK (URL live: NIH ODS "Zinc - Health Professional Fact Sheet") |
| `oe2017` | PMID 28761365 | Randomized Controlled Trial | OK (randomised, placebo-controlled per abstract) |
| `okokon2015` | PMID 25933684 | Systematic Review | OK |
| `oyetakinwhite2015` | PMID 25266053 | - | OK |
| `palmer2006` | PMID 16550169 | - | OK |
| `patel2017` | PMID 28879195 | Review | OK |
| `patel2022` | PMID 35433115 | Review | OK |
| `pavicic2011` | PMID 22052267 | Randomized Controlled Trial | OK |
| `penttila1975` | PMID 786686 | - | OK |
| `petersen2014` | PMID 24313722 | Review | OK |
| `pinnell2001` | PMID 11207686 | - | OK |
| `piquerocasals2021` | PMID 34596890 | Review | OK |
| `poelhekken2026` | PMID 42116932 | Survey | OK (cross-sectional survey per abstract) |
| `polaskey2024` | PMID 38958996 | Systematic Review | OK |
| `proksch2014` | PMID 23949208 | Randomized Controlled Trial | OK |
| `pullar2017` | PMID 28805671 | Review | OK |
| `putra2022` | PMID 35309882 | Review | OK |
| `rajkumar2023` | PMID 37717558 | Review | OK |
| `rau2024` | PMID 38453786 | Review | OK |
| `rayman2012` | PMID 22381456 | Review | OK |
| `reynolds2024` | PMID 38300170 | Practice Guideline | FLAG (minor): Erratum in J Am Acad Dermatol 2026;95(1):347 (PMID 41999378); content of correction unverified |
| `rhodes2003` | PMID 12771037 | Randomized Controlled Trial | OK |
| `richie2015` | PMID 24791752 | Randomized Controlled Trial | OK |
| `roh2006` | PMID 17034515 | - | OK |
| `ross2011` | PMID 21118827 | - | OK |
| `rothman1995` | PMID 7477116 | - | OK |
| `ruikchuchit2024` | PMID 38957412 | Randomized Controlled Trial | OK (randomised double-blind per title/abstract) |
| `sarkar2025` | PMID 39444151 | Systematic Review | OK |
| `schaller2020` | PMID 31392722 | - | OK |
| `shalita1989` | PMID 2525420 | Comparative Study | OK |
| `shields2023` | PMID 37878272 | Systematic Review | OK |
| `shoulders2009` | PMID 19344236 | Review | OK |
| `sidbury2023` | PMID 36641009 | Guideline | OK (note: type "Guideline" is outside the snapshot rank list; PubMed indexes it as Systematic Review, not Practice Guideline, so left unchanged) |
| `sitohang2021` | PMID 33538106 | Systematic Review | OK |
| `soleymani2017` | PMID 28628687 | Review | OK |
| `sonthalia2016` | PMID 27088927 | Review | OK |
| `sorg2006` | PMID 17014484 | Review | OK |
| `surjana2012` | PMID 22297641 | Randomized Controlled Trial | OK (note: published as a research letter; PubMed: Phase II RCT) |
| `tanew2012` | PMID 21696853 | - | OK (note: open, uncontrolled bicentre study per abstract; no type field) |
| `tang2018` | PMID 29642579 | Review | OK |
| `telang2013` | PMID 23741676 | - | OK |
| `thiboutot2020` | PMID 32035944 | Review | OK |
| `thompson2021` | PMID 32360756 | Review | OK |
| `tominaga2012` | PMID 22428137 | Randomized Controlled Trial | OK |
| `uitto2008` | PMID 18404866 | Review | OK |
| `vanscott1984` | PMID 6096420 | - | OK |
| `vansmeden2016` | PMID 26844894 | Review | OK |
| `vanzuuren2011` | PMID 21412882 | Meta-Analysis | FLAG: superseded Cochrane review - PubMed "Update in" CD003262.pub5 (van Zuuren 2015, PMID 25919144) |
| `vanzuuren2017` | PMID 28166390 | Systematic Review | OK |
| `wang2021vitd` | PMID 33690970 | Meta-Analysis | OK |
| `wang2023txa` | PMID 36332095 | Meta-Analysis | fixed: type Review -> Meta-Analysis (PubMed: Network Meta-Analysis). FLAG: raises strongest-study-type snapshot |
| `weinstein1965` | PMID 5837896 | - | OK |
| `weiss1988` | PMID 3336176 | Randomized Controlled Trial | FLAG (minor): two errata (JAMA 1988;259(22):3274 and 260(7):926); content unverified |
| `weisshaar2019` | PMID 30931482 | Practice Guideline | fixed: type Guideline -> Practice Guideline (PubMed pub type). FLAG: raises study-type rank |
| `weschawalit2017` | PMID 28490897 | Randomized Controlled Trial | OK (randomised double-blind placebo-controlled per abstract) |
| `whittaker1998` | PMID 9701159 | Review | OK |
| `yang2020bpo` | PMID 32175593 | Systematic Review | OK |
| `ye2026pdrn` | PMID 42430369 | - | OK (title uses "beta" for PubMed "β") |
| `yee2020` | PMID 32860489 | Meta-Analysis | OK |
| `zhou2021` | PMID 34578794 | Meta-Analysis | OK |
| `zundell2025` | PMID 40196953 | Systematic Review | OK |

## Decisions made 2026-12-09

1. **`sidbury2023`:** type `Guideline` → `Practice Guideline`. It is the AAD "Guidelines of care" series (GRADE recommendations), labelled the same way as `reynolds2024`, so the snapshot ranks it as a clinical guideline.
2. **`michaelsson1977`:** type `Double-blind trial` → `Randomized Controlled Trial`, matching PubMed (PMID 145237, verified).
3. **`reynolds2024` erratum (PMID 41999378):** PubMed has no abstract for the correction, so its content is still unknown. Left for the owner to check the full text.
4. **`weiss1988` errata:** not checked (need full text); left for the owner.
