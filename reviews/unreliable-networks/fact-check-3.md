# Fact check 3: unreliable-networks

**Verdict: PASS**

Page: `content/blocks/unreliable-networks.md` as revised after round 2.
Checked 2026-12-24.

Scope: only the lines changed in
`reviews/unreliable-networks/changes-after-round-2.diff` (five hunks: the
remote-call paragraph of the two-generals passage, one sentence in "Rough
numbers", one sentence on GitHub 2012, the Cloudflare ledger row, and the
two-generals bullet of "Our own reasoning"). The whole two-generals passage
was read once for continuity. Nothing else was checked: no other claim, no
other ledger row, no other link.

Counts by verdict, 12 claims: supported 8; supported with a wording fix 0;
not supported 0; could not verify 0; own inference (labelled, reasoning
holds) 4.

No fix is required. One observation that does not need a change is under
"Ledger findings".

## How this was checked

Three sources were downloaded again, one plain request each under a generic
client name, into a temporary directory outside the repository: Gray's notes
(PDF), Kleppmann's lecture notes (PDF), and GitHub's 2012 report (web page).
PDFs were read through `pdftotext`, the web page with tags stripped. No
summarising tool was used. Robots files were read first: the Cambridge host
names no AI client and does not disallow the notes' path; the GitHub blog's
file has no disallow rule; Gray's archive host serves no robots file (the
request is redirected to the home page). No request was refused. Figures in
the sources were not seen. No video or audio was used.

Read in full as text this round: Gray's subsection 5.8.3.3.1 "The generals
paradox" and the first lines of 5.8.3.3.2; Kleppmann's section 2.1 with the
text of slides 22 to 25; the paragraph of GitHub's report that ends the
account of the network fault.

## Were the round 2 replacements applied as worded

| Round 2 item | Applied as worded | Note |
|---|---|---|
| B1 paragraph | yes, word for word | 49 words, as before |
| B2 bullet | yes, word for word | 57 words, as before |
| W1 "opened" to "read" | yes | |
| W2 GitHub sentence | yes, word for word | |
| W3 "uses" to "applies" | yes | |
| W4 | no separate change was asked for | resolved by B1 |

## Claims in the changed lines

Where: HW how it works, RN rough numbers, HF how it fails, SL sources
ledger, OR our own reasoning.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | In a remote call the caller and the server are the two generals | HW | own inference | Labelled in OR. Holds: both are two parties that can learn of each other only by messages that may be lost. See ledger finding 2 | |
| 2 | "As the notes put it, a sender learns that a message arrived only by getting a reply" | HW | supported | Kleppmann 2.1: "the sender does not know whether their message got through, except by receiving an explicit reply from the other party" | |
| 3 | "So whoever sent the last message cannot know it arrived" | HW | own inference | Not stated in either source in these words. It follows in one step from claim 2: the last message has, by definition, no reply. Introduced with "So" after the credited sentence, inside the reading that OR lists as ours. Holds | |
| 4 | "no number of acknowledgements makes both sides certain" | HW | supported | Kleppmann 2.1: "A repeated sequence of back-and-forth acknowledgements can build up gradually increasing confidence ... but it can be proved that they cannot reach certainty by exchanging any finite number of messages". With claim 3 in front of it, "certain" now has a referent, and the sentence no longer contradicts the page's "it worked" outcome | |
| 5 | "We read none of the studies behind those counts" | RN | supported | Consistent with the ledger: the one study page that was opened (Govindan) is recorded as `abstract only` | |
| 6 | GitHub 2012: "A switch upgrade blocked traffic between switches for roughly a minute and a half" | HF | supported | Report: "This effectively caused all traffic between access switches to be blocked for roughly a minute and a half", at the end of its account of the failed upgrade on the aggregation switches | |
| 7 | Cloudflare row: "the page applies neither word" | SL | supported | "Byzantine" occurs on the page only inside the report's title (reading pick and ledger row); "omission" occurs only in this ledger row. The page calls the fault neither | |
| 8 | OR: the proof set out as numbered steps, including that the sender cannot know his runner was lost and so marches alone, is ours | OR | own inference | Correctly labelled. Gray's proof has no numbered steps and does not say what the sender of the lost message does: "one of the general doesn't march if the last message is lost". Kleppmann does not give a proof. The added step holds, as round 2 found | |
| 9 | OR: reading the caller and the server as the two generals is ours | OR | own inference | Correctly labelled once the next sentence of the bullet is read with it. See ledger finding 2 | |
| 10 | OR: "Gray's proof is five sentences" | OR | supported | After "There is a simple proof that: no fixed length protocol exists:" Gray has five: "Let P be the shortest such protocol." "Suppose the last messenger in P gets lost." "Then either this messenger is useless or one of the generals doesn't get a needed message." "By the minimality of P, the last message is not useless so one of the general doesn't march if the last message is lost." "This contradiction proves that no such protocol P exists." | |
| 11 | OR: "Kleppmann's example is a shop and a payment service" | OR | supported | Text above slide 25: "paying for goods in an online shop. The shop and the credit card payment processing service communicate per RPC"; slide 25 columns "online shop", "payments service" | |
| 12 | OR: "the acknowledgement of an acknowledgement is his" | OR | supported | Kleppmann 2.1: "or wait for an acknowledgement of the acknowledgement" | |

