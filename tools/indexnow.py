#!/usr/bin/env python3
"""Tell Bing (and other IndexNow engines: Yandex, Seznam, Naver...) which URLs changed.

Reads the built sitemap (public/sitemap.xml by default) and POSTs the URLs to
https://api.indexnow.org/indexnow in one JSON request (max 10,000 URLs).
Standard library only. See docs/indexnow.md.

    hugo --minify                                   # builds public/
    python3 tools/indexnow.py --dry-run             # show what would be sent
    python3 tools/indexnow.py --since 2026-12-01    # only URLs with lastmod on/after this date
    python3 tools/indexnow.py --changed-since HEAD~1  # only pages whose source changed since a git ref
    python3 tools/indexnow.py --changed-since SHA --fallback-all  # ...or everything if SHA is unknown/all-zero
    python3 tools/indexnow.py                       # send every URL in the sitemap

.github/workflows/indexnow.yml runs this after every push to main (see docs/indexnow.md).

Only submit URLs that really changed: IndexNow is for "this page was added, updated or
deleted", and engines may ignore sites that resubmit everything every day.
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HOST = "dermaprotocol.org"
KEY = "9ac79ebc29cb695557edc8da25ffada2"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
ROOT = Path(__file__).resolve().parent.parent


def sitemap_urls(path: Path):
    """Return [(loc, lastmod or '')] from a sitemap file."""
    tree = ET.parse(path)
    out = []
    for url in tree.getroot().findall("sm:url", NS):
        loc = (url.findtext("sm:loc", default="", namespaces=NS) or "").strip()
        lastmod = (url.findtext("sm:lastmod", default="", namespaces=NS) or "").strip()
        if loc:
            out.append((loc, lastmod))
    return out


def ref_usable(ref: str) -> bool:
    """False for the all-zero SHA GitHub sends on a branch's first push, or a ref not in this clone."""
    if not ref or re.fullmatch(r"0+", ref):
        return False
    r = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
                       capture_output=True, text=True)
    return r.returncode == 0


def changed_paths(ref: str):
    """URL paths for content files changed since a git ref (best effort mapping)."""
    files = subprocess.run(
        ["git", "-C", str(ROOT), "diff", "--name-only", ref, "--", "content"],
        check=True, capture_output=True, text=True,
    ).stdout.split()
    paths = set()
    for f in files:
        m = re.match(r"content/(.+?)(?:/_index|/index)?\.md$", f)
        if not m:
            continue
        p = m.group(1)
        if p.startswith("pages/"):  # content/pages/about.md is served at /about/
            p = p[len("pages/"):]
        paths.add(f"/{p}/")
    return paths


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sitemap", default=str(ROOT / "public" / "sitemap.xml"))
    ap.add_argument("--since", help="only URLs whose <lastmod> date is on/after YYYY-MM-DD")
    ap.add_argument("--changed-since", metavar="GIT_REF", help="only URLs for content files changed since this git ref")
    ap.add_argument("--fallback-all", action="store_true",
                    help="with --changed-since: if the ref is all zeros (first push) or not in this clone "
                         "(e.g. after a force-push), send every sitemap URL instead of failing")
    ap.add_argument("--url", action="append", default=[], help="submit this URL (repeatable); skips the sitemap")
    ap.add_argument("--dry-run", action="store_true", help="print the payload, send nothing")
    args = ap.parse_args()

    if args.url:
        urls = args.url
    else:
        entries = sitemap_urls(Path(args.sitemap))
        if args.since:
            entries = [(u, d) for u, d in entries if d[:10] >= args.since]
        if args.changed_since:
            if ref_usable(args.changed_since):
                wanted = changed_paths(args.changed_since)
                entries = [(u, d) for u, d in entries if re.sub(r"^https?://[^/]+", "", u) in wanted]
            elif args.fallback_all:
                print(f"git ref {args.changed_since!r} not usable; falling back to every sitemap URL.")
            else:
                sys.exit(f"git ref {args.changed_since!r} not found (use --fallback-all to send everything).")
        urls = [u for u, _ in entries]

    urls = [u for u in dict.fromkeys(urls) if re.match(rf"^https://{re.escape(HOST)}/", u)]
    if not urls:
        print("Nothing to submit.")
        return 0
    if len(urls) > 10000:
        sys.exit("IndexNow accepts at most 10,000 URLs per request; narrow with --since.")

    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls}
    if args.dry_run:
        print(json.dumps(payload, indent=2))
        print(f"\n(dry run) {len(urls)} URL(s) would be sent to {ENDPOINT}")
        return 0

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "dermaprotocol-indexnow/1.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"HTTP {r.status}: submitted {len(urls)} URL(s)")
            return 0
    except urllib.error.HTTPError as e:
        hints = {
            400: "bad request (invalid format)",
            403: "key not valid: is the key file live at " + KEY_LOCATION + "?",
            422: "URLs don't belong to the host, or key doesn't match",
            429: "too many requests: slow down",
        }
        print(f"HTTP {e.code}: {hints.get(e.code, e.reason)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
