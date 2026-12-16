# Renderers — pick one, and know its traps

## Which renderer

| User said | Use | Why |
|---|---|---|
| draw.io, .drawio, "editable", "I want to move things" | **Python generator emitting mxGraph XML** | The only route that gives a real editable file |
| nothing about format, wants to look at it | `diagram-design` skill (HTML + inline SVG) | 54 visual types, exporters, its own checks |
| a live board to rearrange together | tldraw via `~/senlik/code/diagram-canvas` | `scripts/drawio_to_board.py` converts a .drawio into editable native shapes |

**The `diagram-design` skill cannot emit .drawio.** It produces self-contained HTML with inline
SVG; `scripts/drawio_extract.py` is an IMPORTER. It has been described as "stacking on top of"
the house style guide twice, and that was wrong both times. What to take from it regardless of
renderer: its connector rules (orthogonal only, label gap, no overlaps, fan attach points, never
route behind a non-endpoint box, mask before node) and its deletion discipline.

## The .drawio route

A Python generator next to the output, in a `build/` folder, with helpers `panel()`, `card()`,
`note()`, `station()`, `edge()`. One `<diagram>` element per page. Plain mxGraph XML.

### Traps, each of which cost a render cycle

1. **HTML labels must be XML-escaped inside `value=`.** drawio stores `&lt;b&gt;`, not `<b>`.
   Emitting raw tags gives a file that drawio's parser and `xml.etree` both reject with
   "not well-formed, invalid token". Build the label with real tags and real unicode, then
   `escape(lab, quote=True)` the whole string ONCE at emit time. Do not pre-escape the inner
   text and then add tags: that double-escapes anything you wrote by hand.
2. **The viewer preview attribute.** `json.dumps(json.dumps(cfg))` renders a blank page with
   "Expected property name or '}' in JSON at position 1". One dump, html-escaped:
   `data-mxgraph="` + `html.escape(json.dumps(cfg), quote=True)` + `"`.
3. **Base64 images.** `shape=image;image=data:image/svg+xml,<b64>` works. Leaving `;base64` in
   the style string breaks style parsing, because the `;` is the style delimiter.
4. **Fonts.** `Inter` and `JetBrains Mono` fall back to a serif face in the drawio viewer and on
   most client machines. Use `Helvetica` and `Courier New`.
5. **A plain `.drawio` opened as `file://` renders as a static blank snapshot.** The viewer
   script does run from a `file://` page, so the fix is to wrap the XML in a viewer HTML page.
   That is what `scripts/preview_drawio.py` does.
6. **The viewer fetch times out roughly 1 run in 3.** Retry three times rather than debugging it.
   The script already does.

### The render-and-look loop

```bash
python3 scripts/check_drawio.py out.drawio     # deterministic: does it parse, any known trap
python3 scripts/preview_drawio.py out.drawio out.png
# then READ out.png and fix what you see. Expect three passes.
```

Defects a parser can never catch, all four seen on one real diagram:

- a cycle-closing line running straight through two cards. Fix: reroute down an outer gutter.
- a panel eyebrow clipped by its own first card. Fix: eyebrow on the same line as the panel
  title, not a `<br>` under it.
- an edge label sitting on a neighbouring loop's stroke. Fix: move the loop to the other gutter,
  then delete the label if an upstream node already names it.
- a trunk arrowhead landing in the middle of a panel's title. Fix: enter the target card from
  its left edge, not its top.

**Deletion beats nudging.** When two elements crowd, the first question is which one is
redundant. On a linear chain, node N's input label just repeats node N-1's output label: drop
every input chip and the crowding goes with it.
