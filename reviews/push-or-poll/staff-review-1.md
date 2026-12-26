**Verdict: FAIL**

Staff review 1 of `content/decisions/push-or-poll.md`, 2026-12-26. Pictures
were checked from their SVG source (no renderer here). The arithmetic in the
table, reconnect example and self-check 1 is correct.

## Errors

### E1. SSE does not reconnect the way the page's defence needs

"SSE resume" says the browser reconnects an SSE stream by itself. Two things
follow that the page does not say, and both hurt a reader who took the SSE
branch.

- The browser reconnects after its own reconnection time. The application's
  "random delay over clients / spare reads" is not applied. Server restarts,
  100,000 EventSource clients return together: the storm the page warns about.
- It does not reconnect after every failure. Per the WHATWG page already cited,
  a response that is not 200 with `text/event-stream` fails the connection for
  good. A load balancer answering 502 or 503 during a deploy leaves those tabs
  silent until reload. With the slow read in the same page code they still get
  data, but no stream.

Smallest fix, in "SSE resume" (same source, `retry` field and "fail the
connection"): "The browser reconnects after a dropped stream on its own timing,
so your random delay does not apply: send a different `retry:` value to each
client, or close the stream and reopen it yourself. After an error status such
as 503 it stops for good, so your code must reopen it."

### E2. "If even that must stay under T, poll" sends the reader in a circle

A reader only holds a connection because question 3 said polling every T is not
affordable. "Catch up without gaps" then says: if a silent loss must also be
noticed within T, poll. That is the option just ruled out, so the branch has no
exit. The worked example is in this state: T is 10 seconds, the slow read is 5
minutes, so a lost message there leaves a client stale for 30 times T. The table
compares polling (always within 10 s) with a stream (within 10 s only when
nothing is lost) without saying so.

Smallest fix: "A held connection meets T only while no message is lost. If a
lost one must also be noticed within T, you have to pay for polling at T." Add
under the table: "with the slow read, a lost message can last 5 minutes."

### E3. The poll test picks polling for streams and sub-second delays

Situation: 20 people share a canvas, cursor positions must show within 100 ms.
Question 3: 20 / 0.1 = 200 requests per second, easily spare, so poll. Question
4, whose own example is cursor movements, is never reached. Polling every 100 ms
cannot give a 100 ms delay when the round trip is added to the interval, and the
client's stream needs further requests on top. "A delay of up to about T" is
only true when T is much longer than a round trip.

Smallest fix, in question 3: "This test is for T of several seconds or more. If
T is about a second or less, or the client sends a steady stream, go to 4."
Match the picture, its `desc`/alt text and the short answer.

### E4. One queue does not stop a slow receiver delaying the rest

"As sender, retry with backoff from a queue, so one slow receiver does not delay
the rest." With one shared queue and a worker pool, a receiver that hangs until
timeout occupies the workers and everyone else waits. The research's own
reasoning list says "queueing outgoing webhooks by receiver"; the page body
dropped "by receiver".

Smallest fix: "from a queue, limiting how many calls each receiver can have
waiting, so one slow receiver does not use all your workers."

## Gaps

- G1. "If the message only says 'parcel 42 changed' ... should the read return
  an older number than announced": such a message announces no number. With a
  lagging replica the client then cannot tell, and stays stale until the slow
  read. Say the hint carries the number.
- G2. The slow timer needs a random offset too. After a mass reconnect over 50 s
  all the 5-minute timers stay bunched in a 50 s window: about 2,000 reads per
  second, all the spare, not 330. "Add a random offset" is said only for polling.
- G3. Heartbeat: ping and pong are offered as the check, but browser code cannot
  send or see them. In a browser the heartbeat must be an ordinary message.
- G4. Question 3 counts only server load. A phone or battery device polling at a
  short T pays in battery and data. One clause would do.
- G5. Self-check 2 asks about a map position stream and, in the polling answer,
  never says how positions are sent (ordinary requests).
- G6. Webhook sender: the page starts at the queue. A crash between committing
  the change and queueing the call loses the webhook. "Add the job in the same
  transaction" with a link to queue-or-log.md covers it.

## Notes

- Picture: "Add push, go on" has no arrow onward to question 3; the only path
  down from question 2 is labelled "no".
- The reconnect spread itself exceeds T (50 s against 10 s). Worth knowing, not
  wrong.
- If the database is restored from backup, version numbers go backwards and
  "only if higher" ignores the truth until the client restarts.
