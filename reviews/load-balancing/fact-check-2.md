# Fact check 2: `load-balancing`

Page: `content/blocks/load-balancing.md` ("How is traffic spread across machines?"),
as revised after round 1, `status: in-review`. Checked 2026-12-25 by a fresh checker.

**Verdict: PASS**

No claim in scope is `not supported` and none is `could not verify`. Both blocking fixes
of round 1 (A and B) and all 14 of its wording fixes are applied as worded. Four small
wording fixes are listed below; they do not block.

Scope: only what `reviews/load-balancing/changes-after-round-1.diff` changed, plus the
ledger and the "Our own reasoning" list. Unchanged text was not checked again.

Every source touched by a changed sentence was downloaded again with a plain request and
read as text. Each host's robots file was read first; none refuses the paths used. Theorem
1 of Mitzenmacher's paper was read from a rendered image of page 1, since the extracted
text damages its symbols.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 39 |
| supported with a wording fix | 4 |
| not supported | 0 |
| could not verify | 0 |
| own inference (listed, reasoning holds) | 9 |
| Total | 52 |

## Wording fixes

None blocks a pass. Each replacement is no longer than what it replaces.

**1. Claim 4, what the name server can tell.** Replace

> So it cannot tell how much traffic will follow an answer.

with

> So it can hardly tell how much traffic follows an answer.

Reason: chapter 19 says that estimating the impact of a reply "is difficult", not
impossible, and goes on to say how Google does estimate it, by tracking the size of the
user base behind each known resolver. "Cannot" is stronger than the source.

**2. Claim 50, the matching bullet in "Our own reasoning".** Replace

> That the answering server cannot tell how
> much traffic follows an answer is our reading of the book's point about
> resolvers.

with

> That the answering server can hardly tell how
> much traffic follows an answer is the book's point in our words.

Reason: the same. The book makes this point itself, so it is a paraphrase, not our own
reasoning.

**3. Claim 20, the unit of time in the model.** Replace "the time it takes to serve one
request" with "the mean time to serve one request". Reason: in the paper a service time is
random, "exponentially distributed with mean 1". The unit is the mean, not a fixed time.

**4. Claim 29, Netlify's own checks.** Replace "Netlify's own monitoring took" with
"Netlify's own checks took". Reason: the post says Netlify had two kinds of check of its
own. One went through the balancer's address, and its monitors did alert on it at the
start of the outage. Only the checks that called each machine directly reported healthy.
"Monitoring" as a whole did not.

## Round 1's findings, one by one

| Round 1 finding | Asked for | On the page now | Resolved |
|---|---|---|---|
| Fix A, claim 22 | "Google describes a name lookup, then connection balancers. Facebook puts these before request balancers." | Present, word for word | yes |
| Fix A, claim 86 | Ledger, ch. 19: "the stack of name lookup and connection balancers" | Present | yes |
| Fix B, claim 87 | First bullet of the list to cite chapter 20's "partial and/or stale" | Present, word for word; the quotation is exact | yes |
| Wording 1, claim 30 | "His choosers work from a cached copy of the load." | Present | yes |
| Wording 2, claim 31 | "every request goes to the machine that was quietest at the last look, long after that machine has filled up" | Present | yes |
| Wording 3, claim 32 | "which he calls very simplistic"; ledger "simplistic in his words" | Both present | yes |
| Wording 4, claim 39 | "HAProxy and Envoy, and AWS"; F5 row "Passive checks in open-source nginx" | Both present | yes |
| Wording 5, claim 58 | "for about 2 × 30 = 60 seconds" | Present | yes |
| Wording 6, claim 6 | "The same book notes that users reach one shared address" | Present | yes |
| Wording 7, claim 18 | "does little processing" | Present | yes |
| Wording 8, claim 69 | "automatic failover between zones (separate locations in the region) took capacity out" | Present | yes |
| Wording 9, claim 79 | "map a connection the same way ... with no shared connection state" | Present | yes |
| Wording 10, claim 82 | "Amazon's teams tend to keep fast balancer checks to what is local" | Present | yes |
| Wording 11, claim 85 | "(about 900 words)" | Present | yes |
| Wording 12, claim 88 | "sentences of section 2"; exponents confirmed by fact check 1 | Both present | yes |
| Wording 13, claim 34's bullet | Brooker "rejects herding more strongly"; no mechanism in his post | Present; the Envoy mention is gone | yes |
| Wording 14, claim 89 | "The post recommends one product, Linkerd" | Present | yes |
| Ledger levels to raise | gRPC post to full text; Maglev 3.3 through its second limitation | Both raised, each credited to fact check 1 | yes |

