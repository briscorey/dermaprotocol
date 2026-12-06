# SEO audit: titles, descriptions, structured data (December 2026)

Generated with `tools/seo_check.py` against a local build. Re-run any time:

```bash
hugo --quiet -d /tmp/out && python3 tools/seo_check.py /tmp/out --lengths
```

Targets: `<title>` 60 characters or fewer (Bing and Google cut longer ones), meta description
120–160 characters. Only indexable pages are counted (tag pages and the 404 are `noindex`).

## Round 1 summary

| | Before | After |
|---|---|---|
| Indexable pages | 137 | 137 |
| Titles over 60 characters | 30 | 8 |
| Descriptions outside 120–160 | 58 | 48 |
| JSON-LD blocks that fail to parse or miss required fields | 190 (every MedicalWebPage lacked `headline` and `datePublished`) | 0 |
| Sitemap URLs without `<lastmod>` | 14 | 0 |
| Canonical tag problems | 0 | 0 |
| `<img>` without `alt` | 0 | 0 |

## What was wrong and what changed

1. **`hugo.toml` bug: git dates were silently off.** `enableGitInfo`, `enableRobotsTXT` and
   `summaryLength` sat *below* `[pagination]`, so TOML read them as pagination settings (robots.txt still built, via `[outputs]`). Lastmod therefore
   came from the front-matter `date` (often March 2026), and pages without a `date` (About, Methodology,
   the tools) had no `<lastmod>` at all. They are now top-level; `lastmod` comes from the last git commit
   unless a page sets `lastmod:` explicitly.
2. **Title template.** The brand suffix " — DermaProtocol" (16 characters) was added to any title up to
   50 characters, producing 61–66 character titles. It is now added only when the result stays within 60.
   That alone fixed 15 titles.
3. **Front matter fixed on 16 pages** (worst offenders; meaning unchanged):
   - `seo_title` shortened or added: sunscreen and vitamin D, anti-ageing protocol, retinol vs tretinoin
     guide, corrections log, retinol for beginners, tranexamic acid, pregnancy-safe skincare.
   - New `seo_description` (meta only; the visible description on the page is untouched): routine
     builder, pregnancy-safe skincare, ingredients index, vitamin C vs azelaic acid, and six "Can I mix"
     pages (niacinamide + azelaic acid, centella + retinol, ceramides + glycolic acid,
     niacinamide + hyaluronic acid, glycolic + salicylic acid, niacinamide + salicylic acid).
   - `seo_description` is a new optional field: `baseof.html` uses it for the meta description, Open Graph,
     Twitter and JSON-LD, falling back to `description`.

## Round 2 (seo-next): every description in range, titles down to 3

| | Before round 2 | After round 2 |
|---|---|---|
| Indexable pages | 155 | 155 |
| Titles over 60 characters | 22 | 3 |
| Descriptions outside 120–160 | 49 | 0 |
| Descriptions cut off mid-sentence with "…" by the template | 24 | 0 |
| Hard errors (JSON-LD, canonical, sitemap) | 0 | 0 |

What changed:

1. **"Can I mix" pages (38).** Each has a `seo_description` (120–160 characters): the verdict plus the
   one-line how-to (for example "vitamin C in the morning, glycolic acid 2–3 nights a week"), taken only
   from that page's own short answer and how-to steps. Generator artefacts in titles fixed:
   "Benzoyl peroxide" → "Benzoyl Peroxide", "Salicylic acid" → "Salicylic Acid" and so on, in `title`
   and `seo_title`. The ingredient chips (`a_name`, `b_name`) keep sentence case, as before.
2. **Retinol vs tretinoin cannibalisation.** `/blog/retinol-vs-tretinoin-guide/` is now explicitly the
   beginner's guide ("Starting a Retinoid: Retinol or Tretinoin? A Beginner's Guide"), with a callout near
   the top linking to the comparison's side-by-side evidence table. `/comparisons/retinol-vs-tretinoin/`
   keeps the head query and links back to the guide for first-time users. URLs and medical content unchanged.
