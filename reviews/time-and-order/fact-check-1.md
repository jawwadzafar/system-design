# Fact check 1: `time-and-order`

Page: `content/blocks/time-and-order.md` ("Why can machines not agree on the time?"),
the draft with `status: in-review`. Checked 2026-12-25.

**Verdict: FAIL**

One statement is `not supported`, and it is in the ledger. The "Our own reasoning"
list says the numbers in the second picture were not taken from a source. They follow
the worked example on slide 68 of Kleppmann's notes, with one event added and one
removed. A one-bullet fix is given below. Nothing else blocks: every link resolves,
the access levels match the research log, the arithmetic holds, and the incident, the
defaults and the quotations hold against the sources.

Every source in the ledger was downloaded again for this check with a plain request
under the tool's default client name, and read as text. Each host's robots file was
read first. None refuses the paths used.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 71 |
| supported with a wording fix | 9 |
| not supported | 1 |
| could not verify | 3 |
| own inference (labelled or plainly framed, reasoning holds) | 11 |
| Total | 95 |

## The points the writer asked about

- **The 3 ms NTP example: holds.** Redone with a true offset of o between the clocks.
  The client's estimate, by the formula on slide 55, is
  ((8 + o) + (o − 2)) ÷ 2 = o + 3. The error is 3 ms, which is (8 − 2) ÷ 2. The worst
  case for a 10 ms round trip is 10 out and 0 back, an error of 5 ms, which is the
  half of the round trip that chrony's FAQ gives.
- **The vector clocks (2, 0, 0), (0, 1, 0), (2, 2, 0): hold.** A's two events give
  (1, 0, 0) and (2, 0, 0). B's first event is (0, 1, 0). On receipt B takes the larger
  of each pair, (2, 1, 0), then raises its own entry: (2, 2, 0). The first two are each
  larger somewhere. (2, 0, 0) is less than or equal to (2, 2, 0) in every entry and
  differs, so A's send came first.
- **The Scylla paraphrase: needs a wording fix (fix C).** Jepsen's sentence is about
  the consistency level of the operations, read or write, and is stated as a
  consequence of the timestamp rule, in the present tense. "Each write" narrows it and
  "did not" turns it into a test result.
- **The commit-wait wording: holds.** The paper's rule is that clients cannot see a
  transaction's data until its timestamp has definitely passed, and its invariant is
  that a transaction starting after another's commit gets the larger timestamp. The
  expected wait is "at least" twice the average bound, as the page says.
- **"Low tens of microseconds" for AWS: holds.** The post says "low double-digit
  microsecond range", as a design aim, on supported instances.
- **The "Our own reasoning" list: one bullet fails (fix A)**, the rest hold. One
  own inference on the page is missing from the list and overstated (fix B).

## The fix that blocks a pass

Each replacement here and below is no longer than what it replaces.

**A. Claim 92, the fourth "Our own reasoning" bullet.** Replace

> - The numbers in the second picture, and the same events written as vector
>   clocks. The rules are Lamport's and Kleppmann's.

with

> - B's first event in the second picture, and the vector clocks. The rest
>   follows an example in Kleppmann's notes.

Reason: slide 68 of the notes, in its text layer, has A's events 1 and 2 with the
second sending a message that carries 2; B's events 3 and 4 with the second sending a
message that carries 4; and C's events 1 and 5. The page's picture has the same three
machines, the same two messages, the same carried numbers and the same 1 and 5 on C.
It differs by one added event on B and one dropped event on A. That is an adaptation
of a source's example, and the list says it was not taken from a source. Crediting it
is enough: the Dynamo example on the same page is credited and redrawn in the same way.

The caption should say the same. Replace

> *Lamport's counters on three machines. Illustrative; our own drawing.*

with

> *Counters, after Kleppmann's example. Illustrative; our own drawing.*

## Wording fixes (do not block)

**B. Claim 40, "What it costs".** Replace

> A time-of-day timestamp** is wrong whenever the clocks disagree by more than the gap between the events.

with

