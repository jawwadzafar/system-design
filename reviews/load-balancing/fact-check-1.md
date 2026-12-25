# Fact check 1: `load-balancing`

Page: `content/blocks/load-balancing.md` ("How is traffic spread across machines?"),
the draft with `status: in-review`. Checked 2026-12-25.

**Verdict: FAIL**

Three statements are `not supported`. Two are one fault seen twice: the page says Google
and Facebook both describe a name lookup, connection balancers and request proxies, and
Facebook's post has no name lookup and the cited Google chapter has no proxies. The third
is in the "Our own reasoning" list, which credits Marc Brooker with saying that load data
is always somewhat old. His post does not say it. All three are fixed by a sentence each,
given below. Nothing else blocks: every link resolves, the ledger's access levels match
the research log, and the incidents, defaults and formulas hold against the sources.

Every source in the ledger was downloaded again for this check with a plain request and
read as text. Each host's robots file was read first; none refuses the paths used.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 61 |
| supported with a wording fix | 12 |
| not supported | 3 |
| could not verify | 2 |
| own inference (labelled or listed, reasoning holds) | 14 |
| Total | 92 |

## Fixes that block a pass

Each replacement is no longer than what it replaces.

**A. Claims 22 and 86, the stack of places.** In "How it works", replace

> Google and Facebook both describe a name lookup, then connection balancers, then
> request proxies behind those.

with

> Google describes a name lookup, then connection balancers. Facebook puts these
> before request balancers.

and in the ledger row for chapter 19 replace "the stack of name lookup, connection
balancers and proxies" with "the stack of name lookup and connection balancers".

Reason: the Katran post never mentions DNS or a name lookup (a search of its text for
DNS, resolver and name lookup finds nothing). What it does describe is a layer 4 balancer
in front of servers that "terminate the TCP connections", and traffic "from L4LB to L7LB".
On Google's side, chapter 19 and the Maglev paper give the name lookup and the connection
balancer, and neither mentions a proxy behind it. Chapter 20 names Google's reverse proxy
but does not place it in that order.

**B. Claim 87, the first "Our own reasoning" bullet.** Replace

> - The wording of the short version. Brooker's post says that load data is
>   always somewhat old. Saying the same of health, and calling both
>   "partial", is ours.

with

> - The wording of the short version. Google's chapter 20 has clients deciding on
>   "partial and/or stale" state. Saying it of health checks is ours.

Reason: Brooker's post is about choosers that each work from a cached copy of load. It
does not say load data is always old, and it says the opposite case exists: choosing the
best server "worked best when perfect undelayed information was available". The idea the
short version needs is in a source the page already read in full: chapter 20 says clients
decide "with only partial and/or stale backend state information".

## Wording fixes

These do not block a pass. Each replacement is no longer than what it replaces.

**1. Claim 30, stale data.** Replace "The chooser's picture of load is always somewhat
old." with "His choosers work from a cached copy of the load." Reason: same as fix B. As
written the sentence reads as Brooker's and drops his condition.

**2. Claim 31, the herding sentence.** Replace

> Until it is refreshed, requests keep going to the machine that was quietest at the
> last look, for much longer than it takes to make that machine very busy.

with

> Until it is refreshed, every request goes to the machine that was quietest at the
> last look, long after that machine has filled up.

Reason: the claim is supported, but the second half follows Brooker's own sentence nearly
word for word ("for much longer than it takes to make that host very busy indeed")
without quotation marks.

**3. Claim 32, "toy model".** Replace "which he describes as a toy model" with "which he
calls very simplistic", and in the Brooker ledger row replace "a toy model in his words"
with "simplistic in his words". Reason: the post's words are "a very simplistic system".
"Toy model" appears nowhere in it.

**4. Claim 39, the four settings.** Replace "The proxies HAProxy and Envoy, commercial
nginx and AWS share four settings:" with "The proxies HAProxy and Envoy, and AWS, share
four settings:". In the F5 ledger row replace "The shape of active check settings; passive
checks in open-source nginx" with "Passive checks in open-source nginx". Reason: the F5
guide shows three settings for its active check (`interval`, `fails`, `passes`). It says a
timeout fails a check but gives no time-limit setting in the part read. HAProxy, Envoy and
AWS each show all four.