3. **Titles.** `seo_title` shortened on 19 pages (teach lessons, best-for, biotin, glutathione, Polypodium,
   retinal, scorecard, two protocols, three comparisons). Wording kept; mostly "and" → "&" or a dropped filler.
4. **Descriptions.** `seo_description` added to 58 other pages (meta only; the visible intro is untouched),
   each built from the page's own summary or short answer. The home page uses the updated
   `params.description` in `hugo.toml`.
5. **Template fix.** `baseof.html` measured titles and descriptions with `len`, which counts **bytes**,
   so a description with an en dash or "…" could be cut short although it was under 160 characters.
   It now uses `strings.RuneCount`.

### Titles still over 60 characters (on purpose)

| Length | Page | Why |
|---|---|---|
| 63 | `/ingredients/tretinoin/` | Already wins Bing traffic: leave alone |
| 62 | `/blog/best-supplements-for-acne/` | Already wins Bing traffic: leave alone |
| 62 | `/ingredient-decoder/` | Every word is a search term ("skincare ingredient checker", pregnancy, fungal acne, fragrance); any shorter version drops one. Bing shows about 70 characters |

### Machine-readable files (new)

- `/llms.txt` (`layouts/index.llmstxt.txt`, output format `LLMSTXT`): site summary, the five evidence
  grades with a link to `/methodology/`, then every ingredient, supplement, comparison, protocol, best-for
  and teach page with its URL and short answer (ingredients and supplements also list their graded outcomes).
- `/evidence-grades.csv` and `/evidence-grades.json` (`layouts/index.gradescsv.csv`,
  `index.gradesjson.json`): one row per graded outcome (`item,type,outcome,grade,url`), from the same
  `evidence:` front matter as the grade chips and `/evidence-scorecard/evidence-scorecard.csv`
  (which also lists sources).
- All three are home-page output formats, not pages, so they never enter `sitemap.xml`. Linked from the
  "Open Data" section at the end of `/methodology/`.

## Round 1 (before round 2): titles and descriptions left over

The tables below are the state after round 1, kept for history. All of the descriptions and all but
three of the titles were fixed in round 2.

### Titles over 60 characters after round 1

Left alone on purpose: tretinoin and best supplements for acne are among the pages that already win
Bing traffic, and the rest are only 1–3 characters over (Bing shows about 70).

| Length | Page | Title |
|---|---|---|
| 63 | `/ingredients/tretinoin/` | Tretinoin: What It Is, Is It a Retinol, Strengths, Side Effects |
| 62 | `/blog/best-supplements-for-acne/` | The Best Supplements for Acne: What the Evidence Actually Says |
| 62 | `/evidence-scorecard/` | Skincare and Supplement Evidence Scorecard: Every Claim Graded |
| 62 | `/ingredient-decoder/` | Skincare Ingredient Checker: Pregnancy, Fungal Acne, Fragrance |
| 62 | `/ingredients/retinal/` | Retinal (Retinaldehyde) for Skin: Benefits, Strength, Evidence |
| 62 | `/protocols/pigmentation/` | Pigmentation Protocol: How to Treat Dark Spots and Uneven Tone |
| 61 | `/best-for/` | Skincare Ingredient Finder: Best Ingredients for Your Concern |
| 61 | `/protocols/sensitive-skin/` | Sensitive Skin Protocol: Low-Irritation Routine & Ingredients |

### Descriptions outside 120–160 characters after round 1

Most are 85–120 characters: not wrong, just leaving space unused. Search engines often rewrite short
descriptions from the page text. Fix these by adding `seo_description:` (preferred, so the visible
intro stays as written) or by editing `description:`. On "Can I mix" pages the description repeats
`short_answer`, so a longer `seo_description` can add the how-to in one sentence.

