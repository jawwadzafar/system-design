# Fact check 1: timeouts-and-retries

**Verdict: PASS**

Checked 2026-12-24 against the sources themselves. All eighteen ledger sources
were downloaded again with a plain request (every one returned HTTP 200, none
refused) and the passages were found in the page text or PDF text. The
research notes were used only to find where to look. Two further sites were
tried to check descriptors and a date; both refused (HTTP 403) and were not
retried: see "What I could not check".

No claim is `not supported`. Two claims are `could not verify`; both are
small enough to cut or reword (claims 53 and 80) and neither carries a
decision. Seven wording fixes are listed; none blocks the pass, all should be
made.

## Counts

| Verdict | Count |
|---|---|
| supported | 61 |
| supported with a wording fix | 7 |
| not supported | 0 |
| could not verify | 2 |
| own inference (labelled or plainly marked, reasoning holds) | 13 |
| **Total** | **83** |

## Fixes that matter most

1. **Claim 48, Square "with no wait between tries".** Square's report says
   the retries "had a high upper bound (500) and no backoff". It does not say
   there was no wait. "No gap" is Sam Newman's retelling, not the first-party
   wording. Replace "with no wait between tries" with "with no backoff
   between tries" (same length).
2. **Claim 53, the Cloudflare descriptor.** "a company that runs a large
   network for websites" is in no source on the ledger. The incident report
   speaks only of "Cloudflare's network". Cloudflare's own site refused the
   request, so this is `could not verify`. Replace "Cloudflare, a company that
   runs a large network for websites, described this in 2025." with
   "Cloudflare, a network company, described this in 2025." (shorter).
3. **Claim 46, "It never recovers".** The paper says the system "will remain
   there until the load is significantly reduced or the retry policy is
   changed". Replace "It never recovers, though the fault is gone." with "It
   stays stuck, though the fault is gone." (same length).
4. **Claim 59, the 20 ms story.** Amazon's article says "a small number of
   requests" timed out after deployments. Placed straight after "make every
   call time out", the page reads as if all did. Replace "that fired after
   each release" with "that hit a few calls after each release".
5. **Claim 80, the SRE book's year.** Neither chapter page carries a
   publication date; both footers read "Copyright © 2017 Google, Inc.
   Published by O'Reilly Media, Inc." The publisher's catalogue page refused
   the request. In both ledger rows replace ", 2016" with " (no publication
   date on the page; its footer carries a 2017 copyright line)", the wording
   `requirements-first` already uses.

The other wording fixes are claims 36, 40, 49 and 67, in the table.

## Claims

Location key: FM front matter, SA short answer, BR before you read, PW in
plain words, WC when to choose what, CO what it costs, RN rough numbers, HF
how it fails, GD going deeper, CY check yourself, RW read or watch next, LG
ledger and own-reasoning list.

