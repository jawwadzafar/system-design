# Fact-check 2: `choose-ids` (step 24, "What makes a good identifier?")

**Verdict: PASS**

Date: 2026-12-25. Checked: `content/decisions/choose-ids.md` as revised after
round 1, and the redrawn picture `content/assets/choose-ids/which-identifier.svg`.

No claim is `not supported`. All four new sourced sentences were found in the
sources themselves. The new arithmetic is right. All of round 1's fixes are
applied. The page needs no required fix. Two optional wording fixes are
offered (O1, O2), and three housekeeping items sit outside the page (H1 to H3).

**One thing is wrong outside the page and must be put right (H1):** the file
`reviews/choose-ids/changes-after-round-1.diff` is not a diff of this page.
Its content is the round-1 changes of another page,
`shared-or-separate-database`, and it lists `choose-ids.md` only as "Only in
after". So the scope of this round could not be taken from it. I set the
scope instead by comparing the page as it stands against round 1's claim
table, which quotes the old wording claim by claim, and by the task's list of
what changed. Anything that round 1 quoted and that still reads the same was
treated as unchanged.

Counts by verdict (45 claims in scope): supported 27; supported with a
wording fix 0; not supported 0; could not verify 0; own inference that holds
18 (all labelled as ours on the page); own inference that does not hold 0.

Nothing on the page or in its ledger rests on the source the notes call W20.
It was not opened. The Buildkite article was read from
`buildkite.engineering` only; the other address was not requested.

## How sources were read

Each source was downloaded again with one plain request under the default
client name, and read as raw text. No summarising tool was used. Robots files
were read for each host.

- `www.rfc-editor.org`: no rule against the path.
- `buildkite.engineering`: allows everything.
- The Spanner address now redirects to a `docs.` host of the same vendor. The
  redirect was followed before I had read that second host's robots file; I
  read it straight after. It has no rule against the path and no content
  signal.
- The CockroachDB address redirects to the vendor's documentation host, whose
  file says yes to search, AI input and training, as round 1 found.
- `seata.apache.org`, `www.postgresql.org`, `code.flickr.net`: no rule
  against the paths used. The raw-file host for the Snowflake README has no
  robots file, as round 1 found.

Read this round: RFC 9562 sections 5.7, 6.1, 6.2, 6.9, the end of 6.13, and
8; the whole Buildkite article; the Spanner section on primary keys and
UUIDs; the CockroachDB `SERIAL` page's introduction and its two modes; both
Seata posts; the Flickr post's opening and "GUIDs?"; the Snowflake README;
the PostgreSQL "Numeric Types" passages on `bigint` and `bigserial`.

## Arithmetic, redone by hand

| Sum on the page | Recomputed | Result |
|---|---|---|
| 2⁷⁴ is about 1.9 × 10²² | 1.889 × 10²² | correct |
| 1,000² ÷ (2 × 1.9 × 10²²) = 10⁶ ÷ (3.8 × 10²²) | 2.63 × 10⁻¹⁷ | correct |
| "about 2.6 × 10⁻¹⁷" | 2.65 × 10⁻¹⁷ from the unrounded 2⁷⁴; 2.64 × 10⁻¹⁷ from the exact count of pairs | correct |
| 9.2 × 10¹² ÷ 31.6 million = about 290,000 years | 291,139 from the figures shown; 291,867 unrounded | correct to two figures |
| RFC sections 2.1 and 6, "about 14 pages" | 795 lines of the text file ÷ 58 = 13.7 | correct |

Assumptions behind the version 7 sum, checked:

- **74 random bits.** Section 5.7 of the standard: 48 bits of time, then the
  "remaining 74 bits" filled with random bits. That is the default fill. The
  page says so in the second picture ("random by default") and, in "Going
  deeper", in the sentence after the sum, which says some of the bits may be
  a counter instead.
- **Same millisecond.** The 48-bit time field leads. Two values whose time
  fields differ cannot be equal, so a match needs the same field value. The
  page states this and labels it as our reading of the layout.
- **What the figure covers.** It is the chance of any match among 1,000
  values that share one millisecond, as the page words it. It is not a
  chance per day or per year; a system that runs at that rate for long
  repeats the trial every millisecond. The page does not claim otherwise.

## Claims