## The sentences the reviser reported as new

| Sentence | Finding |
|---|---|
| "So it cannot tell how much traffic will follow an answer." | Not our own reasoning: the book says nearly this, with "difficult" for "cannot". Wording fixes 1 and 2 |
| "The choice is shared: the service decides which addresses its DNS answer lists…" | Supported by chapter 19 (several records in the reply, the client picks one). Needs no listing |
| "…all of them go to one machine, however busy it is." | Own inference, listed, and holds. AWS says later requests go "to the same target"; "however busy" is ours |
| "each exponent twice the one before plus 2" | Own description, listed. Redone: 2 × (2ⁱ − 2) + 2 = 2ⁱ⁺¹ − 2, so 0, 2, 6, 14, 30, 62 |
| "against 10" | Supported. The paper itself sets the bound beside the one-choice figure |
| Two new "How it shows" lines | Own inference, listed (the list now says three lines, and there are three). Each follows from the incidents above it |
| "Failover moves traffic away from a zone that looks unhealthy." | Supported by a source already in the ledger, in a paragraph the log records as read. Needs no listing and no new source. See claim 32 and the ledger findings |

## Every claim in scope

"ch. 19" and "ch. 20" are the two chapters of Google's book. ABL is the Amazon Builders'
Library article.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The belief comes from health checks and counts of work in progress, partial and a moment old | Short version | own inference | Listed in the first bullet. Holds; ch. 20 has clients deciding on "partial and/or stale" state | |
| 2 | The book notes that users reach one shared address, which hides the machines | In plain words | supported | ch. 19, virtual address section, hedged "In theory" | |
| 3 | The choice is shared: the service decides which addresses the answer lists, the client picks one | How it works | supported | ch. 19, DNS section: several records in the reply, the client picks "arbitrarily" | |
| 4 | So the server cannot tell how much traffic will follow an answer | How it works | supported with a wording fix | ch. 19: estimating a reply's impact "is difficult"; Google estimates the user base behind resolvers | Wording fix 1 |
| 5 | The connection kind does little processing and adds less delay | How it works | supported | gRPC post: "does very little processing, adds less latency" | |
| 6 | Google describes a name lookup, then connection balancers | How it works | supported | ch. 19: DNS balancing "should be followed by a level" using virtual addresses, then the network balancer | |
| 7 | Facebook puts these before request balancers | How it works | supported | Katran post: the layer 4 balancer in front of servers that end the connection; traffic "from L4LB to L7LB". "These" reads as the connection balancers, which is right | |
| 8 | Hash a key into a number that picks the machine; this is how a client is kept on one server | How it works | supported | nginx load balancing page, the ip-hash section: requests from one client go "to the same server" | |
| 9 | The partitioning step showed that a plain hash sends most keys elsewhere when the pool changes | How it works | supported | That page's section "Hash modulo N moves most keys when a machine is added". The new link resolves | |
| 10 | nginx's manual says so of its own hash and offers a variant it calls consistent, which moves few | How it works | supported | nginx `hash` entry: "remapping most of the keys"; `consistent`: "only a few keys" | |
| 11 | Brooker's choosers work from a cached copy of the load | How it works | supported | Brooker: each source works "off a cached copy"; the simulation uses a cached copy of queue lengths | |
| 12 | Until refreshed, every request goes to the once-quietest machine, long after it has filled; herd behaviour | How it works | supported | Brooker, the paragraph on stale data. Now in the page's own words | |
| 13 | He calls his simulation very simplistic | How it works | supported | Brooker: "a very simplistic system" | |
| 14 | The best of two stayed ahead over a wide range of data ages | How it works | supported | Brooker: the "clear leader" for refresh intervals from 10 to 70 | |
| 15 | HAProxy, Envoy and AWS share four check settings | How it works | supported | HAProxy `inter`, `fall`, `rise`; Envoy health checking page (interval, timeout, two thresholds); AWS settings table | |
| 16 | A stuck client's requests all go to one machine, however busy it is | What it costs | own inference | Listed. Holds: AWS says later requests go to the same target, "bypassing" the algorithm | |
| 17 | We found no trustworthy figure for what that costs | What it costs | own inference | A statement about the project's reading. The closing note and the research notes agree | |
| 18 | Round robin: the most loaded machine uses up to 2 times the processor of the least loaded | Rough numbers | supported | ch. 20: "a spread of up to 2x in CPU consumption" | |
| 19 | A dead machine can receive traffic for about 2 × 30 = 60 seconds | Rough numbers | own inference | Listed. "About" is now right; each failure also waits for the 5 second time limit | |
| 20 | The paper counts time in the system as a multiple of the time to serve one request | Rough numbers | supported with a wording fix | Mitzenmacher, abstract: service time "exponentially distributed with mean 1" | Wording fix 3 |
| 21 | One random choice: mean 1 ÷ (1 − load), the one-machine formula; 10 at 90% | Rough numbers | supported | Section 1, after Theorem 1. The one-machine page gives the same formula | |
| 22 | Two choices: an upper limit on the mean, 1 + load² + load⁶ + load¹⁴ + load³⁰ and so on | Rough numbers | supported | Theorem 1, read on a rendered page 1: exponent (dⁱ − d) ÷ (d − 1). Stated for an initially empty system over a fixed time, plus a term that vanishes as servers grow | |
| 23 | Each exponent is twice the one before plus 2 | Rough numbers | own inference | Listed. Redone: correct | |
| 24 | We did not read the proof | Rough numbers | supported | Agrees with the ledger row | |
| 25 | At 0.9 the sum is about 2.6, against 10 | Rough numbers | own inference | Listed. Redone: 1 + 0.81 + 0.5314 + 0.2288 + 0.0424 + 0.0015 = 2.614 | |
| 26 | The broken servers drew more than their share of traffic | How it fails | supported | ABL: "a disproportionate amount of traffic" | |
| 27 | The half-working machine meeting a policy that goes by load | How it fails | own inference | Listed. Holds | |
| 28 | An update removed, machine by machine, a network setting the balancer's check needed | How it fails | supported | Netlify, "A bug in the network agent": a route table entry removed as the update reached each node | |
| 29 | Netlify's own monitoring took another path, calling each machine at its own address, and reported them healthy | How it fails | supported with a wording fix | Netlify: its own checks reached the backends "via their own IPs". The timeline says a second kind of check went through the balancer and alerted | Wording fix 4 |
| 30 | AWS, October 2025: checks failed on healthy machines and passed again by turns; capacity removed and returned | How it fails | supported | AWS summary, NLB section: checks "alternating between failing and healthy" | |
| 31 | Automatic failover between zones took capacity out | How it fails | supported | Same section: "capacity being taken out of service" | |
| 32 | Failover moves traffic away from a zone that looks unhealthy | How it fails | supported | AWS Network Load Balancer guide, health checks, the fail-open paragraph: with no healthy target in a zone, that zone's address is removed from DNS. The page does not use the word failover; the summary calls it zone DNS failover | |
| 33 | AWS turned it off to recover and will limit how much capacity failing checks may remove | How it fails | supported | AWS summary: failover disabled at 9:36 AM; a "velocity control mechanism" | |
| 34 | How it shows: machines called unhealthy that answer when reached directly, or that leave and return by turns | How it fails | own inference | Listed. Follows from the two incidents | |
| 35 | Slack: machines marked unhealthy for unreachable dependencies; "panic mode" spread requests across all | How it fails | supported | Slack post, the two passages round 1 cited. "Cause and response" is our reading, listed | |
| 36 | How it shows: most of the pool failing its check at the same moment | How it fails | own inference | Listed. Holds | |
| 37 | The pool shrinks under load, without the comparison to the replication step | How it fails | supported | ABL, "Prioritize your health". The comparison is gone from the page and from the list | |
| 38 | Maglev's drawbacks: half the machines idle, an address that carries no more than one machine can | Going deeper | supported | Maglev 4.1.1: no scaling an address "past the capacity of a single" machine | |
| 39 | All balancers map a connection the same way, with no shared connection state | Going deeper | supported | Katran: no "state synchronization"; Unimog: all use "the same forwarding table" | |
| 40 | Amazon's teams tend to keep fast balancer checks to what is local | Going deeper | supported | ABL: teams "tend to restrict" them | |
| 41 | Brooker's post is about 900 words | Read next | supported | By `wc` on the body as served: about 880 | |
| 42 | Ledger, ch. 19: the stack of name lookup and connection balancers | Sources | supported | As claim 6 | |
| 43 | Ledger, Maglev: 3.3 read through its second limitation, by fact check 1 | Sources | supported | Matches round 1's ledger findings | |
| 44 | Ledger, Mitzenmacher: sentences of section 2; exponents confirmed; used for the two formulas only | Sources | supported | The tails paragraph is gone from the page, so the shorter "Used for" is right. Exponents confirmed again here | |
| 45 | Ledger, Brooker: "simplistic in his words" | Sources | supported | As claim 13 | |
| 46 | Ledger, F5: passive checks in open-source nginx | Sources | supported | Matches the page's remaining use | |
| 47 | Ledger, gRPC post: full text read, the closing table by fact check 1 | Sources | supported | Matches round 1's ledger findings | |
| 48 | Ledger, Kubernetes post: recommends one product, Linkerd | Sources | supported | The post's opening: fix it "with Linkerd" | |
| 49 | List: ch. 20 has clients deciding on "partial and/or stale" state | Own reasoning list | supported | ch. 20, opening of the policies section. Exact words | |
| 50 | List: that the server cannot tell how much traffic follows is our reading | Own reasoning list | supported with a wording fix | As claim 4 | Wording fix 2 |
| 51 | List: Brooker says the best of two rejects herding more strongly, and gives no mechanism | Own reasoning list | supported | Brooker, second paragraph from the end | |
| 52 | List: the bullets on the exponents, the stuck client, Slack's machines, and three "how it shows" lines | Own reasoning list | supported | Each matches the page. There are three such lines and three pictures | |

