# Comprehension review, round 2: requirements-first

**Verdict: PASS.** 0 blocking, 8 slowing, 13 minor (3 of the minor are in "Going deeper" or "Sources").

Read from `content/decisions/requirements-first.md` and phone screenshots 01 to 14 (light). Nothing else was read.

## Short answer restated

Before designing, write one page with eight facts about the system: who uses it, what they mostly do, how much, how fast, how fresh, how much failure is tolerable, how long data is kept, and what limits you. Most are numbers and each is written with its conditions. If a number cannot be found, assume one, label it as an assumption and carry on, spending more time only where a wrong guess would be expensive to reverse.

I believe this matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "Write each number with its conditions" | "Conditions" is abstract here. One example is given ("how often it must be met"); it only became clear at the three-part picture. | minor |
| 2 | In plain words | "at a peak of 500 requests a second" (picture) | "Peak" is not explained. I guessed "the busiest moment". | minor |
| 3 | In plain words | "making the last few fast costs far more" | No reason given for why the last few requests are dearer. I accepted it on trust. | minor |
| 4 | When to choose what | the heading itself | Nothing under it is a choice between options; it is a method. The heading made me expect a comparison. | minor |
| 5 | First: how much to pin down | "a complete specification"; "every round of design" | "Specification" is never defined (used again under Mars Climate Orbiter). "Round of design" is not explained; I guessed "each attempt". | minor |
| 6 | The eight facts (table) | "One item at a time, or many together?" / "What kind of database fits" | I did not know databases come in kinds, nor what "many together" looks like. The Dynamo bullet further down helps with "one item at a time" but never shows the other case. | slowing |
| 7 | The eight facts (table) | "Whether work can wait and be done in bulk" | "Work done in bulk" meant nothing to me in the table. The Freshness bullet later half-explains it. I had to scroll back. | slowing |
| 8 | The eight facts (table) | "How much spare equipment and automation you pay for" | Why failure needs spare equipment is not said. Guessable. | minor |
| 9 | How to get each fact cheaply, 1 Measure | "It found that reads and writes were about equal in number." | "Reads and writes" are used as nouns without being tied to the table's "reading data or changing it". More important: the page does not say what that finding decided, so the example ends without a point. | slowing |
| 10 | How to get each fact cheaply, 3 Assume | "takes 500,000 searches a second as a stated assumption" | The same example was introduced as a screen showing advertisers their click counts. Where searches come in is not explained; I wondered if it was a different example. | slowing |
| 11 | How to get each fact cheaply, 2 Ask | "Google's reliability book"; "product team" | The book appears with no introduction (unlike the worked example, which is introduced). "Product team" is close enough to "the people who decide what the product does" to guess. | minor |
| 12 | When to do more first | "plan for that and build a prototype, because planning for it costs much less" | Less than what? I guessed "less than being surprised into a rebuild". Also "prototype" is not tied to the short answer's "throwaway version", and the short answer says "all new" where this says "something ... is new to you". | slowing |
| 13 | What it costs | "no real trade-off" | "Trade-off" is not defined. Guessable. | minor |
| 14 | Rough numbers | "failing independently" | I guessed "one failing does not make another fail". Not stated. | minor |
| 15 | Rough numbers | "Raising its target from 99.9% to 99.99% saves 0.09% of requests ... A service earns $1 million" | Availability was defined two paragraphs earlier as a share of *time*; here it is a share of *requests*, with no bridge. The $1 million has no period until the last sentence ("over the same period"). I re-read it twice. | slowing |
| 16 | How it fails, Discord | "The database kept a marker for every deleted message" | Why a database would do that is not said. I took it as a fact about that database. | minor |
| 17 | How it fails, Ariane 5 | "a number grew too large for the space the software gave it" | I followed the number overflowing, but not how that lost the rocket. The chain stops one step short. | minor |
| 18 | How it fails, Mars Climate Orbiter | "One program supplied figures in English units, too small by a factor of 4.45." | Figures of what, to whom, and how did that lose the spacecraft? "English units" is not explained (I guessed pounds, feet). The lesson came through; the story did not. | slowing |
| 19 | How it fails, Healthcare.gov | "This account is a government auditor's, the United States Government Accountability Office, and not the project's own." ... "Work was ordered" ... "the order asked for" | The opening sentence comes before I know what the account is about, and I read it three times. "Ordered" and "the order" mean a contract, which I worked out only at "Money committed". | slowing |
| 20 | Going deeper | "scenarios", "architecture", "clusters", "the customers with the longest histories" | Lost at "scenario" (used before the paragraph that explains it), and at "longest histories": histories of what, and why would an average hide them? "Clusters" is undefined. | minor (Going deeper) |
| 21 | Going deeper (screenshot 08) | "for when you want more" then "For readers with more experience." | Two lines saying nearly the same thing in a row. | minor |
| 22 | Sources, own reasoning | "'Fetching data' and 'changing it' for reads and writes" | The page says "reading data", not "fetching data". The list also uses "eventual consistency", "batch design", "by key" and "Bigtable", none of which I know. | minor (Sources) |

