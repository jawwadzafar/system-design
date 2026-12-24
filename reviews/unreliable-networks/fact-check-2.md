# Fact check 2: unreliable-networks

**Verdict: FAIL**

Page: `content/blocks/unreliable-networks.md` as revised after round 1, with
`content/assets/unreliable-networks/half-working.svg`. Checked 2026-12-24 by a
different checker from round 1.

Scope: only what `reviews/unreliable-networks/changes-after-round-1.diff`
changed, plus the ledger and the "Our own reasoning" list. Unchanged text was
not re-checked.

Counts by verdict, 55 claims: supported 39; supported with a wording fix 4;
not supported 3; could not verify 0; own inference (labelled, reasoning
holds) 9.

All eight round 1 findings (F1 to F8) are resolved, and the ledger no longer
lists any source or use that was cut. The page fails on three items, all in
the rewritten two-generals passage and its entry in "Our own reasoning". Two
are statements about the sources (one wrong count, one idea claimed as ours
that Kleppmann states). One is the page's own reading of the puzzle, which
does not hold as worded. Two pasted replacements, B1 and B2 below, clear all
three. Neither is longer than what it replaces.

## How this was checked

Every source touched by the diff was downloaded again, one plain request each
under a generic client name, into a temporary directory outside the
repository. PDFs were read through `pdftotext`; web pages with tags stripped.
No summarising tool was used. The robots file of each host was read first.
None of the hosts in the ledger refuses AI clients, and no request was
refused. Two hosts (Gray's and Lamport's archive pages) serve no robots file.
Figures, charts and images inside the sources were not seen. No video or
audio was used.

Read in full as text this round: Gray's subsection "The generals paradox" and
the opening of the next subsection; Kleppmann's sections 1.1 and 2.1, slides
33, 35, 36, 40 and 41 with their text, and the opening of 5.1; the abstract
and introduction of Fischer, Lynch and Paterson; the Cloudflare report
through its postscript; the passages named below in the other sources.

## Blocking fixes

**B1. The remote-call reading of the puzzle does not hold as worded (claims
17 and 19).** The page says: in a remote call "both march" is both knowing
the work was done, and so no number of acknowledgements makes both sides
certain. Read together these say caller and server can never both know the
work was done. That is false, and it contradicts the page's own first
outcome, "it worked": after one request and one delivered reply, the server
knows it did the work and the caller knows it too. The puzzle does not map
that way. A general's decision to march depends on a message; a server's
knowledge of its own work does not. What Kleppmann's notes support is
narrower (section 2.1): the sender "does not know whether their message got
through, except by receiving an explicit reply", so whoever sent the last
message cannot know it arrived, and the generals "cannot reach certainty by
exchanging any finite number of messages". Replace the paragraph (49 words)
with this one (49 words):

> In a remote call the caller and the server are the two generals. As the
> notes put it, a sender learns that a message arrived only by getting a
> reply. So whoever sent the last message cannot know it arrived, and no
> number of acknowledgements makes both sides certain.

