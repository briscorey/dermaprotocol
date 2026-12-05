# DermaProtocol

Source for [dermaprotocol.org](https://dermaprotocol.org): evidence-graded decision support for skincare ingredients, oral supplements and nutrition. Built with [Hugo](https://gohugo.io/) (0.147.x, extended).

## Local preview

```bash
hugo server
# open http://localhost:1313
```

## Structure

```
hugo.toml               Site config (author_name, contact_email, home_title)
content/
  ingredients/          Topical ingredient profiles
  supplements/          Oral supplement profiles
  protocols/            Goal-based routines
  comparisons/          Head-to-head comparisons
  blog/                 Articles
  pages/                About, methodology, contact, privacy, terms, tool pages
data/references.yaml    Every cited paper (authors, year, title, journal, DOI, PubMed ID)
layouts/                Templates and partials
static/js/              Interactive tools (all run in the browser; nothing is sent anywhere)
static/fonts/           Self-hosted fonts (no Google Fonts requests)
```

## Evidence and references

Ingredient and supplement pages grade evidence **per outcome**, in front matter:

```yaml
reviewed: 2026-12-03          # only change when the evidence has actually been re-checked
evidence:
  - outcome: "Acne"
    grade: strong             # strong | moderate | limited | emerging | against
    note: "Optional caveat shown under the outcome"
    refs: [reynolds2024]
references: [reynolds2024, ...]   # numbered list at the bottom of the page
safety:
  pregnancy: "..."
  medications: "..."
  conditions: "..."
  stop_if: "..."
  see_a_doctor: "..."
```

- Each key in `refs` / `references` must exist in `data/references.yaml`. The build fails with a clear error if a key is missing or cited but not listed.
- Add new papers to `data/references.yaml` with a DOI or PubMed ID so readers can check them.
- `evidence_strength` should match the best-supported outcome; the hero bar shows it.
- Pages without `reviewed` show "Last updated" (from git) instead of "Evidence last reviewed".

## Deploy

Pushing to `main` triggers the hosting build (`hugo --minify`, output in `public/`).

## Design system v3 and growth features (December 2026)

- **Colour carries meaning.** Evidence grades, ingredient families and compatibility verdicts each have one colour, used everywhere (`assets/css/v3.css`). Colour is always paired with a word or icon.
- **Ingredient families, key facts and molecules** live in `data/meta.yaml`. Molecule drawings (`assets/molecules/*.svg`) were generated from PubChem structures with RDKit (`scripts` not included; rerun if you add an ingredient).
- **"Can I mix…?" pages** are in `content/mix/` (template `layouts/mix/`). Each has a verdict (`together`, `separate`, `check`, `avoid`), steps, reasons, warnings, FAQs and references.
- **Evidence Scorecard** (`/evidence-scorecard/`) is built from every page's `evidence:` front matter, with a CSV download.
- **Share images** are generated at build time by `layouts/partials/og-image.html` from the backgrounds in `assets/og/`.
- **CSS is inlined and minified** in `baseof.html`, so there are no render-blocking stylesheet requests.
- **`functions/_middleware.js`** permanently redirects `dermaprotocol.pages.dev` to `dermaprotocol.org` and marks preview deployments `noindex`.
- Quick answers: add `short_answer:` to the front matter of any comparison, protocol or blog post.

## The Lab Notebook look (v4)

`assets/css/notebook.css` loads last and sets the notebook style: white paper with a blue grid and red margin line on page headers, ink text, pen-blue links, red pen for warnings, and evidence grades shown as highlighter swipes. One typeface family, Atkinson Hyperlegible Next (plus its Mono), self-hosted in `static/fonts/`.

**Your handwriting:** make a font with Calligraphr, convert it to WOFF2, and save it as `static/fonts/corey-hand.woff2`. The site picks it up automatically for `.margin-note` text; until then notes use Atkinson italic.

**Your photos:** add them under `static/img/` and reference them in page content; keep the same table and window light for every product shot.

## SEO and answer engines

- **Structured data** is built in `layouts/_default/baseof.html` (MedicalWebPage / Article / FAQPage / BreadcrumbList). Breadcrumbs, visible and JSON-LD, come from `layouts/partials/crumbs.html`.
- **`seo_title`** sets the `<title>`; **`seo_description`** (optional) sets the meta description without changing the visible intro. Keep titles ≤ 60 characters and descriptions 120–160.
- **"Related reading"** (`layouts/partials/related.html`) picks 3–6 links: hand-picked `related:` first, then pages about the same ingredient, then shared tags.
- **Checks:** `python3 tools/seo_check.py <build dir> --lengths` (see `docs/seo-audit.md`).
- **IndexNow (Bing):** `python3 tools/indexnow.py --changed-since HEAD~1` after a deploy (see `docs/indexnow.md`).
