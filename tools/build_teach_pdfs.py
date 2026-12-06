#!/usr/bin/env python3
"""Build downloadable PDFs for the "Skin science for the classroom" lessons (/teach/).

For every lesson page this prints two A4 PDFs with headless Chromium (Playwright), using the
same print modes as the on-page buttons (layouts/teach/single.html sets html[data-print=...]
before window.print(); assets/css/teach.css hides the other half in @media print):

    static/teach/pdf/<slug>-student-sheet.pdf
    static/teach/pdf/<slug>-teacher-notes.pdf

and, if pypdf is installed, two combined files for the hub's "download all" area:

    static/teach/pdf/skin-science-lessons-all-student-sheets.pdf
    static/teach/pdf/skin-science-lessons-all-teacher-notes.pdf

Usage (from the repo root):
    python3 tools/build_teach_pdfs.py                 # builds the site with hugo into a temp dir
    python3 tools/build_teach_pdfs.py --site public   # use an existing build
    python3 tools/build_teach_pdfs.py --hugo /tmp/hugo --only uv-light-and-sunscreen

Re-run it whenever a lesson changes, then rebuild the site so the file sizes on the pages update.
"""
from __future__ import annotations

import argparse
import functools
import http.server
import os
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "teach"
OUT = ROOT / "static" / "teach" / "pdf"

MODES = {
    "student": "student-sheet",
    "teacher": "teacher-notes",
}
COMBINED = {
    "student": "skin-science-lessons-all-student-sheets.pdf",
    "teacher": "skin-science-lessons-all-teacher-notes.pdf",
}

# Small running footer on every page (Chromium header/footer templates use their own tiny CSS context).
FOOTER = (
    '<div style="width:100%;font-family:Arial,Helvetica,sans-serif;font-size:7.5px;color:#777;'
    'padding:0 13mm;display:flex;justify-content:space-between">'
    '<span>{label} · DermaProtocol · dermaprotocol.org/teach/ · CC BY-NC 4.0</span>'
    '<span>Page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>'
)


def lessons() -> list[tuple[int, str, str]]:
    """(lesson number, slug, title) for every lesson, in lesson order. Pages without `lesson:` are skipped."""
    out = []
    for f in sorted(CONTENT.glob("*.md")):
        if f.name.startswith("_"):
            continue
        fm = f.read_text(encoding="utf-8").split("---", 2)[1]
        m = re.search(r"^lesson:\s*(\d+)\s*$", fm, re.M)
        if not m:
            continue
        t = re.search(r'^title:\s*"?(.*?)"?\s*$', fm, re.M)
        out.append((int(m.group(1)), f.stem, t.group(1) if t else f.stem))
    return sorted(out)


def build_site(hugo: str) -> Path:
    dest = Path(tempfile.mkdtemp(prefix="teach-pdf-site-"))
    print(f"Building site with {hugo} into {dest} ...")
    subprocess.run([hugo, "--quiet", "-d", str(dest)], cwd=ROOT, check=True)
    return dest


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):  # noqa: D401 - silence request logging
        pass


def serve(directory: Path) -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(_QuietHandler, directory=str(directory))
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, httpd.server_address[1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", type=Path, help="existing Hugo build directory (default: build one)")
    ap.add_argument("--hugo", default=os.environ.get("HUGO", shutil.which("hugo") or "/tmp/hugo"))
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--only", nargs="*", help="lesson slugs to build (default: all)")
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright

    site = args.site.resolve() if args.site else build_site(args.hugo)
    built_here = args.site is None
    args.out.mkdir(parents=True, exist_ok=True)
    httpd, port = serve(site)
    base = f"http://127.0.0.1:{port}"

    todo = [l for l in lessons() if not args.only or l[1] in args.only]
    made: dict[str, list[Path]] = {m: [] for m in MODES}
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_page(viewport={"width": 1100, "height": 1400}, color_scheme="light")
            for no, slug, title in todo:
                page.goto(f"{base}/teach/{slug}/", wait_until="networkidle")
                page.evaluate("document.fonts.ready")
                for mode, suffix in MODES.items():
                    # Same switch the "Print student sheet / Print teacher notes" buttons flip.
                    page.evaluate("m => document.documentElement.setAttribute('data-print', m)", mode)
                    label = f"Lesson {no} {'student sheet' if mode == 'student' else 'teacher notes'}"
                    dest = args.out / f"{slug}-{suffix}.pdf"
                    page.pdf(
                        path=str(dest),
                        format="A4",
                        print_background=True,
                        margin={"top": "13mm", "right": "13mm", "bottom": "15mm", "left": "13mm"},
                        display_header_footer=True,
                        header_template="<span></span>",
                        footer_template=FOOTER.format(label=label),
                    )
                    made[mode].append(dest)
                    print(f"  {dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest}  {dest.stat().st_size / 1024:.0f} KB")
                page.evaluate("document.documentElement.removeAttribute('data-print')")
            browser.close()
    finally:
        httpd.shutdown()
        if built_here:
            shutil.rmtree(site, ignore_errors=True)

    if not args.only:
        try:
            from pypdf import PdfWriter
        except ImportError:
            print("pypdf not installed: skipping the combined 'all lessons' PDFs")
        else:
            for mode, name in COMBINED.items():
                w = PdfWriter()
                for f in made[mode]:
                    w.append(str(f), outline_item=f.stem.replace("-", " ").capitalize())
                w.compress_identical_objects()
                dest = args.out / name
                with open(dest, "wb") as fh:
                    w.write(fh)
                print(f"  {dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest}  {dest.stat().st_size / 1024:.0f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
