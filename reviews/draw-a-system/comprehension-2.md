# Comprehension review, round 2: draw-a-system

**Verdict: PASS.** Blocking confusions: 0. Restated short answer is right, the
three self-check answers match, and all four pictures are readable on the phone
screenshots and obey the rules the page states.

Read: the skill file, `content/foundations/draw-a-system.md`, and phone
screenshots 01 to 16 (`site/.shots/foundations-draw-a-system/NN-light.png`;
there is no 17). No earlier report was read.

## Short answer, restated without looking

Draw a few small pictures, not one big one: each answers one question at one
level of zoom (surroundings, running parts, one request in order, where data
lives and moves). Label every box and every arrow (what is sent, which way,
whether the sender waits), give each picture a title and a legend, keep them as
text beside the design, and test each by asking whether a colleague could
redraw the system from it alone.

## Blocking confusions

None. I could follow every section from the top through "Where it goes wrong"
(this page's "How it fails"), and I could draw my own system from steps 1 to 9
plus the worked example.

## Non-blocking confusions (at most six)

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | How to do it, step 4, "What an arrow means" | "Choose one, name it in the legend ... This page's box pictures point each arrow from the part that starts the exchange" | I am told to choose between dependency and data flow, and then the page uses a third rule (whoever starts the exchange). It only says how that relates to the two for a read. For the arrow "main database sends each scan to the copy" it is the data-flow direction. I got there, but had to work out that "who starts" is the page's actual choice and is allowed. | slowing |
| 2 | How to do it, step 8 | "Use a tool that draws from text ... We read Mermaid's documentation for sequences only. A box picture can be kept as SVG ... written by hand." | I can act on this for a sequence (the eight lines are shown). For the context and running-parts pictures the only concrete route offered is hand-written SVG, which I would not do. No example of a box picture as text is given, so "keep them as text" is half actionable. | slowing |
| 3 | Short version, artefact, check 1 | "at most four", "two to four pictures", "Up to four" | The page never says which pictures are the minimum two, or when I may drop the sequence or the data picture. I guess context and running parts, from "the first two are sufficient for most teams", but that sentence is about C4 levels, not about this page's four. | slowing |
| 4 | Running parts picture and its text | Picture: "reads a parcel's scans, waits" between "Tracker program (lookups) ... two" and "Database copy ... two" | The text below the fold of the image description says each program reads the copy on its own machine. The picture itself does not: one box standing for two things on each end, so a colleague redrawing could wire either program to either copy. The sequence picture ("machine 2", "machine 2") settles it, but the box picture alone does not pass the page's own colleague test on this point. Also ", two" after the type is terse; I read it as "there are two of these" on the second look. | slowing |
| 5 | The idea, "Order and place are separate pictures" | "says very little about replication or failover"; "Our four pictures write the machine inside each running part while that fits, and add a fifth when it does not." | "Replication" and "failover" are not explained here. The second sentence needed a re-read: I worked out it means "we write 'on machine 1' inside the box, and draw a separate machines picture only when that gets crowded". | slowing |
| 6 | Worked example, Mermaid block | "Title: ... Legend: ..." inside the same code block as `sequenceDiagram` | The prose says the title and legend are plain lines above the diagram text, but they sit in one block with it. I do not know whether I can paste the block as is into a Markdown file or whether the first three lines would break the tool. Also the prose says Mermaid draws a "dotted" line while the legend says "dashed". | minor |

## Terms used before explained, or never explained

- "dependency or information flow" (Whiteboards that needed a guide): used
  there, explained later in step 4. Fine in practice.
- "replication", "failover" (Order and place): never explained on this page.
- "deployment diagram": only explained by implication ("puts machines on a
  separate ...").
- "standby", "copies": taken from step 6; the page says so and restates what
  each does, which was enough.
- "pull request", "Markdown", "SVG", "Docker": assumed of an engineer; fine.
- "UML": appears only in Sources, expanded there.

## Self-check answers (written before opening the answers)

1. *Mine:* up to four: surroundings (context), running parts, one request in
   order (sequence), where data lives and moves. A box: name, type, short
   description, technology if chosen. An arrow: one direction, what is sent,
   what the arrow means, whether the sender waits. *Page:* same. **Match.**
   (The page's answer omits "what an arrow means", which step 4 lists as one of
   the four things; my answer had it.)
2. *Mine:* ask what question the diagram answers; split into one picture per
   question at one level; functions and tables go a level down inside
   services, servers on their own picture; legend for the colours, labels on
   the lines. *Page:* same. **Match.**
3. *Mine:* the arrow had no label, no stated meaning (dependency or data
   flow), and no mark for whether the sender waits; no legend. *Page:* same.
   **Match.**

## Pictures

Judged against the page's own rules: title; legend where notation is used;
labelled arrows with a direction that say whether the sender waits; one level
of zoom; one idea. All four are present and readable in the screenshots
(03/04, 07, 08/09, 09).

| Picture | What I think it shows | Title | Legend | Arrows labelled, directed, waits | One level | One idea | Readable on phone | Obeys the rules |
|---|---|---|---|---|---|---|---|---|
| 1. Zoom levels (screens 03 to 04) | Two stacked pictures of the first design: tracker as one box, then that box opened into a program and a database | Yes, plus a sub-title on each | Yes: wait arrow, zoom arrow, frame, arrow-direction rule | Yes. "scans, lookups" relies on the filled arrowhead for "waits"; "stores and fetches scans, waits" says it in words | Each sub-picture holds one level; the figure is announced as two pictures, so no rule is broken | Yes: zooming | Yes | **Yes** |
| 2. Context (screen 07) | Tracker as one blue box; staff send scans, customers ask where a parcel is | Yes | Yes, including the blue outline and "no other system is drawn" | Yes; waiting is given by the arrowhead and legend | Yes | Yes | Yes | **Yes** |
| 3. Running parts (screens 08 to 09) | Scanner to program to main database on machine 1; main database to standby (waits) and to two copies (does not wait); browser to lookup program to copy | Yes, with "level 2, the final design of step 6" | Yes: both arrowheads, frame, direction rule, "no technology is named" | Yes; every label says waits or does not wait, and the open arrowhead is distinguishable | Yes; machines are written inside boxes, which the page declares as its departure from C4 | Yes | Yes. The legend falls across a screen break but is complete | **Yes**, with the gap in item 4 above |
| 4. One lookup, in order (screen 09) | Browser asks program, program reads copy, copy replies, program replies; note a marks where the answer can be old | Yes, with "level 2 parts; time runs down the page" | Yes: solid, dashed, the red dot, N, and that gaps are not durations | Yes, numbered 1 to 4 | Yes | Yes | Yes | **Yes** |

Pictures against text: they describe the same system. Checked: four machines;
machine 1 has the scans program and the main database; the standby on machine 4
stores before the reply; the copies on machines 2 and 3 receive without anyone
waiting; lookups go to a program beside a copy; the numbered scan list and the
data table agree with picture 3; "four stores" is the main database, the
standby and two copies. Picture 1 shows the earlier one-database design and
says so in small grey text ("first design of step 6, assumed"); a reader who
misses that line may wonder for a moment why the example later has four
stores.

## Where I would have stopped

After the worked example's data table (screen 10). By then I had the method,
all four kinds of picture and one full example, and it was complete and
consistent as far as I can tell. "Where it goes wrong" is a quick list and I
would skim it; I would not read Sources.

## Layers

Everything down to and including "Where it goes wrong" was followable. This
page has no "Going deeper"; the Sources section is long but clearly separate
and I did not need it.

## The three changes that would help most

1. In step 4, say plainly that "arrow runs from whoever starts the exchange" is
   the rule this page chose, and how it sits against dependency and data flow
   for a write and for the database-to-copy send, not only for a read.
2. Make the running-parts picture say that each lookup program reads the copy
   on its own machine, so the picture passes the page's own redraw test without
   the sequence picture.
3. In step 8, either show a box picture as text or say honestly that the page
   offers a worked text format for sequences only; and say which two of the
   four pictures are the minimum.
