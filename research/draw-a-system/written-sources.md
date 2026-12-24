# Research notes: "How do you draw a system?" (written sources)

Slug: `draw-a-system`. Path step 8. Format: foundation. Researcher pass over written sources
(the C4 model's official site, the arc42 documentation, one paper, one specification, tool
documentation, practitioner articles). Talks and transcripts are in `talks-and-incidents.md` in
this folder. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and converted to
plain text (`w3m`, `pdftotext`); I read the text itself, not a summarising tool's digest. A web
search tool was used only to find addresses. **No diagram or figure was seen.** Every source
here is about pictures, and I read only the words around them: captions, alt text, rules and
checklists. Anything a source shows only in an example diagram is not in these notes. No site
refused a request except where a row says so, and nothing was tried to get round a failure.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked against a source. Supports no claim.
- `[derived]`: my own inference from verified passages.

Short quotations below are **for the fact checker to match against the source, not for the page**.
Each is under 25 words.

**Not repeated here.** `research/design-method/written-sources.md` row W15 read two entries of
the C4 FAQ and the C4 home page; rows W13 and W14 read arc42's method and overview pages. This
pass read the C4 site far more widely (W1 below) and the arc42 view sections (W2). Ubl's "Design
Docs at Google" is read in full in `research/write-it-down/written-sources.md` (row W1 there);
its remark on the system-context diagram is used below by pointing to that row.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | The C4 model for visualising software architecture (official site) | Simon Brown | living site; dates in the FAQ run 2006 to 2016 for the model's history | https://c4model.com/ and its pages `/introduction`, `/abstractions`, `/abstractions/software-system`, `/abstractions/container`, `/abstractions/component` (opening only), `/diagrams`, `/diagrams/system-context`, `/diagrams/container`, `/diagrams/component`, `/diagrams/code`, `/diagrams/system-landscape`, `/diagrams/dynamic`, `/diagrams/deployment`, `/diagrams/notation`, `/diagrams/checklist`, `/diagrams/faq`, `/tooling`, `/faq` | 2 (the author's own definition of his model) | full text read for each page listed, with two limits: `/abstractions/component` was read only to its second paragraph, and `/faq` to the start of "Does the C4 model scale?" inclusive, not beyond | All text on those pages. Example diagrams and diagram keys were not seen. Not read: the Microservices, Queues and topics, Code abstraction and abstractions-FAQ pages, the book page, the AI page, the interactive example. A page I guessed at `/more` returned "not found". |
| W2 | arc42 template documentation: section 3 "Context and Scope", section 5 "Building Block View", section 6 "Runtime View", section 7 "Deployment View" | arc42 (Gernot Starke, Peter Hruschka) | footer 2003 to 2026 | https://docs.arc42.org/section-3/ , `/section-5/`, `/section-6/`, `/section-7/` | 2 | partial read | For each: Content, Motivation, Form and the template stubs. For section 6 also the titles of the first three practical tips. Not read: the tips' bodies, the linked examples. Figures not seen. |
| W3 | Architectural Blueprints: The "4+1" View Model of Software Architecture | Philippe Kruchten | IEEE Software 12(6), November 1995 | copy read: host `www.cs.ubc.ca`, file `4+1view-architecture.pdf`, in a faculty member's teaching-papers directory (full address left out of these notes because it contains a personal directory; a search for the paper title finds it) | 1 | partial read, **from a copy that is not the author's** | Abstract, Introduction, "An Architectural Model" (the five views and figure 1's labels), "Scenarios", "Tailoring the Model", the start of "Documenting the architecture". Not read: the detailed sections on each of the four views and their notations, the correspondence rules. **Provenance:** the author's own publication page (https://philippe.kruchten.com/architecture/) lists the paper by DOI only and hosts no copy that I found. The copy read sits on another academic's course page at a university. It is not an author-hosted or employer-published copy in the sense of `docs/sources.md`. I did not request the journal's page. The owner or fact checker should decide whether this copy may support a claim; if not, treat W3 as `abstract only` (the abstract is quoted in item 3) and lean on W1's FAQ, which names 4+1 as an inspiration. |
| W4 | OMG Unified Modeling Language, version 2.5.1 (formal specification) | Object Management Group | December 2017 (on the title page) | https://www.omg.org/spec/UML/2.5.1/PDF | 1 | partial read | Within clause 17 "Interactions" only: the introduction's list of interaction diagram variants; the Lifeline semantics and notation paragraphs; the Message notation paragraph listing arrow forms. Found by searching the extracted text. Not read: the rest of the 796-page document, the figures. |
| W5 | Mermaid documentation: introduction and "Sequence diagrams" syntax | Mermaid project | living docs | https://mermaid.js.org/intro/ and https://mermaid.js.org/syntax/sequenceDiagram.html | 1 for what the tool does | partial read | Intro: the opening description and the Markdown embedding example. Sequence page: the table of supported arrow types. |
| W6 | Structurizr documentation: home page and "Why 'as code'?" | Simon Brown (Structurizr) | living docs | https://docs.structurizr.com/ and https://docs.structurizr.com/as-code | 1 for the tool; 2 as argument | partial read | Home: the description paragraphs. "Why as code": from "Learning curve and authoring experience" to the Summary. Not read: the opening sections of that page before "Learning curve". |
| W7 | PlantUML: "Sequence diagram" page | PlantUML project | living docs | https://plantuml.com/sequence-diagram | 1 for the tool | partial read | The opening description and the first lines of "Basic Examples" only. |
| W8 | UmlAsSketch (bliki entry) | Martin Fowler | 28 May 2003 (on the page) | https://martinfowler.com/bliki/UmlAsSketch.html | 2 | full text read | The whole entry (about 300 words). |
| W9 | 7 Common Mistakes in Architecture Diagrams | Billy Pilger (Ilograph) | 14 Jan 2020 (on the page); "6 min read" | https://www.ilograph.com/blog/posts/diagram-mistakes/ | 2 (a diagramming-tool vendor's blog; concrete rules, with a product interest) | full text read | All seven mistakes. The example diagrams were not seen, only their captions. |
| W10 | 7 More Common Mistakes in Architecture Diagrams | Billy Pilger (Ilograph) | 12 Mar 2026 (on the page); "6 min read" | https://www.ilograph.com/blog/posts/more-common-diagram-mistakes/ | 2 | partial read | Mistakes 1 to 4 in full; the headings of 5 to 7 ("Meaningless animations", "Fan traps", "Assuming AI can create quality diagrams from source code"). |
| W11 | The C4 Model for Software Architecture | Simon Brown, on InfoQ | 25 Jun 2018 (on the page); "6 min read" | https://www.infoq.com/articles/C4-architecture-model/ | 2 | partial read | Key Takeaways, the opening paragraphs, the "Notation" section and the closing paragraph. Not read: the level-by-level walk-through in the middle (covered by W1). |
| W12 | D2 documentation, tour introduction | Terrastruct | n/a | https://d2lang.com/tour/intro/ | 1 for the tool | could not access | The address returned a page of unrelated navigation text (a chat product's menus), not the D2 documentation. Nothing about D2 was read. Not retried another way. |
| W13 | Edward Tufte's books (*The Visual Display of Quantitative Information*, *Envisioning Information*) | Edward Tufte | 1983, 1990 (from memory) | not fetched; the author's site notebook page (https://www.edwardtufte.com/notebook/) was downloaded but holds forum notes, not the books | 2 | model memory | Paid books; nothing opened. Supports no claim. |
| W14 | Design Docs at Google | Malte Ubl | 2020 | see `research/write-it-down/written-sources.md` row W1 | 1 | full text read (in that pass) | Used here only for the "System-context-diagram" paragraph. |
| W16 | Software Visualization: Challenge, Accepted | Spotify Engineering (authors not captured) | July 2022 (from the address; date not read on the page) | https://engineering.atspotify.com/2022/07/software-visualization-challenge-accepted/ | 1 | partial read | The summary at the top, "Solving the software visualization challenge", "Leveraging the C4 model to create Spotify diagrams", the start of the automation section, "The benefits of C4". Not read: the system model section, the closing. Figures not seen. |
| W15 | The Art of Crafting Architectural Diagrams | Ionut Balosin, on InfoQ | 2017 (per W11, which says "last year" in 2018) | not fetched | 2 | model memory | Named by W11 as describing common diagram problems. Not opened in this pass; a lead only. |

---

## 2. Findings

Grouped to the foundation anatomy: why this matters, the idea, how to do it, material for the
worked example, where it goes wrong.

### 2.1 Why this matters

1. **Left alone, engineers draw pictures nobody else can read.** Brown: ask a developer to
   communicate architecture with diagrams "and you'll likely get a confused mess of boxes and
   lines". (W1, introduction) `[verified: read in source]`
2. **The named faults of ad hoc diagrams.** C4's introduction lists them: notation not explained
   or inconsistent; purpose of elements ambiguous; relationships missing or unlabelled; generic
   terms such as "business logic"; unexplained acronyms; technology choices missing; "Levels of
   abstraction are mixed." Across a set of diagrams: inconsistent notation and naming, no clear
   reading order, no clear transition from one diagram to the next. (W1)
   `[verified: read in source]`
3. **The problem is thirty years old and has the same shape.** Kruchten, 1995: authors of
   one-diagram architectures "have struggled hard to represent more on one blueprint than it can
   actually express". Are the boxes programs, source code, computers or logical groupings? Are
   the arrows compilation dependencies, control flows or data flows? "Usually it is a bit of
   everything." (W3; see the provenance note on W3) `[verified: read in source]`
4. **What good diagrams are used for.** Communication inside and outside the team, onboarding,
   architecture reviews, risk identification, threat modelling. (W1, introduction)
   `[verified: read in source]`
4a. **An operating company's account of the same trouble.** Spotify: to understand a whiteboard
   of boxes and arrows you had to ask the team beside it. "What do the boxes represent? Do they
   all mean the same thing? Do arrows indicate dependency or information flow?" Moving to
   digital tools did not help "without conventions on how to visualize our software". They
   adopted C4's notation and practices with three diagram types (system landscape, system
   context, and a components diagram equal to C4's container diagram), and generate the diagrams
   from software metadata so that they "always stay up to date". (W16)
   `[verified: read in source]` Benefits are reported in words only; no measure is given.
5. **A diagram in a design document orients the reader.** Ubl: a system-context diagram "shows
   the system as part of the larger technical landscape" so readers can place the new design in
   an environment they already know. (W14) `[verified: read in source]`

### 2.2 The idea: several views, at fixed levels of zoom

6. **One picture cannot carry everything; use several views.** Kruchten's remedy: describe an
   architecture "using several concurrent views, each one addressing one specific set of
   concerns". His five: logical, process, physical, development, plus scenarios that tie them
   together. (W3) `[verified: read in source]`
7. **Not every system needs every view.** Kruchten: "Views that are useless can be omitted", for
   example the physical view with one processor; "The scenarios are useful in all
   circumstances." (W3) `[verified: read in source]`
8. **C4's levels of zoom.** A system context diagram shows how the system "fits into the world
   around it"; a container diagram zooms into the system, "showing the applications and data
   stores inside it"; a component diagram zooms into one container; a code diagram zooms into
   one component. The site's analogy is zooming in and out of an online map. (W1)
   `[verified: read in source]`
9. **The abstractions behind the levels.** "A software system is made up of one or more
   containers (applications and data stores)", each containing components, implemented by code
   elements; people use the systems. (W1, abstractions) `[verified: read in source]`
10. **"Container" does not mean a Docker container.** The page opens "Not Docker!": a container
    "represents an application or a data store", something "that needs to be running in order
    for the overall software system to work". Examples: a server-side web application, a
    single-page application, a mobile app, a database schema, a blob store, a serverless
    function. (W1, container) `[verified: read in source]` The page must handle this word with
    care, since the reader deploys with containers. Brown himself says teams may "change the
    terminology if needed". (W1) `[verified: read in source]`
11. **A component is not separately deployable.** In C4 it is "a grouping of related
    functionality encapsulated behind a well-defined interface"; all components in a container
    run in the same process space. (W1, component) `[verified: read in source]`
12. **Two levels are enough for most teams.** You need only the levels that add value: "the
    system context and container diagrams are sufficient for most software development teams."
    (W1, diagrams) `[verified: read in source]` The site marks
    system context and container as recommended for all teams, component as "only create
    component diagrams if you feel they add value", and code as not recommended for long-lived
    documentation because tools can generate it. (W1) `[verified: read in source]`
13. **arc42 has the same shape under other names.** Section 3 delimits the system from "all its
    communication partners (neighboring systems and users)" and shows it "as a black box".
    Section 5, the building block view, is "a hierarchial collection of black boxes and white
    boxes": level 1 opens the whole system, level 2 zooms into chosen blocks, and so on. It
    calls this view mandatory and likens it to a floor plan. (W2) `[verified: read in source]`
    Brown's FAQ maps them: context and scope to the system context diagram; building block
    level 1 to the container diagram; level 2 to the component diagram. (W1, FAQ)
    `[verified: read in source]`
14. **Structure and behaviour are different pictures.** arc42's building block view is "the
    static decomposition"; its runtime view "describes concrete behavior and interactions" as
    scenarios. (W2) C4 calls its four core diagrams "static structure diagrams" and adds a
    dynamic diagram for "how elements in the static model collaborate at runtime". (W1)
    `[verified: read in source]`
15. **Where the software runs is a third picture.** C4: the container diagram "says very little
    about deployment aspects such as clustering, load balancers, replication, failover";
    deployment goes in a separate diagram, one per environment. (W1, container and deployment)
    arc42: the deployment view shows the infrastructure and "the mapping of (software) building
    blocks" to it. (W2) `[verified: read in source]`
16. **A sketch is selective on purpose.** Fowler: "The essence of sketching is selectivity", and
    his line "comprehensiveness is the enemy of comprehensibility". (W8)
    `[verified: read in source]`

### 2.3 How to do it: which few diagrams

17. **Start with context.** C4: "Draw a diagram showing your system as a box in the centre,
    surrounded by its users and the other systems that it interacts with." Detail is not the
    point; it is a diagram "that you could show to non-technical people". (W1)
    `[verified: read in source]` arc42 allows a table in place of or beside the diagram: three
    columns for the communication partner, the inputs and the outputs. (W2)
    `[verified: read in source]`
18. **Then the containers.** The container diagram shows "the high-level shape of the software
    architecture and how responsibilities are distributed across it", the major technology
    choices, and how containers communicate. Audience: developers and operations staff. (W1)
    `[verified: read in source]`
19. **One request as a sequence.** C4's dynamic diagram has a collaboration style (free layout,
    numbered interactions) and a sequence style; both "show the same information". It should be
    "used sparingly to show interesting/recurring patterns or features that require a
    complicated set of interactions". Scope: "A particular feature, story, use case". (W1)
    `[verified: read in source]`
20. **Pick few scenarios, and pick by importance.** arc42: the criterion is "architectural
    relevancy"; "It is not important to describe a large number of scenarios." Candidate areas:
    important use cases, interactions at critical external interfaces, start-up and shutdown,
    "error and exception scenarios". (W2) `[verified: read in source]` Tip titles on the same
    page: "Document only a few runtime scenarios!" and "Document 'schematic' (instead of
    detailed) scenarios!" (titles only read). (W2) `[verified: read in source]`
21. **A scenario need not be a diagram.** arc42 lists notations for a scenario, beginning with a
    "numbered list of steps (in natural language)", then activity diagrams or flow charts,
    sequence diagrams, and state machines. (W2) `[verified: read in source]`
22. **Data flow.** `[derived]` No source read defines a separate "data flow diagram" for this
    purpose. What the sources give: arrows on a structure diagram may show data flow in place of
    dependency (item 27); arc42's business context names "domain specific inputs and outputs"
    for each partner (W2); C4's FAQ says other aspects such as data models are outside its scope
    and can be drawn with other notations (W1). The page can teach data flow as a choice of what
    the arrows mean on a container-level picture, and should not claim a named standard for it
    from these sources. Classic data flow diagram notation was not researched.
23. **Deployment, when it matters.** arc42: document it especially "when your software is
    executed as distributed system with more then one computer". (W2) C4 marks the deployment
    diagram as recommended, with deployment nodes that can be nested and infrastructure nodes
    such as "DNS services, load balancers, firewalls". (W1) `[verified: read in source]`

### 2.4 How to do it: what boxes and arrows must say

24. **Every diagram: a title and a legend.** C4 notation: every diagram "should have a title
    describing the diagram type and scope" and "a key/legend explaining the notation being used
    (e.g. shapes, colours, border styles, line types, arrow heads, etc)". This holds for
    standard notations too, "as not everybody will know the notation being used". (W1, notation)
    `[verified: read in source]`
25. **Every box: a name, a type, a short description, and a technology where it applies.** "The
    type of every element should be explicitly specified"; every element "should have a short
    description"; "Every container and component should have a technology explicitly
    specified." (W1, notation) `[verified: read in source]` Brown elsewhere: the extra text
    "removes much of ambiguity typically seen on software architecture diagrams". (W11)
    `[verified: read in source]`
26. **Every arrow: one direction and a label.** "Every line should represent a unidirectional
    relationship." "Every line should be labelled", the label matching the direction, and
    specific, "ideally avoiding single words like, 'Uses'". Between containers, the
    "technology/protocol" should be on the line. (W1, notation) `[verified: read in source]`
27. **Say what the arrow means: dependency or data flow.** C4 diagrams FAQ: "This is your
    choice." Either works, but "make sure that the description of the line matches the direction
    of the arrow". Its example: "sends customer update events to" is clearer than the bare noun
    phrase. (W1, diagrams FAQ) `[verified: read in source]`
28. **Synchronous or asynchronous.** `[derived]` from W1 and W4: C4 does not fix a notation for
    it; its checklist asks only that the reader understands "the meaning of all line styles
    used? (e.g. solid, dashed, etc)" and of all arrow heads. So the rule the page can state is:
    pick a line style for asynchronous messages and put it in the legend. The formal convention
    exists in UML sequence diagrams (item 31).
29. **Colour, shape and size carry meaning only if the legend says so.** The checklist asks
    whether the reader understands all colours, shapes, icons, border styles and element sizes.
    The notation page adds: keep colour coding consistent within and across diagrams, and mind
    "black and white printers, color blindness". (W1) `[verified: read in source]`
30. **The stand-alone test.** Ask "whether each diagram can stand alone, and be (mostly)
    understood without a narrative". (W1, notation) `[verified: read in source]` The review
    checklist turns this into yes-or-no questions in three groups: general (title, type, scope,
    key), elements, relationships. (W1, checklist) `[verified: read in source]`
31. **Sequence diagram basics, from the specification.** A sequence diagram is the most common
    interaction diagram and "focuses on the Message interchange between a number of Lifelines".
    A lifeline is drawn as a rectangle "head" with a vertical line below it, which may be
    dashed. Order down a lifeline is the order of events; the specification says the absolute
    distances between them are "irrelevant for the semantics". A message is a line from sender
    to receiver that never runs upward. Arrow forms: "An asynchronous Message ... has an open
    arrow head"; "A synchronous Message ... has a filled arrow head"; a reply has "a dashed
    line". (W4, clause 17) `[verified: read in source]`
32. **Tools do not all follow the specification's arrows.** Mermaid's table describes `->>` as
    "Solid line with arrowhead", `-->>` as dotted with arrowhead, and `-)` as "Solid line with
    an open arrow at the end (async)". (W5) `[verified: read in source]` `[derived]`: a reader
    cannot rely on arrowhead shape across tools, which is one more reason for labels and a
    legend.
33. **Technology on the picture.** Brown recommends a technology on each container and component
    (item 25). For an up-front design where the choice is open, see `talks-and-incidents.md`
    (T1), where he says to list the options.

### 2.5 How to do it: one idea per diagram

34. **Split, at one level of abstraction each.** C4 FAQ: it is tempting "to try and include the
    entire story on a single diagram"; large diagrams are hard to understand "because the
    cognitive load is too high. And if nobody understands the diagram, nobody is going to look
    at it." Split into simpler diagrams, each with a specific focus, each telling part of the
    same story "at the same level of abstraction". (W1, FAQ) `[verified: read in source]`
35. **The same rule from a tool vendor.** Ilograph: a "master" diagram that tries to show a whole
    system at once is "almost always a mistake"; break it into perspectives. And split a busy
    diagram into several, "each focused on one or two concerns at a time". (W9, W10)
    `[verified: read in source]`
36. **Words beside the picture.** Ilograph: diagrams are "great at showing what" and "unsuitable
    for explaining why"; put prose alongside. (W9) `[verified: read in source]` This is the link
    back to step 7: the reasons live in the document and its decision records.

### 2.6 Diagrams as code

37. **What it means.** The diagram is produced from text. Mermaid "renders text definitions into
    SVG", and its text can sit in a fenced block in a Markdown file. (W5) PlantUML: sequence
    diagrams "are defined entirely in text"; "The source is the single point of truth". (W7)
    `[verified: read in source]`
38. **Why.** Structurizr: the source "is just text", the author controls where it is stored,
    versions "are therefore easy to diff", and it fits "pull request development processes".
    (W6) `[verified: read in source]` `[derived]`: the same argument as keeping decision records
    with the code in step 7.
39. **Its costs, from an advocate.** "The biggest downside of an 'as code' approach is the
    increased learning curve." It also "does isolate non-technical people" as authors. Most
    text formats "do only support automatic layout", so the author gives up control of where
    boxes sit. (W6) `[verified: read in source]`
40. **Diagramming versus modelling.** Structurizr's pitch is "models as code": one model, many
    diagrams, so names stay consistent across views. (W6) C4's tooling page lists this as a
    question to ask of any tool, beside whether the data lives "in git next to your source
    code". (W1, tooling) `[verified: read in source]`
41. **Whiteboard first.** C4 tooling page: for design sessions "a whiteboard or flip chart paper"
    may be better for collaboration and quick iteration; tools are for long-lived documentation.
    (W1) Fowler: sketches are done "quickly and collaboratively", commonly on a whiteboard. (W8)
    `[verified: read in source]`
42. **How fast each level goes stale.** C4 diagrams FAQ: context changes "very slowly"; container
    "relatively slowly" unless the system is heavy with microservices or functions; component
    diagrams may change frequently; code diagrams "very quickly", so either do not draw them or
    generate them. (W1) `[verified: read in source]`

### 2.7 Where it goes wrong

Sourced mistakes, each with how to notice it. `[verified: read in source]` unless marked.

43. **Mixed levels of abstraction.** A function drawn beside a whole database service. Notice:
    boxes of different kinds joined by one arrow. Fix: relate things of the same level; split
    the diagram. (W1 introduction; W9)
44. **Unlabelled arrows.** Ilograph: "unlabeled arrows are almost always wrong", since they say
    two things are related "but not precisely how". Its stated exception: repeated arrows with
    the same label close together. (W9)
45. **Arrows whose label and direction disagree.** (W1, checklist and diagrams FAQ)
46. **No legend.** (W1, notation and checklist)
47. **Boxes labelled by type and not by name.** Ilograph: a type says what kind of thing it is; a
    name tells it apart from others of that kind. Give both. (W10)
48. **A box connected to nothing.** Its role "is completely unclear". (W10)
49. **Too many concerns in one picture**, such as resources, network zones and scaling groups
    together. (W9)
50. **Misleading nesting.** Boxes inside boxes say "runs inside"; drawing one thing inside
    another for convenience teaches a falsehood. (W9)
51. **Missing context.** No indication of where the parts live. (W9)
52. **The "conveyor belt".** A flow drawn as a neat one-way line from part to part when the real
    system has round trips and an orchestrator. Ilograph's fix is a sequence diagram. (W10)
53. **The generic picture.** A diagram of how such systems look in general, in place of this
    system with its named parts. (W9)
54. **Treating the levels as a process or an org chart.** Brown calls it "A common misconception"
    that design should proceed level by level with different people owning each level; the
    model "implies nothing about the process of delivering software". (W1, FAQ; also read by
    `design-method`)
55. **Deployment detail on a structure diagram.** (W1, container notes)
56. **Drawing the code level by hand.** (W1, code and diagrams FAQ)

### 2.8 Material for the worked example

The page draws the parcel tracker. No source supplies that example. Sourced shapes it can
follow `[derived]`: a context diagram with the system in the centre, its users and the outside
systems around it (item 17); a container diagram with a name, type, description and technology
in every box and a labelled one-way arrow for every relationship (items 25 and 26); one sequence
for one request with the specification's arrow convention stated in a legend (item 31); a
legend and a title on each (item 24); and the checklist in item 30 as the self-review.

---

## 3. Numbers

This topic has almost no numbers, and none is needed for a claim.

| Number | Source | Date | Conditions |
|--------|--------|------|------------|
| Four levels of static diagram (context, container, component, code) and three supporting types (system landscape, dynamic, deployment) | C4 site (W1) | living site | The model's own definition. |
| Two of the four levels "are sufficient for most software development teams" | C4 site (W1) | living site | The author's judgement, not a survey. |
| Five views: four plus scenarios | Kruchten (W3) | 1995 | The paper's model; see the provenance note. |
| Roots of C4 "somewhere in the region of 2006-2009"; diagram types named early 2010; the name first used early 2011; "classes" renamed "code" during 2015 to 2016 | C4 FAQ (W1) | living site | The author's own account; he says exact dates are hard to pin down. |
| Brown "has personally taught the C4 model to 10,000+ people in ~40 countries" | C4 FAQ (W1) | living site | Self-reported; not needed on the page. |
| The FAQ's scaling example: "600 components rather than 6", and one diagram of 8 services replaced by 8 diagrams | C4 FAQ (W1) | living site | Illustrative, not measured. |

Derived arithmetic: none.

---

## 4. Disagreements and open questions

- **Standard notation or plain boxes.** C4 is "notation independent" and says teams have largely
  abandoned UML; Brown's FAQ says if UML works for you, keep it. Fowler (2003) treats loose UML
  sketches as the useful mode. arc42 suggests UML deployment diagrams but accepts anything that
  shows nodes and channels. No source read argues for strict UML for architecture pictures.
- **Dependency arrows or data-flow arrows.** C4 leaves the choice open. Kruchten lists the
  confusion between them as the original problem. The page must choose one per diagram and say
  so; no source prefers one.
- **How many views.** Kruchten: up to five, tailored down. C4: two for most teams, up to seven
  types. arc42: context, building blocks (mandatory), runtime, deployment. The brief's four
  (context, containers, a sequence, data flow) matches none exactly; "data flow" as a separate
  diagram is the least supported (item 22).
- **Is the dynamic diagram recommended?** C4 marks it "No ... used sparingly". arc42 treats a few
  runtime scenarios as a normal part of the document, and Kruchten says scenarios are useful in
  all circumstances. The page can reconcile these as: draw one or two, for the requests that
  matter.
- **Diagrams as code or drawn by hand.** Structurizr argues for text; the same page concedes the
  learning curve and the loss of layout control. C4's tooling page says whiteboards are better
  during design. Ilograph's second post lists "Assuming AI can create quality diagrams from
  source code" as a mistake (heading only read), against Structurizr's suggestion that agents
  generate diagrams from a codebase. Unresolved; both are vendors.
- **Vendor interest.** Ilograph and Structurizr sell diagramming tools. Their rules are concrete
  and checkable, but each post also promotes its product's approach (perspectives; models).
- **Not verified:** whether the UBC copy of Kruchten's paper
  matches the published version (its first page says "Paper published in IEEE Software 12 (6)
  November 1995, pp. 42-50"); anything shown only in a figure on any of these pages.

---

## 5. Further reading picks

1. **Simon Brown, c4model.com: Introduction, Diagrams and Notation pages** (W1). Each is a few
   hundred words. The shortest route to the levels of zoom and the rules for boxes and arrows.
2. **The C4 "Software architecture diagram review checklist"** (W1). One short page. Use it on
   your own diagram before anyone else sees it.
3. **Simon Brown, "The C4 Model for Software Architecture", InfoQ** (W11). The page states a 6
   minute read. The same model as one article.
4. **Billy Pilger, "7 Common Mistakes in Architecture Diagrams"** (W9). The page states a 6
   minute read. Concrete faults with before-and-after pictures (which I did not see).
5. **arc42 docs, sections 3, 5, 6 and 7** (W2). Short reference pages. The same views from a
   documentation template's side, with the option of a table or a numbered list in place of a
   picture.
6. **Philippe Kruchten, "The 4+1 View Model of Architecture"** (W3). About 15 pages. Where "use
   several views" comes from. Point the reader to the journal reference; see the provenance
   note before linking any copy.

---

## Could not source

- **An author-hosted copy of Kruchten's 4+1 paper.** His own page gives the DOI only. A copy on
  a university course page was read in part and is flagged in row W3; it is not an author or
  employer copy under `docs/sources.md`.
- **Edward Tufte.** No free and legitimate text of the books was found; `model memory` only.
  Nothing on the page may rest on Tufte.
- **D2's documentation.** The address served unrelated content. D2 supports no claim.
- **A primary source for the classic data flow diagram notation.** Not researched; see item 22.
- **Any evidence that a diagramming practice improves outcomes** (fewer misunderstandings,
  faster onboarding). All rules above are practitioners' advice.
- **Anything conveyed only by a figure.** I saw no images, so the notes cannot say what C4's
  example diagrams or keys look like, or what Ilograph's before-and-after pictures show.
- **A first-party engineering post from an operating company** (not a tool vendor) that gives
  its own concrete rules for diagrams. Spotify's post (W16) describes the problem and adopts
  C4's rules; it adds none of its own. The Decathlon case study named in the C4 FAQ was not
  opened.
