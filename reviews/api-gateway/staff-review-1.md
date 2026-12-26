**Verdict: FAIL**

Staff review 1 of `content/decisions/api-gateway.md`, 2026-12-26. Read: the page,
both SVGs (as source, not rendered), both research files. Re-fetched: AWS
pricing and SLA, Kong benchmarks, the Azure gateway page.

## Errors

### E1. The forged-header defence leaves the usual hole open

"Being the only way in" says to let only the gateway, and authenticated
callers, reach the service. That does not stop a header sent *through* the
gateway.

Scenario: the gateway sets `X-User-Id` after checking a token. On a public or
optional-login route, or with a gateway that appends rather than replaces, a
client sends `X-User-Id: asha` itself. The gateway forwards it. The service sees
a request from the gateway, the only permitted caller, and believes it. The
reader did everything the page said.

Smallest fix, added to the same bullet: "The gateway must also delete any copy
of that header sent by a client, on every route, before setting its own." This
can go under "Our own reasoning" with the rest of that bullet.

### E2. The rule has no library outcome, although the page says a library is fair

Short answer, the two questions and the picture all say: a caller rule, two or
more services would build it, so add a gateway. The body then says a shared
library "is a fair choice when one team runs a few services in one language".

Scenario: one team, two services in one language, both need to check the same
login token. Followed literally, they add a new shared process that can take
both down, to avoid one shared middleware package.

Smallest fix: narrow question 2 in words, for example after it: "If one team
writes these services in one language and the rule needs no shared count, a
shared library will do instead." Carry a few words of it into the short answer
("unless a shared library will do"). The picture can stay if question 2 there
reads "Would two or more services need their own copy?" and the text defines a
shared library as one copy; otherwise add the exception to the "no" side.

### E3. The summary contradicts the short answer

Summary: "only when outside callers need rules that several services would
otherwise each build". Short answer, picture and question 2 give a second
reason: publishing an API with keys and quotas, even from one service.

Scenario: a reader with one service selling API access reads the summary (the
line shown in listings) and concludes no gateway.

Smallest fix: "...that several services would otherwise each build, or when you
publish your API with keys and quotas, ..."

## Gaps

- **Counting limits across gateway instances.** The page says a library cannot
  easily count a caller "unless they share a store", then tells the reader to
  run several gateway instances. Those have the same problem: a per-instance
  limit of 100 on three instances admits about 300. Say that the gateway also
  needs a shared count or a divided limit, so the comparison is on one basis.
- **Timeout at the front does not stop the work.** "Cut off at the front for
  being too slow" omits that the service may finish the write after the client
  got an error, and the client retries. One clause with a link to
  [safe retries](idempotency.md).
- **Held connections.** "Check the wait limit first" is not enough for the push
  or poll step, which uses a 30 second long poll: equal to this product's
  maximum, so the two timers race. Say the hold must be comfortably shorter.
  Also say to check that the product passes streamed responses and WebSockets
  at all. That is advice to check, not a new claim about AWS.
- **Gateway and balancer.** A reader may think the gateway replaces the load
  balancer. Several gateway instances still need something to spread across
  them, and some managed products do not balance across service instances. The
  Azure gateway page the page already cites says this of API Management ("use
  it with a load balancer").
- **Price unit.** "About $1.00 per million requests" hides that AWS meters HTTP
  API requests in 512 KB units (worked example 2 on the pricing page: a 4.5 MB
  upload counts as 9). With the 10 MB limit in the row above, add "of up to
  512 KB".
- **"A load balancer alone costs least."** Not true of money in general: a
  per-request gateway at low traffic can cost less than a balancer billed by
  the hour, and no balancer price is given. Narrow to "adds nothing new to run".

## Notes

- Picture: "and always" hangs only under "Add a gateway", so the two "no"
  branches seem exempt from the service deciding permission. The alt text says
  "In every case".
- The AWS SLA counts only internal API Gateway errors, averaged over 5 minute
  intervals. "Allows about 22 minutes down" is a fair illustration of a full
  outage, not what the promise covers (your own configuration is excluded).
- Azure says mesh entry points are "typically" weaker; the page drops
  "typically".
- Arithmetic checked: 259.2 million requests, $259; 21.6 minutes; 99.90%. Kong
  figures match the 3.17 table (one route, one consumer for the second).
- Self-check answers agree with the rule.
