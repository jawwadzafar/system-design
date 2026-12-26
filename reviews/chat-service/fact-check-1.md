# Fact check: chat-service, round 1

**Verdict: FAIL**

Checked 2026-12-26 against `content/cases/chat-service.md` and its two pictures.
Five claims are not supported, and the 60% figure rests on a site that refuses
AI clients.

Counts, 62 claims: 40 supported, 8 supported with a wording fix, 5 not
supported, 2 could not verify, 7 own inference (three of them with a fault, see
"Reasoning").

## Fixes that matter most

1. **Write-rate figures did not reproduce (claims 31, 46).** The page gives
   6,600 sends a second on 64 connections; five runs here gave 13,100 to 16,600.
   "15,000 sends a second is more than twice what ours did" is then false. Rerun,
   keep the raw output, publish a range with its conditions, and rewrite the
   ten-times paragraph.
2. **InfoQ (claims 41, 59).** Its robots file disallows `ShapBot`, the crawler
   of Parallel's web APIs. Under `docs/sources.md` that is a refusal. I did not
   open the talk. Cut the 60% figure and its ledger row. A first-party
   replacement exists: Slack's
   [Flannel post](https://slack.engineering/flannel-an-application-level-edge-cache-to-make-slack-scale/)
   (2017) says that once clients subscribed to presence only for what was in
   view, the presence events they received fell by a factor of 5.
3. **"11.8 times the rows" (claim 48)** is wrong: 19,200 against 1,500 is 12.8
   times. 11.8 is the number of extra rows per message.
4. **Discord (claim 40).** The square-law growth is stated for servers in
   general, not found "in one very large community".
5. **Alt text (claim 58)** says offline members are handed to the notification
   service. The picture shows no such thing. Cut the sentence or draw it.

## Claims

S = supported, W = supported with a wording fix, N = not supported,
C = could not verify, I = own inference.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | 0.9 x 2 + 0.1 x 100 = 11.8 | Step 2 | S | Arithmetic | |
| 2 | 17,700 member deliveries/s | Step 2 | S | Arithmetic | |
| 3 | Meta described a queue per user in Messenger | Step 2 | S | Meta post: Iris, a totally ordered queue of updates, per user | Optional: add "in 2014" |
| 4 | New rows/s 1,500 and 19,200 | Table | S | 1,500 + 17,700 | |
| 5 | 40 per user is 40 million a day | Step 2 | S | Arithmetic | |
| 6 | About 300 bytes a message with indexes | Step 2 | S | Rerun: 295.6 MB for a million rows | |
| 7 | 12 GB a day, 4.4 TB a year | Step 2 | S | Arithmetic | |
| 8 | 472 million inbox rows a day; 501 against 1 | Step 2 | S | Arithmetic | |
| 9 | Slack sends by request, delivers over WebSocket | Step 3 | S | Slack post: client calls the web app API; gateways hold WebSockets | |
| 10 | 8 servers at 25,000 each | Step 3 | S | Arithmetic; capacity is labelled as supposed | |
| 11 | What one publishes, every subscriber receives | Step 3 | S | Redis pub/sub; 8 of 8 in the rerun | |
| 12 | 12,000 bus deliveries/s; 17,700 per-member publishes | Step 3 | S | Arithmetic | |
| 13 | 100 IDs under 1 KB, 500 are 4 KB | Step 3 | S | At 8 bytes each | |
| 14 | Redis 7: over 150,000 publishes/s, 1,000 B, 8 subscribers | Step 3 | W | Rerun, image `redis:7`: 146,000 to 214,000. Image `redis:7-alpine`: 110,000 to 141,000, never 150,000. The machine was shared | "Between about 110,000 and 200,000, depending on the image and load" |
| 15 | At 5,000 B flat out Redis closed the subscribers | Step 3 | S | Rerun: all 8 closed, both images | |
| 16 | At this rate the database keeps up | Step 3 | S | 13,000 or more on 64 connections against 1,500 | |
| 17 | Matrix calls the client's ID a transaction ID | Step 4 | S | Matrix spec, "Transaction identifiers" | |
| 18 | Lock held to commit, so 8 cannot precede 7 | Step 4 | S | `FOR NO KEY UPDATE`, one function | |
| 19 | Default: each statement sees what had committed when it began | Step 4 | S | Read committed is PostgreSQL's default | |
| 20 | Retry waits, then finds the first attempt | Step 4 | S | Function on the page run: second call returns `dup` true, same number | |
| 21 | A non-member is refused | Code | S | Run: raises `not a member` | |
| 22 | PostgreSQL 16, container, 24 threads, no standby | Step 4 | S | 16.15; 24 threads | |
| 23 | 4.5 million one-to-one, 10,000 groups | Step 4 | S | `schema.sql`; counts confirmed | |
| 24 | 100 connections, one ID 3,000 times, one message | Step 4 | S | `t.sh` rerun | |
| 25 | 3,000 different messages, no gap | Step 4 | S | Rerun: numbers 1 to 3001 with the first | |
| 26 | One conversation: 440 to 500 a second | Step 4 | W | Rerun: 344 to 474 | "About 350 to 500" |
| 31 | One in ten to groups: 1,100 on 8, 6,600 on 64 | Step 4 | N | Five runs: 1,400 to 2,100 on 8; 13,100 to 16,600 on 64 | Rerun and restate |
| 32 | Give 64 connections, not 8 | Step 4 | W | On 8, two of five runs were below 1,500 and one other barely above | Holds; restate from the new figures |
| 33 | Matrix's sync does the same with "limited" | Step 5 | S | Spec, "Syncing": latest events only, marked limited, gap filled by `/messages` | |
| 34 | 10 million memberships, 50 each for 200,000 | Step 5 | S | Count confirmed | |
| 35 | List query 15,500 on 8, 23,000 on 64 | Step 5 | S | Rerun: 15,600 and 22,300 to 22,700 | |
| 36 | 670 checks/s; 3,300 read updates/s | Step 5 | S | Arithmetic | |
| 37 | 16,000 read updates/s on 64 | Step 5 | W | Rerun: 8,700 (first run after load), 16,600, 14,100 | "About 14,000 or more", or give the range |
| 38 | 17,700 pushes, 2,200 per server; 500 rows read | Step 6 | S | Arithmetic | |
| 40 | "Discord found that in one very large community" work grows with the square | Step 6 | N | Maxjourney states it for any server: activity and the fan-out per message both grow with its size. The large community is the later example of what they scaled | "Discord wrote that a server's fan-out work grows roughly with the square of its size" |
| 41 | A Slack talk: presence about 60% of events | Step 7 | C | InfoQ refuses AI clients; not requested | Cut; use the Flannel post (fix 2) |
| 42 | Slack tells clients only about visible users; pushes changes | Step 7 | S | Slack post, Presence Servers | |
| 43 | 6,700 writes, 6,700 requests, 134,000 keys | Step 7 | S | Arithmetic | |
| 44 | 420 and 3,300 list queries/s; drain in 250 s | Step 8 | S | Arithmetic | |
| 45 | 80 servers, 1.2 million deliveries; 120 GB a day | 10x | S | Arithmetic | |
| 46 | 15,000 sends/s is more than twice what ours did | 10x | N | Follows claim 31; the rerun reached 16,600 | Rewrite from new figures |
| 47 | Slack routes a channel by hashed ID; gateways subscribe | 10x | S | Slack post: consistent hashing; gateway servers subscribe to channel servers | |
| 48 | An inbox costs 11.8 times the rows | Objections | N | 19,200 / 1,500 = 12.8 | "12.8 times", or "11.8 more rows per message" |
| 49 | Discord partitions by channel and time window; busy channels hot; a service joins identical reads | 10x | S | Trillions post: channel and bucket; hot partitions; request coalescing | |
| 50 | 400 KB of IDs, 50,000 rows and frames | Check 2 | S | Arithmetic | |
| 51 | Gitter: one server's sockets dropped, "everyone reconnected"; one-server timeout closed good connections | Mistakes | W | Post: the sockets on that one server reconnected; the other servers then closed valid ones | "its users all reconnected at once" instead of "everyone" |
| 52 | Gitter was a chat service for developers | Mistakes | W | The cited post does not say so | Drop "for developers" or cite it |
| 53 | Many clients returning together is a common danger | Mistakes | W | Two incidents do not show how common; not in the own-reasoning list | "A danger seen more than once", or label as ours |
| 54 | Discord 2026: scale-down ended 17% of sessions; gateways out of memory, "then" voice control jammed; drain first | Mistakes | W | Post: gateways in one zone ran out; voice was hit concurrently | "and jammed"; "some gateway servers" |
| 55 | Read-next descriptions and times | Read next | S | Times labelled as estimates; content matches | |
| 56 | We did not watch or listen to any talk | Sources | S | Research log agrees | |
| 57 | Ledger "used for" rows, other than InfoQ | Ledger | S | Each passage found | |
| 58 | Alt: offline members handed to the notification service | Figure 1 | N | `whole-design.svg` has no such box or arrow | Cut or draw it |
| 59 | InfoQ row: "partial read", Bing Wei, 2018 | Ledger | C | Not opened | Remove, or `could not access` |
| 60 | Figure 1 labels and "our own design"; push-rule picture and alt | Figures | S | Both rendered; flow matches the text and `push-or-poll` | |

Own inference, labelled as ours on the page or in its ledger: 27, publish again
on a duplicate; 28, one message in flight keeps the sender's order; 29, a fifth
device costs no stored state; 30, numbered membership entries order joins and
leaves; 39, two standbys with one of two confirming, and why asynchronous
promotion reuses numbers; 61, unread is last number minus read number; 62, the
first-unread push test.

## Reasoning (not blocking, worth fixing)

- **Unread and first-unread push (61, 62).** Joins and leaves take numbers too
  (step 6), so "last number minus read number" counts them, and "read position
  is one behind this message" fails after one. The page also does not say that
  sending advances the sender's own read position. Wording fix: say so, or
  exclude these cases.
- **Duplicate republish.** `recipients` is read at retry time. A member who
  joined after message n would be pushed n, although history reads give only
  numbers after `joined_seq`. Claim 30's "clearly before or after" does not
  cover this path.
- "(step 67, in words here)" in step 7 reads as a drafting note. The case page
  `notification-service.md` exists and can be linked.

## Ledger findings

- The InfoQ row is not honest under the current rule: the source supports no
  claim. Research logged T1, T2 and T3 from the same site; mark them too.
- Levels I can raise, having read the body text (figures not seen): Slack
  Real-time Messaging to `full text read`; Discord voice outage to
  `full text read` (fact checker, 2026-12-26).
- If the Flannel post is used: `partial read`, the pub/sub and lazy-loading
  passages.
- Other levels match the log.
- For the owner: other published pages also cite InfoQ. An earlier review of
  another page raised the same `ShapBot` line. Whether it counts as an AI client
  needs one ruling for the whole site.

## Link findings

- The seven non-InfoQ external links returned 200 and point to what the page
  says. The InfoQ link was not requested.
- Internal page links and the in-page anchor exist.

## Test reruns

Scripts copied to `reviews/chat-service/`: `schema.sql`, `bench.sh` with
`mix.sql`, `hot.sql`, `sync.sql`, `mark.sql`, then `t.sh` and `p.sh`. They
expect to be mounted at `/w` in the container. I found no saved output from the
original runs.

- Containers: `postgres:16-alpine`, `redis:7-alpine` and `redis:7`, started for
  this check and removed. Default settings.
- In a default container, the final `VACUUM ANALYZE` in `schema.sql` failed for
  lack of shared memory; I ran `vacuum (parallel 0, analyze)`.
- A comment in `schema.sql` says 900k pairs; the statements make 4.5 million.
- The machine ran other work (load average about 2 to 11), so these are ranges.

## What could not be checked

The InfoQ talk, for the reason above.
