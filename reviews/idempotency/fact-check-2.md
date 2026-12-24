# Fact check: idempotency, round 2 (confirming round)

**Verdict: PASS**

No claim is `not supported`. No claim is `could not verify`. Every link
resolves. The ledger is honest, and it no longer lists a use that was cut.
One wording fix is recommended (claim 12). It does not block the pass.

Checked on 2026-12-24 by a different checker from round 1. Page:
`content/decisions/idempotency.md` as it stands, read against
`reviews/idempotency/changes-after-round-1.diff`.

## Scope

This round checks three things:

- (a) that each round 1 fix was applied correctly;
- (b) every claim, number, name and ledger row that is new or changed in the
  diff, against the source itself;
- (c) that the ledger no longer lists a use that was cut from the page.

Claims that the diff did not touch rest on round 1. I did not re-check them
one by one, though I met many of their passages again while reading.

## Counts

| Verdict | Count |
|---|---|
| supported | 31 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 9 (one with a recommended wording fix) |
| Total | 40 |

## How sources were opened

All 22 linked sources were downloaded again on 2026-12-24, one plain request
each, and read as raw text (`w3m -dump`; the RFC is plain text). I also
opened the LaunchNotes incident page that the write-up belongs to. No
summarising tool was used. No site refused. The research notes were used
only to find passages.

I read by passage. I read PostHog and both LaunchNotes pages in full. I did
not see diagrams or images inside the sources, and I watched no video.

## (a) Round 1 fixes

| Round 1 item | Applied? | Note |
|---|---|---|
| Claim 25: "At least one more write and a uniqueness check on each one" | yes, exactly | The count is now listed under "Our own reasoning", and Shopify is credited with the overhead |
| Claim 32: "Powertools for Lambda (Python), an Amazon code library" | yes, exactly | |
| Claim 41: "Stripe's version 1 tells callers" | yes, exactly | |
| Claim 51: "retrying that error" | yes, exactly | |
| Claim 60: "Leach's unique constraint on the key closes this: only one insert can win." | yes, exactly | The ledger keeps the line that the application to Starling is ours |
| Claim 63: "Confluent, a company that backs Kafka" | yes, exactly | |
| Claim 67 and ledger 5: "the sites refused or returned no text" | yes, exactly | |
| Ledger 1: LaunchNotes row | yes | I confirmed it again: the incident page shows "Jul 19, 2024" and "Jul 20, 2024" in visible text |
| Ledger 2: Leach, Postgres row no longer claims "the extra write and check" | yes | |
| Ledger 3: Narkhede row, "2017, updated 2025" | yes | The page says "originally published in 2017 and last updated March 2025" |
| Ledger 4: RFC 9110 row names the method table in section 18.2 | yes | The table lists POST as idempotent "no" |

All six wording fixes and all five ledger corrections were applied
correctly.

## (b) New and changed claims

