**Verdict: PASS**

Comprehension review, round 1, of `content/blocks/load-balancing.md` (step 17).
Read: the page source, the phone screenshots 01 to 12 in light, and 02, 03, 04,
05 and 07 in dark. Screenshots 13 to 17 (the rest of the Sources section) were
not opened. Facts were not checked.

No blocking confusion from the top through "How it fails". Ten slowing
findings, listed below, most of them in "Two random choices", "Rough numbers"
and "The check fails on machines that work".

## Short answer restated

Something on the request's path (DNS, a balancer, or the client itself) picks a
machine for each connection or request, going by what it believes about which
machines are up and how busy they are. That belief comes from health checks and
counters that test only part of the machine and are always a little old, so the
balancer sometimes sends traffic to a broken machine or removes machines that
work.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short version | "checks and counts" | Counts of what? I learned only in "How it works" that it means connections or requests in progress. | minor |
| 2 | Four places: name lookup | "The DNS answer lists several addresses and the client picks one." | The heading and the picture say the name lookup chooses; this sentence says the client picks. I could not tell who makes the choice. | slowing |
| 3 | Four places: name lookup | "sees the address of a resolver ... and not the user's: one answer may serve one user or thousands" | Why it matters what the DNS server sees is left for me to work out (I assume: it cannot know how much load one answer sends). The consequence is not stated. | slowing |
| 4 | Four places: layer 4 | "after the transport layer of the network, where connections live" | "Transport layer" and the numbering 4 and 7 are named, not explained. I can live with it as a label. | minor |
| 5 | Four places: client | "and the client must be trusted" | Trusted with what, and by whom? No reason given. | minor |
| 6 | Four places: picture | order client, DNS, layer 4, layer 7 | The text goes DNS, layer 4, layer 7, client. I had to map one order to the other. | minor |
| 7 | By turn, count, chance, key | "The same key then reaches the same machine." | Why would I want that? No use is given here (a cache, a session?). "A choice that sticks" under costs is the nearest, and it does not say either. | slowing |
| 8 | By turn, count, chance, key | "As the step on partitioning showed, a plain hash moves most keys ... a consistent variant that moves few" | Partitioning is not in "Before you read", so by the page alone I do not know hashing to pick a machine, or what "consistent" means. | slowing |
| 9 | Two random choices | "The best of two stayed ahead over a wide range." | A range of what? I guessed data age. | minor |
| 10 | Two random choices | "Suppose 3 machines of 10 are busy ... 0.3 × 0.3" | The paragraph before says the chooser's picture is old; this arithmetic quietly assumes it knows which machines are busy. The caption "for one moment" half covers it. | minor |
| 11 | Two random choices | "the share of queues of at least a given length falls geometrically as the length rises; with two, doubly exponentially. A third choice improves on two by only a constant factor." | "Queueing model", "geometrically", "doubly exponentially" and "constant factor" are all unexplained. I took away "two is much better, three adds little" and nothing more. It reads as an assertion in a section meant to explain. | slowing |
| 12 | Two ways to learn health | "commercial nginx" and later "Open-source nginx" | I did not know there were two and wondered whether it mattered. | minor |
| 13 | Drained before removed | "tells its clients to send new requests elsewhere" | How does a machine tell them, and who are "its clients" when a balancer sits in front? | minor |
| 14 | What it costs | "A choice that sticks ... later requests from that client then bypass the routing algorithm." | The cost is not stated. I inferred uneven load. Why anyone ties a client to a machine is not stated either. | slowing |
| 15 | What it costs | "an API gateway or a content delivery network" | Two untaught terms, deferred. Harmless but they stop the eye. | minor |
| 16 | Rough numbers, table row 1 | "Processor use, most against least loaded machine, round robin" / "up to 2 times" | I read it three times before getting "under round robin the busiest machine used up to twice the processor of the quietest". | slowing |
| 17 | Rough numbers | "bounds the mean by 1 + load² + load⁶ + load¹⁴ + load³⁰ and so on" | Where the exponents come from is not said, and "counted in service times" needed a second read. I can follow the sum but not why it is that sum. | slowing |
| 18 | How it fails, first case | "meeting a load-aware policy" | "Load-aware" is not defined; guessable from the next sentence. | minor |
| 19 | How it fails, as a whole | "*How it shows:*" appears only under the first failure | The page promises I can diagnose both a check that passes on a broken machine and one that fails on working ones. Only the first gets a symptom line. | slowing |
| 20 | The check fails on machines that work | "a route entry that its balancer's check depended on" and "Netlify's own checks reached the machines at their own addresses" | "Route entry" is undefined, and the two "own"s made me re-read to see that there were two different checks taking two different paths. | slowing |
| 21 | The check fails on machines that work | "before their network state had fully spread ... automatic failover took whole zones" | "Network state had fully spread" is opaque. "Instances" appears where the page has said "machines". "Failover" and "region" are used untaught. I got the gist (checks flapped, capacity came and went) but not the mechanism. | slowing |
| 22 | Every machine fails at once | "Slack's account ... has both halves." | Both halves of what? I guessed "shared dependency fails the check" and "failing open". The page does not say whether panic mode helped or hurt Slack. | slowing |
| 23 | The pool shrinks under load | "What to do under overload is a later page." | The failure is described with no remedy and no symptom. I accept the deferral but leave with nothing to act on. | minor |
| 24 | Going deeper | "no address able to grow past one machine's capacity" | Had to re-read; I think it means one address is served by one active balancer. | slowing (not counted) |
| 25 | Going deeper | "The router may move a connection from one balancer to another, so all of them compute the same consistent hash" | Lost here: why the router would move a connection, and what "consistent hash" is. | lost (not counted) |
| 26 | Going deeper | "make servers flap" | "Flap" is not defined. | minor (not counted) |

