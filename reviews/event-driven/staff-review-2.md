**Verdict: FAIL**

Staff review 2 of `content/decisions/event-driven.md`, 2026-12-26. Re-read the
page and checked the picture source and its `desc` (not rendered). The four
errors from review 1 are fixed. One new error is in the replay advice, and it
comes from wording I proposed.

## Errors from review 1

- **E1, routing: fixed.** Refusal and undo are asked first, then the answer or
  the sender's job. Short answer, summary, section headings, picture, `desc`
  and self-checks 1 and 2 agree, and the coordinator is now reachable.
- **E2, watching for unseen events: fixed.** Invoicing now compares with the
  tracker's delivered parcels.
- **E3, replay defence: fixed** for both cases (rebuild that skipped
  everything; new sender replaying old events). Self-check 3 is fixed too. But
  see E5.
- **E4, old fields: fixed.**

## New error

### E5. "Rewind only the view, clearing its data" can destroy the view

Nothing says to check first that the events are still there. Scenario: a depot
count is wrong. The reader clears the view and its handled IDs and rewinds. The
log keeps 7 days (the Kafka default quoted in the queues and logs block), so
the view comes back with one week of a year's counts. On a queue there is
nothing to rewind and it stays empty. The data was deleted before anyone could
see this. The page itself says a new consumer "may not receive older events".

Smallest fix, before "Rewind only the view": "Rebuild only if the log still
holds every event the view was built from; otherwise load it from the sender."

## Gaps

- **"Start a new sending consumer from now"** is right for a new effect, wrong
  for a replacement. A renamed or rewritten invoicing consumer started "from
  now" skips whatever arrived since the old one stopped. Add: "A replacement
  takes over the old one's name, place and handled IDs." (Also from my wording.)
- **"Repeats still apply"** was narrowed to "must not change the outside world
  a second time". A redelivered event must not count twice in your own view
  either. Restore "must not take effect a second time".
- **"Can a step refuse"** read alone catches any single call that can say no,
  such as one address check, and gives it a coordinator and a saved record.
  Say "In a flow of several changes, can a step refuse ...", as the booking
  example implies.

## Note

- "Keep the sender's record of handled messages": on this page "the sender" is
  the publisher. Write "the sending consumer's record".

## Gaps and notes from review 1

Closed: older fetch, number check, first load, personal data, "steps have an
order", all or nothing, loops, the table row, trace ID, correction number.
