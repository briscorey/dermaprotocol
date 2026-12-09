# Reference audit, part A (2026-12)

Scope: the 94 keys in share A of `data/references.yaml`. 92 PMID entries were checked against PubMed (EFetch XML: title, authors, journal, year, DOI, publication types, CommentsCorrections links for retraction / erratum / update / expression of concern). 2 URL entries were checked by fetching the page.

**Summary:** 89 OK, 2 fixed, 2 flagged (both low severity), 1 unverified.
No retracted papers, retraction notices, expressions of concern or superseded Cochrane reviews were found among these keys. No PMID points to a different paper.

## Needs attention

| Key | Issue | Cited by |
|---|---|---|
| `griffiths1993` | Entry type is "Randomized Controlled Trial". PubMed does not tag it as an RCT (only Comparative Study), and the abstract describes tretinoin vs vehicle cream (15 vs 14 patients) without saying patients were randomised. Type is unverified; the claim auditors should not count it as RCT-grade evidence unless the full text confirms randomisation. Metadata otherwise correct. | `layouts/partials/explainers/photoageing.html` (sources list, line 321) |
| `hoath2003` | Theoretical/modelling paper (epidermal units and "phi proportionality"; PubMed also tags it Review). Its turnover figures (e.g. 14-day stratum corneum turnover) are inputs taken from earlier work, not new measurements. The claim auditors should check that it is not the only support for a turnover-time claim. Metadata correct. | `layouts/partials/explainers/cell-journey.html` (line 260), `layouts/partials/explainers/results-timeline.html` (line 488) |
| `fda2019biotin` | Unverified: the fda.gov URL could not be fetched from this environment (proxy 403 / fetch error). Secondary sources (Healio, 5 Nov 2019; ConsumerLab; Drugs.com) confirm that the FDA safety communication exists and was updated on 5 Nov 2019, matching the entry. Recheck the URL in a browser. | `content/supplements/biotin.md` |

### Notes: published errata (no action expected)
- `li2017`: Erratum in JAMA 2017;318(19):1937, "Incorrect Unit of Measure" (PMID 31381641). The figures on the biotin page (6 adults, 10 mg/day for 7 days, 9 of 23 biotin-based assays) match the abstract. Cited by `content/supplements/biotin.md`, `content/blog/supplements-for-skin-health-evidence-guide.md`, `content/blog/best-supplements-for-acne.md`. The study is a nonrandomised crossover trial; the entry has no type field.
- `kawada2015`: Erratum in J Clin Biochem Nutr 2015;57(1):88-9 (PMID 26236106; the content is not given in PubMed). Cited by `content/supplements/hyaluronic-acid-oral.md`.
- `clark1996`: Erratum in JAMA 1997;277(19):1520. Cited by `content/supplements/selenium.md`.

## Fixes made in `data/references.yaml`
- `clark1996`: added DOI `10.1001/jama.1996.03540240035027` (from Crossref; it matches title, journal and date).
- `creidi1999`: authors changed from `Creidi P, et al.` to `Creidi P, Humbert P` (PubMed lists two authors).

## All keys

