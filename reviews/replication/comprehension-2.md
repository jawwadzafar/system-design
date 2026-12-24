# Comprehension review: replication, round 2

**Verdict: PASS.** Blocking confusions: 0. Non-blocking items: 6 (5 slowing, 1 minor).

Read: `content/blocks/replication.md` and phone screenshots 01 to 17 (all that exist; 18 does not). Nothing else.

## Short answer restated

Without looking: one machine (the leader) takes every write and ships its log to the others, which replay it; either the leader answers before a copy has the change, so a crash can lose a write I was told was saved, or it waits, so every write is slower and can hang when the copy is unreachable. Swapping in a new leader after the old one dies (failover) is the moment data gets lost.

This matches the page.

## The three things I was asked to follow

### What stops an old leader, and what does not

From the page alone I can say this:

- The **term** is a counter that goes up at each election. The old leader's entries are term 1, the new leader's are term 2 (failover picture).
- **Check A, done by a follower, on each replication message it is sent.** A follower accepts writes only from the most recent primary and ignores messages from an older term. So the old leader keeps sending its term-1 log records and nobody takes them. This needs no cooperation from the old leader.
- **Check B, done by the leader itself, before each decision.** It asks a quorum of followers whether any knows of a leader with a later term. If one does, it is no longer leader.
- The lock example gives the rule in its plainest form: a number travels with every write, and the receiver rejects a number lower than one it has already seen.
- **What the check does not stop:** the old leader's own clients. Until it notices, it still serves them. Their reads can be stale, and writes it accepts are kept only locally and are rolled back when it rejoins. What it cannot do is complete a majority write, since followers will not take its messages.

So yes, I could explain it. Two soft spots are items 1 and 2 below.

### Timeline picture, step by step

1. Client sends write. 2. Leader flushes to its own log. *Asynchronous leader answers here.* 3. Leader sends the log record. 4. Follower flushes it. *Synchronous leader answers here.* 5. Follower replays it and its readers see it.

A death in the dashed stretch (steps 3 to 4): the asynchronous client already holds "committed" and the follower may have nothing; the synchronous client holds no answer, so no promise is broken, but it cannot tell whether the write survived ("unknown"). Step 5 being separate from step 4 explains why a follower can have a write safely and still not show it to readers. Fully followable.

### Failover picture, step by step

Before: leader's log 1 to 7, follower's 1 to 5; 6 and 7 were confirmed to clients and not sent. Leader dies. Follower is promoted with 1 to 5 and takes two new client writes into positions 6 and 7, term 2. The old leader still holds its own 6 and 7, term 1. Same positions, different content on the two machines, so the old leader's 6 and 7 are undone before it rejoins. The clients who were told those two were committed have lost them. Fully followable.

### W, R, N worked with my own numbers

N = 5, W = 3, R = 3. 3 + 3 = 6, more than 5. A write is acknowledged by A, B, C. Only two machines, D and E, lack it. A read needs three answers, so at most two can come from D and E and at least one comes from A, B or C. Overlap is guaranteed.

Counter-case: N = 5, W = 2, R = 2. 2 + 2 = 4, not more than 5. Write on A, B; read answered by C, D. It misses.

How the read picks the newest: each stored value carries a version; the R answers are compared. In Cassandra the version is a timestamp and the later one wins. Dynamo instead hands back every version that is not an ancestor of another. I had to infer the comparing step (item 4).

## Blocking confusions

None. Every mechanism from the top through "How it fails" could be followed, and no step in that range is asserted with nothing under it.

