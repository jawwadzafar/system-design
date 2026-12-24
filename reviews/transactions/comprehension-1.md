# Comprehension review 1: transactions

**Verdict: PASS.** Blocking confusions: 0. Slowing: 9. Minor: 8.

Read: the page source and phone screenshots 01 to 16 (16 ends at the footer). Nothing else.

Two steps in "Two ways to build it" are asserted and not explained (rows 9 and 12 below). I rated them slowing, not blocking, because each is attributed to a source, I could carry on, and neither is needed for the three "What you can do now" items or the self-check. They are the closest the page comes to a blocking confusion. If the bar is "no asserted step in How it works", fix those two before publishing.

## Short answer, restated without looking

A transaction groups changes so that all of them happen or none do, and survive a crash once committed; the log does that. Hiding transactions from each other is a separate promise that comes in levels, most databases default to a weaker level, and the weaker levels let wrong data through with no error, so I must find out which level I run at and what that name means in my database.

This matches the page.

## Walking the timelines and the five anomalies

**Lost update picture.** Followed step by step with no re-reading. 1: T1 reads 50. 2: T2 reads 50. 3: T1 writes 70, commits. 4: T2 writes 80, worked out from the 50 it read at step 2, and commits. What went wrong: T2's write was computed from a value that was out of date by the time it wrote, so it overwrote T1's 20. The middle column ("A holds": 50, 50, 70, 80) and the line "Step 4 used the 50 read at step 2" make the cause explicit. This picture is the best thing on the page.

**Write skew picture.** Followed. 1 and 2: each reads both, sees 100, decides 90 is allowed. 3: T1 writes A = -40; total is 10, still legal. 4: T2 writes B = -40; total -80. What went wrong: each decision rested on a row the other transaction then changed, and they wrote different rows, so nothing overwrote anything. The middle column showing the total (100, 100, 10, -80) is what made it clear that step 3 alone is fine and step 4 breaks the rule. One arithmetic hop is left to me: nothing says 50 - 90 = -40 (row 4).

**Telling the five apart from the examples alone.**

