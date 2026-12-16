#!/usr/bin/env python3
"""Render a .drawio file to PNG so a human or a model can actually look at it.

Why this exists: a .drawio opened as file:// renders as a static blank snapshot,
and the diagram-design skill's own export_png.py dies on import when Playwright is
not installed for the system python3. This route works on both counts: it wraps the
file in the diagrams.net static viewer and drives Chrome out of the scrapling tool
venv, which already has Playwright.

Usage:
    python3 preview_drawio.py IN.drawio OUT.png [--page N] [--width PX]

Exit 0 on a written PNG, 1 on anything else. Never reports success without a file.
"""
import argparse
import html
import json
import os
import pathlib
import subprocess
import sys
import tempfile

VENV_PY = os.path.expanduser("~/.local/share/uv/tools/scrapling/bin/python")
VIEWER = "https://viewer.diagrams.net/js/viewer-static.min.js"

SHOT = r'''
import sys, time
from playwright.sync_api import sync_playwright
url, out, width = sys.argv[1], sys.argv[2], int(sys.argv[3])
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", headless=True)
    pg = b.new_page(viewport={"width": width, "height": 1200})
    pg.goto(url, wait_until="networkidle", timeout=60000)
    # the viewer injects an <svg>; without it the page is blank and the shot is worthless
    pg.wait_for_selector("svg", timeout=45000)
    time.sleep(1.5)
    pg.screenshot(path=out, full_page=True)
    b.close()
'''


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("infile")
    ap.add_argument("outfile")
    ap.add_argument("--page", type=int, default=0)
    ap.add_argument("--width", type=int, default=2400)
    a = ap.parse_args()

    src = pathlib.Path(a.infile)
    if not src.is_file():
        print(f"FAIL: no such file {src}", file=sys.stderr)
        return 1
    if not os.path.isfile(VENV_PY):
        print(f"FAIL: scrapling venv python missing at {VENV_PY}", file=sys.stderr)
        print("      install scrapling, or point VENV_PY at any python with playwright", file=sys.stderr)
        return 1

    xml = src.read_text(encoding="utf-8")
    cfg = {"highlight": "#0000ff", "lightbox": False, "nav": False,
           "page": a.page, "xml": xml}
    # TRAP: json.dumps(json.dumps(cfg)) renders a blank page with a JSON parse error.
    # The attribute takes ONE json dump, html-escaped.
    attr = html.escape(json.dumps(cfg), quote=True)
    page = (
        '<!DOCTYPE html><html><head><meta charset="utf-8">'
        '<style>body{margin:0;background:#fff}</style></head><body>'
        f'<div class="mxgraph" style="max-width:100%" data-mxgraph="{attr}"></div>'
        f'<script type="text/javascript" src="{VIEWER}"></script>'
        '</body></html>'
    )

    with tempfile.TemporaryDirectory() as td:
        hp = pathlib.Path(td) / "preview.html"
        hp.write_text(page, encoding="utf-8")
        sp = pathlib.Path(td) / "shot.py"
        sp.write_text(SHOT, encoding="utf-8")
        out = pathlib.Path(a.outfile).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        # the viewer fetch times out roughly 1 run in 3; retry rather than debug it
        for attempt in (1, 2, 3):
            r = subprocess.run([VENV_PY, str(sp), hp.as_uri(), str(out), str(a.width)],
                               capture_output=True, text=True, timeout=180)
            if r.returncode == 0 and out.is_file() and out.stat().st_size > 5000:
                print(f"OK: {out} ({out.stat().st_size} bytes, attempt {attempt})")
                print("NOW LOOK AT IT. A file that parses is not a file that renders.")
                return 0
            print(f"attempt {attempt} failed: {r.stderr.strip()[:300]}", file=sys.stderr)
    print("FAIL: no PNG written after 3 attempts", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
