#!/usr/bin/env python3
"""Deterministic pre-render checks on a .drawio file.

Language instructions are interpreted; code is not. These are the checks that caught
real defects, so they run as code rather than as a reminder in the SKILL.md.

Usage: python3 check_drawio.py FILE.drawio
Exit 0 clean, 1 if any check fails.
"""
import re
import sys
import xml.etree.ElementTree as ET

def main(path: str) -> int:
    raw = open(path, encoding="utf-8").read()
    fails, warns = [], []

    # 1. it must parse at all. Raw HTML tags inside value= is the classic break.
    try:
        tree = ET.fromstring(raw)
    except ET.ParseError as e:
        print(f"FAIL parse: {e}")
        print("  Likely cause: unescaped HTML in a value= attribute. Build the label with real")
        print("  tags, then escape(lab, quote=True) the WHOLE string once at emit time.")
        return 1

    cells = tree.iter("mxCell")
    n_nodes = n_edges = 0
    for c in cells:
        if c.get("edge") == "1":
            n_edges += 1
        elif c.get("vertex") == "1":
            n_nodes += 1

    # 2. double-escaped entities: &amp;lt; means someone escaped twice
    if "&amp;lt;" in raw or "&amp;amp;" in raw:
        fails.append("double-escaped entities found (&amp;lt;). Escape once, at emit time.")

    # 3. base64 images: the ';base64' in a style breaks drawio's style parser
    if ";base64," in raw and "image=data:image" in raw:
        fails.append("'image=data:image/...;base64,' in a style. Drop ';base64' from the style string.")

    # 4. fonts that fall back to serif in the viewer and on client machines
    for bad in ("Inter", "JetBrains Mono", "SF Pro"):
        if f"fontFamily={bad}" in raw:
            warns.append(f"fontFamily={bad} falls back to serif in the drawio viewer. Use Helvetica or Courier New.")

    # 5. edges with no source or target float free and look like bugs
    floating = sum(1 for c in tree.iter("mxCell")
                   if c.get("edge") == "1" and (not c.get("source") or not c.get("target")))
    if floating:
        warns.append(f"{floating} edge(s) with no source or target. Intentional gutter routing is fine, an accident is not.")

    # 6. canvas budget
    # counts every vertex, labels and status pills included, so the real card count is lower
    if n_nodes > 120:
        warns.append(f"{n_nodes} vertices (labels and pills included). Check the CARD count is under ~40; over that a reader stops reading. Delete, do not shrink.")

    # 7. a lifecycle diagram with no loop is probably wrong about the business
    if n_edges and n_nodes and n_edges < n_nodes * 0.6:
        warns.append(f"{n_edges} edges for {n_nodes} nodes. Thin. Check the cross-sell, renewal and referral edges exist.")

    print(f"{path}: {n_nodes} vertices, {n_edges} edges")
    for w in warns:
        print(f"  WARN {w}")
    for f in fails:
        print(f"  FAIL {f}")
    if fails:
        return 1
    print("  checks clean. This proves it PARSES, not that it renders. Run preview_drawio.py next.")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    sys.exit(main(sys.argv[1]))
