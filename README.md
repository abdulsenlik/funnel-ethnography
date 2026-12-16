# funnel-ethnography

A skill for drawing a funnel you can defend.

A funnel diagram is a claim about how money actually moves through a business. Drawn from
memory it is a confident lie that someone then builds a budget on. This skill makes the
research the first half of the job and the drawing the second, and makes every node on the
canvas declare how well it is known.

## The method

1. **Scope and contract.** Register the output file before any research. A prose report is not
   evidence, only the file is.
2. **Ethnography.** Mine our own record first: the vault index, session memory, transcripts,
   the client folder, standing directives, and the incident log of what is already proven to
   fail. We have usually learned the answer already and forgotten where.
3. **Field research.** Verify the live state yourself. What the notes say was true when they
   were written; the funnel is about now. Check tracking in the rendered HTML, click the
   conversion surfaces, and keep "could not fetch" separate from "found nothing".
4. **The fact ledger.** Every fact is CONFIRMED, INFERRED or GAP, with its source. Every node
   is LIVE, BUILT, TO BUILD or GATED. A labelled gap beats a confident wrong fact.
5. **Ledger to nodes.** One node per thing that can independently break. Mark the prerequisites
   everything downstream needs and that are usually drawn as if present. Find the loop.
6. **Render, then look.** A file that parses is not a file that renders. Three passes.
7. **Score honestly and write back.** Score only the checklist items that apply to the genre,
   name the ones you dropped, and never inflate to clear a gate.

## Install

```
/plugin marketplace add <this repo>
/plugin install funnel-ethnography@funnel-ethnography
```

Or symlink the skill folder straight in:

```bash
ln -s ~/senlik/code/funnel-ethnography/skills/funnel-ethnography ~/.claude/skills/funnel-ethnography
```

## What is in the bundle

- `skills/funnel-ethnography/SKILL.md` — the method, about 1,600 words, always loaded
- `references/research-routes.md` — the retrieval order, the live-state checks, and the walls
  that have already been paid for once
- `references/renderers.md` — which renderer for which request, and six traps that each cost a
  render cycle
- `references/scoring.md` — how to score a diagram in a genre its style guide was not written for
- `references/worked-example.md` — one real run end to end: routes in the order tried, what each
  cost, how each fact was classified, and the four defects that only looking caught
- `scripts/mxgraph.py` — the .drawio builder: panels, cards, notes, stations, orthogonal edges,
  status colours and the escaping rule, so no diagram is hand-written as XML
- `scripts/check_drawio.py` — deterministic pre-render checks, no dependencies
- `scripts/preview_drawio.py` — renders a .drawio to PNG so it can actually be looked at

## Credits

The skill structure follows [metaskills/skill-design-guide](https://github.com/metaskills/skill-design-guide)
(Ken Collins): frontmatter as what plus when plus triggers plus negative triggers, SKILL.md under
5,000 words with detail in `references/`, and a bundled script wherever a check must be
deterministic rather than interpreted.

The write-back loop and the progressive-disclosure budget come from
[rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all)
(Eoghan Henn, CC BY 4.0): friction observed in a session becomes a skill edit, and the
always-loaded layer stays lean because it is paid for every session.

The documentation-first shape, where each SKILL.md is a workflow a human could run by hand and
the automation is a side effect, comes from
[coreyhaines31/makerskills](https://github.com/coreyhaines31/makerskills) (Corey Haines).

MIT.