## Terms used before explained, or never explained

- "counts" (short version; explained later by use)
- "transport layer", "application layer", and why the numbers are 4 and 7
- "packets", "ports" (I know them; the page does not teach them)
- "time to live" (used once, plain enough)
- "hash", "plain hash", "consistent variant", "consistent hash" (rest on the partitioning step, which "Before you read" does not list)
- "queueing model", "geometrically", "doubly exponentially", "constant factor"
- "service times", "bounds the mean"
- "load-aware policy"
- "route entry"
- "instances", "region", "failover", "network state"
- "API gateway", "content delivery network" (deferred on purpose)
- "slow leader" (rests on the replication step, not listed in "Before you read")
- "flap" (Going deeper)

Explained well at first use: load balancer, pool, resolver, layer 4 and 7 as
labels, round robin, least connections, least outstanding requests, HTTP/2,
lame duck, sinkholing, failing open, panic threshold, zones.

## Self-check answers

1. Mine: it knows which machines passed their last check and how many
   connections or requests each had in progress when last counted. It can be
   wrong because a check tests only one thing or one path, and both facts are
   as old as the last look. **Matches.**
2. Mine: a connection balancer chooses once per connection, and HTTP/2 puts all
   of a caller's requests on one long-lived connection, so they all reach one
   machine. Switch to a request-level balancer, or have the callers hold
   connections to every machine and pick per request. **Matches.**
3. Mine: one machine is broken and fails every request quickly, so it always
   has the fewest in progress and the balancer keeps feeding it; its health
   check is shallow and still passes. Sinkholing. **Matches.**

## Pictures

- **One address, many machines.** Clients reach one address, the balancer
  sends to A and B, and C is dashed with a cross because it failed its check.
  Clear in light and dark at phone width.
- **Where the choice is made.** A top-to-bottom stack: client, DNS, layer 4
  balancer, layer 7 balancer, then three machines, each box saying how often
  it chooses and what it sees. Readable in both modes. It breaks across two
  screens on a phone, which is unavoidable. Its order differs from the text's
  (finding 6). The single arrow from the layer 7 box lands only on Machine A,
  which is a small oddity.
- **Two choices chart.** Three pairs of bars, one pick against the better of
  two, for 1, 3 and 5 busy machines of 10. Labels and percentages legible in
  both modes. The best picture on the page: I understood the arithmetic from
  it alone.
- **Rough numbers table.** Fits the phone width without scrolling, in both
  modes. The first row's wording is the problem, not its rendering.

Nothing blank or unreadable. One thing outside the page text: the footer says
"Next on the path · step 21" from step 17, with a note naming the unwritten
steps between. It is explained, but it reads oddly.

## Where I would stop

After the two-choices chart, at the Mitzenmacher paragraph. By then I had the
short answer, the four places, the four ways to choose and the reason for two
choices, all of it coherent and, as far as I can tell, true. I would have
missed health checks and every failure, which are the point of the short
version, so the paragraph that tempts me to stop sits in a bad place.

A second likely stop is the two-choice formula in "Rough numbers", just before
"How it fails".

## The layers

I followed everything through "How it fails". The section most at risk is "The
check fails on machines that work": I came away with the principle (a check
tests one path) and only a blurred picture of both incidents. "Going deeper"
lost me at the router that moves connections between balancers; the other two
paragraphs there were fine.

## The three changes that would help most

1. Move or cut down the two pieces of queueing theory (the "geometrically,
   doubly exponentially" paragraph and the exponent formula). Both are stated
   without a mechanism, and both sit just before the sections that carry the
   page's main point.
2. Make the two incidents under "The check fails on machines that work"
   followable: which check took which path at Netlify, and what "network state
   had fully spread" means at AWS, in the page's own words (machines, not
   instances). Give each failure a "How it shows" line, as the first has.
3. Say why the things described are wanted or costly where they are named: why
   the same key should reach the same machine, what tying a client to a
   machine costs, why it matters that DNS sees a resolver, and who chooses at
   the name lookup. List the partitioning step in "Before you read", since the
   hash bullet leans on it.