The bullet in "Our own reasoning" ("reading the caller and the server as the
two generals") still covers it.

**B2. Two errors in the two-generals bullet of "Our own reasoning" (claims 9
and 48).**

- "Gray's proof is three sentences." It is five. After "There is a simple
  proof that: no fixed length protocol exists:" Gray writes: "Let P be the
  shortest such protocol. Suppose the last messenger in P gets lost. Then
  either this messenger is useless or one of the generals doesn't get a
  needed message. By the minimality of P, the last message is not useless so
  one of the general doesn't march if the last message is lost. This
  contradiction proves that no such protocol P exists."
- "That an acknowledgement needs its own" is listed as ours. Kleppmann's
  section 2.1, which the ledger records as read in full, states it: the
  general who awaits an acknowledgement "shifts the problem to the other
  general, who must now decide whether to commit to attack (and risk being
  alone) or wait for an acknowledgement of the acknowledgement", and "A
  repeated sequence of back-and-forth acknowledgements can build up gradually
  increasing confidence". This is the same fault round 1 raised as F4: a
  source's point claimed as the page's own.

Replace the bullet (57 words) with this one (57 words):

> - In the two-generals passage: the proof set out as numbered steps,
>   including that the sender cannot know his runner was lost and so marches
>   alone; and reading the caller and the server as the two generals. Gray's
>   proof is five sentences. Kleppmann's example is a shop and a payment
>   service; the acknowledgement of an acknowledgement is his.

The page text "An acknowledgement is a message and can be lost too. Then it
needs its own, and so on." can stay as it is once the bullet credits it.

## Wording fixes (do not block)

**W1. "We opened none of the studies behind those counts" (claim 30).** The
page behind the Google count was opened: the ledger lists Govindan as
`abstract only`, and "Going deeper" says it was read as an abstract. Replace
"We opened none" with "We read none". Same length.

**W2. GitHub 2012: the revision dropped which traffic was blocked (claim
35).** The report says "all traffic between access switches" was blocked.
The round 1 text had "traffic between switches"; the revision has only
"traffic". Replace "During a switch upgrade, traffic was blocked for roughly"
with "A switch upgrade blocked traffic between switches for roughly". Same
length.

**W3. Cloudflare ledger row: "the page uses neither word" (claim 51).** The
word Byzantine is on the page twice, inside the report's title (the reading
pick and the ledger row). Replace "the page uses neither word" with "the page
applies neither word". Same length.

**W4. "So no number of acknowledgements makes both sides certain" (claim
19).** Supported by Kleppmann for the generals. It becomes accurate for a
remote call only with B1 applied, which gives "certain" something to refer
to. No separate change.

## (a) Round 1 findings

| Finding | Resolved | Note |
|---|---|---|
| F1 partition rates | yes | See claims 28 to 31 and W1. "Each is second-hand and for one network" is accurate for every count in the two sources: the CENIC count in Bailis and Kingsbury ("more than 500 'isolating network partitions'", five years, one California network, cited from a study); the same network in Alquraan section 2.1 ("almost once every 4 days"); and "40 network partitions in two years at Google", cited from Govindan, whose abstract speaks of "Google's network, encompassing many data centers and two WANs". One thing a reader is not told: Alquraan's introduction also states a general rate, "as frequently as once a week", for production networks, from four studies together. That is a rate, not a count, so the page's sentence is not false, and the page gives no rate. No change required |
| F2 Facebook row | yes | Meza section 3.2: "Edge nodes are the geographical location where Facebook deploys hardware"; section 6: "50% of edges fail less than once every 1710 h", "at least three links. When all of an edge's links fail, the edge fails", "50% of edges recover within 10 h". Table row, paragraph and ledger row all match |
| F3 Google figure | yes | Alquraan section 2.1 and Finding 9 give the count and cite reference 21, which is Govindan. The page's sentence and both ledger rows are accurate |
| F4 partial failure | yes | Kleppmann section 1.1: "if one node has crashed (a partial failure), the remaining nodes may still be able to continue providing the service". The "ours" bullet is gone. Ledger row updated |
| F5 five outcomes | yes | Ledger says "five outcomes of a remote call"; the count of two for a local call is in "Our own reasoning" |
| F6 FLP | yes | Introduction: "we make no assumptions about the relative speeds of processes or about the delay time in delivering a message"; "do not have access to synchronized clocks"; "we do not postulate the ability to detect the death of a process, so it is impossible for one process to tell whether another has died (stopped entirely) or is just running very slowly"; the message system "delivers all messages correctly and exactly once". Model section: a process "acts deterministically". The cut last sentence ("without further assumptions") leaves nothing misleading: "in that model" carries the limit |
| F7 GitHub 2018 | yes | "Orchestrator, which had been active in our primary data center ... The US West Coast data center and US East Coast public cloud Orchestrator nodes were able to establish a quorum and start failing over clusters" |
| F8 Byzantine | yes | The sentence is gone from the text. The ledger states what the report and its postscript say and that the page does not apply either word, so it lists no use the page no longer makes. See W3 for one word |

