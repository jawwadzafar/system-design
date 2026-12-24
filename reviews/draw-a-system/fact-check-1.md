# Fact check 1: draw-a-system

Page: `content/foundations/draw-a-system.md`. Date: 2026-12-24.

**Verdict: FAIL.**

Three things block a pass. None needs a rewrite.

1. **The UML specification could not be reopened.** The Object Management
   Group's site refused the request today (a block page, status 403). By
   `docs/sources.md` the refusal was not worked around, so the four
   statements in step 6 that rest on the specification, and the ledger row
   itself, are `could not verify` (claims 62 to 65, 113). They are not
   labelled on the page. Fix A below gives the label; with it they may stay.
2. **Two ledger rows credit the wrong source, and one describes a read that
   cannot be what happened.** The "master diagram" is in Pilger's 2026 post,
   not the 2020 post the ledger names (claim 117). The Structurizr row says
   the opening sections were not read, yet the page uses a point that is
   only in an opening section (claim 115).
3. **One statement in the "did not verify" list does not hold today.** The
   D2 address serves D2's documentation (claim 123).

Everything credited to the C4 site was found on the C4 site, with five
wording fixes. The three things the drawing forced are each flagged as the
project's own and contradict nothing in step 6. The four SVG files agree
with steps 1 and 6 in every label and figure. Kruchten's paper supports no
claim. Once fixes A to D are applied, a second round needs to look only at
claims 62 to 65, 113, 115, 117 and 123.

| Verdict | Count |
|---|---|
| supported | 76 |
| supported with a wording fix | 14 |
| not supported | 3 |
| could not verify | 5 |
| own inference (labelled; reasoning holds) | 23 |
| Total | 121 |

## The fixes that matter, in order

Each gives exact replacement text. "Ledger" means the Sources table.

**A. Label the UML claims (blocks a pass).** In the ledger row for the
Object Management Group, replace the Access cell with:

> partial read by the researcher on 2026-12-24: within clause 17,
> "Interactions", the list of interaction diagrams and the paragraphs on
> lifelines and on message notation; the rest of a 796-page document not
> read; figures not seen. The publisher's site refused the fact checker's
> request the same day, so the fact check did not re-read these passages

In step 6 replace "Its specification says the distances between messages
mean nothing." with "Its specification, which our fact check could not
reopen, says the distances between messages do not measure time." If that
is too long, keep the ledger label and change only "mean nothing" to "do
not measure time". The alternative allowed by `docs/sources.md` is to cut
the three sentences from "Its specification says" to "a dashed line".

**B. Pilger rows (blocks a pass).** 2020 row, "Used for" cell:

> Unlabelled arrows; the generic picture; diagrams showing what and not why

2026 row, Access cell and "Used for" cell:

> full text read (mistakes 5 to 7 by the fact checker); example diagrams not seen

> The master diagram; a type in place of a name; a box joined to nothing;
> the conveyor belt and the sequence diagram as its fix; sequence diagrams
> as first specified in UML

**C. Structurizr row (blocks a pass).** Access cell:

> full text read (the opening sections by the fact checker)

**D. D2 (blocks a pass).** In "Things we did not verify and left out"
replace "the documentation of D2, another text-to-diagram tool, whose
address served unrelated content" with "the documentation of D2, another
text-to-diagram tool, which we did not read".

**E. Wording fixes on the page (do not block).**

| Claim | Replace | With |
|---|---|---|
| 8 | "published an account that its address dates to 2022" | "published an account in 2022" |
| 11 | "Moving to drawing tools did not help, since the tools came with no conventions." | "Moving to digital tools did not help, since Spotify had no conventions for drawing." |
| 12 | "a published set of rules for drawing software, with three kinds of diagram" | "a published set of rules for drawing software, and defined three kinds of diagram of its own" |
| 15, 16 | "runs workshops in which groups design something and draw it without guidance. In a 2015 podcast interview he put the share of those sketches that fail to communicate at probably nine in ten or more." | "runs training in which groups design something and draw it with little guidance. In a 2015 podcast interview he put the share of those sketches that are ineffective at probably nine in ten or more." |
| 20 | "said the same of sketches in 2003" | "made a related point about sketches in 2003" |
| 45 | "C4's notation rules ask four things of a box" | "C4's notation rules and checklist ask four things of a box" |
| 49 | "A single word such as \"uses\" is not enough." | "It asks you to avoid single words such as \"uses\"." |
| 64 | "mean nothing" | "do not measure time" (see fix A) |
| 73 | "and most text formats lay the picture out automatically" | "and most text formats allow only automatic layout" |
| 86 | "By C4's rules the copies and the standby belong on a deployment diagram." | "By C4's advice the copies, the standby and the machine numbers belong on a deployment diagram." |
| 104 | "a context diagram changes very slowly and a code diagram very quickly" | "a context diagram changes very slowly and a code diagram can go stale very quickly" |
| 108 | "(a few hundred words each)" | "(about 100 and 600 words)" |

