---
title: "How do you draw a system?"
slug: draw-a-system
type: foundation
stage: foundations
learned:
  - "Choose the picture a question needs: surroundings, running parts, one request in order, or where data lives and moves."
  - "Label every box and arrow so a reader knows what it is, what is sent, which way, and whether the sender waits."
  - "Check a diagram as a claim: title, legend, one level of zoom, and whether a colleague could redraw the system from it."
summary: "Draw several small pictures, each answering one question at one level of zoom, with every box and arrow labelled and a legend on each; keep them as text beside the design, and check each one as you would a claim."
minutes: 13
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/draw-a-system/fact-check-2.md
comprehension: pass       # round 2, 2026-12-24, reviews/draw-a-system/comprehension-2.md
last_reviewed: 2026-12-24
---

# How do you draw a system?

## The short version

**Draw several small pictures, each answering one question at one level of
zoom.** A design needs at most four: the system in its surroundings, the
parts that run and how they talk, one request traced in order, and where
data lives and moves.

Every box says what it is. Every arrow points one way and says what is
sent and whether the sender waits. Every picture has a title and a legend.
Keep them as text beside the design.

A diagram is a claim. Check it: could a colleague redraw the system from
it, without you in the room.

## Why this matters

Step 7, on writing a design down, left a gap in its design section: a
picture. You have drawn boxes and arrows on whiteboards for years, and the
drawing works while you stand beside it and talk. A design document is
read when you are not there.

### Whiteboards that needed a guide

Spotify, the music streaming company, published an account in 2022. To understand a whiteboard of boxes and arrows, its
engineers write, you had to ask the team beside it. Nobody else could tell
what the boxes stood for, whether they all stood for the same kind of
thing, or whether an arrow meant dependency or information flow.

Moving to digital tools did not help, since Spotify had no conventions for drawing. Spotify then adopted the notation and practices of the **C4
model**, a published set of rules for drawing software, and defined three kinds of diagram of its own. It generates them from data it holds about its software, so
that they stay up to date. It gives no measure of the result.

Simon Brown, who created the C4 model, runs training in which groups design something and draw it with little guidance. In a 2015 podcast interview he put the share of those sketches that are ineffective at probably nine in ten or more. That is his impression, not a study.

We found no incident report in which a misleading diagram is a stated
cause, and no measurement showing that any drawing practice improves
results. What follows is practitioners' advice.

## The idea

### A diagram answers one question

A whiteboard sketch tries to answer every question at once. The C4 site
describes the temptation to put the entire story on a single diagram, and
the result: a large diagram is hard to understand, and a diagram nobody
understands is one nobody looks at. Its remedy is several simpler
diagrams, each with a specific focus.

Martin Fowler, who writes on software architecture, made a related point about sketches in 2003. Their essence is selectivity, and "comprehensiveness is
the enemy of comprehensibility".

So start from the question. A design raises four:

| Question | Picture |
|---|---|
| Who and what is around the system? | **Context**: the system as one box, among its users and neighbours |
| What runs, and how do the parts talk? | **Running parts**: the box opened |
| What happens, in order, for one request? | **Sequence**: one request traced through the parts |
| Where does data live, and where does it move? | **Data**: the stores and what travels between them |

The first three have names in the sources we read. The fourth is our
addition, explained below.

### One picture holds one level of zoom

The C4 site compares its diagrams to zooming in on an online map. Its
first level shows how the system fits into the world around it. The second
zooms into the system and shows the applications and data stores inside.
The third zooms into one of those, and the fourth into code.

arc42, a published template for describing architecture, has the same
shape. Its context section shows the system as a closed box among its
communication partners. Its next view opens the box, one level at a time.

A **level of zoom** is how far a box has been opened. Each picture stays
at one. The C4 site lists mixed levels among the faults of unguided
diagrams. Our reason is that the reader can no longer tell what kind of
thing a box is.

![Two pictures of the parcel tracker, stacked, at two levels of zoom. At level 1 the tracker is one box, and people send it scans and lookups and wait for a reply. Zooming in opens that box, which becomes the frame of level 2: a tracker program that stores and fetches scans in a database, and waits each time. A third level would open one part and show its pieces, and is drawn only if it adds value. Each picture stays at one level.](../assets/draw-a-system/zoom-levels.svg)

*Two pictures, stacked, each at one level. Zooming in opens one box,
which becomes the frame of the next picture.*

You rarely need every level. The C4 site says the first two are
sufficient for most teams. It says to draw the third only if it adds
value, and it does not recommend the fourth for lasting documentation,
since tools can generate it.

