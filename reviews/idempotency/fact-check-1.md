# Fact check: idempotency, round 1

**Verdict: PASS**

No claim is `not supported`. No claim is `could not verify`. Every link
resolves. The ledger is honest, with small corrections listed below. Six
wording fixes and one labelling fix are listed; they do not block the pass
but should be made.

Checked on 2026-12-24. Page: `content/decisions/idempotency.md` as it stands,
both SVG files in `content/assets/idempotency/`, and the Mermaid diagram.

## Counts

| Verdict | Count |
|---|---|
| supported | 52 |
| supported with a wording fix | 6 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 10 |
| Total | 68 |

## How sources were opened

All 22 linked sources were downloaded again on 2026-12-24 with one plain
request each and read as raw text (`w3m -dump`; the RFC is plain text). No
summarising tool was used. No site refused. The research notes were used only
to find passages.

I read by passage, not cover to cover: for each claim I found and read the
passage that carries it. I read two sources in full (PostHog, LaunchNotes).
Beyond the ledger I also opened:

- the LaunchNotes incident page that the write-up belongs to
  (`https://status.launchnotes.com/incidents/01J364YWJ9TXQVSV95FG1MSDE0`);
- the method registry table in section 18.2 of RFC 9110.

I did not see diagrams or images inside the sources. I watched no video.

## The six items the writer flagged

1. **The five retention windows: all five confirmed on the live pages.**
   SQS 5 minutes, DynamoDB 10 minutes after the request finishes, Powertools
   3,600 seconds by default, Stripe API v1 "at least 24 hours", Stripe API v2
   30 days. One naming fix (claim 32).
2. **The Internet-Draft: confirmed.** The datatracker lists versions 00 to
   09, shows 09 as the current one, "Last updated 2026-11-21", and the
   document itself is dated "21 November 2026". Authors Jena, Dalal, Tishkin.
   It is an active Internet-Draft, not an RFC. It expires 25 May 2027.
3. **The LaunchNotes year: confirmed, and on better evidence than markup.**
   The incident page linked from the write-up shows the dates in visible
   text: "Jul 19, 2024" and "Jul 20, 2024". The markup of the write-up says
   the same (`published_at` of 2024-07-19), and the incident's own ID encodes
   a creation time of 19 July 2024. The ledger note can be strengthened (see
   Ledger findings).
4. **The PostHog figures: confirmed.** 11,920 invocations, 33 customer
   organisations, 30 March to 22 April 2026, which is 23 days and which
   PostHog itself calls a "23-day detection gap".
5. **"Confluent, a Kafka vendor": true in substance, loose in wording.**
   See claim 63.
6. **The Starling race: confirmed. The unique-constraint inference holds but
   is not marked as ours in the body.** See claims 59 and 60.

## Claims

