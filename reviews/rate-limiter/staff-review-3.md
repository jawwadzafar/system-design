**Verdict: FAIL**

Page: `content/cases/rate-limiter.md`. Round 3. The round 2 error, gap and three notes are all applied. One error stands. It comes from note 2 of my round 2 report, which was wrong.

## Round 2 items

| Item | Status |
|---|---|
| Error: client lacked rate and burst | Fixed. It fetches rate, burst and `if_uncounted` for each rule, including the account rule |
| Gap: client with no copy | Fixed. Shipped defaults that refuse the text message route |
| Note 1: no field for old values | Fixed. `old_rate` and `old_burst` |
| Note 2: note end counted from send | Applied, but it breaks step 8. See below |
| Note 3: one Sentinel | Fixed |

## Error

### 1. Counting a note's end from the send removes the saving (step 8)

A refusal's wait here is at most 10 ms (one token at 100 a second). If the end is counted from when the call was sent and the round trip is 10 ms or more, the note has already expired when the reply arrives. The process never refuses from memory, and every one of the 10,000 requests a second reaches the store.

I checked with a small pure Python simulation of the brief's case (4 processes, limit 100, burst 200, 3 seconds):

| Added delay | Counted from reply | Counted from send |
|---|---|---|
| None | about 960 calls a second | about 960 |
| 1 ms | about 1,760 | about 1,760 |
| 5 ms | about 2,900 | about 5,700 |
| 10 ms | about 3,700 | 10,000 |

The counted-from-reply column is close to the page's table at 5 and 10 ms, so the table evidently measured that. The sentence now contradicts the table and "expect a few thousand calls".

Smallest fix, which restores the earlier rule and states its small cost. Delete ", counted from when the call was sent, not from when the reply arrived", and change the claim to: "With the rule and the store unchanged, this refuses nothing the store would have allowed, apart from at most the time the reply took to arrive: other callers can only lower a bucket, and only time refills it." The table and the other text stay as they are.

No containers started. The page's script did not change.