> A time-of-day timestamp** can mislead once the clocks differ by more than the gap between the events.

Reason: the order comes out wrong only when the later event is on the machine whose
clock is behind. When that machine's clock is ahead, the order is right. This is our
own inference and is not in the list.

**C. Claim 65, the Scylla test.** Replace

> Asking more replicas to confirm each write did not prevent it.

with

> Waiting for most or all replicas does not prevent it.

Reason: the source says choosing a stricter consistency level "does nothing to
prevent it", and gives that as a property of the timestamp rule.

**D. Claim 7, "In plain words".** Replace

> says those clocks are rarely in step and there is no absolute time to check them against.

with

> says they are rarely exactly in step, with no absolute time to check them against.

Reason: the article says a clock is rarely "perfectly in sync" with the others.
Without "exactly" the page claims more than the article does.

**E. Claim 19, the NTP estimate.** Replace

> and the notes say the network gives no way to tell.

with

> and the notes say most networks give no sign of it.

Reason: the notes say "most networks".

**F. Claim 23, the step threshold.** Replace

> In Kleppmann's account of the reference NTP daemon the line between them is 125 ms.

with

> In Kleppmann's account of the NTP client the line between them is 125 ms.

Reason: the notes speak of "the NTP client" and its defaults. They do not name the
reference daemon.

**G. Claim 45, Dynamo's truncation.** Replace

> Dynamo drops the oldest entry once a list passes a threshold, for which its paper suggests 10.

with

> Dynamo drops the oldest entry once a list reaches a threshold; its paper suggests 10.

Reason: the paper says the pair is removed when the count "reaches" the threshold.

**H. Claim 50, the table row for the public internet.** Replace

> Tens of milliseconds; 100 ms or more with uneven routes and congestion

with

> Tens of milliseconds; at times 100 ms or more on uneven or busy routes

Reason: the paper says such errors happen "occasionally". The condition was dropped.

**I. Claim 51, the table row for one company.** Replace

> Facebook's own fleet, 2020

with

> Facebook's own tests, 2020

Reason: the post gives the 10 ms figure as the result of "our testing", and the
chrony figure as a daemon's estimate on one host. Neither is a fleet-wide measurement.

**J. Claim 70, the suspended virtual machine.** Replace

> For a short period its clock is stale, and a client could read stale data.

with

> Briefly its clock is behind, and a client could be given out-of-date data.

Reason: this also removes a run that follows the documentation's wording. The
documentation calls the case "very rare"; the page's "describes one case" is close
enough.

**K. Claim 82, the description of Riak.** Replace

> Riak, a Dynamo-style database, recommends

with

> Riak, another database, recommends

Reason: nothing in the passage the ledger records says Riak is modelled on Dynamo.
The recommendation itself is supported.

**L. Claim 72, optional.** Replace

> The next two designs take the second route.

with

> The next two designs use physical clocks.

and in the sixth "Our own reasoning" bullet replace "take his second route" with "use
physical clocks". Reason: Lamport's second cure is physical clocks synchronised
tightly enough to keep the outside order. Spanner's clock does that. A hybrid clock
uses physical time but does not by itself keep that order, and Cockroach Labs'
article says so of its own database. The bullet already limits the link to Spanner,
so this is a tightening, not an error.

## Runs of words that follow a source closely

None is long, and none is a copied passage. Each has a replacement in our own words.

| Where | On the page | Source | Replace with |
|---|---|---|---|
| Quartz drifts | The rate at which a clock runs fast or slow is its **drift**, measured in parts per million (ppm). | Kleppmann's notes, text under slide 44 and slide 45 | How quickly a clock gains or loses time is its **drift**, counted in parts per million (ppm). |
| What it costs | the list can take more space than the data. | Kleppmann's notes, text under slide 95 | the list can grow bigger than the data. |
| In plain words | If A's clock is slightly ahead, | Kleppmann's notes, text above slide 61 | If A's clock is a little fast, |
| Rough numbers | Generally within 10 ms with one daemon; | Facebook's post | Mostly within 10 ms with one daemon; |
| Two clocks | it counts from an unspecified point in the past, | The manual page, itself quoting POSIX | it counts from a start that is left undefined, |
| Happened before | a is the sending of a message and b is its receipt. | Lamport, the definition | a is a message being sent and b is its arrival. |
| Going deeper | CockroachDB sometimes retries reads instead. | Cockroach Labs' article | CockroachDB instead reruns some reads. |
| Going deeper | returns an interval guaranteed to contain the true time. | Spanner paper, section 3 | returns a range it guarantees the true time lies in. |
| What it costs | and that it had not surfaced in production. | Dynamo paper, section 4.4 | and that production had not yet shown it. |

