**Verdict: FAIL**

# Staff review 1: rate-limiting

The Lua script works as printed on Redis 7 (throwaway container, no network):

- 30 calls against 5 a second, burst 20: 20 returned 0, 10 returned 1.
- 200 concurrent calls against a burst of 50: exactly 50 allowed.
- Cost above burst returned -1. The key had a TTL.

The page's arithmetic (650, 5 seconds, 200 at the window edge, 20 across two
servers, 125 MB, quiz shares) is right. The errors are in the advice around the
script.

## Errors

### E1. Sign-in limits keyed only by address do not stop password guessing

"Which key" says: before you know who is calling, "for sign-in and anonymous
traffic, use the network address". The picture says the same.

Scenario: an attacker guesses one account's password from thousands of
addresses. Each address stays under its limit, so the account gets unlimited
guesses. The page names password guessing as the case worth failing closed for,
yet its key rule does not protect against it.

Smallest fix: at sign-in, also count failures by the account name being tried,
as well as by address. Add that a hard lock on that count lets a stranger lock
the owner out, so slow or challenge instead. Source: OWASP Authentication Cheat
Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
("The counter of failed logins should be associated with the account itself,
rather than the source IP address").

### E2. "Use the network address" does not say which address is safe to use

The PostHog passage teaches that the forwarded header "was not trusted" and the
limiter therefore counted the load balancer.

Scenario: the reader fixes or pre-empts this by trusting `X-Forwarded-For` and
taking the first value. The client writes that value. An attacker sends a new
one on each request and gets a fresh bucket every time, including at sign-in.

Smallest fix, one sentence in "which key": take the address that your own proxy
recorded, never a value the caller can set. In the same place: for IPv6, count
by network prefix (commonly /64), since one host can use very many addresses.
Both can be listed as our own reasoning.

### E3. "Abuse" is not a usable test for failing closed, and the page states two tests

The summary, short answer and picture say: close "where the limit guards
against abuse" / "closed if abuse". The body says: "where an uncounted request
does harm". Every rate limit guards against abuse in the ordinary sense,
including the runaway script in "In plain words".

Scenario: a reader has a per-address anti-scraping limit on the whole site. It
guards against abuse, so it fails closed. Redis dies and every request gets 503.
That is the outage the default exists to prevent.

Smallest fix: use the body's test everywhere. Summary: "unless an uncounted
request would do real harm, such as a password guess". Same in the short answer
and in the picture ("closed if each try can harm"). Also say in the body that
failing closed at sign-in means nobody signs in while the store is down; the
short answer says "consider", the body states it as settled. Use "consider", or
state the price.

## Gaps

- **"N a minute" with a bucket.** Quiz 2 sells "1,000 requests a minute" and the
  default is a bucket with a shared script. A reader who sets rate 1000/60 and
  burst 1000 admits up to 2,000 in the first minute (the page's own
  burst + rate x t). Say in the quiz answer or the table: publish the rate and
  burst, or set them so burst + 60 x rate fits the promise.
- **Concurrency limit leaks.** "At most N unfinished requests" is recommended
  with no warning. With a shared counter, a server that crashes between
  increment and decrement leaves the slot taken for good, and after N crashes
  the caller is blocked. Add: each slot needs an expiry.
- **"Take them after you know the cost".** The script cannot do this: it only
  takes when enough tokens are there and never goes below zero. A reader who
  calls it afterwards with the true cost charges nothing when the balance is
  short. Say this needs a different script, or drop the clause.
- **How to call the script.** The comment lists ARGV but not `KEYS[1]`. Say the
  key should name both the limit and the caller, or two limits on one account
  share and corrupt one bucket.
- **Local share and autoscaling.** The share depends on the number of servers.
  If that number changes and the share does not, the total limit changes with
  it. One clause under "A local share".
- **Synchronised retries.** Callers refused together and told the same whole
  number of seconds come back together. "Back off further each time" could add
  "with some randomness".
- **Store full.** Under many distinct keys (an attack by address), a store set
  not to evict rejects the script's writes. That is a store error, so the
  default fails open just when the limit is needed. Worth a line by "Lost
  counters".

## Notes

- Quiz 1: the wait is 0.2 seconds; the script says 1 because it rounds up.
  "Told to wait at least a second" reads as if a second is needed.
- A negative `cost` adds tokens (tested: a balance of about 100 against a burst
  of 5, clamped on the next call). Fine if cost is never caller-controlled.
- Calling `TIME` and then writing assumes a current Redis (tested on 7).
- The 125 MB figure is NGINX's state size, not what the Redis hash above uses.
  The page says "there"; a reader may still carry it over.
- The mermaid picture, table and self-check otherwise agree.
