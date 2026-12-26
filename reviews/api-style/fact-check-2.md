**Verdict: PASS**

# Fact check 2: api-style (step 41)

Checked 2026-12-26. Page at md5 `553bab3e64069abdbcd076f50cd11fc4`. Scope: the
findings of fact check 1 and the claims added or changed since. Claims unchanged
and `supported` in round 1 were not rechecked.

Count: 24 claims. Supported 17. Supported with a wording fix 5. Not supported 0.
Could not verify 0. Own inference 2.

Wording fixes do not block the pass. Do fix 1 (the missing ledger row) before
publishing.

## Fixes that matter most

1. **Keepalive has no ledger row.** "No more often than the server allows" comes
   from the gRPC Keepalive guide, which the page does not list. The Performance
   guide row covers keepalive only for keeping idle connections alive. Add:
   gRPC, [Keepalive](https://grpc.io/docs/guides/keepalive/), full text read by
   fact check 2; keepalive pings, broken connections, the server's limit.
2. **Age limits do not by themselves end a stream.** The same guide gives gRPC's
   age limit a grace period, unlimited by default, so an open stream can
   continue. Fix: "Deploys, and age limits once their grace period runs out, end
   streams".
3. **Deadline passing is narrower than "built in".** The Deadlines guide says
   only some implementations do it. Fix: "many gRPC libraries can pass the
   deadline on for you (in some you switch it on)".

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Short answer, picture, alt text and text now all name batching and the cost limit (R1 #4) | Several | own inference | They agree | none |
| 2 | "A service you can require to use your interface file"; partner who agrees; mobile apps in the other group | Who is calling, pictures | own inference | Holds; grouping is credited in the ledger (R1 #10) | none |
| 3 | Replies link to related things by URL (R1 #6) | In plain words | supported | Nally: clients follow server-issued URLs | none |
| 4 | HTTP services can pass remaining time; gRPC has it built in, some languages switch it on (R1 #13) | A service | supported with a wording fix | Deadlines guide, Deadline Propagation: some implementations; off by default in C++, on in Java and Go | Fix 3 |
| 5 | Deadline on every call meant to finish (R1 #15) | A service, waiting | supported | Deadlines guide; Sheerin | none |
| 6 | Long-lived stream needs keepalive to notice it is dead, no more often than the server allows | Waiting | supported with a wording fix | Keepalive guide: detects broken connections; too many pings get GOAWAY. It checks the connection, not whether the server is still producing | "notice that its connection is dead"; fix 1 |
| 7 | Deploys and age limits end streams; reconnect and recover | Waiting | supported with a wording fix | Keepalive guide: a closed connection fails streams; age grace defaults to infinite | Fix 2 |
| 8 | Any client that reuses connections can pin to one server; gRPC makes it normal | One server | supported | gRPC load balancing post | none |
| 9 | Test: 300/0/0 and 100/100/100 (R1 #34) | One server | supported | Ran the saved `connections.mjs`, Node 24.16: same result | none |
| 10 | Old reconnect setting plus a policy that reconnects on its own made the flood (R1 #35) | Rollout | supported | Datadog: round_robin reconnects automatically; aggressive backoff | none |
| 11 | No standard equivalent of ETag, "update only if nobody else has" (R1 #24) | Costs | supported | Nally: no gRPC mechanism against concurrent overwrite; HTTP has ETag and If-Match | none |
| 12 | GET with cache headers can win caching back; persisted queries keep requests short (R1 #27) | Costs | supported | GraphQL Performance | none |
| 13 | GitHub works the example; 1 + 100 + 5,000 = 5,101; reading them as server lookups is ours (R1 #29, #61) | Rough numbers, ledger | supported | GitHub docs: "This query requires 5,101 requests"; arithmetic redone | none |
| 14 | Field-number result; binary form carries numbers (R1 #44) | Protobuf | supported | Ran `field-reuse.mjs`: `quantity: 4999` | none |
| 15 | A permitted caller may follow links to other records | Authorization | supported with a wording fix | The risk is our illustration; the Authorization page states the remedy, not this scenario | Add to "Our own reasoning" |
| 16 | Check permission in business logic for every object and field reachable | Authorization | supported | Authorization page: business logic layer; decide access for data of the included fields. "Not only where the query enters" is our gloss | none |
| 17 | Nally suggests the OpenAPI style is best seen as remote calls with their own mapping (R1 #53) | Going deeper | supported with a wording fix | Nally offers it as "one way to explain" the similarity, not as the best view | "can be seen as" |
| 18 | All three allow additive change, now listed as ours (R1 #55) | Ledger | supported | Listed | none |
| 19 | Self-check 2: keepalive or heartbeat and reconnect, not a deadline (R1 #57) | Check yourself | supported | Matches the failure section; Keepalive guide | none |
| 20 | Datadog years 2022 and 2024 in ledger (R1 #39) | Sources | supported | Datadog posts, as read in round 1 | none |
| 21 | Deadlines guide row: full text, propagation default only in some languages | Sources | supported | Read in full | none |
| 22 | Authorization row: partial read, the advice used | Sources | supported | Fetched again; see below | none |
| 23 | Splitting callers and reasons credited to Nally, McLarty, Borysov, Garrett (R1 #60) | Sources | supported | Matches round 1's reading of the sources | none |
| 24 | Experiments: plain HTTP/2 forwarder; protobufjs; neither used gRPC (R1 #63) | Sources | supported | Research notes, section 6: saved scripts are reruns, original used protobufjs, version not recorded | Optional: say the saved field rerun uses no library |

## Ledger findings

- Missing row: gRPC Keepalive guide (fix 1). The research notes do not log it
  either.
- The Authorization and Performance rows can stand. Fact check 2 fetched the
  Authorization page and read its advice and recap, so it may be named beside
  staff review 1.
- No claim rests on memory or a secondary summary. No talk or video is implied
  to have been watched.

## Link findings

All external links returned 200. All internal links and both pictures exist.

## Not checked

- Claims unchanged since round 1.
- The Nanda, Dropbox, sennder, Netflix and Stripe passages were not reread;
  their links were checked.
