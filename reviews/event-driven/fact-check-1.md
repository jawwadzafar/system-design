# Fact check: event-driven (step 61), round 1

**FAIL**

One claim is not supported (the Segment queue), and the ledger lists as our own
an idea that a cited source states (the trace ID). Both are small to fix.

Counts over 46 claims: 27 supported, 13 supported with a wording fix, 1 not
supported, 1 could not verify, 4 own inference that holds as labelled. Some
reasoning gaps are listed under claims that are otherwise supported.

Every source was fetched again on 2026-12-26.

## Fixes that matter most

1. **Segment (25).** "One queue fed over one hundred destinations" is wrong.
2. **Trace ID (41).** Credit Microsoft and take it out of "Our own reasoning".
3. **Replay (38, 39).** The record of handled messages must survive for
   outside effects but be cleared along with a copy being rebuilt. Name
   Fowler's actual defence: switch off outbound calls during the replay.
4. **Rücker (12, 44).** Say that he co-founded Camunda, a workflow engine
   company. Put his condition on the compaction claim.
5. **"Events are not edited" (34, 43).** Both sources allow rewriting; say
   "should not".

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Not the whole system; call for an answer; publish where others react alone and late; verdict flips when steps depend on each other | Summary, short answer | own inference | Listed as ours; consistent with Microsoft's "might not be suitable" list | none |
| 2 | Start small, from an outbox; add data when asking back hurts; store events as the record only where history is needed | Short answer | supported | Microsoft, both pages; Rücker on event sourcing; default listed as ours | none |
| 3 | Command asks a service to act; event states a fact | In plain words | supported | Rücker, commands and events passage | none |
| 4 | Fowler 2017: an event meant to make the recipient act is a command | In plain words | supported | Fowler, Event Notification, last paragraphs | none |
| 5 | Three meanings: notification, state transfer, sourcing | In plain words, picture 1 | supported | Fowler; he has a fourth heading, CQRS, and the page says "several" | none |
| 6 | Picture 1 and its alt text | Picture | supported | Matches Fowler. Data values are illustrative, labelled "our own drawing". "(never edited)": see 34 | see 34 |
| 7 | If you need the answer, call; if one service must act, send a command | First question, picture 2 | supported with a wording fix | Own rule. It clashes with invoicing: invoicing "must charge", so "must one particular service act?" reads as yes, yet the text publishes an event to it | Word it as "must the sender make one particular service act?" |
| 8 | "Nobody listening" test; invoicing owns the promise and watches for unhandled events | First question | supported with a wording fix | Test is labelled ours. A consumer cannot watch for an event that never reached it | Say it checks against the tracker's records, or that it watches its backlog, which misses lost events |
| 9 | Booking chain of events | Flow | supported | Illustration | none |
| 10 | Microsoft: broker is loose, nothing knows the transaction state; mediator adds control and error handling, coupling, bottleneck | Flow | supported | Style page, "two primary topologies" | none |
| 11 | Rücker: a chain is hard to see and change; a coordinator sending commands gives one place to change the order | Flow | supported | Transcript, on-boarding example and orchestration passage. He also says to balance the two | none |
| 12 | Rücker as a neutral authority for coordinators | Flow, Going deeper, ledger | supported with a wording fix | InfoQ bio and transcript: co-founder of Camunda, a workflow engine maker; he flags this himself | Disclose once where he first appears |
| 13 | Our rule for events against a coordinator; picture 2 | Flow | own inference | Labelled and listed. But the SVG description adds "or cannot be late" for the coordinator, which the text does not say and queued commands do not give | Drop "or cannot be late" from the SVG description |
| 14 | Table: notification, state transfer, sourcing, and what each takes on | How much | supported | Fowler (load, availability, copies); Microsoft (size, consistency, storage and query changes) | none |
| 15 | Fowler and Microsoft "both" say copies can disagree and a bare ID keeps one source of truth | How much | supported with a wording fix | Microsoft says both. Fowler gives copies, receiver complexity, resilience and the fetch; he does not say "disagree" or "one source of truth" | Attribute those two points to Microsoft |
| 16 | A fetch returns the present state | Trap | own inference | Labelled; holds | none |
| 17 | Sourcing is how a service stores data; need not be asynchronous | Sourcing | supported | Fowler, Event-Sourcing section | none |
| 18 | Microsoft: changes storage, concurrency, schema, queries; costly to adopt or leave; use it where needed | Sourcing | supported | Sourcing pattern, "Important" box and "all-or-nothing" passage | none |
| 19 | Rücker advises the same and keeps stored events apart from sent ones | Sourcing | supported | "Go there only if you really need it"; "Events inside out" passage | none |
| 20 | Where the style does not fit: three cases | Sourcing | supported | Style page, "might not be suitable" (softer than "does not fit") | optional: "may not fit" |
| 21 | Fowler: a notification flow may be visible only in the running system | Costs | supported | Event Notification section | none |
| 22 | AWS on Lambda: eventual consistency, variable latency, harder debugging | Costs | supported | Lambda page, trade-offs | none |
| 23 | Others depend on an event's shape; each consumer is more to run | Costs | supported | Microsoft, schema evolution; Rücker says events in circulation are hard to change | none |
| 24 | Segment forwards customer data to other services | Costs | supported | Post, "Why Microservices worked" | none |
| 25 | "One queue fed over one hundred destinations, so retries to one slow destination delayed all" | Costs | **not supported** | The single queue is the launch design. "Over one hundred" is the count when the post was written (2018). Over 50 destinations were added after the split, ending above 140, so the single queue served far fewer than 100 | "One queue fed all its destinations..." and, if wanted, "by the end there were over 140" |
| 26 | A queue and service each fixed it; repos, libraries and operations became unmanageable; back to one service with weaker fault isolation | Costs | supported with a wording fix | Post. The team also built a new delivery system (Centrifuge) to replace the queues; "back to one service" alone suggests the single queue's problem was simply accepted | Add "with a new delivery system in place of the queues" |
| 27 | No trustworthy comparison measurement found | Numbers | could not verify | A statement about our own search; labelled on the page; notes record none found | keep |
| 28 | 50 x 6 = 300; 300 / 50 = 6; fetches fall to zero, six copies | Numbers | supported | Arithmetic redone; inputs marked invented | none |
| 29 | AWS: a function writing to its own trigger queue can loop and run up charges | Loops | supported | Recursive loop detection page | none |
| 30 | Lambda stops a detected loop after about 16 runs, supported services | Loops | supported with a wording fix | Same page: this is the default and can be turned off; it also needs a supported SDK | "By default, Lambda stops..." |
| 31 | Overeem 2021: 25 engineers, at least 35 systems, five challenges | Long use | supported with a wording fix | Abstract and section 2: the 35 is the engineers' combined experience; 19 systems were discussed in detail | "25 engineers with experience of at least 35 systems" |
| 32 | No first-party outage report found; a write and a publish are not covered by one ordinary transaction; outbox | How it fails | supported | Richardson, problem and forces; the search statement matches the notes | none |
| 33 | Wrong scan: publish a correction | How it fails | own inference | Example listed as ours; reasoning holds | none |
| 34 | Microsoft "does not edit events" | How it fails | supported with a wording fix | Sourcing page: never update event data, but in-place migration is allowed as a last resort | "says not to edit events" |
| 35 | Renamed field or grams for kilograms: thousand-fold charge; add, move, remove; keep owner and consumer list | How it fails | supported | Listed as ours; step 14 method matches | none |
| 36 | Drift: number events, compare copies | How it fails | supported | ordering page; comparison listed as ours | none |
| 37 | Fowler: replaying must not resend updates to outside systems | Replay | supported | Fowler, Event Sourcing, "External Updates". His remedy is a gateway that knows it is replaying and holds the call | Add that remedy; it is the defence that protects the real run |
| 38 | Addition: handled-message record reaches back as far as the replay | Replay | supported with a wording fix | Labelled ours. It protects an existing consumer that acts outside. It does not help a consumer with an empty record, and rehearsal does not protect the live replay. If the record is kept while a copy is rebuilt from empty, every event is skipped | Say: keep it for outside effects; reset it with the copy being rebuilt |
| 39 | "A replayed or redelivered event must not change the result a second time" | Going deeper | supported | Microsoft, idempotency requirements. Same condition as 38 | see 38 |
| 40 | Microsoft calls the broker shape highly decoupled; Rücker says chains do not reduce coupling; our reading | Going deeper | supported | Style page; transcript, coupling passage | none |
| 41 | Carry one trace ID into every event and log it (listed as our own) | How it fails, ledger | supported with a wording fix | Microsoft style page, "Observability across decoupled components", says to put a correlation ID in every event. Not ours | Credit Microsoft; remove from the own list; add to its ledger row |
| 42 | Direction of dependency; chosen case by case; a service that must understand all others' events is a warning; commands in disguise | Going deeper | supported with a wording fix | Transcript: direction of dependency; authentication service example; "commands in disguise". The warning and the term are Rücker's but not credited there; "give it an owner and an error path" is ours and unlisted | Credit him for both; add the advice to the own list. He allows that a disguised command "might be ok" |
| 43 | Events are not edited, so old shapes stay; upcaster; snapshots | Going deeper | supported with a wording fix | Sourcing page confirms upcasters and snapshots, and lists in-place rewriting as a last resort; Overeem lists in-place and copy-and-transform | "Events should not be edited..." |
| 44 | Rücker: compacting an event log is hard | Going deeper | supported with a wording fix | He says it was hard in his company's workflow engine | "found it hard in his company's event-sourced engine" |
| 45 | Data privacy is on the study's list; plan erasure; adopt in one corner | Going deeper | supported | Overeem abstract; "one corner" labelled and listed | none |
| 46 | Self-check answers; reading picks (51 minutes is 50:36) | End | supported | Follow from the page; InfoQ shows 50:36. Reading times labelled estimates | none |

## Items listed as our own

- Trace ID is not ours (41).
- The others hold as our reasoning. The "nobody listening" test is close to
  Fowler's remark that the sender does not much care about a response; a nod to
  him would be fair but is not required.
- Unlisted advice of ours: naming a disguised command and giving it an owner
  and error path (42); having every consumer handle a correction.

## Ledger

- Access levels match the notes and none rests on memory or a summary alone.
  No video is implied to have been watched.
- Levels that can be raised, read by the fact checker: Rücker to
  `transcript read` (whole InfoQ transcript); Fowler's event-driven article,
  Microsoft's style page and the Segment post to `full text read` (text only,
  figures not seen).
- Microsoft style page "Used for" should add the correlation ID, and schema
  evolution if claim 23 is meant to rest on it.

## Links

All ten external links returned 200 and point to the named work. The internal
page links resolve to existing files.

## Honesty rules

No copied passages found (six-word overlap check against all ten source texts
matched only titles and one stock phrase). No copied figures. The invented
inputs are labelled. Incidents: Segment is first-party.

## Not checked

- The two SVGs were checked as source text only; no renderer was available, so
  layout was not inspected.
- The claims that no measurement or outage report exists (27, 32) were not
  searched again.
