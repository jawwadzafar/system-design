# Comprehension review: draw-a-system, round 1

**Verdict: FAIL** (1 blocking confusion, a picture that breaks a rule the page states. The prose itself I could follow from top to bottom.)

The blocking item is a one-line fix to one picture's legend or labels. Nothing in the text stopped me, my restated short answer is right, and my self-check answers matched. Whether that needs a second round is the launcher's call; the fix can be confirmed by looking at one picture.

Read: the page file and phone screenshots 01 to 16 (all that exist). All four pictures rendered and were legible at phone width.

## Short answer restated

Do not draw one big picture; draw up to four small ones (surroundings, running parts, one request in order, where data lives and moves), each answering one question at one level of zoom. Label every box and every arrow (what is sent, which way, whether the sender waits), give each picture a title and a legend, keep them as text with the design, and test each by asking whether a colleague could redraw the system from it alone.

This matches the page.

## Blocking confusions

| # | Section | Exact words / place | What went wrong |
|---|---|---|---|
| B1 | The idea, first picture ("Two levels of zoom on one system") | Arrows "scans, lookups" and "reads and writes scans"; legend line "what is sent, from sender to receiver" | The page's rule, stated in the short version and again in step 4, is that every arrow says whether the sender waits, and that the style for waiting goes in the legend. Neither message arrow in this picture says it, and the legend is silent. The other three pictures obey the rule. A reader who checks the page's pictures against its own rules, as the page asks ("A diagram is a claim. Check it"), finds the very first picture failing. The second arrow also strains another stated rule: "reads and writes scans" on a one-way arrow, with a legend that says the arrow shows "what is sent, from sender to receiver"; for a read, the scans travel the other way. Suggested change: make the legend line "what is sent; the sender waits for a reply" as in the context picture, and relabel the lower arrow so it reads correctly in its direction, or say in the legend that arrows point from the part that asks. |

By the test I was given (a picture that breaks a rule the page states is blocking), this is blocking. As a plain reader it slowed me and did not stop me.

## Non-blocking confusions (the eight most useful)

| # | Severity | Section | Exact words | Problem | Suggested change |
|---|---|---|---|---|---|
| 1 | slowing | How to do it, step 4 | "C4 leaves you the choice between dependency and data flow. Choose one for the picture" | I am told to choose and never shown the difference. For a read the two point in opposite directions, which is exactly where I would go wrong. The worked example does not say which it chose: its arrows all point from the part that starts the exchange ("reads one parcel's scans" points at the copy), yet its legend says "what is sent". Self-check 3 uses a third wording, "a call or a movement of data". | Add one example sentence in step 4 (a program reading from a database: a dependency arrow points at the database, a data-flow arrow points away from it). Add a legend line to the running-parts picture naming its choice. Use one pair of words throughout. |
| 2 | slowing | Step 8 and worked example | "Keep it as text, beside the design"; "the same sequence is eight lines" | The only text form shown is the sequence, and that text has no title, no legend and no note "a", though the page says every picture needs a title and legend. I do not know how to keep a context or running-parts picture as text, or whether Mermaid can draw one. | Say in one sentence which pictures the named tool can draw, and add the title (and where the legend goes) to the eight-line example, or say plainly that the legend is written beside the text. |
| 3 | slowing | Step 3, running-parts picture, self-check 1 | "four things of a box: a name, its type, a short description and, for a running part, its technology" | The running-parts picture gives no technology and does not list options. The self-check answer lists three things, not four. I cannot tell whether technology is required. | State that step 6 chose no technology, and show it in the picture ("technology not chosen") or say why it is left out. Make the self-check answer agree with step 3. |
| 4 | slowing | The idea, "Order and place are separate pictures"; short version | "Where the software runs is a third thing"; "A design needs at most four" | The heading promises a picture for place, the table of four has none, and the worked example folds machines into the running parts, then says "With more, split it", which is a fifth picture. | One sentence where the four are listed: where things run is drawn inside the running parts while it fits, and becomes its own picture when it does not. |
| 5 | slowing | First picture | Title "Two levels of zoom on one system" directly under "Each picture stays at one" | The figure that teaches one level per picture shows two. I worked out that it is two pictures in one figure, each labelled with its level, but had to stop and decide it was not a mistake. | Say so in the caption: two pictures, stacked, each at one level. |
| 6 | slowing | Running-parts picture | Label "reads one parcel's scans from its own machine, waits" | On the phone the label sits under the Standby box, left of and away from its arrow, which runs up into Database copy. I first read it as belonging to the standby. | Put the label to the right of its arrow like every other label in the picture. |
| 7 | slowing | Running-parts picture | Two boxes both named "Tracker program" | The page's own fault list says "You notice it when two boxes could swap labels." The names are identical; only the descriptions differ. I was unsure whether it is one program running three times or two programs. | Say in the picture that it is the same program (for example "Tracker program, scan side" and "lookup side", or a legend line). |
| 8 | minor | Step 8; Where it goes wrong | "most text formats lay the picture out automatically"; "Draw the slow levels by hand" | The first is listed as a cost with no reason given. The second seems to contradict "use a tool that draws from text" until I guessed that "by hand" means written by a person and not generated from code. | Add the reason (you cannot place the boxes yourself). Replace "by hand" with "yourself". |