| Length | Page | Description |
|---|---|---|
| 66 | `/terms/` | The terms for using DermaProtocol's content and interactive tools. |
| 70 | `/contact/` | How to contact DermaProtocol, report an error or suggest a correction. |
| 84 | `/protocols/barrier-repair/` | Stinging, tight, shiny or suddenly sensitive skin after too many acids or retinoids? |
| 85 | `/mix/niacinamide-and-tranexamic-acid/` | Yes. Both are gentle options for dark spots and melasma, and they are often combined. |
| 86 | `/ingredients/vitamin-c/` | A potent antioxidant for brightening, photoprotection support, and collagen synthesis. |
| 86 | `/stack-checker/` | Check your skincare and supplement stack for overlap, irritation risk, and redundancy. |
| 87 | `/privacy/` | What information DermaProtocol collects (very little), how it is used, and your rights. |
| 88 | `/mix/vitamin-c-and-tranexamic-acid/` | Yes. Tranexamic acid is gentle and pairs well with vitamin C for dark spots and melasma. |
| 91 | `/blog/` | In-depth articles on skincare science, supplement research, and evidence-based skin health. |
| 91 | `/ingredients/niacinamide/` | A versatile, well-tolerated active used for oil control, barrier support, and pigmentation. |
| 94 | `/comparisons/retinol-vs-tretinoin/` | OTC versus prescription retinoid. When to start with retinol and when to step up to tretinoin. |
| 94 | `/mix/vitamin-c-and-hyaluronic-acid/` | Yes. Hyaluronic acid is a gentle hydrator that goes with almost anything, including vitamin C. |
| 95 | `/methodology/` | How DermaProtocol evaluates evidence, grades ingredients, and maintains editorial independence. |
| 95 | `/mix/vitamin-c-and-glycolic-acid/` | Better at different times: vitamin C in the morning, glycolic acid at night a few times a week. |
| 95 | `/mix/vitamin-d-and-magnesium/` | Yes. They can be taken together; there is no known problem with combining them at normal doses. |
| 96 | `/blog/sunscreen-vitamin-d-paradox/` | Sunscreen blocks vitamin D production in the lab, but real-world studies tell a different story. |
| 96 | `/ingredients/azelaic-acid/` | An underrated multi-tasker for acne, pigmentation, and rosacea with a favourable safety profile. |
| 97 | `/mix/collagen-peptides-and-vitamin-c-oral/` | Yes. Vitamin C is needed to make collagen, so it makes sense to get enough while taking collagen. |
| 97 | `/mix/vitamin-c-and-alpha-arbutin/` | Yes. Alpha arbutin and vitamin C are both gentle brighteners and can be used in the same routine. |
| 98 | `/about/` | Practical, conservative, evidence-aware decision support for skincare, supplements, and nutrition. |
| 98 | `/ingredients/ceramides/` | The essential lipids that hold your skin barrier together. Not an active — a structural necessity. |
| 98 | `/mix/vitamin-c-and-azelaic-acid/` | Yes, for most people. If you get stinging, use vitamin C in the morning and azelaic acid at night. |
| 100 | `/protocols/general-maintenance/` | A simple, well-rounded baseline for healthy skin. If you do not have a specific concern, start here. |
| 100 | `/protocols/sensitive-skin/` | A minimal, low-irritation approach for reactive skin. Fewer products, gentler actives, and patience. |
| 101 | `/comparisons/retinal-vs-retinol/` | Two popular over-the-counter retinoids. How do they compare for efficacy, tolerance, and ease of use? |
| 101 | `/protocols/pigmentation/` | A structured approach to addressing dark spots, uneven tone, and post-inflammatory hyperpigmentation. |
| 102 | `/ingredients/benzoyl-peroxide/` | The most effective OTC antibacterial for acne. Kills C. acnes without promoting antibiotic resistance. |
| 103 | `/ingredients/salicylic-acid/` | The oil-soluble exfoliant that penetrates pores. First-line OTC treatment for blackheads and oily skin. |
| 104 | `/comparisons/oral-collagen-vs-topical-collagen/` | They share a name but work completely differently. Understanding which one actually reaches your dermis. |
| 105 | `/mix/isotretinoin-and-vitamin-a/` | Don't combine them. Isotretinoin is a form of vitamin A, and extra vitamin A raises the risk of toxicity. |
| 106 | `/mix/retinol-and-salicylic-acid/` | Yes, but on different nights, or salicylic acid as a short-contact morning cleanser with retinol at night. |
| 109 | `/` | Practical decision support for skincare, supplements, and nutrition. Build smarter routines without the hype. |
| 110 | `/supplements/nicotinamide/` | Oral niacinamide for UV damage prevention, skin cancer risk reduction, and systemic anti-inflammatory support. |
| 111 | `/mix/azelaic-acid-and-salicylic-acid/` | Yes, with care. Azelaic acid is gentle; add salicylic acid a few times a week if you need help with blackheads. |
| 111 | `/supplements/zinc/` | An essential mineral for wound healing, immune function, and acne management. Often deficient in acne patients. |
| 112 | `/ingredients/hyaluronic-acid/` | A powerful humectant that draws water into the skin. Universally tolerated, but the source of hydration matters. |
| 113 | `/mix/retinol-and-sunscreen/` | Yes, and you should. Retinol makes skin more sensitive to the sun, so use SPF 30+ every morning while you use it. |
| 113 | `/mix/vitamin-c-and-vitamin-e/` | Yes. Vitamin C and vitamin E work well together, which is why many serums combine them (often with ferulic acid). |
| 113 | `/supplements/vitamin-c-oral/` | A collagen synthesis cofactor and systemic antioxidant. Essential for skin, but most people get enough from diet. |
| 114 | `/corrections/` | A public, dated list of every correction to a fact, figure or evidence grade on DermaProtocol, and why it changed. |
| 114 | `/ingredients/tretinoin/` | The gold-standard prescription retinoid. The most extensively studied topical for wrinkles, photoageing, and acne. |
| 115 | `/ingredients/sunscreen/` | The single highest-impact step in any skincare routine. No active ingredient outperforms consistent sun protection. |
| 115 | `/mix/retinol-and-niacinamide/` | Yes. Niacinamide is gentle and pairs well with retinol in the same routine, and many products already contain both. |
| 115 | `/protocols/` | Step-by-step skincare routines for acne, pigmentation, ageing, rosacea and sensitive skin, built from the evidence. |
| 116 | `/comparisons/glycolic-acid-vs-salicylic-acid/` | The two most popular chemical exfoliants. One works on the surface, the other works inside pores. Which do you need? |
| 118 | `/ingredients/mandelic-acid/` | The gentlest AHA. Ideal for sensitive skin, darker skin tones, and those prone to post-inflammatory hyperpigmentation. |
| 118 | `/meal-guide/` | Select your skin concern, get a complete day of meals optimised for that concern with nutrient breakdown and evidence. |
| 119 | `/ingredients/glycolic-acid/` | The smallest and most penetrating AHA. Effective for texture, pigmentation, and signs of ageing — but requires respect. |

