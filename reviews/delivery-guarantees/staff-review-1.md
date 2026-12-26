**Verdict: FAIL**

Staff review, round 1, of `content/decisions/delivery-guarantees.md`. Both
pictures' text and alt text were checked against the body. E1 and E2 were run
in a throwaway PostgreSQL 16 container.

## Errors

**E1. One `handled` table keyed only by message ID silently skips the second effect.**
The page says to give each effect its own consumer, then keys `handled` on
`message_id` alone (and the `calling` row "keyed by the message ID").
Scenario: the "delivered" message has two database effects, a depot count and
loyalty points, in one database. The count consumer inserts `m-17`. The points
consumer runs the same pattern, finds `m-17`, updates nothing, and
acknowledges. Run: `UPDATE 0`, points stayed 0. A text and an email using one
`calling` table fail the same way: the second is never sent.
Smallest fix: say the key is the effect's (consumer's) name plus the message
ID, or that each effect has its own table. Apply it to both `handled` and the
`calling` row, for example `PRIMARY KEY (consumer, message_id)`.

**E2. "Acknowledge afterwards, whether it changed a row or not" loses the count when the row is missing.**
Scenario: there is no `north` row yet (a new depot, or a mistyped name). The
CTE inserts `m-17`, the `UPDATE` matches nothing, the statement commits, and
the consumer acknowledges. After the row is added, a replay of `m-17` also
changes nothing. Run: `delivered` stayed 0. The message is lost for good on the
"at least once" path, with no error.
Smallest fix: state that the `north` row must already exist, and that
otherwise the ID is saved, nothing is counted and no replay can count it. (Or
make the second half an insert-or-add.)

**E3. "Give each effect its own consumer, with its own acknowledgements" loses work on a queue.**
Scenario: a RabbitMQ or SQS user adds an email consumer beside the text
consumer on the same queue. Each has its own acknowledgements, as told. The
queue hands each message to only one of them, so about half the parcels get no
text and half no email.
Smallest fix: "Give each effect its own copy of the messages: its own queue,
or on a log its own consumer group, with its own consumer."

## Gaps

- **Client libraries retry by themselves.** In the `calling` scheme, "nobody
  calls again automatically" is false if the HTTP client or the service's SDK
  retries on a timeout, which many do by default. Say to turn that off for
  this call. The same applies to "do not retry" at most once, where producer
  libraries may retry by default (research W2: Kafka `retries` default).
- **The `calling` age has no clock.** "Left `calling` longer than the call's
  time limit" needs a timestamp set every time a row enters `calling`. Measured
  from insert time, a `refused` row just picked up by the job looks stale, a
  person resends while the job is calling, and the customer gets two.
- **"Clear refusal" is not defined.** A gateway error or a 500 is not one. Say
  it means a reply stating that nothing was sent; all else stays `calling`.
  `refused` retries also need a cap, or a bad phone number is retried for ever
  (the page's own "limit retries").
- **Review of `calling` rows assumes a lookup exists.** A service that takes no
  ID may offer no way to find one call. Say that then the row is left as a
  miss, which is the choice already made.
- **The broker can drop by age.** "Not dropped while the broker keeps it" is
  right, but the hop list says nothing about retention: a consumer down longer
  than the queue's or log's retention, or a dead-letter queue nobody empties in
  time, loses messages. One sentence under "Broker".
- **"Copies on several machines" can be one.** In Kafka, `acks=all` waits for
  the in-sync replicas, which can shrink to one unless `min.insync.replicas`
  is raised (research W2 and W3).
- **At most once is partly a sender's choice.** One message with a
  loss-tolerant effect and a durable effect is sent once, by the durable
  path, which repeats. The loss-tolerant consumer that only acknowledges first
  can then see it twice. Say the first branch's "send without waiting" applies
  when no effect of that message needs repair.
- **"Turn the timer off and save after the work"** is unconditional, but the
  page tells at-most-once consumers to acknowledge before the work. Add "where
  loss matters".

## Notes

- `handled` has no timestamp, so the page's retention rule cannot be applied to
  the table as described. Mention saving the time so old IDs can be removed.
- Self-check 1's answer covers only the first route to at most once; the
  call-with-no-ID route also ends there. "When may you simply send and forget?"
  would match the answer.
- "Count what goes missing" with "send without waiting" needs a way to count,
  such as a running number checked by the receiver.
- "`acks=1` without also setting its repeat protection on": setting it on with
  `acks=1` is a configuration error, not a fix. Say "needs `acks=all`".
- "Record the attempt somewhere that can fail the send before it happens" is
  hard to parse. "Record the attempt before sending, and do not send if that
  fails."
- "432 times 10 minutes" adds little; "at least 3 days, against Azure's 10
  minutes" says it.
