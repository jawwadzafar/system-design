# Fact check 2: distributed-locks

**Verdict: PASS**

No claim in the changed text is `not supported` and none is `could not
verify`. All five blocking fixes and all thirteen wording fixes of round 1
are applied. The new sourced sentences match their sources. The new
reasoning labelled as ours holds as worded, in both orders of the two
writes. Two pieces of our own advice need a wording fix so that they agree
with the published page on changing two systems; neither blocks. Two
smaller notes follow them. Every fix is no longer than the words it
replaces.

Checked 2026-12-25 by a fresh checker. Scope: what
`changes-after-round-1.diff` changed, the ledger, and the list of our own
reasoning. The diff is of this page and its two pictures only: three file
headers, and every added line is present in the current page or picture.
Eleven sources were downloaded again, one plain request each under the
tool's default client name, and read as text: Kleppmann, Sanfilippo, Redis,
Chubby, Jepsen, etcd, Consul, Hazelcast, the Kubernetes file, the AWS
report and Close. The robots file of each host was read first. None
refuses AI clients, none says no to AI training, and none disallows a path
used (Jepsen closes one folder to everyone; it was not opened). No source
the notes record as refused was opened. The research notes were used only
to find passages.

| Verdict | Count |
|---|---|
| supported | 30 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference, holds and is labelled | 25 |
| own inference, holds, needs a wording fix | 2 |
| Total | 57 |

## Fixes

Line breaks inside "Replace" follow the page's wrapping; match on the
words.

### Wording fixes (do not block, must be applied or answered)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| F1 | "The resource cannot check", last paragraph | `A worker that dies after claiming leaves that invoice unsent; the step before this one covers that.` | `A worker that dies before sending leaves it unsent; the last step shows a retry can repeat.` | Two things. "After claiming" also covers a worker that dies after the send, and that invoice is sent. And "covers that" promises more than the published page gives: its answer to a half-done action is a saved record and a retry, and it says a finished step can run again and that no outside call can be made to happen exactly once. Here the e-mail was not made safe to repeat, which is why the reader is in this row. A claim row cannot tell "claimed, not sent" from "sent, then crashed". So the honest statement is that claiming first gives at most one send, and finishing a stuck claim risks a second. |
| F2 | "Otherwise: a token the resource checks", last paragraph | `make each step safe to repeat, or record the steps as in` | `make each step safe to repeat and record the steps as in` | The published page's "Always" row says every step is made safe to repeat, and that a saga needs every repeated step to be harmless. A record alone does not say whether the step in flight at the crash finished. "Or" offers the record as a substitute. If the writer means that re-running the whole job needs no record, answer this fix instead of applying it; the point is that the record never replaces safe-to-repeat steps. |
| F2a | Our own reasoning, seventh item | `steps safe to repeat, or recorded steps.` | `steps safe to repeat and recorded steps.` | Follows F2. |

### Notes (optional)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| N1 | Short answer, last sub-item | `Resource cannot check: no lock makes it safe. Make the action safe to repeat, or claim it first in your database.` | `It cannot check: no lock makes it safe. Make the action safe to repeat, or claim it first in your own database.` | The table, the picture, its alt text, its description and self-check 1 all say "your own database". The short answer alone drops "own". Same instruction, one word apart. |
| N2 | "What it costs", third bullet | `when Chubby elected a new leader.` | `when Chubby chose a new leader.` | Round 1's own wording left a run of five words that is the paper's ("when Chubby elected a new"). Short and factual; change it or leave it. |

One more variation, with no fix that fits inside the length: the token
outcome is worded three ways. The table, the picture, its alt text and its
description say "a lock that issues a fencing token, which the resource
checks on every write"; the short answer says "a lock whose fencing token
the resource checks on every write"; self-check 1 says "a lock with a
fencing token, which the resource checks on every write". The instruction
is the same in all three.

## Round 1's findings, one by one