## Titles that were over 60 before this change

| Length | Page | Title (before) |
|---|---|---|
| 66 | `/blog/sunscreen-vitamin-d-paradox/` | Does Sunscreen Cause Vitamin D Deficiency? What the Evidence Shows |
| 66 | `/ingredients/mandelic-acid/` | Mandelic Acid: The Gentlest AHA for Sensitive Skin — DermaProtocol |
| 66 | `/protocols/anti-ageing/` | Anti-Ageing Protocol: Retinoids, Collagen & Evidence-Based Routine |
| 66 | `/supplements/selenium/` | Selenium for Skin: Antioxidant Protection & Dosing — DermaProtocol |
| 65 | `/blog/retinol-vs-tretinoin-guide/` | Retinol vs Tretinoin: Everything You Need to Know Before Choosing |
| 65 | `/corrections/` | Corrections Log: Every Change to DermaProtocol's Facts and Grades |
| 64 | `/blog/beta-glucan-skincare-hype-check/` | Beta-Glucan Skincare: Does It Work? (Hype Check) — DermaProtocol |
| 64 | `/blog/retinol-beginners-guide/` | Retinol for Beginners: How to Start Without Destroying Your Skin |
| 64 | `/comparisons/azelaic-acid-vs-benzoyl-peroxide/` | Azelaic Acid vs Benzoyl Peroxide: Best for Acne? — DermaProtocol |
| 64 | `/comparisons/hyaluronic-acid-vs-ceramides/` | Hyaluronic Acid vs Ceramides: Which Do You Need? — DermaProtocol |
| 64 | `/ingredients/tranexamic-acid/` | Tranexamic Acid for Melasma: Creams vs Tablets, and the Evidence |
| 64 | `/mix/benzoyl-peroxide-and-salicylic-acid/` | Can You Mix Benzoyl peroxide and Salicylic acid? — DermaProtocol |
| 64 | `/routine-builder/` | Skincare Routine Builder: AM/PM Protocol by Goal — DermaProtocol |
| 63 | `/blog/skincare-for-teens-parents-guide/` | Skincare for Teens and Tweens: A Parent's Guide — DermaProtocol |
| 63 | `/comparisons/oral-collagen-vs-topical-collagen/` | Oral vs Topical Collagen: Which Actually Works? — DermaProtocol |
| 63 | `/ingredients/retinol/` | Retinol for Skin: Complete Evidence-Based Guide — DermaProtocol |
| 63 | `/ingredients/tretinoin/` | Tretinoin: What It Is, Is It a Retinol, Strengths, Side Effects |
| 63 | `/pregnancy-safe-skincare/` | Pregnancy-Safe Skincare: Which Ingredients to Avoid (Full List) |
| 63 | `/timeline-tracker/` | How Long Until Skincare Works? Results Timeline — DermaProtocol |
| 62 | `/about/` | About Corey Zocchi and How DermaProtocol Works — DermaProtocol |
| 62 | `/blog/best-supplements-for-acne/` | The Best Supplements for Acne: What the Evidence Actually Says |
| 62 | `/evidence-scorecard/` | Skincare and Supplement Evidence Scorecard: Every Claim Graded |
| 62 | `/ingredient-decoder/` | Skincare Ingredient Checker: Pregnancy, Fungal Acne, Fragrance |
| 62 | `/ingredients/retinal/` | Retinal (Retinaldehyde) for Skin: Benefits, Strength, Evidence |
| 62 | `/mix/benzoyl-peroxide-and-azelaic-acid/` | Can You Mix Benzoyl peroxide and Azelaic acid? — DermaProtocol |
| 62 | `/protocols/pigmentation/` | Pigmentation Protocol: How to Treat Dark Spots and Uneven Tone |
| 61 | `/best-for/` | Skincare Ingredient Finder: Best Ingredients for Your Concern |
| 61 | `/contact/` | Contact DermaProtocol and Report a Correction — DermaProtocol |
| 61 | `/mix/glycolic-acid-and-salicylic-acid/` | Can You Mix Glycolic acid and Salicylic acid? — DermaProtocol |
| 61 | `/protocols/sensitive-skin/` | Sensitive Skin Protocol: Low-Irritation Routine & Ingredients |

