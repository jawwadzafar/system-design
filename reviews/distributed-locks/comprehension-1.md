**Verdict: PASS**

Round 1. Page: `content/decisions/distributed-locks.md`. Read: the page, its two
SVGs, and phone screenshots 01 to 13 light plus 02, 03, 04 and 05 dark. Slice 13
ends at the page footer, so I did not look for a 14th.

No blocking confusion from the top through "How it fails". Eight slowing
findings, listed below; the first three are worth fixing before publishing.

## Short answer restated

Most jobs do not need a lock, and a lock that expires can never be trusted by
itself, because a stalled worker can lose it without knowing and carry on. If
two workers at once only waste effort, use a cheap expiring lock and treat it as
approximate; if they would corrupt data, use a single conditional write where
one will do, otherwise a lock whose grant number the resource checks on every
write, and where the resource cannot check, make the action safe to repeat or
put a store that can check in front of it.

That matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "Two at once only repeat work" / "Wrong data:" | Telegraphic. "Two at once" of what, and "Wrong data" as a bare bullet, only made sense after reading "In plain words". | minor |
| 2 | In plain words | "its machine stalls it for 22 seconds" | No word on why a machine would do that. I accepted it from the "Before you read" line about a paused process. | minor |
| 3 | In plain words / Several steps | "the resource refuses a number lower than one it has seen" | The table refuses 7 only once it has seen 8, so only after B has written. If A wakes before B's first write, A's write is taken. The page never says so, and I had to work out whether that case is harmless. | slowing |
| 4 | One conditional write: no lock | "If one such write can do the whole job" | The rule covers one write and "several steps", but not several writes that are each conditional. The invoice run and the payroll question both look like "insert this row only if it does not exist yet", repeated per row. I could not tell which row of the table that is, or why the invoice example needs a lock at all. | slowing |
| 5 | One conditional write: no lock | "recommended ... that a resource guarded by a lock be safe with the lock removed" | Reads as a paradox with no resolution: if it is safe without the lock, what is the lock for? I guessed "the lock is then only saving effort", but the page does not say it. | slowing |
| 6 | Repeated work only | "advisory locks, whose meaning the application defines" | Not told what one is, how you take it, or whether it expires. The rule says "a cheap lock with an expiry"; I cannot tell whether this one has an expiry. | minor |
| 7 | Several steps | "Every write carries its grant number, and the resource refuses" | Asserted, not shown. How does an invoice table refuse? The only hint ("store the largest token it has seen and compare") is in "What it costs", and "put the comparison in the write" is in "How it fails". I never saw what the write looks like, though step 33's conditional write is presumably it. | slowing |
| 8 | Several steps | "A token does not make several writes all-or-nothing ... a holder can still stop halfway" | A hazard is named and then dropped. A wrote some invoices before stalling; B starts over. What stops duplicates of A's earlier, accepted rows? No instruction follows. | slowing |
| 9 | Several steps | "the revision of the lock's key" | "Revision" is not explained. I guessed a version counter. | minor |
| 10 | The resource cannot check | "route it through a store that can check" | This phrase appears five times (short answer, table, section, picture, self-check) and is never explained or given an example. I could not act on it. I guess: write to your own database, which checks the token, and have something else forward to the outside service; but that is a guess. | slowing |
| 11 | The resource cannot check | "as in step 33" | "Before you read" names the page but gives no step number, so I had to infer that step 33 is the retry page. | minor |
| 12 | What it costs | "measured, at the client, writes, lock operations among them, as delayed a further 5 to 10 ms by its log update" | Four commas before the verb; read three times. "A further" than what? "Log update" is not explained. | slowing |
| 13 | What it costs | "A lock per request multiplies both." | Both of what? Three bullets precede it. I guessed the delay per grant and the dependence on the service. | minor |
| 14 | What it costs | "expires under more holders that were only slow" | Had to re-read to parse. | minor |
| 15 | What it costs | "each time Chubby elected a new leader" | Why a lock service has a leader is not said here; I assumed the agreement step. | minor |
| 16 | Rough numbers | "Comments in its leader election library ... a leader that cannot renew gives up after 10 s. That leaves 15 − 10 = 5 s for the old leader to stop first." | Leader election appears with no link to locks; "Choosing a leader is taking a lock" comes only in "Going deeper". "To stop first" before what? I had to reconstruct: the old one quits at 10 s, nobody else can take over before 15 s. | slowing |
| 17 | Rough numbers | "In healthy clusters, with no fault injected, leases of 1, 2 and 3 s let two processes hold one lock" | No reason given. I assume ordinary small stalls exceed a 1 s lease, but the page leaves it as a bare result. | minor |
| 18 | How it fails, stale check | "regional endpoint" | Not explained; I could follow without it. | minor |
| 19 | How it fails, never released | "a waiter could overwrite that value with a time worked out earlier" / "left the key" / "up to 60 s a turn, until machines ran out of memory" | Three gaps. How can a waiter write to a key it does not hold? "Left the key" took a second read to mean "did not delete it". Where 60 s comes from (the key's expiry, I suppose) and why memory ran out (requests piling up?) are not stated. Also the heading says "never released" but it was released after 60 s. | slowing |
| 20 | How it fails, never released | "Close moved to its client library's current lock." | Not a defence I can apply. What should I do: not write my own lock? | minor |
| 21 | Going deeper | "compare-and-set", "monotonic clock", "session with no health checks" | Not explained. Expected in this layer; it lost me at Sanfilippo's reply, from "The random value can serve through a compare-and-set". | minor (outside pass scope) |

## Terms used before or without explanation

- "fencing token": used in the short answer, explained one section later in
  "Before you read". Acceptable.
- "revision" (of a key): never explained.
- "advisory lock": named, barely explained.
- "log update" (Chubby): never explained.
- "leader", "elected a new leader", "leader election": used in "What it costs"
  and "Rough numbers"; tied to locks only in "Going deeper".
- "regional endpoint": never explained.
- "healthy clusters", "cluster": not explained; guessable.
- "compare-and-set", "monotonic clock", "session", "health checks": "Going
  deeper" only, never explained.
- "step 33": a step number the page does not otherwise give.

## Check yourself: my answers before opening

1. Never just because you hold it. If one conditional write does the job, skip
   the lock. With several steps, only when the lock issues a rising number and
   the resource checks it on every write. If the resource cannot check, no lock
   helps: make the action repeatable or put a checking store in front.
   **Matches.**
2. Two at once only waste 40 s of processor time and give the same file. A cheap
   expiring lock in the cache I already run, treated as approximate.
   **Matches.**
3. A holder stalled for more than 10 s, the store correctly gave the lease to
   another, and the first woke and carried on writing. The store was right; the
   table checked nothing. Fix: grant number checked on every write.
   **Matches.**

On question 3 I also wondered whether "insert each payslip only if it does not
exist yet" is the better answer (confusion 4). The page's answer does not
consider it.

## Do the short answer, table, picture and self-check agree?

Yes. All four give the same four outcomes in the same words: repeated work, a
cheap lock with an expiry, treated as approximate; one conditional write, no
lock; several steps and the resource can check, a lock with a fencing token
checked on every write; the resource cannot check, no lock makes it safe, make
the action safe to repeat or route it through a store that can check. The
picture asks the questions in the order the table lists them. Self-check 1
restates the three wrong-data rows, 2 the first row, 3 the third row.

Edge cases:

- Resource cannot check: identical in all four.
- "Safe to repeat, then two at once only repeat work" (so back to row one) is
  said only in the section text. It does not contradict the others; they just
  stop one step earlier.
- Several writes that are each conditional: none of the four covers it
  (confusion 4). They agree by all being silent.
- The short answer's "Several steps" bullet omits "and the resource can check";
  the next bullet supplies the other case, so no conflict.

## Do tables render as tables?

- The decision table ("What you find" / "Do") renders as a real two-column
  table, four rows, readable at phone width in light and dark, no sideways
  scroll, nothing clipped.
- The Sources table does not render as a grid on the phone. Each row becomes a
  stacked block: source line, then "Access:", then "Used for:". It is readable
  and I think deliberate, but it is not a table.
- The screenshots look older than the page file in one place: the Sanfilippo
  "Used for" cell on the phone reads "actions that are not writes", while the
  page file reads "actions with nowhere to check a token (cited only under our
  own reasoning)". The shots need retaking.