**F. Smaller ledger corrections (do not block).** See "Ledger findings".

## How the check was done

Every source in the ledger was requested again today with a plain request
and read as extracted text (`w3m`). Twelve C4 pages, the four arc42
sections, both Mermaid pages, the Structurizr page and its home page,
Fowler's entry, both Pilger posts, the Spotify post and the SE Radio page
all answered with status 200. The Object Management Group's address
answered 403 with a block page; nothing further was tried there. Passages
were found in the source text, not in the research notes. The four SVG
files were read as text (labels, titles, descriptions, arrow markers, line
styles). The tracker was compared with the published
`content/foundations/what-is-system-design.md` and
`content/foundations/design-method.md`, and the gap named in
`content/foundations/write-it-down.md` was checked. All arithmetic was
redone. Nothing was watched or listened to; no figure in any source was
seen.

One note on the UML claims. The session's temporary directory holds a PDF
that the researcher downloaded earlier today (796 pages; its title page
reads version 2.5.1, December 2017). The passages the page uses are in it
and say what the page says: "time increases down the page"; the distance
between two events "does not represent any literal measurement of time";
an asynchronous message "has an open arrow head", a synchronous one "a
filled arrow head", a reply "a dashed line with either an open or filled
arrow head". That file is the researcher's download, not a source reopened
by the fact checker, and its origin cannot be confirmed from here. The
verdicts stay `could not verify`, as the project's rule requires.

## Claims