## Structured data (per page type)

| Page type | JSON-LD |
|---|---|
| Home | `WebSite` (publisher `Organization` with logo) |
| Ingredient, supplement, comparison, protocol, best-for, mix | `MedicalWebPage` with `headline`, `datePublished` (front-matter `date`), `dateModified` (git), `lastReviewed` (front-matter `reviewed`, when set), author `Person`, publisher `Organization`, citations; `reviewedBy` only when a real reviewer has signed off; `FAQPage` when `faq` exists; `BreadcrumbList`; `ItemList` on best-for |
| Blog | `Article` with the same author/publisher/dates; `FAQPage`; `BreadcrumbList` |
| Section indexes | `CollectionPage` + `BreadcrumbList` |
| About | `AboutPage`; other plain pages `WebPage`; tools `WebApplication` |

No ratings, reviews or reviewers are invented. The visible breadcrumbs and the `BreadcrumbList` come
from the same partial (`layouts/partials/crumbs.html`), so they always match.

## Other checks

- **Sitemap** (`layouts/_default/sitemap.xml`): every URL has `<lastmod>`; tag pages, the 404 and the
  `/pages/` section index are excluded; no `noindex` page is listed.
- **Canonicals**: exactly one per page, absolute, self-referencing.
- **Images**: every `<img>` has `alt`.
- **Keyword overlap (fixed in round 2)**: `/comparisons/retinol-vs-tretinoin/` and `/blog/retinol-vs-tretinoin-guide/`
  targeted the same query. The blog post is now the beginner's guide and the two link to each other.
