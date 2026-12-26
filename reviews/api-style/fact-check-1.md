**Verdict: FAIL**

# Fact check 1: api-style (step 41)

Checked 2026-12-26. Every ledger source was fetched again and read at the passage
used; none refused. Page checked at md5 `5d13846babc2844e5e2f35c0cc5d3c48`
(staff review 1's errors are not yet applied to it).

Count: 62 claims. Supported 42. Supported with a wording fix 10. Not supported 3.
Could not verify 0. Own inference 7.

## Fixes that matter most

1. **#35, Datadog cause.** The page blames a policy that "connects to every
   server". The post tests that explanation and rejects it: the app already had
   one channel per server, so connection count did not change. The difference
   was that the new policy reconnects **by itself** whenever a connection drops
   (the old one waited to be asked), so the old aggressive retry delay now ran
   constantly. Fix: "plus a switch to a balancing policy that reconnects on its
   own".
2. **#29 and #61, the 5,101 sum is GitHub's, not ours.** The GitHub page already
   cited works the same example (100 repositories, 50 issues each, then labels)
   to the same three terms and total, and scores it 51 points. The page says
   "(derived)" and lists the sum under "Our own reasoning, not taken from a
   source". Credit GitHub, drop it from that list, and put it in the GitHub
   ledger row. GitHub counts these requests to price a query; applying it to
   "the server looks up each list separately" is ours.
3. **#24, ETag.** Nally's point is that gRPC lacks a standard way to stop two
   updates overwriting each other (HTTP's ETag with If-Match). The page glosses
   ETag as "only if changed", which is the caching use he does not discuss. Fix:
   "(a version tag that lets a caller say: update only if nobody else has)".

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Default to HTTP and JSON; decide per caller | Short answer, summary, learned | own inference | Listed as our rule | none |
| 2 | Three reasons for gRPC | Short answer, service section, pictures | supported | Podcast, Borysov: compact encoding, deadline propagation, streaming. "Measured" is ours and listed | none |
| 3 | GraphQL for differing mixes, many callers | Short answer, everyone else | supported | Podcast, Garrett; Byron | none |
| 4 | Three GraphQL conditions | Short answer, section, picture | own inference | Short answer, picture and alt text name only the cost limit; the text also requires batching | Make them agree |
| 5 | API, caller, endpoint definitions; most people call HTTP+JSON REST | In plain words | supported | Nally: "REST" used more broadly than the strict style | none |
| 6 | Strict REST: replies link to next actions; most skip it | In plain words | supported with a wording fix | Nally: the mark is that clients follow URLs the server hands out; he does not speak of "actions" | "link to related things by URL" |
| 7 | gRPC: interface file, protobuf, generated code, HTTP/2 | In plain words | supported | Core concepts; LB post | none |
| 8 | GraphQL: typed schema, query names fields, reply same shape | In plain words | supported | Byron; podcast, Garrett | none |
| 9 | First picture and alt text | Picture | supported | As 5 to 8 | none |
| 10 | Two groups of callers | Who is calling | supported with a wording fix | Not only ours: Nally separates internal APIs where you control every client from public ones; McLarty (podcast) picks REST for unknown consumers; Borysov warns off gRPC where consumers cannot use generated clients | In the ledger note credit these; only the order and picture are ours |
| 11 | Browser cannot speak native gRPC; gRPC-Web with a proxy | Who is calling | supported | Brandhorst 2019: a proxy is mandatory in the spec; in-process variants exist | none |
| 12 | Stream: many messages in either or both directions | Service | supported | Core concepts, four call types | none |
| 13 | gRPC can pass the deadline down the chain | Service | supported with a wording fix | gRPC Deadlines guide: some implementations only; on by default in Java and Go, must be enabled in C++. That guide is not in the ledger; the podcast says propagation is built in | "has this built in (in some languages you must switch it on)"; add https://grpc.io/docs/guides/deadlines/ |
| 14 | Spread requests, not only connections | Service | supported | LB post | none |
| 15 | Set a deadline on every call | Service, waiting section | supported with a wording fix | Sheerin: always set one. A deadline bounds the whole call, so it ends a healthy long-lived stream; self-check 2 implies an exception | "every call that is meant to finish" |
| 16 | OpenAPI describes HTTP APIs and generates callers | Service | supported | Nally | none |
| 17 | HTTP+JSON needs only general tools; matters most with strangers | Everyone else | supported | Nally, on public APIs | none |
| 18 | Try a screen-shaped endpoint first | Everyone else | own inference | Listed; holds | none |
| 19 | Decision picture and alt text | Picture | own inference | Labelled. See 4 | See 4 |
| 20 | Each style is another contract; keep a working API | After picture | own inference | Holds | none |
| 21 | Server fixes reply shape: several calls or unused fields | Costs | supported | sennder; Garrett | none |
| 22 | Stripe 2017: compatible changes free, breaking ones behind dated versions, more code | Costs | supported | Stripe, rolling versions and closing section | none |
| 23 | Generated code in every build; proxies do much less (2020) | Costs | supported | Nally, dated 2020-04-11 | none |
| 24 | No standard equivalent of ETag, "only if changed" | Costs | not supported | Nally: ETag and If-Match against lost updates | Fix 3 |
| 25 | Dropbox 2019: much built around gRPC | Costs | supported | Courier post, 2019-01-08 | none |
| 26 | GraphQL usually POST; HTTP caches and CDNs do not normally reuse | Costs | supported | Serving over HTTP; Performance (GET is cacheable by default) | none |
| 27 | GET with persisted queries wins much back; definition | Costs | supported with a wording fix | Performance: GET helps caching only when the server sends cache headers; persisted queries are for URL length | Add "with cache headers"; "much of" is stronger than "can help" |
| 28 | No trusted speed or size comparison | Rough numbers | supported | A statement about this project's research; nothing on the page contradicts it | none |
| 29 | 100 + 5,000 + 1 = 5,101, "(derived)" | Rough numbers | not supported | Arithmetic right; GitHub docs, node and rate limit section, print the same sum | Fix 2 |
| 30 | N+1; batching gives about one lookup per level | Rough numbers | supported | GraphQL Performance; "per level" is ours and listed | none |
| 31 | So counting requests does not limit load | Rough numbers | supported | GraphQL Security, rate limiting | none |
| 32 | GitHub: points, 5,000 an hour per user, 1 to 100, 500,000, 10 seconds | Rough numbers | supported | GitHub docs: primary limit, node limit, timeouts ("items" are nodes; 10 seconds applies to any API request) | none |
| 33 | HTTP/2 long-lived; connection balancer picks once | One server | supported | LB post | none |
| 34 | Our test: 300/0/0 and 100/100/100 | One server | supported | Rewritten and rerun by the checker on Node 24.16: same result. Script is not in `research/api-style/` | Save it there |
| 35 | Datadog: reconnect setting plus policy "that connects to every server" made the flood | Client settings | not supported | Post rejects connection count as the cause | Fix 1 |
| 36 | Databricks 2026: 3 to 5 times | One server | supported | Slides: "in some cases", pods, query rate | none |
| 37 | Defences: per-request balancer or client balancing | One server | supported | LB post | none |
| 38 | Datadog closes connections after 5 minutes so new servers get traffic | One server | supported | Mesh post (2024): maximum connection age of five minutes, forcing DNS re-resolution | none |
| 39 | Datadog trouble began 2021; rollouts errored; removed servers still called | Client settings | supported | Post dated 2022-04-13; errors from September 2021 | Add the post's year (2022) to the ledger row |
| 40 | Filled a cloud network table, then DNS failed; restoring default delay part of fix | Client settings | supported | VPC connection tracking; custom reconnect parameters removed, next rollout clean | none |
| 41 | Treat client settings as part of server rollouts | Client settings | own inference | Listed; follows from the post | none |
| 42 | Default deadline effectively very large | Waiting | supported | Sheerin | none |
| 43 | Ends can disagree; make writes safe to repeat | Waiting | supported | Sheerin; the advice follows | none |
| 44 | Bytes carry numbers not names; reuse decodes silently | Protobuf | supported | proto3 guide; checker rebuilt the bytes by hand (field 2 varint 4999). Binary form only. Script not saved | "the binary form carries"; save the script |
| 45 | Never change or reuse; `reserved` | Protobuf | supported | proto3 guide | none |
| 46 | Reply with data gets success status despite errors | Success that failed | supported | Serving over HTTP, status codes (draft spec, a "should") | none |
| 47 | Count errors by operation | Success that failed | own inference | Listed | none |
| 48 | Paginate; limit depth, breadth, repeats, batches; cost analysis; approved list for own apps | One query | supported | GraphQL Security | none |
| 49 | sennder: about three years, two reasons, one endpoint per use case | Going deeper | supported | sennder 2019 | none |
| 50 | Netflix: many teams, one graph, gateway; inconsistency, no standard errors, learning barrier; gRPC for backend | Going deeper | supported | Shikhare transcript, 2022 (InfoQ page Dec 2022; QCon Plus Nov 2022). A talk, not an incident | none |
| 51 | Stream cannot be moved, harder to debug, use for sequences | Going deeper, self-check 2 | supported | Performance guide; it says use streams only for substantial benefit | none |
| 52 | GET safe; GET, PUT, DELETE idempotent; only if honoured | Going deeper | supported | RFC 9110 9.2.1, 9.2.2 | none |
| 53 | Nally argues most so-called REST is RPC with own HTTP mapping | Going deeper | supported with a wording fix | He says this of the OpenAPI style, offered as one way to see it, not a flat claim | "suggests that the common OpenAPI style is best seen as..." |
| 54 | He prefers linking style, calls it minority | Going deeper | supported | Nally | none |
| 55 | All three allow additive change; old installed apps | Going deeper | supported with a wording fix | Byron (three years of app releases) covers GraphQL; the three-way statement is ours and not in the own-reasoning list | Add it to the list |
| 56 | Self-check 1 | Check yourself | supported | Follows from the rule | none |
| 57 | Self-check 2: deadline or another way | Check yourself | supported with a wording fix | A deadline does not suit a stream meant to stay open (see 15) | Name keepalive or a heartbeat, and reconnect |
| 58 | Self-check 3 | Check yourself | supported | LB post; Datadog mesh post | none |
| 59 | Read-next: titles, times labelled estimates, read in full or part | Read next | supported | Titles and links match | none |
| 60 | Ledger rows: access and use | Sources | supported with a wording fix | See ledger findings | See below |
| 61 | "Our own reasoning" includes the 5,101 sum | Sources | (counted with 29) | GitHub docs | Fix 2 |
| 62 | Reasons for gRPC follow Borysov; GraphQL off service calls follows Garrett | Sources | supported | Podcast transcript | none |
| 63 | Experiments: plain HTTP/2, protobufjs, one machine; left-out list | Sources | supported with a wording fix | protobufjs version and scripts are not recorded in the research notes | Record them |

(#61 is counted under #29, so 62 claims are counted.)

## Ledger findings

- Access levels match the research logs. No claim rests on memory or a
  secondary summary; the LinkedIn report is not used. No talk or video is
  implied to have been watched.
- Levels may be raised by the fact checker: Nally, full text read with no lines
  cut; Datadog incident post, all prose read (not code or figures).
- GitHub row: add the 5,101 worked example.
- Add the Datadog post years (2022 incident, 2024 mesh) and, if #13 is taken,
  the gRPC Deadlines guide.
- Honesty rules: no copied text of length, no copied figures, numbers carry
  conditions, both incidents and accounts are first-party.

## Link findings

All external links returned 200 (the Stripe address redirects to a regional
copy of the same post). All internal links point to existing files.

## Not checked

- The video of either InfoQ item, and the pictures inside the blog posts.
- gRPC-Web support today (the page already lists this as left out).
- The protobufjs run itself: the encoding was checked by hand instead.