Sections of the UUID standard are given as "s" and a number. "R1" and a
number is the claim in round 1's table.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The verdict: 8-byte counter while one database hands out the numbers; time-ordered when records are made without asking it; random where the key range is split; a separate random identifier for outsiders | Short answer, summary line | own inference | Labelled in the list under Sources. Each part has a source (claims 4, 8, 10 to 12) | none |
| 2 | Many application servers inserting into one database is still the counter case | Short answer, table, picture, "In words" | own inference | Labelled ("So is the rule that what counts is..."). Holds: the database, not the servers, issues the number | none |
| 3 | The "Fits when" column, three rows | Table | own inference | Labelled as part of the verdict. Each row agrees with the picture | none |
| 4 | Spanner "recommends version 4 UUIDs, not version 1, which leads with time" (F1) | The advice reverses | supported | Spanner page, UUID subsection: recommends version 4; "We don't recommend Version 1 UUIDs" because the timestamp sits in the high-order bits. Page read today still says this | none |
| 5 | A counter only grows too, so a database that splits its key range "is never the counter case" | The advice reverses | own inference | Labelled twice (in the sentence and in the list). Holds for a plain counter: Spanner's best practice 1 is about any first key part that only rises. Spanner also offers a bit-reversed sequence, which is not a plain counter and does not only grow; the page does not need to mention it | none |
| 6 | The UUID standard says holding a UUID must never be what grants access | Then: what outsiders see | supported | s8, first paragraph: UUIDs "MUST NOT be used as security capabilities". This sentence moved here from the cut failure section; the source is the same | none |
| 7 | Which kinds need a separate public identifier; a counter does | Then: what outsiders see | own inference | Labelled in the sentence and in the list. Holds | none |
| 8 | A random identifier gives away no count | Then: what outsiders see | supported | Buildkite, second paragraph of the article: UUIDs can be public "without disclosing sensitive internal information and statistics". Buildkite's public UUIDs were random ones. The ledger row lists this use | none |
| 9 | A time-ordered identifier needs one only if creation times must stay private, "a risk the UUID standard rates as very small" | Then: what outsiders see | supported | s8: embedded timestamps "do pose a very small attack surface"; the standard adds that the timestamp shows order of creation and nothing about the data. The same paragraph advises version 4 for any security use, which the page gives in "Going deeper" | none |
| 10 | Picture, question 1: the database splits its key range across machines, yes ends at random UUID version 4 | Picture | own inference | The picture is ours and listed as ours. The branch is sourced: Spanner (claim 4), and CockroachDB's `SERIAL` page, which says random UUIDs scatter across "all of a table's underlying key-value ranges" | none |
| 11 | Picture, question 2, yes: an 8-byte counter from the database, kept inside the system | Picture | own inference | Ours, labelled. Sourced parts: 8 bytes (PostgreSQL: `bigserial` when more than 2³¹ identifiers are expected), not exposing it (Buildkite) | none |
| 12 | Picture, question 2, no: time-ordered UUID version 7, which any machine can make alone | Picture | own inference | Ours, labelled. s5.7 for the layout; "alone" follows from random fill with no assigned machine number | none |
| 13 | Picture footnote: never show outsiders a counter; give them a separate random identifier | Picture | own inference | Same instruction as the short answer and claim 7 | none |
| 14 | The picture, its `desc`, the page's alt text, "In words", the short answer, the summary line, the table and self-check 1 all give the same instruction | Several | supported | Compared line by line. All ask the split question first and the one-issuer question second, with the same three outcomes. The alt text on the page and the `desc` in the file differ only in two asides ("so inserts spread", "alone"), which the drawing itself supports. The picture has no caption; the "In words" paragraph under it does that job | none |
| 15 | CockroachDB: a true counter "needs coordination between machines, and can cause contention" (F2) | What it costs | supported | `SERIAL` page, the sequence mode: "inter-node coordination is required" when clients use it at once through different nodes; "This can cause contention" | none |
| 16 | Flickr rejected UUIDs "as large and poorly indexed by MySQL: index size decides whether indexes fit in memory" (F3) | What it costs | supported | Flickr, "GUIDs?". Reworded; no longer follows the source's phrase | none |
| 17 | "For new tables, Buildkite later chose one time-ordered UUID" (F4) | What it costs | supported | Buildkite: version 7 as primary key "for all new tables", and no second integer column needed | none |
| 18 | About 290,000 years (F5) | Rough numbers | own inference | Labelled. Recomputed above | none |
| 19 | "Version 7 has 74 random bits; 'Going deeper' works its sum" | Rough numbers | supported | s5.7. The cross-reference resolves: the sum is under "Inside one millisecond" | none |
| 20 | Seata wrote in 2021 that its own generator did the same, and its service was down until the clock caught up (F6) | The clock steps backwards | supported | First Seata post, "Clock Sensitivity": the generator records the last timestamp and rejects service until the clock catches up | none |
| 21 | Version 7 uses the same kind of clock, and the standard "says its generators must decide what to do when it is moved back" | The clock steps backwards | supported | s5.7: a Unix timestamp in milliseconds. s6.1, "Reliability": if the system clock can move backward, implementations "need to determine how to handle such cases". The source's verb is "need to", not the standard's formal keyword; the page's plain "must" does not quote it. See O1 | O1 |
| 22 | By our reasoning the risk is smaller: a duplicate also needs the same 74 random bits | The clock steps backwards | own inference | Labelled in the sentence and in the list. Holds: a Snowflake-style generator that replays a millisecond restarts a small sequence, while a version 7 value must also match in every other bit. With a counter in some of those bits the match is still needed in all 74 | none |
| 23 | "Order suffers first, as new identifiers sort before older ones" | The clock steps backwards | own inference | Labelled in the list. Holds for a generator with no guard: an earlier time field sorts lower. s6.2 names clock rollbacks among the causes of a value lower than the last | none |
| 24 | The standard allows reusing the last timestamp and advancing a counter; "a version 7 generator may use some of the 74 bits as that counter" | The clock steps backwards, Defence | supported | s6.2, last paragraph: the application "MAY reuse the previous timestamp" and increment the counter. s5.7: implementations "MAY fill the 74 bits" with an optional counter among other subfields | none |
| 25 | "Then both can issue the same identifier in one millisecond" (F7) | Two generators | own inference | Hedged with "can" as round 1 asked. Holds | none |
| 26 | Seata: left unset, the machine number came from the low 10 bits of the host's IP address; occasional duplicates (F8) | Two generators | supported | First Seata post: when no node ID was set by hand it took "the low 10 bits of the local IPv4 address", and duplicate node IDs occurred | none |
| 27 | Two version 7 values with different times cannot be equal, so a match needs the same millisecond | Going deeper | own inference | Labelled ("by our arithmetic", and in the list as our reading of the layout). Holds; see the assumptions above | none |
| 28 | 2⁷⁴ is about 1.9 × 10²² | Going deeper | own inference | Recomputed | none |
| 29 | 1,000 made in one millisecond: about 2.6 × 10⁻¹⁷ | Going deeper | own inference | Labelled. Recomputed. Conditions stated on the page: 74 random bits, one millisecond | none |
| 30 | Version 7 lets a generator use some of those bits as a counter, so its identifiers sort in creation order | Going deeper | supported | s5.7: the optional subfields serve "to guarantee additional monotonicity within a millisecond"; s6.2 methods 1 and 2. True of one generator's output, which is what "its identifiers" says | none |
| 31 | "the author argues" at most 1,024 places where rows are appended; no time order across machines (F9) | Going deeper | supported | Second Seata post: at most 1,024 rising subsequences and as many growth points; not globally increasing. The single byline is round 1's finding; I did not re-check the byline | none |
| 32 | Self-check 1: an 8-byte counter, kept internal; the two things that move you off it | Check yourself | own inference | Restates the verdict. Same instruction as the picture | none |
| 33 | Self-checks 2 and 3 end where the picture ends: tablets get version 7 (question 2, no); the split database gets version 4 (question 1, yes) | Check yourself | own inference | Labelled. Both agree with the picture | none |
| 34 | The standard warns that postal codes and licence numbers seem permanent, yet some have to change (round 1's O1) | First: made up | supported | s6.13, last paragraph. Reworded away from the source's shape | none |
| 35 | Snowflake "issues nothing while its clock is behind the last time it used" (round 1's O2) | The clock steps backwards | supported | README, "System Clock Dependency". Reworded | none |
| 36 | RFC 9562 sections 2.1 and 6 are about 14 pages (F11) | Read next | supported | Counted above | none |
| 37 | The Buildkite reading pick: link, and "the page says 7 minutes" (F12) | Read next | supported | The link answers at `buildkite.engineering` with that article; the page prints "7 min read" | none |
| 38 | Three reading picks; "Reading times are our estimates, except Buildkite's"; no watch pick | Read next | supported | Three picks are listed. Nothing refers to the pick that was cut | none |
| 39 | Ledger, RFC row: its list of uses, including the creation time "rated a very small risk", "holding a UUID never being what grants access", the generator deciding about a clock moved back, and the counter in place of some random bits | Sources | supported | Every use listed is on the page and was found in the section named (claims 6, 9, 21, 24, 30) | none |
| 40 | Ledger, Buildkite row: read at the linked address; the other address "only redirects here"; uses include "a UUID giving away no internal count" and "one for new tables" | Sources | supported | Read in full at the linked address this round. All six uses are on the page. The other address appears as plain text, not as a link, and was not requested | none |
| 41 | Ledger, other rows touched: Spanner ("version 4 and not version 1"), PostgreSQL sequences ("cannot give unbroken numbering"), Flickr (two uses, no ticket-server use), first Seata post | Sources | supported | Each matches the page. The Flickr row lists only uses still on the page | none |
| 42 | The "Our own reasoning" list | Sources | supported | Every inference in the changed text is in it: the two questions and the application-server rule, the split database as never the counter case, which kinds need a public identifier, both collision sums, the one-millisecond reading, version 7 against a moved clock, order first. Round 1's O3 is applied | none |
| 43 | "The sample identifiers are ours, found in no source" (round 1's O4) | Sources | supported | The two sample UUIDs in the first picture appear in none of the nine source texts I downloaded this round. Round 1 compared the rest | none |
| 44 | "Left out": Snowflake's announcement and Instagram's account not reached; searches that found nothing; no measured comparison of version 7 and a counter under memory pressure; the log-volume figure withheld | Sources | supported | Matches the research notes. Buildkite ties its figure to "several other changes over a 6 week period". The paragraph does not mention W20 | none |
| 45 | Front matter: `summary` and the three `learned` lines | Front matter | supported | The summary restates the verdict. "Overloading one machine" in the third line is covered by "The advice reverses" and self-check 3, not by a failure section; that is a matter for the editor, not a factual error | none |

## Round 1's fixes, one by one

| Fix | Applied as worded? | Where it now reads |
|---|---|---|
| F1 | yes | "It recommends version 4 UUIDs, not version 1, which leads with time." Ledger: "recommending version 4 and not version 1 UUIDs" |
| F2 | yes | "needs coordination between machines, and can cause contention" |
| F3 | yes | "as large and poorly indexed by MySQL: index size decides" |
| F4 | yes | "For new tables, Buildkite later chose one time-ordered UUID." Ledger: "and one for new tables" |
| F5 | yes | "about 290,000 years" |
| F6 | yes | "wrote in 2021 that its generator did the same, and its service was down until the clock caught up" |
| F7 | yes | "Then both can issue the same identifier in one millisecond." |
| F8 | yes | "left unset, the machine number came from the low 10 bits of the host's IP address", introduced by "Seata's account:" |
| F9 | yes | "the author argues" |
| F10 | moot | The paragraph is gone. No "drift", "odd", "even" or ticket-server wording remains |
| F11 | yes | "(about 14 pages)" |
| F12 | yes | Both links point to `buildkite.engineering`; the ledger says the text was read there |
| O1 | yes | "seem permanent, yet some have to change" |
| O2 | yes | "issues nothing while its clock is behind the last time it used" |
| O3 | yes | "Reading the three-table slides as blaming randomness." is in the list; the gapless item is out, and the PostgreSQL row now carries it |
| O4 | yes | "The sample identifiers are ours, found in no source." |

## What was cut

- **The ticket-server paragraph and its reading pick.** Gone from "Going
  deeper" and from "Read or watch next". The only mention of ticket servers
  left is the title of the Flickr post in the ledger, which is correct. The
  Flickr row lists two uses, both still on the page.
- **The "6.8 years" sum.** Gone. "Rough numbers" reads cleanly without it.
- **The failure section on identifiers as secrets.** Gone. Its sourced point
  now sits in "Then: what outsiders see" (claim 6) and is still in the RFC
  row. "How it fails" has three sections, and nothing points to a fourth.
- **Dangling references.** None found. "Going deeper works its sum" resolves.
  "as the databases step showed" and the three "Before you read" links point
  to files that exist. No ledger row lists a use that is no longer on the
  page.

## The decision picture

- **Ours.** None of the sources read this round contains a decision drawing:
  the standard and the Buildkite article have only bit-layout grids, the
  Spanner section has none for this choice, and the CockroachDB, Seata,
  Flickr and PostgreSQL pages have none. The page lists "all three pictures"
  and "the two questions" as ours.
- **Against the text.** Question order, wording of both questions, the note
  under question 2, the three outcomes and the footnote all match the short
  answer, the table, "In words" and self-check 1 (claim 14).
- **Branches.** Each outcome is either sourced or labelled as ours (claims 10
  to 13).
- **Not seen rendered.** No renderer was used. The file was read as source.
  The longest text lines are well inside the 360-unit width by a rough
  character count; I did not measure them.

## Wording that follows a source closely

Checked for every new or changed sentence against the passage it rests on.
No run of words follows a source without quotation marks.

| Page | Source | Finding |
|---|---|---|
| "rates as very small" | s8: "a very small attack surface" | Two words shared; attributed in the same sentence. Acceptable |
| "must decide what to do when it is moved back" | s6.1: "need to determine how to handle such cases" | Own words |
| "may use some of the 74 bits as that counter" | s5.7: "MAY fill the 74 bits" with listed subfields | Own words; "the 74 bits" is a fact with no other name |
| "holding a UUID must never be what grants access" | s8: identifiers "whose mere possession grants access" | Own words |
| "gives away no count" | Buildkite: "without disclosing sensitive internal information and statistics" | Own words |
| "seem permanent, yet some have to change" | s6.13: "seem unique and unchanging" | Own words; "seem" alone is shared |
| "issues nothing while its clock is behind the last time it used" | README: "refuse to generate ids until a time that is after the last time" | Own words |
| "as large and poorly indexed by MySQL" | Flickr: "big, and they index badly in MySQL" | Own words |

The one marked quotation on the page, "can be one order of magnitude or
more", is unchanged.

## Fixes

No fix is required. Two optional ones, each no longer than what it replaces:

**O1** (claim 21). The source says "need to", and "must" is a formal keyword
in that standard. To keep the two apart, replace
`generators must decide what to do when it is moved back`
with
`generators need a plan for when it is moved back`

**O2** (claim 22). The Defence two lines below turns some of the 74 bits into
a counter, so they are not all random then. Replace
`a duplicate also needs the same 74 random bits`
with
`a duplicate also needs all 74 other bits equal`

## Housekeeping outside the page

**H1. The diff file is the wrong one.** `reviews/choose-ids/changes-after-round-1.diff`
holds another page's changes (see the top of this report). Replace it with a
real diff of this page and its picture, or remove it, before it is published
under this slug. Its headers also carry local file timestamps with a UTC
offset, which a regenerated file need not carry.

**H2. The notes still hold a figure taken from W20.** In
`research/choose-ids/written-sources.md` the access log now reads `could not
access` and the ruling stands at the top, but section 4, item 4 still states
W20's collision figure, and two later lines refer to its content. Round 1
asked for text taken from that source to go. The page uses none of it.

**H3. The notes list the Buildkite article at the first address.** The access
log row for that article still gives the address that only redirects. The
page and its ledger are right; the notes row should name the serving address
too.

## Ledger findings

1. **W20.** Not opened. Not cited on the page, in the ledger or in "Left
   out". No claim needs it: the collision figures are our arithmetic, "a good
   random source" rests on s6.9 of the standard, and the machine number that
   someone must assign rests on the Snowflake README.
2. **Buildkite.** The ledger names the address that was read, and I read the
   whole article there this round. The level `full text read` stands.
3. **Access levels.** The rows touched since round 1 match the research log.
   No row rests on `model memory` or `secondary summary`. No talk is implied
   to have been watched.
4. **Levels that may be raised.** None this round. I read nothing more fully
   than the ledger already records.
5. **The list of our own reasoning** is honest and complete for the changed
   text (claim 42).

## Link findings

Links in the changed text: the Buildkite article (twice) answers at the
linked address with the article named. The RFC, Spanner, CockroachDB, both
Seata posts, the Flickr post, the Snowflake README and the PostgreSQL
"Numeric Types" page all answered when downloaded for this check. Spanner
and CockroachDB redirect to documentation hosts of the same vendors and
still resolve. The three internal links and the picture file exist. Other
links were checked in round 1 and are unchanged.

## What I could not check, and why

- The true before-and-after of the page: the diff file is not this page's
  (H1). Scope was rebuilt from round 1's claim table.
- The source the notes call W20: ruled `could not access`. Not opened.
- The first Buildkite address: not requested, by ruling.
- The picture as rendered: read as source only.
- The byline of the second Seata post (claim 31): taken from round 1.
- Sources behind unchanged text: out of scope this round.
