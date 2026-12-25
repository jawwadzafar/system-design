# Fact-check 1: `choose-ids` (step 24, "What makes a good identifier?")

**Verdict: PASS**

Date: 2026-12-25. Page checked: `content/decisions/choose-ids.md` and its three
pictures in `content/assets/choose-ids/`.

No claim is `not supported`. Every number on the page was found in its source
or recomputed. Twelve fixes are listed (F1 to F12); none blocks the pass, but
four of them correct an overstatement or a blurred attribution and should not
be skipped:

1. The Seata post describes Seata's own older generator, not Twitter's, and
   its machine number came from the address only when none was configured
   (claims 58 and 61).
2. Spanner's page names version 1 UUIDs, not "time-leading ones" (claim 25).
3. CockroachDB's manual does not say "on every use" or "causes" (claim 31).
4. Buildkite chose one time-ordered UUID for new tables; it did not replace
   the pair everywhere (claim 40).

Nothing on the page or in its ledger rests on the source the notes call W20.
It was not opened in this check.

Counts by verdict (81 claims): supported 52; supported with a wording fix 10;
not supported 0; could not verify 1 (unimportant, fix offered); own inference
that holds 18 (one of them, claim 60, needs the hedge in F7); own inference
that does not hold 0.

## How sources were read

Every source in the ledger was downloaded again with one plain request under
the default client name and read as raw text (HTML through a text browser,
the slide deck through a text extractor). No summarising tool was used. The
robots file of each host was read first. One source picture was opened to
compare with ours: Seata's drawing of the original bit allocation.

Robots findings that matter:

- `buildkite.com`, the address the page links for the Buildkite article,
  carries content signals: yes to search and AI input, no to AI training. That
  is the same pattern as the host in the W20 ruling. The address answers with
  a redirect to `buildkite.engineering`, whose robots file allows everything.
  I made one header-only request to see the redirect and read the article
  from `buildkite.engineering` only. See "Ledger findings".
- The CockroachDB address redirects to the vendor's documentation host, whose
  file says yes to search, AI input and training.
- `dev.to` says yes to search and AI input and sets no value for training.
- Two hosts have no robots file (the raw-file host for the two READMEs, and
  the Basecamp blog). The conference host's robots address redirects to a
  not-found page.
- No other host has a rule against the paths used.

## Arithmetic, redone

| Sum on the page | Recomputed | Result |
|---|---|---|
| 2,147,483,647 ÷ 1,000 = about 2.15 million seconds | 2,147,484 | correct |
| 2.15 million ÷ 86,400 = about 25 days | 24.86 days | correct |
| At 10 a second, 100 times longer, about 6.8 years | 2,485.5 days = 6.80 years | correct |
| 8-byte counter stops near 9.2 × 10¹⁸ | 9.223 × 10¹⁸ | correct |
| 9.2 × 10¹² seconds ÷ 31.6 million = about 292,000 years | 291,139 from the figures shown; 291,879 from the unrounded count | see claim 44 |
| 2¹²² is about 5.3 × 10³⁶ | 5.317 × 10³⁶ | correct |
| 10¹⁸ ÷ (1.06 × 10³⁷) = about 10⁻¹⁹ | 9.40 × 10⁻²⁰, 1 in 1.06 × 10¹⁹ | correct |
| "1 in ten billion billion" | 10 × 10⁹ × 10⁹ = 10¹⁹ | correct |
| 20 min 40 s against 1 min 46 s, about 12 times | 1,240 ÷ 106 = 11.7 | correct |
| 375 against 290 seconds, about 1.3 times | 1.29 | correct |
| First 12 hexadecimal digits of a version 7 value are the time | 48 bits ÷ 4 = 12 | correct |
| Picture 2 is "drawn to scale" | every bar is 2.62 to 2.63 units per bit | correct |

The approximation n² ÷ (2 × the number possible) is the usual birthday bound
and matches the exact formula to eight digits at this size.

## Claims