One word needs care. C4 calls a second-level box a **container**: an
application or a data store, something that must be running for the
system to work. Its page on the word opens "Not Docker!". You deploy with
containers of the other kind, so this handbook says **running part**.

### Order and place are separate pictures

Both sources keep structure apart from behaviour. arc42 has one view for
the static parts and a runtime view for concrete behaviour, described as
scenarios. C4 calls its four levels static structure and adds a dynamic
diagram for how the parts work together at run time.

Where the software runs is a third thing. C4 says its second-level
diagram says very little about replication or failover, and puts machines
on a separate deployment diagram. Our four pictures write the machine
inside each running part while that fits, and add a fifth when it does
not.

## How to do it

1. **Write the question first.** One sentence for each picture. It becomes
   the title. Two questions mean two pictures.
2. **Draw the context.** C4's instruction: the system as a box in the
   centre, surrounded by its users and the other systems it interacts
   with. arc42 also accepts a table: each partner, its inputs, its
   outputs.
3. **Open the box and draw the running parts.** One box for each program
   and data store. C4's notation rules and checklist ask four things of a box: a name,
   its type, a short description and, for a running part, its technology.
   If the technology is not chosen yet, Brown said in the 2015 interview,
   list the options.
4. **Make every arrow say four things.**
   - *Direction.* C4: every line is a relationship in one direction.
   - *What is sent.* C4: every line has a label, and a specific one. It
     asks you to avoid single words such as "uses".
   - *What an arrow means.* C4 leaves you the choice between dependency,
     which part relies on which, and data flow, which way data moves.
     Take a program that reads from a database. A dependency arrow points
     at the database. A data-flow arrow points away from it, with the
     data. Choose one, name it in the legend, and make each label read
     correctly in its arrow's direction. This page's box pictures point each
     arrow from the part that starts the exchange, the one that asks or
     sends. For a read that is the dependency direction.
   - *Whether the sender waits.* A sender that waits for the reply is
     calling **synchronously**; one that carries on is calling
     **asynchronously**.
     [Call it now or queue it for later?](../decisions/sync-or-async.md)
     is the later step. C4 fixes no notation for this; it asks that a
     reader understand every line style and arrowhead. So choose a style
     for each and put it in the legend.
5. **Add a title and a legend.** C4 wants both on every diagram. The title
   gives the type of diagram and its scope. The **legend** explains each
   shape, colour, line style and arrowhead.
6. **Trace one request.** A **sequence diagram** shows messages in
   order. This page draws one so: the parts
   across the top, a vertical line under each, each message a line from
   sender to receiver, later messages lower. A request is a solid line
   and a reply a dashed one. That is our convention, stated in its
   legend.

   Draw few. arc42 says to choose scenarios by relevance to the
   architecture, not to describe many. It also accepts a numbered list of steps in
   plain language.
7. **Say where data lives and moves.** No source we read defines a
   separate picture for this. Redraw the running parts with
   every arrow meaning "this data moves", or write a table: the data,
   where it is stored, where it travels.
8. **Keep it as text, beside the design.** Use a tool that draws from text. Mermaid, one of them, turns text
   definitions into pictures, and its text can sit in a Markdown file.
   Structurizr, Brown's tool, argues the case: the source is text, so
   two versions can be compared as text, and it fits review by pull
   request. The same page names costs: the learning curve, the biggest;
   non-technical authors shut out; and most text formats allowing only
   automatic layout, so you do not choose where a box sits.

   We read Mermaid's documentation for sequences only. A box picture can be kept as SVG, a
   text format for pictures: the four on this page are, written by hand.
   Write the title and the legend as plain lines with the diagram text.
9. **Check it as a claim.** C4's test: can each diagram stand alone and
   be mostly understood without a narrative. Ours is stricter. Ask a
   colleague who was not in the room to redraw the system from it. Each
   question they ask is a label you left out.

The reasons stay in the document. Billy Pilger of Ilograph, a company
that sells a diagramming tool, puts it this way: diagrams are good at
showing what, and unsuited to explaining why.

### The artefact is a few pictures, stored as text

You end with two to four pictures, each with a title and a legend, kept
as text files with the design document of step 7.

## A worked example

Take the parcel tracker of [step 1](what-is-system-design.md) in the final
design of [step 6](design-method.md). The tracker, its figures and its
design are our assumptions.

**Context.** Who and what is around the tracker?

![Context picture of the parcel tracker. Drivers and depot staff send it scans from handheld scanners, about 10 million a day, late when a van has no signal. Customers ask it where a parcel is, about 20 million lookups a day. Both wait for a reply. No other system is drawn, because the set-up names none. All figures are assumed.](../assets/draw-a-system/tracker-context.svg)