"Where" names the section. A fix marked "E" or a letter is given in full
above.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Draw several small pictures, each answering one question at one level of zoom; at most four | Short version, summary | own inference | Labelled in the ledger (the set of four; the question first). C4 FAQ supports splitting: "a larger number of simpler diagrams, each with a specific focus" | none |
| 2 | Every box says what it is; every arrow one way, what is sent, whether the sender waits | Short version | own inference | Assembled from C4 notation (type, description, one direction, label) plus the page's own rule on waiting, labelled | none |
| 3 | Every picture has a title and a legend | Short version | supported | C4 notation: "Every diagram should have a title"; "Every diagram should have a key/legend" | none |
| 4 | A diagram is a claim; the colleague test | Short version | own inference | Labelled in the ledger. Holds | none |
| 5 | Step 7 left a gap in its design section: a picture | Why this matters | supported | `write-it-down.md`: "Part 4 needs a picture, which step 8, on drawing a system, teaches" | none |
| 6 | The path numbers this page step 8 | whole page | supported | `docs/topic-map.md` row 8 | none |
| 7 | Spotify, the music streaming company, published the account | Why this matters | supported | Spotify Engineering post, by a senior and a staff engineer | none |
| 8 | "an account that its address dates to 2022" | same | supported with a wording fix | The page text itself carries the date: "Jul 25, 2022". The hedge is not needed | E |
| 9 | To understand a whiteboard you had to ask the team beside it | same | supported | "you would probably have to ask someone on the team sitting next to the board to explain the boxes and arrows" | none |
| 10 | Unclear what boxes stood for, whether all the same kind, whether arrows meant dependency or information flow | same | supported | "What do the boxes represent? Do they all mean the same thing? Do arrows indicate dependency or information flow?" | none |
| 11 | Moving to drawing tools did not help, since the tools came with no conventions | same | supported with a wording fix | "Even though we transitioned our diagrams to digital tools, without conventions on how to visualize our software, the challenge remained." The missing conventions were Spotify's, not a property of the tools | E |
| 12 | Spotify adopted C4's notation and practices, with three kinds of diagram | same | supported with a wording fix | "we kept C4 notation and best practices and replaced its abstraction layer"; three diagrams listed (landscape, context, components). As written, "with three kinds of diagram" reads as a description of C4, which has seven | E |
| 13 | It generates them from data it holds about its software, so they stay up to date | same | supported | "automatically generated using software metadata"; "they will always stay up to date" | none |
| 14 | Result reported in words (discovery, onboarding, work across teams), no measure | same | supported | "very helpful for discovery purposes"; "highly valuable for onboarding"; "improved cross-team collaboration". No figure in the post | none |
| 15 | Brown, who created C4, runs workshops in which groups design and draw without guidance | same | supported with a wording fix | C4 home: "written by its creator Simon Brown". Interview: "I get people to design a solution. I have them draw some pictures without much guidance at all." "Groups" and the training course are in the C4 general FAQ, not the interview. "Without guidance" drops "much" | E |
| 16 | In a 2015 podcast interview he put the share that fail to communicate at probably nine in ten or more | same | supported with a wording fix | Page dated June 11, 2015. "Probably upward of 90 percent of those sketches are ineffective for a number of reasons." The figure is of the sketches drawn in that exercise, as the page says. "Nine in ten or more" is a fair paraphrase and keeps "probably". His word is "ineffective", not "fail to communicate" | E |
| 17 | That is his impression, not a study | same | own inference | Correct reading of the passage; no method or count is given | none |
| 18 | No incident report found naming a misleading diagram; no measurement of any drawing practice; what follows is advice | same | own inference | Labelled in the ledger, with "we cannot show that none exists". Holds for everything opened | none |
| 19 | C4 site: the temptation to put the entire story on one diagram; large diagrams hard to understand; nobody looks at a diagram nobody understands; remedy several simpler diagrams with a specific focus | The idea | supported | General FAQ, "Does the C4 model scale?": "tempting to try and include the entire story on a single diagram"; "large diagrams are usually hard to interpret and comprehend"; "if nobody understands the diagram, nobody is going to look at it"; "simpler diagrams, each with a specific focus" | none |
| 20 | Fowler said the same of sketches in 2003 | same | supported with a wording fix | Entry dated 28 May 2003. Fowler's point is leaving things out of a sketch, not splitting one picture into several | E |
| 21 | Their essence is selectivity; "comprehensiveness is the enemy of comprehensibility" | same | supported | "The essence of sketching is selectivity."; the quotation is exact | none |
| 22 | The table of four questions and four pictures | same | own inference | Labelled: "The fourth is our addition"; ledger item 1 | none |
| 23 | The first three have names in the sources read | same | supported | C4: system context, container, dynamic (sequence style). arc42: context, building block view, runtime view | none |
| 24 | C4 compares its diagrams to zooming on an online map | same | supported | Introduction: "in the same way you would use something like Google Maps to zoom in and out" | none |
| 25 | Level 1 shows how the system fits the world around it | same | supported | "showing how the software system in scope fits into the world around it" | none |
| 26 | Level 2 zooms into the system: applications and data stores inside | same | supported | "zooms into the software system in scope, showing the applications and data stores inside it" | none |
| 27 | Level 3 zooms into one of those; level 4 into code | same | supported | "zooms into an individual container"; a code diagram "can be used to zoom into an individual component" | none |
| 28 | arc42, a published template; context section shows the system as a closed box among its communication partners | same | supported | Section 3: "delimits your system ... from all its communication partners"; "show the system as a black box" | none |
| 29 | Its next view opens the box, one level at a time | same | supported | Section 5: "Level 1 is the white box description of the overall system"; "Level 2 zooms into some building blocks of level 1" | none |
| 30 | A level of zoom is how far a box has been opened; each picture stays at one | same | own inference | The definition is the page's. C4 FAQ gives the rule: diagrams tell the story "at the same level of abstraction" | none |
| 31 | C4 lists mixed levels among the faults of unguided diagrams | same | supported | Introduction, "Common problems with such ad hoc diagrams": "Levels of abstraction are mixed." | none |
| 32 | Our reason: the reader cannot tell what kind of thing a box is | same | own inference | Labelled in the sentence and in the ledger. Holds | none |
| 33 | C4: the first two levels are sufficient for most teams | same | supported | Diagrams: "the system context and container diagrams are sufficient for most software development teams" | none |
| 34 | C4: draw the third only if it adds value | same | supported | Component diagram: "only create component diagrams if you feel they add value" | none |
| 35 | C4 does not recommend the fourth for lasting documentation, since tools can generate it | same | supported | Code diagram: "No, particularly for long-lived documentation because most IDEs can generate this level of detail on demand" | none |
| 36 | C4 calls a second-level box a container: an application or data store, something that must be running | same | supported | Container: "represents an application or a data store"; "something that needs to be running in order for the overall software system to work" | none |
| 37 | Its page on the word opens "Not Docker!" | same | supported | The first words of the page body | none |
| 38 | This handbook says "running part" | same | own inference | Labelled in the ledger. C4 allows it: "feel free to change the terminology if needed" | none |
| 39 | Both sources keep structure apart from behaviour; arc42 has a static view and a runtime view of scenarios | same | supported | Section 5: "the static decomposition". Section 6: "concrete behavior and interactions ... in form of scenarios" | none |
| 40 | C4 calls its four levels static structure and adds a dynamic diagram for run time | same | supported | "the core set of static structure diagrams"; dynamic: "how elements in the static model collaborate at runtime" | none |
| 41 | C4: the second-level diagram says very little about replication or failover; machines go on a deployment diagram | same | supported | Container diagram notes: "says very little about deployment aspects such as clustering, load balancers, replication, failover"; "better captured via one or more deployment diagrams" | none |
| 42 | Step 1: the question becomes the title; two questions mean two pictures | How to do it | own inference | Labelled in the ledger. C4's title rule is different (type and scope) and is given in step 5 | none |
| 43 | C4's instruction for the context; detail is not the point; fit for non-technical people | same | supported | "your system as a box in the centre, surrounded by its users and the other systems that it interacts with"; "Detail isn't important here"; "you could show to non-technical people" | none |
| 44 | arc42 accepts a table: partner, inputs, outputs | same | supported | Section 3, business context: "you can use a table ... the three columns contain the name of the communication partner, the inputs, and the outputs" | none |
| 45 | C4's notation rules ask four things of a box: name, type, short description, technology for a running part | same | supported with a wording fix | The notation page asks three: type, "a short description", and "Every container and component should have a technology explicitly specified." The name is asked by the checklist: "Does every element have a name?" | E |
| 46 | If the technology is not chosen, Brown said in the 2015 interview, list the options | same | supported | "maybe the technology choice has not been decided, so maybe we just list our options" | none |
| 47 | C4: every line is a relationship in one direction | same | supported | "Every line should represent a unidirectional relationship." | none |
| 48 | C4: every line has a label, and a specific one | same | supported | "Every line should be labelled"; "Try to be as specific as possible with the label" | none |
| 49 | A single word such as "uses" is not enough | same | supported with a wording fix | "ideally avoiding single words like, 'Uses'". The source advises; it does not forbid | E |
| 50 | C4 leaves the choice between dependency and data flow; the label must read correctly in the arrow's direction | same | supported | Diagrams FAQ: "This is your choice."; "make sure that the description of the line matches the direction of the arrow" | none |
| 51 | Synchronous and asynchronous defined; every arrow should say which | same | own inference | The definitions are standard. The rule is the page's, labelled in the ledger | none |
| 52 | The linked page is the later step on this | same | supported | `content/decisions/sync-or-async.md`, title "Call it now or queue it for later?" | none |
| 53 | C4 fixes no notation for waiting; it asks that a reader understand every line style and arrowhead | same | supported | Notation: "doesn't prescribe any particular notation". Checklist: "Do you understand the meaning of all arrow heads used?"; "...all line styles used?" | none |
| 54 | C4 wants a title and a legend on every diagram; the title gives type and scope | same | supported | "a title describing the diagram type and scope"; "all diagrams should have a key/legend" | none |
| 55 | The legend explains each shape, colour, line style and arrowhead | same | supported | "(e.g. shapes, colours, border styles, line types, arrow heads, etc)" | none |
| 56 | This applies to standard notations too, since not every reader knows them | same | supported | "This applies to diagrams created with notations such as UML, ArchiMate and SysML too, as not everybody will know the notation being used." | none |
| 57 | A sequence diagram comes from UML, a standard notation | same | supported | Not from the specification, which could not be opened, but from two listed sources: Pilger 2026, "Sequence diagrams (first specified in UML)"; C4 dynamic page, "a UML sequence diagram" | ledger, B |
| 58 | UML stands for Unified Modeling Language | same | supported | C4 introduction: "the Unified Modeling Language (UML)" | none |
| 62 | Parts across the top, each with a vertical line under it | same | could not verify | Rests on the UML specification; the site refused the request | A |
| 63 | A message is a line from sender to receiver; later messages are lower | same | could not verify | As 62 | A |
| 64 | The specification says distances between messages mean nothing | same | could not verify | As 62. Also a wording fix: in the researcher's copy the text is that distance is no "literal measurement of time, only that non-zero time has passed" | A, E |
| 65 | Synchronous: filled arrowhead. Asynchronous: open arrowhead. Reply: dashed line | same | could not verify | As 62. The page's own pictures use exactly this scheme (see "The SVG files") | A |
| 66 | arc42: choose scenarios by relevance to the architecture, not many | same | supported | Section 6: "The main criterion ... is their architectural relevancy. It is not important to describe a large number of scenarios." | none |
| 67 | Its candidates include important use cases and errors | same | supported | "important use cases or features"; "error and exception scenarios" | none |
| 68 | It accepts a numbered list of steps in plain language | same | supported | "numbered list of steps (in natural language)" | none |
| 69 | No source read defines a separate data picture; the classic data flow diagram was not sourced | same | own inference | Holds for everything opened today. The C4 general FAQ puts data models outside its scope. An arc42 tip title (body not read) says to show data flows in the business context, which is not a separate picture | none |
| 70 | Whiteboard first: C4 says it may suit a design session better than a tool | same | supported | Tooling: "For design sessions, you might find a whiteboard or flip chart paper better for collaboration, and iterating quickly." | none |
| 71 | Mermaid turns text definitions into pictures; its text can sit in a Markdown file | same | supported | "Mermaid renders text definitions into SVG or plain-text (ascii) diagrams across Markdown tools"; the fenced block example under "Markdown & Live Editor" | none |
| 72 | Structurizr is Brown's tool; the source is text, so versions can be compared as text; fits pull requests | same | supported | Home page: "created by the author of the C4 model". As-code page: "is just text"; "Versions are therefore easy to diff too, making this compatible with pull request development processes." "Compared as text" is a fair rendering of "easy to diff" | none |
| 73 | The same page names the costs: learning curve the biggest; shuts out non-technical authors; most text formats lay out automatically | same | supported with a wording fix | "The biggest downside ... is the increased learning curve."; "does isolate non-technical people and architects that don't write code"; "most 'diagrams as code' formats ... do only support automatic layout". The cost is that only automatic layout is offered | E |
| 74 | C4's test: each diagram stands alone and is mostly understood without a narrative; the site has a yes-or-no checklist | same | supported | Notation: "whether each diagram can stand alone, and be (mostly) understood without a narrative". Checklist: each question has Yes and No | none |
| 75 | Ours is stricter: a colleague redraws the system | same | own inference | Labelled in the ledger | none |
| 76 | Pilger of Ilograph, which sells a diagramming tool: diagrams good at showing what, unsuited to explaining why | same | supported | 2020 post, mistake 7: "though great at showing what, diagrams alone are unsuitable for explaining why". The site sells Ilograph | none |
| 77 | You end with two to four pictures, kept as text with the document of step 7 | same | own inference | The page's own artefact. Consistent with "at most four" | none |
| 78 | The tracker of step 1 in the final design of step 6; all assumed | A worked example | supported | Both pages; step 6 "Every figure is our assumption" | none |
| 79 | Context picture: staff send about 10 million scans a day, late without signal; customers make about 20 million lookups a day | same, SVG, alt text | supported | Step 1: "10,000,000 scans a day"; "20,000,000"; "A van without signal sends its scans late"; "handheld devices"; "tracking number from the label" | none |
| 80 | Both wait for a reply | same, SVG legend | supported | Step 1: "A scanner that gets no reply sends a scan again"; a lookup "answers within 1 second" | none |
| 81 | No neighbouring system, since the set-up names none | same | supported | Step 1 names none; it says what the tracker does not do (routes, payment) | none |
| 82 | Step 6 ended with four machines: machine 1 takes scans, two copies answer lookups, a standby stores each scan before the reply | same | supported | Step 6: "Two copies share the lookups"; "a fourth machine must store each scan before the tracker replies"; "four machines where there was one" | none |
| 83 | Forced 1: step 6 counted every lookup against a copy and none against machine 1, so the program runs beside each copy | same | own inference | Step 6: "machine 1: 1,160 scans"; "each copy: 1,160 + 2,310 ÷ 2". Flagged ("left unsaid"; ledger). The inference holds within four machines. Contradicts nothing in step 6 | none |
| 84 | Forced 2: the main database sends each scan to the standby; the program could; a new assumption | same | own inference | Flagged in the sentence and the ledger. Step 6 says only that the standby stores each scan before the reply, and "a scan waits for two disks". No conflict | none |
| 85 | Forced 3: which copy a lookup reaches is not decided | same | own inference | Flagged in the sentence, the picture and the ledger. Step 6 divides lookups by two and names nothing that does the dividing | none |
| 86 | By C4's rules the copies and standby belong on a deployment diagram; the page departs from that | same | supported with a wording fix | C4 gives this as a note, not a rule: "Deployment information is better captured via one or more deployment diagrams". The departure is real and stated; it also covers the machine numbers, which the ledger already lists | E |
| 87 | Running-parts picture: every box, label, machine number and arrow | SVG, alt text | supported | Against step 6: program and main database on machine 1; copies on two other machines receive scans late; standby on a fourth machine stores before the reply. See "The SVG files" | none |
| 88 | Caption: an open arrowhead marks the one sender that does not wait | same | supported | In the SVG only the arrow from the main database to the copies uses the open marker | none |
| 89 | Lookup sequence: four messages; the copy can be behind, so the answer can lack the newest scan; target 1 second for 99% | SVG, alt text, caption | supported | Step 6: "A copy runs a little behind, so an answer can be slightly old". Step 1: "within 1 second for 99% of requests" | none |
| 90 | The Mermaid text is eight lines and uses the two arrow forms correctly | same | supported | Eight lines counted. Mermaid table: `->>` "Solid line with arrowhead"; `-->>` "Dotted line with arrowhead" | none |
| 91 | The scan as a numbered list, five steps | same | own inference | Labelled in the ledger. Agrees with step 6 (stored on the standby before "accepted"; copies later) | none |
| 92 | If step 3 fails the tracker refuses the scan and the scanner sends it again, as step 6 required | same | supported | Step 6: "when the standby is unreachable, the tracker refuses scans, and scanners keep them and send them again" | none |
| 93 | Data table: a scan is 200 bytes; where it lives and moves; the history is built at each lookup | same | own inference | 200 bytes is step 6's. The rest is labelled in the ledger. Step 6: "A lookup reads one parcel's records" | see SVG note 3 |
| 94 | Four stores each grow by 10,000,000 × 200 bytes = 2 GB a day | same | supported | Redone: 2,000,000,000 bytes = 2 GB. Four stores: main, standby, two copies. Step 6 has the same line | none |
| 95 | Most of the listed mistakes come from Pilger's two lists | Where it goes wrong | supported | Ten mistakes are listed. Six are credited to Pilger and are in his posts (master diagram, unlabelled arrow, type for name, unconnected box, conveyor belt, generic picture). A seventh, mixed levels, is his 2020 mistake 2 as well as C4's. Three are C4's | none |
| 96 | Pilger calls a master diagram of a whole system almost always a mistake | same | supported | 2026 post, mistake 3: "attempt to show an entire system at once ... They are almost always a mistake." | ledger, B |
| 97 | Pilger: an unlabelled arrow says two things are related, and not how | same | supported | 2020 post, mistake 4: "somehow related but not precisely how" | none |
| 98 | The C4 checklist asks whether label and arrow agree | same | supported | "Does the description match the relationship direction?" | none |
| 99 | Pilger: a type says what sort of thing, a name tells it from others of that sort; give both | same | supported | 2026 post, mistake 1: "Types describe what kind of thing a resource is"; "Names disambiguate"; "best off knowing both" | none |
| 100 | Pilger: a box joined to nothing has an unclear role | same | supported | 2026 post, mistake 2: "Its role in the system is completely unclear." | none |
| 101 | The conveyor belt is Pilger's name; the fix is a sequence | same | supported | 2026 post, mistake 4: "what I call conveyor belt syndrome"; "omitting the realities of round-trips"; "The solution is ... sequence diagrams" | none |
| 102 | Pilger lists the generic picture | same | supported | 2020 post, mistake 1, "Making a theoretical diagram" | none |
| 103 | How to notice each mistake | same | own inference | Labelled in the ledger, with the one exception correctly named | none |
| 104 | C4: a context diagram changes very slowly and a code diagram very quickly | same | supported with a wording fix | Diagrams FAQ: context "will change very slowly"; code diagrams "will potentially become outdated very quickly if the codebase is under active development". The condition is dropped | E |
| 105 | Draw the slow levels by hand; generate the fast ones or leave them out | same | own inference | The first half is labelled as ours. The second half is C4's own advice for code diagrams: "(1) not create them at all or (2) generate them on-demand". See ledger finding 6 | ledger |
| 106 | Check yourself, answers 1 to 3 | Check yourself | own inference | Labelled in the ledger. Each agrees with the body | none |
| 107 | Read next: the C4 "Diagrams" and "Notation" pages give the levels and the rules; link | Read or watch next | supported | Link resolves to the Diagrams page | none |
| 108 | Those pages are a few hundred words each | same | supported with a wording fix | Body text today: Diagrams about 120 words, Notation about 600 | E |
| 109 | The C4 checklist is one short page; link | same | supported | About 270 words; link resolves | none |
| 110 | Pilger's post: the page says 6 minutes; text read in full, pictures not seen; link | same | supported | "6 min read"; link resolves | none |
| 111 | SE Radio 228: a podcast with an edited transcript; the same rules in conversation; link | same | supported | "Transcript brought to you by innoQ"; bracketed insertions show editing; closing advice on legends, labels, one-way arrows. Link resolves | none |
| 112 | arc42 sections 3, 5, 6 and 7 are short reference pages; link | same | supported | Link resolves to section 3 | none |
| 113 | Ledger: UML 2.5.1, 2017, 796 pages, clause 17 read in part; link | Sources | could not verify | The site refused the request, so neither the content nor the link could be confirmed today | A |
| 114 | Ledger: C4 row, access and "used for" | same | supported | Every listed use was found on the listed pages. See ledger findings 5 and 6 | F |
| 115 | Ledger: Structurizr row says the opening sections were not read | same | not supported | "it shuts out non-technical authors" rests on "does isolate non-technical people", which is in the opening section "Technical people, technical diagrams". The text arguing the case is in "Version control friendly". Both are on the page; the access description is wrong | C |
| 116 | Ledger: Fowler, Mermaid and arc42 rows, access and "used for" | same | supported | As claims 20, 21, 28, 29, 39, 44, 66 to 68, 71, 90. See ledger finding 7 on the arc42 footer years | F |
| 117 | Ledger: the 2020 Pilger post was used for "the master diagram" | same | not supported | The 2020 post has no master diagram. It is mistake 3 of the 2026 post | B |
| 118 | Ledger: the 2026 Pilger post, date and "used for" | same | supported | "Mar 12, 2026". Type for name, unconnected box, conveyor belt are mistakes 1, 2 and 4 | B |
| 119 | Ledger: Spotify row; "the date was not read on the page" | same | supported with a wording fix | The date is on the page. See ledger finding 3 | F |
| 120 | Ledger: SE Radio row; "upward of 90 percent of unguided workshop sketches are ineffective" | same | supported with a wording fix | As claims 15 and 16. See ledger finding 4 | F |
| 121 | Our own reasoning: thirteen items | same | own inference | Checked in both directions. See ledger findings 6 and 8 | F |
| 122 | Not verified: Kruchten's 1995 paper, opened only as a third-party copy, supports no claim | same | supported | The paper is named once on the page, in this list. No sentence credits it. The points it could have carried (several views, one picture overloaded) are credited to C4, Fowler and Pilger and were found there | none |
| 123 | Not verified: D2's address served unrelated content | same | not supported | Today the address answers 200 with D2's own tour ("D2 is a diagram scripting language that turns text to diagrams"). What it served the researcher cannot be shown | D |
| 124 | Not verified: Tufte; the data flow diagram notation; Shneiderman, whom Brown cites; Brown's talks; an InfoQ podcast read only as publisher's notes; anything only in a figure | same | supported | Nothing on the page rests on any of them. Brown names Shneiderman's mantra in the interview | none |