The two marked quotations, from Lamport and from Cox, are exact and under 25 words.

## Claims

"Notes" means Kleppmann's lecture notes. Slide numbers are those printed in the PDF.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Each machine counts its own crystal and is corrected over the network; wrong by milliseconds, sometimes far more | Short version, summary | supported | Notes, slides 44, 52 and 54 ("a few milliseconds in good network conditions, but can be much worse") | |
| 2 | A later timestamp from another machine does not prove a later event | Short version | supported | Notes, slide 61 | |
| 3 | Before means same machine or a chain of messages; counters keep that order with no clock | Short version | supported | Lamport, the definition and the logical clocks section. Wording is ours and listed | |
| 4 | Link to the networks page; delay has no upper bound | Before you read | supported | The file exists and says delay has no bound | |
| 5 | Link to the replication page; keeping the later timestamp discards the other | Before you read | supported | The file exists and gives that way out of a conflict | |
| 6 | Durations and order are both among Kleppmann's uses of time | In plain words | supported | Notes, slide 43: timeouts, measurements, time-limited data, order across nodes | |
| 7 | Cockroach Labs: own clock device, rarely in step, no absolute time | In plain words | supported with a wording fix | The article's opening section: rarely "perfectly in sync" | D |
| 8 | The reply stamped before its question, from Kleppmann | In plain words | supported | Notes, text above slide 61 and the slide | |
| 9 | 5 ms fast, 1 ms messages, stamps 105 and 102 | Picture 1, alt text | own inference | Labelled and listed. True 100 stamped 105; arrives 101; reply at true 102 stamped 102. The drawing's labels match | |
| 10 | Lamport quotation | In plain words | supported | The paper's abstract, word for word | |
| 11 | Time-of-day clock on Linux: seconds since 1970 UTC, can be set, jumps | Two clocks | supported | Manual page, the realtime clock: settable, "affected by discontinuous jumps". "Forwards or backwards" is on slide 59 of the notes | |
| 12 | Monotonic clock: cannot be set, unspecified start, readings never go backwards | Two clocks | supported | Manual page, the monotonic clock | |
| 13 | Its value means nothing alone and cannot be compared between machines | Two clocks | supported | Notes, text above slide 58 | |
| 14 | Cox, January 2017, and the quotation | Two clocks | supported | The document's header and its section on computer clocks, word for word | |
| 15 | Quartz; crystals differ from the factory; rate changes with temperature | Quartz drifts | supported | Notes, slide 44 and the text under it | |
| 16 | Drift in ppm; 1 ppm is a microsecond a second | Quartz drifts | supported | Notes, slide 45 | |
| 17 | A daemon asks a server with a better clock by NTP; four readings | Quartz drifts | supported | Notes, slides 52 and 55 and the text above slide 55 | |
| 18 | Round trip = (t4 − t1) − (t3 − t2) | Quartz drifts | supported | Notes, slide 55 | |
| 19 | Half each way; the network gives no way to tell | Quartz drifts | supported with a wording fix | Notes, text above slide 55: "most networks" | E |
| 20 | 8 ms out, 2 ms back, 3 ms wrong | Quartz drifts | own inference | Labelled in the list. Redone above; holds | |
| 21 | chrony's FAQ: the worst case is half the round trip | Quartz drifts | supported | FAQ, the answer on how accurate the system clock is | |
| 22 | Slewing and stepping; stepping is when the clock jumps | Quartz drifts | supported | Notes, text above slide 56 | |
| 23 | The line is 125 ms in Kleppmann's account of the reference daemon | Quartz drifts | supported with a wording fix | Notes, slide 56. The notes say "NTP client" | F |
| 24 | Above 1,000 seconds the daemon does nothing | Quartz drifts | supported | Notes, slide 56 | |
| 25 | Last write wins; Cassandra stamps from the client's clock, else the coordinator's | A later timestamp | supported | Cassandra documentation, data versioning | |
| 26 | Two different ways the rule loses data | A later timestamp | own inference | Listed. First case: notes, slide 95. Second follows from slide 61 and is what Jepsen's test shows | |
| 27 | Happened before in three cases | Happened before | supported | Lamport, the definition; notes, slide 62 | |
| 28 | Concurrent; not "at the same time"; no chain of messages; the order is partial | Happened before | supported | Notes, text above slide 62; Lamport, the partial ordering | |
| 29 | A logical clock counts events; the three counter rules | A counter on every message | supported | Notes, slides 65 to 67 | |
| 30 | Counter values 1, 2; 1, 3, 4; 1, 5 | Picture 2, alt text | supported | Redone with the rules: max(1, 2) + 1 = 3 and max(1, 4) + 1 = 5. The drawing's labels match. See claim 92 for where the example comes from | |
| 31 | Before implies a lower number; the reverse fails; a lower number proves only "not after" | A counter on every message | supported | Notes, slide 67 and the text under it | |
| 32 | Ties broken by machine name give one order that never contradicts happened-before; concurrent events land arbitrarily | A counter on every message | supported | Notes, slide 68 and text; Lamport, ordering the events totally | |
| 33 | Vector clock: own entry raised, whole list attached, larger of each pair on receipt | One counter per machine | supported | Notes, slide 70 and the text above it | |
| 34 | Comparing two lists | One counter per machine | supported | Notes, slide 72 and the text under it | |
| 35 | (2, 0, 0), (0, 1, 0), (2, 2, 0) | One counter per machine | own inference | Listed. Redone above; holds | |
| 36 | Dynamo attaches such a list to every version; 2007 paper | One counter per machine | supported | Dynamo paper, section 4.4 | |
| 37 | The five versions of the example | Mermaid diagram | supported | Dynamo paper, section 4.4, in the text; its figure was not seen | |
| 38 | Both kept and returned; the client merges and writes | One counter per machine | supported | Dynamo paper, section 4.4 | |
| 39 | The list detects the conflict and does not resolve it | One counter per machine | own inference | Listed; follows from claim 38 | |
| 40 | A time-of-day timestamp is wrong whenever the clocks disagree by more than the gap | What it costs | supported with a wording fix | Our own inference, not in the list, and overstated | B |
| 41 | Under last write wins the loss is silent | What it costs | supported | Jepsen on Scylla, section 3.1 ("silently") | |
| 42 | The 2014 paper's first objection to logical clocks | What it costs | supported | Section 1 of the report. Its year is in its report number and in the notes' reference list | |
| 43 | A Lamport counter cannot tell concurrent from ordered and rides on every message | What it costs | supported | Notes, text above slide 69 and slide 67 | |
| 44 | Every client or node needs an entry; the list can exceed the data | What it costs | supported | Notes, text under slide 95 | |
| 45 | Dynamo drops the oldest entry past a threshold; the paper suggests 10 | What it costs | supported with a wording fix | Dynamo paper, section 4.4: "reaches a threshold (say 10)" | G |
| 46 | Ancestry can become undecidable; not seen in production | What it costs | supported | Dynamo paper, section 4.4 | |
| 47 | Somebody must merge concurrent versions; a later page on ordering | What it costs | supported | Notes, text under slide 95. The topic map has that page | |
| 48 | A clock with a stated error costs infrastructure and a wait or a retry | What it costs | supported | Spanner paper, section 3; Cockroach Labs' article | |
| 49 | Typical drift under 100 ppm; more in some virtual machines; a rule of thumb | Rough numbers | supported | chrony's FAQ, the paragraph on the drift limit | |
| 50 | NTP over the public internet | Rough numbers | supported with a wording fix | The 2014 report, section 1: "occasionally" | H |
| 51 | Within 10 ms with one daemon; hundreds of microseconds with chrony; Facebook's fleet, 2020 | Rough numbers | supported with a wording fix | The post: "our testing", and one daemon's estimated error | I |
| 52 | AWS: designed for the low tens of microseconds, 2023, on supported machine types | Rough numbers | supported | The post's first paragraph | |
| 53 | Spanner's bound: about 1 to 7 ms, 4 ms on average, in production | Rough numbers | supported | Spanner paper, section 3. The paper says the average is 4 ms "most of the time" | |
| 54 | 100 ppm is 8.64 seconds a day | Rough numbers | own inference | Labelled. 0.0001 × 86,400 = 8.64 | |
| 55 | Ten writes in 10 ms | Rough numbers | own inference | Listed. 1,000 × 0.01 = 10 | |
| 56 | No measured spread of drift and no production account of loss was found | Rough numbers | own inference | A statement about our search. It matches the research log | |
| 57 | UTC gains a leap second to follow the Earth's rotation | How it fails | supported | Notes, text above slide 49 | |
| 58 | Cox: most systems set the clock back to repeat a second | How it fails | supported | The document says "most computers" | |
| 59 | Cloudflare, 1 January 2017: Go, two readings subtracted, the clock went back, negative durations, a function that fails on a negative value | How it fails | supported | The post, its account of the root cause | |
| 60 | About 0.2% of DNS queries at the peak | How it fails | supported | The post, second paragraph | |
| 61 | Use the monotonic clock; else check for a negative difference | How it fails | supported | Notes, slide 58; the post's advice | |
| 62 | Google has smeared since 2008; clocks run slightly slow for hours | How it fails | supported | Google's smear page | |
| 63 | CockroachDB requires sources that smear the same way | How it fails | supported | Operational FAQs, the considerations under clock synchronisation | |
| 64 | Jepsen on Scylla, 2020: acknowledged writes lost; one second of skew enough | How it fails | supported | The analysis, section 3.1, dated December 2020 | |
| 65 | Asking more replicas to confirm each write did not prevent it | How it fails | supported with a wording fix | Section 3.1 | C |
| 66 | A hostile test shows possibility, not frequency | How it fails | own inference | Plainly framed; holds | |
| 67 | An offset steady to nanoseconds can still be milliseconds wrong | How it fails | supported | chrony's FAQ, same answer as claim 21 | |
| 68 | A daemon that refused a correction stays wrong; monitor the difference | How it fails | supported | Notes, text above slide 56 and the slide's last line | |
| 69 | A process paused unaware; scheduling and pauses to reclaim memory | How it fails | supported | Notes, slide 36 and the text under it | |
| 70 | A virtual machine suspended, moved and resumed; stale clock; stale reads | How it fails | supported with a wording fix | Operational FAQs. The page follows its wording closely | J |
| 71 | The telephone example and its two cures | Going deeper | supported | Lamport, the section on anomalous behaviour | |
| 72 | The next two designs take the second route | Going deeper | own inference | Listed. Holds for Spanner; loose for a hybrid clock | L, optional |
| 73 | A hybrid timestamp's two parts; respects happened-before; stays near the time of day | Going deeper | supported | The 2014 report, abstract and the algorithm's explanation | |
| 74 | CockroachDB uses one for every transaction | Going deeper | supported | Transaction layer, the section on hybrid logical clocks | |
| 75 | 500 ms default; shutdown at 80% against at least half the others; 400 ms | Going deeper | supported | Operational FAQs and transaction layer. 0.8 × 500 = 400 | |
| 76 | Jepsen 2017: a window of a few seconds | Going deeper | supported | The analysis, its discussion | |
| 77 | TrueTime returns an interval that contains the true time; satellite receivers and atomic clocks | Going deeper | supported | Spanner paper, section 3 | |
| 78 | Spanner waits until the timestamp has definitely passed, so a later transaction gets a later one | Going deeper | supported | Spanner paper, the commit wait rule and its invariant | |
| 79 | Expected wait no less than twice the average bound | Going deeper | supported | Spanner paper, section 4.2.1 | |
| 80 | The wait needs no atomic clock; impractical at NTP-sized error; reads retried | Going deeper | supported | Cockroach Labs' article | |
| 81 | Dynamo offers last write wins and names session data | Going deeper | supported | Dynamo paper, section 6 | |
| 82 | Riak recommends against it; Riak is "Dynamo-style" | Going deeper | could not verify | The recommendation is in the passage read. The description is not | K |
| 83 | Same commands in the same sequence; one failure halts the method; agreement is the next step | Going deeper | supported | Lamport, the state machine passage. The topic map has that step next | |
| 84 | Answer 1 | Check yourself | supported | Follows claims 2 and 3 | |
| 85 | Answer 2: (3, 1, 0) and (2, 1, 2) concurrent; (3, 1, 0) before (3, 2, 0) | Check yourself | own inference | Redone: 3 > 2 in entry one, 0 < 2 in entry three; then 3 ≤ 3, 1 ≤ 2, 0 ≤ 0 | |
| 86 | Answer 3 | Check yourself | supported | Follows claims 59 and 61 | |
| 87 | The notes: chapter 3 and section 4.1, about sixteen pages | Read next | supported | Printed pages 24 to 40 | |
| 88 | Lamport: the first sections hold the whole idea | Read next | supported | The paper | |
| 89 | Cloudflare: 5 minutes | Read next | supported | The post states a 5 minute read | |
| 90 | Cockroach Labs' article | Read next | supported | The article | |
| 91 | Authors, venues and dates in the ledger rows | Sources | supported | Each checked on the source: 1978, 2007, 2012, 2017, 2020, 2022, 2023 as given | |
| 92 | The numbers in the second picture are our own, not from a source | Our own reasoning | not supported | Notes, slide 68, has the same example but for two events | A |
| 93 | The NTP FAQ gives 128 ms where the notes give 125 ms | Closing notes | supported | The FAQ says 128 ms twice | |
| 94 | No company's account of June 2012 and no production report of loss to skew were found | Closing notes | could not verify | An absence cannot be shown. It matches the research log and the page says so | |
| 95 | Sheehy's article could not be opened | Closing notes | could not verify | The refusal is recorded in the research log. It was not retried, by rule. The page says so | |