*The tracker as one box. Figures are assumed.*

The picture shows two groups of people and no neighbouring system, since
our set-up names none. A reviewer should ask whether that is true. A
context picture is where a missing neighbour gets noticed.

**Running parts.** What runs, and how do the parts talk? Step 6 ended
with four machines: machine 1 takes scans, two copies answer lookups, and
a standby stores each scan before the tracker replies. Drawing it forced
three things that step 6 left unsaid:

- **What answers a lookup.** Step 6 counted every lookup against a copy
  and none against machine 1. So the tracker program must run beside each
  copy too.
- **What sends a scan to the standby.** We draw the main database sending
  it. The program could. That is a new assumption.
- **Which of the two copies a lookup reaches.** Nothing in the design
  decides. The picture says so.

Step 6 chose no technology, so no box names one, and the legend says so.

![The running parts of the parcel tracker's final design. A scanner sends a scan to the tracker program on machine 1 and waits. The program writes it to the main database on machine 1 and waits. The main database sends each scan to a standby on machine 4 and waits until it is stored, and sends each scan to two database copies on machines 2 and 3 without waiting. A customer's browser asks a tracker program on machine 2 or 3 where a parcel is, and that program, the same one as on machine 1, reads the parcel's scans from the copy on its own machine. Which of the two answers is not decided. No technology is named. Scans and lookups share no machine. The design is assumed.](../assets/draw-a-system/tracker-running-parts.svg)

*The tracker's box, opened. An open arrowhead marks the one sender that
does not wait.*

By C4's advice the copies, the standby and the machine numbers belong on a deployment diagram.
We depart from that: the copies are the whole of step 6's design, and
four machines still fit one picture. With more, split it.

**One lookup, in order.**

![A sequence for one lookup, read downward. The customer's browser asks the tracker program on machine 2 where parcel N is, and waits. The program asks the database copy on the same machine for the scans of N, and waits. The copy replies with the scans. The program replies with the place and history. The copy can be a little behind the main database, so the answer can lack the newest scan. The target is 1 second from the first message to the last for 99% of lookups. All of it is assumed.](../assets/draw-a-system/lookup-sequence.svg)

*Four messages. The sequence shows order, and the point where an answer
can be old.*

As text, in Mermaid's format, the same sequence is eight lines, with the
title and legend as plain lines above them. In Mermaid `->>` draws a
solid line and `-->>` a dotted one.

```text
Title:  One lookup, in order
Legend: solid, a request, sender waits
        dashed, the reply

sequenceDiagram
  participant B as Customer's browser
  participant P as Tracker program
  participant C as Database copy
  B->>P: where is N?
  P->>C: read scans of N
  C-->>P: the scans of N
  P-->>B: place, history
```

A scan is the other request that matters. Here it is as a numbered list:

1. The scanner sends a scan to the program on machine 1, and waits.
2. The program writes it to the main database.
3. The main database sends it to the standby and waits until it is
   stored.
4. The program replies "accepted".
5. Later, with nobody waiting, the two copies receive it.

**Data.** A table is enough here.

| Data | Lives | Moves |
|---|---|---|
| A scan, 200 bytes | On the scanner until accepted. Then in the main database, the standby and both copies | Scanner to program to main database; to the standby before the reply; to the copies after |
| A parcel's history | Not stored: built from the scans at each lookup | Copy to program to browser |

Each of the four stores holds every scan, so each grows by step 6's
10,000,000 × 200 bytes = 2 GB a day.

## Where it goes wrong

Most of these come from Pilger's two lists of common diagram mistakes.

- **One picture of everything.** Pilger calls a master diagram of a whole
  system almost always a mistake. You notice it when you cannot state the
  picture's question in one sentence.
- **Mixed levels.** You notice it when one box on the picture could be
  drawn inside another.
- **An arrow with no words.** Pilger: it says two things are related, and
  not how.
- **A label that disagrees with its arrow.** The C4 checklist asks about
  this. Read each arrow aloud as a sentence: sender, label, receiver.
- **No legend.** You notice it when a colour or a dashed line means
  something only its author knows.
- **A kind in place of a name.** Pilger: a type says what sort of thing a
  box is, and a name tells it from others of that sort. Give both. You
  notice it when two boxes could swap labels.
- **A box joined to nothing.** Its role is unclear, Pilger says.
- **The conveyor belt.** Pilger's name for a flow drawn as a neat line
  from part to part, when the real system has round trips. Draw a
  sequence.
- **The stale picture.** The C4 site says a context diagram changes very slowly and a code diagram can go stale very quickly. Draw the slow levels yourself,
  and generate the fast ones or leave them out.

## Check yourself

<details>
<summary>1. Which pictures does a design need, and what must every box and arrow say?</summary>

Up to four: the surroundings, the running parts, one request in order,
and where data lives and moves. A box gives a name, its kind, what it
does and any technology chosen. An arrow points one way and says what is sent and whether the
sender waits.

</details>

<details>
<summary>2. A colleague sends one diagram: 25 boxes that mix services, tables, functions and servers, joined by coloured lines. What do you ask for?</summary>

The questions it is meant to answer, then one picture for each, at one
level of zoom. Functions and tables sit inside services, so they belong a
level down. Each needs a legend and labelled lines.

</details>

<details>
<summary>3. A diagram has a bare arrow from Orders to Billing. One engineer reads "Orders calls Billing and waits". Another reads "Billing collects orders later". Billing goes down, and they disagree on whether orders stop. What was missing?</summary>

Everything an arrow must say: whether arrows mean dependency or data
flow, what is sent, and whether the sender waits. A label such as "sends
each order, does not wait" and a legend would have settled it.

</details>

## Read or watch next

- **Simon Brown, the C4 model site: "Diagrams" and "Notation"** (about 100 and 600 words). The levels, and the rules for boxes, lines and
  legends. Read in full.
  [Read](https://c4model.com/diagrams)
- **The C4 diagram review checklist** (one short page). Questions to put
  to your own picture. Read in full.
  [Read](https://c4model.com/diagrams/checklist)
- **Billy Pilger, "7 Common Mistakes in Architecture Diagrams"** (the
  page says 6 minutes). Concrete faults and fixes. Text read in full; its
  pictures were not seen.
  [Read](https://www.ilograph.com/blog/posts/diagram-mistakes/)
- **Software Engineering Radio 228, Simon Brown on architecture
  sketches** (a podcast with an edited transcript). The same rules in
  conversation. Transcript read in full; not listened to.
  [Listen](https://se-radio.net/2015/06/episode-228-software-architecture-sketches-with-simon-brown/)
- **arc42, sections 3, 5, 6 and 7** (short reference pages). The same
  views from a documentation template. Read in part.
  [Read](https://docs.arc42.org/section-3/)

## Sources

What each source was used for, and how much of it we read. Nothing was
watched or listened to. **No figure or diagram in any source was seen**:
we read the words around them. On a page about drawing that is a real
limit, and it means nothing here describes how a source's own pictures
look.

| Source | Access | Used for |
|---|---|---|
| Simon Brown, [the C4 model site](https://c4model.com/) (a living site, undated) | full text read of the pages Introduction, Abstractions, Software system, Container, Diagrams and its pages for each diagram type, Notation, Checklist, the diagrams FAQ and Tooling; partial read of the Component page (two paragraphs); the general FAQ in full (by the fact checker); example diagrams and their keys not seen | Brown as the model's author; the temptation to put the whole story on one diagram, and splitting into simpler diagrams with a specific focus; the map comparison and the four levels; mixed levels among the faults of unguided diagrams; two levels being sufficient for most teams, the third only if it adds value, the fourth not recommended for lasting documentation; what a container is, and "Not Docker!", quoted; static structure diagrams and the dynamic diagram; the second level saying little about replication and failover, with deployment drawn separately; the context instruction; the four things asked of a box (the name from the checklist); one direction and a specific label on every line; the choice between dependency and data flow, with the label matching the direction; no fixed notation for waiting, and the checklist's question on line styles and arrowheads; a title and a legend on every diagram; the stand-alone test and the checklist; how fast each level changes; its advice to generate code diagrams or not draw them |
| arc42, template documentation, [section 3](https://docs.arc42.org/section-3/), [section 5](https://docs.arc42.org/section-5/), [section 6](https://docs.arc42.org/section-6/) and [section 7](https://docs.arc42.org/section-7/) (undated) | partial read: for each section the Content, Motivation and Form text and the template stubs; the tips and linked examples not read; figures not seen | The system as a closed box among its communication partners; the next view opening the box level by level; a static view and a runtime view of scenarios; a table allowed for the context; few scenarios, chosen by relevance; a numbered list of steps allowed for a scenario |
| Mermaid project, [introduction](https://mermaid.js.org/intro/) and [sequence diagram syntax](https://mermaid.js.org/syntax/sequenceDiagram.html) (living documentation) | partial read: the opening description and the Markdown example; the table of arrow types | Text definitions turned into pictures; the text sitting in a Markdown file; the two arrow forms in our eight-line example, one solid and one dotted |
| Simon Brown, Structurizr documentation, [Why "as code"?](https://docs.structurizr.com/as-code) and its [home page](https://docs.structurizr.com/) (living documentation). Brown's own tool, so an advocate's page | full text read (the opening sections by the fact checker) | The source being text, which makes versions simple to compare (the page says easy to diff), and fitting pull requests; the three costs |
| Martin Fowler, [UmlAsSketch](https://martinfowler.com/bliki/UmlAsSketch.html), 2003 | full text read | Selectivity as the essence of sketching; the sentence quoted |
| Billy Pilger, Ilograph, [7 Common Mistakes in Architecture Diagrams](https://www.ilograph.com/blog/posts/diagram-mistakes/), 2020. A diagramming-tool vendor's blog | full text read; example diagrams not seen | Unlabelled arrows; diagrams showing what and not why |
| Billy Pilger, Ilograph, [7 More Common Mistakes in Architecture Diagrams](https://www.ilograph.com/blog/posts/more-common-diagram-mistakes/), 2026 | full text read (mistakes 5 to 7 by the fact checker); example diagrams not seen | The master diagram; a type in place of a name; a box joined to nothing; the conveyor belt and the sequence diagram as its fix |
| Spotify Engineering, [Software Visualization: Challenge, Accepted](https://engineering.atspotify.com/2022/07/software-visualization-challenge-accepted/) (25 July 2022) | full text read (by the fact checker); figures not seen | The whiteboards that needed a guide; digital tools not helping while Spotify had no conventions; adopting C4's notation and practices and defining three kinds of diagram of its own; generating diagrams so they stay up to date; benefits reported without figures |
| Simon Brown interviewed by Sven Johann, [SE Radio 228](https://se-radio.net/2015/06/episode-228-software-architecture-sketches-with-simon-brown/), 2015 | transcript read: the publisher's transcript in full (by the fact checker); it reads as edited and condensed; not listened to | His impression that upward of 90 percent of sketches drawn with little guidance in his design exercises are ineffective; listing the options when a technology is not chosen |

**Our own reasoning, not taken from a source:**

- The set of four pictures and the question each answers. C4 names up to
  seven kinds of diagram and arc42 a context section and three views; our set matches neither.
- The data picture as a separate thing, and a table as one form of it.
  arc42 allows a table in its context section.
- "Running part" as this handbook's word for C4's container.
- Our reason for one level to a picture: that a reader cannot tell what
  kind of thing a box is. C4 names the fault and the remedy.
- That every arrow should say whether the sender waits, and that the
  style goes in the legend. C4 asks only that line styles be understood.
- The question written first, as the title.
- The example of a program reading from a database, and running this
  page's arrows from the part that asks or sends.
- How this page draws a sequence: the layout, a solid line for a request
  and a dashed line for a reply. In the box pictures, a filled arrowhead
  for a sender that waits and an open one for a sender that does not. It is our convention. The
  researcher read the UML (Unified Modeling Language) specification in part, the publisher's site
  refused the fact checker's request, and nothing here rests on it.
- Writing the machine inside each running part while that fits.
- Keeping a box picture as SVG, and the title and legend as plain lines
  with the diagram text.
- The colleague test: redraw the system. C4's test is that a diagram
  stands alone.
- Calling a diagram a claim.
- That the top two levels are the ones to draw yourself. It applies C4's
  account of how fast each level changes.
- The parcel tracker's pictures: the three things drawing forced, the
  program running beside each copy, the main database as the sender to
  the standby, the machine numbers, the scan as a list, the data table
  and the departure from C4 on deployment.
- How to notice each mistake, except reading an arrow aloud, which
  restates the C4 checklist's question.
- The three self-check answers.
- That no incident report names a misleading diagram as a cause, and that
  no measurement supports any drawing practice. We found none; we cannot
  show that none exists.

**Things we did not verify and left out:** the UML specification (see above); Philippe Kruchten's 1995 paper
on the "4+1" views, which we could open only as a copy hosted by a third
party, and this project does not use such copies; Edward Tufte's books;
the classic data flow diagram notation; the documentation of D2, another text-to-diagram tool, which we did not read; Ben
Shneiderman's work on overview and zoom, which Brown cites; Brown's
conference talks, of which we read no transcript; an InfoQ podcast with
Brown, of which we read only the publisher's notes; everything a source
conveys only in a figure.

The research notes for this page are kept in the project repository.