Short names are the same as in round 1.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The server stores the ID and the result together, all or nothing, and answers a repeat with that result | Short answer | supported | Amazon article: recording the token "and all mutating operations" must be "an 'all or nothing' or atomic process". Stripe reference: retries "return the saved response". "Result" here stands for what the rest of the page calls "the work"; the source's condition is on the work, and the page's second rule states it that way | |
| 2 | Where you do not control the callers' code, compare request contents, which is less reliable | Short answer | supported | Newman: fingerprinting is for "an older legacy system where maybe you've got clients that you're not in control of"; it is "messy". The new wording is closer to the source than the old | |
| 3 | The caller is whichever program sent the request: the client | In plain words | supported | A definition. The Amazon article and Newman use "caller" and "client" for the same party | |
| 4 | The definition of idempotent, with the sentence on logging cut | In plain words | supported | RFC 9110 section 9.2.2, first paragraph. The cut sentence is gone from the page and from the ledger | |
| 5 | "Amazon, which rents out computers" | When to choose what | own inference | Labelled in the ledger as "our plain description". Holds: the article is about launching EC2 instances, which it calls virtual machines | |
| 6 | Amazon considered the rule and rejected it, because a customer may really want two identical ones | When to choose what | supported | Amazon article: "You could derive a hash of the parameters ... It's possible that the caller actually wants two identical EC2 instances" | |
| 7 | Let the database refuse: choose when "the whole request is a single change in your own database" | Table | own inference | Covered by the ledger line that the ranking is ours. Agrees with the second SVG ("one change in one database, and nothing else") | |
| 8 | Idempotency key: choose when "the request takes several steps, or calls another system" | Table | own inference | Covered by the same ledger line. Consistent with Leach, Postgres, on atomic phases and "foreign state mutations" | |
| 9 | Sent twice, the conditional write applies once: "after the first, the price is 23" | When to choose what | supported | DynamoDB "Conditional write idempotence": increase the Price by 3 "only if the Price is currently 20". 20 + 3 = 23, so the condition fails on the repeat. The "applies once" reading stays labelled as ours, with the source's condition | |
| 10 | A unique constraint is a rule that no two records may share a value; the database rejects a second order with that number | When to choose what | supported | PostgreSQL 19 INSERT: the default action is "raising a unique violation". Leach, Postgres: "A UNIQUE constraint in the database guarantees that only one request can succeed" | |
| 11 | The caller must pick the unique value and send it | When to choose what | own inference | Labelled in the ledger. The reasoning holds: a value the server makes up is new on every attempt, so the constraint would never fire on a retry. Same logic as the Amazon article's "caller-provided client request identifier" | |
| 12 | "Your code should answer that rejection with the existing order, not with an error." | When to choose what | own inference | Labelled in the ledger. Holds for a repeat, and matches the Amazon article's case against a "ResourceAlreadyExists" reply. PostgreSQL 19 offers it directly: "ON CONFLICT DO SELECT returns the existing row", "also known as idempotent insert or get or create". It drops one condition: a second request with the same number and different contents is not a repeat, and the page's own fourth rule says to refuse it | Recommended. Replace with: "Your code should answer a repeat with the existing order, not with an error." |
| 13 | "At least one more write and a uniqueness check on each one" | What it costs | own inference | Labelled in the ledger as ours. Shopify, "Drawbacks of API Idempotency": "extra database writes, this will add overhead to every API call" | |
| 14 | A repeat waits while the first attempt runs; if that attempt dies, the wait needs a time limit; old keys need a scheduled program to delete them | What it costs | supported | Leach, Postgres: a repeat that finds a fresh lock gets a 409; the lock expires after a timeout; "a reaper process should go through keys and delete them". Powertools: a separate expiry "while in progress (in case of the invocation times out)". Strictly the server refuses and the caller waits, as the page's fifth rule says | |
| 15 | The time keys are kept is called the window | Rough numbers | supported | Stripe errors: "when that window ends", "a 30-day window". SQS: "5-minute deduplication window" | |
| 16 | The figures are documented settings read on 24 December 2026; they are choices and can change | Rough numbers | supported | I read the same five figures on the same date: SQS 5 minutes, DynamoDB 10 minutes after the request finishes, Powertools 3,600 seconds, Stripe API v1 at least 24 hours, API v2 30 days | |
| 17 | "Powertools for Lambda (Python), an Amazon code library": 1 hour by default | Rough numbers | supported | Page title "Powertools for AWS Lambda (Python)"; "we expire idempotency records after an hour (3600 seconds)" | |
| 18 | 30 × 24 × 60 = 43,200; 43,200 ÷ 5 = 8,640. "There is no industry default" is cut | Rough numbers | supported | Arithmetic redone and correct | |
| 19 | 100 requests a second that change something: 8.64 million records a day, 259.2 million in thirty days, about 8.6 and about 259 gigabytes at 1 kilobyte each | Rough numbers | own inference | Labelled illustrative on the page and ours in the ledger. Arithmetic redone and correct. Only the wording of the input changed | |
| 20 | "Stripe's version 1 tells callers to stop retrying after 24 hours and to look up what happened instead" | How it fails | supported | Stripe errors: "The idempotency and response replay guidance applies to API v1"; "stop retrying and reconcile the outcome" | |
| 21 | Store the key on the caller's side first if the caller might restart | How it fails | supported | Stripe errors: if retries cross "process restarts, generate and persist a key for the operation and supply it to every attempt" | |
| 22 | PostHog's product runs multi-step tasks for customers and each run carries an ID; to stop duplicates it added a check; a run that came back from a pause with a different ID was treated as a duplicate and ended; one route through its own systems silently swapped the ID for a new one | How it fails | supported | Post-mortem, "Summary": "multi-step automations"; a deduplication mechanism to fix duplicate emails; "If the IDs didn't match, the resume was treated as a duplicate". "Root Cause Analysis": the job queue "silently substitutes a fresh UUIDv7"; "silently terminating the workflow" | |
| 23 | 11,920 runs, 33 customer organisations, 23 days; nothing counted the drops; a customer's complaint exposed it | How it fails | supported | "33 customer organizations ... 11,920 invocations silently blocked"; "23-day detection gap"; "deployed without metrics"; timeline, 20 April: "A customer opened a support ticket". "Complaint" is a fair plain word for the ticket | |
| 24 | "This was not an idempotency key" | How it fails | supported | The post-mortem describes a comparison of run IDs inside the workflow engine | |
| 25 | Make sure the ID arrives unchanged at every stage; count what you drop and alert on a jump | How it fails | own inference | Labelled in the ledger. PostHog: a baseline "would have made the anomalous spike in filtered invocations visible" | |
| 26 | Stripe's version 1 replays a saved server error, "so retrying that error with the same key cannot succeed" | Going deeper | supported | Stripe reference: "Retries with the same key return the saved response, including 500 errors". Stripe errors: "Retrying with the same key returns the cached response while Stripe retains it" | |
| 27 | An Internet-Draft, version 09 dated 21 November 2026, proposes an `Idempotency-Key` header; the 409 and 422 sentence is cut | Going deeper | supported | Datatracker: "Active Internet-Draft", version 09, "Last updated 2026-11-21"; document dated "21 November 2026" | |
| 28 | "Leach's unique constraint on the key closes this: only one insert can win." | Going deeper | own inference | The mechanism is Leach's: "A UNIQUE constraint in the database guarantees that only one request can succeed". Applying it to Starling's race is ours and the ledger says so. Maude: "the idempotency checks will pass on both of them"; "we haven't come up with a good solution yet" | |
| 29 | "Confluent, a company that backs Kafka" | Going deeper | supported | Author note: "Confluent, a company backing the popular Apache Kafka messaging system" | |
| 30 | The inbox and outbox sentence is cut from the body; "Not used" says the patterns "were not sourced and are left out" | Going deeper; Sources | supported | The research notes record that no primary source naming these patterns was read. The page rests nothing on them | |
| 31 | "the sites refused or returned no text" | Sources, "Not used" | supported | Matches the research log: refusals for Helland, Airbnb and Gusto; a page with no body text for Kafka. I did not request these pages | |
| 32 | Leach describes saving a named recovery point after each outside call, "so a retry resumes from the last one" | Going deeper | supported | Leach, Postgres, "Recovery points": the purpose is to let a retried request continue from where it got to | |
| 33 | Ledger, Featonby row: "the closing remark on cost" removed | Sources | supported | The sentence it supported is cut from the page | |
| 34 | Ledger, Leach, Postgres row: "the extra write and check" removed | Sources | supported | Every remaining use is on the page and in the source | |
| 35 | Ledger, RFC 9110 row: section 18.2 added; "the server may still log" removed | Sources | supported | Section 18.2 table re-read. The logging sentence is cut from the page | |
| 36 | Ledger, Internet-Draft row: "The draft header" | Sources | supported | The 409 and 422 use is cut from the page and from the row | |
| 37 | Ledger, Narkhede row: "2017, updated 2025" | Sources | supported | "Jun 30, 2017"; "last updated March 2025" | |
| 38 | Ledger, Shopify row: "Extra database writes on every call" | Sources | supported | See claim 13 | |
| 39 | Ledger, LaunchNotes row | Sources | supported | Write-up: "On July 19th". Incident page: "Jul 19, 2024", "Jul 20, 2024" | |
| 40 | Three new lines under "Our own reasoning": the count of writes; the caller supplies the unique value and code answers the refusal with the existing record; "rents out computers" | Sources | supported | Each matches a statement on the page that no source makes in those words. See claims 5, 11, 12 and 13 | |

