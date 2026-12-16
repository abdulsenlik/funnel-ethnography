#!/usr/bin/env python3
"""Minimal mxGraph (.drawio) builder for funnel and lifecycle diagrams.

Import this instead of hand-writing XML. It encodes the house visual language and the
escaping rule that is the single most common way a generated .drawio comes out broken.

    from mxgraph import Canvas, STATUS

    c = Canvas("Acme — the whole growth system",
               "Acquisition to bound deal to renewal.",
               "research 2026-12-15")
    p = c.panel(60, 130, 400, 300, "1 · Paid demand", "by product and by region")
    a = c.card(80, 170, 240, 52, "Meta ads", "by product, by region", "TO BUILD")
    b = c.card(80, 240, 240, 52, "Google Search", "high-intent terms", "LIVE")
    c.edge(a, b)
    c.write("out.drawio")

Status colours carry build state, which is usually the whole message on a funnel:
LIVE (verified today), BUILT (delivered, live state unconfirmed), TO BUILD (planned,
does not exist), GATED (blocked on someone else).
"""
from xml.sax.saxutils import escape

PAPER = "#FCFCFC"
CARD = "#FFFFFF"
PANEL = "#F4F4F5"
INK = "#111014"
MUTED = "#67676B"   # 5.2:1 on PAPER. The lighter #7C7C80 is 3.9:1 and fails contrast.
RULE = "#D9D9DE"
TRUNK = "#111014"
XSELL = "#7A4FBF"

LIVE = "#2A986E"
BUILT = "#D88A1D"
TOBUILD = "#415CBA"
GATED = "#B93F3B"
STATUS = {"LIVE": LIVE, "BUILT": BUILT, "TO BUILD": TOBUILD, "GATED": GATED}

# Inter and JetBrains Mono fall back to a serif face in the drawio viewer and on most
# client machines. These two do not.
SANS = "Helvetica"
MONO = "Courier New"


