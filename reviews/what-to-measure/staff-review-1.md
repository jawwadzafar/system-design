**Verdict: FAIL**

Staff review, round 1, of `content/decisions/what-to-measure.md`. 26 December 2026.
Both SVGs were read as source, not rendered.

## Sums checked

All the arithmetic is right for steady traffic with no earlier failures.

| Claim | Check |
|---|---|
| Burn 14.4 over 1 h, 6 over 6 h, 1 over 3 d use 2%, 5%, 10% | 14.4/720, 36/720, 72/720: right. The thresholds and short windows match the Workbook page |
| Total outage, 1-hour rule | 0.0144 x 60 = 0.864 min = 52 s; 5-minute window 4 s: right (but see E2) |
| 1% failing | 1-hour never; 6-hour at 3.6 h (30-minute window at 18 min); 10 x 3.6/720 = 5%: right |
| Self-check 2, 3% failing | 28.8 min and 72 min; short windows met earlier: right |
| 10 requests an hour | burn 100; 7,200 a month; 7.2 failures: right |
| Naive rule | 10/43,200 = 0.023%; 144 a day: right |
| Hour fully down | 60 against 43.2: right |
| Series | 100; 5,000; 50 million: right for one counter (see G2) |
| Dapper | 100/1,024 = 0.098 a day, about 10 days: right |
| 99% and 90% targets | 14.4% and 144%: right |

## Errors

**E1. The decision picture throws away slow problems instead of ticketing them.**
The first gate is "Users hurt, or about to be?" and "no" means "keep for
diagnosis", with no alert. Tickets sit behind that gate.
Failing scenario: the nightly backup has failed for three weeks, or one of two
database copies has stopped following, or a certificate expires in 25 days. No
user is hurt or about to be. Followed literally, nobody gets even a ticket,
and the first notice is the data loss or the outage. The SRE book's "actively
or imminently user-visible" is a test for pages, not for every alert.
Smallest fix: change the first question to "Will users be hurt if nobody
acts?" in the SVG text, its `<desc>` and the image alt text. The second
question then sorts now from later.

**E2. A total outage can leave the burn-rate rules silent.**
The rules divide failed requests by requests counted, and the page advises
counting at the load balancer. "In a total outage ... about 52 seconds" holds
only if requests still arrive and are counted.
Failing scenario: a bad DNS record, an expired certificate (the handshake
fails, so no request is logged) or a dead load balancer. Requests fall to zero,
the ratio is 0 or has no value, and no rule fires. The page mentions the
outside test but never says its failure should page, and "treat missing data as
an alarm" is given only for broken monitoring.
Smallest fix: write "In a total outage where requests still arrive and fail",
and add: "If requests stop arriving there is nothing to divide, so also page
when the outside test fails or traffic falls far below normal." This can go in
the list of our own reasoning.

**E3. "Automate the response" has no branch for before the automation works.**
Third gate: users hurt, cannot wait, no judgement needed, so "Automate the
fix", and no page.
Failing scenario: a process wedges and needs only a restart. Nobody has written
the automation yet, or the restart runs and does not help. Followed literally,
this is not a page, so users stay broken until someone notices.
Smallest fix: make the box "Automate; page until it works" (split over lines),
and add to the alt text "and page if that is not built or fails".

## Gaps

- **G1. Caller's mistakes.** A release that breaks sign-in or request parsing
  returns 401 or 400 to everyone. "Separate the caller's mistakes from yours"
  keeps these out of the error count, so nothing pages. One clause: a sudden
  jump in caller errors is often yours, so watch that count too.
- **G2. Histograms multiply series.** The page recommends histograms and then
  counts 20 x 5 x 50 = 5,000. A latency histogram with those labels has one
  series per bucket: with 12 buckets, about 60,000, before its sum and count.
  Say the 5,000 is for one counter.
- **G3. "Give important customers or features their own counts"** sits next to
  "Put user IDs in logs or traces". Say "a few named ones", or a reader adds a
  customer label. A small customer's own ratio also has the low-traffic
  problem.

## Notes

- The timings also assume no failures earlier in the window; "They assume
  steady traffic" could say so.
- 52 seconds is when the threshold is crossed. Collection and evaluation
  intervals add to it before anyone's phone rings.
- "The page takes hours" is right. The reader may like to know that the ticket
  rule follows at 7.2 h, after the 6-hour page.
- The sources note says the sums are ours except some figures; the 0.02% is
  also given by the Workbook.
- Summary, short answer, table, the measuring picture and self-check otherwise
  agree.
