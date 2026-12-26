# Code run 1: rate-limiter (revision after round 1)

2026-12-26. Redis 7.4.12, image `redis:7`, `--save ''`, throwaway container,
stopped afterwards. The script is the page's, extracted unchanged (this
revision did not edit it). Client: Python asyncio speaking the Redis protocol,
on the same machine.

## Script behaviour

| Case | Result |
|---|---|
| Two buckets, 100/200 and 5/20, cost 1 | `{0, 0}` |
| Cost 11 against burst 10 | `{1, -1}` |
| 2 tokens left, rate 0.001: cost 10, then cost 1 | `{1, 8000000}`, then `{0, 0}` |

The last row is why a remembered refusal must record its cost.

## Memory

400,000 buckets (short key names, two fields, expiry set): `used_memory` grew
59,663,672 bytes, 149 per key. `MEMORY USAGE` of one key: 104.

## Remembered refusals

4 simulated processes in one Python program, up to 50 store connections each,
2,500 arrivals a second each (open loop) for 3 seconds, one bucket, rate 100,
burst 200, cost 1. A process skips the store until a noted wait ends. The delay
is slept, half before and half after each call, on top of the local round trip.
Two runs per row.

| Added delay | Store calls (3 s) | Calls a second | Passed |
|---|---|---|---|
| 0 ms | 3,621 and 3,546 | 1,207 and 1,182 | 499, 501 |
| 1 ms | 7,104 and 7,296 | 2,368 and 2,432 | 499, 499 |
| 5 ms | 10,245 and 9,706 | 3,415 and 3,235 | 501, 499 |
| 10 ms | 10,548 and 11,343 | 3,516 and 3,781 | 500, 501 |

About 30,000 arrivals a run. This replaces the page's earlier test (limit 50),
whose settings were not recorded.

## Not re-run

The read-then-write race, the 3,000 concurrent checks, the paused store, the
clock cases and the throughput figures: code and text are unchanged, and the
round 1 fact check re-ran or accepted them. Failover, store errors and the
"any deny refuses" rule are design statements and were not run.