Short names: "Amazon article" is the Builders' Library article; "Stripe
reference" is the API reference section; "Stripe errors" is "Low-level error
handling"; "Stripe v2" is the API v2 overview; "Leach, Postgres" is the
article on his own site; "the draft" is the Idempotency-Key Internet-Draft,
version 09.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | With no reply the caller cannot tell whether the work was done; sending again may do it twice | Short answer; summary | supported | Stripe blog, "Planning for failure": any of the three failures leaves the client "in an uncertain situation". Newman transcript, paragraph before "3. Idempotency": the possibilities are "completely equal" to the client, and the retried payment pays 200 pounds | |
| 2 | A request that states the end result is safe to repeat; otherwise the caller sends one ID on every attempt, the server saves ID and work in one step and answers a repeat with the first result | Short answer; summary; self-check 1 | supported | Stripe blog on PUT ("created or replaced entirely"). Amazon article: caller-provided identifier; recording the token and all changes must be one atomic operation; a semantically equivalent response on a repeat | |
| 3 | Comparing request contents is the option when callers cannot be changed, and is less reliable | Short answer | supported | Newman: fingerprinting is for older systems with clients "you're not in control of", "there are a lot of downsides" | |
| 4 | Link to `which-database.md`, which defines a transaction as an all-or-nothing step | Before you read | supported | The file exists and defines the term in "In plain words" | |
| 5 | Three cases: request never arrived, server failed partway, work done and reply lost; the caller sees no reply each time | In plain words; first SVG and its alt text | supported | Stripe blog, the three bullets under "Planning for failure". Newman as in claim 1. The SVG wording matches the page | |
| 6 | Giving up may mean no payment; trying again may mean two | In plain words | supported | Newman's payment example for the double; the "none" case follows from case one. Shopify states both risks for a charge | |
| 7 | Idempotent: several times has the same intended effect as once; "set" is, "add" is not; the server may still log each attempt | In plain words | supported | RFC 9110 section 9.2.2, first two paragraphs. DynamoDB "Atomic counters": the updates "are not idempotent". Newman: the service "can still log the second request" | |
| 8 | An idempotency key is a unique ID the caller makes for one piece of work and sends on every attempt; the server remembers them | In plain words | supported | Stripe reference: "A client generates an idempotency key ... the server uses to recognize subsequent retries". Leach, Postgres, "Idempotency with keys" | |
| 9 | HTTP's standard defines GET, PUT and DELETE as idempotent; POST is not | When to choose what | supported | RFC 9110 section 9.2.2 (PUT, DELETE and the safe methods) and the registry table in section 18.2 (POST: idempotent "no") | |
| 10 | DynamoDB's documentation says a retried "add one" can count too high, acceptable for a visitor counter and not for a bank balance | When to choose what | supported | "Atomic counters": retry "would risk updating the counter twice"; tolerable for website visitors; "not ... appropriate" in "a banking application" | |
| 11 | Rewording to "set" is the cheapest fix, and where it works nothing else is needed | When to choose what | own inference | Labelled in the ledger ("the ranking is ours"). Reasoning holds | |
| 12 | Amazon considered "identical requests are duplicates" as a general rule and rejected it, because a caller may want two identical machines | When to choose what | supported | Amazon article: "You could derive a hash of the parameters ... the caller actually wants two identical EC2 instances" | |
| 13 | The four approaches, when to choose each, and the three ordered questions | Table; second SVG and its alt text | own inference | Labelled in the ledger. Each approach is described in a source (claims 14 to 17, 20). The SVG wording matches the page and the table | |
| 14 | A conditional write ("raise the price by 3, only if it is 20 now") sent twice applies once | When to choose what | own inference | Labelled in the ledger with the source's condition. DynamoDB "Conditional write idempotence" gives this exact example | |
| 15 | A unique constraint makes the database reject the second insert | When to choose what | supported | PostgreSQL 19 INSERT: the default is "raising a unique violation". Leach, Postgres, "Murphy in action" | |
| 16 | A fingerprint is a hash of the contents, stored with the response and replayed; Newman, in a 2025 talk, calls it the fallback for callers you cannot change | When to choose what | supported | Newman transcript (QCon London 2025): "store that hash and ... here's the response"; "an older legacy system where ... you've got clients that you're not in control of" | |
| 17 | It breaks when a caller stamps the time into each attempt, and when an identical new request (the same payment a week later) arrives | When to choose what | supported | Newman: the timestamp-in-body example; "a week's passed ... I need to pay Sam another" | |
| 18 | The flow in the Mermaid diagram | How an idempotency key works | own inference | Labelled in the ledger. Consistent with the Amazon article's flow | |
| 19 | The caller makes the key once; Stripe suggests a UUID; every attempt carries the same key | Rule 1 | supported | Stripe reference: "we suggest using V4 UUIDs". "A long random ID will do" is labelled as ours | |
| 20 | Key and work saved in one transaction; saved separately, a failure leaves a key with no work or work with no key | Rule 2; self-check 2 | supported | Amazon article: recording the token and all mutating operations must be atomic, to avoid recording the token without the resource, or the reverse | |
| 21 | A repeat gets the first answer, not "already exists"; a caller that asks again never got the first reply | Rule 3 | supported | Newman: "if the client had got the original response, it wouldn't be asking me again". Amazon article on the "already exists" return code | |
| 22 | The same key with different contents is refused; the server stores the contents to notice | Rule 4 | supported | Amazon article: a validation error for a parameter mismatch, "we also store the parameters". Stripe reference: "errors if they're not the same to prevent accidental misuse". "A bug in the caller" is the page's gloss; the sources say misuse or mismatch | |
| 23 | A repeat during a running first attempt is told to wait and retry with the same key | Rule 5 | supported | Stripe errors: on such a 409 "wait and retry with that key and the same parameters" | |
| 24 | One record per changing request, holding the key, the contents or a fingerprint, and the saved response | What it costs | supported | Leach, Postgres, the key table (key, request parameters, response code and body). Amazon article. The draft, section 2.4 | |
| 25 | "One more write and one uniqueness check, inside the request's transaction" | What it costs | supported with a wording fix | No source states this count. Leach's design inserts the key in its own transaction and writes a recovery point in each later one, so it is several writes across several transactions. Shopify states the cost plainly: "extra database writes ... overhead to every API call" | Replace with: "At least one more write and a uniqueness check on each one." In the ledger, credit Shopify with the overhead and move the count to "Our own reasoning" |
| 26 | A way to release a key whose first attempt died, and a job that deletes old keys | What it costs | supported | Leach, Postgres: the lock timestamp with a timeout; "The reaper". Powertools: a separate in-progress expiry | |
| 27 | Newman: an ID is cheap designed in and painful to add later because it changes what callers send; if optional, only callers who send it are protected | What it costs | supported | Newman: "really painful if you have to retrofit it"; "a change in a client-server protocol"; "If you make these things optional you only get idempotency when people give it to you" | |
| 28 | Keys are deleted, so the guarantee is at most once within that time | What it costs | supported | Stripe errors: "Reusing a key after it's removed can execute a new request". DynamoDB: after 10 minutes the token "is treated as a new request" | |
| 29 | Amazon ends its article saying the approach has real cost and is not right for every service | What it costs | supported | Amazon article, conclusion: "there is cost and complexity ... not right for all solutions" | |
| 30 | SQS first-in-first-out queues: 5 minutes | Rough numbers | supported | Both SQS pages: "5-minute deduplication window" and "5-minute deduplication interval" | |
| 31 | DynamoDB transactions: 10 minutes after the request finishes | Rough numbers | supported | "A client token is valid for 10 minutes after the request that uses it finishes" | |
| 32 | "Powertools, a code library from Amazon": 1 hour by default | Rough numbers | supported with a wording fix | Confirmed for Powertools for AWS Lambda, Python edition: "we expire idempotency records after an hour (3600 seconds)". Powertools exists for other languages, which were not read | Replace the cell with: "Powertools for Lambda (Python), an Amazon code library" |
| 33 | Stripe version 1: at least 24 hours | Rough numbers | supported | Stripe reference: "removes keys after they're at least 24 hours old". Stripe errors: "at least 24 hours" | |
| 34 | Stripe version 2: 30 days | Rough numbers | supported | Stripe v2: "They occur within 30 days of each other" | |
| 35 | The figures are documented settings read on 24 December 2026, and can change | Rough numbers | supported | I read the same figures on the same date | |
| 36 | 30 days is 43,200 minutes; 43,200 / 5 = 8,640; no industry default | Rough numbers | supported | Arithmetic redone and correct | |
| 37 | 100 a second for a day is 8.64 million records; thirty days 259.2 million; at 1 kilobyte about 8.6 and about 259 gigabytes | Rough numbers | own inference | Labelled as illustrative on the page and as ours in the ledger. Arithmetic redone and correct | |
| 38 | A caller retrying for 15 minutes is not protected by a 5-minute window | Rough numbers; self-check 2 | own inference | Labelled in the ledger. Holds; the SQS delivery page makes the same point about its own interval | |
| 39 | No trustworthy figure found for how often duplicates happen or what a key check costs in time | Rough numbers | supported | None of the 22 sources gives one in the passages I read. This is a statement about the search, and I cannot prove an absence | |
| 40 | Key saved and work not done, or the reverse; the defence needs a database with transactions | How it fails | supported | Amazon article as in claim 20. Leach, Postgres, "Non-ACID data stores" | |
| 41 | "Stripe tells callers to stop retrying after 24 hours and to look up what happened instead" | How it fails | supported with a wording fix | Stripe errors: "stop retrying and reconcile the outcome". The page says at its top that this guidance applies to API v1; version 2 has a 30-day window | Replace "Stripe tells callers" with "Stripe's version 1 tells callers" |
| 42 | A fresh key per attempt gives no protection; so does forgetting the key across a restart; save the key first | How it fails; self-check 3 | supported | Stripe errors: "A new key can start a second operation"; "If your application retries across ... process restarts, generate and persist a key" | |
| 43 | LaunchNotes: a scheduled job e-mails a weekly report, hit an error partway, was retried, did not skip people already sent to, and re-sent the whole batch | How it fails | supported | Write-up, "Technical details": the job "errored out and attempted to retry"; it "did not filter out successful sends and retries the entire original batch". "Weekly" is in the incident title | |
| 44 | The write-up is from July 2024 | How it fails | supported | The incident page shows "Jul 19, 2024" and "Jul 20, 2024" in visible text; the write-up's markup agrees | |
| 45 | A job sends to 500, fails at 300, and the retry sends 299 a second copy | How it fails | own inference | Labelled as made up. 300 minus the one that failed is 299 | |
| 46 | PostHog, post-mortem published 2026: a check compared the ID a run carried into a step with the ID on resuming; one job-queue path silently replaced the ID; real runs were judged duplicates and silently ended | How it fails | supported | Post-mortem, "Summary" and "Root Cause Analysis": the queue "silently substitutes a fresh" ID; the resume was judged a duplicate, "silently terminating the workflow" | |
| 47 | 11,920 runs blocked across 33 customer organisations, over 23 days, by PostHog's count | How it fails | supported | Opening paragraph: "33 customer organizations ... 11,920 invocations silently blocked"; "Between March 30 and April 22, 2026"; "23-day detection gap" | |
| 48 | Nothing counted how many runs the check dropped; a customer's support ticket exposed it | How it fails | supported | "deployed without metrics tracking how many invocations were being filtered"; timeline entry of 20 April | |
| 49 | It was a check inside a workflow engine, not an idempotency key | How it fails | supported | Post-mortem throughout | |
| 50 | Make sure the ID survives every hop; count what you drop and alert on a jump | How it fails | own inference | Labelled in the ledger. PostHog says a baseline "would have made the anomalous spike ... visible" | |
| 51 | "Stripe's version 1 replays the saved response, including a saved server error, so retrying a failure with the same key cannot succeed" | Going deeper | supported with a wording fix | Stripe reference: saved "after endpoint execution begins"; "including 500 errors". But failures before execution begins (validation, a concurrent conflict) are not saved and can be retried. "A failure" is too wide | Replace "retrying a failure" with "retrying that error" |
| 52 | Amazon returns an equivalent response reflecting current state: a repeated launch returns the same machine, which may by now be shut down | Going deeper | supported | Amazon article: "semantically equivalent response"; the late retry example where "the instance is now terminated" | |
| 53 | Stripe version 2: a repeat of a success changes nothing; a repeat of a failure runs the failed work again | Going deeper | supported | Stripe v2, "Idempotency", the first two bullets | |
| 54 | An Internet-Draft, version 09 dated 21 November 2026, proposes an `Idempotency-Key` header; it is not a standard | Going deeper; ledger | supported | Datatracker page: "Active Internet-Draft", versions 00 to 09, "Last updated 2026-11-21"; document header "21 November 2026" | |
| 55 | It suggests 409 for a repeat while the original runs and 422 for a key reused with different contents | Going deeper | supported | The draft: "SHOULD reply with an HTTP 422" for reuse "with a different request payload"; "SHOULD reply with an HTTP 409" while "the original request is still being processed" | |
| 56 | Brandur Leach, on his own site while a Stripe engineer, describes named recovery points after each outside call, and passes his own key to a service that accepts one | Going deeper | supported | Leach, Postgres: "Recovery points"; "Our great dev relations team at Stripe"; the charge call passes "our own unique ID". His recovery points follow each atomic phase as well as each outside call | |
| 57 | Shopify's payments engineers describe the same design and one cost: changed code changes recovery points, and old stored requests must still resume | Going deeper | supported | Shopify, "Drawbacks of API Idempotency", second paragraph | |
| 58 | If the other service takes no key and fails unclearly, Leach's cautious choice is to mark the work failed and not retry | Going deeper | supported | Leach, Postgres, "Non-idempotent foreign state mutations": "take the conservative route and fail the operation" | |
| 59 | Jason Maude of Starling Bank said in a 2018 talk that if two copies pick up the same item together both checks pass, and the bank had no good fix yet | Going deeper | supported | Transcript (QCon San Francisco 2018), second drawback: "the idempotency checks will pass on both of them"; "we haven't come up with a good solution yet" | |
| 60 | "A unique constraint on the key closes this, because only one insert can win" | Going deeper | own inference | Labelled in the ledger, not in the body, where it follows Maude's sentence and can be read as his. The reasoning holds when the key is inserted in the same transaction as the work, which the page's second rule already requires. Leach states the mechanism for his own design: "A UNIQUE constraint in the database guarantees that only one request can succeed" | Replace with: "Leach's unique constraint on the key closes this: only one insert can win." Keep the ledger line that the application to Starling is ours |
| 61 | Kafka removes duplicates caused by a sender's own automatic retries | Going deeper | supported | KafkaProducer class description: "producer retries will no longer introduce duplicates"; "application level re-sends ... cannot be de-duplicated" | |
| 62 | An article by Neha Narkhede on Confluent's blog says the guarantee stops at Kafka's edge; a call to an outside service is not covered | Going deeper | supported | "guaranteed within the scope of Kafka Streams' internal processing only"; an RPC call to update remote stores is "not ... guaranteed exactly once" | |
| 63 | "Confluent, a Kafka vendor" | Going deeper | supported with a wording fix | The article's author note calls Confluent "a company backing the popular Apache Kafka messaging system". Kafka is an Apache project; Confluent does not own or sell Kafka itself. "Vendor" can be read as if it did | Replace with: "Confluent, a company that backs Kafka" |
| 64 | What systems provide is delivery at least once plus a receiver that recognises repeats | Going deeper | own inference | Labelled in the ledger. Consistent with the Kafka and Confluent passages | |
| 65 | The three self-check answers | Check yourself | supported | Each restates claims 2, 20, 38 and 42 without adding anything | |
| 66 | Read-next entries: authors, titles, the Stripe post's year (2017), the talk's length | Read or watch next | supported | Stripe blog: "February 22, 2017", Brandur Leach. InfoQ shows 50:50, which the page rounds to 51 minutes. Reading times are labelled as estimates. The entry says the transcript was read, not the video | |
| 67 | "We could not open Pat Helland's articles ..., Kafka's own page on delivery guarantees, or engineering posts by Airbnb and Gusto; the sites refused the request" | Sources, "Not used" | supported with a wording fix | The research log records refusals (403) for Helland, Airbnb and Gusto. For Kafka's page it records something else: a page with no body text, and a guessed address that was not found. That is not a refusal. I did not request these pages | Replace "the sites refused the request" with "the sites refused or returned no text" |
| 68 | Ledger details: authors, titles, publishers, years, versions | Sources | supported | Each confirmed on the source: Featonby (no date shown); RFC 9110, June 2022, three editors; the draft's three authors; PostgreSQL 19; Kafka clients 4.1; Narkhede, 30 June 2017; Newman, QCon London 2025; Maude, QCon San Francisco 2018; Jefferson, 27 August 2019; PostHog, 27 April 2026 | See Ledger findings for two additions |

