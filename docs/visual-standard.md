# Visual standard

How diagrams, charts and images are made. The diagrammer follows it; reviewers
check against it.

## Principles

1. **Every picture explains one thing.** If it needs a paragraph to decode, it
   is two pictures or none.
2. **Phone first.** A diagram is designed at 360 CSS pixels wide and must be
   readable there without zooming.
3. **As code.** Diagrams are Mermaid or hand-written SVG, kept in the repo next
   to the page, so they diff, review and restyle like text.
4. **Light and dark.** Every visual is checked in both.
5. **Original.** Drawn for the page. Never traced or copied from a source.

## Which tool for which picture

| Picture | Tool | Why |
|---|---|---|
| A single path of steps, a short sequence of calls | **Mermaid** | Fast to write, lives in the Markdown, renders on GitHub and on the site |
| A decision flow with side exits, a loop | **Hand-written SVG** | Mermaid shrinks or tangles these at phone width (see below) |
| Chart of numbers | **Hand-written SVG** | Full control of axes, labels and colours |
| Concept illustration, a comparison drawn to scale, the logo | **Hand-written SVG** | Mermaid cannot lay these out well |
| Large architecture layouts, if ever needed | **D2**, exported to SVG | Better automatic layout than Mermaid for many boxes |

Raster images are not used. If one would help, record the need in
[status.md](status.md); do not sign up for or pay for any service.

## Phone-first constraints

- **Vertical flow.** Flowcharts run top to bottom (`flowchart TD`). Left to
  right is allowed only with four or fewer short boxes.
- **At most seven boxes** in one diagram. More means split it: a small picture
  first, then a detail.
- **Sequence diagrams: at most four participants and eight messages.**
- **Labels of at most four words**, plain words first, real name second.
- **Text in SVG is at least 13px at 360px wide.** In practice: with a
  `viewBox` 360 wide, no `font-size` below 13.
- **SVG charts use `viewBox="0 0 360 H"`** and scale by width. No fixed pixel
  width on the image.
- **No tooltips for meaning.** A phone has no hover. Everything needed to read
  the chart is printed on it, and its numbers are given in the text or a small
  table beside it.

### What the exemplar taught us

Rendering the first page at 390px showed two things Mermaid does badly on a
phone, and they are now rules:

- **A flow with side exits becomes a hand-written SVG.** A Mermaid decision
  flow with "no" branches grows wide, and is then scaled down until its text
  is about 10px. The exemplar's three-question diagram is SVG for this reason.
- **No diamonds.** A question goes in a rounded box. Diamonds waste most of
  their area and shrink the text.
- **No criss-crossing arrows.** If three boxes need five arrows, redraw it as
  a single path from top to bottom.

- **A loop is a hand-written SVG too.** In Mermaid the return arrow was thin
  and its label floated away from the line; the reviewer took a moment to see
  that it was a loop. The SVG version draws the return path dashed and red,
  with its label beside it.
- **Yes and no labels are ink and bold**, not small grey text.
- **Every outcome box says what to do**, in words the page has already used.

Mermaid remains right for a single top-to-bottom path with at most one fork.
The exemplar has one Mermaid diagram and three SVG files.

## Colour roles

From [branding.md](branding.md). Use the role, never a raw colour chosen for
looks.

| Role | Token | Second cue (required) |
|---|---|---|
| Structure: boxes, arrows, text | `--lb-ink` | none |
| The normal path, or the part being added | `--lb-steel` | solid line |
| A failure | `--lb-fail` | dashed line, or a cross |
| A defence working | `--lb-ok` | a tick, or a label |
| A risk | `--lb-warn` | a label |
| The one thing to notice | `--lb-oxide` | at most one per diagram |

Chart series use `--lb-series-1`, `-2`, `-3` in that fixed order. Three series
is the limit; more means small multiples or a table. The three were checked
with the palette validator from the data-visualisation method the project
follows: adjacent-pair separation under simulated colour blindness, a
lightness band, and 3:1 contrast against the surface, in light and in dark,
on 2026-12-24. Re-run the check if a value changes.

## Mermaid rules

- One diagram, one idea, introduced by a sentence that says what to look at.
- Quote any label containing punctuation. Use `<br/>` for line breaks.
- Do not set colours with `style` or `classDef` in page source. The site theme
  maps Mermaid to the tokens, so diagrams stay correct in both modes. On GitHub
  they render with GitHub's own theme, which is acceptable for preview.
- To mark a failure path, use a dashed arrow (`-.->`) and a label that says
  what fails. To mark the normal path, a solid arrow.
- A sequence diagram uses `autonumber` only when the text refers to step numbers.

## SVG rules

- Hand-written, small, and readable as source. Comments mark each part.
- Colours come from classes defined once in a `<style>` block in the file,
  with a `@media (prefers-color-scheme: dark)` block giving the dark values.
  This makes the file correct both when embedded as an image and on its own.
- `role="img"` with a `<title>` and `<desc>`. The `<desc>` states the
  conclusion, not the appearance.
- Fonts: the system stack from the tokens. No embedded fonts.
- Lines 2px for data, 1px for gridlines and axes. Markers at least 8px across.
- Gridlines are solid hairlines in the rule colour. A reference line (a limit
  or threshold) is dashed, in the muted colour, and labelled with its name and
  value.
- Text is ink or muted, never a series colour. A coloured mark next to the
  label carries identity.
- Direct labels on the lines or bars, sparingly: the end point or the one value
  the text is about. No legend when direct labels do the job.
- One y-axis. Never two scales on one chart.
- Any simulated or illustrative data is labelled as such on the figure itself.

## Charts: choosing the form

- A single number is a sentence, not a chart.
- How one quantity changes with another: a line.
- Comparing a few amounts: horizontal bars, sorted, value at the bar's end.
- Parts of a whole across a few cases: stacked bars with a gap between
  segments, at most three segments.
- Orders of magnitude (latency of memory, network, disk): bars on a labelled
  log scale, or better, a table. Say on the figure that the scale is log.

## Alt text and captions

- Alt text says what the picture shows and concludes: "Backend load falls in
  a straight line as hit ratio rises; at 90% the database sees one tenth of
  the reads."
- A caption under the figure names it and gives the source of any data, or
  says "derived" or "illustrative".

## Files

```text
content/decisions/<slug>.md          the page, Mermaid inline
content/assets/<slug>/<name>.svg     SVG charts and illustrations
```

SVG file names say what the picture shows: `hit-ratio-vs-backend-load.svg`.

## Checks before review

1. Render the page at 360px and at 1280px, in light and in dark. Look at it.
2. No text below 13px at 360px. No label cut off or overlapping.
3. Every colour is a token. Every failure has a second cue.
4. Alt text and caption present. Data source stated.
5. The numbers in the chart match the numbers in the text.

How step 1 is done today, before the site exists, is described in
[build-plan.md](build-plan.md) under "Previewing a page".