## Ledger findings

- **Honest.** No row sits at `model memory` or `secondary summary`. No talk is implied to
  have been watched. Each raised level names fact check 1 as the reader.
- **Nothing new rests on an unlisted source.** The Envoy page on balancer types, which
  round 1 found used without a row, is no longer mentioned.
- **The failover gloss (claim 32)** rests on the Network Load Balancer guide. That row's
  "Used for" says only "Failing open". The sentence is in the paragraph the row records
  as read, so the access level is right. Adding "what zone failover does" to "Used for"
  would be tidier; it is optional and is not counted as a fix.
- **The sticky bullet** says AWS "says only that the algorithm is bypassed". AWS also
  says later requests go to the same target. The bullet is close enough, since what it
  claims as ours is "however busy".
- **For the research notes, not the page.** The written log still records the gRPC post
  as a partial read, Mitzenmacher's fixed-point sentences as section 3, Brooker's model as
  a "toy model", and the Kubernetes post's author's employer as selling the product. The
  ledger now follows round 1's corrections and the log does not. Update the log so the two
  agree.

## Link findings

The diff adds one link, to the partitioning step; the file exists and has the section the
sentence points to. The 21 external pages fetched for this check all answered 200 and are
what the ledger says. The other links were checked in round 1 and are unchanged.

## Honesty rules

- **Copied text.** The sentence round 1 flagged as too close to Brooker's is now in the
  page's own words. No new quotation exceeds a short phrase, and each is marked.
- **Invented numbers.** None. The new "against 10" repeats a figure the page derives.
- **Conditions on numbers.** "About" 60 seconds is now right. The two-choice figure keeps
  "a formula for very many servers, not a measurement".
- **Incidents.** Still first-party. The AWS paragraph no longer says whole zones went out.

## What could not be checked, and why

- The reading time in the front matter (now 14 minutes).
- Figures and charts inside the sources, except page 1 of Mitzenmacher's paper.
- Unchanged text, by the scope of this round.