Numbers 59 to 61 are not used.

## The SVG files

All four were read as text. Every label, number and arrow agrees with the
published pages.

- `tracker-context.svg`. Two groups of people and one system. Figures 10
  million scans and 20 million lookups a day, both "about", both from step
  1. Arrow directions: staff to tracker, customers to tracker. Legend,
  title and "figures assumed" present.
- `tracker-running-parts.svg`. Scanner and browser outside the frame;
  inside it the program and main database on machine 1, the standby on
  machine 4, two copies and two programs on machines 2 and 3. Filled
  arrowheads on the five arrows whose sender waits; an open arrowhead only
  on main database to copies. "Which of the two answers: not decided yet"
  is on the picture, as the page says. Legend explains both arrowheads and
  the frame. "Design assumed" present.
- `lookup-sequence.svg`. Three parts, four messages, numbered. Requests
  solid with a filled head, replies dashed, as the legend says. Note "a"
  on the copy being behind; the target line; "Gaps between messages do not
  show how long anything takes".
- `zoom-levels.svg`. Level 1 is people and the tracker; level 2 is one
  program and one database, marked "first design of step 6", which is
  step 6's design 1.

Three notes, none a factual error:

1. The pictures follow the arrow scheme the page attributes to UML (filled
   for a sender that waits, open for one that does not, dashed for a
   reply). They stay correct as the page's own legend whatever happens to
   claims 62 to 65.
