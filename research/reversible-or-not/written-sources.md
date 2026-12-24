# Research notes: "Which decisions are hard to reverse?" (written sources)

Researcher pass over written sources (shareholder letters, articles, first-party engineering posts,
one free official book chapter). Talks, migration accounts and incidents are in
`talks-and-incidents.md` in the same folder. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with an ordinary request and its text
(converted with `w3m` or `pdftotext`) was read directly. A summarising tool was also run over eight
of the pages first; nothing below rests on its digest, and where the digest was the only thing
obtained the row says so. Where only some sections or keyword-matched passages were read, the level
is `partial read` and the row says which parts. Images and diagrams were not seen.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or logic of my own.

Lines beginning **Check:** are short quotations for the fact checker to match against the source.
They are not for the page. Each is under 25 words.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | 2015 Letter to Shareholders (Amazon) | Jeffrey P. Bezos | Letter covers 2015; publication date not seen in the text read (April 2016 is memory) | https://s2.q4cdn.com/299287126/files/doc_financials/annual/2015-Letter-to-Shareholders.PDF (Amazon's investor-relations file host) | 1 | partial read | The two paragraphs on "one-size-fits-all" decision making, Type 1 and Type 2 decisions (about 12 lines of a 9-page PDF). The rest of the letter and its footnote 1 were not read. |
| W1a | Same letter, SEC copy (Exhibit 99.1) | Bezos | 2016 filing | https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm | 1 | could not access | A summarising tool returned a digest whose quoted lines match W1. My direct request was then refused (HTTP 403). Not retried, not worked around. Nothing rests on this row. |
| W2 | 2016 Letter to Shareholders (Amazon) | Jeffrey P. Bezos | Page states "Published: April 17, 2017" | https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders | 1 | partial read | The whole "High-Velocity Decision Making" section (four numbered points). Not read: the rest of the letter. |
| W2a | Same letter, SEC copy | Bezos | 2017 filing | https://www.sec.gov/Archives/edgar/data/1018724/000119312517120198/d373368dex991.htm | 1 | could not access | As W1a: tool digest only, then direct request refused (403). Nothing rests on it. |
| W3 | Who Needs an Architect? | Martin Fowler | IEEE Software, July/August 2003 | https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf | 2 | full text read | All three pages, including both Ralph Johnson quotations. |
| W4 | Is Design Dead? | Martin Fowler | Written for XP 2000; revision note says May 2004 added "Reversibility" | https://martinfowler.com/articles/designDead.html | 2 | partial read | Read in full: the "Reversibility" section. Keyword-matched: the change-curve passages, the advice on when to start with a database, the internationalisation passage. Roughly 8,500 words in total; most was not read. |
| W5 | Yagni (bliki) | Martin Fowler | 26 May 2015 | https://martinfowler.com/bliki/Yagni.html | 2 | partial read | Keyword-matched passages: cost of build, cost of delay, cost of carry, and the paragraph on what yagni does not apply to. Footnotes not read. |
| W6 | Documenting Architecture Decisions | Michael Nygard | 15 Nov 2011 | https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions | 2 | full text read | Whole post including the experience report. |
| W7 | Choose Boring Technology (essay) | Dan McKinley | 30 Mar 2015 | https://mcfunley.com/choose-boring-technology | 2 | full text read | Whole essay and its four footnotes. Images not seen. |
| W8 | Hyrum's Law | Hyrum Wright | undated page | https://www.hyrumslaw.com/ | 2 | full text read | Whole page. |
| W9 | Software Engineering at Google, ch. 1 "What Is Software Engineering?" | Chapter author not re-checked (Titus Winters is memory); eds. Winters, Manshreck, Wright | 2020 (memory) | https://abseil.io/resources/swe-book/html/ch01.html | 1 | partial read | The "Hyrum's Law" section, the hash-ordering example, the 2006 compiler-upgrade passage, and the chapter's summary bullet on Hyrum's Law. Not read: the rest of the chapter. |
| W10 | APIs as infrastructure: future-proofing Stripe with versioning | Brandur Leach | 5 Aug 2017 | https://stripe.com/blog/api-versioning | 1 | full text read | Whole post. Two images not seen. |
| W11 | Online migrations at scale | Jacqueline Xu | 2 Feb 2017 | https://stripe.com/blog/online-migrations | 1 | partial read | From the opening through the start of "Part 2: Changing all read paths", and keyword-matched lines of Part 4 and the conclusion. Not read: Part 3 and most of Part 2. |
| W12 | The Last Responsible Moment | Jeff Atwood | 17 Oct 2006 | https://blog.codinghorror.com/the-last-responsible-moment/ | 2 | full text read | Whole post. It quotes the Poppendiecks' definition; see B1. |
| W13 | Agile Architecture Myths #2: Architecture Decisions Should Be Made At the Last Responsible Moment | Rebecca Wirfs-Brock | 18 Jan 2011 | https://wirfs-brock.com/rebecca/blog/2011/01/18/agile-architecture-myths-2-architecture-decisions-should-be-made-at-the-last-responsible-moment/ | 2 | full text read | Whole post. (An older address for the same post returned 404; this is the author's current one.) |
| W14 | Parallel Change (bliki) | Danilo Sato | 13 May 2014 | https://martinfowler.com/bliki/ParallelChange.html | 2 | partial read | The definition and the start of the worked example (expand phase). Not read: migrate and contract phases in detail, closing notes. |
| W15 | Branch By Abstraction (bliki) | Martin Fowler | 7 Jan 2014 | https://martinfowler.com/bliki/BranchByAbstraction.html | 2 | partial read | The whole five-step description and the "common theme" paragraph. Not read: anything after it. Diagrams not seen. |
| W16 | Strangler Fig (bliki) | Martin Fowler | 22 Aug 2024 (rewrite of a 2004 post) | https://martinfowler.com/bliki/StranglerFigApplication.html | 2 | partial read | The opening four paragraphs and the list of four activities. Not read: the rest. |
| W17 | Feature Toggles (aka Feature Flags) | Pete Hodgson (name seen in page; date not captured) | undated here | https://martinfowler.com/articles/feature-toggles.html | 2 | partial read | Keyword-matched: "Long-lived toggles vs transient toggles" and "Managing the carrying cost of Feature Toggles". About 7,900 words in total; most not read. |
| B1 | Lean Software Development: An Agile Toolkit | Mary and Tom Poppendieck | 2003 (memory) | https://www.poppendieck.com/ (connection failed) | 2 | model memory | Paid book, not opened. The one sentence used is known only as quoted identically in W12 and W13, so it is a `secondary summary` of that sentence and nothing more. |
| B2 | Building Evolutionary Architectures | Ford, Parsons, Kua | 2017 (memory) | not fetched | 2 | model memory | Not opened. Supports no claim. Its definition is known only as quoted in talk T1. |
| B3 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 | https://dataintensive.net/ | 2 | model memory | Not opened. Supports no claim. |