"Fix" refers to the list under "Fixes". Sections of the UUID standard are
given as "s" and a number.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The verdict: counter first, time-ordered for several writers, random where the key range is split, a separate public identifier | Short answer, summary | own inference | Labelled in the list under Sources. Each part is sourced (claims 12 to 29) | none |
| 2 | The three "Before you read" statements | Before you read | supported | The three linked pages of this project say each one | none |
| 3 | Identifier, primary key, foreign key | In plain words | supported | MySQL "Clustered and Secondary Indexes"; Ambler section 2 | none |
| 4 | Natural key and surrogate key | In plain words | supported | Ambler: a natural key is made of attributes that already exist; a surrogate is "a key with no business meaning" | none |
| 5 | Four ways, and the names "count", "roll dice", "clock first, then dice" | In plain words | own inference | Labelled. No source read uses these names | none |
| 6 | A UUID is 128 bits, 16 bytes, written as 36 characters | In plain words | supported | Standard s4: "16 octets (128 bits)"; s6.13: text needs 288 bits, which is 36 bytes | none |
| 7 | RFC 9562 of 2024 defines numbered versions; 4 is random, 7 is time-ordered | In plain words | supported | Header dated May 2024, standards track; s5.4 and s5.7 | none |
| 8 | Picture 1: the four sample values and the note that the first 12 digits are the time | Picture 1 | own inference | Labelled. The two sample UUIDs carry the right version and variant digits. Neither appears in any source read | none |
| 9 | Ambler: a changed natural key reaches every table that refers to it; a surrogate confines the change to one table | First: made up | supported | Ambler section 2: every table using it as a foreign key must change; with a surrogate the change is "localized" to one table | none |
| 10 | A natural key carries meaning, and meaning changes | First: made up | supported | Ambler section 2: avoid keys with business meaning "because business meaning changes". The thought is his; he is credited in the next sentence. Note that Ambler himself says there is no clear winner and keeps natural keys for small lookup tables; the page's "Make it up" is ours and is labelled so | none |
| 11 | The standard: postal codes and licence numbers look fixed until an edge case arrives | First: made up | supported | s6.13, last paragraph. The page's sentence follows the source's shape; an optional rewording is O1 | O1 |
| 12 | Counter: the next whole number, 8 bytes | Table | supported | PostgreSQL "Numeric Types": `bigint` and `bigserial` are 8 bytes | none |
| 13 | Version 7: a millisecond timestamp, then random bits, 16 bytes | Table | supported | s5.7 | none |
| 14 | Version 4: 122 random bits | Table | supported | s5.4: "122 bits total" | none |
| 15 | The "Fits when" column | Table | own inference | Labelled as part of the verdict | none |
| 16 | In-order inserts land on the last few pages of the B-tree | Then: who makes it | supported | Leach: the index works on "a handful of pages near the end" | none |
| 17 | Flickr, 2010: per-table counters could not guarantee uniqueness across many MySQL databases | Then: who makes it | supported | Flickr, "Why?" | none |
| 18 | Any machine can make a random identifier, before the row is inserted | Then: who makes it | supported | s2.1: unique values "without requiring coordination". The Ellis slides list generation in the application before insert | none |
| 19 | Random values fall anywhere; more pages must stay in memory; pages end less full | Then: who makes it | supported | Leach, the version 4 bullet; s2.1 item 1. "Pages end less full" rests on the databases page of this project, as the sentence says | none |
| 20 | The standard: the gap "can be one order of magnitude or more" | Then: who makes it | supported | s6.11, exact words, in quotation marks | none |
| 21 | Time-ordered identifiers keep both properties | Then: who makes it | own inference | Labelled. Holds: s5.7 and s6.11 | none |
| 22 | Snowflake: Twitter's 2010 design, 8 bytes, a timestamp, a machine number someone must assign, a sequence within each millisecond | Then: who makes it | supported | README at the 2010 tag: under 64 bits; "configured machine id"; a sequence with protection against rollover in the same millisecond. "Someone must assign" is a fair gloss of "configured" | none |
| 23 | Picture 2 and caption: 122 and 6; 48, 74 and 6; 41, 10 and 12 | Picture 2 | supported | s5.4, s5.7 (4 version bits and 2 variant bits make 6); README. The Snowflake bar draws 63 bits; "half as long" is close enough | none |
| 24 | Spanner: do not lead a busy table's key with a value that only grows; every insert lands on one server | The advice reverses | supported | Spanner, best practice 1 and the paragraph before the example | none |
| 25 | Spanner "recommends version 4 UUIDs and advises against time-leading ones" | The advice reverses | supported with a wording fix | The page names version 1 only: "We don't recommend Version 1 UUIDs because they store the timestamp in the high order bits". The generalisation is ours | F1 |
| 26 | CockroachDB's manual: random UUIDs spread inserts across its machines | The advice reverses | supported | `SERIAL` page, introduction: UUIDs help "multiple nodes share the insert load" | none |
| 27 | A counter in an address reveals how many came before and invites guessing; Buildkite gives this as a reason | Then: what outsiders see | supported | Buildkite: UUIDs allow public use "without disclosing sensitive internal information and statistics" and are hard to guess. The count example is Asjes's (user number 42), credited in the ledger | none |
| 28 | A second, random identifier for anything public; Buildkite ran that way for years | Then: what outsiders see | supported | Buildkite, "Using dual identifiers"; the incident report says the same | none |
| 29 | OWASP: the permission check on every access is still essential | Then: what outsiders see | supported | Cheat sheet, "Identifier complexity": "access control checks are essential" | none |
| 30 | Picture 3, the two questions | Picture 3 | own inference | Labelled | none |
| 31 | CockroachDB: a true counter "needs coordination between machines on every use, and causes contention" | What it costs | supported with a wording fix | The manual says coordination is needed when clients use the sequence at once through different nodes, and that this "can cause contention" | F2 |
| 32 | In PostgreSQL and MySQL a number taken by a rolled-back transaction is not reused | What it costs | supported | PostgreSQL "Sequence Manipulation Functions", the caution; MySQL: "Such lost values are not reused" | none |
| 33 | Do not use the key where numbering must be unbroken | What it costs | supported | PostgreSQL says sequences cannot give "gapless" numbering. The ledger lists this as our own reasoning; it is in fact sourced. See O3 | O3 |
| 34 | In InnoDB every other index stores the primary key too | What it costs | supported | MySQL: each secondary index record "contains the primary key columns" | none |
| 35 | As text a UUID takes 36 bytes; the standard says to store the binary form where you can | What it costs | supported | s6.13, first paragraph | none |
| 36 | Flickr rejected UUIDs "as big keys that index badly", because index size decides whether indexes fit in memory | What it costs | supported with a wording fix | Flickr, "GUIDs?". True, but the phrase tracks the source's "big, and they index badly in MySQL" without marks, and drops "in MySQL" | F3 |
| 37 | Buildkite, 2023: the extra is marginal beside the rest of a row | What it costs | supported | Buildkite, "Alternatives considered and trade-offs" | none |
| 38 | A time-ordered identifier tells its age to the millisecond; PostgreSQL ships a function that extracts it | What it costs | supported | s5.7; PostgreSQL "UUID Functions", the extraction table. The manual adds that the value need not equal the exact creation time | none |
| 39 | Some customers' systems rejected version 7; Buildkite at first left the values marked as version 4 | What it costs | supported | Buildkite, "Experimenting with time-ordered UUIDv4" | none |
| 40 | "Buildkite later replaced its pair with one time-ordered UUID" | What it costs | supported with a wording fix | Buildkite: version 7 as primary key "for all new tables". The incident report says existing numeric keys stay "for some time" | F4 |
| 41 | A 4-byte counter stops at 2,147,483,647 | Rough numbers | supported | PostgreSQL types table | none |
| 42 | About 25 days at 1,000 inserts a second | Rough numbers | own inference | Labelled. Recomputed: 24.86 | none |
| 43 | About 6.8 years at 10 a second | Rough numbers | own inference | Labelled. Recomputed: 6.80 | none |
| 44 | About 292,000 years for 8 bytes at a million a second | Rough numbers | supported with a wording fix | Right from the unrounded count. A reader dividing the two figures printed on the page gets 291,000 | F5 |
| 45 | 2¹²² is about 5.3 × 10³⁶ | Rough numbers | own inference | Labelled. Recomputed | none |
| 46 | A billion version 4 identifiers: about 10⁻¹⁹, 1 in ten billion billion | Rough numbers | own inference | Labelled. Recomputed: 9.4 × 10⁻²⁰ | none |
| 47 | This assumes a good random source | Rough numbers | supported | s6.9 | none |
| 48 | Machytka, credativ, 2025: 50 million rows, empty table, one statement; 20 min 40 s against 1 min 46 s; one run, bulk load, hardware not stated | Rough numbers | supported | Article dated 5 December 2025, "Speed of Inserts": 20:39.840 and 01:46.343. One timing each is printed; the author calls it a "very basic naive benchmark". No hardware is given anywhere in the text | none |
| 49 | About 12 times | Rough numbers | own inference | Labelled. Recomputed: 11.7 | none |
| 50 | Schneider, 2024: a million rows into a 20-million-row table while querying it, one core, 2 GB; 375 against 290 seconds | Rough numbers | supported | Results table and set-up list. Two conditions are not on the page and need not be: the test was repeated three times on each of two servers, and version 7 came from a patch on a development branch | none |
| 51 | About 1.3 times | Rough numbers | own inference | Labelled. Recomputed: 1.29 | none |
| 52 | Basecamp: 9 November 2018, Basecamp 3 readable but not writable for almost five hours; the table recording almost every action hit 2,147,483,647; almost every other write blocked; the team was already widening it and misjudged the pace | The counter runs out | supported | Postmortem, paragraphs 1 to 3. The post calls the day a Thursday; the page rightly uses the date | none |
| 53 | Basecamp is "a project management product"; Buildkite "a build service"; OWASP "a web security project"; Flickr "a photo site" | Several | supported | Glosses, not in the cited texts. Each is fair and none carries a claim | none |
| 54 | Buildkite, July 2023: key already 8 bytes; a foreign key in another table still 4 bytes; newly connected agents could not be given jobs | The counter runs out | supported | Incident report, postmortem paragraph 1 | none |
| 55 | Buildkite added an alert at half the range and a test against new 4-byte identifier columns | The counter runs out | supported | Incident report, the three actions | none |
| 56 | 8 bytes for every column that stores a counter | The counter runs out | own inference | Labelled. The incident report describes auditing foreign keys | none |
| 57 | A generator built on the time of day can issue an identifier twice if the clock repeats; Snowflake refuses to issue until the clock passes the last time it used | The clock steps backwards | supported | README, "System Clock Dependency". The second half stays near the source's sentence; optional rewording O2 | O2 |
| 58 | "Apache Seata ... wrote in 2021 what that means: whatever needs identifiers is unavailable" | The clock steps backwards | supported with a wording fix | The post of 8 May 2021 describes Seata's own older generator, which did the same, and says its coordinator is then "in an unavailable state". It is not a comment on Twitter's service | F6 |
| 59 | Remember the last timestamp; wait, fail, or reuse it and advance a counter; the standard allows the last | The clock steps backwards | supported | s6.1 "Reliability" and "Error Handling"; s6.2: the application "MAY reuse the previous timestamp" | none |
| 60 | Two generators with one machine number "both issue the same identifiers in the same millisecond" | Two generators | own inference | Holds only when both are active in that millisecond with the same sequence value. Not in the list of our reasoning. Say "can" | F7 |
| 61 | Seata's generator "took the machine number from the low 10 bits of the host's network address"; users occasionally got duplicates | Two generators | supported with a wording fix | The post: only "when the user did not manually specify a node ID", and from the IPv4 address. "Network address" is ambiguous here, because the fix takes the low 10 bits of the network card's hardware address | F8 |
| 62 | Assign machine numbers from something unique and check at start-up; version 7 needs none | Two generators | supported | Sonyflake README: a hook that "validates the uniqueness of a machine ID", and no instance is created if it fails. The version 7 half is ours and labelled | none |
| 63 | The standard: do not assume UUIDs are hard to guess; possession must never grant access | An identifier as a secret | supported | s8, first paragraph | none |
| 64 | Ellis slides, 2025: three tables; about 27 thousand buffers through the ordered index; about 9.55 million for each of the other two; no row count or hardware stated | Going deeper | supported | Slides "UUID Performance - Buffers": 27,346; 9,545,782; 9,551,903. Table sizes are given, row counts and hardware are not. "In order" and "at random" are read from the table names and the bullet on random allocation | none |
| 65 | The harm comes from randomness, not from the UUID type | Going deeper | own inference | Our reading of the slides' figures. It holds for buffers touched. It is not in the list of our reasoning. See O3 | O3 |
| 66 | Buildkite calls insert performance comparable | Going deeper | supported | Buildkite, "Improving how UUIDs work". A statement, not a measurement, which is how the page gives it | none |
| 67 | Schneider timed both at 290 seconds, could not separate them, and suspects more memory pressure would | Going deeper | supported | Introduction: version 7 "basically matched bigint"; he suspects more "cache pressure" would show the gap | none |
| 68 | Version 7 may use random bits as a counter; a step of one is guessable; the standard suggests a random step, and version 4 where security is involved | Going deeper | supported | s5.7; s6.2 method 2; s8 last paragraph | none |
| 69 | Seata moved the machine number ahead of the timestamp; each machine's identifiers still rise; "the authors argue" at most 1,024 append places; no global time order | Going deeper | supported with a wording fix | Both Seata posts. Each is signed by one contributor, so "author" | F9 |
| 70 | Flickr ran two ticket servers, one odd and one even, so neither was a single point of failure | Going deeper | supported | Flickr, "SPOFs" | none |
| 71 | "The two sides drift a few hundred thousand apart" | Going deeper | supported with a wording fix | Flickr hedges and dates it: "I think we have a few hundred thousand more ... at the moment". "The sides ... drift" is also the source's phrase | F10 |
| 72 | Self-check 1 | Check yourself | own inference | Restates the verdict | none |
| 73 | Self-check 2, the inspectors' tablets | Check yourself | own inference | Labelled. Holds. No source read has this scenario | none |
| 74 | Self-check 3, twelve machines and one hot | Check yourself | own inference | Labelled. Holds: it is the mechanism of claim 24 with our own numbers. No named incident lies behind it | none |
| 75 | RFC 9562 sections 2.1 and 6 are "about 10 pages" | Read next | supported with a wording fix | The two sections are about 800 lines of the text file, about 14 pages at the usual 58 lines | F11 |
| 76 | Basecamp about 5 minutes; Buildkite "the page says 7 minutes"; Flickr about 5 minutes | Read next | supported | Buildkite's page prints "7 min read". The others are estimates and are labelled so | none |
| 77 | No talk on this subject with a transcript was found; no video watched, no book read; one talk read as slides only | Read next, Sources | supported | Matches the talks log. One other talk's transcript was read in part and a second deck was read, but neither is used on the page | none |
| 78 | Ledger access levels and "used for" entries, 23 rows | Sources | supported | Each matches the research log. One address finding below | F12 |
| 79 | The "Our own reasoning" list | Sources | supported | Every item is in fact ours or is harmlessly over-claimed (claim 33). Two inferences are missing from it (claims 60 and 65) | O3 |
| 80 | "Left out": unreachable sources, the searches that found nothing, the log-volume figure withheld | Sources | supported | Matches the research logs. Buildkite ties its 50% to "several other changes over a 6 week period" | none |
| 81 | "The sample identifiers were generated for this page" | Sources | could not verify | They match no source value. The time inside the version 7 sample decodes to 14 March 2026, not to the day the page was written, so I cannot confirm how it was made. Unimportant | O4 |

