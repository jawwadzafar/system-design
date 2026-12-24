---
name: make-diagram
description: Create or fix the diagrams and charts for a Loadbearing page as Mermaid or hand-written SVG, phone-first and correct in light and dark. Use after a page is drafted, or when a review reports a visual problem.
---

# Make the diagrams for a page

Input: a slug.
Output: Mermaid blocks in `content/decisions/<slug>.md`, and SVG files in
`content/assets/<slug>/`. Change no prose except alt text and captions.

Read first: `docs/visual-standard.md`, `docs/branding.md` (colour), and the
exemplar's assets in `content/assets/add-a-cache/`.

## Steps

1. **Decide what each picture must make obvious.** One sentence each. If a
   sentence in the text already does it, there is no picture.
2. **Choose the tool** from the table in the visual standard. A single path or
   a loop: Mermaid. A chart, or a flow with side exits: hand-written SVG.
3. **Draw for 360 pixels.** Vertical flow, at most seven boxes, labels of at
   most four words, no text under 13px, no diamonds, no crossing arrows.
4. **Use roles, not colours.** Tokens from `brand/tokens.css`. A failure is
   dashed or crossed as well as red. At most one oxide highlight.
5. **SVG files**: `viewBox` 360 wide; a `<style>` block with classes and a
   dark-mode media query; `role="img"`, `<title>` and `<desc>`; system fonts;
   comments marking each part.
6. **Charts**: follow "Charts: choosing the form". One axis. Direct labels.
   Print "derived" or "illustrative" on the figure when the data is not
   measured. The chart's numbers must equal the numbers in the text.
7. **Write alt text and a caption.** Alt text states the conclusion.
8. **Render and look.** At 360 to 390 pixels and at desktop width, light and
   dark. Check for small text, cut-off labels, overlaps, and wrong colours in
   dark mode. Fix and render again. Say in your reply what you rendered with.

## Rules

- Original work only. Never copy or trace a figure from a source.
- No raster images. If one would help, say so for `docs/status.md`.
- If the series colours change, re-run the palette check described in the
  visual standard.
