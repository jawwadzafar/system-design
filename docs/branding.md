# Branding

Name, voice, colour, type and logo. The tokens live in
[../brand/tokens.css](../brand/tokens.css); this page explains them.

## Name and tagline

**Loadbearing.** One word, capital L only. Never "LoadBearing" or "Load Bearing".

**Title:** Loadbearing: System Design. This is the full title, used in the
browser tab, the README heading and anywhere the name stands alone and must
say what the handbook is about. The repository is `system-design` and the
site is at https://jawwadzafar.github.io/system-design/. In running text the
short name "Loadbearing" is enough.

**Tagline:** The decisions that hold a system up.

**One-line description:** System design judgment for engineers short on time.

The metaphor is structural engineering: load, beams, columns, what holds and
what gives. Use it in the name, the mark and the diagrams' vocabulary of
"load" and "failure". Do not stretch it in prose. One structural image per
page at most; the writing is about software.

## Voice

The voice of a senior engineer explaining a decision to a colleague they
respect, with ten minutes and a whiteboard.

| We are | We are not |
|---|---|
| Direct: we give a verdict | Hedging: "it depends" with no condition |
| Plain: short common words | Academic or jargon-first |
| Calm: failure as mechanism | Dramatic or fear-selling |
| Honest: we say what we did not verify | Confident beyond the evidence |
| Respectful: no talking down | Chatty, cute or hyped |

Samples:

- Yes: "Do not add a cache to hide a slow query. Fix the query."
- Yes: "We could not find a published number for this. Measure your own."
- No: "Caching is a powerful technique that can supercharge your app."
- No: "It depends on your use case."

The full writing rules are in [writing-standard.md](writing-standard.md).

## Colour

The palette is the building site: paper and ink, one structural colour, and
a small set of roles for diagrams.

| Token | Light | Dark | Role |
|---|---|---|---|
| `--lb-paper` | `#FAF8F4` | `#14171A` | Page background |
| `--lb-panel` | `#F1EDE5` | `#1C2024` | Cards, code, the short-answer box |
| `--lb-rule` | `#DAD5CB` | `#343A40` | Hairlines, borders, gridlines |
| `--lb-ink` | `#1B1F23` | `#ECE9E3` | Text and diagram strokes |
| `--lb-muted` | `#5B6268` | `#A3A8AD` | Captions and secondary labels |
| `--lb-oxide` | `#B5411A` | `#F0834F` | Brand. Links, the mark, the one thing to notice |
| `--lb-steel` | `#1F6FB2` | `#5AA5E6` | Diagrams: the normal path, the part being added |
| `--lb-fail` | `#C01F45` | `#F0668A` | Diagrams: a failure |
| `--lb-ok` | `#2E7D4F` | `#5BBF86` | Diagrams: a defence working |
| `--lb-warn` | `#9A5B00` | `#E0A030` | Diagrams: a risk |

**Oxide** is the red-orange primer painted on structural steel. It is the only
brand colour, and it is used sparingly: links, the mark, and at most one
highlighted element per diagram.

### Contrast, measured

WCAG contrast ratio of each colour against the page surface (first number) and
against the panel surface (second). Text needs 4.5 or more; diagram lines and
large labels need 3 or more.

| Token | Light | Dark |
|---|---|---|
| ink | 15.6 / 14.2 | 14.9 / 13.5 |
| muted | 5.8 / 5.3 | 7.5 / 6.8 |
| oxide | 5.3 / 4.8 | 6.9 / 6.3 |
| steel | 5.0 / 4.5 | 6.8 / 6.2 |
| fail | 5.6 / 5.1 | 6.0 / 5.4 |
| ok | 4.8 / 4.3 | 7.9 / 7.2 |
| warn | 5.1 / 4.7 | 7.9 / 7.2 |

`ok` on the light panel is 4.3, so green text on a panel is not allowed in
light mode; use ink text with a green marker. These ratios were computed with
the WCAG 2 formula on 2026-12-24 and must be recomputed if a value changes.

### Rules

- Colour is never the only signal. A failure path is red **and** dashed or
  marked with a cross. Oxide and red look alike to readers with red-green
  colour blindness, so they never carry different meanings side by side
  without a second cue.
- Body text is ink. Coloured text is for links only.
- Dark mode has its own selected values. It is not an inverted light mode.

## Type

System fonts, for three reasons: the page appears with no font download on a
weak connection, the text looks native on every phone, and there is no licence
to manage.

- Text: `ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, ...`
- Code: `ui-monospace, "SF Mono", "Cascadia Code", Menlo, Consolas, monospace`
- Body size 17px, line height 1.6, maximum line length about 34rem.
- Headings: weight 700, sentence case, tight letter spacing. No all-caps.
- Numbers in tables use tabular figures.

A self-hosted display face for headings would give the brand more character.
That is an owner decision; see [owner-decisions.md](owner-decisions.md).

## Logo

Files: [../brand/logo-mark.svg](../brand/logo-mark.svg) (the mark) and
[../brand/logo.svg](../brand/logo.svg) (mark and wordmark). Both are original
SVG, drawn for this project, and switch colours in dark mode.

![The Loadbearing mark](../brand/logo-mark.svg)

**The mark:** two columns hold a beam; a wedge of load rests on the beam. The
structure is ink, the load is oxide. It reads as a diagram of the name, and at
small sizes as a sturdy glyph.

**The wordmark:** "Loadbearing" in the system sans at weight 700, set to the
right of the mark. Because the text uses system fonts, its exact shape varies
by device. If the owner wants a fixed wordmark, the letters need converting to
outlines in a chosen typeface.

Rules:

- Clear space around the mark: at least the width of one column on each side.
- Minimum size: 20px for the mark.
- Do not recolour, rotate, outline or add effects. On a coloured background,
  use the single-colour version (all ink or all paper).
- The favicon is the mark alone.

## Illustration and diagrams

No stock art, no decorative illustration, no generated raster images. Every
picture explains something. The style is in
[visual-standard.md](visual-standard.md).

## Naming conventions in the product

- A page is a **decision**. The practice pages are **drills**.
- The collection is "the handbook" in running text.
- Section names are fixed; see [writing-standard.md](writing-standard.md).
