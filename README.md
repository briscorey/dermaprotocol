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
