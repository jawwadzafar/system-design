# Fact check 2: draw-a-system

Page: `content/foundations/draw-a-system.md`. Date: 2026-12-24.
Checker: a different one from round 1.

**Verdict: PASS.**

No claim is not supported. Nothing unverifiable is left unlabelled. The
ledger is honest. Five wording fixes are listed; none blocks.

Scope was narrow by instruction: the three unsupported and five
unverifiable claims of round 1, round 1's fixes A to F, every statement
that is new in `changes-after-round-1.diff` (page and four SVG files), the
"Our own reasoning" list in both directions, and whether the ledger still
lists a use that was cut. Unchanged text was not re-checked.

| Verdict | Count |
|---|---|
| supported | 36 |
| supported with a wording fix | 5 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled; reasoning holds) | 8 |
| Total | 49 |

## The fixes, in order of weight

None blocks. Each gives exact replacement text.

**1. Step 4, "What an arrow means" (claim 38).** The page says its
pictures use dependency arrows. The rule it then states, and the rule the
legends state, is "from the part that asks or sends", which is not the
same thing. The arrow from the main database to the copies follows the
data, and the main database does not rely on the copies. The replies in
the sequence picture run from the part that answers. Replace

> This page's pictures use the first: an arrow runs from the part that
> asks or sends.

with

> This page's box pictures point each arrow from the part that starts
> the exchange, the one that asks or sends. For a read that is the
> dependency direction.

**2. Step 6 (claim 39).** Only the sequence legend states solid for a
request and dashed for a reply. Replace "stated in each legend" with
"stated in its legend".

**3. "Our own reasoning", the sequence item (claim 40).** The open
arrowhead appears only in the running-parts picture, not in the sequence.
Replace "How this page draws a sequence: the layout, a solid line for a
request, a dashed line for a reply, a filled arrowhead for a sender that
waits and an open one for a sender that does not." with

> How this page draws a sequence: the layout, a solid line for a request
> and a dashed line for a reply. In the box pictures, a filled arrowhead
> for a sender that waits and an open one for a sender that does not.

**4. Ledger, Spotify row, "Used for" (claim 41).** Two phrases still carry
the wording round 1 corrected in the body. Replace "tools without
conventions; adopting C4 with three kinds of diagram" with

> digital tools not helping while Spotify had no conventions; adopting
> C4's notation and practices and defining three kinds of diagram of its
> own

**5. "Read or watch next", SE Radio entry (claim 42).** The ledger now
says the transcript was read in full. Replace "Transcript read in part;
not listened to." with "Transcript read in full; not listened to."

## How the check was done

Four sources were requested again today with a plain request and read as
extracted text (`w3m`): the C4 diagrams FAQ, the C4 notation page, the
Structurizr "Why as code?" page and Mermaid's sequence diagram syntax
page. All four answered with status 200. The Object Management Group's
site was not requested: nothing on the page now rests on it, and round 1
recorded its refusal. The four SVG files were read as text. The page and
the SVG files were searched for "UML", "Unified" and "OMG". Step 6
(`content/foundations/design-method.md`) was searched for named
technology. The eight Mermaid lines were counted. Nothing was watched or
listened to; no figure in any source was seen.

## Claims

"R" numbers are round 1's claim numbers.

### (a) Round 1's unsupported and unverifiable claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | R62, R63, R65: sequence layout, solid request, dashed reply, now "our convention" | Step 6 | own inference | No longer credited to UML. Labelled in the sentence and in "Our own reasoning". The sentence on distances between messages (R64) is cut from the body; the SVG keeps "Gaps between messages do not show how long anything takes" as its own legend line | none |
| 2 | R113: the UML row is gone from the ledger | Sources | supported | No row. The specification is in "did not verify and left out", and the own-reasoning item says the researcher read it in part and the site refused the fact checker | none |
| 3 | Nothing on the page or in the SVG files credits UML or rests on it | whole page, four SVG files | supported | Search results: the page has three hits, Fowler's entry title "UmlAsSketch" and the two disclaimers. The SVG files have none. The sentence "This applies to standard notations too" is cut, with its ledger use | none |
| 4 | R115: Structurizr row, access | Sources | supported | Now "full text read (the opening sections by the fact checker)", as fix C. Home page added to the row | none |
| 5 | R117: Pilger 2020 row no longer claims the master diagram | Sources | supported | Row reads "Unlabelled arrows; diagrams showing what and not why". The generic picture is cut from the page and from the row | none |
| 6 | R118: Pilger 2026 row | Sources | supported | Access and uses as fix B, less "sequence diagrams as first specified in UML", correctly dropped because the page no longer says it | none |
| 7 | R123: D2 "which we did not read" | Sources | supported | As fix D | none |