## Ledger findings

- **Access levels match the research log** for all nineteen rows. No row rests on
  `model memory` or `secondary summary`. No talk or video is implied to have been
  watched; the page says twice that none was.
- **One bullet in "Our own reasoning" is wrong** (claim 92, fix A).
- **One own inference is not in the list** (claim 40). Fix B makes it true. It
  should also be added to the list when the list is next edited.
- **The NTP FAQ has no ledger row.** The closing note names it and uses it only to
  record a disagreement, and the figure is right. No change is needed.
- **Nothing read here raises an access level.** The passages opened are inside the
  ranges the rows already state.
- **Honesty rules.** No copied passage. No invented number: every figure has a
  source or is labelled as ours. Numbers carry their conditions, apart from fixes H
  and I. The one incident is first-party, and the Scylla result is called a test.

## Link findings

All nineteen source links and the four reading links returned the documents the page
says they are. The two CockroachDB documentation links redirect to the documentation
host and arrive at the right pages. The two internal links point to existing pages.
The two drawings exist, and their labels match the alt text.

## What could not be checked, and why

- Pictures inside the sources: the slides' drawings, the Dynamo and Spanner figures
  and the charts in the Facebook and Cloudflare posts. Only text was read. The
  comparison in claim 92 rests on the text layer of slide 68.
- Symbols in the scan of Lamport's paper and the error-bound symbol in the Spanner
  paper did not extract. Those passages were read in context.
- Sheehy's article: the publisher's refusal stands and was not retried.
- The lecture videos: not watched.
- The reading time in the front matter.