| # | Applied | Note |
|---|---|---|
| B1 | yes, opening words adjusted | Now "With tokens, each one has to store the largest it has seen and compare. Chubby's paper finds them simple to use, but says important protocols change slowly, which is why it has lock-delay." Section 2.4 read again: sequencers are found simple to use, important protocols "evolve slowly", and lock-delay is given as the imperfect but easier mechanism that follows. Every fact is right; the "costly" remark is gone. |
| B1a | yes | Ledger: "why it has lock-delay". |
| B2 | yes, word for word | "used an old library lock in a cache server". The post says the code "came from an old version" of the client library. |
| B2a | yes | "A library lock failing, line by line." |
| B2b | yes | "The old lock, the overwritten value". |
| W1 | yes, word for word | Report read again: the lock risks were "exacerbated by a bug"; short leases "generally failed" after "only a few minutes of testing". |
| W2 | yes, subject changed after a cut | Now "The documentation of etcd ... names the number to send, a revision; Jepsen's report says the lock key's." etcd's page says the fencing token "is revision number in the case of etcd"; Jepsen's says users can use "the revision of their lock key". Both facts stand, each with its own source. The cut quotation leaves nothing behind: the ledger row now lists only the revision. |
| W3 | yes | "Once B has written, A's 7 is refused." The picture, its alt text and its description now carry the same condition. |
| W4 | yes | "In a majority store, every grant is a write to agree on." |
| W5 | yes | "when Chubby elected a new leader". See N2. |
| W6 | yes, opening words adjusted | Now "With locks taken per transaction, Chubby's paper says, the service's load rises with all its clients' transactions together, and a brief outage may stall many." Section 2.1 read again: brief unavailability "may cause many clients to stall", and the rate at the service grows with the clients' combined rate. Both facts kept, "may" kept, the paper's run of words broken. The bold lead "A lock per request costs most" is ours and fair: the paper says fine-grained locks "lead to different conclusions". |
| W7 | yes | "applied ordered plans". |
| W7a | yes | "plans had an order". |
| W8 | yes | "Close's fix: its client library's current lock." |
| W9 | yes | "Leases lapse across a fleet". |
| W10 | yes | "Our reading: where the resource can check, both have it compare a value." |
| C1 | yes | "cannot promise a single acting leader". |
| C2 | yes | "its log update adds 5 to 10 ms to a write, timed at the client, and lock operations are writes." |
| C3 | yes | Same as W6. |

## The points the writer asked about

**Each holder presents its number before it acts.** The Hazelcast post
says so in its fencing section: before any action with side effects the
holder must pass its token to every outside service it will use, and the
service keeps the largest token seen and rejects lower ones. The next
paragraph gives the case on the page: the second client has not yet passed
its token, the first wakes and its request is executed, and the post says
mutual exclusion still holds so long as clients pass their tokens before
acting. Both passages are inside the parts the ledger row names. The row is
honest, and it says "a vendor's own account". The page's text does not
name the post at that sentence; the ledger and the list of our own
reasoning do. "B writes its 8 before reading anything" goes one step past
the post, which speaks of actions with side effects, and the list says it
is our reading.

**The Close incident, detail by detail.**

| Detail on the page | In the post |
|---|---|
| An old library lock in a cache server | The locking code came from an old version of the client library, reached through a task library's lock class |
| The key's value was the expiry time, at most 60 s ahead | The listing sets the value to now plus 60 s; the prose says the locks are held "for a max of 60s" |
| A waiter was allowed to overwrite a time that had passed | The listing: if the stored time is before now, set the key and take back the old value |
| Under a burst, a waiter could read the key, be held up, then write a time worked out before another process took the lock | The annotated listing: the read, a third process taking the lock, then the write of the time fixed at the top of the loop, more than 100 ms earlier under load |
| That holder's release saw an older time than its own, assumed the lock had passed on, and did not delete the key | The second annotated listing and its comment that another process could have taken the lock meanwhile |
| A section of about half a second took up to 60 s a turn | A 500 ms average call; "closer to 60s" when load spikes |
| Requests piled up until machines ran out of memory | Concurrent requests piled up and ate the nodes' memory; processes were killed for it |
| No customer impact | Last paragraph |
| The fix: the client library's current lock | "The resolution" paragraph |

