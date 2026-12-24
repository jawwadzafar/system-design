# Fact check 2: one-request

Page: `content/blocks/one-request.md`. Date: 2026-12-24. A different checker
from round 1.

**Verdict: FAIL.**

One statement is `not supported`, and it is in the "Our own reasoning" list,
not in the body. The list says Cloudflare "says only that the TLS 1.3 client
guesses". Cloudflare's post also says what the client used to wait for. So
the body sentence about TLS 1.2 waiting is supported by a listed source, and
the list is wrong to call it ours and wrong about what the source says.

The fix is a deletion of one bullet in "Sources". It adds no words to the
body. Everything else in scope holds: both round 1 failures are resolved,
all round 1 replacements were applied as worded, and the body has no claim
that is not supported.

| Verdict | Count |
|---|---|
| supported | 22 |
| supported with a wording fix | 1 |
| not supported | 1 |
| could not verify | 0 |
| own inference (labelled and sound) | 2 |
| Total | 26 |

## Scope and method

Narrow by instruction: the two round 1 failures, the round 1 replacements,
every statement of fact that is new in
`reviews/one-request/changes-after-round-1.diff`, and whether the ledger
lists a use that was cut. Unchanged text was not checked again.

Twelve sources were downloaded again today with a plain request and read as
extracted text (`w3m -dump`; the RFC as plain text): the Azure latency page,
the PostgreSQL wiki page, the Slack post, Sullivan's Cloudflare post,
Grigorik ch. 4, the AWS Regions and Availability Zones page, the Vedagiri
transcript page, the HikariCP pool-sizing page, RFC 8446, Gregg's page, the
PostgreSQL manual page for `max_connections`, and the AWS DynamoDB summary.
All twelve answered HTTP 200. No site refused. Passages were found in the
source text, not in the research notes. Nothing was watched. Charts and
pictures were not seen.

## (a) The two round 1 failures

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | US east coast and west coast: 67 to 73 ms | Rough numbers, table | supported | Azure page, cells read today: East US to West US 69; East US to West US 2 71; West US to East US 67; West US 2 to East US 73. Lowest 67, highest 73. The page says the values are P50 and that the dataset "covers the 30-day period ending on July 30, 2026" | none |
| 2 | "It was not analysed for solid-state drives and needs tuning." | Going deeper | supported | PostgreSQL wiki: "There hasn't been any analysis so far regarding how well the formula works with SSDs"; "you should probably try incremental adjustments with your production system to find the actual 'sweet spot'". Footer: "last edited on 14 March 2014" | none |

## (b) Round 1 replacements and ledger fixes

Each was compared with the wording round 1 gave. All were applied as worded.

| # | Round 1 item | Verdict | Note |
|---|---|---|---|
| 3 | Claim 18: heading "Finding the address is free when it is cached"; "So this hop costs nothing when the answer is already cached." | supported | Applied as worded |
| 4 | Claim 21: "HTTPS before HTTP/3 has two layers under it." | supported | Applied as worded |
| 5 | Claim 34: "A busy reused connection is already past it." | supported | Applied as worded |
| 6 | Claim 43: "HikariCP's guide (a connection pool library) adds: while a thread is blocked, the operating system runs another one."; "That HikariCP guide argues" | supported | Applied as worded. HikariCP page, read today: "the OS could put that CPU resource to better use by executing some more code for another thread" |
| 7 | Claim 45: "Her example has 8 cores, an 80 ms wait and a 20 ms figure we read as work:" | supported | Applied as worded. Transcript, read today: "an 8-core system"; "waiting for 80 milliseconds ... a response in 20 ... times 1 plus 80 by 20, which nearly comes to about 40 threads" |
| 8 | Claim 69: "255 ms not counting the server's work" | supported | Applied as worded |
| 9 | Claim 72: "measured 250 microseconds in one zone, late 2026" | supported | Applied as worded |
| 10 | Claim 81: "by 2:25 AM Pacific. That service's customers recovered over the next 15" | supported | Applied as worded. AWS summary, read today: "between 2:25 AM and 2:40 AM"; times are PDT |
| 11 | Claim 91: "Vedagiri calls this thread pool starvation, when one pool serves the whole request." | supported | Applied as worded |
| 12 | Claim 96: "Cloudflare's advice is" | supported | Applied in the body. The ledger row still says "rule": see claim 26 |
| 13 | Claim 105: "Its evidence: a video and a chart, neither seen." | supported | Applied as worded |
| 14 | Claim 107: "510 ms, not counting the server's work" | supported | Applied as worded |
| 15 | Ledger findings 2 to 8: Azure regions named; Dean and napkin-math rows; third self-check item; two items added to "Our own reasoning"; AWS row added; three dates; HikariCP author | supported | All applied as worded. Wiki "last edited March 2014" and Gregg "Last updated: 27-Dec-2017" confirmed today |

