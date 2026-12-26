**Verdict: FAIL**

Page: `content/cases/rate-limiter.md`, revised. Round 2. All four errors and all five gaps from round 1 are fixed. One new error stands, in the new "How it arrives" paragraph, and it takes one phrase to fix.

This round I read the revised page, both pictures and `code-run-1.md`, and checked the sums by hand. I did not re-run code and started no container. The script is unchanged, and the memory result (149 bytes a key) agrees with my round 1 run (157).

## Round 1 errors

| # | Error | Status |
|---|---|---|
| 1 | Share of accounts removed the limit from the rest | Fixed. The share is for new rules, and a change keeps the old values and the name. See note 1 |
| 2 | Remembered refusal blocked cheaper requests | Fixed. Cost is recorded and compared. The code run shows the case. See note 2 |
| 3 | "About 500 calls" too low | Fixed. 500 is a floor, with a measured table that matches `code-run-1.md`; 200 + 100 x 3 = 500 passed |
| 4 | Memory undercounted | Fixed. About 150 bytes each, about 60 MB |

## Round 1 gaps

| # | Gap | Status |
|---|---|---|
| 1 | Nothing performed the takeover | Fixed. Sentinel or a managed service, and a client that finds the new primary |
| 2 | Store errors not handled | Fixed. Treated as no answer and counted by the breaker |
| 3 | Mixed `allow` and `deny` | Fixed. Any `deny` refuses, in step 6 and both pictures |
| 4 | Client backstop below a burst of 1; few servers | Fixed |
| 5 | How the file arrives | Fixed for the service. The client part brings error 1 below |

The notes on shadow mode (40,000 of 64,000 is about 60%), backstops at ten times, clearing a bucket by hand and the daily cap are all taken up.

## Errors

### 1. The client is not given the numbers its backstop needs (step 5 and step 6)

"Each client fetches the list of routes and their `if_uncounted` from the service." Step 6 then says the client "keeps a tenth of each rule per server, with a burst of at least 1". A client built as written has no rate or burst to take a tenth of. It must hard-code them, so a limit changed centrally stays old in every backstop, or it has no backstop and allows without limit while the service is silent.

Smallest fix: "Each client fetches the routes and, for each rule on them, its rate, burst and `if_uncounted`, including the account rule, and keeps the last copy."

## Gaps

1. **A client with no copy.** A server that starts while the limit service is down has nothing cached, so it cannot know that the text message route says `deny`. Add to the same paragraph: "A client with no copy yet uses the defaults shipped with it, which refuse the text message route", or simply that it refuses that route.

## Notes

1. The YAML has one `rate` and one `burst`, so "keep the old values in the file for the accounts outside the share" has no field to go in. A comment such as "a live change also needs `old_rate` and `old_burst`" would let a reader write it.
2. A note's end time should be counted from when the call was sent, not from when the reply arrived. Counted from the reply, memory can refuse for up to the reply's delay after the store would allow. It is at most a few tens of milliseconds.
3. Sentinel needs at least three Sentinel processes to agree on a failover safely (Redis Sentinel documentation). A reader adding one has a new single point of failure.