2. In `zoom-levels.svg` and `tracker-running-parts.svg` the legend says an
   arrow shows "what is sent", while some labels are actions ("reads and
   writes scans", "reads one parcel's scans from its own machine, waits").
   That is for the comprehension review.
3. The context picture says the tracker "keeps each parcel's history" (step
   1's words); the data table says a history lives "Nowhere". Both are
   true as meant. "Nowhere:" could read "Not stored:" at no cost in length.

## The three things the drawing forced

| Addition | Flagged as ours? | Against step 6 |
|---|---|---|
| The tracker program also runs beside each copy | Yes: "three things that step 6 left unsaid"; ledger, tracker item | Step 6 loads lookups on the copies only and scans on machine 1. No conflict; the page's inference follows from that and from the count of four machines |
| The main database sends each scan to the standby | Yes: "That is a new assumption"; ledger | Step 6 fixes only that the standby stores the scan before "accepted". No conflict |
| Which copy a lookup reaches is not decided | Yes: in the text, on the picture, in the alt text; ledger | Step 6 halves the lookups and names no mechanism. No conflict |

## Ledger findings

1. **Pilger rows (blocks).** Claim 117. Fix B.
2. **Structurizr row (blocks).** Claim 115. Fix C. The fact checker read
   the whole page and the home page today, so the level can be raised to
   `full text read`, with the opening sections on the fact checker's name.
   "Brown's tool" rests on the home page, which the row could name:
   `https://docs.structurizr.com/`.
3. **Spotify row.** The fact checker read the whole post today. Replace
   "(2022 from the address; the date was not read on the page)" with "(25
   July 2022)" and the Access cell with "full text read (by the fact
   checker); figures not seen".
4. **SE Radio row.** The fact checker read the whole transcript on the page
   today. Access cell: "full text of the publisher's transcript read (by
   the fact checker); it reads as edited and condensed; not listened to".
   In "Used for", replace "of unguided workshop sketches" with "of sketches
   drawn with little guidance in his design exercises".
