# Fact check 3: `replication`

Page: `content/blocks/replication.md`. Checked 2026-12-24 by a different checker from
rounds 1 and 2.

**Verdict: PASS**

No changed line is `not supported`. Every round 2 replacement is in the page as round 2
worded it. Two wording fixes are listed; neither blocks the pass.

## Scope

Round 3 checks only the lines changed in `reviews/replication/changes-after-round-2.diff`:
eight changes in the text and the "Our own reasoning" list, and three ledger rows. The
paragraph around each changed sentence was read once to confirm it still follows. Nothing
else on the page was checked, and no picture was changed.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 9 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 3 |
| Total | 14 |

## How the check was done

Each source was downloaded again with a plain command-line client at its default client
name and read as extracted text (`w3m` for pages, `pdftotext` for PDFs). No summarising tool
was used. The robots file of each host was read first. `jepsen.io` disallows only `/llm/`,
for everyone. `www.cl.cam.ac.uk` and `www.allthingsdistributed.com` do not disallow the
paths read. `www.mongodb.com` disallows some paths under `/docs/` (PDF and EPUB files and a
few sections), not the manual page opened, and names no AI client. No host refused; every
request returned 200 on the first try.

Source names: JEP (Jepsen, MongoDB 3.4.0-rc3, dated 2017-02-07), KN (Kleppmann's lecture
notes, the University of Cambridge copy), DYN (Dynamo paper, the author's copy), MDB-WC
(MongoDB manual, Write Concern), MY-FMT, MDB, KL as in round 2.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | "Its default is to copy the changed rows, not the statement" ("So" dropped) | The leader's log | supported | Applied as round 2 claim 28 worded it. The sentence no longer states a cause. The fact was supported in round 2 (MY-FMT) and is unchanged; not re-opened | |
| 2 | "Here are three ways out" | Two other shapes | supported | Applied as round 2 claim 34 worded it. No longer claims the list is complete. The paragraph still follows | |
| 3 | "The other defence makes the old leader's messages fail, by checking the term" ("without its help" dropped) | How it fails 3 | supported | Applied as round 2 claim 10 worded it. Consistent with both bullets under it | |
| 4 | Jepsen "says this of Raft": a secondary accepts writes only from the most recent primary and ignores older terms | How it fails 3, first bullet | supported | JEP section 4, after the first test result of v1: "In Raft, primaries check the current term with every message ... Secondaries also use the term to verify that they're accepting writes from the most recent primary, ignoring messages from older terms." The sentence is about Raft, and the page now says so. Applied word for word as round 2 claim 11 | |
| 5 | Raft is "an agreement protocol that MongoDB's newer one borrows from" | Same bullet | supported | JEP section 4: "Version 1 adopts many features from the Raft consensus algorithm". Section 5: "the v1 replication protocol adopts ideas from the Raft consensus algorithm, v1 is not Raft". "Borrows from" claims no more than that. "Agreement protocol" is the page's plain word for consensus algorithm | |
| 6 | "Its 2017 analysis found MongoDB builds skipping it" | Same bullet | supported | JEP is dated 2017-02-07. Section 4: "3.4.0-rc4 also lost acknowledged writes, because secondaries didn't check to see whether they were replicating from a newer node. They ignored terms and simply compared timestamps." Section 5: "users of the v1 replication protocol in 3.4.0-rc4 (and prior versions) are also vulnerable to data loss, due to multiple implementation bugs where terms were ignored in favor of wall-clock timestamps". The abstract: "all versions up to MongoDB 3.2.11 and 3.4.0-rc4". The secondary's check is stated of 3.4.0-rc4 and earlier; in 3.4.0-rc3 the analysis also found the primary not checking the term. "Builds", plural, holds. Both are release candidates or earlier releases, which "builds" does not hide | |
| 7 | "since fixed" | Same bullet | supported | Stated in the analysis itself, of named versions. Section 4: "This bug was fixed in 3.2.12, 3.4.0, and the development release 3.5.1: all three now preserve acknowledged writes in Jepsen's test". The abstract: "fixes for v1 are available in MongoDB 3.2.12 and 3.4.0". Section 5: "The general release of 3.4.0 fixes these bugs, and additional fixes are available in 3.4.1." The page claims no more than a fix. The analysis adds that "Jepsen cannot guarantee correctness", and no listed source describes today's behaviour; the page does not say it does | |
| 8 | "Jepsen, which tests databases" | Same bullet | supported | A shorter gloss than before; nothing new claimed | |
| 9 | "Neither check covers what an old leader answers alone" | How it fails 3 | own inference | Labelled in "Our own reasoning". Applied as round 2 claim 16 worded it. Holds: both checks act on messages between nodes, and the next sentences (MDB footnote 1, checked in round 2) describe what a former primary answers without them. The paragraph follows | |
| 10 | Bullet: "That neither term check covers what an old leader answers alone. MongoDB's manual states what those clients can see; it does not mention the term there." | "Our own reasoning" | supported with a wording fix | The first sentence is as round 2 worded it. The second was left from the old bullet, which named "an old leader's own clients". "Those clients" now points at nothing | "what those clients can see" becomes "what its clients can see" |
| 11 | Bullet: "Saying that the lock's check in Kleppmann's post is the same check as the term's. His post is about locks; his lecture notes and Jepsen's analysis describe nodes refusing an older term." | "Our own reasoning" | own inference | Applied as round 2 claim 44 worded it. Matches the page sentence "has the same check for a lock". JEP describes the refusal (of Raft, claim 4); KN slide 110 was checked in round 2 | |
| 12 | Bullet: "Applying Cassandra's timestamp rule to read answers. That reads compare versions is in Kleppmann's notes and the Dynamo paper." | "Our own reasoning" | own inference | Applied as round 2 claim 25 worded it. The credit is now right. KN, text under slide 98: "Using the timestamps, the client can tell which response is the more recent one, and return v1 to the application." DYN 4.5: "If the coordinator ends up gathering multiple versions of the data, it returns all the versions it deems to be causally unrelated." Both are on the read path. What stays ours is only reading Cassandra's rule for resolving updates as the rule for read answers, which matches the page sentence "In Cassandra ... it is a timestamp and the later one wins" | |
| 13 | Kleppmann notes row, added use: "timestamps telling which read answer is newer"; MongoDB row, added link to Write Concern | Ledger | supported | KN passage as at claim 12; it is in chapter 5, which the access cell says was read whole. The Write Concern link returns 200 and is the page titled "Write Concern"; the access cell already named its opening, and the research log lists it (row S16) | |
| 14 | Jepsen row: "the fact checker (round 1) and the fact checker of round 2 read the rest of section 4"; "Used for" now "in Raft, secondaries ignoring older terms; MongoDB builds that did not" | Ledger | supported with a wording fix | "Used for" is right (claims 4 and 6). The extent is as round 2 worded it, but joined to the words before it the row now says round 1 read the rest of section 4. Round 1's report says it read "section 4 through its paragraph on stale primaries and terms". The finding about the builds sits in the paragraph after that. Round 2 read all of section 4, and so did I | "the fact checker (round 1) and the fact checker of round 2 read the rest of section 4" becomes "fact checker 1 read part of section 4; those of rounds 2 and 3 read it all" |

## The sentence on Jepsen, against the analysis

- **What it says of Raft.** That primaries check the term with every message, and that
  secondaries use the term to accept writes only from the most recent primary and ignore
  messages from older terms. The page gives the second half and credits it to Raft.
- **What it says of MongoDB's protocol.** That v1 adopts many features of Raft, is not
  Raft, and uses a term in each entry's position. "Borrows from" is within that.
- **Which builds.** 3.4.0-rc3: the primary did not check the term. 3.4.0-rc4 and earlier,
  with 3.2.11 named: secondaries ignored terms and compared timestamps. The page says
  "builds" and names none, which is true. The ledger row gives the version analysed.
- **"Since fixed".** Stated in the analysis, of 3.2.12, 3.4.0 and the development release
  3.5.1. It is the analysis's statement about those versions in early 2017, not a statement
  about every later release. The page's two words claim no more.

## Ledger findings

1. **Jepsen row.** Honest about the source and its funding. The extent credited to round 1
   is too wide; fix at claim 14. On my reading (fact checker, round 3) the level can record:
   the abstract, all of section 4 and the passages of section 5 on v1 and on Raft.
2. **Kleppmann notes row.** The added use is in a passage the access cell names.
3. **MongoDB row.** Four pages named and linked, matching the access cell and the research
   log. A small matter of form: the list now reads "... and Elections, Write Concern".
4. **Access levels.** No changed row is at `model memory` or `secondary summary`, and none
   implies a talk or video was watched.

## Link findings

Opened this round, all 200 and all what the page says: the Jepsen analysis, the lecture
notes, the Dynamo paper and the MongoDB Write Concern page. Other links are outside scope.

## Honesty rules

- No quotation, figure or number was added by the diff.
- The changed sentence on Jepsen is a paraphrase, not copied text.

## What I could not check, and why

- Whether MongoDB releases after those the analysis names still do the check. No listed
  source says; the page does not claim it.
- Text the diff did not change, by instruction. That includes the MySQL, MongoDB footnote
  and Cassandra passages behind sentences that were only reworded.

## Fixes that matter most

1. Claim 14, Jepsen row: say that round 1 read part of section 4 and rounds 2 and 3 all of
   it.
2. Claim 10, "Our own reasoning": "those clients" becomes "its clients".