## Diagrams

- `no-reply-three-ways.svg`: title, description and labels agree with the
  page and with the Stripe post. No factual problem.
- `which-approach.svg`: title, description and labels agree with the table.
  It is the project's own ordering and is labelled so in the ledger.
- Mermaid diagram: agrees with rules 2 and 3. It does not show rule 5 (a
  repeat while the first attempt runs). That is an omission, not an error.
- No figure is copied from a source. I could not compare against the
  sources' own diagrams, which are images.

## Ledger findings

The access levels match the research logs for every row. No claim rests on
`model memory` or `secondary summary`. No talk is implied to have been
watched; the page says twice that transcripts were read and no video was.
The sources in the logs that have no ledger row (KIP-98, two further SQS
pages, Pub/Sub, Buttondown) support nothing on the page.

Corrections, none of which blocks the pass:

1. **LaunchNotes row.** The year no longer needs to rest on markup. Replace
   the last sentence with: "The write-up shows 'July 19th' with no year; the
   incident page it belongs to shows 2024 (confirmed by the fact checker,
   round 1)."
2. **Leach, Postgres row.** "The extra write and check" is not stated by
   this source as a cost. See claim 25: credit Shopify, and move the count to
   "Our own reasoning".
3. **Narkhede row.** The page states that the post was "originally published
   in 2017 and last updated March 2025". Change "2017" to "2017, updated
   2025". The passage the page relies on is in the current text; the page
   does not say who made the update.