## The two-generals passage read as a whole

The changed paragraph follows from the ones before it.

- The opening lines ("An acknowledgement is a message and can be lost too.
  Then it needs its own, and so on.") are now credited to Kleppmann by the
  bullet, and the closing paragraph returns to the same point ("no number of
  acknowledgements").
- Step 4 of the proof says the sender of the last message "cannot know it
  was lost". The new sentence "whoever sent the last message cannot know it
  arrived" is the same fact seen from the other side, so the paragraph
  repeats the proof's own hinge and does not introduce a new idea.
- The page takes "fixed length" from Gray and "however many" and "no number"
  from Kleppmann. Gray himself says a solution exists if the fixed bound is
  relaxed, one that "may require arbitrarily many messages"; the wider
  statement is Kleppmann's, and the page credits it to him. Unchanged by
  this diff.
- With "'both march' is both knowing the work was done" removed, nothing in
  the passage now contradicts the three outcomes of a remote call stated
  just above it.

## Ledger findings

1. **Our own reasoning, both directions, for the changed bullet.** Listed as
   ours but stated by a source: nothing. The acknowledgement of an
   acknowledgement, which round 2 found claimed as ours, is now credited to
   Kleppmann. Ours and not listed: nothing. The one new inference in the
   changed text (claim 3) sits inside the listed reading of caller and
   server as the generals and follows directly from a credited sentence.
   Ours, listed, and not holding: nothing; the reading that failed in
   round 2 is gone.
2. **Observation, no change needed.** Kleppmann's slide 25 is titled "The
   two generals problem applied" and puts a shop and a payments service that
   "communicate per RPC" in the generals' places. So the idea of two parties
   to a remote call standing for the generals is not wholly new to the page.
   The bullet does not hide this: straight after claiming the reading it
   says "Kleppmann's example is a shop and a payment service". What is ours
   is the step from his one example to any caller and server, and the bullet
   read as a whole says that. Honest as it stands.
3. **Gray row** ("the subsection 'The generals paradox' and the paragraphs
   around it"; used for "the two-generals problem and its proof"): matches
   what the changed lines rest on. **Kleppmann row** ("section 2.1 in
   full"): matches. Neither row was changed by the diff. Round 2's
   suggestions for the Kleppmann row (adding the opening of 5.1 to the
   access cell) were optional and are outside this diff.
4. **Cloudflare row**: the one-word change is accurate (claim 7).
5. Honesty rules for the changed text: no quotation was added, no figure,
   no number other than "five sentences", which was counted. The sentence
   credited to the notes paraphrases one clause of Kleppmann's and is
   attributed.

## Link findings

No link was added or changed by the diff. The three sources fetched for
this round answered: Gray's PDF and Kleppmann's PDF directly, GitHub's
report after a redirect to the blog's current address, as in earlier rounds.

## Could not check, and why

- Everything outside the diff: out of scope by instruction.
- The research logs behind claim 5 (which studies were opened and how far):
  taken from the ledger and round 2, not re-derived.
- Figures and slide drawings in the sources: only their text was read.