5. **C4 row.** The general FAQ was read to its end today, so "as far as the
   entry on scaling" can become "in full (by the fact checker)". The
   system landscape and software system pages were downloaded and not
   re-read; no claim rests on them. In "the four things asked of a box",
   add "(the name from the checklist)".
6. **Both directions of "Our own reasoning".** Nothing in the list is
   stated by a listed source, with one adjustment: the item on drawing the
   top two levels by hand is ours, but the page's next clause, "generate
   the fast ones or leave them out", is C4's advice for code diagrams. Add
   to the C4 row's "Used for": "its advice to generate code diagrams or
   not draw them". In the other direction, nothing credited to a source
   is ours, apart from the wording fixes above (claims 11, 12, 16, 20, 45,
   49, 86), where the page says slightly more than the source.
7. **arc42 row.** "footer 2003 to 2026" was not found on any of the four
   pages today; the visible footer has a licence line and no years.
   Replace with "(undated)". In the first "Our own reasoning" item, "arc42
   four views" should read "arc42 a context section and three views":
   sections 5, 6 and 7 are called views, section 3 is not.
8. **Step 6's first sentence.** "This comes from UML" is supported today
   only by Pilger's 2026 post and the C4 dynamic page (claim 57). Fix B
   adds it to the Pilger row.
