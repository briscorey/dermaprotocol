# IndexNow (Bing, Copilot and friends)

Bing and its partners send most of the site's search visits, and Bing's index also feeds Copilot and
ChatGPT search. [IndexNow](https://www.indexnow.org/) lets us tell Bing the moment a page is added or
changed instead of waiting for the next crawl. One submission is shared with every participating engine
(Bing, Yandex, Seznam, Naver, Yep). Google does not use IndexNow.

## The key

- Key: `9ac79ebc29cb695557edc8da25ffada2`
- Key file: `static/9ac79ebc29cb695557edc8da25ffada2.txt`, served at
  <https://dermaprotocol.org/9ac79ebc29cb695557edc8da25ffada2.txt>. It contains only the key.
- The key is not a secret (it has to be public for engines to verify it). It only proves we control the site.
  If it ever needs changing, add a new key file, update `KEY` in `tools/indexnow.py`, and delete the old file.
- The two older 32-character `.txt` files in `static/` came with an earlier deploy and are not referenced
  anywhere in the code. They may be verification files for another service, so leave them alone unless you know what they are.

## Sending updates

`tools/indexnow.py` reads the built sitemap and POSTs the URLs to `https://api.indexnow.org/indexnow`.
Python 3 standard library only.

```bash
hugo --minify                                       # build public/ (includes sitemap.xml and the key file)
python3 tools/indexnow.py --changed-since HEAD~1 --dry-run   # check the list first
python3 tools/indexnow.py --changed-since HEAD~1             # pages whose content/ file changed in the last commit
python3 tools/indexnow.py --since 2026-12-01                 # pages whose sitemap lastmod is on/after a date
python3 tools/indexnow.py --url https://dermaprotocol.org/supplements/zinc/   # one page
```

Run it **after** the deploy is live (the key file and the new pages must be reachable), and only for pages
that really changed. Resubmitting the whole sitemap every day can get the site's submissions ignored.
A brand-new site section is a fair reason to send everything once.

Responses: `200`/`202` accepted; `403` key file not found or wrong; `422` URL not on dermaprotocol.org;
`429` slow down.

## Checking it worked

Bing Webmaster Tools → **IndexNow** shows submitted URLs and when Bing fetched them. URL Inspection
shows whether a page is indexed.

## Automation: GitHub Action

`.github/workflows/indexnow.yml` runs on every push to `main`:

1. checks out the repo with full history (`fetch-depth: 0`, so git lastmod and `--changed-since` work);
2. installs Hugo 0.147.7 extended and builds `public/` (only to get `sitemap.xml`; Cloudflare Pages
   still does the real build and deploy);
3. waits 180 seconds for Cloudflare Pages to finish deploying;
4. runs `python3 tools/indexnow.py --changed-since <previous main SHA> --fallback-all`, so only pages
   whose `content/` file changed in that push are sent. On a branch's first push GitHub sends an all-zero
   "before" SHA; the workflow then sends every sitemap URL (as does `--fallback-all` if the old SHA is
   missing after a force-push).

Layout-only changes ping nothing, by design. No secrets are needed (the key is public).

Manual runs (Actions tab → IndexNow → Run workflow, or the GitHub CLI):

```bash
gh workflow run indexnow.yml --repo briscorey/dermaprotocol --ref main -f all=true    # every sitemap URL
gh workflow run indexnow.yml --repo briscorey/dermaprotocol --ref main                # pages changed in the last commit
gh workflow run indexnow.yml --repo briscorey/dermaprotocol --ref main -f all=true -f dry_run=true  # just print
```

Use `all=true` sparingly (a new section, or after a big batch of edits): see the warning above.