The 13 wording fixes of round 1 (claims 4, 9, 13, 24, 26, 34, 35, 52, 56, 59,
60, 62, 73 there) are all applied, including the SVG label and description.

## (b) Reported departures

- **Last sentence of F6's replacement cut.** Fine. See F6 above.
- **F8's sentence dropped, kept in the ledger.** Honest. See F8 above and W3.
- **Fallacies of distributed computing cut.** The ledger row is gone. The
  closing note says the list "was read only in James Gosling's copy and is
  not used". Nothing on the page uses it. Honest.
- **Chandra and Toueg cut.** The ledger row is gone and nothing on the page
  names the report. Honest. (Kleppmann's notes cite it for the detector that
  is right in the end; the page credits the notes, which is correct.)
- **"Escapes by dropping the fixed bound" cut.** Gray's ledger row now reads
  "The two-generals problem and its proof", which is what the page uses.
  Honest.
- **Other cuts.** "12 institutions", "because of spare paths", the three
  causes of delay that were dropped, "every machine is still running", "some
  commands were not delivered", and the split-brain credit moved from Bailis
  and Kingsbury to GitHub 2012: each ledger row was checked against the page
  and none lists a use that is gone.
- **Sources that support nothing.** Govindan and Waldo both say "Nothing on
  the page", and that is true of both.

## (c) The two-generals argument, step by step

| Page | Gray or Kleppmann | Result |
|---|---|---|
| Two generals win only together; talk only by runners who may get lost | Gray: "If they simultaneously march on the objective they are assured of success. If only one marches, he will be annihilated"; "communicate only via runners"; "stand some chance of getting lost" | supported |
| They want a protocol after which both are sure to march | Gray: "find some protocol that allows the generals to march together even though some messengers get lost" | supported |
| No protocol with a fixed number of messages solves it | Gray: "no fixed length protocol exists" | supported |
| Step 1, take the shortest | "Let P be the shortest such protocol" | supported |
| Step 2, lose its last runner | "Suppose the last messenger in P gets lost" | supported |
| Step 3, if both still march the message was not needed; a shorter protocol contradicts step 1 | "either this messenger is useless or ..."; "By the minimality of P, the last message is not useless" | supported; the spelling out is labelled as ours |
| Step 4, a general who needed it stays put | "one of the general doesn't march if the last message is lost" | supported |
| Step 4, its sender cannot know it was lost, so he marches alone | Not in Gray. Labelled as ours. It holds: after the last message nothing more is sent, so its sender sees the same thing whether it arrived or not, and marches as he would in the run where it arrived | own inference, holds |
| No shortest working protocol, so no protocol of fixed length works | Gray: "This contradiction proves that no such protocol P exists" | supported |
| Kleppmann's conclusion: however many messages, neither general can ever be certain the other will turn up | Notes, 2.1: "no matter how many messages are exchanged, neither general can ever be certain that the other army will also turn up at the same time" | supported |
| Caller and server are the two generals; "both march" is both knowing the work was done | Not in either source. Labelled as ours. Does not hold as worded | not supported: B1 |
| A sender learns of arrival only by a reply | Notes, 2.1: "except by receiving an explicit reply from the other party" | supported |
| No number of acknowledgements makes both sides certain | Notes, 2.1: "cannot reach certainty by exchanging any finite number of messages" | supported with a wording fix: W4 |

Gray's result is for protocols of fixed length, and he goes on to say a
solution exists if that restriction is relaxed, one that "may require
arbitrarily many messages". The page says "fixed length" in the proof and
takes the wider statement ("however many", "no number") from Kleppmann, who
makes it. That attribution is right.

