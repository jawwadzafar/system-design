# Fact check: fan-out, round 1

**Verdict: PASS**, with wording and ledger fixes to make (2026-12-26).

No claim is contradicted by its source and every link resolves. Sources were
opened again: Feeding Frenzy (sections 1 to 3 and part of 5), Jaz, Meta,
Mastodon scaling page, the Threads transcript (relevant passages), Orthanc, and
the X README that the ledger mentions.

Key: S = supported; W = supported with a wording fix; OI = own inference.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Build at read until too slow or costly, then ahead for frequent readers | Summary, short answer | OI | Listed as "starting with pull". Consistent with FF 3.2 | |
| 2 | Pays when reads outnumber posts; poor for rare readers and huge authors; mix | Short answer | S | FF 1 and 3.2; Jaz, "Stacking Latencies" | |
| 3 | Check permission at read time | Short answer, picture | OI | Listed | |
| 4 | Definitions of feed, push, pull, fan-out | In plain words | S | FF 1, the two strategies | |
| 5 | Push and pull picture, alt text, caption | Picture | S | Same. Not rendered (see below) | |
| 6 | Inserts and lookups per second formulas | Count both sides | OI | Arithmetic holds | |
| 7 | With equal posting, followers per post equals follows per reader, so inserts/lookups = posts/reads | Count both sides | OI | Holds across the whole set of accounts. Listed | |
| 8 | "Someone who reads twenty times for each post" makes pull do 20 times the work | Count both sides | W | The identity is about system totals, not one person. A person's own reads and posts do not give this ratio | "If there are twenty reads for each post across the system, pull does twenty times as many operations" |
| 9 | Insert and lookup cost differently | Count both sides | S | FF 3.2, separate push cost H and pull cost L | |
| 10 | One call can fetch many authors' lists | Count both sides | OI | Sound. FF says something else (many events from one producer per call). Not in the own-reasoning list | Add to the list |
| 11 | Pull while sources are few; one query; suits rarely opened feeds and changing rules. Push when reads are frequent and merging too slow | Which one | OI | Only partly covered by "starting with pull" | Add to the list |
| 12 | FF compares reader's look rate with the author's post rate, weighted by cost; per pair without time interleaving, once per reader for strict newest-first | Which one | W | Lemma 1 (per-producer coherency): reader rate / that author's rate >= H/L. Lemma 2 and Theorem 2 (global coherency): reader rate / **the summed rate of all authors the reader follows**. The sentence gives the first condition for both cases | Say that for newest-first, the look rate is compared with how often all the followed authors post, taken together |
| 13 | A simpler mix by follower count, sized in the news feed case | Which one | W | The case does size it (100,000 followers), and then **picks pull over it**. A reader may think the case chose the mix | "sized, and compared with pull, in ..." |
| 14 | No count found that transfers | Which one | S | Research note; none in the sources opened | |
| 15 | Meta 2015: feed service asks in-memory servers of recent actions at request time | Which one | S | Meta, "Multifeed Building Blocks" (Aggregator, Leaf) | |
| 16 | Decision picture, its alt text, title and description | Picture | OI | Listed. Matches the prose. The reader test is worded neutrally, so it fits both FF cases | |
| 17 | Stored list is a past copy; store ids; check at read; removal jobs not the only guard | Either way | OI | Listed. Jaz also stores references and hydrates | |
| 18 | Cache delay bounds how long a removed item shows; screen and e-mail text not recalled | Either way | OI | Cache delay is listed. Holds only if the cache entry expires or is invalidated (the case adds local copies on top) | |
| 19 | Push costs: a write per follower, storage, trimming | Costs | S | Jaz, "Timeline Fanout" | |
| 20 | FF: newer items replace pushed ones before a rare visitor sees them | Costs | S | FF 1: wasteful to store events superseded before the consumer logs in | |
| 21 | Delay; new follow shows nothing old; lost list rebuilt | Costs | OI | Sound, not listed | Add to the list |
| 22 | Pull costs: gather while waiting; more follows cost more; slowest shard | Costs | OI | Sound, not listed | Add to the list |
| 23 | Meta found merging CPU-heavy and index memory-heavy, moved them apart in 2015 | Costs | W | The source says this of the aggregator, which also ranks and filters, not of merging alone | "the servers that gather, rank and filter" |
| 24 | A mix has two code paths, a rule, and a de-duplicating merge | Costs | OI | Not listed | Add to the list |
| 25 | 11.6 posts/s, 231 reads/s, 2,300 inserts/s, 46,000 lookups/s | Rough numbers | OI | Redone: 11.57, 231.5, 2,315, 46,296 | |
| 26 | 1,000,000 inserts = 5,000 posts; 7,700 spare; about 130 s | Rough numbers | OI | Redone: 129.9 s | |
| 27 | 8.3 million backlog, about 18 minutes | Rough numbers | OI | Redone: 8.28 million, 17.9 min | |
| 28 | Jaz 2025, Bluesky: write averages about 600 µs, slowest 1 in 100 reached 15 ms | Rough numbers | W | "Stacking Latencies": P99 "can be as high as 15 milliseconds". Measured before the fix the post describes | "could be as high as 15 ms, before the change described below" |
| 29 | Over a million timeline writes a second at busy times | Rough numbers | S | Jaz, "Aside on Caching" | |
| 30 | Big author's post is slow; slow writes stack because pages go in order | One author floods | S | Jaz: a 10,000-follower page finishes before the next is fetched | |
| 31 | Age of oldest job; split, own queue, pull; separate queues need spare workers and store | One author floods | OI | Listed. Mastodon: a full first queue delays later ones; separate processes run in parallel | |
| 32 | Heavy followers make their list busy and slow others on the shard | Hurts neighbours | S | Jaz, "Hot Shards in Your Area" | |
| 33 | Bluesky drops writes, more the further past a follow limit | Hurts neighbours | S | Jaz, "Lossy Timelines", loss factor | |
| 34 | Slowest 1 in 100 full fan-outs for large accounts: 5-10 min to under 10 s | Hurts neighbours | S | Jaz, "Results" | |
| 35 | Meta: a heavy read could destabilise the index beside it, failures spreading | Hurts neighbours | S | Meta, "Reliability": a large enough spike, leaf unstable, cascade within a replica | |
| 36 | Cap follows; limit what one read gathers | Hurts neighbours | OI | Listed | |
| 37 | Job stops halfway; sets, saved progress, repeat pages | Stops halfway | OI | Listed, holds | |
| 38 | The code, and "it leaves out follows and privacy" | Stops halfway | W | Run: a double delivery gives one entry. It also leaves out the saved progress that the sentence above asks for | "It leaves out saved progress, follows and privacy" |
| 39 | A late job can insert after removal has finished, so check in read | Stops halfway | OI | Holds | |
| 40 | Sort by creation id or time; a late item can land below the scroll point | Out of order | OI | Listed. The linked case treats this | |
| 41 | Orthanc 2025: long read, log filled disk, stopped ingesting and serving | Backlog | S | "The failure" | |
| 42 | About 8 h behind once repaired, about 6 h to catch up, little spare capacity | Backlog | S | "The recovery" and "The background" | |
| 43 | Keep headroom; decide what to drop | Backlog | OI | Author makes the headroom point; dropping is not listed | |
| 44 | Malkani, Threads: copying follows built a backlog of, he thought, tens of millions | Backlog | W | Transcript: true, but he says that backlog was from the **limited** operation and, with some handholding, **worked just fine**. Placed under "A backlog you cannot clear" and "can flood you", it reads as the failure | Say the system got through that one; the trouble was the other path |
| 45 | Following not-yet-joined famous people was unbounded; path redesigned | Backlog | S | Same: the unbounded job came when such a person signed up; team raced to redesign it, and also worked the backlog by hand | |
| 46 | Paper's rule has no follower count; one reader against one author | Going deeper | W | True of Lemma 1 only. Under Lemma 2 it is one reader against all followed authors together. No follower count in either | Add "when authors may be mixed out of time order", or name both |
| 47 | Threshold moves, returning readers, gap on switching | Going deeper | OI | Listed, holds | |
| 48 | Lossy drop is a product choice; inboxes must not lose items | Going deeper | OI | Listed; Jaz presents it as a trade | |
| 49 | Ids against whole posts | Going deeper | OI | Under "storing ids" | |
| 50 | Posts and follows are the truth, lists derived; read/dismissed state kept apart | Going deeper | OI | Only the second half is listed | Add the first half |
| 51 | Check yourself 1 | Self-check | OI | Matches the page | |
| 52 | 400 followers, 10 million inserts, about 1,430 reads, 29,000 lookups | Self-check 2 | W | Redone: 25,000 x 400; 10,000/7 = 1,429; x 20 = 28,571. 400 is an average, and the last figures are per day | "on average, 400"; "29,000 lookups a day" |
| 53 | Deleted post reappears from a late job | Self-check 3 | OI | Holds as one cause; the read check is the stated cure | |
| 54 | Reading times and descriptions of the three picks | Read or watch next | W | Jaz's page shows 8 min. FF "about 30 minutes" here, but "45 minutes or more" in the news feed case; both are estimates | Make them agree |
| 55 | Ledger: news feed case cites X checking visibility per request | Sources | S | X README: visibility filtering asked per post and viewer, uses blocks, mutes, protected, suspended, deactivated | |