Failed or discarded fetches: `https://www.aboutamazon.com/news/company-news/2015-letter-to-shareholders`
(404; guessed address); `https://www.poppendieck.com/` (connection failed, no response);
`https://developer.x.com/en/docs/x-ids` (returned script, no readable text; discarded);
`https://martinfowler.com/ieeeSoftware/continuousDesign.pdf` and
`https://martinfowler.com/articles/evodb.html` (downloaded, not read, not used).

---

## 2. Findings

### 2.1 What it is and why (for "In plain words")

- Bezos sorts decisions into two kinds. Type 1: consequential and irreversible or nearly so, to be
  made slowly and with consultation. Type 2: changeable, to be made quickly by individuals or small
  groups. He says most decisions are Type 2. (W1) `[verified: read in source]`
  **Check:** "Some decisions are consequential and irreversible or nearly irreversible – one-way doors"
  **Check:** "Type 2 decisions can and should be made quickly by high judgment individuals or small groups."
- The failure he names is using the heavy process for everything: the result is slowness, risk
  aversion and too little experiment. (W1) `[verified: read in source]`
  **Check:** "a tendency to use the heavy-weight Type 1 decision-making process on most decisions"
- Fowler, reporting Ralph Johnson: architecture is "the decisions that you wish you could get right
  early", and people want them right early because they see them as hard to change. Fowler's own
  summary is that architecture could be defined as the things people perceive as hard to change.
  (W3) `[verified: read in source]`
  **Check:** "things that people perceive as hard to change."
- Whether something is architectural depends on the project, not the technology. Fowler's example: a
  database product is central in an enterprise application and incidental in a medical imaging one.
  (W3) `[verified: read in source]`
- Hard-to-change is not fixed. On one of Fowler's projects a way of changing the schema and migrating
  the data easily meant the schema "was no longer architectural". (W3) `[verified: read in source]`
- Johnson, quoted by Fowler: any single aspect of software can be made easy to change, but not all of
  them, because each one made flexible adds complexity. (W3) `[verified: read in source]`
  **Check:** "making everything easy to change makes the entire system very complex."
