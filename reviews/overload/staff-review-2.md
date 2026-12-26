**Verdict: PASS**

Staff review of `content/decisions/overload.md`, round 2 (confirming fixes),
2026-12-26. No error stands.

## Errors from round 1

- **E1, "accepted or refused everywhere": fixed.** The text now says servers
  tend to refuse the same kinds of request first, and that a busier server can
  refuse what an idle one accepted. "Independently" was also added to the
  (1 - p)^K sentence, which is right.
- **E2, the queue branch under lasting overload: fixed.** The bullet now says a
  queue works only if arrivals later fall, and says what to do if they do not.
  The short answer and question 1 carry the same condition.

## Gaps from round 1

All five are addressed: the do-not-retry signal and the no-retries assumption;
the load test sets the working limit with the queue on top; the source of the
caller's time limit; useless late work, and "also" on backpressure; and the
run treating all requests as critical. The notes on the sketch's check-and-count
step and on the picture omitting backpressure are covered too.

## Changed text

No new error. The changed Slack, Grafana and autoscaling sentences agree with
the research notes and with their defences.

One small thing, not blocking. "If nobody is waiting and a late result is
useless (fetching a page early), drop it" sits beside a table that admits the
same example, as background work, until half the places are taken. A literal
reader could drop every early fetch, even on an idle server. Suggested wording:
"do not queue it: do it now if there is room, or drop it."
