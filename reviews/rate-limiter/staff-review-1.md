**Verdict: FAIL**

Page: `content/cases/rate-limiter.md`. Round 1. Four errors, all with small fixes. The script, the two-bucket atomicity, the sizing table, the clock analysis, the shard count and the check yourself arithmetic hold up.

What I ran (my own `redis:7` container, 7.4.12, stopped afterwards):

- The printed script loads and returns `{0, 0}`.
- `redis-benchmark`, 50 and 200 connections: about 84,000 to 89,000 two-bucket calls and 118,000 to 121,000 one-bucket calls a second. This is above the page's figures on the same kind of machine, so its sizing is not optimistic.
- 400,000 two-field hashes with expiry: `MEMORY USAGE` 112 bytes per key, `used_memory` growth about 157 bytes per key.

## Errors

### 1. Rolling out by share of accounts removes the limit from everyone else (step 5)

`accounts: 100%` is "share who get it", and each rule has one `rate` and one `burst`. Scenario: a team tightens `reports` from 5 to 3 and, following "then a share of accounts", sets `accounts: 10%`. The other 90% now have no report limit at all. On the text message rule, 90% of accounts can send paid messages with no route limit. "So that each sees one version" suggests the others keep the old values, but the file cannot say what those were.

Smallest fix: narrow the sentence to new rules, and add one sentence: "To change a rule that is already on, keep the old values in the file for the accounts outside the share; `accounts` alone would leave them with no limit." Renaming or adding a second entry also starts fresh buckets, so keep the name.

### 2. "This never refuses a request the store would have allowed" is false when costs differ (step 8)

The script takes a cost, and "the service sets each request's cost". The note records only the bucket and the end of the wait. Scenario: the account bucket holds 2 tokens, an export costing 10 is refused, and the service notes the account bucket. A request costing 1 arrives. The store would allow it; memory refuses it. With a slow refill (an hourly rule), this blocks cheap requests for a long time.

Smallest fix: "Note the cost too, and refuse from memory only requests that cost at least as much." The picture's "Known to be empty?" can stay.

### 3. "About 500 calls instead of 10,000" is far too low, as the page's own test shows (step 8)

The estimate leaves out requests already in flight. Applied to the page's test (4 processes, limit 50, 3 seconds), the same method gives at most about 4 x 50 x 3 refused plus 250 admitted, roughly 850 calls. The test made 2,000 to 2,300.

At the runaway rate it is worse, because the excess grows with the store's round trip. Each process receives 2,500 requests a second and, each time its note expires, forwards every one until the next refusal returns. My arithmetic: about 1,000 calls a second in total at a 1 ms round trip, about 3,000 at 5 ms and 5,000 at 10 ms. A reader sizing a hot account on 500 is out by up to ten times.

Smallest fix: replace the sentence with "With no requests in flight it would be about 500; each millisecond of round trip lets more through, so expect from about a thousand to several thousand, still well under 10,000." Change "made the calls exceed the simple estimate" to say by how much (about 2.5 times).

### 4. The memory figure undercounts by about half (step 4)

104 bytes is what `MEMORY USAGE` reports for one key. It does not count the key's share of the main and expiry tables. In my run, Redis's `used_memory` grew by about 157 bytes per key with an expiry, so 400,000 keys take about 63 megabytes, not 42. The conclusion (one primary) does not change, but a reader who copies the method for an hourly rule will set the memory limit too low.

Smallest fix: "Measured by the growth in Redis's used memory, about 160 bytes each with a short key name, so about 65 megabytes. Longer names add to it."

## Gaps

1. **Nothing performs the takeover (step 4, step 6, picture).** A primary and a replica do not fail over by themselves. Read literally, the reader runs both and gets no takeover: `deny` routes answer 503 until a person acts. Say "with Redis Sentinel or a managed service that promotes the replica, and clients that find the new primary". The research notes (W1) record that Envoy's service supports Sentinel.
2. **Only silence is handled, not errors.** After a takeover or a full store, Redis answers quickly with errors (`READONLY`, `OOM`, `LOADING`). State that a store error is treated like no answer and counts towards the breaker.
3. **A route under two rules with different `if_uncounted`.** The text message route falls under the account rule (`allow`) and its own (`deny`). Step 6 and both pictures speak of "allow rules" and "deny rules" as if a request had one. Add: "If any rule on the request says `deny`, refuse." Without it, an implementer can count locally for the account rule and send the paid message.
4. **The client backstop.** A tenth of a rule with a burst under 10 is a burst under 1, which refuses everything on an `allow` route; say "at least 1". An account whose traffic reaches only a few servers gets a tenth or a few tenths of its limit while the service is silent, which is worth one sentence beside "ten times the limit".
5. **How the file, and changes to it, reach the service processes and the clients.** The brief asks for changes without redeploying, step 5 says "a change is a deploy", and the client "must know each route's `if_uncounted` in advance". One sentence: the file is published, the services reload it, and clients fetch the route list from the service and keep the last copy. Say that this is a deploy of the file, not of the six services.

## Notes

- Shadow mode adds a call per matched request. At peak that can double calls to 40,000, about 60% of the lower test figure. Worth a number beside "adds store calls".
- At ten times the load, the backstops grow with the server count: 1,000 servers at a tenth each is 100 times the limit.
- A remembered refusal outlives an operator deleting a bucket to unblock a customer. This matters only for slow rules.
- "Drop notes when the store takes over" assumes the service can detect a takeover. A changed connection address is one way. The harm of missing it is small.
- The text message limit of 1 a second still allows 86,400 paid messages a day per account. That is the brief's number, not the design's fault, but "guards money" may read as more protection than it is. A daily cap is the usual second rule.
