**Verdict: PASS**

Staff review 2 of `content/decisions/push-or-poll.md`, 2026-12-26. Confirms the
fixes to review 1. The flowchart was checked from its SVG source and
coordinates, not rendered.

## Errors from review 1

- E1, SSE reconnect: **fixed**. "SSE resume" now covers the browser's own
  timing, `retry:` or reopening by hand, and stopping for good after a status
  such as 503.
- E2, circular branch: **fixed**. The page says a held connection meets T only
  while nothing is lost, and the 5-minute exposure is stated under the table.
- E3, poll test on streams and sub-second T: **fixed**. Question 3, the short
  answer, alt text, `desc` and self-check 2 agree. See N1 on the box label.
- E4, shared webhook queue: **fixed**. Calls in progress are limited for each
  receiver, and the job is recorded with the change.

Gaps G1 to G6 are all addressed. The new arrow from "Add push, go on" to
question 3 connects, and the taller boxes stay inside the view box.

No new errors in the changed text.

## Notes (none blocks publishing)

- N1. The question 3 box says "(T in seconds, no steady stream)". Half a second
  is also "in seconds". "(T a few s or more," would match the text.
- N2. The text excludes "about a second or less" and otherwise applies the test;
  the alt text requires "several seconds or more". A T of 2 s falls between.
- N3. "SSE resume": if the code closes the stream and opens a new EventSource,
  the new one has no last event ID and sends no `Last-Event-ID`. Only the
  browser's own reconnect does. The read after every reconnect still recovers
  the data, so nobody who follows the page loses anything. One clause would
  stop a reader relying on the header.
- N4. The Sources table now says the Convex postmortem was a full text read;
  both research files say partial. For the fact checker.