class Canvas:
    def __init__(self, title="", subtitle="", meta="", pills=True, page="Page-1"):
        self.cells = []
        self._n = 1
        self.page = page
        if title:
            self._header(title, subtitle, meta, pills)

    # -- internals -------------------------------------------------------------
    def _id(self):
        self._n += 1
        return f"n{self._n}"

    def raw(self, xml):
        self.cells.append(xml)

    def _text(self, x, y, w, h, value, size=11, color=INK, bold=False, font=SANS):
        i = self._id()
        style = (f"text;html=1;whiteSpace=wrap;align=left;verticalAlign=top;"
                 f"fontFamily={font};fontSize={size};fontColor={color};"
                 + ("fontStyle=1;" if bold else ""))
        self.raw(f'<mxCell id="{i}" value="{escape(value, {chr(34): "&quot;"})}" style="{style}" '
                 f'vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" '
                 f'height="{h}" as="geometry"/></mxCell>')
        return i

    def _header(self, title, subtitle, meta, pills):
        self._text(60, 40, 1600, 40, title, size=30, bold=True)
        if subtitle:
            self._text(60, 82, 1600, 22, subtitle, size=13, color=MUTED)
        if meta:
            self._text(60, 104, 1700, 18, meta, size=10, color=MUTED, font=MONO)
        if pills:
            self.pills()

    def pills(self, x=1700, y=36, labels=None):
        """Self-labelled status pills. Always beats a legend box."""
        labels = labels or [("LIVE", "running today"),
                            ("BUILT", "live status unconfirmed"),
                            ("TO BUILD", "planned, not built"),
                            ("GATED", "blocked on an answer")]
        for row, (name, gloss) in enumerate(labels):
            col = STATUS[name]
            lab = (f'<font face="{MONO}" color="{col}"><b>{name}</b></font>'
                   f'&nbsp;&nbsp;<font face="{MONO}" color="{MUTED}">{gloss}</font>')
            i = self._id()
            self.raw(f'<mxCell id="{i}" value="{escape(lab, {chr(34): "&quot;"})}" '
                     f'style="rounded=1;arcSize=40;html=1;fillColor={PAPER};strokeColor={col};'
                     f'fontSize=9;fontFamily={MONO};align=center;" vertex="1" parent="1">'
                     f'<mxGeometry x="{x + (row % 2) * 270}" y="{y + (row // 2) * 26}" '
                     f'width="260" height="20" as="geometry"/></mxCell>')

    # -- shapes ----------------------------------------------------------------
    def panel(self, x, y, w, h, title, eyebrow=""):
        """A zone. The eyebrow goes on the SAME line as the title: under it, the first
        card inside the panel clips it."""
        i = self._id()
        lab = f"<b>{title}</b>"
        if eyebrow:
            lab += f'&nbsp;&nbsp;<font color="{MUTED}" style="font-size:10px">{eyebrow}</font>'
        self.raw(f'<mxCell id="{i}" value="{escape(lab, {chr(34): "&quot;"})}" '
                 f'style="rounded=1;arcSize=6;whiteSpace=wrap;html=1;fillColor={PANEL};'
                 f'strokeColor={RULE};verticalAlign=top;align=left;spacingLeft=14;spacingTop=10;'
                 f'fontFamily={SANS};fontSize=13;fontColor={INK};container=0;" vertex="1" '
                 f'parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" '
                 f'as="geometry"/></mxCell>')
        return i

    def card(self, x, y, w, h, name, sub="", status=None, focal=False):
        i = self._id()
        col = STATUS.get(status, RULE)
        lab = f"<b>{name}</b>"
        if sub:
            lab += f'<br><font face="{MONO}" color="{MUTED}" style="font-size:9px">{sub}</font>'
        if status:
            lab += (f'<br><font face="{MONO}" color="{col}" style="font-size:9px">'
                    f'<b>{status}</b></font>')
        self.raw(f'<mxCell id="{i}" value="{escape(lab, {chr(34): "&quot;"})}" '
                 f'style="rounded=1;arcSize=8;whiteSpace=wrap;html=1;fillColor={CARD};'
                 f'strokeColor={XSELL if focal else col};strokeWidth={2 if focal else 1};'
                 f'align=left;spacingLeft=10;spacingRight=8;verticalAlign=middle;'
                 f'fontFamily={SANS};fontSize=11;fontColor={INK};" vertex="1" parent="1">'
                 f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return i

    def note(self, x, y, w, h, text, color=None):
        return self._text(x, y, w, h, text, size=10, color=color or MUTED)

    def station(self, x, y, color=TRUNK):
        """Ring station on a trunk junction."""
        i = self._id()
        self.raw(f'<mxCell id="{i}" value="" style="ellipse;html=1;fillColor={PAPER};'
                 f'strokeColor={color};strokeWidth=2;" vertex="1" parent="1">'
                 f'<mxGeometry x="{x-6}" y="{y-6}" width="12" height="12" as="geometry"/></mxCell>')
        return i

    def edge(self, src, dst, label="", color=TRUNK, dashed=False, exitd=None,
             entryd=None, waypoints=None, width=2):
        """Orthogonal only. Triangle arrowhead only at entry into a node.

        Enter a card from its LEFT edge when the trunk would otherwise land in the
        target panel's own title. Route a cycle-closing line down an outer gutter,
        never through the middle of a band."""
        i = self._id()
        st = (f"edgeStyle=orthogonalEdgeStyle;rounded=1;arcSize=8;html=1;strokeColor={color};"
              f"strokeWidth={width};endArrow=blockThin;endFill=1;endSize=6;fontFamily={MONO};"
              f"fontSize=9;fontColor={color};labelBackgroundColor={PAPER};verticalAlign=bottom;"
              f"jumpStyle=arc;jumpSize=8;")
        if dashed:
            st += "dashed=1;dashPattern=5 4;"
        if exitd:
            st += f"exitX={exitd[0]};exitY={exitd[1]};exitDx=0;exitDy=0;"
        if entryd:
            st += f"entryX={entryd[0]};entryY={entryd[1]};entryDx=0;entryDy=0;"
        pts = ""
        if waypoints:
            inner = "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in waypoints)
            pts = f'<Array as="points">{inner}</Array>'
        self.raw(f'<mxCell id="{i}" value="{escape(label)}" style="{st}" edge="1" parent="1" '
                 f'source="{src}" target="{dst}"><mxGeometry relative="1" as="geometry">'
                 f'{pts}</mxGeometry></mxCell>')
        return i

    # -- output ----------------------------------------------------------------
    def xml(self, width=3400, height=2200):
        body = "\n".join(self.cells)
        return (
            f'<mxfile host="funnel-ethnography" type="device">'
            f'<diagram id="d1" name="{self.page}">'
            f'<mxGraphModel dx="{width}" dy="{height}" grid="0" gridSize="10" guides="1" '
            f'tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" '
            f'pageWidth="{width}" pageHeight="{height}" math="0" shadow="0" '
            f'background="{PAPER}"><root>'
            f'<mxCell id="0"/><mxCell id="1" parent="0"/>'
            f'{body}</root></mxGraphModel></diagram></mxfile>'
        )

    def write(self, path, width=3400, height=2200):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(self.xml(width, height))
        print(f"wrote {path}")
        print("Now: check_drawio.py, then preview_drawio.py, then LOOK at the PNG.")
        return path


if __name__ == "__main__":
    import tempfile, os
    c = Canvas("Self test", "builder smoke test", "funnel-ethnography")
    p = c.panel(60, 140, 360, 200, "1 · Demand", "smoke test")
    a = c.card(80, 180, 300, 52, "Node A", "a subtitle", "LIVE")
    b = c.card(80, 250, 300, 52, "Node B", "escaping & <tags> test", "GATED")
    c.edge(a, b, "flows")
    out = os.path.join(tempfile.gettempdir(), "mxgraph_selftest.drawio")
    c.write(out)
    import xml.etree.ElementTree as ET
    ET.parse(out)
    print("self test OK: output parses")
