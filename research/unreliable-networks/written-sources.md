# Research notes: "What can go wrong between two machines?" (written sources)

Researcher pass over written sources for step 11 of the path, a building block page (slug
`unreliable-networks`). Talks, slides and first-party incident reports are in
`talks-and-incidents.md`; they are cross-referenced here as T-rows and I-rows. Date of access for
every URL: 2026-12-24.

**How sources were read.** Web access was available. Each page or PDF was downloaded with one plain
request under a generic client name and its text (HTML stripped of tags, PDFs through `pdftotext`)
was read directly, not through a summarising tool. One web search was used only to look for an
author-hosted copy of one paper; nothing is cited from a search digest. Long documents were read by
section: each row says which sections. Figures, charts and images were not seen, so no value that
lives only in a figure is cited. Where a site refused the request the source is logged
`could not access` and no other route was tried.

**One refusal found after the fact.** Three posts on aphyr.com (Kyle Kingsbury's personal site)
were downloaded before the site's robots file was read. That file names this kind of client among
those it disallows from the whole site and signals that its pages are not to be used as AI input.
That is a refusal. The downloaded text was deleted, nothing in these notes rests on it, and the
posts are logged `could not access` (row X3). The Bailis and Kingsbury article is cited only from
the copy on Bailis's own site, whose robots file allows it.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means simple arithmetic or logic of my own from verified inputs.

Quotations are for the fact checker to locate passages. They are **for checking, not for the
page**. Each is under 25 words.

**What this page must not repeat.** `one-request` already covers the stages of a request, round
trips, connection setup and DNS and certificate failures. `timeouts-and-retries` settles how to
choose a timeout, backoff, jitter, retry budgets and circuit breakers. `idempotency` settles keys
and deduplication. These notes supply the mechanism underneath those decisions: why the caller is
uncertain at all.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | "The Eight Fallacies of Distributed Computing" (one-page list) | Attributed on the page to Peter Deutsch; hosted on James Gosling's own site (Gosling is credited elsewhere, in S2, with adding the eighth) | undated page | https://nighthacks.com/jag/res/Fallacies.html | 1 | full text read | The whole page: two sentences of introduction and the eight items. This is Gosling's copy, a first-hand participant's, not a page by Deutsch himself. |
| S2 | "Fallacies of Distributed Computing Explained" (white paper based on a blog series) | Arnon Rotem-Gal-Oz | undated in the text read (the paper cites sources up to 2006) | https://arnon.me/wp-content/uploads/Files/fallacies.pdf (the author's own site; 11 pages) | 2 | partial read | The introduction (history of the list), the sections on "The network is reliable", "Latency is zero" and the start of "Bandwidth is infinite". The other five sections and the summary were not read. |
| S3 | E-mail "distribution", 28 May 1987, and the note about it on his publications page | Leslie Lamport | 1987 | https://lamport.azurewebsites.net/pubs/distributed-system.txt and https://lamport.azurewebsites.net/pubs/pubs.html | 1 | full text read | The whole e-mail (about 200 words). On the publications page, only the one-sentence note that introduces the e-mail. |
| S4 | "Notes on Data Base Operating Systems" (in *Operating Systems: An Advanced Course*, Springer LNCS 60) | Jim Gray | 1978 | https://jimgray.azurewebsites.net/papers/dbos.pdf (the Jim Gray archive hosted by his employer, Microsoft; 89 pages) | 1 | partial read | Only the subsection headed "The generals paradox" and the opening of the next subsection on two-phase commit, plus the paragraphs just before it on repeatable undo and redo. The other 85 or so pages were not read. |
| S5 | "Impossibility of Distributed Consensus with One Faulty Process" (JACM 32(2)) | Michael Fischer, Nancy Lynch, Michael Paterson | April 1985 | https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf (Lynch's research group at MIT; 9 pages) | 1 | partial read | Abstract and the whole introduction (the first two pages). The model section and the proof were not read. |
| S6 | "Unreliable Failure Detectors for Reliable Distributed Systems" (Cornell technical report 95-1535; the journal version is JACM 1996) | Tushar Chandra, Sam Toueg | August 1995 | https://hdl.handle.net/1813/7192 (Cornell's own repository record) | 1 | abstract only | The abstract on the repository record. The PDF download returned an error (405) and was not pursued. |
| S7 | "The Network is Reliable: An informal survey of real-world communications failures" | Peter Bailis, Kyle Kingsbury | 2014 (ACM Queue; the PDF's creation date is 18 July 2014) | https://www.bailis.org/papers/partitions-queue2014.pdf (**the copy on Bailis's own site**, 13 pages; the journal's address was not requested) | 1 | full text read | All of the body, pages 1 to 12, and references 1 to 17. The last few references on page 13 were cut off in my output. |
| S8 | "Understanding Network Failures in Data Centers: Measurement, Analysis, and Implications" (SIGCOMM '11) | Phillipa Gill, Navendu Jain, Nachiappan Nagappan | 2011 | https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/sigcomm11netwiser.pdf (Microsoft Research, the employer of two authors) | 1 | partial read | Abstract, introduction with the key observations, the data-source paragraph giving the study period, Table 4 (failures per day), and the passages on load balancers, time to repair, redundancy (43%) and packets lost, found by searching the text. Figures not seen. Other sections not read. |
| S9 | "A Large Scale Study of Data Center Network Reliability" (IMC '18) | Justin Meza, Tianyin Xu, Kaushik Veeraraghavan, Onur Mutlu | 2018 | https://research.facebook.com/publications/a-large-scale-study-of-data-center-network-reliability/ (Meta Research publication page and the PDF it links) | 1 | partial read | Abstract, the list of major observations in the introduction, the automated-repair paragraph, Table 2 (root causes) with its commentary, and the backbone passages on edge failure and repair times, found by searching. Figures not seen. |
| S10 | "Evolve or Die: High-Availability Design Principles Drawn from Google's Network Infrastructure" (SIGCOMM '16) | Ramesh Govindan, Ina Minei, Mahesh Kallahalla, Bikash Koley, Amin Vahdat | 2016 | https://research.google/pubs/evolve-or-die-high-availability-design-principles-drawn-from-googles-network-infrastructure/ | 1 | abstract only | The abstract on Google's publication page. An older PDF address on Google's site returned 404 and no PDF link was found in the page text. |
| S11 | "Gray Failure: The Achilles' Heel of Cloud-Scale Systems" (HotOS '17) | Peng Huang, Chuanxiong Guo, Lidong Zhou, Jacob Lorch, Yingnong Dang, Murali Chintalapati, Randolph Yao | 2017 | https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf (Microsoft Research) | 1 | full text read | The whole six-page paper. Figures seen only as their captions and stray labels; one formula was garbled by the text extraction (see section 3). |
| S12 | "Fail-Slow at Scale: Evidence of Hardware Performance Faults in Large Production Systems" (FAST '18) | Haryadi Gunawi and 20 co-authors from 12 institutions | 2018 | https://www.usenix.org/system/files/conference/fast18/fast18-gunawi.pdf (USENIX open access) | 1 | partial read | Abstract, introduction, the passages on fault conversion (section 3.2) and time to detect (section 3.5). The rest was not read. |
| S13 | "An Analysis of Network-Partitioning Failures in Cloud Systems" (OSDI '18) | Ahmed Alquraan, Hatem Takruri, Mohammed Alfatafta, Samer Al-Kiswany | 2018 | https://www.usenix.org/system/files/osdi18-alquraan.pdf (USENIX open access) | 1 | partial read | Abstract, introduction, section 2.1 (types of partition), Findings 1 to 5 with Tables 2, 3, 5 and 6 as extracted text. Sections 5 onward (testing, the NEAT tool) were not read. |
| S14 | "Challenges with distributed systems" (Amazon Builders' Library) | Jacob Gabrielson | undated in the text read | https://aws.amazon.com/builders-library/challenges-with-distributed-systems/ (redirects to builder.aws.com) | 1 | partial read | From the introduction through the section "Handling unknown unknowns" and the first lines of the section on herds: roughly the first three quarters. The remaining sections were not read. The author's name is from the library survey, not from the fetched text. |
| S15 | "Implementing health checks" (Amazon Builders' Library) | Author not captured from the fetched text | undated in the text read | https://aws.amazon.com/builders-library/implementing-health-checks/ (redirects to builder.aws.com) | 1 | partial read | Only sentences found by searching for liveness checks, fail open, gray failures and zombie servers. The article was not read through. |
| S16 | "Jepsen: etcd 3.4.3" | Kyle Kingsbury (Jepsen) | 30 January 2020 | https://jepsen.io/analyses/etcd-3.4.3 | 1 | partial read | The abstract, the background section's first paragraphs, and sentences found by searching for partitions, pauses and leases. The site's robots file disallows only one path, which was not requested. |
| S17 | "Distributed Systems" lecture notes, University of Cambridge Computer Science Tripos Part IB, 2021/22 | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf (the author's department) | 2 | partial read | Section 2.1 (two generals) in full, the parts of section 2.3 on links, network partitions and timing models, and the part of section 2.4 on failure detectors. The other sections were not read. These notes are the lecturer's written version of talk T1. |
| X1 | "A Note on Distributed Computing" (Sun Microsystems Laboratories TR-94-29) | Jim Waldo, Geoff Wyant, Ann Wollrath, Sam Kendall | 1994 | Waldo's pages on two Harvard hosts; the ACM record | 1 | could not access | Both Harvard hosts and the ACM record answered 403 ("Access Denied"). Not worked around. The only other copies a search found are on a course page, a university mirror and a document-sharing site: third-party hosts, not used. Supports no claim. |
| X2 | Rotem-Gal-Oz's paper at its older address; Deutsch's list at its Oracle blog address | as S2, S1 | | rgoarchitects.com; blogs.oracle.com | | could not access | The first did not answer at all (no connection). The second answered 403. S1 and S2 are other copies published by a participant and by the author. |
| X3 | "The network is reliable" (blog version), "Jepsen: On the perils of network partitions", "Jepsen: Redis" | Kyle Kingsbury | 2013 | aphyr.com | 1 | could not access | The site's robots file refuses this kind of client. See the note at the top. Supports no claim. |
| X4 | The ACM Queue page for S7 | | | queue.acm.org | | could not access | Not requested: the site is recorded elsewhere in this repository as refusing automated requests. S7 is the author-hosted copy. |
| B1 | *Designing Data-Intensive Applications*, chapter "The Trouble with Distributed Systems" | Martin Kleppmann (first edition 2017) | 2017 | https://dataintensive.net/ | 2 | model memory | Nothing opened. A paid book. Supports no claim here; listed as a reading pick only. |

Seventeen sources opened and read at some level (S1 to S17); five could not be accessed or were not
opened.

---

## 2. Findings

Grouped to match the building-block anatomy.

### 2.1 In plain words: what changes when a call crosses a network

1. A list of eight false assumptions is attributed to Peter Deutsch; the first is "The network is
   reliable" and the second "Latency is zero". The page says all eight "prove to be false in the
   long run" (S1). `[verified: read in source]`
   Quote for checking: "All prove to be false in the long run and all cause big trouble and painful
   learning experiences." (S1)
2. History, as Rotem-Gal-Oz gives it: Deutsch drafted seven in 1994 while a Sun fellow, and Gosling
   added the eighth in 1997 (S2). `[verified: read in source]` S2 is a secondary account of that
   history; the library survey already records that accounts of the list's authorship disagree.
3. S2's advice under the first fallacy names the same four message faults this page teaches: plan
   to retry, acknowledge, "identify/ignore duplicates (or use idempotent messages)" and reorder or
   not depend on order (S2). `[verified: read in source]`
4. Lamport's 1987 e-mail defines a distributed system by its failure behaviour, not its layout.
   Quote for checking: "A distributed system is one in which the failure of a computer you didn't
   even know existed can render your own computer unusable." (S3) `[verified: read in source]`
   The e-mail was an internal complaint about servers at his lab, written half in jest, and his
   publications page notes it has been "quoted (and misquoted) rather widely" (S3).
5. Gabrielson's framing of why a remote call differs from a local one: on one machine the parts
   "share fate" (if the CPU dies, everything dies, and there is nothing to handle), while a
   network lets a message pass from one fault domain to another, so client, network and server
   "can fail independently" (S14). `[verified: read in source]`
6. One round trip is eight steps: post request, deliver request, validate request, update server
   state, post reply, deliver reply, validate reply, update client state. Any one can fail on its
   own (S14). `[verified: read in source]` This is the cleanest first-principles account found of
   "lost request or lost reply": steps 1 to 2 against steps 5 to 6.
7. Partial failure as the defining property: S14 names "independent failures and nondeterminism" as
   the two problems that make distributed computing unlike other computing. `[verified: read in
   source]` Waldo and others' paper, which is the usual citation for "partial failure" as the
   dividing line between local and remote calls, could not be accessed (X1), so that attribution is
   `[unverified: memory]` and must not appear on the page as a cited claim.

### 2.2 How it works: the four message faults and the unknowable outcome

8. The four faults, stated as the standard model: Kleppmann's notes define a "fair-loss" link as
   one where messages "may be lost, duplicated, or reordered", and separately allow delay without
   bound in the asynchronous timing model (S17). `[verified: read in source]` FLP's introduction
   lists "process crashes, network partitioning, and lost, distorted, or duplicated messages" as
   the faults real systems face (S5). `[verified: read in source]`
9. TCP removes loss, duplication and reordering inside one connection by retransmitting and
   filtering duplicates, but it gives up after a timeout, which S17 puts at "typically on the order
   of one minute"; beyond that the application needs its own retry and deduplication (S17).
   `[verified: read in source]` The one-minute figure is a lecturer's rule of thumb, not a
   measurement or a protocol constant.
10. The caller's position when nothing comes back: after a timeout "the result of the request is
    UNKNOWN. It may or may not have happened" (S14). `[verified: read in source]` S14 separates
    this from the one case the client can be sure of: if the connection is refused or the network
    is unavailable when posting, the client knows the server did not get the request.
11. Note for the writer and the fact checker: S14's sample code comments the UNKNOWN case as "the
    only thing you know is that the server received the message". That contradicts its own prose
    ("It may or may not have happened", and the server-side list, which says receiving the request
    "may not happen at all"). Follow the prose. `[verified: read in source]`
12. **The two-generals problem, as Gray states it (S4).** Two generals win only if they attack
    together; they can talk only by runners who may get lost. The task is a protocol that lets them
    march together even though some messengers are lost. Gray's result: no protocol of fixed length
    exists. His proof: take the shortest such protocol and lose its last messenger; either that
    message was useless (so the protocol was not shortest) or a general who needed it does not
    march. `[verified: read in source]`
    Quotes for checking: "There is a simple proof that: no fixed length protocol exists" and
    "there is no solution to the two generals problem." (S4)
13. What the result is and is not. It is about two parties reaching certainty that both will act,
    over a channel that may drop messages. It is not, by itself, a statement about timeouts or
    about crashed machines. Gray himself adds "which as you now see is not a paradox" and uses it
    to motivate two-phase commit, which he says escapes by dropping the fixed-length bound: the
    protocol "may require arbitrarily many messages" (S4). `[verified: read in source]`
14. Kleppmann's notes credit the problem to Gray 1978 and draw the link this page needs: the sender
    does not know whether a message got through "except by receiving an explicit reply", and a
    general who hears nothing cannot tell whether the other sent nothing or every messenger was
    lost (S17). `[verified: read in source]`
    Quote for checking: "no matter how many messages are exchanged, neither general can ever be
    certain that the other army will also turn up" (S17).
15. Kleppmann's caveat, worth keeping: a shop charging a card does not exactly match two generals,
    because a payment can be refunded; being able to undo makes the practical problem solvable, and
    the shop can ask the payment service afterwards what happened (S17). `[verified: read in
    source]` This is the bridge to the idempotency page; do not expand it here.
16. **Why a timeout is a guess.** A failure detector is usually "send message, await response,
    label node as crashed if no reply within some timeout", and it "cannot tell the difference
    between crashed node, temporarily unresponsive node, lost message, and delayed message" (S17).
    `[verified: read in source]`
17. A perfect timeout-based detector exists only where message delay and node speed have known
    bounds and links are reliable (the synchronous model); in the partially synchronous model the
    achievable thing is an "eventually perfect" detector, which may for a while call a live node
    dead or a dead node alive (S17, citing Chandra and Toueg). `[verified: read in source]` for
    S17's statement; Chandra and Toueg's own text was read only as an abstract (S6).
18. Chandra and Toueg's abstract: they introduce "unreliable failure detectors", describe them by
    two properties, completeness and accuracy, and show that consensus can be solved "even with
    unreliable failure detectors that make an infinite number of mistakes" (S6).
    `[verified: read in source]` (abstract only).
19. Fischer, Lynch and Paterson state the same indistinguishability as part of their model: they
    do not assume any way to detect a death, "so it is impossible for one process to tell whether
    another has died (stopped entirely) or is just running very slowly" (S5). `[verified: read in
    source]` Careful wording needed: this sentence describes an assumption of their asynchronous
    model, not the theorem. The theorem is that no consensus protocol in that model is guaranteed
    to terminate if even one process may die, and it holds even with a message system that delivers
    every message exactly once (S5).
20. Real systems are not fully asynchronous. S17 describes them as well behaved most of the time
    with occasional unbounded delays, and lists causes on both sides: message loss needing retry,
    congestion and queueing, route changes; and on the node side scheduling, stop-the-world garbage
    collection, page faults and swapping (S17). `[verified: read in source]` So "slow" can come
    from the machine as easily as from the wire.

### 2.3 Network partitions: what they are and how often they really happen

21. Definition used by S17: a partition is "some links dropping/delaying all messages for extended
    period of time". `[verified: read in source]`
22. Three shapes (S13): a complete partition splits nodes into two groups that cannot talk; a
    partial partition leaves two groups cut off from each other while a third can reach both; a
    simplex partition lets traffic flow one way only. `[verified: read in source]` (the simplex
    definition was confirmed by searching the text, not by reading its section). S13's Table 6 text gave three
    percentages (69.1, 28.7, 2.2) whose row labels were lost in extraction. The introduction states
    29% of failures were caused by partial partitions, which matches the middle value.
    Assigning the other two to "complete" and "simplex" is `[derived]` and must be re-checked.
23. The honest state of the evidence, in the survey's own words: "much of what we believe about the
    failure modes of real-world distributed systems is founded on guesswork and rumor" (S7).
    `[verified: read in source]` S7 calls itself informal and its accounts "unabashedly anecdotal".
24. S7's conclusion cuts both ways: partitions happen in many real environments and split-brain
    "happens to all kinds of systems", and also "some networks really are reliable", with
    engineers at large financial firms reporting their networks rarely if ever partition (S7).
    `[verified: read in source]`
25. Inside a data centre the best measured study read (S8) finds the network reliable overall and
    still failing every day at scale: see the numbers in section 3. Its own caveat is that logged
    failures "do not necessarily result in a service outage" because of redundancy (S8).
    `[verified: read in source]`
26. Causes are mostly people and change, not broken parts. At Facebook over seven years,
    maintenance was the largest documented root cause of network incidents (17%), with
    human-induced causes about twice hardware ones, and 29% undetermined (S9). Google's abstract
    says "a large number of failures happen when a network management operation is in progress"
    (S10). `[verified: read in source]` (S10 abstract only).
27. Between data centres, Facebook reports it has "not seen catastrophic network partitions that
    disconnect data centers from each other", crediting planning; what it sees instead is edges
    that fail every few months and recover in hours (S9). `[verified: read in source]`
28. Not every partition is a network fault. S7 collects cases where the "partition" was a busy or
    paused process: long garbage-collection pauses making nodes declare a primary dead, and a
    database too loaded to answer health checks being failed over (S7). `[verified: read in
    source]` This is the link from "partition" to "slow".
29. One-directional failure, from S7: a network card that dropped inbound packets but still sent
    outbound ones. The primary could not serve requests but its heartbeats still reached the
    standby, which therefore never took over; the service was down for five hours (S7, citing a
    mailing-list report). `[verified: read in source]` in S7; the underlying report was not opened.

### 2.4 Slow is the hard case: grey failure

30. Definition (S11): a system is in grey failure when at least one of its users observes it as
    unhealthy while the system's own observer sees it as healthy. The authors call the underlying
    trait "differential observability". `[verified: read in source]`
31. Examples the paper gives of grey failure: "severe performance degradation, random packet loss,
    flaky I/O, memory thrashing, capacity pressure, and non-fatal exceptions" (S11).
    `[verified: read in source]`
32. Their claim about its weight: "gray failure is behind most cloud incidents" at Azure, stated
    from first-hand experience with no count given (S11). `[verified: read in source]` It is an
    experience claim, not a statistic.
33. Why the usual defences miss it: they assume a part "is either correct or stopped", the
    fail-stop model (S11). A stuck request handler with a working heartbeat thread looks healthy to
    whatever reads heartbeats and dead to a client (S11). `[verified: read in source]`
34. Redundancy can make it worse. A crashed core switch is routed around; a switch that silently
    drops some packets is not, because its neighbours still see it as up. With high fan-out, nearly
    every request crosses every core switch, so one grey switch delays nearly every request, and
    adding switches adds chances that one is grey (S11). `[verified: read in source]`
35. The usual life cycle: a latent fault the system hides, then a degraded state users can see and
    the observer cannot, then a full failure the observer finally sees; a memory leak is the
    paper's standard example (S11). `[verified: read in source]`
36. Fail-slow hardware (S12): hardware "still running and functional but in a degraded mode". From
    101 reports across 12 institutions, every major hardware type showed it, including a network
    card whose throughput collapsed "to Kbps level". `[verified: read in source]`
37. Masking is not free: when errors that are retried or corrected stop being rare, the cost of
    masking becomes the normal performance; reports of 1 to 50% packet loss triggered retries that
    cut throughput by orders of magnitude (S12). `[verified: read in source]`
38. Fail-slow faults took long to find: see section 3 (S12).

### 2.5 What it costs, and what follows for design (mechanism only)

39. Every remote call has five outcomes the code must handle where a local call has two: S14 names
    them POST_FAILED, RETRYABLE, FATAL, UNKNOWN and SUCCESS. `[verified: read in source]`
40. The test burden multiplies: S14's worked example goes from 10 scenarios on one machine to 200
    once each of four remote calls can end five ways (S14). `[verified: read in source]` This is an
    illustration in the article, not a measurement.
41. A retry may repeat work, because UNKNOWN includes "the server did it and the reply was lost".
    S14 uses a bank withdrawal as the case where this hurts. Gray's notes, in the paragraphs just
    before the generals section, require undo and redo to be "repeatable (idempotent)" because
    they may be invoked more than once, and note that message sequence numbers let a receiver
    discard what it has already seen (S4). `[verified: read in source]` How to build this belongs
    to the idempotency page.
42. A failure detector can be wrong in both directions (finding 17), and acting on a wrong verdict
    has a cost: Cloudflare's and GitHub's incidents in the talks file both show automatic failover
    that was triggered correctly by its own rules and made things worse.
43. Locks and leases inherit the problem. Jepsen's etcd analysis: a lock service must be able to
    take a lock back from a holder that seems dead, so a paused or partitioned holder can still
    believe it holds the lock. With two-second leases and process pauses every five seconds, the
    test lost about 18% of acknowledged updates made under the lock (S16). `[verified: read in
    source]` Partly a bug in that version, partly inherent; the page should say only the inherent
    part and leave the mechanism to a later page.
44. Health checks are failure detectors and share the limit. Amazon's article says of the "fail
    open" safeguard that they have no general proof it triggers as expected "for all types of
    overload, partial failures, or gray failures" (S15). `[verified: read in source]`

### 2.6 How it fails (summary; incidents are in the talks file)

45. From S13's study of 136 partition failures in 25 systems: 80% had catastrophic effects (data
    loss the most common at 27%), 90% were silent, 21% left damage after the partition healed, 88%
    could be triggered by isolating a single node, and leader election was the mechanism most often
    involved (about 40%). `[verified: read in source]` Conditions: failures chosen from issue
    trackers and Jepsen reports, high-priority tickets only; the authors warn the sample is not
    random.
46. Split-brain after a short partition: both halves of a pair decide the other is dead. S7 retells
    GitHub's December 2012 case; the first-party report is I2 in the talks file.
47. Recovery traffic after a partition can itself overload the system: S7 retells a 2013 Twilio
    case in which secondaries all resynchronised at once and overloaded the primary. `[verified:
    read in source]` in S7 only; the first-party post was not opened, so this stays a lead.

---

## 3. Numbers

Only numbers read in a source. Each needs its date and conditions on the page.

| # | Number | Source | Date | Conditions and caveats |
|---|--------|--------|------|------------------------|
| N1 | Mean 5.2 device failures and 40.8 link failures per day; medians 3.0 and 18.5; 95th percentile 14.7 and 136.0 | S8, Table 4 | data October 2009 to September 2010; published 2011 | Across "tens" of Microsoft data centres and "thousands" of devices; the paper gives no exact totals in the parts read. A logged failure is not an outage. |
| N2 | More than four nines of availability for about 80% of links and about 60% of devices | S8, key observations | as N1 | Same study. Shows the network is reliable per part and still fails daily in aggregate. |
| N3 | Load balancers: about 1 in 5 had a failure in the year; top-of-rack switches about 5%, aggregation switches about 10% | S8 | as N1 | "Failure" includes planned power cycling, the paper says. |
| N4 | "The majority of link failures are resolved within five minutes", except links between data centres | S8, section on time to repair | as N1 | Read as a sentence; the distribution is in a figure not seen. |
| N5 | Redundancy raised median traffic during a failure from 65% (per link) to 93% (per redundancy group) of normal, "an improvement of 43%"; the abstract rounds to "only 40% effective" | S8 | as N1 | Estimated from traffic before and during failures. |
| N6 | Estimated median 59,000 packets lost per link failure, but only 25 MB: small packets | S8 | as N1 | An estimate from traffic rates multiplied by duration. |
| N7 | Root causes of network incidents: maintenance 17%, hardware 13%, configuration 13%, bug 12%, accidents 10%, capacity 5%, undetermined 29% | S9, Table 2 | incidents 2011 to 2018; published 2018 | Facebook's own incident reports; an incident can count under several causes. Row order was read from flattened table text: re-check the pairing of labels and values. |
| N8 | Automated repair: in one month only 1 in 397 rack-switch issues, 1 in 214 fabric-switch issues and 1 in 4 core-device issues needed a human | S9 | 1 April to 1 May 2018 | Facebook. Shows most device faults never become incidents. |
| N9 | Backbone: half of edges fail less than once every 1,710 hours (2.3 months); half recover within 10 hours; least reliable edge fails about every 253 hours | S9 | October 2016 to April 2018 | An "edge" fails only when all of its links (at least three) are down. |
| N10 | Network incidents were 15% of 597 public outages, the second largest category | S9, quoting Gunawi and others 2016 | outages 2009 to 2015 | Second-hand: the cited study was not opened. Use only as "as cited in". |
| N11 | Chubby: 61 outages over 700 days; of the nine longer than 30 seconds, four were network maintenance and two suspected connectivity problems | S7, quoting the Chubby paper | paper 2006 | Second-hand. The Chubby paper was not opened in this pass. |
| N12 | CENIC wide-area network: more than 500 isolating partitions in five years across more than 200 routers; median duration 2.7 minutes for software-related and 32 minutes for hardware-related failures | S7, quoting Turner and others | study 2010 | Second-hand. |
| N13 | A typical first year of a new Google cluster: about eight network maintenance events, three router failures, five racks "going wonky" | S7, quoting Jeff Dean's 2009 keynote | 2009 | Second-hand here; the keynote is logged in the one-request talks notes as T3. A speaker's illustration, not a measurement. |
| N14 | 136 partition failures in 25 systems: 80% catastrophic, 90% silent, 21% lasting damage, 88% need only one isolated node, 29% from partial partitions, about 40% involve leader election | S13 | failures collected up to 2018 | Sample is high-priority tickets and Jepsen reports, not random. |
| N15 | Fail-slow time to detect: 1% in minutes, 13% hours, 13% days, 11% weeks, 17% months, 45% unknown | S12, section 3.5 | 101 reports, 2000 to 2017 | Self-reported by engineers at 12 institutions. |
| N16 | Packet loss or corruption of 1 to 50% in fail-slow network reports | S12 | as N15 | A range across anecdotes. |
| N17 | About 18% of acknowledged updates lost under an etcd lock, with two-second leases, five processes and a pause every five seconds | S16 | January 2020, etcd 3.4.3 | A fault-injection test, not production. Includes the effect of a bug fixed later. |
| N18 | TCP gives up retrying "typically on the order of one minute" | S17 | 2021 | Rule of thumb in lecture notes; depends on configuration. |
| N19 | Switch mean time between failures "in the 50,000 operating hours and more" | S2 | about 2006 | An unsourced illustration in a white paper. Do not use as a number. |

### Derived arithmetic

- **Grey switch and fan-out** `[derived]`, from S11 section 2.1. The paper says that with n core
  switches and a fan-out of m back-end calls per request, the chance that a request crosses one
  particular core switch approaches 100% as m grows. The formula was garbled in my text extraction;
  it reads most naturally as 1 − ((n − 1)/n)^m. **The fact checker must confirm the formula in the
  PDF before the page uses it.** If it holds: n = 4, m = 20 gives 1 − 0.75^20 ≈ 0.997, so about
  997 requests in 1,000 touch the one bad switch.
- **Daily failures from reliable parts** `[derived]`, from N1 and N2: a fleet in which most links
  individually exceed 99.99% availability still logged a mean of about 41 link failures a day. No
  further arithmetic is possible because S8's device and link totals were not read.
- **Edge failures per year** `[derived]`, from N9: 8,760 hours in a year divided by 1,710 is about
  5, so the median edge failed up to about five times a year.

---

## 4. Disagreements and open questions

1. **How often partitions happen has no single honest number.** S8 and S9 count device, link and
   incident failures, not partitions. S7 is a collection of anecdotes and says so. S13's
   introduction says partitions occur "as frequently as once a week", its section 2.1 cites "40
   network partitions in two years at Google", and its conference slides say "once every two weeks
   at Google" (T2). All three point at S10, which I read only as an abstract. The Google figure is
   therefore unverified and the three statements do not agree with each other. The page should say
   what is measured (daily link failures at scale, partitions reported from weekly to almost never
   depending on the network) and not quote a rate for Google.
2. **S7's retelling of S8 differs slightly from S8.** S7 says "a median time to repair of
   approximately five minutes"; the passage I found in S8 says the majority of link failures are
   resolved within five minutes. S7 says redundancy "improves median traffic by only 43 percent";
   S8's abstract says "only 40% effective", its body 43%. Cite S8 directly.
3. **What FLP assumes about the network.** S7 glosses FLP's asynchronous network as "one facing
   indefinite communication partitions". FLP's own introduction says the message system is
   reliable and delivers every message exactly once; only delay is unbounded (S5). The page should
   follow S5 if it mentions FLP at all.
4. **"Byzantine" or "partial partition"?** Cloudflare's report (I3) calls its November 2020 fault
   Byzantine. By S13's definitions the same situation (node 1 cannot reach node 3, both reach
   node 2) is a partial partition, and no node sent false information. The page should describe
   what happened and, if it uses a term, note that the report's own word is Byzantine.
5. **Two generals against the everyday timeout.** Gray's result is about guaranteed joint action
   with a bounded number of messages (S4). The step from there to "a caller cannot tell a lost
   request from a lost reply" is made by S17, not by Gray. Attribute each part to its source.
6. **Is the network the main cause of outages?** S9 cites 15% of public outages (N10); S11 says
   grey failure is behind most cloud incidents but gives no count; S8 says the network is highly
   reliable. These measure different things and should not be set side by side as if comparable.
7. **Waldo and others (X1) not read.** The standard source for "partial failure is what makes
   remote calls different from local ones" could not be accessed. S14 and S3 carry the idea
   instead. The owner could raise this by reading the paper from his own access.
8. **Deutsch's own words.** No page by Deutsch was found. S1 is Gosling's copy; the dates 1994 and
   1997 rest on S2 alone.
9. **Not verified in this pass:** the model and proof sections of S5; anything in S6 beyond the
   abstract; S10 beyond the abstract; the unread sections of S2, S4, S8, S9, S12, S13, S14, S15,
   S16 and S17; every figure in every paper.

---

## 5. Further reading picks

1. **Jacob Gabrielson, "Challenges with distributed systems"** (S14). A web article, roughly 4,000
   words. The best plain account found of why one remote call has eight failure points and an
   UNKNOWN outcome. Beginner friendly.
2. **Bailis and Kingsbury, "The Network is Reliable"** (S7, the copy on Bailis's site). 13 pages.
   Dozens of short real partition stories, honest about being anecdotal.
3. **Huang and others, "Gray Failure"** (S11). 6 pages. The definition of the slow-not-dead case
   and why heartbeats miss it.
4. **Martin Kleppmann, Cambridge lecture notes, chapter 2** (S17). Chapter length not counted.
   Two generals, link and timing models, failure detectors, with exercises. The matching lecture
   videos exist (T1) and were not watched.
5. **Jim Gray, "Notes on Data Base Operating Systems", the generals paradox** (S4). Half a page
   inside an 89-page chapter. Worth reading in the original for how short the proof is.
6. **Alquraan and others, "An Analysis of Network-Partitioning Failures in Cloud Systems"** (S13).
   The PDF is 19 pages. For a senior reader: what partitions actually break
   in real databases and queues.

---

## Could not source

- Waldo, Wyant, Wollrath and Kendall, "A Note on Distributed Computing": the author's pages and the
  publisher record refused the request; only third-party copies exist otherwise. Not used.
- Any page written by Peter Deutsch himself stating the fallacies. Gosling's copy and
  Rotem-Gal-Oz's paper stand in, labelled as such.
- Kyle Kingsbury's blog posts on aphyr.com, including the blog version of "The network is
  reliable": the site refuses this kind of client. Not used.
- The ACM Queue page for Bailis and Kingsbury: not requested; the author-hosted copy was read.
- The full text of Chandra and Toueg (abstract only) and of "Evolve or Die" (abstract only). The
  frequency of partitions at Google is therefore unsourced.
- A measured rate of network partitions, as distinct from link or device failures, for any current
  cloud provider. None was found in a primary source.
- A measured share of incidents caused by slow rather than dead components. S11 asserts "most"
  without a count.
- *Designing Data-Intensive Applications*: paid, not opened, supports no claim.