**5. Claim 58, how old the knowledge is.** Replace "for up to 2 × 30 = 60 seconds" with
"for about 2 × 30 = 60 seconds". Reason: 60 seconds is not an upper bound. A machine that
dies just after passing a check fails its next two checks at 30 and 60 seconds, and each
failure is only recorded when the check's time limit runs out (5 seconds by default on
AWS). The research notes had this as "plus the timeout". The range is roughly 35 to 65
seconds.

**6. Claim 6, the "third benefit".** Replace "The same book gives a third benefit. Users
reach one shared address, which hides the machines behind it." with "The same book notes
that users reach one shared address, which hides the machines behind it." Reason: the
book gives this as what a virtual address allows, hedged with "In theory", not as a third
reason for running several machines.

**7. Claim 18, the gRPC trade.** Replace "does little work per byte" with "does little
processing". Reason: the post says the transport kind "does very little processing". "Per
byte" is not in it.

**8. Claim 69, the October 2025 incident.** Replace "and automatic failover took whole
zones (separate locations within the region) out of service." with "and automatic failover
between zones (separate locations in the region) took capacity out." Reason: AWS says the
zone failover "resulted in capacity being taken out of service". It does not say whole
zones went out.

**9. Claim 79, the same hash on every balancer.** Replace "so all of them compute the
same consistent hash, and make the same choice without exchanging any state." with "so all
of them map a connection the same way, and make the same choice with no shared connection
state." Reason: true of Maglev and Katran as written. Unimog's balancers hash the
connection into one forwarding table that a control plane gives to all of them, so they
do share a table, and the post does not call the scheme a consistent hash.

**10. Claim 82, Amazon's practice.** Replace "Amazon's stated practice is that fast
balancer checks test only what is local to the server." with "Amazon's teams tend to keep
fast balancer checks to what is local to the server." Reason: the article says teams
"tend to restrict" them, and adds that Amazon still uses fail-open in particular cases.

**11. Claim 85, the length of Brooker's post.** Replace "(about 700 words)" with "(about
900 words)". Reason: the body of the post as served is about 880 words by `wc`.

**12. Claim 88, the Mitzenmacher ledger row.** Replace "sentences of section 3" with
"sentences of section 2". Reason: the sentence on tails falling doubly exponentially
against geometrically is in section 2.2, "Finding a Fixed Point". Section 3 is on Kurtz's
theorem. In the same row, replace "Symbols were damaged in the text we extracted, so the
exponents in the two-choice bound need checking against the paper." with "Symbols were
damaged in the text we extracted; fact check 1 confirmed the exponents on a rendered page
1."

**13. Claim 34's bullet in "Our own reasoning".** Replace

> Brooker shows the effect by simulation and Envoy's documentation says the method
> resists herding; our notes do not record how either words the cause, and Brooker's
> post may give it.

with

> Brooker shows the effect by simulation and says the best of two rejects herding more
> strongly. His post gives no mechanism (fact check 1 read it in full).

Reason: the open question is now answered, and the Envoy page that carries the herding
remark ("Supported load balancers") has no row in the ledger. See claim 90.

**14. Claim 89, the Kubernetes blog ledger row.** Replace "His employer sells a product
the post names" with "The post recommends one product, Linkerd". Reason: the post gives
the author's employer only as a name in the byline. That the employer sells Linkerd is
not in the passages read, and the post calls Linkerd a CNCF project.

## Every claim

