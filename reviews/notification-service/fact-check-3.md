PASS

# Fact check 3: A notification service

Checked 2026-12-26. Narrow scope: only the passages changed to fix
`fact-check-2.md`. The four Firebase pages were fetched again as raw text with
curl (default client name), robots file first. No other site was contacted.

**Count (12 claims):** 7 supported, 1 supported with a wording fix,
0 not supported, 0 could not verify, 4 own inference (all hold).

## Fixes that matter most

None block. One optional ledger wording fix (claim 10).

## Claims

S supported, W supported with a wording fix, OI own inference.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | `SENDER_ID_MISMATCH` is 403: the token is tied to another sender | Step 6 table | S | FCM ErrorCode. The remove-the-token advice there belongs to `UNREGISTERED`, not to this code | |
| 2 | Fail the row, keep the token, no lane stop; many mismatches mean your sender is wrong, so stop and page | Step 6 table and text | OI | Consistent with ErrorCode (a changed sender breaks existing tokens); the manage-tokens page names only `UNREGISTERED` and `INVALID_ARGUMENT` for deletion. Listed as ours | |
| 3 | Wrong credentials (401): stop what uses that credential and page | Step 6 table | OI | Own handling, listed as ours | |
| 4 | `THIRD_PARTY_AUTH_ERROR` (401) concerns iPhone and web only | Step 6 table | S | ErrorCode: APNs certificate or web push key invalid or missing; message to an iOS device or web push registration | |
| 5 | FCM: wait per `retry-after` on 429, else back off from at least 60 s; do not retry 400, 401, 403, 404 | Step 6 text | S | Scale page, "Errors" | |
| 6 | Keeping that row waiting with backoff is our choice, against FCM's no-retry rule | Step 6 table and text | OI | Said on the page | |
| 7 | All but the calls in flight at the pause and the probes stay waiting | Step 6, hour without push | OI | Follows from the pause rule | |
| 8 | Throttling page used for quotas, quota increases, device limit | Sources | S | Page has the 25% increase and the 240 a minute limit | |
| 9 | Scale page used for ramp up, quarter hours, time limit, error handling, giving up | Sources | S | Ramp up, quarter hours, errors and the 60 minute passage are on it (time limit passed earlier) | |
| 10 | Error codes page: partial read, used for mismatch, unregistered, device limit | Sources | W | It is also the source for the iPhone and web credential error. It gives the per-device quota, not the 240 figure | Add "the iPhone and web credential error" to "Used for" |
| 11 | Research log now has the error codes page (W16), partial read, same entries | `written-sources.md` | S | Matches the ledger row | |
| 12 | Handling of bad credentials and many mismatches is listed as ours | Sources, own reasoning | S | Matches step 6 | |

Step 3's "Every later update of one send" (round 2, claim 4) is also fixed; it
narrows the sentence as asked and needs no source.

## Ledger and link findings

- Access levels match the research log. The one gap is claim 10.
- The four Firebase links returned 200.
- Optional, unchanged since round 2: the Apple row's "Used for" could add the
  token errors and the per-device 429.

## What could not be checked

- No diff was available for the untracked page, so changed passages were
  identified from round 2's findings. The two pictures have not been modified
  since before round 2.
