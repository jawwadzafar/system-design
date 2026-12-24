# Comprehension review: read-replicas, round 2

**Verdict: PASS.** 0 blocking, 6 slowing, 9 minor.

Read: the page file and phone screenshots 01 to 14 (light). Nothing else.

## Short answer restated (without looking)

A read replica is a second database server holding a slightly late copy of the
main one, and it only helps when the main database, after its slow queries are
fixed, still gets more look-ups than it can answer. Send it only the look-ups
that can live with a slightly old answer, keep the rest on the main database,
and do not expect it to fix too many changes, a slow query, too much data, or
to act as a backup.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "with its slow queries already fixed" | I do not know how a slow query gets fixed, or how I would know mine are. The page never says; it only points to the cache page. I carried on taking it on trust. | minor |
| 2 | The short answer | "By default, everything else stays on the main database." | "By default" made me wonder whose default, and what the non-default is. | minor |
| 3 | In plain words | "every replica must apply every write, so replicas add room for reads only" | Needed a second read to see why applying writes means no room for writes. The table row "Too many writes" says it more clearly later. | minor |
| 4 | First: name the problem | "Too much data ... Each replica is a full copy" | I was not sure what problem "too much data" is (disk full? slow?). The reason given tells me why a replica does not shrink it, not what it is. | minor |
| 5 | Then: decide which reads may be old | "Shopify ... warns of real trouble when mismatched replica data feeds a write." | "Mismatched" with what? I guessed "different from the primary". The stock example before it carries the point; this sentence adds fog. | minor |
| 6 | Then: decide which reads may be old | "MongoDB requires a transaction that reads to use the primary, and a PostgreSQL replica refuses writes." | Two product facts, and I had to work out myself what they add up to: a transaction that writes cannot run on a replica at all, so its reads go to the primary with it. The reason is never stated in plain words. | slowing |
| 7 | Then: decide which reads may be old | "GitLab ... includes a load balancer, software that shares reads among replicas. It uses up to 30 seconds" | "It uses up to 30 seconds" for what? I had to go back two sentences to connect it to "send that user's reads to the primary for a short, fixed time". The load balancer definition sits between the two and breaks the thread. | slowing |
| 8 | Give each replica one job | "may need to hold back changes while a query runs ... an incoming change can conflict with a query that is still running. During that pause ... If the pause is capped, the query is cancelled at the cap." | Hardest paragraph before "How it fails". I do not see why a change conflicts with a query that only looks. "That pause" is the first time the holding back is called a pause. "Capped" and "the cap" arrive without saying a cap on what. I got the conclusion (reports and users on separate replicas; a busy replica is a poor standby) only because the next paragraph states it outright. | slowing |
| 9 | The decision in one picture | Question 1 "Is your problem too many reads" then question 3 "Could the primary carry every read and write with the replicas gone?" | The short answer says to add replicas when the main database "still cannot answer everything it is asked". If that is why I am here, how can the answer to question 3 ever be yes? The page does not say that "yes" means you are adding replicas early, or that the primary copes on a normal day but not at peak. I stopped and re-read both the short answer and the picture. I ended with the right idea (know whether you depend on them) but the yes branch still feels at odds with the short answer. | slowing |
| 10 | The decision in one picture | "add up your reads and writes as shown under 'Rough numbers'" | A forward reference to a section I have not read. When I got there, "Rough numbers" shows several sums (400, 1,100, 350) and does not say which one answers question 3. I assume 1,100. | slowing |
| 11 | What it costs | "Amazon's managed database service" | "Managed" is not explained. Did not stop me. | minor |
| 12 | Rough numbers | "One snapshot of four groups of servers" | Groups of what, doing what? Skipped it; the figure still reads. | minor |
| 13 | How it fails: The replicas are gone | "One group handled authentication (checking who a caller is), many reads, and had relied on a replica to take load off its primary." | The sentence does not parse first time: "handled authentication, many reads, and had relied". I think it means the authentication work was mostly reads. Also the story before it ("each put a standby in place of the primary", "a defect ... meant every replica had to be rebuilt") is dense; I followed it on the second pass. | slowing |
| 14 | How it fails: One big write | "A change to very many rows" | "Rows" is never explained. I guessed entries in the database. | minor |
| 15 | How it fails: A lagging replica breaks | "The standby was already empty" | Why empty? I inferred it had been cleared for the rebuild. One clause would remove the guess. | minor |

No blocking confusion from the top through "How it fails".

### Going deeper (does not affect the verdict)

Lost in places, as allowed:

- "hold each commit": "commit" is not explained.
- "`remote_apply`", "consistent reads across servers 'in simple cases'": I do not know what the non-simple cases are.
- "at least one network round trip", "unless other standbys are listed", "the baseline": guessed.
- "note the log position of your commit, and make the replica wait until it has replayed that far": log, position and replayed are all new here.
- "neither side could follow the other": I understood that both sides had changes the other lacked, but only roughly.

I followed the headline of each paragraph (waiting costs speed; MySQL's mode does not fix stale reads; measuring lag beats guessing; swapping primaries can leave two versions of the data).

## Terms used before explained, or never explained

- **backup** (short answer): never defined. The contrast with a replica is made clear in the table and the last failure, so it works, but the word itself is assumed.
- **slow query / fixing a query**: never explained.
- **rows**: never explained.
- **managed** (database service): never explained.
- **dashboard**, **degraded** (Cloudflare story): never explained; guessable.
- **cache**: used in "Before you read" with a half-line gloss; fine.
- **rebuild**: used in "The decision in one picture" as "build a new one", explained in "What it costs". Fine.
- **failover**: appears in "Going deeper" with a gloss in the heading. Fine.
- Going deeper only: **commit**, **network round trip**, **baseline**, **log position**, **replayed**, **region**.

Explained at first use, and well: read, write, primary, replica, read replica, replication, replication lag, load, standby, transaction, load balancer, stale, headroom, authentication, API, latency.

## Self-check answers

1. *Mine:* when the main database, with slow queries fixed, still cannot keep up with its reads, and a good share of those reads can be slightly out of date. *Page:* same. **Match.**
2. *Mine:* writes all stay, so 200; half the reads stay, 1,000; primary carries 1,200 instead of 2,200; replicas remove 1,000 reads a second. *Page:* same. **Match.**
3. *Mine:* the clean-up job is one big write; the replicas fall minutes behind, so pages read from them show data from before the users' saves, and the changes reappear when the replicas catch up. Fix by splitting the job into small batches and pausing when lag is high. *Page:* same. **Match.**

One hesitation on question 3: the page said a load balancer may skip a replica more than 60 seconds behind, so I wondered briefly whether "minutes" of stale reads could happen. I decided not every setup has that, and my answer held.

## Pictures

1. **Primary and replicas** (screenshot 02). Shows the application sending writes to the primary and reads to a stack of replicas, with a blue "changes" arrow from primary to replicas. Clear and fully readable at phone width. The caption names replication lag one paragraph before the text defines it, which is harmless.
2. **Three questions** (screenshot 04). A top-to-bottom flowchart: two "no" exits to "Replicas will not help", then a yes/no split into "They are headroom" and "You depend on them". All text readable on the phone, nothing clipped. The picture itself is clear; the trouble is the meaning of question 3 (confusion 9), not the drawing. "The same, and also keep a spare replica" needs a look left to see what "the same" is; minor.
3. **Change seems to vanish** (screenshots 06 to 07). A timeline with User, Primary and Replica columns and four numbered arrows; the old name comes back as a red dashed arrow, the change arrives as a blue arrow after it. Readable at phone width, and the numbers match the list above it. Caption "The wait between steps 1 and 4 is the lag" is helpful.

No picture is blank or unreadable. The tables fit the phone width; the Sources table is very long in three narrow columns (three screens of scrolling) but it is at the bottom and readable.

## Where I would have stopped

After "What it costs", at the start of "Rough numbers", where a bulleted list of lag figures by organisation begins. By then I had the answer, the vocabulary, the table of what replicas fix, the rule for which reads to move, and the costs. As far as I can tell that is complete and consistent. What I would have missed by stopping: the arithmetic, which is the clearest part of the page and the thing that answers question 3, and the four failure stories, which are what make "not a backup" and "hidden dependency" stick. An interrupted reader who stops at the short answer box alone also leaves with something complete.

## Layers

I could follow everything from the top through "How it fails". The weakest stretch is "Give each replica one job"; the strongest are "In plain words", the problem table and the arithmetic. "Going deeper" lost me on individual terms from its first sentence ("commit") but each paragraph's point came through.

## The three changes that would help most

1. **Reconcile question 3 with the short answer.** Say how the primary can be both unable to answer everything (question 1) and able to carry everything with the replicas gone (question 3), and name which sum in "Rough numbers" is the one to compare.
2. **Untangle "Give each replica one job".** Say in plain words why an arriving change gets in the way of a long query, call the holding back a pause when it first appears, and say what the cap is a cap on.
3. **State the reason in the transaction bullet, and fix two tangled sentences.** The bullet gives two product facts and no reason; "It uses up to 30 seconds" has lost its subject; the Cloudflare sentence "handled authentication (...), many reads, and had relied" does not parse first time.