## (d) Claims

Where: BR before you read, PW in plain words, HW how it works, WC what it
costs, RN rough numbers, HF how it fails, GD going deeper, SL sources ledger,
OR our own reasoning.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A request's time is counted in round trips, a message out and its reply back | BR | supported | `one-request`: "Time is counted in **round trips**: a message out and its reply back" | |
| 2 | Kleppmann's Cambridge notes call that a partial failure | PW | supported | Section 1.1, quoted under F4 | |
| 3 | Lamport "turned it into a wry definition" | PW | supported | E-mail of 28 May 87: "It would appear that the following definition has been adopted at SRC" | |
| 4 | Delay is a separate assumption; under the harshest a message may take any length of time | HW | supported | Text under slide 33: the link definitions "do not say anything about network delay"; slide 35: "Messages can be delayed arbitrarily" | |
| 5 | TCP hides loss and duplication inside one connection | HW | supported | "performs this kind of retry and deduplication at the network packet level" | |
| 6 | Eight steps: client hands the request to the network, network delivers, server checks, then changes its state; the same four for the reply | HW | supported | Gabrielson's list, POST REQUEST to UPDATE CLIENT STATE | |
| 7 | Request not delivered, work not done; reply not delivered, work done; same silence | HW | own inference | Labelled in OR ("the same reading under the eight steps"). Holds against the order of the eight steps | |
| 8 | His list of five: post failed, retryable, fatal, unknown, success | HW | supported | "(POST_FAILED, RETRYABLE, FATAL, UNKNOWN, or SUCCESS)" | |
| 9 | "An acknowledgement ... needs its own, and so on", listed in OR as ours | HW, OR | not supported | Kleppmann 2.1 states it. See B2 | B2 |
| 10 | Gray's puzzle and what the generals want | HW | supported | See (c) | |
| 11 | Gray showed no protocol with a fixed number of messages solves it | HW | supported | See (c) | |
| 12 | Steps 1 and 2 | HW | supported | See (c) | |
| 13 | Step 3 | HW | supported | See (c) | |
| 14 | Step 4: the sender cannot know, so he marches alone | HW | own inference | Labelled in OR. Holds. See (c) | |
| 15 | No shortest working protocol, so none of fixed length | HW | supported | See (c) | |
| 16 | Kleppmann's conclusion | HW | supported | See (c) | |
| 17 | "Both march" is both knowing the work was done | HW | not supported | See B1 | B1 |
| 18 | A sender learns of arrival only by a reply | HW | supported | See (c) | |
| 19 | No number of acknowledgements makes both sides certain | HW | supported with a wording fix | See (c) and W4 | B1 |
| 20 | A timeout detector is exact only with known bounds, reliable links, and a crashed machine staying down | HW | supported | "only in a synchronous crash-stop system with reliable links"; crash-stop: "after a node crashes, it never recovers" | |
| 21 | "There, silence past the bound can only mean a crash" | HW | own inference | Labelled in OR. Holds under the three conditions | |
| 22 | Causes: resent messages and congestion on the wire; scheduling and pauses while memory is reclaimed on the machine | HW | supported | Slide 36 | |
| 23 | No exact detector exists there; one that is right in the end does | HW | supported | "in a partially synchronous system, a perfect failure detector does not exist ... there is a useful failure detector that exists ... the eventually perfect failure detector" | |
| 24 | "The part that sends heartbeats"; alt text; SVG label "Heartbeat sender" and description | HW, SVG | supported | Huang: "request-handling module is stuck but its heartbeat module is not" | |
| 25 | TCP cannot help: a retry is a new request only the application can recognise | HW | own inference | Labelled in OR as a gloss on Kleppmann. Holds: "a separate retry and deduplication mechanism needs to be implemented in addition to that provided by TCP" | |
| 26 | 10 scenarios, four calls, five endings; 4 × 5 = 20; 10 × 20 = 200; an illustration | WC | supported | "four points in that code that have five different possible outcomes"; "test each of those scenarios 20 times ... balloons from 10 to 200". He does not write 4 × 5; the arithmetic is labelled in OR and is right | |
| 27 | Gunawi: 101 reports of hardware running in a degraded state | WC | supported | Abstract: "101 reports of fail-slow hardware incidents" | |
| 28 | A takeover: another machine assumes its role | WC | own inference | Labelled in OR. Holds | |
| 29 | The page gives no rate; its sources quote counts, each second-hand and for one network | RN | supported | See F1 in section (a) | |
| 30 | "We opened none of the studies behind those counts" | RN | supported with a wording fix | The Govindan page was opened and its abstract read | W1 |
| 31 | More than 500 partitions in five years on a California education network; the quotation is about the evidence in general | RN | supported | Bailis and Kingsbury, "CENIC STUDY" and the introduction. Quotation exact | |
| 32 | Facebook row; sites the paper calls edges; all links, at least three; half recovered within 10 hours | RN | supported | See F2 | |
| 33 | 8,760 ÷ 1,710 ≈ 5; the median site failed about five times a year | RN | own inference | Labelled in OR. 8,760 ÷ 1,710 = 5.12 | |
| 34 | The lesson is in the first two rows; a logged failure need not become an outage | RN | supported | Gill: "logged events do not necessarily result in a service outage" | |
| 35 | GitHub 2012: "traffic was blocked for roughly a minute and a half" | HF | supported with a wording fix | "all traffic between access switches to be blocked for roughly a minute and a half" | W2 |
| 36 | "How it shows: two machines both act as the one in charge of the same data" | HF | own inference | Labelled in OR. Holds: "both nodes expected to be active for the same resource" | |
| 37 | GitHub 2018: several copies; those outside lost contact, formed a majority, moved the role to the other coast | HF | supported | See F7 | |
| 38 | The same fault put three coordinating machines into a partial partition | HF | own inference | Labelled in OR. The three traffic paths in the report match Alquraan's definition | |
| 39 | A leader is the one machine changes go through; it is picked by a vote called an election | HF | own inference | Labelled in OR. Consistent with the report: "In the event that the cluster leader fails, etcd uses the RAFT protocol ... to promote a new leader"; "RAFT leader elections are disruptive, blocking all writes until they're resolved" | |
| 40 | One could not reach the leader but reached the third; the third reached both; the first kept calling elections; the third kept voting for the existing leader | HF | supported | "node 1 repeatedly initiated leader elections, voting for itself, while node 2 repeatedly voted for node 3, which it could still connect to" | |
| 41 | The report says the group became read-only until the switch recovered | HF | supported | "this made the cluster read-only until the faulty switch recovered and node 1 could once again reach node 3" | |
| 42 | AWS: no alarm went off, because missing data was tolerated | HF | supported | "Because of the design of the data collection service (which is tolerant to missing data), this did not cause any immediate issues or set off any alarms" | |
| 43 | Volumes slowed, and some stopped answering | HF | supported | "began seeing degraded performance, and in some cases, became 'stuck' (i.e. unable to process further I/O requests)" | |
| 44 | 90% silent: the client got no error or warning; in 88% cutting off one machine was enough | HF | supported | "silent (i.e., no error or warning was returned to the client)"; Finding 9 | |
| 45 | FLP: assumptions and theorem | GD | supported | See F6 | |
| 46 | Alquraan quotes a count for Google from a paper read only as an abstract | GD, SL | supported | See F3 | |
| 47 | OR: Kleppmann lists four things a timeout cannot tell apart and elsewhere separates a lost request from a lost acknowledgement | OR | supported | Slide 40; section 5.1: "A request to update the database may be lost in the network, or an acknowledgement that an update has been performed might be lost" | |
| 48 | OR: "Gray's proof is three sentences" | OR | not supported | Five. See B2 | B2 |
| 49 | OR: Kleppmann's example is a shop and a payment service | OR | supported | Slide 25 and its text | |
| 50 | OR: the Cloudflare report does not use the term partial partition | OR | supported | The word "partition" does not occur in the report | |
| 51 | SL Cloudflare row: calls the fault Byzantine; postscript says omission fault fits better; "the page uses neither word" | SL | supported with a wording fix | Report and postscript as stated. The title on the page contains the word | W3 |
| 52 | SL Gabrielson row: "the case where the client knows the request never arrived"; "five outcomes of a remote call" | SL | supported | "the client knows, deterministically, that the request could not possibly have been received" | |
| 53 | SL Bailis row: the count, "which it cites from a study we did not open"; split brain no longer credited here | SL | supported | The count carries a reference to the CENIC study; that study is in neither research log | |
| 54 | SL GitHub 2012 row: the term split brain | SL | supported | "a 'split-brain' situation where data is written to both nodes simultaneously" | |
| 55 | Closing note: the fallacies list is not used | SL | supported | No mention remains on the page outside this note | |