- Zaninotto's argument, as Fowler reports it in two places: irreversibility is a main source of
  complexity, so reduce it. (W3, W4) `[verified: read in source]` The original talk was not read.
  **Check:** "one of the main source of complexity is the irreversibility of decisions."

### 2.2 Which decisions are the costly ones (for "When to choose what")

- A public interface: once one user depends on an API, the provider loses the freedom to iterate.
  (W10) `[verified: read in source]`
  **Check:** "API developers lose that flexibility as soon as even one user starts consuming their interface."
- It is not only the documented contract. With enough users, every observable behaviour is depended
  on by someone, so the real interface is wider than the written one. (W8, W9)
  `[verified: read in source]`
  **Check:** "all observable behaviors of your system will be depended on by somebody."
  **Check:** "the interface reaches much deeper than you think."
- Unstated properties count too: W8 gives performance as an example of something never promised that
  consumers come to rely on. W9 gives hash iteration order. `[verified: read in source]`
- The data model: Stripe describes a model that was fine with one subscription per customer and
  became a problem as features were added; changing it meant a staged migration of "hundreds of
  millions" of objects with the service running. (W11) `[verified: read in source]`
- The primary datastore and other new technology: McKinley's argument is that the long-term cost of
  operating a choice outweighs the convenience of building with it, and that new technology carries
  more unknown failure modes. (W7) `[verified: read in source]`
  **Check:** "the long-term costs of keeping a system working reliably vastly exceed any inconveniences you encounter while building it."
- Some features are hard to add late. Fowler's example is internationalisation, and he calls it
  "controversial to add later" without settling it. (W4) `[verified: read in source]`
- None of the sources read lists consistency guarantees, tenancy or region model as hard to reverse.
  Those items in the brief are not supported by this file. `[verified: absence noted]` See 4.
- Service boundaries and identifiers that leak: supported by talk T1 and accounts M1 and M2 in
  `talks-and-incidents.md`, not by anything in this file.

### 2.3 How much analysis each kind deserves

- Light process for reversible decisions; "so what if you're wrong?" (W2)
  `[verified: read in source]`
- Decide with about 70% of the information you would like; waiting for 90% is usually slow. The
  condition attached: you must be good at noticing and correcting a bad decision. (W2)
  `[verified: read in source]`
  **Check:** "most decisions should probably be made with somewhere around 70% of the information you wish you had."
  **Check:** "being wrong may be less costly than you think, whereas being slow is going to be expensive for sure."
  Note for the writer: Bezos writes about business decisions in general, not software design. He
  gives 70% as an opinion, with no measurement behind it.
- Stripe spends analysis before an API ships because the contract cannot be taken back: proposed
  changes go through a written review sent to a mailing list. (W10) `[verified: read in source]`
  **Check:** "trying to get the design of our APIs right the first time."
- McKinley's budget: a company gets "about three innovation tokens" to spend on unproven technology.
  He calls the model approximate. A new technology gets a written case and a meeting, and a
  replacement comes with a commitment to migrate off the old thing. (W7)
  `[verified: read in source]`
- Record the costly ones. Nygard: keep a short record per significant decision with title, context,
  decision, status and consequences, so a later reader can tell whether the reasons still hold. (W6)
  `[verified: read in source]`
  **Check:** "If a decision is reversed, we will keep the old one around, but mark it as superseded."
- Nygard's reason: without the rationale a newcomer can only accept a decision blindly or change it
  blindly, and both go wrong. (W6) `[verified: read in source]`
- Nygard's scope for "architecturally significant": decisions affecting structure, non-functional
  characteristics, dependencies, interfaces or construction techniques. (W6)
  `[verified: read in source]`

### 2.4 Making a costly decision cheaper to reverse (defences)

- Put an abstraction in front of the thing you may replace, move callers to it, build the
  replacement behind it, switch over gradually, delete the old one. (W15)
  `[verified: read in source]`
  **Check:** "Use an abstraction layer to allow multiple implementations to co-exist in the software system."
- Change an interface in three phases: expand to support old and new, migrate callers, contract by
  removing the old. (W14) `[verified: read in source]`
  **Check:** "three distinct phases: expand, migrate, and contract."
- Change a data model with dual writes. Stripe's four steps: write to both stores, move reads, move
  writes, remove the old data. They ramp the share of dual-written objects gradually and compare old
  and new read paths in production before trusting the new one. (W11) `[verified: read in source]`
- Replace a system gradually, not in one cut. Fowler says full replacements usually fail because
  they take long and existing behaviour is hard to specify. (W16) `[verified: read in source]`
  **Check:** "we've seen this simple-sounding plan go down in flames most of the time."