Nothing on the page goes past the post. In the post's scenario the waiter
read the key just after the previous holder freed it; the page does not say
what the waiter read, so it claims no more. "Everyone waited for that time
to pass" is listed as ours. Its basis holds from two passages: the release
did not free the lock, and the expiry exists for a missed release. The
heading "A lock that is not released" is better than "never": the key
expires.

**Claim it first.** Walked through with two workers, A stale and B
current, and one row per sender and month under a unique constraint.

- What the insert guarantees: the database accepts one row for "sender 41,
  March". Whichever worker inserts first sends; the other is refused and
  skips. It does not matter which holds the lock, or whether either does.
  At most one send.
- The second inserter: refused, sends nothing. Right as written.
- The claimer crashes after the insert and before the send: the row stays,
  every later worker is refused, and the invoice is never sent. The page
  says so. What it does not say is that mending this by sending again can
  send twice, because the row cannot show whether the send happened. See
  F1.
- Against the published page on changing two systems: that page forbids
  two writes in turn and allows steps run from a record saved before each
  step. The claim row is such a record, so the two agree. That page also
  says a step that cannot be undone is retried until it succeeds, that a
  finished step can run again, and that all of it must be safe to repeat.
  Here the send was not made safe to repeat. The honest link between the
  two pages is F1's wording.