## (c) Statements of fact new in the diff

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 16 | Slack removed "the record at its registrar that leads resolvers to expect signed answers, believing that record was never cached" | The name does not resolve | supported | Slack: publishing "the slack.com DS record at the DNS registrar ... instructed DNSSEC validating resolvers to start validating DNS requests for slack.com"; "we decided to pull the DS record from the DNS registrar"; "our understanding at the time was that DS records at the .com zone were never cached" | none |
| 17 | It was cached for 24 hours by a setting Slack could not change; resolvers that had cached it still expected signatures, received unsigned answers and failed every lookup | The name does not resolve | supported | Slack: "cache the slack.com DS record for 24h by default (non modifiable by zone owners)"; "DNSSEC validations started to fail after disabling signing on slack.com zone"; resolvers "that had recently cached the DS record for slack.com started returning a SERVFAIL on all slack.com lookups" | none |
| 18 | "The older TLS 1.2 took two round trips." | A new connection | supported | Sullivan: "The handshake requires two additional round-trips ... (or one when resuming a previous connection)"; "the outdated design of TLS 1.2 and two-round-trip overhead". Grigorik ch. 4: "new TLS connections require two roundtrips for a 'full handshake'". Grigorik adds that the False Start extension cuts this to one; the page gives the full handshake, as both sources do first | none |
| 19 | TLS 1.3 takes one, "because the client no longer waits to hear which method of agreeing encryption keys the server accepts. It guesses, and sends its half of the exchange in its first message." | A new connection | supported | Sullivan, "1-RTT mode": the parameters "are likely easy to guess"; "the client can simply choose to send DH key shares in the first message instead of waiting until the server has confirmed which key shares it is willing to support. That way, the server can ... send encrypted data one round trip earlier". Grigorik ch. 4 gives the TLS 1.2 side: "The server ... decides on a ciphersuite from the list provided by the client" | none in the body; see claim 20 |
| 20 | "That TLS 1.2 waited to hear the server's choice of method. Cloudflare says only that the TLS 1.3 client guesses." | Sources, "Our own reasoning" | not supported | Cloudflare says more than that: the client sends key shares "instead of waiting until the server has confirmed which key shares it is willing to support" (same passage as claim 19, inside the performance sections the ledger says were read). The Sullivan row already credits it: "One round trip for TLS 1.3 and why". So this is a source's statement, not ours, and the bullet misdescribes the source | Delete the bullet (both lines). Nothing replaces it |
| 21 | "The reason, in our words: a request that works 20 ms in every 100 uses a fifth of a core, so five threads keep one core busy." | The application | own inference | Labelled in the body ("in our words") and in the list ("the one-clause reason given for it"). No listed source states it: checked today in the Vedagiri transcript, the HikariCP page and Gregg's page. Sound: 20 ÷ (80 + 20) = one fifth; 1 + 80 ÷ 20 = 5 threads a core; 8 × 5 = 40, which matches her figure | none |
| 22 | "That the order in Google's book is the usual one." | Sources, "Our own reasoning" | own inference | Now labelled, as round 1 asked. Reasoning unchanged from round 1 | none |
| 23 | "The Amazon Web Services page we read gives no figure." | Rough numbers | supported | AWS Regions and Availability Zones page, read today: zones are joined by "high-bandwidth, low-latency networking"; no round-trip figure within or between zones. Its only number for latency, "single-digit millisecond latencies to your end-users", is about Local Zones and users, not about a data centre. The claim is now limited to one page, and that page is in the ledger | none |
| 24 | "A database refuses connections beyond its limit, typically 100 by default in PostgreSQL (manual, 2026)." | The application or the database runs out | supported | Manual: "Determines the maximum number of concurrent connections"; "The default is typically 100 connections" | none |
| 25 | "Past a certain point, says the PostgreSQL wiki, more active connections make it slower." | Same | supported | Wiki: "throughput starts to fall off due to the overhead from that contention" | none |

## (d) Ledger: uses that were cut

Each "Used for" entry was compared with the revised body.

| # | Row | Verdict | Finding | Fix |
|---|---|---|---|---|
| 26 | Sullivan: "the rule for zero round trip data" | supported with a wording fix | The body now says "advice" (round 1, claim 96); the row still says "rule" | `the rule for zero round trip data` becomes `the advice for zero round trip data` |

No row lists a use that was cut:

- RFC 9293: "and their reason" was removed from the row together with the
  sentence. Correct.
- RFC 8446: the body no longer says "standardised in 2018". The row never
  listed that as a use; 2018 remains only as the row's date. Correct.
- Azure: "Half of the measurements were slower" was cut. The row lists only
  the table. Correct.
- RFC 9110: "HTTP has three status codes for this" was cut, but 502, 503
  and 504 are still described. "The three status codes" stands.
- PostgreSQL manual: the default of 100 moved from "Rough numbers" to "How
  it fails". Still used.
- Grigorik ch. 4, RFC 1034 and 1035, Vedagiri, HikariCP, Gregg, the wiki,
  Dean, napkin-math, AWS: every listed use is still on the page.

Two labels were cut with their sentences. Neither leaves a claim
unlabelled, so neither blocks a pass:

- "That is a speaker's example, not a measurement." The sentence before it
  still says "Her example has".
- "We did not check today's resolvers." The 2 to 5 seconds is still
  credited to "the 1987 standard", and the page claims nothing about today.

## Honesty rules

Within scope: no copied text, no copied figures, no invented numbers. The
one new number set (67 to 73) carries its conditions through the paragraph
above the table and the ledger row. The Slack account is first-party.

## Link findings

Within scope: the twelve addresses listed under "Scope and method" answered
HTTP 200 today and show what the page says they do. The new AWS row's
address resolves to the page named. Other links were checked in round 1 and
are unchanged.

## What I could not check, and why

- Slack's diagrams and all video: not seen.
- The spoken talk and slides behind the Vedagiri transcript: not watched.
  If a slide gives the reason in claim 21, it would be hers, not ours; the
  transcript does not give it.
- Unchanged text: out of scope by instruction.

## The fixes that matter

1. Claim 20 (blocks the pass): delete the last bullet of "Our own
   reasoning", from "That TLS 1.2 waited" to "client guesses."
2. Claim 26 (does not block): in the Sullivan row, "the rule" becomes "the
   advice".

Both are in "Sources" and add no words to the body. Once the bullet is
deleted, nothing in scope remains open.
