---
name: funnel-ethnography
description: Build a funnel, lifecycle or growth-system diagram that is grounded in evidence instead of invented. Use when asked to "map the funnel", "visualize the funnel", "diagram our growth system", "TOF MOF BOF", "customer journey map", "lifecycle map", "make a draw.io of the funnel", or to chart how a client or venture actually acquires, converts and retains. Runs a four-phase method: mine our own past sessions and vault first, then field-verify the live state, then build a fact ledger where every node is CONFIRMED, INFERRED or GAP, then render editable .drawio and look at it before shipping. Do NOT use for a pure visual-type diagram with no research phase (use diagram-design), for marketing-funnel theory and copy frameworks (use saini-marketing-funnels), or for an audit score of a prospect site (use aipple-full-stack-audit).
metadata:
  author: Abdul Senlik
  version: 1.0.0
  category: research-and-diagrams
  born: 2026-12-15 (an insurance agency growth-system map)
---

# funnel-ethnography

A funnel diagram is a claim about how money actually moves. Draw it from memory and you
ship a confident lie that someone then builds on. This skill makes the research the first
half of the job and the drawing the second, and makes every node declare how well it is known.

**The one rule everything else serves:** no node enters the canvas without a status and a
source. A labelled gap beats a confident wrong fact, every time.

## When this fires

Any request to map, visualize or chart a funnel, journey, lifecycle or growth system for a
real business, ours or a client's. If the subject is real, Phase 1 is mandatory. Skip it only
when the subject is hypothetical and the user says so.

## Phase 0 — scope and contract (5 minutes, never skipped)

1. Name the subject precisely. One business, one system.
2. Register the artifact contract before any research:
   `python3 ~/snlk/_tools/agent-artifacts.py register <slug> --out <absolute output path>`
   A prose report is not evidence. Only the file is.
3. Decide output format from the user's words. `.drawio` if they said draw.io, editable, or
   "I want to move things". HTML/SVG only if they did not. **The `diagram-design` skill cannot
   emit .drawio** — its draw.io support is an importer. See `references/renderers.md`.
4. Place the output by topology: diagrams and media to `~/senlik/assets/...`, research notes
   to `~/senlik/vault/...`, generator code next to the diagram in a `build/` folder.

## Phase 1 — ethnography: mine what we already know, before the open web

We have usually already learned the answer and forgotten where. Search our own record first.
Cheap, local and precise before expensive and remote. Full route with the known dead ends in
`references/research-routes.md`.

1. **`grep -ril <subject> ~/senlik ~/snlk`**, the very first call. **Never trust a folder path
   given in the brief.** Client folders are numbered (`0015-acme-insurance`) and the bare-name
   folder is often an empty decoy left by an earlier session. Trusting the brief's path once
   would have produced "no prior research exists" with 24 files sitting one directory away.
   Let the filesystem say where the folder is.
2. **Read that folder directly**, `index.md` first, then the owner-questions, site-content,
   knowledge-base and offer files. On a real client this is usually most of the answer.
3. **qmd** across the vault and old knowledge: `mcp__plugin_qmd_qmd__query` with a `lex` AND a
   `vec` sub-query, then `get`. Its job is to find the note OUTSIDE the client folder, which is
   what turns "one source says" into "sources agree". Never browse folders.
4. **claude-mem** `search`, then `timeline`, then `get_observations`. Three steps, not one.
5. **Session transcripts**: `mcp__ccd_session_mgmt__search_session_transcripts`.
6. **Standing directives**: `vault/business/findings.md`, then grep
   `vault/business/learnings/` for the subject AND for the routes you are about to use. The
   learnings file records what is already proven to fail. Rediscovering a wall is the most
   expensive thing an agent does.

**The list is a menu, not a checklist.** Stop as soon as two independent sources agree, or when
the fact is a GAP. Running every route after the answer is settled is waste.

**Budget accordingly: the research is the cheap half.** A real client map took under a dozen
tool calls to research and three render passes to draw. If research is eating the session, you
are probably rebuilding something the vault already holds.

Write what you find into a research note as you go, each fact with the file it came from. Do not
hold it in your head and summarise later.

## Phase 2 — field research: verify the live state yourself

What the vault says was true when it was written. The funnel is about now.

- Fetch the live site, landing pages and booking links with the `scrapling` ladder
  (`extract get`, then `fetch`, then `stealthy-fetch`). Never WebFetch, never curl.
- **Check tracking in the RENDERED html, never in raw source.** Rung 1 misses tags injected by
  GTM or JS. `extract fetch <url> x.html --network-idle`, then grep `fbq(`, `facebook.com/tr`,
  `connect.facebook.net`, `gtag(`. Never claim "no pixel" from rung 1.
- Click the conversion surfaces. Dead `tel:` links, template placeholder emails and forms with
  no destination are the single most common finding, and they belong on the canvas as red
  dead-ends, not in a footnote.
- "Could not fetch" is a different status from "found nothing". Never collapse the two.

## Phase 3 — the fact ledger

Every fact gets exactly one epistemic label and one source. This is the artifact the diagram
is generated from, and it is worth more than the diagram.

| Label | Means | Rule |
|---|---|---|
| **CONFIRMED** | Two or more independent sources agree, or you verified it live today | Cite all of them |
| **INFERRED** | One source only, or implied by something else | Say what it was inferred from |
| **GAP** | Not found | Never fill a GAP with a plausible guess |

Then label every NODE with its build status, because a funnel drawn in one colour implies it
all exists:

- **LIVE** — verified working today
- **BUILT** — delivered, live status unconfirmed
- **TO BUILD** — in the plan, does not exist
- **GATED** — blocked on someone else's answer or access

If most of the funnel is TO BUILD, that is the finding. Say it in the first line of the report.

**A plausible number is more dangerous than an empty box.** A conversion column filled with
industry benchmarks makes the diagram look finished and is a lie. Left empty and labelled GAP,
the same column becomes the argument for building the tracking first. The honesty does work.

**An advertised fact is not a verified fact.** Licence lists, carrier names, certifications,
states covered: three sources agreeing on a marketing service area still do not make a licence
list. Record the number AND the caveat, and draw it as a gate rather than a guarantee. Written
flat on the canvas, it becomes something the client builds landing pages on.

## Phase 4 — ledger to node list

1. Write the research note FIRST, sectioned by what the diagram will need. Writing it first
   forces the gaps to surface while they are still cheap to handle.
2. Walk the stages and ask, per stage, **"what node does the research actually support here?"**
   Never "what belongs in a funnel". That question is the whole difference between this and a
   template.
3. **A node with no supporting fact is drawn, not deleted.** Deleting it hides the question;
   drawing it red asks it.
4. One node per thing that can independently break. Collapse any two that always travel together.
5. **Every node gets exactly one status token.** If you cannot pick one, the fact is not settled:
   go back to step 2 rather than guessing.
6. Mark the prerequisite nodes: no inbound edge, everything downstream needs them (pixel, CRM, a
   date store). These are usually missing and usually drawn as if present.
7. Find the loop. A lifecycle diagram that only goes left to right is wrong about the business:
   look for the cross-sell, renewal and referral edges that feed the top.
8. Budget the canvas. Over about 40 cards a reader stops reading. Delete before you shrink.

## Phase 5 — render, then LOOK

`references/renderers.md` has the working routes and the traps that each cost a render cycle.
For `.drawio`, do not hand-write XML. Import the bundled builder:

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from mxgraph import Canvas
c = Canvas("Subject — the whole growth system", "one line on what it claims", "research YYYY-MM-DD")
p = c.panel(60, 140, 400, 300, "1 · Demand", "by product and region")
a = c.card(80, 180, 300, 52, "Meta ads", "by product, by region", "TO BUILD")
c.edge(a, b); c.write("out.drawio")
```

It carries the house colours, the status pills, the contrast-safe muted grey, the fonts that
survive the drawio viewer, and the escaping rule that is the commonest way a generated .drawio
comes out broken. Keep the generator in a `build/` folder beside the output so the diagram can
be regenerated rather than hand-patched.

**Then look at it. A file that parses is not a file that renders.**

```bash
python3 <skill>/scripts/check_drawio.py  out.drawio          # parses? known traps?
python3 <skill>/scripts/preview_drawio.py out.drawio out.png # renders to a real PNG
```

Read the PNG yourself and fix what you see. Expect three passes. Defects that only a human eye
or a model eye catches, never a parser: a line crossing a card, a clipped eyebrow, a label
sitting on another edge's stroke, an arrowhead landing in a panel title. Never ship a visual
the user has not seen rendered, and never iterate twice on an unobserved render.

## Phase 6 — score honestly, then write back

1. Score against the house guide
   (`~/senlik/vault/business/playbooks/diagram-style/DIAGRAM_STYLE_GUIDE.md`), but **only on the
   items that apply to this genre.** A lifecycle funnel has no modules, no orchestrator and no
   brand-logo rows: 8 of its 20 items are meaningless here. Report the score on the applicable
   items, say which you dropped and why, and name any you traded away on purpose.
   **Never inflate a score to clear a gate.** See `references/scoring.md`.
2. Append anything that surprised you to `vault/business/learnings/diagram-canvases.md`, the
   same session. One file, append to its log.
3. If a route or this skill taught the wrong thing, fix the skill in the same session. The
   learnings file is the incident record; the skill is what the next agent actually reads.

## Report shape

- The headline fact, not the file list.
- The two or three things the research pinned down, each with its source.
- What is GAP and what it blocks.
- File paths in full, the rendered PNG attached.
- The style score on applicable items, with the dropped items named.
- Only what the owner can decide.

## Examples

**"Map an insurance agency's whole growth system as a draw.io"** — Phase 1 found 11 states in three
agreeing sources and 3 of 6 lines of business confirmed. Phase 2 found the footer `tel:` link
still a placeholder and zero tracking installed, neither of which was in the vault. The ledger
turned those into a red dead-end node and a pixel prerequisite node. Most of the funnel scored
TO BUILD, which became the first line of the report.

**"Visualize the TOF MOF BOF version of the same chart"** — no new research. The ledger already
existed, so this is a Phase 4 regroup and a Phase 5 render against the same facts.

A full worked account of one real run, including the routes tried in order, what each cost,
and the four layout defects caught by looking, is in `references/worked-example.md`.

## Troubleshooting

**The subject's folder is empty.** Client folders are numbered. Search for the name, not the
path you assumed.

**Every source is one blog quoting another blog.** That is INFERRED at best. Say so and score
the evidence thin.

**The style guide scores the diagram near zero.** You are in a genre the guide does not cover.
Take its visual language, drop its structural checklist, and say which you dropped.

**Playwright is missing and the renderer's export script dies on import.** Do not write "not
visually reviewed". Use `scripts/preview_drawio.py`, which runs Playwright out of the scrapling
tool venv and does not need a system install.