- Label: not marked in the paragraph itself; listed under our own
  reasoning ("claiming an action first with an insert in your own
  database, the e-mail example"). That meets the rule.

**No lock when each write carries its own condition.** Holds as worded.
With "only if it does not exist yet" on every insert, A and B may both run
the whole job: for each sender and month one insert lands and the other is
refused, so each sender gets one invoice. The paragraph opens "Our
reasoning". The invoice run fits once the table has the unique constraint,
and the text says "once". Jepsen's advice is in section 4.1 of the report:
the guarded resource should be safe with no lock involved. "That table is"
follows. A lock kept on then stops B doing work the table would refuse,
which is the first row. The first picture's "No check" box, where some
senders get two invoices, is the table without the constraint; no
contradiction. Listed as ours, with the conditional write and the unique
constraint credited to the retry step, where both are defined.

**The stale holder writes first.** Walked through with the sketch and the
numbers in the text and in the first picture. The table holds 7 from A's
earlier writes.

- B first: 8 is not lower than 7, so the write is taken and the table
  holds 8. A's write: 7 is lower than 8, refused. This is the picture's
  right-hand box and "Once B has written, A's 7 is refused".
- A first: 7 is not lower than 7, so the write is taken. The token cannot
  refuse it, as the page says. B's write: taken, the table holds 8. Any
  later write from A: refused. So "after B's first write, nothing more of
  A's gets in" is exact.
- Why B should write before it reads: if B reads, A's write then lands,
  and B writes from what it read, B has worked from stale data. If B's 8
  goes in first, nothing of A's can land after B's read. The advice
  follows.

The sketch's test, lower than the stored number, matches the sentence
before it. It is labelled "our sketch". The three parts are listed as
ours, with the case and the answer credited to the Hazelcast post.

**The same conditions and words everywhere.**

| Place | Row 1 | Row 2 | Row 3 | Row 4 |
|---|---|---|---|---|
| Short answer | cheap lock with an expiry, approximate | each write can carry its own condition: no lock needed, make each write conditional | otherwise: fencing token checked on every write | cannot check: no lock makes it safe; safe to repeat, or claim it first in your database |
| Table | same | same | "some writes cannot, and the resource can check a token" | same, "your own database" |
| Picture, alt text, description | same | question 2, same words | question 3 yes, same words as the table | question 3 no, same words as the table |
| Self-check 1 | not asked | same | "Otherwise", shorter wording | same as the table |

The front-matter summary gives rows 1 to 3 in brief and does not name row
4, which is fair for a summary. Self-check 2 is row 1 in the table's
words. Self-check 3 is row 2: each payslip row can carry its own
condition, and the lease then only saves repeated work, which matches the
section on conditional writes. The section headings follow the same
order. The only differences in wording are N1 and the token phrase noted
above.

## Sums, redone by hand

| Sum | Where | Check | Result |
|---|---|---|---|
| 8 + 22 = 30 s | "In plain words" | 30 | right |
| A 20 s lease granted at 0 s ends at 20 s | text, picture 1 | 0 + 20 = 20 | right |
| Stalled from 8 s to 30 s | picture 1 | 30 − 8 = 22, the pause in the text | right |
| Grant 8 given at 22 s, after 20 s | text, picture 1 | 22 > 20 | consistent |
| 7 refused once 8 is stored; 7 taken while 7 is stored | text, sketch, picture 1 | 7 < 8; 7 is not below 7 | right |
| 20 − 5 = 15 s | "Rough numbers" | 15 | right |
| 15 + 15 = 30 s | "Rough numbers" | 30 | right |
| 20 + 15 = 35 s | "Rough numbers" | 35 | right |
| 15 − 10 = 5 s | "Rough numbers" | 5 | right |

The 5 s sentence now carries its condition in the text ("an old leader
that is not stalled") and is marked "Ours". The library's comments say a
candidate waits the full lease and the acting leader retries for the renew
deadline before giving up, and that core clients default these to 15 and
10 seconds.

## What was cut

- **Advisory locks.** Sentence, ledger row and the phrase in the list of
  our own reasoning are all gone. "Cheap lock" is still defined, and still
  listed as our name.
- **The random value and its release.** Gone from the cheap-lock section
  and from the Redis row. "Going deeper" still speaks of Redlock's random
  value; it introduces it there ("issues only a random value") and rests
  on Kleppmann's and Sanfilippo's rows, which list it.
- **The cloud database sentence.** Gone with its row. "AWS" and
  "DynamoDB" are now spelled out where they first appear, in "A check made
  before acting goes stale".
- **The Builders' Library article.** Sentence, reading pick and row all
  gone. No reference remains.
- **Consul's safe-or-moving remark.** Gone. The Consul row now lists the
  15 s default and, for our own reasoning only, that the delay is no
  guarantee. Both are on the page it cites: a default of 15 seconds, and
  "not a bulletproof method".
- **"Hours or days".** Gone from the text and from the Chubby row.
- **The closing pointer to a later step**, and "step 33". Gone. The page
  now says "the retry step" and "the step before this one"; the path
  confirms these are the pages on idempotency and on changing two systems.
- **The two "nothing was found" sentences.** Gone from the body. "Left
  out" still says both things: no first-hand report of a lease expiring
  under a stalled holder with a second holder then damaging data, and no
  measured comparison of lock stores. It also still says no account of
  Redlock failing in production and no independent test of it were found.
  This matches the notes' list of what could not be sourced.
- **The etcd quotation.** Gone, and gone from the etcd row.

No claim rests on a removed row, and no row lists a use that is gone.

## Ledger findings

- Twelve rows changed or were removed; eleven remain. Each access level
  matches the research log.
- Every use listed in a changed row is on the page: Sanfilippo (the random
  value "in a conditional write", his point 3), Redis, Chubby, Jepsen (now
  with the bug in that version's lock), etcd, Consul, Hazelcast, the
  Kubernetes file, Close.
- The Hazelcast row's two new uses are inside the parts it says were read.
- The Close row's new uses are in the post's prose and listings, not its
  charts.
- Nothing in the changed text rests on a refused source, an abstract, a
  secondary summary, slides or model memory. No talk is implied to have
  been watched.
- The list of our own reasoning covers each new piece of reasoning: the
  second row and the invoice run, the draft-deleting run, the sketch, the
  stale holder writing first, the holder that stops halfway, claiming
  first and the e-mail example, the shorter-lease sentence, the two leader
  sentences, the 5 s condition, the Close "everyone waited" sentence, and
  the trimmed Redlock reading. After F2a it also agrees with F2.

## Wording that follows a source closely

The body was scanned for runs of five or more words shared with any of the
eleven source texts. Three runs, apart from titles: "when Chubby elected a
new" (N2); "only if it does not", inside the page's own example condition,
shared by chance with a Redis sentence; and "a lock service for a", shared
by chance. Nothing else. The Close paragraphs share no run of five words
with the post.

## Tables and structure

- The decision table: six lines of two cells, no blank line inside.
- The sources table: thirteen lines of three cells, no blank line inside.
- Every paragraph that follows a list has an empty line before it.
- One line in "Going deeper" is not wrapped like its neighbours. It does
  not affect the rendered page.

## Link findings

The diff adds one link, to the page on changing two systems; the file
exists and is published, and it is the step before this one. The four
other internal links and both pictures exist. The diff removes three
external links with their rows. Of the eleven that remain, all eleven
answered and show what the page says they do.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Conditional writes do the job | Summary | own inference | The rule; agrees with row 2 | none |
| 2 | The four branches | Short answer | own inference | Listed as ours; consistent | N1 |
| 3 | The retry step covers a unique constraint | Before you read | supported | Linked page, "Letting the database refuse" | none |
| 4 | A grant has a time limit; such a lock is a lease | Plain words | supported | Kleppmann, on leases | none |
| 5 | The pause of 22 s and 8 + 22 = 30 | Plain words | own inference | Ours; sum right | none |
| 6 | Picture 1: refuses 7 once B has written | Alt text, description, box | own inference | Ours; all three agree with the text | none |
| 7 | Kleppmann's split, reworded | Ask what two at once would cost | supported | Post, "efficiency or for correctness" | none |
| 8 | Table rows 2 to 4 | Table | own inference | "The table is our rule" | none |
| 9 | Each write with its own condition: both may run, the store refuses the second of each pair | Conditional writes | own inference | Labelled in place; holds | none |
| 10 | The invoice run is such a job once the table has a unique constraint | Same | own inference | Listed; holds | none |
| 11 | Jepsen advised that a guarded resource be safe with the lock removed | Same | supported | Report 4.1 | none |
| 12 | That table is; a lock kept on only saves repeated work | Same | own inference | Listed; holds | none |
| 13 | A run that first deletes drafts cannot carry its own condition | Otherwise | own inference | Listed; holds | none |
| 14 | Grants numbered; lower refused; once B has written, 7 is refused | Otherwise | supported | Kleppmann, fencing section; Jepsen 4.1 | none |
| 15 | The sketch | Otherwise | own inference | "In our sketch"; matches the sentence before it | none |
| 16 | A wakes first: the write is taken; the token still gives an order | Otherwise | own inference | Listed; walked through above | none |
| 17 | Each holder presents its number before it acts | Otherwise | supported | Hazelcast post, fencing section | none |
| 18 | B writes its 8 before reading anything | Otherwise | own inference | Listed as our reading; holds | none |
| 19 | etcd's documentation names a revision; Jepsen says the lock key's | Otherwise | supported | etcd page, notes on lock and lease; Jepsen, discussion | none |
| 20 | A token does not make several writes all-or-nothing | Otherwise | supported | Jepsen 3.2 and 4.1 | none |
| 21 | Safe to repeat, or record the steps | Otherwise | own inference, wording fix | Labelled "Our advice"; differs from the published page's "Always" row | F2, F2a |
| 22 | A service that takes no extra field cannot refuse a stale request | The resource cannot check | own inference | Follows from the mechanism | none |
| 23 | A delay makes two holders rarer; make the action safe to repeat | Same | own inference | Listed; Chubby "imperfect", Consul "not a bulletproof method" | none |
| 24 | Claim it first: an insert under a unique constraint, skip if refused | Same | own inference | Listed; holds | none |
| 25 | A worker that dies after claiming leaves the invoice unsent; the step before covers that | Same | own inference, wording fix | True for a death before the send; the published page's cover is a retry that can repeat | F1 |
| 26 | Picture 2: questions and outcomes | Alt text, description, drawing | own inference | Labelled; same words as the table | none |
| 27 | In a majority store every grant is a write; 5 to 10 ms, at the client | What it costs | supported | Chubby 4.1 | none |
| 28 | A shorter lease recovers sooner and more often expires on a slow holder | What it costs | own inference | Listed | none |
| 29 | Recovery of tens of minutes when a new leader was elected | What it costs | supported | Chubby 4.6 | N2 |
| 30 | Per-transaction locks: load rises with all clients' transactions; a brief outage may stall many | What it costs | supported | Chubby 2.1 | none |
| 31 | Tokens: store the largest and compare; simple to use; protocols change slowly; hence lock-delay | What it costs | supported | Hazelcast, Kleppmann, Jepsen; Chubby 2.4 | none |
| 32 | Choosing a leader is taking a lock | Rough numbers | own inference | Listed | none |
| 33 | Core clients default to 15 s and 10 s | Rough numbers | supported | Comments on the two settings | none |
| 34 | An old leader that is not stalled stops 5 s early | Rough numbers | own inference | Marked "Ours", with its condition | none |
| 35 | etcd 3.4.3; a bug made it worse; leases of 1 to 3 s mostly failed after minutes, no fault injected | Rough numbers | supported | Jepsen, abstract and 3.2 | none |
| 36 | A write sent in time can arrive after the lease ended; a check before the write does not help | Two holders at once | supported | Kleppmann, the paragraphs on pauses and network delay | none |
| 37 | AWS report, October 2025: ordered plans for the DNS records of DynamoDB | A check made before acting goes stale | supported | Report, DynamoDB section: "newer" plans, "generations" | none |
| 38 | Plans had an order; the comparison was not made at the write | Same | own inference | Labelled ours | none |
| 39 | Close used an old library lock in a cache server; 2021 | A lock that is not released | supported | Post, dated January 2021 | none |
| 40 | The key's value was the expiry time, at most 60 s ahead | Same | supported | Post, first listing and the paragraph before it | none |
| 41 | A waiter was allowed to overwrite a time that had passed | Same | supported | Post, first listing | none |
| 42 | Under a burst, a waiter's late write carried a time worked out before another process took the lock | Same | supported | Post, annotated listing and the paragraph after it | none |
| 43 | The release saw an older time, assumed the lock had passed on, did not delete | Same | supported | Post, release listing | none |
| 44 | Everyone waited for that time to pass | Same | own inference | Listed; two passages support it | none |
| 45 | Half a second became up to 60 s; requests piled up; memory ran out; no customer impact | Same | supported | Post, after the listings and the last paragraph | none |
| 46 | Close's fix: the client library's current lock | Same | supported | Post, "The resolution" | none |
| 47 | Leases lapse across a fleet | Heading | supported | Report: leases "slowly started to time out" | none |
| 48 | Redis, a cache server, documents Redlock; five servers in its examples | Going deeper | supported | Redis page, "The Redlock Algorithm" | none |
| 49 | Sanfilippo: the random value can serve in a conditional write | Going deeper | supported | Reply, point 3 | none |
| 50 | Where the resource can check, both have it compare a value | Going deeper | own inference | Labelled "Our reading" | none |
| 51 | Leaders are no safer; the library cannot promise a single acting leader | Going deeper | supported | Package comment, first paragraph; the heading is listed as ours | none |
| 52 | Self-check 1 | Check yourself | own inference | Restates the rule | none |
| 53 | Self-check 3: each payslip row can carry its own condition | Check yourself | own inference | Ours; row 2 | none |
| 54 | Reading picks: "The case for tokens", "The reply", "A library lock failing" | Read or watch next | supported | Each post | none |
| 55 | The nine changed ledger rows | Sources | supported | Each source, as above | none |
| 56 | The list of our own reasoning | Sources | own inference | Each item is on the page and is ours | F2a |
| 57 | "Left out" | Sources | supported | Matches the notes' list of what could not be sourced | none |

## What I could not check, and why

- Nothing in scope went unchecked for lack of access.
- Unchanged text was not re-checked, as the scope says. Round 1 covers it.
- Pictures in the sources were not opened. Nothing in the changed text
  rests on one.
- Whether a released version of the Kubernetes library carries the same
  defaults as the master branch was not checked. The ledger says the file
  is the master branch.