## Ledger findings

1. **Our own reasoning, both directions.** Listed as ours but stated by a
   listed source: that an acknowledgement needs its own (B2). Ours and
   listed, but not holding as worded: the reading of "both march" (B1).
   Ours and not listed: nothing found in the changed text. Removed from the
   page and correctly removed from the list: "the result is narrow",
   "silence is the usual sign".
2. **Kleppmann row.** The first bullet of "Our own reasoning" leans on the
   opening of section 5.1 ("elsewhere separates a lost request from a lost
   acknowledgement"). Both fact checkers have read that passage, but the
   access cell does not list it. Add "and the opening of 5.1" after "section
   1.1 on partial failure" inside the same parenthesis. With B2 applied, the
   "Used for" cell may also add "the acknowledgement of an acknowledgement";
   the bullet's credit is enough if the ledger counts toward the length
   ceiling.
3. **Cloudflare row.** `full text read` is confirmed: the post was read here
   as text from its first paragraph through the postscript. Images not seen.
4. **Fischer, Lynch and Paterson row.** Accurate. The abstract, the
   introduction and the one sentence of the model section were read here.
5. **Gray row.** Accurate after the cut. Read here: the subsection and the
   opening of the one that follows.
6. **Alquraan row.** Accurate. Section 3 on sampling was read here.
7. No row lists a source or a use that the revision removed. No claim new in
   the diff rests on `model memory`, `secondary summary` or `abstract only`
   alone. No talk or video is implied to have been watched.
8. Honesty rules for the new text: no copied text beyond the two marked
   quotations, no copied figures, no invented numbers. The sentence credited
   to Kleppmann in the two-generals passage follows his wording closely, is
   attributed to him and is one sentence long.

## Link findings

Every external link in a changed line returned the page it claims to. Three
redirect, as in round 1: Gabrielson's article to the builder site, and both
GitHub posts to the blog's current addresses. The Meza link is a publication
page; the claims are in the PDF it links, which was read. No internal link
changed target.

## Outside this round's scope, noted

- The ledger calls Gabrielson's article "undated". The page it now redirects
  to shows "Published Dec 5, 2019". Unchanged text, so not counted above; the
  writer may want to check it.

## Could not check, and why

- The CENIC study and the body of Govindan and others: not opened. The page
  says so and repeats no figure that depends on reading them beyond the one
  count it attributes to Bailis and Kingsbury.
- Waldo and others: not requested; the ledger records a refusal.
- Posts on Kingsbury's personal site: not requested; round 1 recorded that
  its robots file refuses AI clients.
- That the fallacies list "was read only in James Gosling's copy": the
  reading itself is round 1's finding and was not repeated, since nothing on
  the page depends on it.
- Figures and images in every source. How the SVG renders: only its text was
  read.
