# Method notes — one real funnel research and diagram run (2026-12-15)

> Client identifiers removed. Every route, cost, judgement call and defect is as it happened.

Written for the session turning this into a reusable skill. Plain account of what I
actually did, including the parts that wasted time.

## 1. Retrieval routes, in the order I tried them

I ran the cheap, local, high-precision routes first and the expensive ones last. That
order mattered: the two facts the brief said not to guess (the states, the lines) both
came out of the first two routes, so most of the later routes only served to confirm
or to prove absence.

1. **`grep -ril <client> ~/senlik ~/snlk`.** First call, before anything else. This is
   what located the real client folder. The brief named
   `vault/business/clients/<client>/` — that path existed but was empty. The
   live folder is `vault/business/clients/00NN-<client>/`, 24 files plus a
   `sops/` dir. If I had trusted the brief's path I would have reported "no prior
   research exists" and rebuilt everything from scratch. **Lesson for the skill:
   never trust a path in the brief; grep for the client name and let the filesystem
   say where the folder is.**
2. **Reading that folder directly** — `index.md` first, then
   `owner-questions-2026-11-08.md`, `<client>-website-content.md`,
   `<client>-knowledge-base.md`, `seo-playbook-2026-11.md`, `offer-2026-11.md`,
   `concept-board.md`. This produced ~85% of the final research file. The states, the
   lines, the site inventory, the Sara stack, the three offer structures, and the ten
   owner questions were all here.
3. **qmd MCP (`query` / `multi_get`)** across senlik-vault, snlk, everything-rest,
   aipple, ventures, atlas. Value: it found `qmd://atlas/raw/documents/<client>.md`,
   an older note outside the client folder, which independently repeated the same
   11-state list. That independence is what turned the state list from "one source
   says" into "three sources agree". Also found
   `<our site>/content/work/<client>.md`, the published
   case study, which is where Dental and Business come from.
4. **`~/senlik/vault/business/findings.md` + `grep` over `vault/business/learnings/`.**
   House rule, and it paid: `learnings/local-business-audit-route.md` already records
   that public NAIC/NIPR licence lookups are walled (terms acceptance, ~10 browser
   calls burned learning it once). That single line saved me from spending the same
   calls again and is why the per-state licence matrix is a GAP instead of a wasted
   lane. `learnings/diagram-canvases.md` gave me the proven .drawio generation route.
5. **`curl` against the live site.** Last, and the only outbound call. Read-only. This
   is the field-verification step and it is the step that changed the diagram most —
   see §2.

### Walled or empty, and what it cost

- **Public insurance licence lookups (NAIC SBS / NIPR).** Walled — known from the
  learnings file, so I never fired a call. Cost this run: zero. Cost the first time
  someone learned it: ~10 browser calls.
- **`claude-mem` search / timeline.** The OAuth token in the keychain is stale (the
  session-start hook says so). Not retried. Cost: one glance at the hook output.
- **`search_session_transcripts`.** Not needed — routes 1-3 had already produced
  agreeing sources for both target facts. I deliberately stopped searching once two
  independent sources agreed, rather than running every route in the brief. **The
  skill should say this explicitly: the route list is a menu, not a checklist, and
  the stopping rule is "two independent sources agree, or the fact is a GAP".**
- The one genuinely empty route was the brief's own folder path (see above).

Total research cost was small — under a dozen tool calls — because the local vault
already held the answers. The expensive part of this job was the drawing, not the
research. A skill should budget accordingly.

## 2. CONFIRMED vs INFERRED vs GAP

I used three tests, applied per fact, and wrote the test's answer into the diagram as
a node colour so the distinction survives into the picture instead of dying in a
footnote.

- **CONFIRMED (drawn LIVE):** I verified it myself this session, or two independent
  vault sources agree AND nothing contradicts. Example: the five site pages, the
  broker's quote-tool agent id, the Google Calendar booking link — all re-fetched by curl
  on 2026-12-15, not taken from the vault's description of them.
- **INFERRED (drawn BUILT):** a single credible source implies it, but nothing
  independent confirms it is live. Example: Dental and Business as lines. The only
  evidence is the aipple case study describing the delivered custom GPT's scope
  ("dental, health, car and business paperwork"). The site never mentions dental or
  business. So the lines exist in the deliverable but may not exist commercially.
  Drawn BUILT, with the sub-line saying exactly that.
- **GAP (drawn GATED, in red):** nobody in the file knows, and I could not find out
  without asking the owner or hitting a walled source. Example: which line is licensed in
  which state. Example: whether an AMS holds renewal dates.

Two rules I enforced on myself:

- **A plausible number is more dangerous than an empty box.** The TOF/MOF/BOF version
  has a whole right-hand column of conversion cells that are deliberately empty and
  labelled GAP, with a note saying why. Filling them with industry benchmarks would
  have made the diagram look finished and been a lie. The empty column is also the
  argument for building the pixel first, so the honesty does work.