## Count

| Verdict | Claims |
|---|---|
| supported | 18 |
| supported with a wording fix | 10 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 27 |

## Fixes that matter most

1. **#12 and #46, Feeding Frenzy's condition.** For a strictly newest-first
   feed the comparison is with all followed authors' posting together, not
   "the author".
2. **#44, Threads.** Say that the tens-of-millions backlog was worked through;
   without that the source is bent towards the section's point.
3. **The "Our own reasoning" list** is incomplete (#10, 11, 21, 22, 24, 43,
   50). Add them, or widen it to say that anything in "When to choose what",
   "What it costs" and "How it fails" not credited to a source is ours.
4. **#8, #13, #23, #28, #38, #52, #54**, as in the table.

## Ledger findings

- Access levels match the research log. Nothing rests on memory or a secondary
  summary. The secondary account of the Twitter talk is not used. No talk is
  implied to have been watched.
- The Feeding Frenzy row is right as `partial read`. In this check, sections 1
  to 3 and part of the evaluation were read in the source text.
- The own-reasoning list is incomplete (fix 3).
- The X account is mentioned through the news feed page and has no row here.
  That is clear as written.

## Link findings

- All six external links returned 200 and match their titles. All internal
  links and both images exist.

## Honesty rules

- No copied passages or figures seen. Made-up inputs are marked "Suppose".
  Source numbers carry their system and year (but see #28). The incident used
  is first-party.

## Note for the research file (not on the page)

- `research/fan-out/written-sources.md` has the paper's percentages wrong. The
  paper says push-all is 47% higher than **pull-all** at a high event rate, and
  pull-all 23% higher than push-all at a high query rate. The page uses neither.

## Not checked

- The pictures were checked from their SVG source only; no renderer is
  installed here, so overlap and dark-mode appearance were not seen.
- No video was watched.