## Fixes

Each replacement is no longer than the text it replaces.

**F1** (claim 25). Replace
`It recommends version 4 UUIDs and advises against time-leading ones.`
with
`It recommends version 4 UUIDs, not version 1, which leads with time.`
In the ledger row for Spanner, replace `not time-leading UUIDs` with
`not version 1 UUIDs`.

**F2** (claim 31). Replace
`CockroachDB's manual says a true counter there needs coordination between machines on every use, and causes contention.`
with
`CockroachDB's manual says a true counter there needs coordination between machines, and can cause contention.`

**F3** (claim 36). Replace
`as big keys that index badly, because`
with
`as large and poorly indexed by MySQL:`

**F4** (claim 40). Replace
`Buildkite later replaced its pair with one time-ordered UUID.`
with
`For new tables, Buildkite later chose one time-ordered UUID.`
In the ledger row for the Buildkite article, replace `and replacing the pair`
with `and one for new tables`.

**F5** (claim 44). Replace `about 292,000 years` with `about 290,000 years`.

**F6** (claim 58). Replace
`Apache Seata, an open-source project, wrote in 2021 what that means: whatever needs identifiers is unavailable until the clock catches up.`
with
`Apache Seata, an open-source project, wrote in 2021 that its generator did the same, and its service was down until the clock caught up.`

