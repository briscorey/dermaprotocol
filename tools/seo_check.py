#!/usr/bin/env python3
"""Offline SEO checks on a built site (no network).

Usage:
    hugo --quiet -d /tmp/out
    python3 tools/seo_check.py /tmp/out            # summary + errors
    python3 tools/seo_check.py /tmp/out --lengths  # also list title/description length offenders

Checks every HTML page for:
  * each <script type="application/ld+json"> block parses as JSON, with the
    fields each type needs (MedicalWebPage/Article, FAQPage, BreadcrumbList ...)
  * one canonical link, absolute, pointing at the page's own URL
  * <img> tags without an alt attribute
  * <title> length (aim <= 60) and meta description length (aim 120-160)
and checks sitemap.xml: every <url> has <lastmod>, and no noindex page is listed.
Exit status 1 if any hard error (bad JSON, missing required field, canonical, sitemap) is found.
"""
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://dermaprotocol.org"

REQUIRED = {
    "MedicalWebPage": ["name", "headline", "description", "url", "datePublished", "dateModified", "author", "publisher"],
    "Article": ["headline", "description", "url", "datePublished", "dateModified", "author", "publisher", "image"],
    "FAQPage": ["mainEntity"],
    "BreadcrumbList": ["itemListElement"],
    "WebSite": ["name", "url"],
    "WebApplication": ["name", "url"],
    "CollectionPage": ["name", "url"],
    "WebPage": ["name", "url"],
    "AboutPage": ["name", "url"],
}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ld, self.canon, self.imgs_no_alt, self.robots = [], [], [], ""
        self.title, self.desc = "", None
        self._in_ld = self._in_title = self._in_svg = False
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, []
        elif tag == "title" and not self._in_svg and not self.title:
            self._in_title, self._buf = True, []
        elif tag == "svg":
            self._in_svg = True
        elif tag == "link" and a.get("rel") == "canonical":
            self.canon.append(a.get("href", ""))
        elif tag == "meta" and a.get("name") == "description":
            self.desc = a.get("content", "")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        elif tag == "img" and "alt" not in a:
            self.imgs_no_alt.append(a.get("src", "?"))

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self.ld.append("".join(self._buf))
            self._in_ld = False
        elif tag == "title" and self._in_title:
            self.title = "".join(self._buf).strip()
            self._in_title = False
        elif tag == "svg":
            self._in_svg = False

    def handle_data(self, data):
        if self._in_ld or self._in_title:
            self._buf.append(data)


def url_for(path: Path, root: Path) -> str:
    rel = path.relative_to(root).as_posix()
    if rel == "index.html":
        return BASE + "/"
    if rel.endswith("/index.html"):
        return BASE + "/" + rel[: -len("index.html")]
    return BASE + "/" + rel


def check_ld(obj, errs):
    types = obj.get("@type")
    types = types if isinstance(types, list) else [types]
    for t in types:
        for f in REQUIRED.get(t, []):
            if obj.get(f) in (None, "", [], {}):
                errs.append(f"{t} missing {f}")
        if t in ("MedicalWebPage", "Article"):
            for who in ("author", "publisher"):
                v = obj.get(who) or {}
                if not v.get("name") or not v.get("@type"):
                    errs.append(f"{t} {who} incomplete")
            if (obj.get("publisher") or {}).get("@type") != "Organization":
                errs.append(f"{t} publisher is not an Organization")
            for d in ("datePublished", "dateModified"):
                if obj.get(d) and not re.match(r"^\d{4}-\d{2}-\d{2}", obj[d]):
                    errs.append(f"{t} {d} not ISO: {obj[d]}")
            if obj.get("datePublished", "") > obj.get("dateModified", "9"):
                errs.append(f"{t} datePublished after dateModified")
            if "aggregateRating" in obj or "review" in obj:
                errs.append(f"{t} has rating/review markup (not allowed here)")
        if t == "FAQPage":
            for q in obj.get("mainEntity", []):
                if not q.get("name") or not (q.get("acceptedAnswer") or {}).get("text"):
                    errs.append("FAQPage question missing name or answer")
        if t == "BreadcrumbList":
            items = obj.get("itemListElement", [])
            for i, it in enumerate(items, 1):
                if it.get("position") != i or not it.get("name"):
                    errs.append(f"BreadcrumbList item {i} bad position/name")
                if i < len(items) and not it.get("item"):
                    errs.append(f"BreadcrumbList item {i} missing item URL")


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "public")
    show_lengths = "--lengths" in sys.argv
    hard, soft, types_seen, lengths = [], [], {}, []
    noindex = set()
    for p in sorted(root.rglob("*.html")):
        txt = p.read_text(encoding="utf-8", errors="replace")
        if "<html" not in txt[:500].lower() and "<!doctype" not in txt[:100].lower():
            continue  # redirect stubs / fragments
        pp = PageParser()
        pp.feed(txt)
        url = url_for(p, root)
        if "noindex" in pp.robots:
            noindex.add(url)
        for raw in pp.ld:
            try:
                obj = json.loads(raw)
            except json.JSONDecodeError as e:
                hard.append(f"{url}: invalid JSON-LD ({e})")
                continue
            for o in obj if isinstance(obj, list) else [obj]:
                t = o.get("@type")
                types_seen[str(t)] = types_seen.get(str(t), 0) + 1
                errs = []
                check_ld(o, errs)
                hard.extend(f"{url}: {e}" for e in errs)
        if p.name == "404.html":
            continue
        if len(pp.canon) != 1:
            hard.append(f"{url}: {len(pp.canon)} canonical tags")
        elif pp.canon[0] != url:
            hard.append(f"{url}: canonical points to {pp.canon[0]}")
        for src in pp.imgs_no_alt:
            hard.append(f"{url}: <img> without alt ({src})")
        if "noindex" not in pp.robots:
            title = html.unescape(pp.title)
            desc = html.unescape(pp.desc or "")
            lengths.append((url, len(title), title, len(desc), desc))

    sm = root / "sitemap.xml"
    if sm.exists():
        s = sm.read_text(encoding="utf-8")
        urls = re.findall(r"<url>(.*?)</url>", s, re.S)
        for u in urls:
            loc = re.search(r"<loc>(.*?)</loc>", u).group(1)
            if "<lastmod>" not in u:
                hard.append(f"sitemap: no lastmod for {loc}")
            if loc in noindex:
                hard.append(f"sitemap: lists noindex page {loc}")
        print(f"sitemap.xml: {len(urls)} URLs")
    else:
        hard.append("sitemap.xml missing")

    print("JSON-LD types:", ", ".join(f"{k}={v}" for k, v in sorted(types_seen.items())))
    long_t = [l for l in lengths if l[1] > 60]
    bad_d = [l for l in lengths if not 120 <= l[3] <= 160]
    print(f"indexable pages: {len(lengths)}; titles > 60: {len(long_t)}; descriptions outside 120-160: {len(bad_d)}")
    if show_lengths:
        print("\n# Titles over 60 characters")
        for u, tl, t, _, _ in sorted(long_t, key=lambda x: -x[1]):
            print(f"{tl:4d}  {u.replace(BASE, '')}  {t}")
        print("\n# Descriptions outside 120-160 characters")
        for u, _, _, dl, d in sorted(bad_d, key=lambda x: x[3]):
            print(f"{dl:4d}  {u.replace(BASE, '')}  {d}")
    for e in soft:
        print("WARN", e)
    for e in hard:
        print("ERROR", e)
    print(f"{len(hard)} errors")
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
