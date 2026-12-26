**Verdict: PASS**

# Fact-check, round 2: delivery-guarantees

Checked 2026-12-26. Scope: the round 1 failures, unverified claim and wording
fixes, plus claims added or changed since, including those answering the staff
review. All external links were fetched again. Unchanged claims passed in
round 1 and were not rechecked.

32 claims: 22 supported, 3 supported with a wording fix, 0 not supported,
1 could not verify, 6 own inference that holds.

## Wording fixes (do not block)

1. **Claim 3, DoorDash.** "Not of other data" goes slightly further than the
   passage read. Wang said the acknowledge-later proxy mode, which can lose a
   little, was built purely for analytics data. Say: "accepting a small loss of
   analytics events, in a mode built only for them (their sending proxy still
   retried)".
2. **Claim 31, self-check 3.** The steps acknowledge before calling, so a
   message returns after a call only if the acknowledgement was lost or never
   took effect. Say: "calls a service that takes no ID, and crashes. The
   acknowledgement was lost, so the message returns."
3. **Claim 19, Stripe table row.** The three days are for live mode. Add "in
   live mode".

## Claims

S = supported, W = wording fix, U = could not verify, O = own inference, holds.

| # | Claim (short) | Where | V | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | No effect needs repair: send without waiting, library retries off | Q1 | O | Holds; producer retries are on by default (Kafka producer configs) | |
| 2 | Count losses by numbering messages | Q1 | O | Holds | |
| 3 | Wang, 2022: small loss of analytics events, proxy retried, not other data | Q1 | W | InfoQ transcript (QCon Plus, November 2022): under 0.1% loss acceptable; proxy retries on the client's behalf; Q&A limits the lossy mode to analytics | Fix 1 |
| 4 | Each effect gets its own queue or consumer group; one queue shares messages | Three questions | S | Queues-and-logs page; standard queue and group behaviour | |
| 5 | Confirmation waits for several copies; set the minimum | Hops | S | Kafka Design: `min.insync.replicas` | |
| 6 | Retention, dead letters included, outlasts outages and review | Hops | O | Holds | |
| 7 | SQL: key `(consumer, message_id)`; inserts or adds the depot row | SQL | S | Read of the statement; missing-row case now handled | |
| 8 | Saved-at time so old IDs can be removed | SQL | O | Holds; the shown `INSERT` needs a column default | |
| 9 | PostgreSQL 16 run: repeat, second name, killed session, two copies | SQL | U | Matches the research run log; staff review 2 reports repeating the repeat and second-name cases. I did not run it. Labelled on the page as the project's run | Keep |
| 10 | Row holds consumer, ID, text, state, time, attempts | No-ID call | O | Holds | |
| 11 | Library retries off; "clear refusal" means nothing was sent | No-ID call | S | Definition; holds | |
| 12 | Crash after step 1 and before step 4 commits leaves `calling` (round 1 must-fix 1) | No-ID call | S | Now correct | |
| 13 | Capped `refused` retries with a conditional update; review with margin; else miss | No-ID call | O | Holds; update tested per run log | |
| 14 | At most once for automatic calls | No-ID call | S | Round 1 fix applied | |
| 15 | Save after work "where a loss matters" | Rough numbers | S | Condition added | |
| 16 | Stripe: manual resend 15 days (Dashboard), 30 days (command line) | Rough numbers | S | Stripe Webhooks, "Manual retries": after event creation | |
| 17 | Remember IDs at least 30 days if anyone may resend | Rough numbers | S | Follows from 16 | |
| 18 | The first two rows do not catch a consumer crash after work | Rough numbers | S | Both act on sends | |
| 19 | Stripe retries up to 3 days | Table | W | Same page: live mode | Fix 3 |
| 20 | Lambda: two retries "when your function returns an error" | How it fails | S | Lambda async error page. Round 1 fix applied | |
| 21 | At-least-once promise ended and the event is gone (round 1 must-fix 2) | How it fails | S | Same page; correct by the page's definitions | |
| 22 | NATS: one run, simulated power failures, 131,418 of 930,005, the lost ones confirmed | How it fails | S | Jepsen NATS 2.12.1, section 3.4: acknowledged writes lost; the example's figures | |
| 23 | Confluent 2017: 1 KB, 100 ms, 3% and 20% against the stated baselines | Going deeper | S | Narkhede post: in-order, one in flight; `acks=1`, unordered; first release | |
| 24 | Jepsen 2024 disputes at least once by default | Going deeper | S | Bufstream report, recommendations: calls the claim apparently untrue (addressed to Confluent's wording); section 2 says it of Kafka's defaults | |
| 25 | First reason: no saved position starts at newest (`auto.offset.reset=latest`) | Going deeper | S | Same; Kafka consumer configs | |
| 26 | Auto-commit loss may depend on client and processing; left open | Going deeper | S | Report update of 2024-11-13: claims removed, more research warranted | |
| 27 | `acks=1` with protection never set switches it off without error | Going deeper | S | Producer configs, `acks` and `enable.idempotence` | |
| 28 | If protection was turned on, the producer refuses to start | Going deeper | S | Same: `ConfigException` | |
| 29 | It needs `acks=all` | Going deeper | S | Same | |
| 30 | Summary, short answer and question diagram agree with the revised body | Top, SVG | S | Compared | |
| 31 | Self-check 3: message returns after the call | Check yourself | W | Steps 2 and 3 | Fix 2 |
| 32 | Ledger: we ran the SQL and only the `calling` insert and `refused` update | Sources | S | Research run log, revision 1 | |

## Ledger findings

- The Stripe row (partial read, retries and duplicates, manual resend) is
  consistent with the research log's `partial read` for W27. The log does not
  record the 15 and 30 day resend limits. I read them on the Stripe page today,
  so the page is right; the notes are incomplete.
- DoorDash, Jepsen (NATS and Bufstream), Kafka and Confluent access levels
  match the log. Nothing checked rests on model memory or a secondary summary.
- No copied text of note; vendor figures are labelled.

## Link findings

All external links returned 200. The internal links resolve to files, and both
images exist.

## Not checked

- The PostgreSQL run and `calling` tests: I only download and read.
- Videos and slides: not watched; transcripts only.
- Claims unchanged since round 1.