- Version a public contract so that a breaking change does not reach existing users: Stripe pins each
  account to the version current at its first request, and keeps each old version alive as a small
  transformation applied to the current response. (W10) `[verified: read in source]`
- Feature flags let two implementations run side by side (W15 footnote 2), but flags are themselves
  inventory with a carrying cost and need removing. (W17) `[verified: read in source]`
  **Check:** "inventory which comes with a carrying cost"
- Find out early how hard a reversal would be: Fowler suggests a throw-away prototype of a future
  change on a branch, to learn its difficulty before it is needed. (W4)
  `[verified: read in source]`
- Keeping data exportable, as a reversal technique: no source read here states it. `[unverified:
  memory]` Do not put it on the page as sourced.

### 2.5 What it costs

- Flexibility is not free: each thing made easy to change adds complexity. (W3, Johnson)
  `[verified: read in source]`
- Yagni: building for a need you only predict costs the build, the delay to other work, and the
  carrying cost of extra complexity on everything built afterwards. (W5)
  `[verified: read in source]`
- The exception Fowler states: yagni does not apply to effort that makes the software easier to
  modify. (W5) `[verified: read in source]`
  **Check:** "Yagni is only a viable strategy if the code is easy to change"
- Compatibility has a running cost. (W10) `[verified: read in source]`
  **Check:** "Providing extensive backwards compatibility isn't free; every new version is more code to understand and maintain."
- The other branch costs too: with coarse version numbers, some users never upgrade, and the provider
  must either cut them off or maintain old versions "forever at considerable cost". (W10)
  `[verified: read in source]`

### 2.6 Deciding late, and when delay is the costly choice

- The definition, as quoted from the Poppendiecks in W12 and W13: the last responsible moment is
  "the moment at which failing to make a decision eliminates an important alternative." Past it, the
  decision gets made by default. (B1 via W12, W13) `[verified: read in the two secondary sources;
  the book itself not opened]`
- The case for late: you have the most information then, and early decisions often produce work that
  is thrown away. (W12; W4 says the same of putting a decision off) `[verified: read in source]`
- The case against treating late as the default (Wirfs-Brock): decisions take time to spread through
  a team; code written for one story quietly sets the pattern for the next, so a decision gets made
  without anyone making it; and a late-deciding habit leaves others waiting. She proposes the "most
  responsible moment". (W13) `[verified: read in source]`
  **Check:** "lull me (erroneously) into thinking that I'll always have time to change my mind"
  **Check:** "Delaying decisions may put others in a bind."
- Fowler does not defer everything either: where large data and many users are evident, use a
  database from the first day. (W4) `[verified: read in source]`
  **Check:** "go ahead and use a database from day 1."
- Bezos's version of delay as cost: slowness is certain to be expensive; a wrong reversible decision
  may not be. (W2) `[verified: read in source]`

### 2.7 Failure modes named in these sources

- Heavy process on cheap decisions. (W1) `[verified: read in source]`
- A decision nobody recorded, later accepted or reversed blindly. (W6) `[verified: read in source]`
- A private detail that became a public promise. (W8, W9) `[verified: read in source]`
- A technology added for its own sake that took years to remove. (W7 footnote 1)
  `[verified: read in source]`
  **Check:** "creating a pointless middle layer that required years of effort to amputate."
- The first change of a kind costs most. Google's 2006 compiler upgrade, the first in about five
  years, was painful; later upgrades were cheaper because code had stopped relying on
  implementation details. (W9) `[verified: read in source]`
  **Check:** "expect the first upgrade for a codebase to be significantly more expensive than later"

---

## 3. Numbers

Only numbers a source states, with conditions.