## Terms used before explained, or never explained

- **conditions** (short answer): explained by example only, later.
- **peak**: never explained.
- **specification**: never explained; used twice.
- **reads and writes** (as nouns): never tied to "reading data or changing it".
- **in bulk** / **bulk-processing**: never defined; half-shown by the Freshness example.
- **prototype**: not tied to "throwaway version".
- **trade-off**: never explained.
- **failing independently**: never explained.
- **English units**: never explained.
- **flight sequence**: never explained (harmless).
- In "Going deeper": **scenario** (used before explained), **architecture**, **clusters**, **modifiable** (given as an example of vagueness, so acceptable).
- In "Sources": **eventual consistency**, **batch**, **key**, **Bigtable**.

Explained well where first used: requirement, quality requirement / non-functional requirement, load, ms, non-goals, availability, Dynamo, Discord, NASA, Healthcare.gov.

## Check yourself: my answers before opening

1. *What goes on the page, and what when a number is unknown?* Eight facts: who uses it, what they do most, how much, how fast, how fresh, how much failure, how long data is kept, what limits you. Numbers written with their conditions. Unknown number: assume one, mark it as an assumption, move on. **Matched.**
2. *"Fast and always up" reporting screen: what do you ask?* Fast means an answer within how long, for what share of requests, at what load? Always up means how much time out of service a year is acceptable, and what would be worse than being down? If nobody knows, assume numbers and show them to the person who decides. **Matched in substance, one miss:** I did not ask how old the figures may be. The question's wording ("fast and always up") points at speed and failure only, so freshness did not occur to me. I did ask "what would be worse", which the answer omits.
3. *Reused part fails in a new product: where first?* At the requirements and assumptions the part was originally built to, compared against the new setting. **Matched.**

## Pictures

- **Wish to requirement** (screenshot 02). Shows a vague wish, "It should be fast", turned into a three-line requirement with each line labelled measure / how often / the load. Fully readable at phone width; the right-hand labels are grey but legible. Clear and it did real work: this is where "conditions" finally made sense. Only gap: "peak".
- **How to get a fact** (screenshot 04). A three-step flowchart: measure if a similar system runs, else ask whoever decides, else assume a number, then write it with its conditions and check the design. Fully readable at phone width; yes/no labels and arrows are clear. No problem.
- Neither picture is blank or cut off. Both tables in the judged sections (eight facts, downtime) fit the phone width without sideways scrolling. The Sources table is three narrow columns and very long (about three screens), but readable.

## Where I would have stopped

At the end of "When to choose what", after "When to do more first" (top of screenshot 05). By then I had the eight facts, the three-part form of a requirement, measure / ask / assume, and the instruction to check the design against the list. That is complete and, as far as I can tell from the page, consistent with everything that follows. A more impatient reader stopping after the short answer box would also have a usable, true summary, though "conditions" would still be vague.

## Layers

I could follow everything from the top through "How it fails". No point stopped me or left me with a wrong idea. The weakest stretches were two table cells (shape of use, freshness), the Discord measurement that states a finding with no consequence, the $900 sum, and the thinly told Mars and Healthcare.gov stories.

"Going deeper" lost me at "scenarios" in the first paragraph and again at "hides the customers with the longest histories". "A target is a ceiling too" and "Is cost a requirement?" were followable apart from "clusters".

## The three changes that would help most

1. **Make the two opaque table cells readable on their own.** "One item at a time, or many together? / What kind of database fits" and "Whether work can wait and be done in bulk" assume I know databases come in kinds and what bulk work is. Both currently depend on examples a screen further down.
2. **Finish the two examples under "How to get each fact cheaply".** Say what Discord's "reads and writes were about equal" decided, in the page's own words for reads and writes; and explain why Google's advert-clicks screen is sized in "searches a second".
3. **Close the gaps in the numbers and the stories.** In the $900 sum, bridge share of time to share of requests and state the period up front. In Mars Climate Orbiter say what the figures were and how the error lost the craft; in Healthcare.gov, start with what happened and say that "ordered" means a contract.