### (b) Round 1's wording fixes

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 8 | R8: "published an account in 2022" | Why this matters | supported | Applied as worded | none |
| 9 | R11: digital tools, Spotify had no conventions | same | supported | Applied as worded | none |
| 10 | R12: "and defined three kinds of diagram of its own" | same | supported | Applied as worded | none |
| 11 | R15, R16: training, little guidance, "ineffective" | same | supported | Applied as worded | none |
| 12 | R20: "made a related point" | The idea | supported | Applied as worded | none |
| 13 | R45: "notation rules and checklist" | Step 3 | supported | Applied as worded | none |
| 14 | R49: "asks you to avoid single words such as 'uses'" | Step 4 | supported | Applied as worded | none |
| 15 | R73, restructured: the page "names costs: the learning curve, the biggest; non-technical authors shut out; and most text formats allowing only automatic layout, so you do not choose where a box sits" | Step 8 | supported | Structurizr page today: "The biggest downside of an 'as code' approach is the increased learning curve"; "does isolate non-technical people and architects that don't write code"; "most 'diagrams as code' formats (PlantUML, Mermaid, dot, etc) do only support automatic layout". The closing clause is the page's gloss; it agrees with the source's contrast, manual layout being to "move them around the diagram canvas". "Most" is kept, so Structurizr's own manual layout is not denied. Nothing is said beyond the source | none |
| 16 | R86: "By C4's advice the copies, the standby and the machine numbers" | Worked example | supported | Applied as worded | none |
| 17 | R104: "can go stale very quickly" | Where it goes wrong | supported | Applied as worded | none |
| 18 | R108: "(about 100 and 600 words)" | Read next | supported | Applied as worded | none |
| 19 | Ledger, C4 row | Sources | supported | General FAQ "in full (by the fact checker)"; "(the name from the checklist)"; "its advice to generate code diagrams or not draw them" added; "for standard notations too" and "a whiteboard for design sessions" removed with the sentences they served | none |
| 20 | Ledger, arc42 row | Sources | supported | "(undated)"; "important use cases and errors" removed with its sentence. First own-reasoning item now "a context section and three views" | none |
| 21 | Ledger, Mermaid row | Sources | supported | "one solid and one dotted" added; matches claim 31 | none |
| 22 | Ledger, SE Radio row | Sources | supported | Access and "Used for" as round 1's ledger finding 4 | none |

### (c) Statements new in the diff

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 23 | Spotify "gives no measure of the result" | Why this matters | supported | A shortening of round 1's claim 14, which found no figure in the post | none |
| 24 | Dependency is which part relies on which; data flow is which way data moves; a program reading from a database: a dependency arrow points at the database, a data-flow arrow away from it; name the choice in the legend | Step 4 | own inference | Labelled in "Our own reasoning". C4 diagrams FAQ today: "This is your choice. Sometimes diagrams work better showing dependency relationships (e.g. uses, reads from, etc), and sometimes data flow (e.g. customer update events)"; "make sure that the description of the line matches the direction of the arrow". C4 gives "reads from" as a dependency label and no worked example of the two directions, so the example is the page's. The reasoning holds | none |
| 25 | A sequence diagram shows messages in order | Step 6 | supported | Mermaid syntax page today: "A Sequence diagram is an interaction diagram that shows how processes operate with one another and in what order." | none |
| 26 | Our four pictures write the machine inside each running part while that fits, and add a fifth when not | The idea | own inference | Labelled in "Our own reasoning". Agrees with the running-parts and sequence pictures and with the stated departure from C4 | none |
| 27 | "We read Mermaid's documentation for sequences only" | Step 8 | supported | Matches the ledger row: the introduction and the sequence syntax page | none |
| 28 | A box picture can be kept as SVG, a text format; the four on this page are, written by hand; title and legend as plain lines | Step 8 | own inference | Labelled in "Our own reasoning". The four files are SVG text. "Written by hand" is the project's statement about its own work and cannot be checked from the files | none |
| 29 | Step 6 chose no technology, so no box names one, and the legend says so | Worked example | supported | Step 6 names no product in the tracker's design. No box in `tracker-running-parts.svg` names one; its legend reads "No technology is named: step 6 chose none." | none |
| 30 | Running-parts alt text: "the same one as on machine 1"; "No technology is named" | same | supported | Agrees with the SVG ("the same program, on machines 2, 3") and with the first of the three things the drawing forced, which is flagged as ours | none |
| 31 | In Mermaid `->>` draws a solid line and `-->>` a dotted one | same | supported | Mermaid table today: `->>` "Solid line with arrowhead"; `-->>` "Dotted line with arrowhead" | none |
| 32 | The sequence is eight lines, with title and legend as plain lines above | same | supported | Eight counted from `sequenceDiagram` to the last message. Three plain lines above. The legend says "dashed" where Mermaid says "dotted"; the same line | none |
| 33 | A parcel's history: "Not stored: built from the scans at each lookup" | Data table | supported | Round 1's suggested wording; agrees with step 6 | none |
| 34 | `zoom-levels.svg`: new title, "Picture 1, level 1", "Picture 2, level 2", "[program]", "[data store]", "stores and fetches scans, waits", legend, and the matching alt text and caption | The idea | supported | Internally consistent; still step 6's first design, one program and one database, marked assumed. The type labels match the running-parts picture | none |
| 35 | `tracker-context.svg`: legend now "the sender waits for the reply" and "Arrows run from the part that asks or sends to the part that answers or receives" | Worked example | supported | Both arrows run from people to the tracker and carry the filled head; agrees with the legend | none |
| 36 | `tracker-running-parts.svg`: "Tracker program (scans)", "Tracker program (lookups)", "the same program", "reads a parcel's scans, waits", new legend lines | same | supported | Five filled arrows and one open one, main database to copies, as the legend and caption say. Every arrow runs from the part that asks or sends | none |
| 37 | `lookup-sequence.svg`: legend line "a point explained in note a" | same | supported | The dot sits at note "a" on the copy's line; the note is present | none |
| 38 | "This page's pictures use the first: an arrow runs from the part that asks or sends" | Step 4 | supported with a wording fix | The second half is true of the three box pictures and is what their legends say. "The first", dependency, overstates it: main database to copies is a send to parts it does not rely on, and the sequence picture's replies run from the answerer | fix 1 |
| 39 | The solid and dashed convention is "stated in each legend" | Step 6 | supported with a wording fix | Stated in the sequence legend and in the plain lines above the Mermaid text. The other three legends have no dashed line | fix 2 |
| 43 | "Most of these come from Pilger's two lists", after the generic picture was cut | Where it goes wrong | supported | Nine mistakes remain; five are credited to Pilger | none |
| 44 | Check yourself 1: a box gives "any technology chosen" | Check yourself | own inference | Agrees with step 3 | none |
| 45 | Check yourself 3: "whether arrows mean dependency or data flow" | same | own inference | Agrees with step 4 | none |
| 46 | "Draw the slow levels yourself" | Where it goes wrong | own inference | Labelled; the next clause is credited to C4 in the ledger | none |