**F7** (claim 60). Replace
`Then both issue the same identifiers in the same millisecond.`
with
`Then both can issue the same identifier in one millisecond.`

**F8** (claim 61). Replace
`its generator took the machine number from the low 10 bits of the host's network address, and users occasionally got two instances with the same number.`
with
`left unset, the machine number came from the low 10 bits of the host's IP address, and users occasionally got two instances with the same number.`

**F9** (claim 69). Replace `the authors argue` with `the author argues`.

**F10** (claim 71). Replace
`The two sides drift a few hundred thousand apart, so order is rough.`
with
`In 2010 they were a few hundred thousand apart, so order is rough.`

**F11** (claim 75). Replace `(about 10 pages)` with `(about 14 pages)`.

**F12** (claim 78). In "Read or watch next" and in the ledger, replace
`https://buildkite.com/resources/blog/goodbye-integers-hello-uuids/`
with
`https://buildkite.engineering/goodbye-integers-hello-uuids/`
That is the address the text was read from. See "Ledger findings".

Optional, for closeness to a source's wording or for the list of our
reasoning:

**O1** (claim 11). Replace
`The UUID standard says postal codes and licence numbers look unique and fixed until an edge case arrives.`
with
`The UUID standard warns that postal codes and licence numbers seem permanent, yet some have to change.`