- **An advertised fact is not a verified fact.** Three sources agree on 11 states —
  but all three ultimately describe a marketing service area. I recorded the number
  AND the caveat, and the diagram turns "state" into a gate node rather than a
  guarantee. If I had just written "licensed in 11 states" on the canvas, the client
  could have built state landing pages on it, which is a Google doorway-policy and
  DOI-complaint risk.

## 3. Research notes → node list

The mechanical step, in order:

1. Write the research file first, sectioned by what the diagram will need
   (identity / states / lines / website / stack / already-decided / compliance /
   open questions). Writing it first forces the gaps to surface before layout, when
   they are still cheap to handle.
2. Walk the lifecycle stages the brief named and ask, per stage, **"what node does
   the research actually support here?"** Not "what belongs in a funnel". That is
   the whole difference between this and a template. Example: the brief's MOF
   assumed WhatsApp speed-to-lead; the research says there is no WhatsApp API, no
   number and no `wa.me` link anywhere. So the node stayed, but as TO BUILD, and a
   right-column note says zero WhatsApp conversations are recorded.
3. Anything with no supporting fact becomes a GAP node, not a deleted node.
   Deleting it hides the question; drawing it red asks it.
4. Prune pairs. Any two nodes that always travel together collapse into one — this
   is the diagram-design skill's deletion rule and it cut maybe a dozen boxes.
5. Give every node exactly one status token. If I could not pick a status, the fact
   was not settled, which sent me back to step 2.

## 4. Why diagram-design could not emit .drawio, and what I did instead

`~/.claude/skills/diagram-design` (cathrynlavery, v2.6) emits **self-contained HTML
with inline SVG**. Its draw.io support is **import only** —
`scripts/drawio_extract.py` reads a .drawio and pulls its structure out. There is no
writer. So the brief's framing ("it stacks on top of the house style") does not hold
for a .drawio deliverable: it is a second renderer, not a layer.

What I took from it anyway, because it is the genuinely reusable part:

- Its six mandatory connector rules, which I applied by hand: orthogonal only with
  rounded elbows; every label gets an opaque mask and sits 6-10px off its stroke;
  parallel routes offset >=12px and crossings get a jump arc; fan attach points
  spaced along an edge rather than stacked on one point; **no edge transits behind a
  box that is not its own endpoint**; mask drawn before the node.
- Its deletion discipline and its "1-2 focal nodes" rule.

What I actually used to produce the file: **a Python generator emitting mxGraph XML
directly** (`build/gen_funnel.py`, then `build/gen_funnel_tmb.py` for the inverted
version). This is the route recorded in `learnings/diagram-canvases.md` from the
Flaming Margaritas job, 2026-11-22. A generator beats hand-written XML because the
layout maths is in code: for the funnel version I wrote the trapezoid edge equations
as `left(y)` / `right(y)` in comments and checked every card row against them, which
is how the cards stay inside the narrowing silhouette.

Two escaping traps, both of which cost a render cycle:

- drawio stores HTML labels **XML-escaped inside the `value=` attribute**. Build the
  label with real `<b>` / `<br>` / `<font>` tags and real unicode, then
  `escape(lab, quote=True)` the whole assembled label **once** at emit time. Escaping
  the inner text first double-escapes any entity you hand-wrote.
- The funnel silhouette: drawio's `shape=trapezoid` is wide at the **bottom**
  (mxTrapezoid draws `(0,h) (size,0) (w-size,0) (w,h)`). For an inverted funnel use
  `flipV=1`, not a `direction=` rotation — `direction` is 90-degree increments and
  `west` only happens to be 180. `size` is the horizontal inset as a fraction of
  width, so `size = inset / w`.
- Fonts: **Helvetica and Courier New only.** Inter and JetBrains Mono fall back to a
  serif face in the diagrams.net viewer and on most client machines.

## 5. The exact render invocation

There is **no drawio CLI on this machine**, so the usual `drawio -x -f png` does not
exist. I rendered through the diagrams.net static viewer in headless Chrome. Two
pieces:

**(a) the preview page** — this is where the second escaping trap lives. The config
goes in `data-mxgraph` as **HTML-escaped JSON, encoded once**. The obvious
`json.dumps(json.dumps(cfg))` double-encodes it and the viewer renders a blank page
with `Expected property name or '}' in JSON at position 1`:

```python
import json, html
cfg = {"editable": False, "highlight": "#0000ff", "nav": False,
       "resize": True, "toolbar": "", "xml": open(DRAWIO).read()}
page = ('<!DOCTYPE html><html><head><meta charset="utf-8">'
        '<style>html,body{margin:0;padding:0;background:#FCFCFC}</style></head><body>'
        '<div class="mxgraph" style="max-width:100%;border:0;" data-mxgraph="'
        + html.escape(json.dumps(cfg), quote=True) + '"></div>'
        '<script src="https://viewer.diagrams.net/js/viewer-static.min.js"></script>'
        '</body></html>')
```

**(b) the screenshot.** Playwright lives only under the scrapling tool venv —
python3.15 has none. `channel="chrome"` uses the installed Chrome.

