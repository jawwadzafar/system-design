**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/consensus.md` (step 37).
Read: the page, and the phone screenshots `01` to `16` (light), plus dark
`02`, `04`, `05`, `06` for the slices with pictures and the table. The three
drawings were judged from those renderings; the SVG files were not opened
separately. Nothing else was read.

No blocking confusion from the top through "How it fails". Eight slowing
confusions, listed below.

## Short answer restated (without looking)

You only need consensus when two machines holding different answers at the
same moment would cause damage you cannot repair afterwards; otherwise accept
a briefly stale answer. If you do need it, first settle it with one
conditional write in a database every asker already shares, else let a
database that can elect its own primary by majority do so, else run a small
coordination service of three or five members that no user request waits on,
and never build the mechanism yourself.

That matches the page.

## Do the summary, short answer, table, picture and self-check agree?

Yes. The front-matter summary, the short answer, the "What you find / Do"
table, the decision picture and self-check answer 1 give the same four
branches in the same order with the same wording, and all carry "never write
your own". The picture makes the order explicit (harm, then shared database,
then database primary, then anything else), and the table's "Harm, and ..."
prefixes agree with it.

Edge cases:

- **Database primary that cannot elect its own.** Body ("If it cannot, this is
  'anything else'"), table and picture (question 3 "no: anything else") agree.
- **Three or five.** The rule says "three or five" everywhere and never says
  which. Self-check 3 says "Run five members". "Rough numbers" gives the
  reasoning for five, and "Going deeper" says the default is argued. Not a
  contradiction, but the rule as stated cannot be acted on without reading
  down to "Rough numbers" (see confusion 7).
- **The shared-database row depends on the database's own primary.** Stated
  only in the body ("only as sound as the database's own choice of primary").
  The short answer, table and picture do not carry this caveat. A reader who
  stops at the picture does not get it.
- **Self-check 3** ends "Never write your own tie-break". "Tie-break" appears
  nowhere else on the page.

## Can every instruction be acted on from the page alone?

Mostly. These cannot, or only partly:

- "three or five members": which one is not decided in the rule (above).
- "If the product can elect its own by majority": the page does not say how I
  find out for my database. MongoDB is given as a yes; PostgreSQL is only
  implied to be a no, through Patroni.
- "Programs read at start and are told of changes": what tells them is not
  said, so I could not build it from this.
- "Stop where it is not, such as leading": how a leader notices it must stop,
  and how quickly, is not said.
- The `UPDATE`: when B is allowed to try is handed to "step 35 on locks",
  which is fair, but that step is neither linked nor listed under "Before you
  read".
- "clients that reconnect slowly" and "rehearse a change of members with the
  real clients" are understandable and actionable as stated.

## Does every table render as a table?

- The **"What you find / Do" table** renders as a real two-column table with a
  header row and row rules, in light and dark. Readable at phone width, no
  sideways scroll.
- The **Sources table** does not render as a grid on the phone. It renders as
  stacked records: the source line, then "Access:" and "Used for:" labelled
  lines, with a rule between records. It is fully readable and nothing is cut
  off; if a grid was intended, this is not one.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "two answers at once", "Every machine that asks" | Answers to what, and asks what? Nothing above it says. I only got it after the dispatcher example. | slowing |
| 2 | In plain words (text and first picture) | "Three members can do what two cannot." then the picture's "The same break, with a store of three" | The text made me expect three dispatchers. The picture shows two dispatchers and a separate three-member "store" that the text has not introduced. That A and B ask the store who is active is never said in words; "coordination service" comes two paragraphs later. I had to work it out from the drawing. | slowing |
| 3 | In plain words (first picture) | "2 of 3: a majority ... A stays active." | The picture shows only the lucky case. If the break had left A with member 3 alone, A would have to stop. That is only hinted at much later ("Stop where it is not, such as leading"). | minor |
| 4 | Then: does every machine share one database? | `term = 8 ... AND term = 7` | "term" is never explained. I guessed it is a counter that goes up on each change of holder and that B read 7 beforehand. | slowing |
| 5 | Same | "When a holder may be replaced, and how to refuse a stale one, belong to step 35 on locks." | The exact thing that went wrong in the example (B deciding A is dead) is deferred here in one sentence. With the row alone I still do not know when B may run the update. Step 35 is not linked and not under "Before you read". | slowing |
| 6 | Otherwise: a product with consensus inside | "The copies cannot ask the database they are." | Had to read three times. I take it to mean the database copies cannot use the shared-database trick on themselves. | slowing |
| 7 | Short answer, table, picture | "three or five members" | Which? The rule leaves it open. The answer (five if you want to survive a failure during maintenance) is in "Rough numbers" and in self-check 3. Also not said: why not four. | slowing |
| 8 | Otherwise | "keeps its leader key in a coordination service" | "leader key" is not explained. That PostgreSQL cannot elect its own primary is implied, never stated. | minor |
| 9 | Otherwise | "Programs read at start and are told of changes." | Asserted, not explained. What tells them? Is this a feature of the service? | slowing |
| 10 | Second picture, top panel | dashed red line with no arrowhead and no label between "Program" and "Coordination service" | In the first picture the same red dashes mean a broken link. Here I think they mean "asks on every request", but it reads as "broken". The text under it rescues it. | minor |
| 11 | What it costs | "a forced write to disk" | Not explained. I guessed it means the write is flushed before the reply. | minor |
| 12 | What it costs | "Patroni by default then demotes the primary to read-only" | Followed, but this is the first place I learn that losing the coordination service can stop my database taking writes. It deserves to be plainer; it is the cost. | minor |
| 13 | Rough numbers | "Halve the size, round down, add one. For 3: 3 ÷ 2 = 1.5, down to 1, and 1 + 1 = 2, so 3 − 2 = 1 may fail. ... Again, as (n − 1) ÷ 2 ..." | Correct as far as I can follow, but nine sums in one paragraph on a phone. I lost my place twice. Doing it twice added length, not understanding. | slowing |
| 14 | How it fails: majority lost to load | "After two replacements, client connections failed and reconnected in bulk." and "three members under maintenance have no spare" | Were the replacements done one at a time and finished? If so all three were up, and the "no spare" reading does not obviously follow. The sequence is unclear to me. Also "A lasting one returned": "one" is the majority, which took a re-read. | slowing |
| 15 | How it fails: an election does not finish | "Two nodes of one shard ... had stalled" | How many nodes the shard had is not said, so I had to assume two stalled out of three left no majority. | minor |
| 16 | Same | "letting the database elect moves the consensus, not the failure" | Understood on the second read. Reads as a slogan. | minor |
| 17 | How it fails: a client mishandles a change | "grown its etcd group from three members to nine" | Nine sits oddly against "three or five"; the page does not remark on it. | minor |
| 18 | How it fails: majority gone for good | "because that bypasses the commit" | "the commit" is not explained on this page or listed under "Before you read". I do not know what is being bypassed. Also "first-party account". | slowing |
| 19 | Going deeper | "because the service supplies the voters"; "a Raft group of three controllers"; "Paxos, another protocol" | Followed the gist. "Controllers" and "metadata" are not explained. Did not lose the thread. | minor |
| 20 | Check yourself, answer 3 | "Never write your own tie-break." | "Tie-break" is new here and the question was not about writing anything. | minor |

## Terms used before explained, or never explained

- "term" (the SQL column): never explained.
- "leader key": never explained.
- "the commit": never explained here.
- "forced write to disk": never explained.
- "failover": used without explanation (may be from an earlier step; not
  listed under "Before you read").
- "voting members": used without explanation; guessable.
- "autoscale": used without explanation.
- "tie-break": only in self-check answer 3.
- "first-party account": jargon, in "How it fails".
- "controllers", "metadata", "Paxos": "Going deeper" only; Paxos is glossed as
  "another protocol".
- Explained in place and fine: heartbeat, coordination service, shard,
  Kubernetes, Kafka, Patroni, Jepsen, Spanner.

## Self-check answers (written before opening)

1. Mine: only when two answers at once do harm that cannot be undone; else
   let it be stale. Then shared database with a conditional write; else a
   database that elects its own primary by majority; else a coordination
   service of three or five members, small and off the request path. Never
   write your own. **Matches.**
2. Mine: no. Two pushers would do harm, but all three machines share the
   bookings database, so one row naming the pusher, changed by a conditional
   write. **Matches.**
3. Mine: three members survive one failure, and patching used that one up, so
   the disk failure left one of three and no majority. Five would have left
   one to spare. **Matches**, apart from the "tie-break" remark I would not
   have written.

## Pictures

- **A pair cannot tell, three can.** Top: A and B with a broken link, both
  active. Bottom: the same break, A reaching members 1 and 2 (majority, stays
  active), B reaching only member 3 (no answer, stands by). Fully readable at
  phone width, light and dark. Weakness is the text around it, not the
  drawing (confusions 2 and 3).
- **Off the request path.** Top: every request makes the program ask the
  service. Bottom: the program keeps the answer and the service feeds it at
  start and on changes. Readable, light and dark. The unlabelled red dashed
  connector in the top panel is ambiguous (confusion 10).
- **The decision in one picture.** Three numbered questions down the left,
  outcomes to the right, coordination service at the bottom, "Whichever
  branch: never write your own" beneath. Readable, light and dark; labels
  "yes"/"no" are legible. The outcome box for question 3 is mostly empty
  space but not broken. The caption repeats "Whichever branch: never write
  your own", which is already inside the picture.
- No picture is blank or cut off in any screenshot.

## Where I would stop

After "The decision in one picture". What I had by then was complete and, as
far as I can tell, true, with two gaps: I would not know whether to run three
or five, and I would not know that the shared-database row leans on the
database's own choice of primary unless I had read the body and not only the
table and picture.

## Layers

I followed everything down to and including "How it fails". The slowest
parts were the sums in "Rough numbers" and the Elastic sequence. "Going
deeper" did not lose me; "A service or a library" was the thinnest for me
("supplies the voters").

## The three changes that would help most

1. Say in words, before the first picture, that the two dispatchers ask a
   separate group of three who is active; and say what "two answers" and
   "asks" refer to at first use.
2. Explain "term" in the SQL, and say in one more sentence what step 35
   settles about when B may try, with a link.
3. Say in the rule, or right beside it, how to choose between three and five,
   instead of leaving it to "Rough numbers" and a self-check answer; and thin
   the sums paragraph.