9. **No source at `model memory` or `secondary summary` carries a claim.**
   The InfoQ podcast notes, Tufte and Kruchten are all in the "left out"
   list and nothing rests on them. No talk or recording is implied to have
   been watched or heard. PlantUML's page and Brown's InfoQ article are in
   the research log and not in the ledger; nothing on the page rests on
   them.

## Link findings

All internal links resolve: `what-is-system-design.md`, `design-method.md`,
`../decisions/sync-or-async.md`, and the four files under
`content/assets/draw-a-system/`.

External links: every address in "Read or watch next" and in the ledger
answered 200 and showed the page named, except one. The Object Management
Group address answered 403 with a block page, so it could not be confirmed
to resolve for a reader.

## Honesty rules

- Quotations: two, both short, marked and exact ("comprehensiveness is the
  enemy of comprehensibility"; "Not Docker!").
- No figure is copied; the four pictures are the project's own.
- Numbers: the one sourced figure (nine in ten) carries its owner, year and
  the caveat that it is an impression. With fix E it also carries his own
  word, "ineffective". The tracker's figures are marked assumed on every
  picture.
- The Spotify account is first-party and is not presented as an incident.
- No invented number was found.

## What could not be checked, and why

- **The UML specification.** The publisher's site refused the request. See
  fix A and the note under "How the check was done".
- **What the D2 address served the researcher.** Only what it serves today
  could be seen.
- **Whether Kruchten's paper was in fact unreachable except as a third-party
  copy.** No claim rests on it, so it was not pursued.
- **Anything a source shows only in a figure.** No image was seen. Nothing
  on the page describes a source's picture.
- **Audio.** The SE Radio episode was not listened to; only the transcript
  text on the page was read, and how much of the recording it covers is
  unknown.