Source key: BL = Amazon Builders' Library article; SRE21 = SRE book "Handling
Overload"; SRE22 = SRE book "Addressing Cascading Failures"; other sources by
name.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Summary and short answer: a time limit on every call; retry only what could pass and is safe to repeat; at most three attempts, growing random wait; cap the retry share | FM, SA, CY 1 | supported | Each part is checked below (claims 9, 16 to 24). The parts match BL, SRE21 and SRE22 | none |
| 2 | Without a limit, one slow service ties up everything that waits on it | SA | supported | BL: a waiting client "holds on to the resources it was using"; SRE22 "Latency and Deadlines": "the frontend consumes resources waiting for a reply" | none |
| 3 | The advice flips when the other side is overloaded: extra attempts add to the problem | SA, PW | supported | BL: "When failures are caused by overload, retries that increase load can make matters significantly worse" | none |
| 4 | The idempotency page "is not published yet" | BR | supported | `content/decisions/idempotency.md` exists with `status: in-review`. True today; must change when that page is published | none now |
| 5 | The phone call to a shop, and the three choices | PW | own inference | Labelled in the own-reasoning list. Holds | none |
| 6 | A remote call can be slow or never answer, unlike a call inside one program | PW | supported | BL: requests "taking longer than usual, and potentially never completing"; Fowler: remote calls "can fail, or hang without a response" | none |
| 7 | A waiting caller keeps memory and network connections; with enough waiting, the caller runs out | PW | supported | BL: "These resources can include memory, threads, connections, ephemeral ports" and "can run out of those resources" | none |
| 8 | Definitions: timeout, retry, backoff, jitter; many failures are brief or hit only some requests | PW | supported | BL: "Timeouts are the maximum amount of time that a client waits"; "partial or transient failures"; backoff "increases the time between subsequent retries"; jitter "a random amount of time" | none |
| 9 | Diagram 1 and its alt text: try 1 no answer at timeout, short random wait, try 2 no answer, longer wait, try 3 answered. "Illustrative, not to scale" | PW, `one-call-three-tries.svg` | own inference | Labelled in the own-reasoning list and in the caption. SVG text, title and desc match the alt text. No numbers. Second wait is drawn twice the first, consistent with doubling | none |
| 10 | Every retry is extra work for the called machine; retrying against an overloaded machine adds load at the worst moment | PW | supported | BL: "A retry can increase the load on the system being called, if the system is already failing because it's approaching an overload" | none |
| 11 | Set a timeout on every call that leaves your program | WC | supported | BL: "set a timeout on any remote call, and generally on any call across processes even on the same box" | none |
| 12 | gRPC sets no time limit unless you ask for one | WC | supported | gRPC Deadlines: "By default, gRPC does not set a deadline which means it is possible for a client to end up waiting for a response effectively forever" | none |
| 13 | gRPC is "a toolkit for calls between services" | WC | supported | Not on the Deadlines page. grpc.io "About" (read by me, not on the ledger): an "RPC framework" that can "connect services in and across data centers" | none |
| 14 | Amazon's example: accept 1 false timeout in 1,000, set the timeout to the latency 999 in 1,000 finish within | WC | supported | BL: "an acceptable rate of false timeouts (such as 0.1%)... the corresponding latency percentile on the downstream service (p99.9 in this example)" | none |
| 15 | Amazon: works inside one region; internet calls need extra time | WC | supported | BL: "for calls within an AWS Region"; "doesn't work in cases where clients have substantial network latency, such as over the internet... we factor in reasonable worst-case network latency" | none |
| 16 | A region is "one group of data centres" | WC | supported | Standard usage; no ledger source defines it. Harmless gloss | none |
| 17 | Sam Newman, "the author", in a 2025 conference talk: let the user's patience win over a more generous technical limit | WC | supported | InfoQ page: QCon London 2025; bio "author of the best selling Building Microservices". Transcript: "Even if your system could tolerate a longer threshold, but your users can't, use your user expectations as the guide" | none |
| 18 | Newman: keep timeouts in configuration so they change without releasing code | WC | supported | Transcript: "make sure you can change your timeouts without changing code and without requiring a redeploy... They should be in some form of configuration" | none |
| 19 | Question 1: a brief fault or one bad server, yes; a request that is itself wrong, no | WC, `three-questions.svg` | supported | SRE22: "Don't retry permanent errors or malformed requests in a client, because neither will ever succeed". Newman: an instance killed for running out of memory while "other healthy nodes" remain | none |
| 20 | Question 2: a timeout does not mean the work was not done; reads are usually safe; creating or paying is not unless the server recognises a repeat | WC, CO, CY 2 | supported | BL: "A timeout or failure doesn't necessarily mean that side effects haven't happened"; "Read-only APIs are typically idempotent, while resource creation APIs may not be". Microsoft Retry pattern, "Idempotency" paragraph and its credit card example | none |
| 21 | The three questions as an ordered checklist; SVG and alt text | WC, `three-questions.svg` | own inference | Labelled. SVG text, title and desc match the page: three questions, "no" leads to "Return the error", three yeses lead to "Wait, then try again" | none |
| 22 | Google's book describes a limit of three attempts per request at Google | WC | supported | SRE21 "Deciding to Retry": "we implement a per-request retry budget of up to three attempts" | none |
| 23 | "At most three attempts" as general advice | SA, WC, CY 1 | own inference | Labelled. Holds as a judgement; the book's reason is specific to Google ("the whole datacenter is likely overloaded") | none |
| 24 | Back off with a ceiling; double the wait limit after each failure | WC | supported | BL: "capped exponential backoff". Doubling: simulator `expo` returns `min(self.cap, pow(2, n)*self.base)`; AWS SDK page: `base_delay × 2^retry` | none |
| 25 | Add jitter: sleep a random time between zero and the current wait limit | WC | supported | Simulator, `ExpoBackoffFullJitter`: `v = self.expo(n)`, `return random.uniform(0, v)` | none |
| 26 | Retry in one place; if every layer retries, attempts multiply | WC | supported | BL: "our best practice is to retry at a single point in the stack"; "the retries at each layer multiply" | none |
| 27 | Keep a retry budget as a share of all requests; Google's book uses 10% | WC | supported | SRE21: "Each client keeps track of the ratio of requests that correspond to retries. A request will only be retried as long as this ratio is below 10%" | none |
| 28 | Listen to the server: if it says it is overloaded, do not retry | WC | supported | SRE22: "Return a specific status when overloaded so that clients and other layers back off and do not retry". Note: in SRE21 a plain "task overloaded" error is retried and only "overloaded; don't retry" stops it. See ledger finding 3 | none |
| 29 | Pseudocode: three attempts, return on success, non-retryable, last attempt or no budget; `sleep(random(0, limit))`; `limit = min(cap, limit * 2)` | WC | own inference | Labelled. Logic holds. Attempts 1 and 2 can sleep, attempt 3 returns. First wait is up to base, second up to twice base | none |
| 30 | The random sleep is "the form called full jitter", taken from the simulator code the Amazon jitter article links to, not from the article's text | WC, LG | supported | Simulator class `ExpoBackoffFullJitter` returns `random.uniform(0, v)`; the article names "Full Jitter" and says "You can get our simulator code on GitHub, in the aws-arch-backoff-simulator project". The article's link goes to the `awslabs` address, which redirects to the `aws-samples` repository the ledger links. Indexing differs: the simulator's client adds 1 to `attempt` before calling `backoff`, so its first wait is up to twice the base; the pseudocode's first wait is up to the base, which is what the AWS SDK page documents ("retry starts at 0 for the first retry"). The page claims only the jitter line, so no fix | none |
| 31 | "say 100 ms" as the base | WC | own inference | Illustrative input, marked "say"; reused in the labelled 3.3 second example | none |
| 32 | Any useful timeout will sometimes cut off a call about to succeed; you choose how often | CO | supported | BL: "we choose an acceptable rate of false timeouts" | none |
| 33 | Amazon calls retries selfish: the caller spends more of the server's time to improve its own chances | CO | supported | BL: "Retries are 'selfish.' In other words, when a client retries, it spends more of the server's time to get a higher chance of success". See honesty note 1 | none |
| 34 | A timed-out request may still be running; a retry can make it happen twice | CO | supported | BL as claim 20; SRE22 "Missing deadlines": servers "spend resources handling requests that will exceed their deadlines on the client" | none |
| 35 | 3 × 1 + 0.1 + 0.2 = 3.3 seconds | CO | own inference | Labelled, "with made-up inputs". Redone: 3.3. Consistent with the pseudocode (waits up to 100 ms, then 200 ms) | none |
| 36 | Google's book warns that a rising retry rate is easily read as a symptom when it is part of the cause | CO | supported with a wording fix | SRE22: "Graphs of retry rates can be an indication of bad retry behavior, but may be confused as a symptom instead of a compounding cause". "rising" and "easily" are not in the book | Replace "a rising retry rate is easily read" with "a retry-rate graph can be read" |
| 37 | "Count retries and put them on a graph"; "More settings" | CO | own inference | First is labelled. Second is unlabelled but plainly follows from the page's own list | none |
| 38 | Layer arithmetic: 3, 9, 27 calls; chart values 3, 9, 27, 81, 243; "Derived... Not measured" | RN, `calls-by-layers.svg`, CY 2 | own inference | Labelled on the page, in the caption and inside the SVG. Redone: 3^1 = 3, 3^2 = 9, 3^3 = 27, 3^4 = 81, 3^5 = 243. Bar lengths in the SVG path data are 2.7, 8, 24, 72 and 216 units, which is calls × 0.889 as the file's comment says. Labels, desc and alt text agree | none |
| 39 | Amazon's guidance works the five-layer case and reaches the same 243 | RN, LG | supported | BL: "a five-deep stack of service calls... three retries at each layer... the load on the database will increase 243x... first three tries, then nine tries". The article says "retries" but counts tries, so the page's "attempts" is the right reading | none |
| 40 | Three attempts, no budget: almost 3 times normal traffic. With retries capped at 10%: "the worst case is about 1.1 times" | RN | supported with a wording fix | SRE21: "to somewhere just below 3X"; the per-client budget "reduces the growth to just 1.1x in the general case". The book does not call 1.1 the worst case | Replace "the worst case is about 1.1 times" with "growth falls to about 1.1 times" |
| 41 | The long-timeout example: 1,000 requests a second, 0.1 s each, 1,000 at once; 100 in progress; 5% never finish, 100 s timeout; 50 × 100 = 5,000; 950 × 0.1 = 95; 1,000 ÷ 5,095 = 19.6%; about 80% fail | RN | supported | SRE22 "Bimodal latency": "10 servers, each with 100 worker threads"; "1,000 QPS and requests complete in 100 ms"; "5,000 threads (50 QPS * 100 seconds)"; "19.6% of the requests (1,000 threads available / (5,000 + 95) threads' worth of work), resulting in an 80.4% error rate". Redone: 1,000 ÷ 5,095 = 0.1963 | none |
| 42 | "Places" for threads, and the total instead of ten servers of 100 | RN, HF, LG | own inference | Labelled in the own-reasoning list. The rewording loses nothing the arithmetic needs | none |
| 43 | "We found no measured figure for how much retries multiplied load in a real outage" | RN | own inference | Holds for the sources read. The nearest is the metastable paper's "worst-case work amplification of over 100×" for one unnamed system, which is a worst case, not a measurement in an outage | none |
| 44 | The retry loop: slow server, timeouts, retries, more load; the fault can end and the loop continues | HF, CY 3 | supported | SRE22 "Retries": "the retries themselves may be keeping the backend in an overloaded mode"; BL: retries "can even delay recovery by keeping the load high long after the original issue is resolved" | none |
| 45 | 2021 paper "Metastable Failures in Distributed Systems": idealised example; fast below 300 queries a second; 280 sent, one retry on timeout; 10 s network fault; 2 × 280 = 560 | HF | supported | Section 2.1: "under 100 ms if the queries-per-second (QPS) is below 300"; "another retry query if the first query does not return in 1 s"; "receiving 280 QPS and a 10 s outage affects the network switch"; "client queries will continue at 560 QPS due to retries". Figure 2 caption: "an idealized web application". HotOS '21 | none |
| 46 | "It never recovers, though the fault is gone" | HF | supported with a wording fix | Paper: "It will remain there until the load is significantly reduced or the retry policy is changed". It recovers once someone acts, as the page's own defence line says | Replace "It never recovers" with "It stays stuck" |
| 47 | Square, "a payments company", reported this in 2017 | HF | supported | Report dated March 17, 2017; lists "payment processing" first among affected products and speaks of "our payment processing flow". Square's own "About" page (read by me, not on the ledger) describes its start in card payments | none |
| 48 | Code in its sign-in service retried a failed database operation up to 500 times "with no wait between tries" | HF | supported with a wording fix | Report: "'Multipass', our customer authentication service"; "a specific code path in Multipass which retries a Redis optimistic transaction. We determined the retries had a high upper bound (500) and no backoff causing a harmful feedback loop". "No backoff" is the first-party wording; "no gap" is Newman's | Replace "with no wait between tries" with "with no backoff between tries" |
| 49 | Merchants could not use "the service" for almost two hours | HF, LG | supported with a wording fix | Report: "Service outage for all merchants between 10:02AM-11:55AM". 11:55 − 10:02 = 113 minutes; "almost two hours" is labelled as ours. "the service" reads as the sign-in service; the outage covered most Square products | Replace "could not use the service" with "could not use Square" |
| 50 | Restarting the sign-in service did not help; recovery came with a change that let engineers turn the retries down | HF | supported | Report, 10:25: "We shut Multipass off and turned it back on... This theory was proven false". 11:48: "Multipass deploy providing the ability to reduce retries on Redis transactions... immediately recovered" | none |
| 51 | Defence: few attempts, backoff, a retry budget; to recover, cut the load sharply or stop the retries | HF, CY 3 | supported | SRE22: "you must dramatically reduce or eliminate the load on the frontends until the retries stop"; "fix the retry behavior... reduce load significantly, or cut requests off entirely" | none |
| 52 | Callers that failed together and wait the same time return together | HF | supported | BL "Jitter": "If all the failed calls back off to the same time, they cause contention or overload again when they are retried" | none |
| 53 | Cloudflare is "a company that runs a large network for websites" | HF | could not verify | Not in the incident report, which says only "Cloudflare's network". Cloudflare's own site refused the request (HTTP 403); not retried. Rests on memory alone | Replace "Cloudflare, a company that runs a large network for websites, described this in 2025." with "Cloudflare, a network company, described this in 2025." |
| 54 | Cloudflare, 2025: a bug made the dashboard call an internal service many times a page instead of once, retries included, and the service was overwhelmed | HF | supported | Report: "the API call executed many times during a single dashboard render instead of just once"; "including retries in the event of failure"; "ultimately overwhelming the service". The report adds that this "coincided with a service update to the Tenant Service API, compounding instability"; the page omits that second cause, which does not change the point | none |
| 55 | When the service restarted, every open dashboard signed in again at once and made it unstable again; Cloudflare said it would add random delays | HF | supported | Report: "When we restarted the Tenant Service, everyone's dashboard began to re-authenticate with the API. This caused the API to become unstable again"; "changes to the dashboard that include random delays to spread out retries" | none |
| 56 | AWS, 2011: part of its storage service became slow in one location; a create-volume request had a long timeout; slow calls piled up until they used every place in a worker pool shared across the region; requests for healthy locations failed too | HF | supported | AWS summary, dated April 29, 2011: "the cluster became unable to service 'create volume' API requests. Because the EBS control plane (and the create volume API in particular) was configured with a long time-out period, these slow API calls began to back up and resulted in thread starvation... a regional pool of available threads... completely filled up... began to fail API requests for other Availability Zones in that Region as well" | none |
| 57 | Defence: shorter timeouts, and failing at once when a server is known to be down | HF, LG | own inference | "Shorter timeouts" is labelled; AWS: "improve our timeout logic to prevent thread exhaustion". Failing at once: SRE22, "if a backend is unavailable, it's usually best to immediately return an error" | none |
| 58 | A small rise in latency can make every call time out and retry | HF | supported | BL: "Increased small backend latency leading to a complete outage, because all requests start being retried" | none |
| 59 | Amazon describes a timeout of about 20 ms "that fired after each release": the timer included opening a new secure connection, which took longer | HF | supported with a wording fix | BL: "we saw a small number of timeouts talking to a dependency immediately following deployments. The timeout was set very low, to around 20 milliseconds... the timer included establishing a new secure connection... we saw a small number of requests time out". Only a few calls, not all | Replace "that fired after each release" with "that hit a few calls after each release" |
| 60 | Defence: measure before choosing, and check what the timer covers | HF | supported | BL: start "with the latency metrics of the downstream service"; "pay careful attention to the exact meaning of the timeout socket options, and what work is being done" | none |
| 61 | If each layer invents its own timeout, lower layers work on requests the top caller abandoned | GD | supported | SRE22 "Deadline propagation": server C "processes the request thinking it has 15 seconds to spare, but is not doing useful work" | none |
| 62 | Deadline propagation: one deadline at the top, the remainder sent with every call; 30 s, uses 7, next gets 23; uses 4, next gets 19 | GD | supported | SRE22: "if server A selects a 30-second deadline, and processes the request for 7 seconds... the RPC from A to B will have a 23-second deadline. If server B takes 4 seconds... the RPC from B to C will have a 19-second deadline" | none |
| 63 | gRPC: propagation on by default in Java and Go, must be switched on in C++; the server's own code still has to stop work it started | GD | supported | gRPC Deadlines: "In some languages this behavior needs to be explicitly enabled (e.g. C++) and in others it is enabled by default (e.g. Java and Go)"; "the server application is responsible for stopping any activity it has spawned" | none |
| 64 | Google's book says to always use randomised exponential backoff | GD | supported | SRE22: "Always use randomized exponential backoff when scheduling retries" | none |
| 65 | Marc Brooker is "an AWS engineer" | GD | supported | His blog's sidebar, on all three posts: "I am an engineer at Amazon Web Services (AWS) in Seattle" | none |
| 66 | Brooker, 2022: backoff spreads a short spike but, with many independent callers, only delays work in a long overload; new callers have not heard the bad news | GD | supported | "What is Backoff For?", 11 Aug 2022: "it spreads out the spike"; "They only hear the bad news after their first try"; "It just defers work to a future time" | none |
| 67 | "What limits total work is a cap on retries" | GD | supported with a wording fix | Brooker: "The only way to deal with long-term overload is to reduce load"; a good retry policy reduces "the number of second tries". A retry cap limits the retries, not first tries, so "total work" overstates | Replace "What limits total work" with "What limits retry work" |
| 68 | Token bucket: each success adds a fraction of a token, each retry spends a whole one | GD | supported | Brooker, "Fixing retries...": "each success could deposit 0.1 tokens, and each retry could consume 1 token" | none |
| 69 | AWS documents a standard retry mode, opt-in when read in December 2026: three attempts, full jitter, waits capped at 20 seconds, a bucket of 500 tokens | GD, LG | supported | AWS SDKs and Tools reference: "The behavior described on this page requires opting in until it becomes the default behavior"; "Max attempts... 3"; "exponential backoff with full jitter"; "The maximum backoff cap is 20 seconds"; "Budget capacity 500 tokens". The opt-in wording is right. The DynamoDB clients default to 4 attempts; the page's "three" is the general default | none |
| 70 | Each client sees only its own traffic; in Brooker's simulation, the same traffic across more clients made the bucket drain too slowly | GD | supported | Brooker: "the same total number of requests divided among 10, 100, and 1000 clients"; "The token bucket strategy... doesn't deplete its bucket fast enough". AWS page: the budget "is not shared across processes or hosts" | none |
| 71 | A circuit breaker counts failures and, past a threshold, fails calls at once without sending them, testing again later | GD | supported | Fowler: "Once the failures reach a certain threshold, the circuit breaker trips, and all further calls... return with an error, without the protected call being made at all"; half-open "trial call". Microsoft: Closed, Open and Half-Open states | none |
| 72 | "The software author Martin Fowler" and Microsoft present it as a defence against failures that spread | GD | supported | Fowler: "cascading failures across multiple systems... the Circuit Breaker pattern to prevent this kind of catastrophic cascade". Microsoft: "You want to prevent cascading failures". Descriptor: his own "About" page (read by me, not on the ledger): "an author, speaker... on the topic of software development" | none |
| 73 | Amazon: breakers add a second mode of behaviour that is hard to test and can slow recovery | GD | supported | BL: "circuit breakers introduce modal behavior into systems that can be difficult to test, and can introduce significant addition time to recovery" | none |
| 74 | Brooker: real services often fail in part, and a breaker that opens fails the requests that would have worked | GD | supported | "Will circuit breakers solve my problems?": "If you say yes, it's down, then you've made service worse for Jane and Tracy"; "Circuit breakers are designed to turn partial failures into complete failures" | none |
| 75 | Which layer: Amazon one point in the stack; Google the layer directly above the refusal; Microsoft the lower task fails fast and the higher decides; all agree not every layer | GD | supported | BL as claim 26 (its condition: "for low-cost control-plane and data-plane operations"). SRE21: "only be retried at the layer immediately above the layer that is rejecting them". Microsoft Retry pattern: "configure the lower-level task to fail fast and report the reason for the failure back to the task that invoked it" | none |
| 76 | Self-check 2: two layers of three attempts send up to 3 × 3 = 9 calls | CY | own inference | Redone: 9. Matches the labelled layer arithmetic | none |
| 77 | Self-check 3: overload outlasting a 10 second fault is the retry loop; stop or cap retries, or cut load | CY | supported | Metastable paper, section 2.1, and SRE22, as claims 45 and 51 | none |
| 78 | Read next: BL article "about 10 minutes"; SRE chapter 22 sections "about 15 minutes"; Square "a short read"; Brooker "about 5 minutes"; Newman talk "about 51 minutes" | RW | supported | Labelled as the project's estimates except the talk. BL text is about 1,900 words; the two SRE sections about 2,400 words; Square's page says "5 minute read"; Brooker's post about 1,000 words; InfoQ shows 50:50. Chapter 22 is "Addressing Cascading Failures" | none |
| 79 | Read next: "We read most of it and did not see its charts" (Brooker); "We read the transcript and did not watch the video" (Newman) | RW | supported | Match the research log. See ledger finding 1: the Brooker post can now be recorded as read in full | none |
| 80 | The SRE book is dated 2016 (two ledger rows) | LG | could not verify | Neither chapter page states a publication date. Both footers: "Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc." The research log marks 2016 "year from memory". The publisher's catalogue page refused the request (HTTP 403); not retried | In both rows replace ", 2016" with " (no publication date on the page; its footer carries a 2017 copyright line)" |
| 81 | Other ledger dates and venues: BL 2019; jitter article 2015; Brooker posts 2022; Fowler 2014; paper HotOS 2021; Newman QCon London 2025; Square 2017; Cloudflare 2025; AWS summary 2011 | LG | supported | BL: "Published Dec 5, 2019". Jitter article: "by Marc Brooker on 04 MAR 2015". Blog index dates 16 Feb, 28 Feb and 11 Aug 2022. Fowler: "6 March 2014". Paper: "HotOS '21, May 31-June 2, 2021". InfoQ: QCon London 2025. Square: "March 17, 2017". Cloudflare timeline: 2025-09-12. AWS: "April 29, 2011" | none |
| 82 | The Builders' Library link redirects to a copy of the same article on another AWS site | LG | supported | The request ended at a `builder.aws.com` address serving the same article, same title and date | none |
| 83 | "Charts in these sources are images and we did not see them; no number on this page comes from a chart. We did not watch any video." | LG | supported | Every number on the page was found in source prose, a table or code. None depends on a chart | none |