```python
# run with: ~/.local/share/uv/tools/scrapling/bin/python shot.py
from playwright.async_api import async_playwright
b  = await p.chromium.launch(channel="chrome")
pg = await b.new_page(viewport={"width":2760,"height":2720}, device_scale_factor=2)
await pg.goto("file:///…/tmb-preview.html", wait_until="networkidle", timeout=60000)
await pg.wait_for_timeout(4000)          # the viewer lays out after networkidle
await pg.screenshot(path=OUT, full_page=True)
```

Shell wrapper, because fetching `viewer-static.min.js` times out roughly one run in
three and it is not worth debugging:

```bash
for i in 1 2 3; do ~/.local/share/uv/tools/scrapling/bin/python shot.py OUT.png 2>/dev/null && break; echo retry; done
```

For inspection passes I re-ran the same script with `device_scale_factor=2` and an
explicit `clip={"x":…,"y":…,"width":…,"height":…}` to magnify one region. Pin the
viewport larger than the clip or Playwright errors out.

## 6. The four layout defects I caught by looking, and how

None of these were detectable by parsing. The XML was valid every time. **A file that
parses is not a file that renders.** This is the step that has to be in the skill as a
hard gate, not a suggestion.

How I spotted each: one full-page read first to judge the whole composition, then
2-3 clipped zooms at 2x over the regions where edges cluster. The full page tells you
about silhouette and balance; the zooms tell you about connectors. Neither alone is
enough — defect 2 was only visible zoomed, defect 4 only visible full-page.

**On the first (master) canvas:**

1. **The cross-sell line ran straight through two retention cards.** Full-page read.
   A long thick red line crossing a card's interior is obvious at full-page zoom and
   invisible in XML. Fixed by rerouting around the outside of the whole band:
   `exitd=(0,0.5)`, waypoints `(14,1416) → (14,146) → (1240,146)`, `entryd=(0.06,0)`.
2. **Every zone panel's eyebrow was clipped by its own first card.** Zoom. The panel
   label was `title<br><small>eyebrow</small>`, so the eyebrow rendered on line two,
   which fell behind the first card. Fixed by putting the eyebrow on the same line:
   `&nbsp;&nbsp;<font …>` instead of `<br><font …>`.
3. **A "NO LICENCE" label sat on the purple rescue loop's stroke.** Zoom. Fixed by
   moving the rescue loop out to the right gutter, then **deleting its own label
   entirely** — the upstream "NO SHOW" already named it. The deletion was the better
   half of the fix.
4. **The BOUND POLICY arrowhead landed in the middle of the retention panel's title
   text.** Full-page. Fixed by entering the target card from its left edge instead of
   its top: `entryd=(0,0.5)` with a long outside route.

**On the inverted TOF/MOF/BOF canvas, this run:**

1. **Two near-parallel verticals, 25px apart, running the height of the MOF band** —
   the gate-1 trunk and the cross-sell return, reading as one confusing rail. Spotted
   on the MOF zoom. Root cause was that the cross-sell return had to thread past a
   card. Fixed by **moving a card, not the line**: "Language routing" went up into
   row 2, which emptied the left of row 3 and let the return come in horizontally on
   a clear lane.
2. **The "LICENSED" edge label sat on the bottom border of the Qualifying questions
   card** — 8px of clearance. Zoom. Fixed by widening the row gap from 22px to 72px
   and adding an explicit label position (`<mxGeometry relative="1" x="0.3">`) to
   slide it along the run.
3. **The lavender no-show loop ran 11px above a card row**, reading as if it touched
   them. Zoom. Fixed by widening that gap to 32px and centring the run.
4. **The gate-2 trunk arrived pointing left into Quote presented's right edge, in the
   same 50px gutter as the quote→app arrow pointing right** — two opposed arrowheads
   24px apart. Zoom. Fixed by rerouting the trunk to enter from the **top** instead,
   which meant shrinking a note by 40px to open a clean vertical lane.

The pattern across all eight: **the fix is almost never "move the line". It is "move
the node, or delete the label".** A line that cannot find a clean route is telling you
the layout is wrong, not the router.

## 7. Scoring

Scored against `vault/business/playbooks/diagram-style/DIAGRAM_STYLE_GUIDE.md`'s
20-point checklist. 8 of the 20 items (zone stack, left/right rails, five rows per
module, two brand logos per row, one dark orchestrator, special nodes C8-C14, real
brand logos, D3 icon coverage) are specific to the agent-system master canvas and have
no meaning on a lifecycle funnel. This is now the **fourth** recorded case of that
genre gap. I scored the 12 applicable items honestly rather than inflating to clear
the 90 gate, and declared two deliberate trades (monochrome, and the ≤2-prose-blocks
cap) with reasons. The standing precedent in `learnings/diagram-canvases.md` is
"never inflate the score to clear the gate" — a skill should carry that forward and
should also carry the genre caveat, so the next agent does not spend a cycle trying
to satisfy eight inapplicable items.
