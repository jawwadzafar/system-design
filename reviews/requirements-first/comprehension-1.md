# Comprehension review: requirements-first, round 1

**Verdict: PASS.** 0 blocking, 11 slowing, 10 minor (top through "How it fails"). "Going deeper" lost me in four places, reported separately.

Read: the page file and phone screenshots 01 to 14 (light). Nothing else.

## Short answer restated (without looking)

Before designing, write about eight facts on one page: who uses it, what they mostly do, how much, how fast, how fresh, how much failure is allowed, how long data is kept, and what limits you. Give each a number with its conditions; if you cannot find the number, assume one, label it as an assumption and carry on, spending more time only where a wrong guess is expensive to undo.

I believe this matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "Write each as a number with its conditions" | "Conditions" means nothing yet. It becomes clear only at the first picture (how often, under what load). I guessed and read on. | minor |
| 2 | The short answer / eight facts table / self-check 1 | "Write each as a number" against the rows **Users**, **Shape of use**, **Limits** | "Who uses it, for what, and what do they care about?" is not a number. Neither is "mostly reads or writes?" or "what skills are you bound by?". The page says three times that every fact is a number, then gives facts that are not. I stopped and wondered whether I had misread the rule. | slowing |
| 3 | In plain words | "the load it must be met under" | "Load" is never defined. I worked it out from the picture ("at 500 requests a second"). "Before you read" also says "estimating load" as if I knew. | slowing |
| 4 | In plain words, picture | "for 99.9% of requests" | Why not all requests? Why would you allow some to be slow? No sentence says. The reason appears only in "Going deeper", which I am told is not for me. | slowing |
| 5 | In plain words | "Microsoft's architecture guidance" | "Architecture" is not explained. I took it to mean "design". | minor |
| 6 | First: how much to pin down | "Google's worked example of this method" | Which example? Of what system? It is referred to four times (here, Freshness, Assume, Going deeper) and I am never told what was being designed. "500,000 searches a second" and "the data shown must be under 5 minutes old" float with no system attached. | slowing |
| 7 | First: how much to pin down | "a complete specification" | Not defined; guessed "a full written description". The word returns in the Mars case. | minor |
| 8 | The eight facts | "Mostly reads or writes?" | Not defined. Guessed: fetching data versus saving data. | minor |
| 9 | The eight facts | "What kind of data store fits"; later "a much simpler kind of data store than a general database" | Is a data store a database or something else? I know only "a database stores data". The Dynamo example contrasts the two, so they are different, but I cannot say how. | slowing |
| 10 | The eight facts | "Which targets below matter" | "Targets" has not been introduced. Guessed it means the rows underneath. | minor |
| 11 | The eight facts, Freshness | "Whether work can be done later, in batches"; then "a design that processes the data in large batches" | "Batches" is not explained, and I could not see at first why "how old may an answer be" connects to doing work later. The Google bullet helped a little but uses the same unexplained word. | slowing |
| 12 | The eight facts, Failure | "Which failures are worse than that?" | Worse than what, and what kind of failure is meant? No example (losing data? a wrong answer?). I could not answer this question for a system of my own. | slowing |
| 13 | Three examples | "Amazon's Dynamo paper" | I do not know what Dynamo is. It is named four times and never described in a phrase. | minor |
| 14 | How to get each fact (picture and step 2) | "Does someone own this decision for the product?"; "a product decision before it is an engineering one"; "where nobody owns the product" | "Own a decision" and "product decision" are workplace phrases I had to decode. Who is this someone: a boss, a customer? | slowing |
| 15 | What it costs | "a higher availability target" | "Availability" is used here and only defined in the next section, "Rough numbers". | minor |
| 16 | What it costs | "wider testing, automated recovery, and the same care for every release and data move" | "Release" and "data move" are not explained. "Automated recovery" I only understood after the 53-minute paragraph further down. | slowing |
| 17 | What it costs | "Lampson warns against promising what only a few users need, unless the others pay no penalty for it." | Too abstract. What promise, what penalty? There is no example and I could not make one up. I moved on without it. | slowing |
| 18 | Rough numbers | "saves 0.09% of requests" | The section defined availability as a share of *time*; here it becomes a share of *requests* with no bridge. I re-read to check the 0.09. | minor |
| 19 | How it fails, Discord | "That deleting in bulk was missing from the list is our reading of the list as printed." | Awkward sentence; I read it three times. I think it means "the article does not say so; we concluded it". Also, I am never told what Discord is (I inferred a chat service), and "public community" and "channel" are its own words. | slowing |
| 20 | How it fails, Ariane 5 | "left out of the requirements for that unit" | Which unit? The word appears for the first time here. Guessed: the part running that software. | minor |
| 21 | How it fails, Healthcare.gov | "The order asked for a system able to support the states' needs at any point."; "It does not explain the site's technical problems at launch, and neither do we." | I do not know what Healthcare.gov is or what "the states' needs" are. After the last sentence I was unsure what actually went wrong: the page says there were technical problems, then declines to link them to the story. The lesson (a wish is not a number) I got from the heading and the defence, not from the case. | slowing |

