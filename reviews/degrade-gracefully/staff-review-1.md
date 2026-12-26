**Verdict: FAIL**

# Staff review 1: degrade-gracefully (step 52)

Checked the page, both pictures (SVG read as source; no renderer here) and
`research/degrade-gracefully/`. The arithmetic is right (99.97%, 99.7%, about
26, 9 and 18 hours; the three-zone 66% example). The problems are in the rule.

## Errors

### E1. The queue is unreachable for the thing most often queued
Q2 says that if the main action can finish without the answer, use a copy or
leave the part out. Q3 (queue) is reached only if it cannot. A receipt email
is not needed to place an order, so a reader following the questions or the
picture drops it. The table says "Queue and send later".

*Smallest fix:* Q2 outcome: "use a young enough copy, or leave it out; if it
is work you still owe (a receipt), queue it". Same in the SVG box and `desc`,
the short answer and self-check 1.

### E2. A needed value you already hold is never used; Q2's wording is ambiguous
The copy is offered only when the action can finish *without* the answer. A
price or configuration service is down, the order cannot be placed without the
value, and a ten-minute-old copy is in hand: the questions lead to queue or
fail fast. That contradicts the static stability advice further down.

The same gap hits permissions: Q1 says deny and stops, while the table and the
paragraph after the list say to honour unexpired signed passes. A reader using
the picture locks everyone out.

Also, "If yes, use a saved copy if you hold one that is young enough. If not,
leave the part out." reads as if "If not" answers Q2 ("cannot finish"), which
is Q3's case.

*Smallest fix:* Q2: "Can the main action still finish, without it or with a
copy that is young enough? If yes, use the copy, or if you have none, leave
the part out." Q1: "deny, unless you hold proof that is still valid". Match
the SVG.

### E3. "Past the limit, treat the data as missing" is wrong for some held data
Scenario: configuration, a routing table or flag values, with an age limit of
one hour as told. The config service is down for three hours. At hour one the
reader's code discards it and fails every request. The page itself later says
to keep the previous configuration and "do not throw it away because a refresh
failed", and static stability is exactly running on held state.

*Smallest fix:* replace that sentence with: "Past the limit, do what you wrote
down. For a permission or a price that may mean refusing; for configuration it
is often to keep using it and alert." Narrow "Without a limit..." to match.

### E4. "Drop what is too old" discards accepted work silently
Q3 tells the user an order or request is pending. On recovery the reader
follows "drop what is too old" and deletes it. The user was told it was
accepted and never hears again.

*Smallest fix:* "and expire what is too old, telling anyone you told it was
pending".

### E5. A call that timed out is not a call that did not happen
The usual "down" is no reply (the page lists it as a test). A payment provider
charges the card and the reply is lost. Following the table and "fail fast and
say so", the shop says payment is unavailable; the customer pays again another
way and is charged twice. Nothing on the page separates "never sent or
refused" from "outcome unknown".

*Smallest fix:* one sentence by Q3 or under the table: "If you sent a request
that changes something and got no reply, say the outcome is unknown, not that
it failed, and check before trying again" with a link to
[idempotency](idempotency.md) or
[timeouts and retries](timeouts-and-retries.md).

## Gaps

- **A held copy can be a rarely run path too.** "A held copy, or a part left
  out, asks for nothing new" is true of resources, but the code that serves a
  stale copy or hides a panel may also run only on the bad day. Say it needs
  the same testing (the page says so only of queues and replicas).
- **Held copies vanish on restart.** A copy in process memory is gone after a
  deploy, crash or scale-out, and a new server starting during the outage has
  none. Worth one line: do not restart or deploy casually while running on
  held data.
- **Long outages and signed passes.** With one-hour passes, an outage longer
  than an hour ends in everyone being denied, and nobody can sign in anew. The
  page states only the revocation cost. The incidents it cites ran for hours.
- **Stock count.** The row covers display only. A reader may conclude an order
  can proceed with no stock check; say whether overselling is accepted here.

## Notes

- "such as a quota" as a comfort check is broad: a quota that caps paid spend
  is a Q1 "yes". "such as a soft quota" is enough (compare rate-limiting).
- The availability figures for two soft dependencies hold only if degraded
  modes outlast the outage; a copy past its age limit makes the dependency
  hard again. The page's closing caveat could say so.
- The summary and `learned` lines agree with the page; they need no change
  after E1 and E2 beyond the queue wording.