- Dirty read against non-repeatable read: yes. The page says it outright ("a change that was not committed" against "Both values were committed, at different moments").
- Lost update against write skew: yes. Same row against different rows; the caption and the sentence after the picture say it.
- Non-repeatable read against phantom: only just. Both are "I asked twice and got different answers". The difference (an existing row's value changed, against a row appearing in the result set) has to be inferred from "The set of rows matching its condition changed under it". No sentence sets the two side by side.
- Non-repeatable read and phantom have no consequence shown. Dirty read gives a wrong total of 60, lost update loses 20, write skew breaks the rule. For the other two I am told what happened and not why I should care (row 3).

**Table.** Readable on the phone: three columns, no sideways scroll, nothing clipped. It agrees with the text where the text gives me enough to check:

- Read committed rules out dirty read only: agrees with the standard's definition in the paragraph above.
- Snapshot isolation rules out lost update: I can derive it from the commit rule (in the lost update picture, T2 wrote A, T1 also wrote A and has committed, so T2's commit fails). The page does not do this walk for me.
- Snapshot isolation lets write skew through: derivable (different rows, so the rule finds nothing).
- Self-check 2 and 3 agree with the table plus "How it fails".

Three things in the table I could not check or resolve: "phantom as the standard words it" (row 7), "the standard is silent" (row 6), and the missing read uncommitted row (row 5).

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short version | "everyone else sees them whole or not at all" then "is a menu of levels" | The bold sentence states isolation as a flat promise; the next paragraph says it is not one. I got it on the second read. | minor |
| 2 | Five ways to collide | "Each of the five collisions below, called anomalies, needs that timing." | "That timing" points back at "both in flight"; I had to re-read to find what it referred to. | minor |
| 3 | Five ways to collide | Non-repeatable read and Phantom bullets | No harm is shown. So the second read gets 10, or three rows: what breaks? The other three anomalies each end in a wrong number. | slowing |
| 4 | Five ways to collide | "works out 100 − 90 = 10 and goes ahead ... Together they leave −40 in each account" | The 10 is the total after one withdrawal; the -40 is 50 - 90 per account. Two different sums, neither labelled. The picture rescues it. | minor |
| 5 | Each level rules out | "read uncommitted, read committed, repeatable read and serializable" against the table | Four standard levels are named; the table has read committed, repeatable read, snapshot isolation, serializable. Read uncommitted vanishes with no word on what it allows. I assume: everything, dirty read included. | slowing |
| 6 | Table | "On lost update and write skew the standard is silent" | Silent means what for me: allowed, forbidden, or up to the database? I only learned the answer (up to the database, and MySQL allows lost update) in "How it fails". | slowing |
| 7 | Table | "phantom as the standard words it" | A hedge with no explanation. It tells me there is another wording under which snapshot isolation does not rule phantoms out, and says nothing more. I do not know whether I am protected. | slowing |
| 8 | After write skew picture, and snapshot isolation paragraph | "a check that looks for two writers of one row sees no conflict" | This sentence refers to a check the page has not introduced yet; the check (snapshot isolation's commit rule) arrives two paragraphs later and is never tied back to the two pictures. I made the link myself. | slowing |
| 9 | Locks | "if every transaction locks what it touches and takes no new lock after releasing one, the outcome is serializable" | Asserted. Why does "no new lock after releasing one" matter? No example of what goes wrong without it. Also: how does a lock stop a phantom, when the third account row does not exist to be locked? | slowing (asserted, not explained) |
| 10 | Locks | "The weaker levels release read locks early. Read committed holds one only while it reads." | Not connected to the anomalies. I had to work out for myself that write locks must be held to the end (never stated), which is why dirty read is ruled out, and that releasing the read lock early is what lets the non-repeatable read in. | slowing |
| 11 | Versions | "at repeatable read it is rolled back if the first commits" | The sentence before says one snapshot gives snapshot isolation; this one switches to "repeatable read" without saying PostgreSQL uses that name for snapshot isolation. That is only stated in "How it fails". It also leaves open what happens to the second writer at read committed. | slowing |
| 12 | Versions plus a check | "When a dangerous pattern of such reads appears, it aborts one transaction." | "Dangerous pattern" is not described. The write skew picture is right there: each transaction read a row the other then wrote. The page does not say whether that is the pattern. | slowing (asserted, not explained) |
| 13 | What it costs | "waits with no time limit unless a deadlock is found" | Deadlock is used one bullet before it is defined. | minor |
| 14 | What it costs | "a serialization failure at the stronger levels" | Term not defined. I guess: the abort from the snapshot commit rule or the serializable check. | minor |
| 15 | How it fails | "a scan of a ten-row table marked the whole table as read, so unrelated transactions were judged to conflict" | Why would reading ten rows mark the whole table? I can half-connect it to "tracks which transactions read data", no more. | minor |
| 16 | How it fails | "no first-party account of a double spend" | "Double spend" is not explained and the sentence reads as a note to an editor, not to me. | minor |
| 17 | What you can do now | "Name the anomaly two interleaved transactions produce" | The page teaches five anomalies, not one, and never uses the word "interleaved". | minor |

## Terms used before explained, or never explained

- "serialization failure" (What it costs): never defined.
- "deadlock": used in the Waiting bullet, defined in the next.
- "repeatable read" as PostgreSQL's name for snapshot isolation: used in "Versions", explained in "How it fails".
- "double spend" (How it fails): never defined.
- "interleaved" (What you can do now): never used in the body.
- "statement" ("A new snapshot for each statement"): assumed to mean one SQL statement; fine for me, not defined.
- "SQL standard": not introduced; fine for me.
- "race conditions", "concurrency" (Going deeper): known to a programmer; fine.

## Self-check answers, written before opening

1. All changes or none; the data moves between states that keep my rules; other transactions do not see unfinished work; committed changes survive a crash. Isolation comes in levels. **Matches.**
2. PostgreSQL's default is read committed, which lets write skew through. Both checks see two on call, each updates its own row, both commit, nobody is on call, no error. Serializable would abort one. **Matches.** I did not volunteer that PostgreSQL's repeatable read also allows it, but I knew it from "How it fails".
3. Lost update: two requests read the same points, each adds in code, the later write replaces the earlier. MySQL's default is called repeatable read and still lets it through. **Matches.**

## Pictures

- **All-or-nothing (screenshot 02).** Shows before, the transaction, the two outcomes, and the forbidden half-done state in a dashed red box. Fully readable at phone width.
- **Lost update timeline (screenshot 04).** Described above. Readable; step numbers, the middle value column and the two-line conclusion all legible. The dashed red box marks the faulty step well.
- **Write skew timeline (screenshot 04).** Described above. Readable. The middle column header "A + B" is small and grey; it is the key to reading the picture and easy to miss.
- **Table (screenshot 05).** Readable, no scroll. The third column is narrow and wraps to five lines in two rows, which is acceptable.
- No picture is blank or broken. The two timelines sit after all five bullets, so on the phone the lost update picture is a full screen below the lost update bullet.

## Where I would stop

After the defaults list in "Rough numbers". By then I had the four promises, the five anomalies, the table and my own database's default. That was complete enough to act on, with one gap: without "How it fails" I would trust the names in the table, which is exactly the mistake the page warns about. The sentence "What a database does under each name differs" is too quiet to keep me reading.

## Layers

I followed everything through "How it fails". "Two ways to build it" is the weakest layer: I came out knowing that locks and versions exist and what each costs, without being able to say how either one stops a specific anomaly. "Going deeper" lost me in one place only: "snapshot isolation and lock-based repeatable read each allow something the other forbids" names neither thing, though the table lets me guess (phantom one way, write skew the other).

## Blocking

None.

## Non-blocking: the eight most useful, each with a suggested change

1. **Apply snapshot isolation's commit rule to the two pictures (rows 8, 12).** After the snapshot isolation paragraph, add two sentences: in the lost update picture both wrote A, so the second commit is refused; in the write skew picture they wrote different rows, so both pass. This turns the table's snapshot isolation row from assertion into something I watched happen.
2. **Say what the "dangerous pattern" is, using the write skew picture (row 12).** One sentence: each transaction read a row that the other then wrote, and that is the pattern the check looks for.
3. **Tie locks to the anomalies (rows 9, 10).** State that write locks are held until commit, which is why nobody reads half a transfer; that giving up a read lock early is what lets the non-repeatable read in; and give one line on why "no new lock after releasing one" matters, or cut the clause.
4. **Give non-repeatable read and phantom a consequence (row 3).** For example: the report prints A twice and the two figures disagree; a transaction counts two accounts, then charges a fee on three.
5. **Explain or drop "phantom as the standard words it" (row 7).** Either one sentence on what the wider meaning is and whether snapshot isolation stops it, or remove the hedge from the table and put it in "Going deeper".
6. **Account for read uncommitted (row 5).** Add a table row, or one sentence: it allows all five, dirty read included, and this page leaves it out of the table.
7. **Say in "Versions" that PostgreSQL calls snapshot isolation "repeatable read" (row 11),** and what the waiting second writer does at read committed (it goes ahead), so the lost update at the default level is explained in the main text and not only in "Going deeper".
8. **Replace "the standard is silent" in the table with what it means for the reader (row 6):** "Lost update and write skew: depends on the database", and strengthen the line under the table to say the names in column one are not what your database necessarily delivers.

Smaller: define "serialization failure" and "deadlock" at first use; fix "Name the anomaly two interleaved transactions produce" to match the five the page teaches; contrast non-repeatable read and phantom in one sentence; label the two sums in the write skew bullet.

## The three changes that would help most

1. Apply the snapshot isolation commit rule to the lost update and write skew pictures.
2. Tie the lock rules, and the "dangerous pattern", to named anomalies so the build section explains and does not assert.
3. Clear the table's three loose ends: the missing read uncommitted, "the standard is silent", and "phantom as the standard words it".
