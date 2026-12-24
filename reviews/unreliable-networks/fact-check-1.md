# Fact check 1: unreliable-networks

**Verdict: FAIL**

Page: `content/blocks/unreliable-networks.md`, with the three SVG files in
`content/assets/unreliable-networks/`. Checked 2026-12-24.

Counts by verdict, 76 claims: supported 43; supported with a wording fix 13;
not supported 5; could not verify 1; own inference 14.

The page fails on five `not supported` items. None is an invented fact about
the world. Four are about what the page says of its own sources (a "we have
no number" statement, a misnamed object in the Facebook row, a figure said to
exist in three versions, an attribution in the ledger), and one is the "Our
own reasoning" list claiming as ours a term that two listed sources use. Each
has a replacement below that can be pasted in.

## How this was checked

Every source in the ledger was downloaded again with one plain request under a
generic client name, and its text was read directly (PDFs through
`pdftotext`, pages with tags stripped). No summarising tool was used. The
robots file of every host was read first; none of the hosts in the ledger
refuses AI clients. No request was refused. Figures and charts inside the
sources were not seen. No video or audio was used.

## Fixes that matter most

In order of weight. Each gives the exact replacement.

**F1. "We found no trustworthy measured rate of network partitions" is
contradicted by the page's own sources (claim 41).** Bailis and Kingsbury,
which the ledger records as read in full, report a measured count: a study of
five years of the CENIC network in California found "more than 500" isolating
partitions (section "CENIC STUDY"). Alquraan's section 2.1 quotes the same
study as a partition "almost once every 4 days", and quotes "40 network
partitions in two years at Google". These are second-hand and each is for one
network, which is a good reason not to print a rate, but it is not "we found
none". "Say as much" also overstates: the quoted sentence is about evidence in
general, not about partition rates. Replace the first paragraph under "Rough
numbers" with:

> This page gives no rate of network partitions. Our sources do quote counts,
> but each is second-hand and for one network: Peter Bailis and Kyle Kingsbury
> cite a study that found more than 500 partitions in five years on a
> California education network. We opened none of the studies behind those
> counts. Bailis and Kingsbury's 2014 survey of real network failures says of
> the evidence in general: "much of what we believe about the failure modes of
> real-world distributed systems is founded on guesswork and rumor."

**F2. The Facebook row measures sites, not connections (claim 46).** Meza's
paper counts "edges", and defines an edge node as "the geographical location
where Facebook deploys hardware to route backbone traffic" (section 3.2). "An
edge connects to the backbone and Internet using at least three links. When
all of an edge's links fail, the edge fails" (section 6). So the figure is how
often a backbone site loses all its links, not how often a connection between
two sites fails. Replace the table row with:

> | Backbone sites that lose every link | half fail less than once in 1,710 hours | Facebook, October 2016 to April 2018 |

Replace the paragraph after the table with:

> The Facebook figure is from a 2018 study by Justin Meza and co-authors. It
> counts sites on the backbone, which the paper calls edges. A site counts as
> failed only when all of its links, at least three, are down. A year has
> 8,760 hours, and 8,760 ÷ 1,710 ≈ 5, so the median site failed about five
> times a year. Half recovered within 10 hours.

In the ledger row for Meza, replace "how a failed connection is counted" with
"how a failed site (the paper's edge) is counted". ("At most about five" also
becomes "about five": 1,710 hours is the median, so the median site fails
about 5.1 times a year.)

**F3. "One figure for Google reaches us in three versions that disagree"
(claim 67).** Read in the sources: Alquraan's paper gives "40 network
partitions in two years at Google" (section 2.1 and Finding 9). The talk
slides give "once every two weeks at Google". Those two roughly agree (40 in
104 weeks is one every 2.6 weeks). The third, "as frequently as once a week",
is in the paper's introduction and is attributed to four studies together, of
production networks in general, not to Google. So there are not three
disagreeing versions of a Google figure. One of the two also comes from the
slides, which are not in the page's ledger. Replace the sentence with:

> Alquraan's study quotes a count for Google from a paper we could read only
> as an abstract, so we do not repeat it.

**F4. "Partial failure" is not ours (claims 8 and 72).** Two listed sources
use the term in the page's sense. Kleppmann's notes, section 1.1: "if one node
has crashed (a partial failure), the remaining nodes may still be able to
continue providing the service", in a paragraph that contrasts this with a
single computer. Gabrielson's article carries the line "The hard realities of
distributed systems, partial failures, network faults, and unpredictable
latency" under its title. The same bullet also asserts that "the paper usually
credited with it is Waldo's": the research notes tag that `[unverified:
memory]` and say it "must not appear on the page as a cited claim", and the
ledger says Waldo supports "Nothing on the page". Do three things:

- Delete the first bullet of "Our own reasoning" entirely.
- In "In plain words", replace "This page calls that **partial failure**."
  with "Kleppmann's notes call that a **partial failure**."
- In the ledger row for Kleppmann, add "section 1.1 on partial failure (read
  by the fact checker)" to the access cell and "the term partial failure" to
  "Used for".

**F5. "Five outcomes against two" is not Gabrielson's (claim 17).** He lists
five outcomes of a remote call. He never counts the outcomes of a local call.
In the ledger row for Gabrielson, replace "five outcomes against two" with
"five outcomes of a remote call". In "Our own reasoning", replace the bullet
"Folding Gabrielson's five outcomes into three." with:

> - Folding Gabrielson's five outcomes into three, and counting two for a
>   local call.

**F6. The FLP sentence drops the assumption the authors call crucial (claim
62).** The page gives the model as "no way to detect a death". The paper's
introduction says: "Crucial to our proof is that processing is completely
asynchronous; that is, we make no assumptions about the relative speeds of
processes or about the delay time in delivering a message", and that there are
no synchronized clocks, "so algorithms based on time-outs, for example, cannot
be used". The paper's model section also says each process "acts
deterministically", and Kleppmann's notes (slide 107) state the result for
deterministic algorithms and say a randomised one gets around it. Without
these the page's "no protocol" reads as wider than the theorem. Replace the
paragraph with:

> **What theory says cannot be done.** Fischer, Lynch and Paterson's 1985
> paper assumes no limit on how slowly a process runs or how long a message
> takes, no shared clocks, and no way to detect a death, so one process cannot
> tell whether another has stopped or is running very slowly. Their theorem:
> in that model no deterministic protocol for agreeing on a value is
> guaranteed to finish if even one process may die. It holds even when every
> message is delivered exactly once. The paper adds that the problem has no
> robust solution "without further assumptions". Agreement is a later step
> on this path.

In the ledger row for FLP add: "one sentence of the model section, that
processes act deterministically, read by the fact checker".

**F7. GitHub 2018: which part lost contact (claim 52).** The report says
Orchestrator "had been active in our primary data center" and that "the US
West Coast data center and US East Coast public cloud Orchestrator nodes were
able to establish a quorum and start failing over clusters". The page's "could
no longer reach the main site" hides that the program runs as several copies
and that its leading copy was inside the cut-off site. Replace "The program
that picks which database copy takes changes could no longer reach the main
site, and moved that role to copies on the other coast." with:

> The program that picks which database copy takes changes runs as several
> copies itself. Those outside the main site lost contact with it, formed a
> majority, and moved that role to database copies on the other coast.

**F8. Cloudflare's report now corrects its own word (claim 56).** The post
ends with a postscript: "the failure we've encountered would be better
characterized as an omission fault rather than a Byzantine fault". This is in
the last paragraphs, which the ledger says were not read. Replace "Cloudflare's
own word for the fault is Byzantine." with:

> Cloudflare called the fault Byzantine; a postscript to the report says
> "omission fault" fits better.

## Claims

Where: SV short version, BR before you read, PW in plain words, HW how it
works, WC what it costs, RN rough numbers, HF how it fails, GD going deeper,
CY check yourself, RW read or watch next, SL sources ledger, OR our own
reasoning.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A message can be lost, delayed, duplicated or reordered | SV, summary, learned | supported | Kleppmann slide 33: "Messages may be lost, duplicated, or reordered"; slide 35: "Messages can be delayed arbitrarily" | |
| 2 | A silent caller cannot tell a lost request, a lost reply, a slow machine or a dead one | SV, CY 1 | own inference | Labelled in OR. Reasoning holds: Kleppmann slide 40 plus section 5.1 | See 73 |
| 3 | Three outcomes of a remote call; any verdict of dead can be wrong | SV, HW, CY 1 | own inference | Labelled in OR (folding five into three). Holds: Gabrielson's UNKNOWN; Kleppmann slide 41 | |
| 4 | one-request: "each hop is a round trip" | BR | supported with a wording fix | `one-request` says time "is counted in round trips" and counts several round trips for a new connection; it does not say a hop is one round trip | "a request is a chain of **hops**, and its time is counted in **round trips**, a message out and its reply back." |
| 5 | Parcel tracker: a scanner that gets no reply sends its scan again | BR, PW | supported | `what-is-system-design`: "A scanner that gets no reply sends a scan again" | |
| 6 | Gabrielson: on one machine the parts share fate; a dead processor leaves nothing to handle | PW | supported | "the CPU spontaneously fries ... not even conceptually possible to handle that error ... they all share fate" | |
| 7 | Caller, network and server can each fail on their own | PW | supported | "CLIENT, SERVER, and NETWORK can fail independently from each other" | |
| 8 | "Partial failure" is this page's own term, not taken from a source | PW, OR bullet 1 | not supported | Kleppmann section 1.1 and Gabrielson's title line both use it. See F4 | F4 |
| 9 | Lamport, 1987 e-mail about servers at his lab, "defined the whole field by it"; the quotation | PW | supported with a wording fix | Quotation exact; dated 28 May 87; mentions the machine room and rebooting the servers. But he writes "It would appear that the following definition has been adopted at SRC": a wry complaint, not a definition of a field | Replace "defined the whole field by it:" with "turned it into a wry definition:" |
| 10 | Eight fallacies, attributed to Peter Deutsch, first is that the network is reliable | PW | supported | The page at nighthacks.com: heading, "Peter Deutsch", item 1 "The network is reliable" | |
| 11 | Four things may have happened; rows of the first picture; which leave the work done | PW, alt text, `same-silence.svg` | own inference | Labelled in OR and in the caption. Logic holds for each row | See 73 |
| 12 | Kleppmann: a standard link model; delay modelled separately, unbounded in the harshest model | HW | supported | Slides 33 and 35; "The other extreme is an asynchronous model" | |
| 13 | TCP hides loss, duplication and reordering; gives up after its own time limit; then the application retries and recognises repeats | HW | supported with a wording fix | Notes: TCP "performs this kind of retry and deduplication ... usually configured with a timeout ... a separate retry and deduplication mechanism needs to be implemented". Reordering is not in the passage | "hides loss and duplication inside one connection." (or keep reordering and add it to OR as general knowledge) |
| 14 | Gabrielson's eight steps, in order | HW | supported | The list POST REQUEST to UPDATE CLIENT STATE | |
| 15 | Refused connection or network unavailable: the server never got it. After a timeout the result is unknown | HW | supported | "the client knows, deterministically, that the request could not possibly have been received"; "the result of the request is UNKNOWN. It may or may not have happened" | |
| 16 | Gabrielson's own list has five outcomes | HW | supported | "five different possible outcomes ... (POST_FAILED, RETRYABLE, FATAL, UNKNOWN, or SUCCESS)" | |
| 17 | "five outcomes against two" credited to Gabrielson; a local call has two | SL, HW | not supported | He gives no count for a local call. See F5 | F5 |
| 18 | Gray 1978: two generals win only together, talk only by runners who may get lost | HW | supported | Gray, subsection "The generals paradox" | |
| 19 | Gray: no fixed-length protocol; the shortest-protocol proof | HW | supported | "no fixed length protocol exists: Let P be the shortest such protocol. Suppose the last messenger in P gets lost ..." | |
| 20 | Kleppmann applies it: a sender learns of arrival only by a reply; silence is ambiguous | HW | supported | Section 2.1: "except by receiving an explicit reply"; "impossible to tell whether ..." | |
| 21 | "The result is narrow": two parties both certain, over a lossy channel | HW | own inference | Labelled in OR. Holds against Gray's statement of the problem | |
| 22 | Gray introduces a protocol that escapes by dropping the fixed bound; any number of messages | HW | supported | "If however, the restriction that the protocol have some finite fixed maximum length is relaxed then a solution is possible ... may require arbitrarily many messages" | |
| 23 | Failure detector; the usual one; what it cannot tell apart | HW | supported | Slide 40, word for word in substance | |
| 24 | A timeout detector is exact only with known bounds on delay and speed and reliable links | HW | supported with a wording fix | Notes: "only in a synchronous crash-stop system with reliable links". The page drops crash-stop | "...have known upper bounds, links are reliable, and a crashed machine stays down." |
| 25 | Real systems behave well mostly, with occasional unbounded delays; the six causes | HW | supported | Text under slide 35; slide 36 | |
| 26 | "the best available is a detector that is right in the end"; may call live dead or dead alive | HW | supported with a wording fix | Notes say a perfect detector "does not exist" there and call the eventually perfect one "a useful failure detector that exists", not the best | "Under those conditions no exact detector exists. What does exist is one that is right in the end." |
| 27 | "A timeout is a decision to stop waiting" | HW | own inference | Labelled in OR. Holds (Kleppmann section 1.3: the client "will have to give up after some timeout") | |
| 28 | Partition: some links drop or delay every message for an extended time | HW | supported | Slide 33 | |
| 29 | Alquraan 2018 names complete, partial and simplex partitions, as defined | HW | supported | Section 2.1, three definitions | |
| 30 | Partial-partition picture: A cannot reach C, both reach B, A believes C is down | alt text, `partial-partition.svg` | own inference | Labelled "Our own drawing". Matches Alquraan's definition and Figure 1 caption text | |
| 31 | Every machine is still running during a partition | HW, SVG | supported | Alquraan section 3: "the nodes on both sides of the partition must be running" | |
| 32 | Huang 2017, drawing on Azure: usual defences assume correct or stopped | HW | supported | "assuming an overly simple failure model in which a component is either correct or stopped (i.e., fail-stop)" | |
| 33 | Definition of grey failure | HW | supported | "at least one app makes the observation that system is unhealthy, but observer observes that system is healthy" | |
| 34 | Example: request handler stuck while "the thread that sends heartbeats" runs | HW, alt text | supported with a wording fix | Paper: "request-handling module is stuck but its heartbeat module is not". It says module, not thread | "while the part that sends heartbeats still runs"; alt text "Its heartbeat part is running" |
| 35 | `half-working.svg`: "Heartbeat thread", "sees: healthy", "sees: dead" | SVG | supported with a wording fix | As 34; paper says the client perceives it "as failed" | Label "Heartbeat sender"; description "whose heartbeat sender still runs" |
| 36 | The list under "What follows for any design" | HW | own inference | Labelled in OR. Each item follows from 15, 20, 23, 26 | |
| 37 | 10 scenarios become 200 with four calls and five outcomes; an illustration | WC | supported | "test each of those scenarios 20 times. Meaning that the test matrix balloons from 10 to 200" | |
| 38 | Gunawi 2018: 101 reports, 12 institutions; loss 1% to 50%; retries cut throughput by orders of magnitude | WC | supported | Abstract; section 3.2: "between 1-50% rate ... collapsed the network throughput by orders of magnitude"; "error masking is not a free operation" | |
| 39 | Core switch: a crash is routed around, silent drops are not; one grey switch delays nearly every request | WC | supported | Huang section 2.1 and section 3 | |
| 40 | "Acting on a verdict costs something too"; two cases below | WC | own inference | Labelled in OR. Holds: GitHub 2012 and 2018 | |
| 41 | "We found no trustworthy measured rate of network partitions"; Bailis and Kingsbury "say as much" | RN | not supported | Bailis and Kingsbury "CENIC STUDY"; Alquraan section 2.1. See F1 | F1 |
| 42 | The quotation on guesswork and rumor; a 2014 survey | RN | supported | Exact, in the introduction. Subtitle: "An informal survey of real-world communications failures" | |
| 43 | Link failures a day mean 40.8, median 18.5; about 80% of links above 99.99%; tens of data centres; October 2009 to September 2010 | RN table | supported | Gill Table 4; key observations; "October 2009 to September 2010"; "tens of data centers" | |
| 44 | Gill and co-authors, 2011; a logged failure need not become an outage | RN | supported | "logged events do not necessarily result in a service outage because of ... network redundancy" | |
| 45 | Very reliable parts still fail daily when there are thousands | RN | own inference | Labelled in OR. Holds; the paper says "tens of thousands of interfaces" | |
| 46 | "Backbone connections between sites"; "a connection counts as failed only when all of its links ... are down" | RN table and text, SL | not supported | Meza sections 3.2 and 6: an edge is a location. See F2 | F2 |
| 47 | 1,710 hours; October 2016 to April 2018; half recover within 10 hours; at least three links | RN | supported | "50% of edges fail less than once every 1710 h"; "50% of edges recover within 10 h" | |
| 48 | 8,760 ÷ 1,710 ≈ 5 | RN | own inference | Labelled in OR. 8,760 ÷ 1,710 = 5.12. "At most" should go: see F2 | F2 |
| 49 | GitHub 2012: pairs, roughly a minute and a half, heartbeats, power-off commands, some undelivered, both active, shut each other down, over five hours | HF | supported | "Fileserver Impact" and "Recovery" sections; post dated December 26, 2012 | |
| 50 | Two machines each acting as the one in charge is called split brain | HF | supported | GitHub 2012: "a 'split-brain' situation where data is written to both nodes simultaneously" | |
| 51 | GitHub 2018: maintenance, 43 seconds, each side held changes the other lacked, 24 hours 11 minutes | HF | supported | Post dated October 30, 2018; summary and timeline | |
| 52 | The failover program "could no longer reach the main site" | HF | supported with a wording fix | See F7 | F7 |
| 53 | Cloudflare November 2020: switch half-worked six minutes; some control protocols ran; traffic not moved to its twin; full failure would have been handled | HF | supported | Timeline entry 14:43 UTC and the paragraph after it | |
| 54 | Roles of the three machines: one could not reach the leader but reached the third; the third reached both; the first called elections; the third voted for the leader; no changes accepted | HF | supported | "node 1 (in the affected rack) and node 3 (the leader)"; "node 1 repeatedly initiated leader elections ... node 2 repeatedly voted for node 3"; "made the cluster read-only". The page has every role right | |
| 55 | Effects lasted 6 hours 33 minutes | HF | supported | First paragraph of the report | |
| 56 | "Cloudflare's own word for the fault is Byzantine" | HF | supported with a wording fix | See F8 | F8 |
| 57 | Calling it a partial partition; the report does not use the term | HF, OR | own inference | Labelled. Holds by Alquraan's definition; the term is absent from the report | |
| 58 | AWS 2012: storage servers kept trying a replaced data-collection server; no alarm; the retrying code leaked memory; days later they could not keep up | HF | supported | First section: "tolerant to missing data ... did not ... set off any alarms"; "continued trying to contact the collection server in a way that slowly consumed system memory"; "By Monday morning" | |
| 59 | "They did not die. They got slow." | HF | supported with a wording fix | The report says volumes saw "degraded performance, and in some cases, became 'stuck'", and servers "began losing the ability to process customer requests". It does not say they only slowed | "Volumes slowed, and some stopped answering." |
| 60 | Alquraan: 136 failures in 25 systems; 90% silent; 88% by isolating one machine | HF | supported with a wording fix | Abstract, Findings 2 and 9. But the paper's "silent" means "no error or warning was returned to the client", not "no reply", which is how this page uses silence everywhere else | "and classed 90% as silent: the client got no error or warning." |
| 61 | The sample is not random | HF | supported | Section 3, "Sampling bias": low-priority tickets removed; "All presented findings should be interpreted with this sampling methodology in mind" | |
| 62 | FLP: the assumption and the theorem | GD | supported with a wording fix | See F6 | F6 |
| 63 | Chandra and Toueg 1995: unreliable failure detectors; agreement despite infinitely many mistakes; abstract only | GD | supported | Abstract on Cornell's repository record, dated 1995-08 | |
| 64 | Kleppmann: a card payment does not match two generals; refund; ask afterwards | GD, CY 2 | supported | Text under slide 25 | |
| 65 | Bailis and Kingsbury conclude both ways | GD | supported | Conclusions: failures "occur in many real-world environments"; "some networks really are reliable" | |
| 66 | Meza: no catastrophic partition cutting data centres off from each other | GD | supported | Section 3.2, exact sense | |
| 67 | A Google figure in three versions that disagree | GD | not supported | See F3 | F3 |
| 68 | The three self-check questions and answers | CY | own inference | Labelled in OR. Answers follow from 15, 33, 64 | |
| 69 | Reading picks: 13 pages; 6 pages; Cloudflare "10 minutes"; chapter 2 covers two generals, timing models, failure detectors; Gabrielson about 20 minutes as our estimate | RW | supported | Page counts confirmed; the Cloudflare post shows "10 minute read"; Gabrielson is about 4,000 words | |
| 70 | Ledger names, venues, years, co-author counts | SL | supported | Huang plus six; Gunawi plus 20; Gill, Jain, Nagappan; Meza, Xu, Veeraraghavan, Mutlu; Lianza and Snook; Gray, 89 pages | |
| 71 | The fallacies were read from the copy on James Gosling's own site, attributed there to Deutsch; no page by Deutsch found | SL | supported | The ledger names that copy and says so plainly. The site's root page carries a link marked as the owner's to a James Gosling account; the list page credits "Peter Deutsch" | |
| 72 | "the paper usually credited with it is Waldo's" | OR bullet 1 | could not verify | Waldo was not opened by anyone (ledger: could not access). The research notes tag this as memory. Not attempted again here. Removed by F4 | F4 |
| 73 | The four rows are ours; "Kleppmann lists what a timeout cannot tell apart" | OR bullet 2 | supported with a wording fix | Kleppmann's slide 40 also lists four: crashed node, temporarily unresponsive node, lost message, delayed message. Section 5.1 separates the two losses: "A request ... may be lost in the network, or an acknowledgement ... might be lost". The page keeps three of his four, splits one and drops "delayed message" | Replace the bullet with: "The four rows of the first picture. Kleppmann lists four things a timeout cannot tell apart (a crashed machine, an unresponsive one, a lost message, a delayed message) and elsewhere separates a lost request from a lost acknowledgement. Splitting the lost message in two, folding the delayed message into "slow", and marking which rows leave the work done are ours." |
| 74 | Posts on Kingsbury's personal site were not used; the site refuses automated readers | SL closing note | supported | That site's robots file was read and does name AI clients. No post was requested. Nothing on the page or in the SVG files cites or links the site. Every Kingsbury-related statement on the page traces to the article copy on Bailis's site | |
| 75 | The three "How it shows" lines; "Silence is the usual sign" | HF | own inference | Labelled in OR. See 60 for the one risk | |
| 76 | `same-silence.svg` labels: work not done, done, done late or not yet, depends when it died | SVG | own inference | Consistent with the page text and with 15 | |

## Ledger findings

1. **Our own reasoning, both directions.** Listed as ours but stated by a
   listed source: "partial failure" (F4). Largely stated by a listed source:
   the four cases (claim 73). Ours but not listed: that a local call has two
   outcomes (F5); "They did not die. They got slow." (claim 59, fixed by
   rewording). Everything else in the list is correctly ours and the
   reasoning holds.
2. **Gabrielson row.** "the refused connection as the one certain failure" is
   too strong: an error reply is also a certain failure. Replace with "the
   refused connection as the case where the client knows the request never
   arrived". The research notes say the author's name came from the library
   survey; the fetched page does carry "Jacob Gabrielson" under the title, so
   that is now confirmed. The unread last quarter includes a summary line worth
   knowing: UNKNOWN means "the request may have succeeded, failed, or received
   but not processed".
3. **Kleppmann row.** Sections 1.1 and 1.3 and the opening of 5.1 were read by
   the fact checker and support the page (the term partial failure; "If the
   client sends an RPC request but receives no response, it doesn't know
   whether or not the server received and processed the request"; lost request
   against lost acknowledgement). The level stays `partial read`; the read
   parts can be extended with the fact checker named.
4. **Alquraan row.** The 88% figure is Finding 9, outside "findings 1 to 5",
   but it is also in the abstract and introduction, so the row is honest. The
   caveat about the sample comes from section 3, "Methodology and
   Limitations", which the row does not list as read. Add it; the fact checker
   read it.
5. **Cloudflare row.** The fact checker read the whole post as text, through
   the postscript. The level can be raised to `full text read` (images not
   seen), credited to the fact checker. See F8 for what the unread part held.
6. **Meza row.** The link is to the publication page; the claims are in the
   PDF that page links, which was read here. "Used for" needs the change in
   F2.
7. **FLP row.** Add the one model-section sentence (F6).
8. **Waldo row.** "Nothing on the page" is true only after F4 removes the
   sentence that credits the term to that paper.
9. **Govindan row.** Honest: abstract only, supports nothing. Stays as is
   after F3.
10. **Slides.** The claim fixed in F3 drew on the OSDI talk slides, which the
    research notes log as `slides read` but the page's ledger does not list.
    With F3 applied nothing on the page rests on the slides, so no row is
    needed.
11. No claim rests on a source at `model memory` or `secondary summary` alone
    once F4 is applied. No talk or video is implied to have been watched.
12. Honesty rules: the two quotations are short, marked and exact. No copied
    figures. No invented numbers. Every number carries its place and period.
    All four incidents are first-party.

## Link findings

Every external link returned the page it claims to. Three redirect, which is
fine: the Gabrielson address now lands on builder.aws.com; both GitHub posts
land on the blog's current addresses; the Cornell handle lands on the eCommons
record. The six internal links point to existing published pages whose titles
match the link text. The three image paths exist.

## Could not check, and why

- Waldo and others, *A Note on Distributed Computing*: not requested. The
  ledger records a refusal and the rule is not to work around it. Claim 72
  rests on it and is removed by F4.
- Posts on Kingsbury's personal site: not requested; its robots file refuses
  AI clients. Nothing on the page depends on them.
- "Deutsch's list at its older address could not be opened": not re-tested.
  Nothing on the page depends on it.
- Figures and charts in every paper, and the diagram in Gabrielson's article:
  not seen. No value on the page lives only in a figure.
- The body of Chandra and Toueg, and of Govindan and others: not read, as the
  page says.
- How the three SVG files render: only their text was read.
