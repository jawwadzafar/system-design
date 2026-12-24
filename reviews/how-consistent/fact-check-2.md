# Fact check: how-consistent, round 2

**Verdict: PASS**

This is the confirming round. No claim is `not supported` and none is
`could not verify`. All nine round 1 wording fixes were applied or their
sentences removed. Two new wording fixes and one ledger correction remain;
they do not block the pass.

Checked on 2026-12-24. Page: `content/decisions/how-consistent.md` as revised
after round 1. Scope: every line added or changed in
`reviews/how-consistent/changes-after-round-1.diff`, the ledger, and the
links. Claims round 1 marked supported and the diff left alone were not
checked again.

## Counts

Claims checked in this round: the nine round 1 fixes, and every new or
changed statement in the diff.

| Verdict | Count |
|---|---|
| supported | 21 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 6 |
| Total | 29 |

## The fixes that remain

1. **Claim 23.** "Twilio can top up a low balance by charging the customer's
   card." Twilio's post describes an automatic recharge of the balance from
   the customer's card. It does not say what sets the recharge off, and the
   word "low" is not in it. Replace with: "Twilio can top up a balance by
   charging the customer's card."
2. **Claim 12.** "Or it can ask several copies on each read and take the
   newest answer", given as a way to prevent a stale read. Asking several
   copies prevents it only when enough are asked that one of them must have
   the write (Abadi: "when R + W > N in a quorum protocol ... then
   consistency can be preserved"; with fewer, "inconsistent reads are
   possible"). The page gives the rule itself under "Going deeper". Replace
   with: "Or it can ask enough copies on each read that one must have it."
3. **Ledger, Vogels 2008 row.** "sending a user to the same copy" is listed
   as a use, but nothing on the page says it. Replace that item with "a
   client carrying a version", which is the use the own-reasoning list now
   names.

## How sources were opened

Eleven sources were downloaded again in this round, into a temporary
directory outside the repository, and converted to text (`w3m` for HTML,
`pdftotext` for PDFs): Twilio, the AWS summary, Abadi, Vogels 2008, Cosmos
DB, the DynamoDB guide, Lu and others, Terry, Kleppmann, Vogels 2021 and
Brewer. I read the passages myself; no summarising tool was used. No site
refused a request. No figure, chart, animation or video was seen.

## Part A: the nine round 1 fixes

Numbers in the first column are this round's. "R1" is the round 1 claim
number.

| # | R1 | Fix asked for | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|---|
| 1 | 22 | "A reporter reading out the score is only looking"; ledger "the scorekeeper and the reporter" | The question that decides; Terry row | supported | Applied in both places. Terry 4.3, the radio reporter, who reads the score and broadcasts it: "If the radio reporter broadcasts scores that are not completely up-to-date, that's okay" | none |
| 2 | 30 | "Several databases let each read set its own level, so only a few reads pay for the latest value." | Cheaper ways | supported | Applied word for word | none |
| 3 | 48 | "The authors think it is low mainly because sensitive applications avoid this path." | Rough numbers | supported | Applied word for word. Lu and others 5.1: "we surmise that it is due primarily to sensitive applications avoiding eventually consistent TAO" | none |
| 4 | 49 | "a global table's change reaches other regions" | Rough numbers | supported | Applied. DynamoDB guide, global tables, default mode: "item changes are replicated to the other replicas typically within a second" | none |
| 5 | 50 | "usually" to "often" | Rough numbers | supported | Sentence removed, with the 1,364 ms figure. The Bailis row is gone from the ledger and no mention of the paper is left on the page | none |
| 6 | 53 | "took down" to "disrupted" | How it fails | supported | Applied. AWS: "increased Amazon DynamoDB API error rates in the N. Virginia (us-east-1) Region" | none |
| 7 | 55 | Add the clean-up job that deleted the old list | How it fails | supported | Applied. AWS: "The second Enactor's clean-up process then deleted this older plan ... As this plan was deleted, all IP addresses for the regional endpoint were immediately removed" | none |
| 8 | 62 | "Where automatic top-up was on, each billable event charged the customer's card" | How it fails | supported | Applied word for word. Twilio: "This only affected accounts with auto-recharge enabled" | none |
| 9 | 77 | "Abadi says the overlap alone does not meet the formal definition, and Kleppmann calls relying on it unwise." | Going deeper | supported | Applied word for word. Abadi: "simply using a quorum protocol is not sufficient to guarantee consistency to the level defined by Gilbert and Lynch". Kleppmann: "I think it would be unwise to rely on it" | none |

Round 1's three ledger corrections: the Terry row is corrected (claim 1).
"Make the check as close to the action as you can" is now in the
own-reasoning list. The sentence "Treat it as 'sees the latest acknowledged
write in normal operation'" was removed, so it needs no entry. The Facebook
alarm sentence was removed, so the optional addition to the Lu row is no
longer needed.

## Part B: new or changed statements

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 10 | In a common arrangement every write goes first to one copy, the primary, which passes it on to the others | In plain words | supported | Abadi, option (2): updates sent "to an agreed-upon master node first"; "After the master node resolves updates, it replicates them to all replica locations". "Common" is borne out by the page's own incident sources (GitHub, Slack, Twilio all describe a primary with replicas) | none |
| 11 | A system can send the read to the primary, "which has every write"; or make the writer wait until every copy has the change before the write counts as done | In plain words | supported | Abadi (2)(b)(i): "If the system routes all reads to the master node and serves them from there, then there is no reduction in consistency". Abadi (2)(a): "the master node waits until all updates have made it to the replica(s). This ensures that the replicas remain consistent" | none |
| 12 | "Or it can ask several copies on each read and take the newest answer" as a way to prevent a stale read | In plain words | supported with a wording fix | Abadi (2)(c): consistency is preserved "when R + W > N"; when "R + W ≤ N, then inconsistent reads are possible". Asking several copies is not enough by itself. Round 1 passed the shorter earlier wording; the sentence was rewritten, so it is checked again here | Replace with: "Or it can ask enough copies on each read that one must have it." |
| 13 | "Each means more load on one machine or waiting for more machines" | In plain words | supported | Abadi (2)(b)(i)(2): "If the master node is overloaded with other requests ... lack of load balancing options increases latency potential"; (2)(a): latency "limited by the slowest entity" | none |
| 14 | A reader answered by copy A and then copy B is told 12, then 10; a reader given the new price by A and the old stock count by B sees a pair that never existed together | Level by level | own inference | Hypothetical, introduced with "suppose" and listed in the ledger ("the shop price example, the price and stock pair"). Both match what Terry says eventual reads allow | none |
| 15 | "Read the latest value: from the primary, or with the strong setting your database offers" | The question that decides | supported | Abadi (2)(b)(i), as in claim 11. DynamoDB guide: "If you set ConsistentRead to true, DynamoDB returns a response with the most up-to-date data" | none |
| 16 | Give the user's program a token after each write, which it sends back with later reads; only a copy that has reached that version may answer | Cheaper ways | supported | Cosmos DB: "After every write operation, the client receives an updated Session Token from the server. The client caches the tokens and sends them to the server for read operations"; a replica without data for the token is skipped; the token is "a minimum version barrier" | none |
| 17 | "such as a version number" | Cheaper ways | own inference | Labelled in the ledger. The ledger's two supporting statements are true: Cosmos DB calls it a session token; Vogels 2008: "By adding versions on writes, the client discards reads of values with versions that precede the last-seen version" | none |
| 18 | Customers built their own tracking on S3 "until S3 itself was changed to give strong reads" | What it costs | supported | Vogels 2021: "strong consistency for all requests"; "strong consistency the default for every request". Only the last words changed | none |
| 19 | "A strong promise makes each write wait for distant copies, so the figure Cosmos DB gives is for writes" | Rough numbers | supported | Cosmos DB, "Write latency and Strong consistency": "strong consistency completes an operation only after ensuring the operation is committed to all regions in the account" | none |
| 20 | ms is thousandths of a second; round-trip time is there and back; 2 × 100 + 10 = 210 ms | Rough numbers | own inference | Definitions correct. Arithmetic redone: correct. The 100 ms is marked "Suppose" and listed as made up. The formula and the 10 ms figure were re-read: unchanged from round 1 | none |
| 21 | 0.0004 ÷ 100 = 0.000004, or 4 reads in every million (the billion-a-day line removed) | Rough numbers | own inference | Arithmetic redone: correct. The ledger no longer names the billion as an input | none |
| 22 | Counter stands at 6, a lagging copy says 5; the code reads 5 and writes 6; the count should be 7; nothing reports an error | How it fails | own inference | Hypothetical, marked "Suppose" and listed in the ledger ("the counter at 6 and 5"). Arithmetic correct. Same mechanism as Terry 4.5 | none |
| 23 | "Twilio can top up a low balance by charging the customer's card" | How it fails | supported with a wording fix | Twilio: usage "triggered the billing system to attempt a recharge using the credit card associated with the customer's account"; "our auto-recharge system". The post names the feature and that the card is charged to raise the balance. It does not say the trigger is a low balance; that is inferred from balances reading zero | Replace with: "Twilio can top up a balance by charging the customer's card." |
| 24 | AWS account reworded: an automated program was about to install a list of network addresses; it checked, once, that its list was newer than the one in use; it was then delayed | How it fails | supported | AWS: "Before it begins to apply a new plan, the DNS Enactor makes a one-time check that its plan is newer than the previously applied plan"; "one DNS Enactor experienced unusually high delays"; the check "was stale by this time" | none |
| 25 | Twilio account after the cut: the 1.4% sentence removed; the rest reads store restarted, empty, unwritable, balances zero, repeated charges | How it fails | supported | Re-read: "redis-master dropped all balance data"; "read-only mode"; "With all account balances at zero and read-only"; "the recharge was attempted multiple times" | none |
| 26 | An index is "a lookup structure kept beside the table"; one kind is always eventual | How it fails | supported | DynamoDB guide: "All reads from GSIs and streams are eventually consistent". The gloss is an ordinary definition | none |
| 27 | "check every step it passes through" | How it fails | own inference | Labelled in the ledger | none |
| 28 | Going deeper after cuts: Kleppmann's informal definition; PACELC; Facebook's low rate explained by rare writes and critical reads | Going deeper | supported | Only sentences were removed (ACID, "He argues", "Treat it as", the checker). What remains is unchanged from text round 1 supported; Kleppmann's definition re-read | none |
| 29 | Self-check answer 1 shortened; "Read or watch next" now three items | Check yourself; Read next | supported | Answer 1 restates the page's question. The three remaining titles, authors and links are unchanged. "except GitHub's" still holds | none |

## Ledger findings

- **Sources whose only use was cut are gone.** The Bailis row and the InfoQ
  panel row were removed, and nothing on the page still rests on either.
  The sentence above the table still says no claim rests on a talk, which
  is true: no talk is in the ledger now.
- **Every remaining row is still used.** Checked each "Used for" item
  against the revised page. Kleppmann's row dropped "the C in ACID" with
  its sentence. The Lu row dropped "the continuous checker" with its
  sentence. The Abadi row is still needed after leaving "Read or watch
  next": the primary, the cost of each option, PACELC and the quorum
  sentence rest on it. Its new item, "reading only the primary has a cost",
  is in the paper (claim 13).
- **One item is not on the page.** Vogels 2008, "sending a user to the same
  copy". The page sends a user's reads to the primary, which rests on
  Brewer. Replace the item with "a client carrying a version" (see fix 3).
  This predates round 1's revision; it is a correction, not a blocker.
- **Brewer row.** The access column still lists the ACID sidebar among the
  parts read. That is a record of what was read, and is honest, though the
  page no longer uses it.
- **Own-reasoning list matches the page.** Entries for removed text
  ("harder debugging", "watch lag as a number", "pass the token along", the
  Facebook remark, the billion reads) are gone. New entries cover the new
  hypothetical examples, "check every step it passes through", "make the
  check as close to the action as you can" and "such as a version number".
- **Access levels** are unchanged and still match what was read. I read no
  source more fully than its row records.

## New worked examples

All are marked as hypothetical, in the text and in the ledger.

- Price and stock pair: "Now suppose the shop changes a price and a stock
  count"; ledger "the price and stock pair".
- Value going backwards (12, then 10): part of the shop price example,
  which the ledger lists.
- Counter at 6 and 5: "Suppose the counter stands at 6"; ledger "the
  counter at 6 and 5".

## Honesty rules

- No copied text beyond short marked quotations. "typically within a
  second" and "new enemy" are exact.
- No copied figures. The two diagrams are unchanged and still agree with
  the text.
- No invented numbers. The one made-up input left, the 100 ms round trip,
  is marked.
- Numbers carry their conditions. Both conditions round 1 found missing
  (global tables; automatic top-up) are now stated.
- The incidents (GitHub, Twilio, AWS, Slack's practice) are first-party.

## Link findings

All sixteen external links in the ledger, and the three repeated under
"Read or watch next", returned HTTP 200 and lead to the document named.
GitHub's blog and Google Cloud's documentation answer after a redirect to a
sibling host of the same organisation, as in round 1. The internal link to
`add-a-cache.md` and both image paths resolve.

## What I could not check, and why

- Claims the diff left alone and round 1 marked supported were not checked
  again, as agreed for this round. Five sources were opened only to confirm
  the link resolves: Cassandra, Spanner, Zanzibar, GitHub and Slack.
- What triggers Twilio's automatic recharge. The post does not say; see
  claim 23.
- Anything visible only in a figure, chart or animation. The page cites
  none. No video was watched.