| Key | Identifier | Status |
|---|---|---|
| `abbasi2012` | PMID 23853635 | OK (no DOI in PubMed) |
| `abdelazim2025a` | PMID 38772426 | OK |
| `abdelazim2025b` | PMID 38777185 | OK |
| `amin2025` | PMID 40911749 | OK |
| `arif2015` | PMID 26347269 | OK |
| `arjinpathana2012` | PMID 20524875 | OK |
| `atbc1994` | PMID 8127329 | OK |
| `bagatin2020` | PMID 32744074 | OK |
| `battie2014` | PMID 25234829 | OK |
| `bissett2005` | PMID 16029679 | OK |
| `boby2024` | PMID 38472474 | OK |
| `boo2021` | PMID 34356362 | OK |
| `bowe2011` | PMID 21281494 | OK |
| `bozzo2011` | PMID 21673209 | OK (no DOI in PubMed) |
| `brandt2013` | PMID 23652948 | OK (no DOI in PubMed) |
| `brenner2008` | PMID 18435612 | OK |
| `bylka2013` | PMID 24278045 | OK |
| `caccialanza2007` | PMID 17254039 | OK |
| `callender2022` | PMID 34751927 | OK |
| `camera2009` | PMID 18803658 | OK |
| `cao2022` | PMID 35570397 | OK (title uses "beta" for β) |
| `chaudhuri2014` | PMID 24471735 | OK |
| `chen2015` | PMID 26488693 | OK |
| `clark1996` | PMID 8971064 | fixed: added DOI 10.1001/jama.1996.03540240035027 (Crossref; not in PubMed record). Erratum in JAMA 1997;277(19):1520 (see Notes) |
| `cole2016` | PMID 26431814 | OK |
| `correia2023` | PMID 37128827 | OK |
| `costa2018` | PMID 30484286 | OK: Cochrane review CD009435.pub2 (update of 2011 protocol/review); no newer version or "Update in" link in PubMed |
| `creidi1999` | PMID 10473961 | fixed: authors "Creidi P, et al." -> "Creidi P, Humbert P" (PubMed lists only 2 authors) |
| `cunliffe1979` | PMID 159714 | OK |
| `cunliffe1998` | PMID 9990421 | OK |
| `davids2016` | PMID 27499402 | OK |
| `demiranda2021` | PMID 33742704 | OK |
| `dhaliwal2019` | PMID 29947134 | OK |
| `dilokthornsakul2019` | PMID 30895708 | OK |
| `dong2016pores` | PMID 27529707 | OK (no DOI in PubMed) |
| `draelos2018` | PMID 29319217 | OK |
| `draelos2023` | PMID 37276158 | OK |
| `dreno2001` | PMID 11586012 | OK |
| `dreno2017scars` | PMID 27790756 | OK |
| `dreno2022` | PMID 36301750 | OK |
| `duffieldlillico2003` | PMID 14519754 | OK |
| `eckhart2013` | PMID 23792051 | OK |
| `ekstein2023` | PMID 36279254 | OK |
| `fabbrocini2016` | PMID 27596801 | OK |
| `fanning2024` | PMID 38564402 | OK |
| `fda2019biotin` | URL | unverified: fda.gov page blocked by proxy/fetch error; secondary sources (Healio 5 Nov 2019, ConsumerLab, Drugs.com) confirm the communication and its 5 Nov 2019 update |
| `fdaipledge` | URL | OK: page exists, title matches; FDA "content current as of 11/16/2026" (REMS modified 15 Nov 2026) |
| `fioletov2010` | PMID 21033538 | OK |
| `fisher1997` | PMID 9358139 | OK |
| `fisher2002` | PMID 12437452 | OK |
| `fitzpatrick1988` | PMID 3377516 | OK |
| `fuste2019` | PMID 30732776 | OK (title uses "beta" for β) |
| `galeano2021` | PMID 34832885 | OK |
| `geissler2003` | PMID 16285647 | OK |
| `goh2018` | PMID 29606995 | OK: PubMed has no RCT tag but abstract states patients were randomised to PLE or placebo; no DOI registered in PubMed |
| `gollnick2003` | PMID 12566803 | OK |
| `green2011` | PMID 21135266 | OK |
| `griffiths1993` | PMID 8336752 | FLAG (low): type "Randomized Controlled Trial" unverified - PubMed tags Comparative Study only; abstract describes tretinoin vs vehicle (15 vs 14) without stating randomisation |
| `grove1983` | PMID 6827031 | OK |
| `hakozaki2002` | PMID 12100180 | OK |
| `hall2010` | PMID 20823788 | OK (no DOI in PubMed) |
| `haykal2025` | PMID 39761139 | OK |
| `heinrich2007` | PMID 17519560 | OK |
| `hoath2003` | PMID 14675195 | FLAG (low): theoretical/modelling paper (phi proportionality; PubMed also tags Review), not a primary measurement study; metadata OK |
| `hon2019` | PMID 30987568 | OK |
| `hsu2021` | PMID 34203487 | OK: PubMed has no RCT tag but abstract states placebo-controlled, randomized, double-blind |
| `hughes2013` | PMID 23732711 | OK |
| `humbert2003` | PMID 12823436 | OK |
| `imhof2021` | PMID 32882685 | OK |
| `ito2018` | PMID 29941810 | OK |
| `javaid2024` | PMID 38742535 | OK |
| `jung2014` | PMID 24553997 | OK |
| `kafi2007` | PMID 17515510 | OK |
| `kakpovbia2025` | PMID 38943431 | OK (PubMed: Systematic Review + Network Meta-Analysis) |
| `kalantari2022` | PMID 35076997 | OK |
| `kang2003adapalene` | PMID 12833014 | OK |
| `kashetsky2024` | PMID 37843491 | OK |
| `kawada2014` | PMID 25014997 | OK |
| `kawada2015` | PMID 25834304 | OK; Erratum in J Clin Biochem Nutr 2015;57(1):88-9 (PMID 26236106). PubMed has no RCT tag but abstract says randomized, double-blind, placebo-controlled |
| `keen2016` | PMID 27559512 | OK |
| `khayef2012` | PMID 23206895 | OK |
| `kim2012squalane` | PMID 22361190 | OK |
| `kim2017txa` | PMID 28374042 | OK |
| `kohli2017` | PMID 28341348 | OK |
| `konisky2023` | PMID 36606378 | OK |
| `lampridou2025` | PMID 39645667 | OK |
| `lau2024` | PMID 38758222 | OK |
| `lee2016pores` | PMID 26918966 | OK |
| `levine1996` | PMID 8623000 | OK |
| `li2017` | PMID 28973622 | OK; Erratum in JAMA 2017;318(19):1937 ("Incorrect Unit of Measure", PMID 31381641). Design per abstract: nonrandomised crossover, n=6 |
| `li2021cd` | PMID 34264448 | OK |
| `lim2016` | PMID 27560161 | OK |
| `lin2003` | PMID 12789176 | OK |
| `lin2005` | PMID 16185284 | OK |

## Decisions made 2026-12-09

1. **`griffiths1993`:** type changed to `Comparative Study`, matching PubMed (PMID 8336752); the abstract describes tretinoin vs vehicle in 29 patients without stating randomisation.
2. **`fda2019biotin`:** the figures on the biotin page were verified against the FDA text as republished by Drugs.com. The regulations.gov URL still needs a one-time browser check by the owner.