**O2** (claim 57). Replace
`Twitter's Snowflake refuses to issue any until the clock passes the last time it used.`
with
`Twitter's Snowflake issues nothing while its clock is behind the last time it used.`

**O3** (claims 33, 65, 79). In the list of our reasoning, replace
`- Not using a counter where numbering must be unbroken.`
with
`- Reading the three-table slides as blaming randomness.`
The first is the PostgreSQL manual's point, not ours. The second is ours and
is missing. Claim 60 is covered once F7 adds "can".

**O4** (claim 81). Replace
`The sample identifiers were generated for this page.`
with
`The sample identifiers are ours, found in no source.`

## Wording that follows a source closely

Checked sentence by sentence against the passages read. Four runs follow a
source's wording or sentence shape without quotation marks:

| Page | Source | Action |
|---|---|---|
| "big keys that index badly" | Flickr: "GUIDs are big, and they index badly in MySQL" | F3 |
| "The two sides drift" | Flickr: "The sides do drift a bit out of sync" | F10 |
| "refuses to issue any until the clock passes the last time it used" | Snowflake README: "refuse to generate ids until a time that is after the last time we generated an id" | O2, optional. A plain fact with few other ways to say it |
| "look unique and fixed until an edge case arrives" | Standard s6.13: "seem unique and unchanging", then "edge cases where they need to change" | O1, optional. Attributed, and reworded, but the shape is the source's |