| Number | Source and date | Conditions |
|---|---|---|
| About 70% of the information wished for; 90% is too slow | W2, published 17 Apr 2017 | An opinion about business decisions at one company. Not measured. |
| "about three" innovation tokens | W7, 30 Mar 2015 | The author calls it an approximate model he made up. |
| "years of effort" to remove an unneeded Python middle layer at Etsy | W7 footnote 1, 2015 | No exact figure given. Author's recollection as an early employee. |
| 90th percentile search latency "about two minutes" at Etsy in the same period | W7 footnote 1 | Author's recollection; no date. |
| Etsy activity feeds "scaled up 20x" with no targeted changes | W7 footnote 4 | Author's recollection; "several years"; no baseline given. |
| Compatibility kept with every API version since 2011 | W10, 5 Aug 2017 | Stripe, as of that date. |
| "almost a hundred backwards-incompatible upgrades over the past six years" | W10, 5 Aug 2017 | Stripe API, 2011 to 2017. |
| "hundreds of millions" of Subscriptions objects migrated | W11, 2 Feb 2017 | Stripe; one migration; duration of the project not stated. |
| At one second per object, 100 million objects take "over three years" sequentially | W11 | The post's own illustration, not a measurement. |
| Odds a presumptive feature is unnecessary "at least ⅔" | W5, 2015 | Cited to a footnote I did not read. Do not use without reading footnote 3. |
| ADR "one or two pages long" | W6, 2011 | A convention, not a measurement. |
| "six to ten developers" rotated through projects using ADRs since "early August" | W6, Nov 2011 | Roughly three months of use at one consultancy. |

Derived arithmetic:

- 100,000,000 seconds ÷ 86,400 ÷ 365 ≈ 3.17 years, which agrees with W11's "over three years".
  `[derived]`
- "almost a hundred" over six years is roughly 16 breaking changes a year, or about one every three
  weeks. `[derived]` from W10; the post does not state a rate.

---

## 4. Disagreements and open questions

- **Decide late or decide at the right time.** W12 (and the Poppendiecks as quoted) favour deferring
  to the last responsible moment; W13 says that mindset invites drifting past it and prefers the
  "most responsible moment". Both agree deciding too late is dangerous. Neither gives a test for
  finding the moment.
- **Is reversibility a property of the decision or of the team?** W1 treats decisions as being of
  one type or the other. W3 says the same decision (a schema) moved from hard to easy on one project
  through tooling. W2's 70% rule is conditional on being good at correcting course. The page should
  not present the two-door split as a fixed property.
- **Build flexibility in advance, or not.** W5 says do not build for presumed needs; W3 (Johnson)
  says flexibility everywhere makes the system very complex; W15 and W14 put an abstraction in at the
  moment of change, not before. No source read here recommends a speculative interface in front of
  every costly choice. The brief's "an interface in front of it" is supported as a migration
  technique (W15), and by talk T1 for data sources, not as a blanket rule.
- **Not verified, from the brief's list:** that the promised consistency level, the tenancy model or
  the region model are hard to reverse. I found no primary source that says so with evidence. These
  would rest on reasoning, not on a citation.
- **Not verified:** "keep data exportable" as a way to make a datastore choice reversible.
- **Not verified:** the publication date of W1 (the text read does not carry it), the chapter author
  and year of W9, the author date of W17.
- **Zaninotto's XP 2002 talk** is known only through Fowler's two reports of it (W3, W4).
- The Bezos letters use "one-way door" for business moves. Applying the term to software design is
  done by others (talk T1 does it explicitly).

---

## 5. Further reading picks

1. Fowler, "Who Needs an Architect?" (W3). Three pages, about ten minutes. The origin of
   "architecture is what is hard to change", and the idea that the job is to make less of it.
2. Nygard, "Documenting Architecture Decisions" (W6). About 1,000 words, five minutes. The decision
   record format, written as an example of itself.
3. McKinley, "Choose Boring Technology" (W7). About 1,800 words, ten minutes. Why a datastore or
   language choice costs more to carry than to adopt.
4. Leach, "APIs as infrastructure" (W10). About 2,300 words, twelve minutes. What it takes to keep a
   public contract unchanged for six years, with the mechanism.
5. Xu, "Online migrations at scale" (W11). About 2,500 words, twelve minutes. The four-step dual
   write pattern on a real data-model change.
6. Wirfs-Brock, "Agile Architecture Myths #2" (W13). About 700 words, four minutes. The short case
   against deferring by default.

Word counts are approximate, from the downloaded text.

---

## 6. Could not source

- The SEC copies of both shareholder letters as raw text (request refused, 403). The 2015 letter was
  read on Amazon's investor-relations file host and the 2016 letter on Amazon's own site instead.
- The Poppendiecks' book or any page of their own site (book is paid; site did not respond). The
  "last responsible moment" definition rests on two secondary quotations of it.
- A Fowler article devoted to the last responsible moment. None was found; W4's "put off the
  decision until later" is the nearest.
- Zaninotto's original XP 2002 talk.
- Any primary source stating that consistency guarantees, tenancy or region model are costly to
  reverse.
- Any source for "keep data exportable".
- X (Twitter) documentation on 64-bit identifiers and the string form of IDs: the page returned no
  readable text.
- The total elapsed time of Stripe's Subscriptions migration: the post does not state it.