Smaller rough edges, not counted above: "published an account that its address dates to 2022" needed two readings; step 7's "we could not source the classic notation called a data flow diagram" interrupts an instruction with a research note; self-check 2 mentions servers in the question and the answer never says where servers go.

## Terms used before or without explanation

- "dependency" (Why this matters, step 4): never explained. See item 1.
- "replication", "failover" (The idea): never explained. They are only named as things a diagram does not show, so they did not stop me.
- "standby", "copies" (worked example): explained only by the one-line recap of step 6, which was enough to read the picture but not to know why they exist.
- "deployment diagram": explained only as where machines go.
- "use cases", "scenarios": not explained; I knew them.
- `->>` and `-->>` in the Mermaid text: not explained; guessed solid and dashed from the picture above.
- "pull request", "Markdown", "Docker": assumed known, and I know them.

Explained well where introduced: C4 model, arc42, level of zoom, container and running part, synchronously and asynchronously, legend, sequence diagram, UML.

## Self-check answers

1. Mine: up to four pictures (context, running parts, one request in sequence, data). A box gives a name, a type, a short description, and a technology if it is a running part. An arrow has one direction, a specific label for what is sent, one meaning across the picture, and says whether the sender waits. **Matched**, except that the page's answer omits technology (item 3).
2. Mine: ask what question the diagram answers; split into one picture per question, each at one level, so functions and tables move a level below services; ask for a legend for the colours and labels on the lines. **Matched.**
3. Mine: the arrow had no label, no statement of what arrows mean in that picture, and no mark for whether the sender waits; a legend would have carried the last two. **Matched.**

## Pictures

| Picture | What I think it shows | Readable on phone | Against the page's rules |
|---|---|---|---|
| Two levels of zoom | The tracker as one box used by people, then that box opened into a program and a database; a third level is optional. | Yes. The "Level 3" note is split across two screenshots but legible. | Title yes. Legend yes. Arrows labelled with direction. **Waiting not stated on either message arrow (B1).** Two levels in one figure, each labelled (item 5). One idea. |
| Context | Staff send about 10 million scans a day, customers make about 20 million lookups a day, both wait; no neighbouring system. | Yes, clearly. | Title, legend, labelled one-way arrows, waiting stated, one level, one idea. Passes. Agrees with the text. |
| Running parts | Scanner to program to main database on machine 1; main database to standby (waits) and to two copies (does not wait); browser to a program on machine 2 or 3, which reads its local copy; which of the two answers is undecided. | Yes. The open arrowhead is small but visible, and its label says "does not wait" in words. | Title and subtitle, legend, all arrows labelled with direction and waiting. Machines appear only as words, and the page admits the departure from C4. Faults: misplaced label (6), twin names (7), no technology (3), arrow meaning unstated (1). Agrees with the text and with the numbered scan list. |
| One lookup, in order | Browser asks program, program reads copy, copy replies, program replies; the copy may lag, so the answer may miss the newest scan; target 1 second for 99%. | Yes, clearly. | Title, legend, numbered labelled arrows, replies dashed, one level ("level 2 parts"), one idea. Passes. The red dot is explained by note "a" and is absent from the legend, which did not confuse me. Agrees with the text; the Mermaid text is the same four messages without the note. |

Pictures and text describe the same system. I found no contradiction between them: four stores in the data table equal the main database, standby and two copies in the picture, and the scan list matches the running-parts arrows.

## Where I would stop

After the data table and the 2 GB line at the end of the worked example. By then I had the method and a full example, and it was complete and consistent as far as I can tell. I would skim "Where it goes wrong" as a checklist and skip the long Sources section on a phone.

## Layers

I followed everything from the top through "Where it goes wrong". The page has no "Going deeper" section. Hand-waving noticed: the dependency or data flow choice (item 1) and the costs of text tools (item 8). The page is honest that its advice is practitioners' opinion with no measurement, which I valued.

Could I draw my own system from this page? Yes for the context, the running parts and a sequence on paper or a whiteboard. Not confidently as text, beyond a sequence (item 2).

## The three changes that would help most

1. Fix the first picture so its arrows say whether the sender waits and its lower arrow reads correctly in its direction (B1).
2. Show the difference between a dependency arrow and a data-flow arrow with one example, and state in the running-parts legend which one that picture uses (item 1).
3. Show how the title and legend go into the text form, and say how the context and running-parts pictures are kept as text (item 2).