Two short echoes are acceptable as they stand: "meaning changes" (Ambler,
credited in the next sentence) and "possession of one grant access" (the
standard, attributed in the same sentence). The one marked quotation, "can be
one order of magnitude or more", is exact and seven words long.

## Pictures, examples and scenarios against the sources

- **Picture 1, four ways.** Ours. The parcel reference, the counter value and
  both sample UUIDs appear in none of the texts read. The standard's test
  values, the PostgreSQL manual's examples, and the sample values in the
  credativ, Asjes and Ellis texts are all different.
- **Picture 2, inside each identifier.** Ours in form. The standard draws each
  layout as a 32-column grid of bit positions with named fields, and the
  Buildkite article reprints that grid. Seata's picture, which I opened, is a
  row of zeros in four colours with a legend. Ours is three proportional bars
  with the six fixed bits gathered at the right, and it says so on the
  drawing. Field widths are facts and the caption credits them. I could not
  see the drawing in Twitter's own announcement, which the notes record as
  unreachable, so I cannot compare with that one; a bar cut into time,
  machine and sequence is the common way to draw this layout and ours adds
  the scale and the comparison with two UUIDs.
- **Picture 3, the decision.** Ours. No source read has a decision drawing.
- **Parcel tracker and "Rough numbers".** Ours. No source read works these
  sums. The credativ article quotes a different rule of thumb for collisions;
  the page does not use it.