## Non-blocking items (six)

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | How it fails, "Two machines both believe they lead" | "Neither check reaches the clients still talking to the old leader." | True of check A as described. For check B the page just said the leader asks a quorum "before each decision". If it asks before every decision and is cut off, it seems it could decide nothing, so how does it still serve writes to its clients? The two statements pull against each other and the page does not say which actions count as a "decision" (accepting a write? confirming it? serving a read?). I settled on "reads and locally accepted writes are not decisions", which is a guess. | slowing |
| 2 | Same | "ignores messages from older terms" | Older than what? The page never says outright that each machine remembers the highest term it has seen, or that every replication message carries its sender's term. The picture labels log entries with a term, not messages. I rebuilt it from the fencing-token sentence two paragraphs later ("lower than one it has seen"), which arrives after I needed it. Nor is it said how the follower learns the new term (presumably by voting in the election). | slowing |
| 3 | "No leader", then "How it fails" | "Such a set of replicas is called a **quorum**"; later "a quorum of followers" | "Such a set" has no clear referent: the W, the R, the overlap, or the N? The colon clause rescues it. Then the word is reused in a leader-based system, where no W or R was ever given; I read it as "a majority" but the page does not say so. | slowing |
| 4 | "No leader" | "Stored values carry a version, so that answers can be compared." / "every version that is not an ancestor of another" | It is never stated that the reader (or whoever collects the R answers) compares them and returns the highest version; "so the read sees that write or a later one" depends on that. "Ancestor" of a version is not explained, so the Dynamo sentence tells me only that it sometimes returns several. | slowing |
| 5 | How it fails, last paragraph | "Only the real primary can complete a majority write, and the other's writes will be rolled back." | The reason is left for me to assemble (a majority voted for the new leader and ignores old-term messages, so the old one cannot gather a majority). And the practical consequence is not drawn: should a client that cares ask for majority writes? As written I know the danger and not what to do about it. | slowing |
| 6 | Several | "heartbeats"; "cluster manager"; "log archive"; "writes that ask for every in-sync copy are refused" | Small undefined terms. The Kafka bullet in "What it costs" took two readings: "says so of its minimum number of in-sync copies, those caught up with the leader: below it" stacks three ideas in one sentence. | minor |

## Terms used before or without explanation

- **term**: appears in the failover picture ("term 2", "term 1") one paragraph before it is defined. Acceptable, the definition follows at once.
- **election**: used in the definition of term; never defined, inferable from "a majority votes".
- **quorum** in the leader-based sense (item 3).
- **heartbeat**, **cluster manager**, **log archive**, **promoted**: never defined; all guessable.
- **ancestor** (of a version): never explained.
- Going deeper only: **stand-ins**, **Dynamo-style**, "an item's own replicas".

## Check yourself: my answers before opening

1. Before: the leader can die holding a write it confirmed that no other machine has, so a "saved" write is lost. After: every write pays at least a network round trip and hangs if the follower is unreachable. **Matches.**
2. No. 2 + 3 = 5, not more than 5; the two that took the write and the three that answer the read can be disjoint. Raise W to 3 or R to 4. **Matches.**
3. Asynchronous replication. The old leader confirmed orders it had not yet sent; the follower was promoted without them; they sit only on the old leader and will be undone when it rejoins. **Matches.**

## Pictures

- **Leader and followers** (shot 02): client, leader, two followers, arrows labelled "every write" and "the log". Readable at phone width. Adds little beyond the text but is clear.
- **Timeline** (shot 04): five numbered steps with the two answer points as blue pills and a red dashed bracket with a cross over steps 3 to 4; the legend below explains the bracket. Readable; all text legible. The best picture on the page.
- **Failover logs** (shots 05 to 06): four log rows, dashed red 6 and 7 on the old leader, blue 6 and 7 on the new one, captions under each. Readable. It is split across a screen boundary in the screenshots, which is an artefact of the capture and not of the page. Nothing blank or unreadable.

## Where I would stop

At the end of "How it fails". By then I had the trade-off, the failover steps, the loss, split brain and the term check; complete and consistent as far as I can tell, apart from the tension in item 1. A reader on a phone might also stop after "Rough numbers"; what they have by then is true but lacks the two-leaders case.

## Layers

Everything down to and including "How it fails" was followable. "Going deeper" mostly held: the sloppy-quorum bullet lost me at "stand-ins that a later read does not ask" (who are the stand-ins and why would a read skip them?), and "The wrong rule for choosing a leader" sits oddly against step 2 of the failover list, which says MongoDB requires that no visible member "has a newer log"; I could not tell whether "newer" there already means "higher term first".

## The three changes that would help most

1. Reconcile "the leader asks before each decision" with "neither check reaches the clients": say what counts as a decision and what the old leader can still do for its clients without one.
2. State the rule of the term check where the check is introduced: each message carries its sender's term, each machine remembers the highest term it has seen, and a lower one is refused.
3. In the leaderless paragraph, say plainly that the R answers are compared and the highest version is returned, and either explain "ancestor" or drop the Dynamo clause; tighten "Such a set of replicas is called a quorum" and say that in a leader-based system it means a majority.