4. **RFC 9110 row.** POST being non-idempotent is stated outright only in
   the registry table in section 18.2, which I read. The row may add "and
   the method table in section 18.2 (fact checker, round 1)".
5. **"Not used" paragraph.** See claim 67.
6. **Stripe reference row.** "full text read: the 'Idempotent requests'
   section only" mixes two labels. `docs/sources.md` allows "the whole
   relevant chapter" as a full read, so this is acceptable, and it matches
   the log. No change required.
7. **Levels I can raise.** None. I read passages, not whole works, apart
   from PostHog and LaunchNotes, which are already `full text read`.

## Link findings

All 22 external links return a page, and each page is what the ledger says it
is. The internal link to `which-database.md` and both image paths resolve.

Three links redirect. They work today; updating them is optional:

| Link on the page | Lands on |
|---|---|
| `docs.powertools.aws.dev/lambda/python/latest/utilities/idempotency/` | `https://docs.aws.amazon.com/powertools/python/latest/utilities/idempotency/` |
| `shopify.engineering/blogs/engineering/building-resilient-graphql-apis-using-idempotency` | `https://shopify.engineering/building-resilient-graphql-apis-using-idempotency` |
| `stripe.com/blog/idempotency` | a regional copy of the same post (the path gains a country code that depends on where the request comes from). Leave as it is |