## Diagrams and pseudocode

- `one-call-three-tries.svg`: wording matches the page and alt text. No
  numbers. Nothing to fix.
- `three-questions.svg`: the three questions, their order and the outcomes
  match the numbered list. Nothing to fix.
- `calls-by-layers.svg`: arithmetic redone (3, 9, 27, 81, 243). Bar lengths
  are proportional to the values. The file carries its own "Derived... Not
  measured" label. Nothing to fix.
- Pseudocode: the jitter line has the same form as the simulator's
  `random.uniform(0, v)`. The doubling and the cap match the simulator's
  `min(self.cap, pow(2, n)*self.base)`. The starting point differs by one
  step (claim 30) and the pseudocode's choice matches the AWS SDK page. The
  page's statement about where the line came from is accurate.

## Ledger findings

1. **Two levels can be raised, on the fact checker's reading.** I read all
   159 lines of `backoff_simulator.py`, and all of "What is Backoff For?"
   including the last footnote (its two charts are images, not seen). Both
   rows may be changed to `full text read`, saying the fact checker read the
   remainder on 2026-12-24. The "Read next" line "We read most of it" may
   then become "We read it" if the writer wishes.
2. **Access levels match the research log** for the other sixteen rows. One
   small looseness: the gRPC row says `full text read` while the log says
   the language-support list was skipped. I read the whole page text; the
   level stands.
