# Google Search Console indexing queue

A scheduled task works through this list once a day. It requests indexing in Google Search Console
(URL Inspection → Request indexing) for the next pages in **Queue**, skipping any that are already
"URL is on Google", and stops when Google says "Quota exceeded" (about 6 a day for this property)
or after 10 requests. Each run moves the pages it handled from Queue to **Log** and commits with
`[skip ci]` so the site is not rebuilt.

When the queue is empty, the task refills it from the Page indexing report in Search Console
("Discovered – currently not indexed" and "Crawled – currently not indexed"), most useful pages
first: tools and guides, best-for, comparisons, protocols, supplements, ingredients, blog, mix,
teach, then everything else. Legal and contact pages go last.

## Queue
- /supplements/hyaluronic-acid-oral/
- /evidence-scorecard/
- /cost-per-active/
- /how-skin-works/
- /corrections/
- /best-for/
- /blog/exosomes-skincare-hype-check/
- /blog/pdrn-skincare-hype-check/
- /blog/beta-glucan-skincare-hype-check/
- /blog/ectoin-skincare-hype-check/
- /mix/retinol-and-vitamin-c/
- /mix/vitamin-c-and-niacinamide/
- /mix/retinol-and-niacinamide/
- /mix/retinol-and-glycolic-acid/
- /mix/retinol-and-benzoyl-peroxide/
- /mix/retinol-and-salicylic-acid/
- /mix/retinol-and-sunscreen/
- /mix/vitamin-c-and-sunscreen/
- /mix/adapalene-and-benzoyl-peroxide/
- /mix/tretinoin-and-benzoyl-peroxide/
- /mix/retinol-and-azelaic-acid/
- /mix/retinol-and-peptides/
- /mix/retinol-and-ceramides/
- /mix/retinol-and-hyaluronic-acid/
- /mix/vitamin-c-and-glycolic-acid/
- /mix/vitamin-c-and-salicylic-acid/
- /mix/vitamin-c-and-benzoyl-peroxide/
- /mix/vitamin-c-and-vitamin-e/
- /mix/vitamin-c-and-hyaluronic-acid/
- /mix/vitamin-c-and-azelaic-acid/
- /mix/vitamin-c-and-alpha-arbutin/
- /mix/vitamin-c-and-tranexamic-acid/
- /mix/niacinamide-and-azelaic-acid/
- /mix/niacinamide-and-hyaluronic-acid/
- /mix/niacinamide-and-salicylic-acid/
- /mix/niacinamide-and-tranexamic-acid/
- /mix/benzoyl-peroxide-and-azelaic-acid/
- /mix/azelaic-acid-and-salicylic-acid/
- /mix/centella-asiatica-and-retinol/
- /mix/ceramides-and-glycolic-acid/
- /mix/collagen-peptides-and-vitamin-c-oral/
- /mix/isotretinoin-and-vitamin-a/
- /mix/omega-3-and-blood-thinners/
- /mix/vitamin-d-and-magnesium/
- /mix/zinc-and-doxycycline/
- /mix/zinc-and-iron/
- /mix/
- /teach/skin-layers-and-cells/
- /teach/melanin-tanning-and-the-uv-index/
- /teach/ph-of-skincare-products/
- /teach/evidence-or-marketing/
- /teach/curriculum-map/
- /my-routine/
- /skin-diary/
- /ask/
- /contact/
- /privacy/
- /terms/

## Log
Newest first. Format: date · URL · result (requested / already on Google / quota exceeded).

- 2026-12-17 · /supplements/polypodium-leucotomos/ · already on Google
- 2026-12-17 · /supplements/glutathione/ · already on Google
- 2026-12-17 · /supplements/hyaluronic-acid-oral/ · quota exceeded (retry)
- 2026-12-17 · /blog/skincare-for-teens-parents-guide/ · already on Google
- 2026-12-17 · /blog/sunscreen-vitamin-d-paradox/ · requested
- 2026-12-17 · /protocols/seborrheic-dermatitis/ · requested
- 2026-12-17 · /protocols/perioral-dermatitis/ · requested
- 2026-12-17 · /pregnancy-safe-skincare/ · requested
- 2026-12-15 · /pregnancy-safe-skincare/ · quota exceeded (retry)
- 2026-12-15 · /protocols/eczema/ · requested
- 2026-12-15 · /comparisons/retinol-vs-bakuchiol/ · already on Google
- 2026-12-15 · /comparisons/azelaic-acid-vs-niacinamide/ · requested
- 2026-12-15 · /comparisons/salicylic-acid-vs-benzoyl-peroxide/ · already on Google
- 2026-12-15 · /comparisons/adapalene-vs-retinol/ · already on Google
- 2026-12-15 · /best-for/oily-skin/ · requested
- 2026-12-15 · /best-for/fine-lines/ · requested
- 2026-12-15 · /best-for/dry-skin/ · requested
- 2026-12-15 · /best-for/acne-marks/ · requested
- 2026-12-09 · /mix/benzoyl-peroxide-and-salicylic-acid/ · requested
- 2026-12-09 · /blog/retinol-beginners-guide/ · requested (recrawl)
- 2026-12-09 · /best-for/large-pores/ · requested
- 2026-12-09 · /how-this-site-is-made/ · requested
- 2026-12-09 · /skin-quiz/ · requested
- 2026-12-09 · /can-i-mix/ · requested