## Pictures

- **Who holds the lock** (after "In plain words"). Three answers at second 30:
  the service and B say B under grant 8; A, highlighted, says itself under
  grant 7. Below, the table either takes A's write (dashed red, cross) or
  refuses 7 because it has seen 8 (green, tick). Fully readable at phone width
  in light and dark; text is large, nothing clipped. It shows a moment, not the
  timeline, but the paragraph above gives the timeline. Note it shows the table
  having "seen 8" without saying B wrote first (confusion 3).
- **Three questions** (decision picture). Three stacked questions, each with a
  side exit, and a blue "A lock, and a token" box at the bottom. Readable in
  light and dark, arrows and yes/no labels clear. It spans two screenshot
  slices, so on a phone it needs a scroll, but nothing is lost. Question 3's
  box is tall with a lot of empty space; cosmetic.

Neither picture is blank or unreadable.

## Where I would stop

After "The decision in one picture". By then I had the rule, the reason for it
(the stalled holder), and each branch, and as far as I can tell it was complete
and true, with one hole: "route it through a store that can check" was still
only a phrase. "What it costs" and "How it fails" added colour but did not
change what I would do.

## Layers

I could follow everything down to and including "How it fails", with re-reads
at the Chubby cost sentence, the Kubernetes sum and the Close incident. "Going
deeper" lost me in the second Redlock paragraph ("compare-and-set", "monotonic
clock") and at "A session with no health checks".

## The three changes that would help most

1. Explain "route it through a store that can check" once, with one concrete
   example. It is in the short answer, table, picture and self-check and is the
   only instruction on the page I could not act on.
2. Show what the resource's check looks like for the invoice table, and say
   what to do about the two loose ends: A's write arriving before B's first
   write, and the holder that stops halfway. Say where a job made of several
   conditional writes sits in the rule.
3. Unpick the dense sentences in "What it costs" and "How it fails": the Chubby
   "5 to 10 ms" sentence, "multiplies both", the Kubernetes "5 s to stop first"
   (and why a leader is a lock), and the Close incident (how the waiter
   overwrote, where 60 s and the memory exhaustion come from).
