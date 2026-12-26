**Verdict: PASS** (comprehension, round 1, step 50). No blocking confusion from the top through "How it fails".

## Short answer, restated

Give each account (or, before you know the caller, address) a token bucket that refills at a set rate and holds a set burst, checked and decremented in one atomic step in a shared store, and tell refused callers when to come back. If the store is down, let requests through with a rough per-server limit and an alert, unless uncounted requests do real harm, in which case consider refusing.

## Confusions, in page order

| Section | Words | Problem | Severity |
|---|---|---|---|
| When to choose what, concurrency | "Give each slot an expiry" | "Slot" was never introduced. I guessed it is one of the N in-progress places, held in some store. | slowing |
| How to count, table | "This window plus part of the last" | Which part of the last window, and how is it chosen? I cannot tell why it is an estimate, and could not implement or pick it with confidence. | slowing |
| How to count, table, and Check yourself 2 | "Choose it when: You promise 'N a minute'" | The table sends a per-minute promise to the sliding window estimate. Quiz 2 solves the same case with a token bucket. I do not know which is recommended. | slowing |
| How to count | "If the thing behind you needs smooth input, use a leaky bucket" | The leaky bucket is not explained here. The only explanation is in "Going deeper". I cannot act on this or say how it differs from a token bucket. | slowing |
| Which key | "account or API (programming interface) key" | "Key" already means the thing counted by, then also an API key, and later a Redis key. | minor |
| Which key | "slow down or challenge instead" | "Challenge" is not explained. I guessed a CAPTCHA or second factor. | minor |
| Where the count lives | "shared for published or small limits, local for high-volume safety limits" | "Safety limit" is undefined, and no reason is given why small limits need a shared store. I had to work out that a small number divided by the servers leaves almost nothing each. | slowing |
| Script notes | "needs Redis 5 or later, because it writes after reading the time" | Asserted, not explained. Why would reading the time affect writing? | minor |
| When the store is down | "a loose local bucket", "a strict local limit" | No guide to how loose or strict, for example relative to the normal limit or the server count. I could not set the number. | slowing |
| The picture | "local share if rough", "closed if harmful" | Too clipped to read alone: what is rough, and what is harmful? | minor |
| Rough numbers, Memory | "64-byte states" | "State" means one key's record, which I had to infer. It is also unclear whether this says anything about Redis, which the page uses. | minor |
| How it fails, store | "no automatic failover" | Not explained. Guessable. | minor |
| How it fails, stale copy | "had the application ignore expired data, and built refusal headers from the first read" | I could not follow the fix. What expired data, why would a replica serve it, and which is the "first read"? The closing advice (make the message match the decision) is clear. | slowing |
| How it fails, old limits | "which layer refused" | The page does not say what the layers are (gateway, application, and so on). | minor |

## Terms used before explained, or never explained

- "key" (short answer, explained in "In plain words")
- "slot"
- "window" (used in the table and never defined; guessable)
- "leaky bucket" (explained only in "Going deeper")
- "safety limit"
- "challenge"
- "report-only mode" (guessable)
- "evicts", "failover", "primary"
- "state" (NGINX memory)
- Going deeper only: "overshoot", "off the request path", "lease"

## Check yourself

Caveat: I read the page as Markdown source, so the answers were visible before I could answer. These matches are weaker evidence than a blind attempt.

1. 20 served, 10 refused; the next token arrives in 0.2 s and the script reports a wait of 1 s. Matches.
2. In a shared store with a one-step update, because a split of 125 each is unfair when requests land unevenly. Fail open with a local backstop. Matches. The point about burst plus 60 times rate follows from "Rough numbers", though it conflicts with the table as noted above.
3. The key is wrong, probably everyone shares the proxy or load balancer address. Matches.

## Pictures

- **Flow diagram (request, token left?, serve or refuse):** clear, and readable at phone width in light and dark.
- **Decision picture (four boxes):** the four choices in order: key, method, store, failure. Readable in light and dark. The second lines are clipped. It puts the key before the counting method, while the headings above do the reverse. It also leaves out what a refused caller is told.
- **Code block and table:** both fit the phone width and are readable.
- Screenshots viewed: light 01 to 11, dark 02, 04, 05 and 06. None blank.

## Where I would stop

After the decision picture. By then I would have the method, key, store and failure choices, and they appear complete and consistent. I would have "say when to retry" but not how: 429, `Retry-After` and backing off with randomness appear only at the very end of "How it fails". I would also miss testing the key behind the real proxy and report-only launch, which looked like the most practical advice on the page.

## Layers

I could follow everything through "How it fails"; the replica-read fix was the only hard spot. "Going deeper" mostly holds. It thins out at "updates counters off the request path" and at GCRA ("the time the next request is expected"), where I could not see how one timestamp replaces a balance.

## Three changes that would help most

1. Explain the leaky bucket and the sliding window estimate where they are offered, and reconcile the "N a minute" row with quiz answer 2.
2. Give a way to choose the numbers for the local backstop and the strict local limit, and say why small limits need a shared store.
3. Rewrite the stale-copy bullet so the cause and fix can be followed, or cut the fix to its lesson.