## The two new lines of our own reasoning

1. **The caller supplies the unique value.** Labelled as ours in the
   ledger. Sound. See claim 11.
2. **Code answers the database's refusal with the existing record.**
   Labelled as ours in the ledger. Sound for a repeat, which is the case the
   paragraph is about. It leaves out the case of the same number with
   different contents, which the page's fourth rule covers for keys. The
   recommended wording in claim 12 closes that gap in fewer words.

Neither line is marked as ours in the body. Neither sits next to a named
source, so neither can be read as someone else's claim. The ledger label is
enough.

## (c) Uses that were cut

I compared every "Used for" entry and every "Our own reasoning" line with
the page as it stands. Each one still has a matching statement on the page.
The four uses that were cut are gone from the ledger:

- Amazon's closing remark on cost (Featonby row);
- the server may still log each attempt (RFC 9110 row);
- the 409 and 422 codes (Internet-Draft row);
- the extra write and check as a sourced cost (Leach, Postgres row).

"There is no industry default" was cut from the page and was never in the
ledger.

## Ledger findings

- Access levels are unchanged from round 1, apart from the RFC 9110 row,
  which now names the fact checker for the section 18.2 table. That is
  correct.
- No claim rests on `model memory` or `secondary summary`. No talk is
  implied to have been watched.
- Optional: the PostgreSQL row could add "returning the existing row
  (ON CONFLICT DO SELECT)" to its uses. I read that passage in the version
  19 page, within the paragraphs the row already names. The page does not
  depend on it, because the line is labelled as ours.
- Levels I can raise: none. I read passages, apart from PostHog and
  LaunchNotes, which are already `full text read`.

## Link findings

All 22 external links return a page, and each page is what the ledger says
it is. The internal link to `which-database.md` and both image paths
resolve.

The three redirects that round 1 listed are unchanged (Powertools, Shopify,
and the Stripe blog's regional copy). They work. Updating the first two is
still optional. The PostgreSQL link still points at "current", which today
is version 19.

## Honesty rules

- No copied text beyond short phrases. The revision added no quotation.
- No invented numbers. The one new number, 23, is arithmetic on the
  source's own example.
- Numbers carry their conditions. The two gaps round 1 found (Powertools,
  Stripe version 1) are closed.
- Both incidents remain first-party accounts.

## What I could not check, and why

- Diagrams and images inside the sources: not visible as text.
- Videos of the two talks: not watched. Transcripts on the talks' own pages
  were read.
- The sources under "Not used": I did not request them. Nothing rests on
  them.
- Claims the diff did not touch: they rest on round 1.
- The SVG files were read as text, not seen as rendered images. Their
  wording agrees with the revised table.

## Fixes that matter most

1. Claim 12 (recommended, not blocking): "Your code should answer a repeat
   with the existing order, not with an error."
2. Optional ledger addition to the PostgreSQL row, as above.