- **Self-check 2 (tablets with no connection).** Ours. Nothing like it in the
  sources.
- **Self-check 3 (twelve machines, one at full load).** Ours. It is the
  general mechanism Spanner's page describes, including slow inserts on the
  hot server, but Spanner's example is an access-log table keyed by a
  timestamp, with no machine counts. It is not an incident retold with the
  name removed. The two incidents on the page, Basecamp and Buildkite, are
  told under their own names from first-party reports.
- **Charts.** The page reproduces no chart. The charts in the credativ,
  Schneider and Leach articles and one chart in the slides were not seen, and
  nothing on the page depends on them.

## Ledger findings

1. **W20.** Not opened. The page and its ledger do not cite it, and no claim
   needs it: the machine number that "someone must assign" rests on the
   Snowflake README, the collision figure is our arithmetic, and "a good
   random source" rests on the standard. One thing to tidy in the notes, not
   on the page: the access log in `research/choose-ids/written-sources.md`
   still records W20 as `partial read`, and sections 2.4, 2.6, 2.7 and 3 still
   carry findings taken from it. Under `docs/sources.md` the row should read
   `could not access` and the text taken from it should go.
2. **The Buildkite article's address.** The ledger and the reading list give
   an address on `buildkite.com`. That host's robots file says no to AI
   training and yes to AI input, the same pattern as W20's host. The address
   only redirects; the article is served by `buildkite.engineering`, whose
   file allows everything, and the article says there that it first appeared
   on the company blog. The notes record the redirect but list only the
   second host under robots. The ledger should name the copy that was read
   (F12). Whether the first host's signal matters for a bare redirect is for
   the orchestrator or owner to rule; if it is ruled a refusal, claims 27,
   28, 37, 39, 40 and 66 lose their source, and 28 keeps only the incident
   report's one sentence.
3. **Access levels.** All 23 rows match the research log. No row rests on
   `model memory` or `secondary summary`. The one talk is marked `slides
   read`, and the page says no video was watched.
4. **Levels that may be raised (fact checker, round 1).** I read the second
   Seata post in full, including the closing section on deleted rows, and saw
   the first post's drawing of the original bit allocation. I read the
   standard's test values for versions 4 and 7 in Appendix A, for the picture
   comparison only.
5. **The Spanner row** says "not time-leading UUIDs"; see F1.
6. **The Seata rows** say "Apache Seata project blog", which is where the
   posts now live. The posts are from 2021 and each is signed by one
   contributor.
7. **The list of our own reasoning** is honest. One item is sourced after all
   (claim 33) and two inferences are missing (claims 60 and 65); see O3.

## Link findings

All 23 ledger links and the 4 reading-list links answered with the page they
name. Three redirect and still resolve: the Buildkite article (see above),
the CockroachDB page (to the vendor's documentation host), and the Asjes
article (to another account's path on the same site, same title and author).
The Buildkite incident link moves to the `www` form of the same host. The
three internal links and the three picture files exist.

## What I could not check, and why

- The source the notes call W20: ruled `could not access`. Not opened.
- Twitter's announcement of Snowflake and its drawing: recorded as refused in
  the notes. Not retried.
- The charts in three articles and one slide: pictures were not extracted.
  Nothing on the page depends on them.
- The talk behind the Ellis slides: only the slides were read, as the ledger
  says. The reading of two tables as "in order" and "at random" rests on
  their names.
- How the sample identifiers were made (claim 81).
- Our three pictures as rendered: no renderer was available, so they were
  read as source, and the bar widths were checked by arithmetic.
