**Verdict: PASS**

# Fact check: rate-limiting, round 2 (2026-12-26)

Both unsupported items from round 1 are fixed, as are its wording fixes. The
claims added since are supported or are labelled as our own reasoning. Two
small wording fixes remain; neither blocks. Scope: round 1's findings and text
added or changed since. Pages were downloaded again and their text read.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | GitHub: replica read, primary write; kept replica reads, app ignores expired data, headers from first read | Quietly wrong | supported | GitHub post, "Fix 2" | none |
| 2 | GitHub ledger row no longer says middleware; Stripe row does | Sources | supported | Stripe: "Hook the rate limiters into your middleware stack safely" | none |
| 3 | Fail closed or open turns on harm from an uncounted request | Summary, short answer, body, SVG, alt text | own inference | Consistent in all places, listed | none |
| 4 | Sign-in: count failures against the account name; address is not enough | Which key, SVG | supported | OWASP, "Account Lockout": counter tied to the account, not the source IP, because attempts can come from many addresses | none |
| 5 | No hard lock; slow or challenge | Which key | own inference | OWASP warns lockout can be used to deny service and describes exponential lockout. Listed | none |
| 6 | Address your own proxy recorded; IPv6 by prefix (commonly /64) | Which key | own inference | Holds, listed | none |
| 7 | Each concurrency slot needs an expiry | What | own inference | Holds, listed | none |
| 8 | Local share must change with the number of servers | Where | own inference | Follows from the division; listed (autoscaling) | none |
| 9 | Name the key by limit and caller; never take cost from the caller | Script | own inference | Holds, listed | none |
| 10 | Needs Redis 5 or later, as it writes after reading the time | After script | supported | Redis, "Scripting with Lua", script replication: effects replication default from 5.0. GitHub post says the same of TIME | none |
| 11 | A script runs as one step | Where | supported | Redis: "guarantees the script's atomic execution" | none |
| 12 | Script behaviour | Script | supported | Only a comment line changed; `lua-run-1.md` reports the run. Not rerun by me | none |
| 13 | Fail closed: sign-in stops while the store is down; strict local limit is a third choice | Store down | own inference | Holds, listed | none |
| 14 | A full store that rejects writes errors on new keys; fail open then opens | Quietly wrong | own inference | Holds. Redis eviction docs: `noeviction` returns an error | none |
| 15 | A replica taking over may lack the newest counts | Quietly wrong | supported | Redis "Replication": asynchronous; writes can be lost in failover. Extra tokens is own, listed | none |
| 16 | Back off with some randomness | Refused callers | own inference | Holds, listed | none |
| 17 | A limit lowered later can break a working program | Costs | own inference | Holds, under "limits as a contract" | none |
| 18 | Leaky bucket if the thing behind needs smooth input | How | supported with a wording fix | NGINX supports the pacing. The advice is ours and is not in the own-reasoning list | Add it to the list |
| 19 | NGINX delays excess requests up to a set burst | Deeper | supported | NGINX `limit_req` | none |
| 20 | 125 MB is NGINX memory | Numbers | supported | NGINX state sizes; arithmetic | none |
| 21 | Envoy documents a local bucket before a shared limit service | Deeper | supported | Envoy, Global rate limiting | none |
| 22 | Cloudflare: store could not practically update a leaky bucket in one step | Deeper | supported | Cloudflare post and footnote on compare-and-set | none |
| 23 | Moore: concurrency limiting "can be better" | Deeper | supported | Abstract: "can be a superior way" | none |
| 24 | If Retry-After is sent with the draft headers, it wins | Deeper | supported | Draft 12: Retry-After "MUST take precedence" over RateLimit | none |
| 25 | Quiz 1: token back after 0.2 s, script says 1 | Quiz | supported | Arithmetic; script uses `ceil` | none |
| 26 | Quiz 2: up to 2,000 in first minute; 100 + 60 x 15 = 1,000 | Quiz | own inference | Arithmetic correct | none |
| 27 | Ledger rows: Redis, OWASP, both Envoy pages | Sources | supported with a wording fix | Content matches. The Redis row has no URL; `docs/sources.md` asks for a link | Link https://redis.io/docs/latest/develop/programmability/eval-intro/ and https://redis.io/docs/latest/operate/oss_and_stack/management/replication/ (both 200) |

## Counts

27 claims: supported 14, supported with a wording fix 2, not supported 0,
could not verify 0, own inference 11.

## Ledger findings

- Add the two Redis URLs (claim 27).
- OWASP row is accurate. I also read the "Account Lockout" section, so it can
  say "partial read, by the staff reviewer and the fact checker".
- The research notes do not log the OWASP sheet or the two Redis pages (they
  log a different Redis page). The ledger names who read them.
- Add the leaky bucket advice to the own-reasoning list (claim 18).

## Link findings

The OWASP, Redis, Envoy, GitHub, Stripe, Cloudflare, NGINX, IETF and Moore
pages returned 200. Other links are unchanged since round 1.

## Not checked

- The Lua script was not rerun.
- The SVG was read as source, not rendered.
