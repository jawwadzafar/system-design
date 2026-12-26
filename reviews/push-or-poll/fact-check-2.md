# Fact check: push-or-poll, round 2

**PASS**, with one ledger row to add and two wording fixes. Checked 2026-12-26.
Scope: claims added or changed since round 1, the round 1 wording fixes, and
the ledger.

Counts (23 claims): supported 11, supported with a wording fix 3, own
inference 9, not supported 0, could not verify 0.

## Fixes that matter most

1. #12: the ledger has no source for "page code cannot see them". Add a row:
   WHATWG, [WebSockets](https://websockets.spec.whatwg.org/), partial read,
   "ping and pong not exposed to page code" (read by the fact checker,
   2026-12-26).
2. #16: `Last-Event-ID` is sent only on the browser's own reconnect, not when
   your code closes the stream and opens a new one, which the sentence before
   now suggests doing.
3. #23: the flowchart box says "T in seconds"; the text says several seconds
   or more.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Push goes through the phone platform's service (Apple's or Google's) | In plain words | supported | Round 1 fix applied; Android and Apple sources as before |  |
| 2 | Connect, wait for subscription, then read, in both cases | Catch up | own inference | Listed. Round 1 fix applied. Holds. |  |
| 3 | Slack sends chat messages by requests, delivers by WebSocket | Q4 | supported | Round 1 fix applied (Real-time Messaging, as read in round 1) |  |
| 4 | Long polling as fallback | Q4; own list | own inference | Now listed. Holds. |  |
| 5 | Poll test is for T of several seconds or more; about a second or a steady stream goes to 4 | Q3; short answer; own list | own inference | Listed. Holds. A T of 2 to 3 s is left to the reader. |  |
| 6 | Frequent polling costs battery and data on a device | Q3 | own inference | General reasoning, not in the own list. Uncontroversial. |  |
| 7 | A held connection meets T only while nothing is lost; with the slow read a loss can last 5 minutes | Catch up; Rough numbers | own inference | Listed (slow timer). Holds, "about" allowing for the random offset. |  |
| 8 | The hint carries the number; reread if the replica returns an older one | Catch up | own inference | Listed. Holds. |  |
| 9 | Netflix: probably raise the balancer's idle timeout | What it costs | supported | Zuul wiki ("probably also need"), round 1 |  |
| 10 | Slack, 2021: each reload of the earlier balancer kept old processes for hours | What it costs | supported | Envoy post, round 1 |  |
| 11 | Expect a heartbeat the client's code can see; reconnect after three missed | Dead connection | own inference | Listed. Holds. |  |
| 12 | Ping and pong check liveness, but page code cannot see them | Dead connection | supported with a wording fix | RFC 6455 5.5.2 (liveness). WHATWG WebSockets, Ping and Pong frames: "not currently exposed in the API". True, but that standard is not in the ledger. | Add the ledger row (fix 1). |
| 13 | After a dropped stream the browser reconnects on its own timing | SSE resume | supported | WHATWG 9.2.2-9.2.3: implementation-defined reconnection time, optional extra backoff |  |
| 14 | Send different `retry:` values, or close and reopen yourself | SSE resume | supported | `retry` field sets the reconnection time; `close()` sets the state to CLOSED. The advice is own. |  |
| 15 | After an error status such as 503 it stops for good; code must reopen | SSE resume | supported | WHATWG: status not 200, or not `text/event-stream`, then "fail the connection"; a failed connection goes to CLOSED and is not retried |  |
| 16 | On reconnect it sends the last event ID in `Last-Event-ID` | SSE resume | supported with a wording fix | WHATWG "reestablish the connection": the header comes from the EventSource object's own last ID, which starts empty on a new object | "When the browser reconnects itself, it sends back..." |
| 17 | 204 stops reconnecting; comment about every 15 s; send a real message as heartbeat | SSE resume | supported | WHATWG 9.2.1 and authoring notes (says "legacy" proxies) |  |
| 18 | Sender records the job in the change's transaction (jobs table) and limits calls in progress per receiver | Webhook defence | own inference | Listed. queue-or-log describes adding the row in the same transaction. Holds. |  |
| 19 | nginx's 60 s applies when your server sends nothing | Rough numbers | supported | Round 1 fix applied (nginx WebSocket page) |  |
| 20 | On Android, FCM discards stored messages at the limit of 100 | Push | supported | Round 1 fix applied (collapsible messages page) |  |
| 21 | Self-check 2: WebSocket, positions up, jobs down | Check yourself | own inference | Consistent with question 4 |  |
| 22 | Convex postmortem: full text read | Sources | supported | Read the whole article again (fact checker, 2026-12-26); the Convex claims hold |  |
| 23 | Picture, alt text and `desc` for question 3 | SVG four-questions | supported with a wording fix | Alt and `desc` match the text. The box label reads "(T in seconds, no steady stream)". | "(T a few s or more, no steady stream)" |

## Ledger findings

- Convex "full text read": honest. `research/push-or-poll/talks-and-incidents.md`
  logs a partial read (`written-sources.md` does not list the source). The
  level was raised on the fact checker's own read, recorded in round 1 and
  repeated here, as the skill allows. The table does not say who read it; the
  review files do. No change needed to the page.
- One supporting source is missing from the table: WHATWG WebSockets (#12).
- The WHATWG server-sent events row matches the log (`partial read`).
- No row rests on memory or a secondary summary.

## Links

The server-sent events and Convex links resolve and hold what the page says.
Internal links, including read-replicas and queue-or-log, resolve. Other
external links were not rechecked; round 1 checked them.

## Not checked

Claims unchanged since round 1. The flowchart was read from its SVG source,
not rendered. With no earlier copy of the page, changed claims were found by
comparing the text with round 1's claim table and the staff reviews.