Sources are named as in the page's ledger. "ch. 19" and "ch. 20" are the two chapters of
Google's book. ABL is the Amazon Builders' Library article.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Load balancing shares requests among machines; the chooser is the name lookup, a balancer or the client | Short version | supported | ch. 19 opening and DNS section; gRPC post, "Proxy or Client side?"; Brooker, first paragraph | |
| 2 | The chooser's belief comes from checks and counts that are partial and a moment old | Short version, summary | own inference | Listed. Holds, and ch. 20 says nearly the same of clients: "partial and/or stale" state | Fix B for the bullet |
| 3 | A wrong belief sends traffic to a broken machine or removes working ones | Short version | supported | ABL, "Small failures with outsized impact"; AWS summary, NLB section | |
| 4 | What the three earlier steps taught (proxy ends the connection; waiting grows steeply; timeout is a guess, half-working machine) | Before you read | supported | The three pages carry those headings and sentences | |
| 5 | Two reasons for more than one machine: capacity, and no single point of failure | In plain words | supported | ch. 19, first paragraph and "Power Isn't the Answer" | |
| 6 | "A third benefit": one shared address hides the machines, so upgrades and additions go unnoticed | In plain words | supported with a wording fix | ch. 19, "Load Balancing at the Virtual IP Address", first paragraph, hedged "In theory" | Wording fix 6 |
| 7 | The book calls the decision of which machine serves a request load balancing | In plain words | supported | ch. 19: "how we decide which of the many, many machines ... will serve a particular request" | |
| 8 | AWS's three jobs of a balancer | In plain words | supported | "How Elastic Load Balancing works", first paragraph | |
| 9 | First drawing and its alt text | In plain words | own inference | Labelled "Our own drawing". Alt text matches the file | |
| 10 | A pool takes traffic only until its most loaded machine is full; the rest's spare is wasted | In plain words | supported | ch. 20, "The Ideal Case" | |
| 11 | DNS answer lists several addresses and the client picks one | How it works | supported | ch. 19, "Load Balancing Using DNS", first paragraph | |
| 12 | The answering server sees a resolver, not the user; one answer may serve one user or thousands | How it works | supported | ch. 19: the address seen is "the recursive resolver's"; one reply may reach "a single user or multiple thousands" | |
| 13 | Resolvers cache for the time to live, so a removal takes effect as caches expire | How it works | supported | ch. 19, the caching paragraph and the one on a low TTL. A footnote adds that not all resolvers respect it | |
| 14 | A connection balancer forwards packets for the shared address; every packet of a connection must reach the same machine | How it works | supported | ch. 19, network load balancer paragraphs; Maglev 3.3 | |
| 15 | The choice is made once per connection, from addresses and ports | How it works | supported | ch. 19 (a connection ID from parts of the packet); Katran (hash of the 5-tuple); Unimog (4-tuple). ch. 19 also gives the other way, a table of tracked connections | |
| 16 | Products call the two kinds layer 4 and layer 7, transport and application | How it works | supported | Katran, second paragraph of the challenge section; gRPC post, "Proxy Load Balancer options"; Unimog, comparison section | |
| 17 | The request balancer ends the connection, reads each request, can choose per request by contents such as a cookie | How it works | supported | gRPC post, the L7 paragraph | |
| 18 | gRPC post, 2017: connection kind does little work per byte and adds less delay; request kind spreads single requests | How it works | supported with a wording fix | gRPC post, dated 15 June 2017, same section | Wording fix 7 |
| 19 | Client-side choice: the client holds the list and picks per request, no extra hop | How it works | supported | gRPC post, client-side paragraph and table | |
| 20 | Its price: track health and load, rewrite per language, client must be trusted | How it works | supported | gRPC post, the "Cons" cell for client side | |
| 21 | Four places, and what each sees; second drawing and alt text | How it works | own inference | Listed. Alt text matches the file. Holds | |
| 22 | Google and Facebook both describe a name lookup, then connection balancers, then request proxies | How it works | not supported | Katran post has no name lookup; ch. 19 and Maglev have no proxies behind the balancer | Fix A |
| 23 | Round robin falls short: request cost, machine differences, client rates | How it works | supported | ch. 20, "Simple Round Robin". The chapter lists a fourth cause, unpredictable performance | |
| 24 | Least connections and least outstanding requests, as defined | How it works | supported | nginx `least_conn`; AWS attributes page, "Least outstanding requests" | |
| 25 | A slow machine piles up work in progress, so it gets less | How it works | supported | ch. 20, flow control paragraph and "Least-Loaded Round Robin" | |
| 26 | Random; or two at random and the less loaded | How it works | supported | nginx `random [two [method]]` | |
| 27 | Hash of a key keeps a key on one machine; nginx says its plain hash remaps most keys and offers a consistent variant that remaps few | How it works | supported | nginx `hash` entry ("may result in remapping most of the keys"; `consistent`: "only a few keys"); `ip_hash` on the load balancing page | |
| 28 | The partitioning step showed a plain hash moves most keys | How it works | supported | That page's section on hash modulo N | |
| 29 | Marc Brooker, an engineer at AWS, wrote on his blog in 2012 | How it works | supported | The post's sidebar; the date is in the address | |
| 30 | Least loaded of all is not ideal because the chooser's picture is always somewhat old | How it works | supported with a wording fix | Brooker: herding arises from cached load data; with undelayed data, best of all won | Wording fix 1 |
| 31 | Requests keep going to the once-quietest machine far longer than it takes to fill it; he calls this herd behaviour | How it works | supported with a wording fix | Brooker, the paragraph beginning "Using stale data" | Wording fix 2 |
| 32 | A simulation of ten servers, "which he describes as a toy model" | How it works, ledger | supported with a wording fix | Brooker: "a simulation of a very simplistic system", 10 servers | Wording fix 3 |
| 33 | Best of all became the worst as data aged; best of two stayed ahead over a wide range | How it works | supported | Brooker: best of all "soon overtakes the random approach as the worst one"; best of two leads for refresh intervals 10 to 70 | |
| 34 | Two random picks differ from request to request, so no machine draws the herd | How it works | own inference | Listed. Holds. Brooker states the effect, not this cause | Wording fix 13 |
| 35 | 3 of 10 busy: 30% with one pick, 0.3 × 0.3 = 9% with two | How it works | own inference | Redone: correct. Assumes independent picks and a two-state machine, as the list says | |
| 36 | Chart: 10% and 1%, 30% and 9%, 50% and 25% | How it works | own inference | Redone: correct. Bar widths in the file are in proportion (3.8 units per point) | |
| 37 | Mitzenmacher 2001: tails fall geometrically with one choice, doubly exponentially with two | How it works | supported | Section 2.2, the sentence after Definition 1 | Wording fix 12 |
| 38 | A third choice improves on two by a constant factor | How it works | supported | Abstract. It is said of expected time in the system | |
| 39 | HAProxy, Envoy, commercial nginx and AWS share four check settings | How it works | supported with a wording fix | HAProxy `inter`, `fall`, `rise`, with `inter` as the time limit; Envoy health checking page; AWS health checks table. F5 guide: three only | Wording fix 4 |
| 40 | HAProxy's plain check confirms only that a connection opens | How it works | supported | HAProxy 3.2, `check`, second bullet | |
| 41 | Open-source nginx avoids a server for 10 seconds after one failed attempt, by default | How it works | supported | nginx `max_fails` (default 1) and `fail_timeout` (default 10 seconds); F5 guide, passive checks | |
| 42 | Envoy ejects a machine after a run of errors, for a time that grows with each repeat | How it works | supported | Outlier detection, ejection algorithm step 3 and "Consecutive 5xx" | |
| 43 | A verdict covers only what was tested and is as old as the last test | How it works | own inference | Listed. Holds | |
| 44 | Kubernetes blog, 2018: HTTP/2 puts many requests on one long-lived connection, so all reach one machine | How it works | supported | The post, dated 7 November 2018, "Why does gRPC need special load balancing?" | |
| 45 | The cure is to balance requests: a connection to every machine, in a request balancer or the client | How it works | supported | Same post, "So how do we load balance gRPC?"; gRPC post, L7 paragraph | |
| 46 | Stopping a machine cuts requests in progress; lame duck: still listens, finishes, redirects new requests, exits after an interval | How it works | supported | ch. 20, "Lame Duck State", states and steps 1 to 5. The book says exits "or the job scheduler kills it" | |
| 47 | AWS drains from the balancer: stops new requests, waits for those in flight | How it works | supported | AWS attributes page, "Deregistration delay" | |
| 48 | A request that outlasts the wait is still cut | How it works | own inference | Listed. Holds: the page says deregistration completes when the delay elapses | |
| 49 | gRPC post: a proxy is in the path of every request, adds delay, can cap throughput | What it costs | supported | gRPC post, the "Cons" cell for proxy | |
| 50 | Brooker: cost, delay, complexity, and possibly a single point of failure | What it costs | supported | Brooker, third paragraph | |
| 51 | Client-side choice removes the hop and moves the work into each client, per language | What it costs | supported | gRPC post table | |
| 52 | Reserve 1,000 processors and be able to use, say, 700 | What it costs | supported | ch. 20, end of "The Ideal Case", an illustration introduced with "say" | |
| 53 | A client can be tied to a machine by cookie or address hash; later requests bypass the routing algorithm | What it costs | supported | AWS attributes page, "Routing algorithm"; nginx `ip_hash` | |
| 54 | Round robin: up to 2 times in processor use; Google's experience, not one experiment | Rough numbers | supported | ch. 20: "a spread of up to 2x in CPU consumption", "actual numbers depend on many factors" | |
| 55 | AWS defaults: 30 s interval, 2 failures | Rough numbers | supported | AWS health checks table. The 30 s holds for instance and ip targets; lambda targets default to 35 s | |
| 56 | HAProxy defaults: 2 s, 3 | Rough numbers | supported | HAProxy 3.2.31, `inter` (2000 ms) and `fall` (3) | |
| 57 | Draining waits 300 s by default | Rough numbers | supported | AWS attributes page | |
| 58 | A dead machine can receive traffic for up to 2 × 30 = 60 seconds | Rough numbers | supported with a wording fix | Own arithmetic. The product is right; "up to" is not, because each failure waits for the time limit | Wording fix 5 |
| 59 | HAProxy: 3 × 2 = 6 seconds | Rough numbers | own inference | Redone: correct as a rough figure, with the same caveat as 58 | |
| 60 | One random choice: mean time 1 ÷ (1 − load), in service times; 10 at 90% | Rough numbers | supported | Mitzenmacher, section 1 after Theorem 1; service time has mean 1 | |
| 61 | Two choices: bounded by 1 + load² + load⁶ + load¹⁴ + load³⁰ and so on | Rough numbers | supported | Theorem 1, read on a rendered image of page 1: exponent (dⁱ − d) ÷ (d − 1), which is 2ⁱ − 2 for d = 2. The theorem is for an initially empty system over a fixed time, plus a term that vanishes as servers grow | |
| 62 | At 0.9 the sum is about 2.6 | Rough numbers | own inference | Redone: 1 + 0.81 + 0.5314 + 0.2288 + 0.0424 + 0.0015 = 2.614 | |
| 63 | A formula for very many servers, not a measurement | Rough numbers | supported | Mitzenmacher, abstract: the limiting model as n grows | |
| 64 | No passage we read measures best of two against round robin on a real service | Rough numbers | own inference | A statement about the project's own reading. Nothing read for this check contradicts it | |
| 65 | The blank error pages: check too shallow, broken servers faster, balancer favoured fast servers | How it fails | supported | ABL, "Small failures with outsized impact" and the local health checks bullet | |
| 66 | Google calls it sinkholing; the fix counts recent errors as requests in progress | How it fails | supported | ch. 20, "Least-Loaded Round Robin" | |
| 67 | Linking the anecdote to the half-working machine; the "how it shows" line | How it fails | own inference | Listed. Holds | |
| 68 | Netlify, March 2021: a route entry removed machine by machine; the balancer's check failed, Netlify's own passed; about 5% of global traffic unserved for about four hours | How it fails | supported | Netlify post: summary (14:39 to 18:46 UTC, "around 5% of our global traffic") and "A bug in the network agent" | |
| 69 | AWS, October 2025: checks failed on healthy machines by turns; capacity removed and returned; failover took whole zones out | How it fails | supported with a wording fix | AWS summary, NLB section | Wording fix 8 |
| 70 | AWS turned the failover off and will limit how much capacity failing checks may remove | How it fails | supported | Same section (9:36 AM) and the closing list: a "velocity control mechanism" | |
| 71 | A check on a shared dependency fails everywhere; ignoring health then is failing open | How it fails | supported | ABL, "Health check tradeoffs" and "Fail open" | |
| 72 | AWS's balancers fail open when every machine in every enabled zone fails at once | How it fails | supported | AWS Application and Network Load Balancer health check pages, the fail-open paragraphs | |
| 73 | Envoy's panic threshold, 50% by default | How it fails | supported | Envoy "Panic threshold", first paragraph. Envoy can also be set to send to no hosts | |
| 74 | Slack, January 2021: instances marked unhealthy for unreachable dependencies; "panic mode" spread requests across all | How it fails | supported | Slack post, the 7am paragraphs and the 9:15am paragraph. The post does not name the balancer product, and neither does the page | |
| 75 | A probe has a time limit; an overloaded server answers late, is removed, and the rest follow: a downward spiral | How it fails | supported | ABL, "Prioritize your health" | |
| 76 | The same mistake as the slow leader of the replication step | How it fails | own inference | Listed. That page has the section named | |
| 77 | The older answer was an active and idle pair; Maglev's drawbacks: half idle, no address past one machine's capacity | Going deeper | supported | Maglev 4.1.1. The paper lists a third drawback, complex coordination | |
| 78 | Maglev, Katran and Unimog run many identical balancers; a router hashes each packet to one | Going deeper | supported | Maglev abstract and 2.1; Katran, "VIP announcement"; Unimog, the ECMP paragraphs | |
| 79 | The router may move a connection, so all compute the same consistent hash and choose alike without exchanging state | Going deeper | supported with a wording fix | Maglev 3.3 and 3.4; Katran: no "state synchronization across multiple L4LBs". Unimog: one shared forwarding table | Wording fix 9 |
| 80 | For large services choosing in the client, least loaded did about as poorly as round robin; each client sees only its own requests; machines report load in every response | Going deeper | supported | ch. 20, end of "Least-Loaded Round Robin" and "Weighted Round Robin" | |
| 81 | ABL is wary of fail open: flapping below the threshold, and no general proof | Going deeper | supported | ABL, "Fail open", last two paragraphs | |
| 82 | Amazon's stated practice: fast balancer checks test only what is local | Going deeper | supported with a wording fix | ABL: teams "tend to restrict" them | Wording fix 10 |
| 83 | Three self-check questions and answers | Check yourself | own inference | Listed. Each answer agrees with the page and with ch. 20, the Kubernetes post and ABL | |
| 84 | Lengths: ch. 20 and ABL about 5,000 words each | Read next | supported | By `wc` on the served text: about 5,400 and about 5,000 | |
| 85 | Brooker's post is about 700 words | Read next | supported with a wording fix | By `wc`: about 880 | Wording fix 11 |
| 86 | Ledger: ch. 19 used for "the stack of name lookup, connection balancers and proxies" | Sources | not supported | ch. 19 has no proxies | Fix A |
| 87 | "Brooker's post says that load data is always somewhat old" | Own reasoning list | not supported | Brooker does not say it | Fix B |
| 88 | Ledger: Mitzenmacher read in "sentences of section 3"; exponents need checking | Sources | supported with a wording fix | The tails sentence is in section 2.2; the exponents are now checked | Wording fix 12 |
| 89 | Ledger: the Kubernetes post's author's "employer sells a product the post names" | Sources | could not verify | Not in the passages read. Unimportant; reword | Wording fix 14 |
| 90 | "Envoy's documentation says the method resists herding" | Own reasoning list | supported | Envoy, "Supported load balancers": "resistance to herding behavior". That page has no ledger row | Wording fix 13 removes the mention |
| 91 | Authors, dates, venues and versions in the ledger | Sources | supported | Bylines and dates as served: Katran 22 May 2018; Unimog 9 September 2020; gRPC post 15 June 2017; Kubernetes post 7 November 2018; ABL 5 December 2019, byline "David"; Slack post, Laura Nolan; Netlify, Kaya Winn, 2 April 2021; HAProxy 3.2.31; Mitzenmacher, IEEE TPDS, October 2001; Maglev at NSDI 2016, pages 523 to 535, on Google Research's page | |
| 92 | The book is from 2016 | Sources, Rough numbers | could not verify | The served chapters carry only "Copyright © 2017". Already labelled on the page: "(the online edition says 2017)" | |

