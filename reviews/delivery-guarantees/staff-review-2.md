**Verdict: PASS**

Staff review, round 2, of the revised `content/decisions/delivery-guarantees.md`.
No error stands.

## The errors from round 1

- **E1, one key for two effects: fixed.** `handled` is keyed on
  `(consumer, message_id)` and the `calling` row on consumer name and message
  ID. The page's SQL, extracted and run on PostgreSQL 16: the same message ID
  under a second consumer name counted.
- **E2, missing `depot` row lost the count: fixed.** The statement now inserts
  or adds. Starting with no row: first run 1, repeat still 1, second consumer
  name 2. The prose matches.
- **E3, two consumers on one queue: fixed.** Each effect now gets its own queue
  or consumer group, and the page says what sharing one queue does.

## Gaps from round 1

All are addressed in the text: library retries, the time a row entered
`calling`, "clear refusal", the retry cap, no lookup, retention, minimum
copies, at most once beside a durable effect, and "where a loss matters".

## Changed text

No new error found. Two notes, neither blocking:

- "Keep messages longer than a consumer may be down, or a dead-letter queue
  unread" is hard to parse. Suggest: "Keep messages, dead letters included, for
  longer than a consumer may be down or a person may take to look."
- "If you did, the producer refuses to start" means "if you turned it on".

Not checked here: the added source facts (Stripe's 15 and 30 days, Jepsen's
`auto.offset.reset` point, DoorDash's proxy retries) are the fact checker's.
