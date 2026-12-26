**Verdict: PASS**

# Staff review 2: rate-limiting

## Errors from review 1

- **E1, sign-in keyed only by address: fixed.** Failures are also counted
  against the account name, with no hard lock. The picture and its description
  say "both at sign-in", and OWASP is in the sources.
- **E2, which address to trust: fixed.** The address your own proxy recorded,
  never a value the caller can set, and IPv6 by prefix.
- **E3, two tests for failing closed: fixed.** Summary, short answer, body,
  picture and description now turn on harm from an uncounted request. The body
  says "consider", and states that sign-in stops while the store is down.

## Changed text

No new errors. The quiz 2 figures are right (100 + 60 x 15 = 1,000). The script
differs from the one I ran only by a comment line, and
`lua-run-1.md` reports the same results. The gaps from review 1 (concurrency
slot expiry, charging cost afterwards, key naming, autoscaling, jitter, full
store, per-minute promise) are all addressed.

## Notes (none blocks publishing)

- "Reading a stale copy" now reports what GitHub did but no longer says what the
  reader should do.
- "A full store" gives no defence; "size the store and alert on its errors"
  would do.
- The picture's "closed if harmful" is terse; the body and alt text carry the
  exact test.