## Ledger findings

- **Access levels match the research log.** Every row's level is the one the log
  records, and each `partial read` names its parts. No row sits at `model memory` or
  `secondary summary`. No talk is implied to have been watched, and the page says so.
- **Nothing on the page rests on memory alone.** The two refused sources (Netflix's post,
  Matt Klein's overview) support no claim, as the closing note says.
- **Chapter 19's row overstates its use.** See fix A.
- **Katran's row** says "the stack of layers". After fix A that stays true in the sense
  of a connection balancer before a request balancer.
- **Mitzenmacher's row** names the wrong section. See wording fix 12.
- **Brooker's row** quotes words that are not his. See wording fix 3.
- **A source used but not in the ledger.** The "Our own reasoning" list leans on Envoy's
  "Supported load balancers" page, which has no row. Wording fix 13 drops the mention.
  The same list names Mitzenmacher's survey with Richa and Sitaraman, but only to say its
  sketch was not read, so no row is needed.
- **Levels this check can raise, with "fact check 1" as the reader.**
  - gRPC post: read whole, including the closing table. It can be `full text read`,
    pictures not seen.
  - Maglev: section 3.3 is now read through its second limitation. The passage the log
    lost says routers do not usually keep connections on one machine, so changes to the
    set of balancers send connections to a different one mid-stream. It supports claim 79.
  - Mitzenmacher: Theorem 1 was read from a rendered image of page 1, and the tails
    sentence in section 2.2.
- **For the research notes, not the page.** The written log's entry for Brooker says "a
  toy model by its author's description", and its entry for Mitzenmacher places the
  fixed-point sentences in section 3. Both are off, as above.

## Link findings

All 25 external links answered 200 with a plain request, and each page is what the ledger
says it is. Two redirect to another host of the same publisher: the Builders' Library
address goes to the article on AWS's builder site, and the NGINX Plus guide goes to the
same path on F5's documentation site. The five internal page links and the three image
files exist.

## Honesty rules

- **Copied text.** One sentence tracks its source too closely without marks. See wording
  fix 2. The other check quotations in the research notes did not reach the page.
- **Copied figures.** None. The three drawings are the project's and say so.
- **Invented numbers.** None found. Every figure traces to a source passage or to
  arithmetic shown on the page and redone here.
- **Conditions on numbers.** The AWS default of 30 seconds holds for instance and ip
  targets (claim 55). The page gives product and month; the target type is a small
  omission and no fix is asked.
- **Incidents.** All three dated incidents are first-party reports. The Builders' Library
  recollection is called undated on the page, and the Slack post is not made to name a
  product.

## What could not be checked, and why

- Whether Netflix's blog and the Envoy project blog still refuse automated readers. They
  were not requested, since the log records a refusal and nothing rests on them.
- Figures, charts and tables that are images inside the sources, except page 1 of
  Mitzenmacher's paper, which was rendered to read Theorem 1.
- The book's 2016 date (claim 92) and the commercial standing of the Kubernetes post's
  author's employer (claim 89). Neither is in the pages read.
- The reading time in the front matter.