Two links point at "current" or "latest" documentation while the ledger names
a version (PostgreSQL 19; Powertools). They will drift. The PostgreSQL link
can be pinned as `https://www.postgresql.org/docs/19/sql-insert.html`; I did
not request that address.

## Honesty rules

- No copied text beyond short phrases; the page quotes nothing at length.
- No invented numbers. The made-up inputs (100 a second, 1 kilobyte, 500 and
  300, 15 minutes) are labelled as illustrative or made up.
- Numbers carry their conditions, with the two exceptions in claims 32 and
  41.
- Both incidents are first-party accounts. The page says the payment
  examples are hypothetical and that no first-party double-charge report was
  found.

## What I could not check, and why

- Diagrams and embedded images inside the sources: not visible as text.
- The video of either talk: not watched. Transcripts on the talks' own pages
  were read instead.
- Whether Starling later fixed the race: not checked. The page says so.
- The sources listed under "Not used": I did not request them. The page
  rests nothing on them.
- The absence claims (claim 39, and "no first-party account of a double
  charge"): an absence cannot be proved. Nothing I opened contradicts them.
- The reading-time estimates: the page labels them as its own.

## Fixes that matter most

1. Claim 60: mark the unique-constraint sentence as Leach's mechanism, so it
   is not read as Maude's.
2. Claim 51: "retrying that error", not "retrying a failure".
3. Claim 25: do not present "one more write" as a sourced count.
4. Claim 41: say version 1.
5. Claim 63: "a company that backs Kafka".
6. Claims 32 and 67, and the five ledger corrections.