### (d) "Our own reasoning" and the ledger

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 40 | Own-reasoning item on how the page draws a sequence, including filled and open arrowheads | Sources | supported with a wording fix | The convention is the page's and is so labelled. The open arrowhead belongs to the running-parts picture, not the sequence | fix 3 |
| 41 | Ledger, Spotify row: date, access, uses | Sources | supported with a wording fix | Date and access as round 1's ledger finding 3. Two use phrases keep the wording that fix E corrected in the body | fix 4 |
| 42 | SE Radio entry: "Transcript read in part" | Read next | supported with a wording fix | The ledger row now says the transcript was read in full by the fact checker. The two disagree | fix 5 |
| 47 | The three other new own-reasoning items: the database example and arrow direction; the machine inside each part; SVG and plain lines | Sources | own inference | Each matches a statement in the body (claims 24, 26, 28). No listed source states any of them | none |
| 48 | Nothing credited to a source in the changed text is the page's own | whole diff | supported | The changed credits are claims 8 to 18 and 25, 27, 31. Each was found or is round 1's wording | none |
| 49 | The ledger lists no use that was cut | Sources | supported | Cut from the page: the whiteboard advice, "detail is not the point", the checklist's yes-or-no form, the standard-notations sentence, arc42's candidates, the data flow diagram remark, the generic picture, the failed step 3, all UML statements. No row still lists any of them. The checklist, the context instruction and the Tooling page (read, now carrying no claim) are correctly described | none |

Numbers run 1 to 49; the tables group them by part, so 40 to 42 sit in
part (d).

## Ledger findings

1. The ledger is honest. Every access level changed since round 1 matches
   what round 1's checker reported reading, and each such change carries
   "by the fact checker".
2. UML is handled as `docs/sources.md` requires: the claims that rested on
   it are cut or restated as the page's own, and the page says who read
   the specification and that the fact check could not reach it.
3. Spotify row: fix 4. SE Radio entry under "Read or watch next": fix 5.
4. No source at `model memory` or `secondary summary` carries a claim. No
   talk or recording is implied to have been watched or heard.
5. I read nothing more fully than the ledger records, so no level needs
   raising on this round.

## Link findings

The four addresses requested today answered 200 and showed the page named:
the C4 diagrams FAQ, the C4 notation page, the Structurizr "Why as code?"
page and Mermaid's sequence syntax page. The Structurizr home page link is
new in the ledger; round 1 opened that address and I did not. No other
link changed. The four SVG paths in the page exist.

## Honesty rules

- No new quotation. The two short marked ones are unchanged.
- No figure is copied; the four pictures are the project's own.
- No new number apart from "(about 100 and 600 words)", which is round 1's
  count. The tracker's figures remain marked assumed on every picture.
- No invented number was found in the changed text.

## What could not be checked, and why

- **The UML specification.** Not requested this round. No claim rests on
  it.
- **"Written by hand"** (claim 28). A statement about how the project made
  its own files.
- **The Structurizr home page**, as noted under links.
- **Unchanged text**, by instruction.
