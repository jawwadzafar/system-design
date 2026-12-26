# Fact check: event-driven (step 61), round 2

**PASS**

No claim is not supported. The one failure from round 1 (the Segment queue) is
fixed, as are the other round 1 fixes, apart from a leftover in the own list
(row 13). Two small wording fixes remain; neither blocks.

Scope: round 1's unsupported, unverifiable and wording-fix claims, and claims
added or changed since. All ten external sources were fetched again on
2026-12-26.

Counts over 24 claims: 15 supported, 2 supported with a wording fix, 0 not
supported, 2 could not verify (both labelled statements about our own search),
5 own inference that holds as labelled.

## Fixes that matter most

1. **Gateway (14).** "Holds the call" can read as "keeps it to send later".
   Fowler's gateway does not pass the call to the outside world during a
   replay. Say "does not pass the call on".
2. **Own list (13).** Take "using the trace ID" out of "Our own reasoning". The
   text already credits Microsoft.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Coordinator first, then call or command, else event; same in summary, headings, picture text, alt text, self-checks 1 and 2 | Summary, short answer, First, Then, picture 2, Check yourself | own inference | Listed as ours; all versions agree. "Or cannot be late" is gone | none |
| 2 | Booking: either step can refuse; coordinator with saved record and undos of step 34; a change never to be seen half done stays in one database | First | supported | cross-service-transactions page: short answer and saga section | none |
| 3 | Rücker co-founded Camunda, which makes a workflow engine | First | supported | InfoQ bio and transcript | none |
| 4 | "Nobody listening" test; invoicing subscribes and compares with delivered parcels | Then | own inference | Listed as ours; a comparison can find a missed event | none |
| 5 | Microsoft adds that copies can disagree and a bare ID keeps one source of truth | How much | supported | Style page, payload options: "multiple systems of record", "single system of record" | none |
| 6 | Table: copies can lag or disagree, personal data included | How much | supported | Same page, eventual consistency; Fowler on lots of copies. The personal data point follows from copying | none |
| 7 | Fetch from a replica or cache can be older; store its version and retry | How much | own inference | Listed under fetch traps; holds | none |
| 8 | New state-transfer consumer starts incomplete; load from sender | How much | own inference | Listed as ours; hedged with "may" | none |
| 9 | Event-driven style "may not fit": three cases | Sourcing | supported | Style page, "might not be suitable when" | none |
| 10 | One Segment queue fed all destinations; per-destination queues fixed it; then one service, a new delivery system, weaker fault isolation | Costs | supported | Post: single queue and head-of-line blocking; over 140 services consolidated; Centrifuge replaced the queues; "Fault isolation is difficult" | none |
| 11 | By default, Lambda stops a detected loop after about 16 runs, supported services | Loops | supported | Recursive loop detection page | none |
| 12 | 25 engineers with experience of at least 35 event-sourced systems; five challenges | Long use | supported | Overeem, abstract and section 3 | none |
| 13 | Microsoft says to put a correlation ID in every event; carry and log a trace ID | How it fails, ledger | supported with a wording fix | Style page, "Observability across decoupled components". Credit and ledger row are in place, but the own list still has "using the trace ID" | Remove it from the own list |
| 14 | Fowler: replay must not resend outside updates; a gateway that knows a replay is running holds the call | Replay | supported with a wording fix | Fowler, "External Updates": the gateway checks replay mode "before passing the external call off to the outside world" | "does not pass the call on" |
| 15 | Replay advice: separate sender and view; keep handled record; rebuild only from a complete log; rewind view and IDs together; new sender starts from now; replacement inherits | Replay | own inference | Listed as "the advice on replay". The record is now kept for the sender and cleared for the view, which closes round 1's gap | none |
| 16 | Correction with a higher version number; Microsoft likewise says not to edit events | How it fails | supported | Sourcing pattern: "you should never update the event data". The correction advice is listed as ours | none |
| 17 | Number events; apply only a higher number in the same write, or only the next for changes | Drift | supported | ordering page, short answer | none |
| 18 | Rücker: choose case by case; a service that must understand all others' events is a warning sign; "commands in disguise" | Going deeper | supported | Transcript: "case-by-case decision"; authentication service example ("distributed monolith", told to him by a colleague); "commands in disguise". Owner and error path are listed as ours | none |
| 19 | Events should not be edited; upcaster; snapshots | Going deeper | supported | Sourcing pattern, versioning and re-creation passages | none |
| 20 | Rücker found compacting the log hard in his company's event-sourced engine | Going deeper | supported | Transcript: "a really hard challenge was to compact the log" (he adds the engine is "not purely event source") | none |
| 21 | A replayed or redelivered event must not take effect twice | Going deeper | supported | Sourcing pattern, idempotency requirements | none |
| 22 | Self-check 3: ways a replay reaches the e-mail sender; new IDs pass the handled record | Check yourself | supported | Follows from the page's replay rules and step 29 | none |
| 23 | No trustworthy comparison measurement found | Numbers | could not verify | Statement about our own search, labelled; not searched again | keep |
| 24 | No first-party outage report found | How it fails | could not verify | Same; matches the research log | keep |

## Ledger

- Honest. The Microsoft style row now lists schema evolution and the correlation
  ID. Nothing rests on memory or a summary alone, and no video is implied to
  have been watched.
- The one leftover is the own list's "using the trace ID" (row 13).
- Round 1's note that some access levels can be raised still stands; optional.

## Links

All ten external links returned 200. The internal page and image links resolve.

## Not checked

- No SVG renderer was available. Picture text and descriptions were read as
  source; layout and arrows were not inspected.
- The two "we found none" statements (23, 24) were not searched again.
- Claims that passed round 1 and have not changed were not rechecked.
