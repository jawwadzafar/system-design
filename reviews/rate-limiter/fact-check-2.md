# Fact check, round 2: rate-limiter

**Verdict: FAIL**

Checked 2026-12-26. Scope: round 1's unsupported and unverified claims and
wording fixes, and claims added or changed since. All round 1 findings are
fixed. One new error: the step 8 table does not match the rule the page now
states.

Count: 30 claims. Supported 16, supported with a wording fix 3, not supported
2, could not verify 0, own inference (holds) 9.

## Must fix

**The step 8 table was measured with a different rule (claims 21, 22).** The
page says a note's wait is counted "from when the call was sent, not from when
the reply arrived". The table's figures come out only when it is counted from
the reply. I re-ran the brief's case both ways with the page's script, on
`redis:7` containers, now stopped:

| Added delay | Page | Counted from reply (my run) | Counted from send, as written (two sessions) |
|---|---|---|---|
| None | about 1,200 | 1,190 to 1,230 | 1,210 to 1,320 |
| 1 ms | about 2,400 | 2,350 to 2,490 | 2,290 to 2,900 |
| 5 ms | 3,200 to 3,400 | 3,260 to 3,380 | **6,250 to 7,020** |
| 10 ms | 3,500 to 3,800 | 3,740 to 3,840 | **10,000 (every arrival)** |

Every run passed 500 or 501. The reason: the wait is at most 10 ms here (a
token every 10 ms). Counted from sending, a note that arrives after 10 ms has
already expired, so it saves nothing. "Expect a few thousand calls, still well
under 10,000" is then false. The writer's harness is not in the repository, so
that it counted from the reply is my inference from the matching figures.

Pick one:

- **Keep the rule.** Replace the two lower rows with about 6,300 to 7,000 and
  10,000, and say: "Once the round trip reaches the time for one token, here
  10 milliseconds, the note has expired when it arrives and saves nothing."
- **Count from the reply** and keep the table. Then "this refuses nothing the
  store would have allowed" must change: memory can refuse for up to the
  reply's travel time after the store would allow.

Record the re-run, with which rule it used, in `code-run-1.md` or a new run.

## Claims

S = supported, W = supported with a wording fix, N = not supported,
O = own inference.

| # | Claim (short) | Where | V | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Envoy's service counts in fixed windows, no burst setting | Step 2 | S | `cache_key.go`: `(now / divider) * divider`; README rule format has no burst | |
| 2 | About 150 bytes a key, about 60 MB | Step 4 | S | `code-run-1.md` 149; round 1 runs agree | |
| 3 | Nested matches and a shadow mode | Step 5 | S | README, nested descriptors and `shadow_mode` | |
| 4 | Shadow on every request: 40,000, about 60% of the lower figure | Step 5 | S | 40,000 / 64,000 | |
| 5 | Share for new rules; `old_rate`, `old_burst`; keep the name | Step 5 | O | Holds, in the ledger | |
| 6 | File delivery; clients keep rules; shipped defaults refuse the text route | Step 5 | O | Holds | |
| 7 | 99th percentile network latency 10 to 20 ms, one cloud | Step 6 | S | "P99 network latency of 10ms-20ms in one of the cloud providers" | |
| 8 | Store errors treated as silence; any `deny` refuses | Step 6 | O | Holds | |
| 9 | Client backstop burst at least 1; few servers get few tenths | Step 6 | O | Holds | |
| 10 | README: about 15 minutes; long separate I/O timeout; TCP user timeout; readiness; no restart | Step 6 | S | "Request Deadlines" and failover sections | |
| 11 | A Redis-dependent readiness check can remove every process | Step 6 | O | Now labelled | |
| 12 | Commands already sent still run and count | Step 6 | S | README, "always executed, and counted" | |
| 13 | Sentinel or a managed service; run several Sentinels | Step 6 | W | Redis Sentinel docs: "at least three Sentinel instances"; with two, a lost box blocks failover | "Run at least three Sentinels" |
| 14 | Drop notes on rule change, takeover, map change, cleared bucket | Step 8 | O | Holds | |
| 15 | 1 a second is 86,400 a day; add a daily cap | Step 1 | S | Arithmetic | |
| 16 | Wait counted from sending; refuses nothing the store would allow | Step 8 | O | Holds, apart from under 1 ms of rounding up (`math.ceil`). See claims 21, 22 | |
| 17 | Envoy's service can cache keys over limit | Step 8 | S | README, "Local Cache" | |
| 18 | 500 calls a second is the floor, with nothing in flight | Step 8 | S | 4 x 100 refused plus 100 admitted | |
| 19 | Test setup; 499 to 501 passed against 500 allowed | Step 8 | S | Re-run: 500 or 501 | |
| 20 | Table rows: none 1,200, 1 ms 2,400 | Step 8 | S | Re-run, within timing noise | |
| 21 | Table rows: 5 ms 3,200 to 3,400, 10 ms 3,500 to 3,800 | Step 8 | N | See must fix | |
| 22 | "A few thousand calls, still well under 10,000" | Step 8 | N | See must fix | |
| 23 | Both drawings and alt text | Drawing | W | One-check says "Known to be empty?" and "empty", but a note can cover a bucket with tokens left (cost 10, 2 left). The whole-design alt text lists refusal notes, which the drawing does not show. Read as SVG source, not rendered | "Refusal remembered?" and "not enough"; add "and refusal notes" to the box or drop it from the alt text |
| 24 | Code and rules on the path can refuse or stop large shares | Incidents | S | The GitHub and Google cases | |
| 25 | GitHub: invalid configuration, 100% of requests, most Copilot features, about 25 minutes | Incidents | S | September 2025 report | |
| 26 | Grab: log, decisions, local memory; 200 ms in internal benchmarks, 2018 | Going deeper | S | Post dated 10 Aug 2018 | |
| 27 | Old note can wrongly refuse after a map change; 1,000 servers, 100 times | Going deeper | O | Holds | |
| 28 | After a takeover, each cause grants about a burst | Check yourself | O | Holds | |
| 29 | Ledger's "own reasoning" and source rows | Sources | W | Sentinel statements have no source row and are not listed as ours | See below |
| 30 | External links | Sources | S | All answered 200 | |

## Ledger findings

- Add a row for [Redis Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/):
  partial read, checked in review 2026-12-26 (deployment count, quorum and
  majority, asynchronous replication). Today claim 13 names no source.
- Other added rows and uses match what the sources say.
- The "our tests" entry rests on harnesses that are not recorded. The must fix
  above shows why the refusal one should be.

## Links

All external links resolve. Internal links point to existing files.

## Not checked

- Claims round 1 passed and that have not changed, including the throughput
  figures (round 1 could not reproduce them exactly; they are labelled and on
  the safe side).
- Memory was not re-measured this round.
- The drawings were not rendered.
- `scripts/check-content.py` was not run this round.