3. **"Overloaded, do not retry" is filed under SRE21.** That chapter's
   practice is finer than the page's bullet: a plain "task overloaded" error
   is retried, and "overloaded; don't retry" is the signal that stops it.
   The bullet as worded is supported by SRE22 ("Return a specific status
   when overloaded so that clients and other layers back off and do not
   retry"). Add "listen to the server" to the SRE22 row's "Used for".
4. **Descriptors rest on pages not on the ledger.** gRPC as a toolkit,
   Fowler as a software author and Square as a payments company check out
   against each party's own site, read by me today. Brooker as an AWS
   engineer and Newman as an author are on the ledger pages themselves.
   Cloudflare's descriptor could not be checked (claim 53). No ledger row is
   needed for one-phrase descriptors, but nothing else should lean on them.
5. **Nothing on the page rests on `model memory` or `secondary summary`
   alone**, apart from claims 53 and 80. No talk is implied to have been
   watched. The Square row is `partial read` and the page's Square claims all
   fall inside the part read.
6. **The SRE year** (claim 80) also appears as "2016" in the ledgers of
   `estimate-load`, `sync-or-async` and `add-a-cache`. Outside this report's
   scope, but the same fix applies.

## Link findings

All eighteen ledger links and all five "Read or watch next" links returned
HTTP 200 on a plain request and lead to the named document. The Builders'
Library link redirects to another AWS site, which the page says. The
simulator link is to the `aws-samples` repository; the article's own link
uses the older `awslabs` address and redirects there. The relative link to
`estimate-load.md` and the three image paths exist.

## Honesty rules

1. **Copied text.** No long copied passage. One near-verbatim run in claim
   33: "spends more of the server's time" is the article's phrase, unmarked.
   It is attributed and short; acceptable, but "uses more of the server's
   time" would remove the question.
2. **Figures.** None copied. All three diagrams are the project's own.
3. **Numbers.** None invented. Each sourced number carries its condition
   ("its own example", "idealised example", "works an example", "when we
   read it in December 2026"). Derived numbers are labelled.
4. **Incidents.** All three (Square, Cloudflare, AWS) are first-party
   reports.

## What I could not check, and why

- Cloudflare's descriptor (claim 53): the company's own site returned HTTP
  403 to a plain request. Not retried by another route.
- The SRE book's 2016 date (claim 80): the publisher's catalogue page
  returned HTTP 403. Not retried by another route. The chapter pages give
  only a 2017 copyright line.
- Charts in the jitter article, the Brooker posts, the Square and
  Cloudflare reports and Figure 2 of the paper are images. No claim on the
  page depends on them.
- Newman's slides and video. The transcript alone supports the claims made.
- The printed jitter formulas in the 2015 article are images; the simulator
  code was used instead, as the page says.