## Terms used before they were explained, or never explained

- load (never defined; inferable from the picture)
- conditions (short answer; clear only later)
- architecture (never)
- specification (never)
- reads / writes (never)
- data store, general database (never)
- targets (used in the table before any explanation)
- batches (never)
- own a decision / product decision (never)
- availability (used in "What it costs", defined one section later)
- release, data move, automated recovery (never)
- trade-off (never; I could guess)
- Dynamo, Discord, Healthcare.gov, Amazon Web Services (named, not described)
- channel, public community (never)
- unit (Ariane case, never)
- Going deeper only: scenario, workshop, clusters, bulk-processing, elasticity, scalability, cost-benefit analysis

## Self-check answers (written before opening the answers)

1. *Mine:* Eight facts: who uses it, what they do most, how much, how fast, how fresh, how much failure is acceptable, how long data is kept, what limits you; each a number with its conditions. If a number is unknown, assume one, mark it as an assumption, move on. **Matches.**
2. *Mine:* How fast, for what share of requests, at how many requests a second? How old may the figures on the screen be? How much time out of service per year is acceptable? Who uses it and who decides these? If nobody knows, assume numbers and say so. **Matches.** The page's answer adds "what it would cost the business", which I missed, and "show them to whoever owns the product", which I had only in part.
3. *Mine:* At the requirements and assumptions written for the old setting; compare them with the new one, as in the Ariane 5 case. **Matches.** The page adds "then test under the new conditions", which I did not say.

## Pictures

- **Wish to requirement** (screenshot 02). Shows a vague wish at the top turned into a three-line requirement, each line labelled on the right with its role. Fully readable at phone width; the labels are large enough. This picture did more to teach "number with its conditions" than the text did. "ms" is explained in the caption below, which is slightly late but fine.
- **How to get a fact** (screenshot 04). A three-step yes/no flow: measure, else ask, else assume; then write it down and check the design. Readable at phone width, no clipped text. The small "yes" labels sit close to the arrow but can be read. Clear.
- Tables: the eight-facts table and the downtime table both fit the phone width without sideways scrolling. The sources table is very long on a phone (about three screens) but readable.
- Nothing blank or broken in any of the 14 screenshots. Self-check answers are closed as stated.
- Rough edge: under "Going deeper" the screen shows "for when you want more" and then immediately "For readers with more experience." Two lines saying nearly the same thing.

## Where I would have stopped

After the flow picture and its three numbered steps (end of "How to get each fact cheaply"), about a third of the way down. By then I had the list, the rule for unknown numbers, and the instruction to check the design. As far as I can tell that is complete and consistent with the rest of the page. A reader who stops there misses the cost warnings and the downtime arithmetic, but nothing later contradicts what they have.

A second natural stop is the end of "Rough numbers". The downtime table is the most memorable thing on the page.

## Layers

I could follow everything from the top through "How it fails". No point stopped me, though I guessed at meanings often (see the eleven slowing items). The page leans on named sources (Dynamo, Google's worked example, Lampson, Google's reliability book) as if I had met them; I had not, and each first mention cost a moment.

"Going deeper" lost me here:

- "the workshop refines only the top four or five scenarios its participants rank": I do not know what the workshop is or what a scenario is at this point.
- "an average hides the customers with the longest histories": I do not see why histories make requests slow.
- "separate fast and bulk-processing clusters of one storage system": clusters not explained.
- "chose 'elasticity' over 'scalability'": neither word is explained, so the choice means nothing to me.

## The three changes that would help most

1. Resolve "each as a number": either say plainly that some of the eight facts (users, shape of use, limits) are answered in words, or show what the number is for them. The rule and the table currently disagree, and the self-check repeats the rule.
2. Give a short plain phrase at first use for the words the table and cost list depend on: load, reads and writes, data store, batches, availability (before "What it costs"), release, and "owning" a product decision. Add one sentence on why a target says 99.9% of requests and not all of them.
3. Introduce the recurring sources and cases in a few words each: what Google's worked example was designing, what Dynamo, Discord and Healthcare.gov are. Tighten the Healthcare.gov case so the reader can say what went wrong, and give "Promises for the few" and "Which failures are worse than that?" one concrete example each.
