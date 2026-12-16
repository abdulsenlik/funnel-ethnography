# Scoring a funnel diagram honestly

The house guide is `~/senlik/vault/business/playbooks/diagram-style/DIAGRAM_STYLE_GUIDE.md`.
It describes ONE genre: the agent-system master canvas, a subway map of modules and tools around
a dark orchestrator. Its 20-point checklist assumes that genre.

## The genre gap

A funnel, lifecycle, sitemap, timeline or process pipeline has no modules, no tool rows and no
orchestrator. Eight of the twenty items have no meaning on one:

3 zone stack · 4 left/right rails · 7 five rows per module · 8 two brand logos per row ·
9 one dark orchestrator · 10 special nodes C8-C14 · 11 real brand logos · 12 D3 icon coverage

Scored strictly against all twenty, a good funnel lands near 58 and a good sitemap near 58. That
is the checklist being wrong about the genre, not the diagram being bad.

## What to do

1. Score only the applicable items. Report it as "N/100 on the M applicable items (X/Y raw)".
2. **Name the items you dropped and why.** A score with no dropped-item list is not auditable.
3. Name anything you traded away on purpose, with the reason. Two that recur:
   - **Item 18, monochrome plus logo colour.** When build status (LIVE / BUILT / TO BUILD /
     GATED) is the whole message, colour has to carry it. Self-labelled pills at the top beat a
     legend box.
   - **Item 19, at most two prose blocks.** When the brief requires every unknown labelled as a
     GAP, a labelled gap needs a sentence.
4. **Never inflate a score to clear the 90 gate.** A reported 90 that is really 75 destroys the
   only thing the score is for.

## What always applies, whatever the genre

Keep the visual language even when you drop the structure: orthogonal lines with right-angle
legs, triangle arrowheads only at entry into a node, rounded cards, one to three word labels,
no legend box, at most four marks per element, text that names rather than explains.

## Standing open loop

Three recorded cases now argue that global rule 4j should read "every SYSTEM map follows
DIAGRAM_STYLE_GUIDE", with trees, sitemaps, timelines, funnels and before/after comparisons
taking its visual language and skipping its structural checklist. That wording change is
Abdul's call and has not been made. Until it is, declare the drop every time.
