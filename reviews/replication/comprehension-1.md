# Comprehension review: replication, round 1

**Verdict: FAIL.** One blocking confusion, in "How it fails": the page never
says how a term stops an old leader. Everything else from the top through
"How it fails" could be followed. The short answer and all three self-check
answers were right.

Read: `content/blocks/replication.md` and the phone screenshots
`site/.shots/blocks-replication/01-light.png` to `16-light.png`. Nothing else.

## Short answer restated

Without looking: several machines hold the same data because one leader takes
every write and ships its log to followers, which replay it. If the leader
answers before a follower has the change, a crash can lose a write I was told
was saved; if it waits, writes are slower and can hang. Replacing a dead
leader (failover) is where the data actually gets lost.

That matches the page.

## The walks the brief asked for

**Timeline picture.** I could say exactly what is lost.

- Asynchronous: the client is answered after step 2. If the leader dies
  before step 4 finishes, the write is in the leader's log only. The client
  holds a "committed" for a write no surviving machine has. That write is
  lost.
- Synchronous: the client is answered after step 4. If the leader dies in
  the same stretch, the client has no answer, so no promise is broken. The
  write itself may or may not exist on the follower.
- What I could not say from the page: *why* the synchronous write "may or
  may not survive". I worked it out (the follower may have flushed it, with
  the leader dying before it answered), but the page only asserts it.

**Failover picture.** I could say exactly what is lost.

- Writes 6 and 7 on the old leader were answered "committed" and never sent.
  The follower, promoted, has 1 to 5 and then takes two different writes in
  positions 6 and 7. The old leader's 6 and 7 are the lost ones. They are
  undone before it rejoins, because the same positions now hold different
  entries on the two machines.

**What stops an old leader from carrying on.** I could not answer this from
the page. This is the blocking confusion, below. My best reconstruction:

