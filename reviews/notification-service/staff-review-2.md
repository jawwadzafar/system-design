**Verdict: FAIL**

# Staff review 2: a notification service

All six errors from review 1 are fixed. One new error is in the rewritten answer
table. I ran both SQL blocks from the revised page on PostgreSQL 16 (30 daily
partitions, 2.9 million sent rows, 5,000 waiting): claim 2.2 ms with no
sequential scan of `sends`, clean-up runs. My container and its volume are
removed.

## Errors from review 1

| Error | Status |
|---|---|
| E1 claim read every partition | Fixed. Matches `request_day` and `id`; both indexes stated; test table said to be unpartitioned. |
| E2 silent provider burns backlog | Fixed. Cannot connect is a retry; lane pauses and probes. See the gap below. |
| E3 retried old message arrives late | Fixed. Version checked in the claim; key scoped by team. |
| E4 one 403 stops the lane | Fixed. Sender mismatch fails one row. |
| E5 SMS shares | Fixed. 30 / 20 / 0 with the assumption stated; self-check 2 takes from normal. |
| E6 outage drain | Fixed. 2,500,000 / 3,306 = 756 s. |

## New error

### E7. An Apple key problem now stops Android sign-in codes

The table row: "Your own credentials are wrong (401, such as FCM
`THIRD_PARTY_AUTH_ERROR`): stop the channel and page". FCM documents that error
as a bad APNs certificate or web push key: it concerns iPhone and web targets
only. Scenario: the APNs key uploaded to Firebase is revoked. Followed
literally, the push channel stops, so Android phones, which still work, get no
codes or alerts until someone fixes Apple.
(https://firebase.google.com/docs/reference/fcm/rest/v1/ErrorCode)

Fix: take the example out of that row, and add "`THIRD_PARTY_AUTH_ERROR`: keep
that row waiting with backoff and page; it affects iPhone and web only". The
expiry then ends rows that never get through.

## Gaps from review 1

| Gap | Status |
|---|---|
| 5 second promise and lost replies | Fixed (step 1, self-check 1) |
| Codes sent by text | Fixed |
| Batching widens the window | Fixed |
| Test is not the intake workload | Fixed; the script matches the stated limits |
| Calls in flight | Fixed: 740, 60, 5 are right |
| Mass security alert | Fixed |

The review 1 notes on Gmail volume, the email feeder, the `UNREGISTERED`
overlap, per-device 429 and partitioning `requests` are all fixed.

## New gap

- **"All but the few probes stay waiting, never sent."** The calls already in
  flight when the lane pauses also get no reply, and non-code ones become
  `unknown`: up to the in-flight cap, several hundred for push. Probes use real
  rows too. Write "all but the calls already in flight and the probes".

## Notes

- `replace_keys` is not partitioned and nothing removes its rows, so it grows
  with every order.
- Intake should look up (team, key) before the version check, or a team's retry
  of an accepted request is "dropped" instead of returning its first result.
  Say too what a team is told when a lower version is dropped.
- Step 9's "1.6 to 1.8 times more" is the batched figure; one row per commit now
  ranges from about 1.4.