1. Something shuts it down by force. (The page says so; how is not said.)
2. Followers refuse log records stamped with a term lower than one they have
   seen. (This is my guess. The page says only "The term does that job for
   leaders.")
3. Nothing stops it accepting writes from clients that have not moved, and,
   if it is asynchronous, answering "committed" for them. Those writes are
   rolled back later. (Pieced together from the MongoDB paragraph; I am not
   sure it is what the page means.)

**W, R and N, my own numbers.** N = 5, W = 3, R = 3. 3 + 3 = 6, more than 5.
Worst case: the write lands on A, B, C and the read asks C, D, E. They share
C, so the read gets the new value from C. Change to W = 2, R = 3: write on
A, B, read from C, D, E, no machine in common, the read can miss the write.
5 is not more than 5. The rule works for me.

What it does not promise, and why, as far as I can say:

- It holds only when the write and the read go to the same N machines. If a
  machine is down, the write may go to a stand-in the read never asks. I
  followed this.
- A write that got fewer than W answers is reported failed but stays on the
  machines that took it. Followed.
- A read can go backwards while a write is in flight: one reader's pair
  includes a machine that already has it, a later reader's pair does not.
  Followed, after a re-read.
- The overlap is a setting that may be off by default. Followed.

One gap: the page says the read "sees that write or a later one", but the
read gets R answers, some old and some new. Nothing says how it tells which
is newest.

## Confusions

### Blocking

| Section | Exact words | What I did not understand |
|---|---|---|
| How it fails, "Two machines both believe they lead" | "describes a **fencing token**: a number that goes up each time the lock is granted and is sent with every write. Storage rejects a write whose number is lower than one it has seen. The term does that job for leaders." | The mechanism is given for a different system (a lock and a storage service, neither introduced here) and then carried over in one sentence. For leaders, I cannot say: who compares the terms, on which message, and what the old leader does when it is refused. "How it works" promised that "How it fails" shows the term's use, and this sentence is all there is. I also came away half believing the term stops the old leader confirming writes to its clients. Under asynchronous copying it cannot, since that leader answers without asking anyone. The page does not say either way. |

### Slowing and minor (not blocking)

| Section | Exact words | What I did not understand | Severity |
|---|---|---|---|
| The leader's log is what gets copied | "provided each change gives the same result wherever it runs ... a SQL statement whose result can vary is hard to replicate. Its default is to copy the changed rows." | No example of a statement whose result varies, so the last sentence reads as an unrelated fact. | slowing |
| The leader answers before..., semi-synchronous | "not until any has applied it" | "applied" appears before the picture separates flush (step 4) from replay (step 5). I had to come back to it. | minor |
| Same | "goes back to asynchronous copying until one catches up" | The consequence is left to me: after the time limit the leader is confirming writes with no copy, and nobody is told. | minor |
| After the timeline picture | "is in the 'unknown' case of the networks step: its write may or may not survive" | "Before you read" does not list an "unknown" case, and the reason the write might survive is not given. | slowing |
| When the leader dies, step 1 | "heartbeats" | Not defined. Guessable. | minor |
| Step 2 | "no member it can see has a newer log" | "Newer" is not defined, and "Going deeper" later says "longest log" and "latest timestamp" are both wrong. | minor |
| Step 3 | "Clients must be sent to the new leader." | By what? No mechanism at all. I could not act on this. | slowing |
| Failover picture | one follower; "majority votes" in step 2 | The first picture had two followers, this one has one, and a majority of the two machines left is unclear. | minor |
| Two other shapes, no leader | "so the read sees that write or a later one" | How the reader picks the newest of R answers is not said. | slowing |
| Same | "Such a set of answers is called a **quorum**." | Which set? The W answers, the R answers, or the pair? The "learned" box later says "write quorum" and "read quorum", which settled it too late. | slowing |
| How it fails, 2012 | "That node's in-memory cache was cold, so it failed its checks in turn" | Why a cold cache fails a health check is not said. | minor |
| Same | "Records created then got identifiers that did not match a second data store" | I cannot connect an out-of-date leader to mismatched identifiers. The step in between is missing. | slowing |
| Two machines both believe they lead | "two servers, each set to shut the other down, both fire on a slow network" | The outcome is not stated (both down, I assume), and how one shuts down a machine one cannot reach is not said. | slowing |
| Same | "Only one can complete writes that a majority must acknowledge" | A write that waits for a majority is a fourth mode, never introduced among asynchronous, synchronous and semi-synchronous. | slowing |
| What it costs | "minimum number of in-sync copies" | "In-sync" is not defined. | minor |

## Terms used before or without explanation

- "replay" (short version): plain enough, explained by use.
- "applied" against "replayed" against "flushed": three words for two events
  until the timeline picture.
- "the 'unknown' case": from an earlier step, not in "Before you read".
- "heartbeats": never defined.
- "election": first appears in the sentence defining "term"; step 2 says
  only "votes".
- "the lock", "Storage" (fencing token paragraph): never introduced.
- "cluster manager", "node", "schema change" (2012 incident): not defined;
  I know them from work.
- "in-sync copies": never defined.
- "key-value store", "Dynamo-style": glossed lightly, enough.

## Self-check answers

1. Mine: answering before risks losing a write the client was told was
   saved, if the leader dies before sending it; answering after makes every
   write wait a round trip and hang if the follower is gone. **Matches.**
2. Mine: no, 2 + 3 = 5 is not more than 5, so the write's two machines and
   the read's three can be disjoint. Raise W to 3, or equally R to 4.
   **Matches**, though the page gives only W = 3 and R = 4 is just as small.
   The page's extra remark about stand-ins comes from "Going deeper".
3. Mine: copying was asynchronous; the old leader confirmed orders it had
   not yet sent; the follower was promoted without them; they sit only on
   the old leader and will be rolled back when it rejoins. **Matches.**

## Pictures

All three render and are readable at phone width. None is blank.

- **Leader and followers** (shot 02): client to leader to two followers,
  with the log passed down. Clear at a glance.
- **Timeline** (shot 04): five numbered steps with the two answer points in
  blue outline between them. Readable. The dashed bracket and the cross on
  the left are small and sit in the margin; I found them only because the
  legend says "dashed stretch". The legend text under the picture is
  smaller than body text but legible.
- **Failover** (shot 05): four log rows, before and after. Readable, and the
  dashed outline against the solid blue one works without relying on colour
  alone. Both machines' new entries are labelled "6" and "7", so the picture
  depends on its small grey captions to say they are different writes.

## Where I would stop

After the failover picture, before "Two other shapes". By then I had the
whole leader-and-follower story, and as far as I can tell it was complete
and true. "What it costs" and "Rough numbers" are easy to skim and I would
have read them. I would have slowed badly in "How it fails" at the 2012
incident and stopped at the fencing token paragraph.

## Layers

- Short version, plain words, how it works, costs, numbers: followed.
- "How it fails": followed the first incident; followed the second with
  gaps; did not get the mechanism in the third (the blocking item).
- "Going deeper": followed all four quorum points and the rest. It did not
  lose me. "Compares the term first" would have meant more had the term's
  use been explained above.

## Non-blocking items, the eight most useful

1. **Why a synchronous write "may or may not survive".** Add one sentence
   after the timeline picture: the follower may already have flushed the
   record when the leader died before answering.
2. **How a quorum read picks the newest answer.** Add one clause in "No
   leader" saying what each stored value carries that lets the reader
   choose among R answers.
3. **Define quorum precisely.** Replace "Such a set of answers" with a
   sentence naming the write quorum (the W) and the read quorum (the R).
4. **"Move the writers" has no mechanism.** Add one sentence naming one or
   two ways clients find the new leader, or say plainly that it is left to
   a later page.
5. **Give one example of a statement whose result varies.** One such
   statement after "whose result can vary" makes "copy the changed rows"
   follow.
6. **Label the two pairs of writes differently in the failover picture.**
   For example 6a, 7a on the old leader and 6b, 7b on the new one, so the
   difference does not rest on the grey captions.
7. **Introduce the majority-acknowledged write before the MongoDB
   paragraph uses it.** One sentence in "The leader answers before... or
   after" saying a leader can also wait for a majority of the copies.
8. **Finish the two terse incident sentences.** Say what happened when both
   servers fired (both down), and why an out-of-date leader produced
   identifiers that did not match.

## The three changes that would help most

1. Explain the term's use for leaders directly, not by analogy with a lock:
   who checks the term, on which message, what the old leader does when
   refused, and what the term does not stop (an asynchronous old leader
   confirming writes to its own clients). This clears the blocking item.
2. Say why the unanswered synchronous write may or may not survive (item 1).
3. Say how a quorum read picks the newest of its R answers, and define
   quorum precisely (items 2 and 3).
