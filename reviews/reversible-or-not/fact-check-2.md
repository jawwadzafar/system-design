# Fact check: reversible-or-not, round 2

**Verdict: FAIL**

One claim is `not supported`, and it is new in this revision: the page says
that copying the records already stored is "our addition" to dual writes,
and the ledger lists it under reasoning "not taken from a source". Stripe's
post, which the page cites for dual writes, describes that step and names
it (backfill). The fix is one clause on the page and two ledger cells.

The round 1 failure (claim 56) is resolved. Every round 1 wording fix was
applied as worded. No trace of the cut AWS, Nygard or Netflix read-next
uses remains.

Checked on 2026-12-24. Scope: only the text changed by
`reviews/reversible-or-not/changes-after-round-1.diff`, in the page and the
two SVG files. Unchanged text was not checked again.

## Counts

| Verdict | Count |
|---|---|
| supported | 23 |
| supported with a wording fix | 1 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 3 |
| Total | 28 |

Two of the three own inferences are labelled and hold. One holds but is not
in the ledger (row 25).

## How sources were opened

Seven pages were downloaded again on 2026-12-24 with an ordinary request and
converted to plain text with `w3m`: GitHub's four pages on the ID change,
Stripe's "Online migrations at scale", Wirfs-Brock's post and Atwood's
post. All seven answered with HTTP 200. Nothing refused a request. The
round 1 report was used only to find passages.

## Claims

Numbers in brackets are the round 1 claim numbers.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | [56] GitHub says IDs are not meant to be decoded, yet its guide warns clients that decode them to learn an object's type, or that stored them, that they must change | How it fails | supported | First post: "Object identifiers will continue to be opaque strings and should not be decoded." Guide: "You only need to follow the migration steps if you store references to GraphQL global node IDs"; "if you currently decode the legacy IDs to extract type information (for example, if you use the first two characters of PR_kwDOAHz1OX4uYAah to determine if the object is a pull request), your service will break... You should migrate your service to treat these IDs as opaque strings." The sentence now reports a warning, and says nothing about what clients did or how many | None |
| 2 | [8] "put most decisions through the slow process" | In plain words | supported | Applied as worded | None |
| 3 | [16] "making most decisions with about 70%" | How much care | supported | Applied as worded | None |
| 4 | [27] "can set the pattern for the next" | When to wait | supported | Applied. Wirfs-Brock: "may inadvertently dictate the preferred style for implementing future stories" | None |
| 5 | [32] "without a code change" | What it costs | supported | Applied as worded | None |
| 6 | [34] "if you correct course well, being wrong may cost less than you think" | What it costs | supported | Applied as worded | None |
| 7 | [37] "Almost 100 ÷ 6 is about 16 a year" | Rough numbers | supported | Applied as worded | None |
| 8 | [45a] Caption: months run from the announcement; the plan's nine months had no start date | Rough numbers | supported | Applied. First post: three phases, each "The expected duration of this phase is 3 months"; "Overall, the whole process should take 9 months". No start date is given | None |
| 9 | [45b] SVG description: "has taken several times longer than planned, and is not finished" | github-id-months.svg | supported | Applied as worded. The guide still says today: "currently supports two types of global node ID formats" | None |
| 10 | [51] "a known problem among users of its framework"; "the framework's default had moved" | How it fails | supported | Applied as worded | None |
| 11 | [52] "Our reading: on any earlier day the change was cheap." | How it fails | supported | Applied, and now also listed in the ledger. The label is in place | None |
| 12 | [54] "then an engineer at Google" | How it fails | supported | Applied as worded | None |
| 13 | [58] "In a 2023 account, GitHub describes upgrading" | How it fails | supported | Applied as worded | None |
| 14 | [60] "On a few clusters used by several kinds of client, that feed broke within hours, shortening the time GitHub had to go back. It never needed to after a break." | How it fails | supported | Applied as worded. The heading now reads "can close", which matches | None |
| 15 | [66] Atwood: early decisions thrown away, "and, quoting Jeremy Miller, you know most at the end" | Going deeper | supported | Applied. Atwood: "often result in work that has to be thrown away"; the quoted passage: "that is the point at which you have the most information" | None |
| 16 | [68] "several users" | Going deeper | supported | Applied as worded | None |
| 17 | [76] "How Stripe kept every old version of its API working for six years" | Read or watch next | supported | Applied as worded | None |
| 18 | [78, 80] The 2015 letter "on an investor-relations file host"; row says "(q4cdn.com), not an Amazon address"; door image removed from "Our own reasoning" | Sources | supported | All three applied as worded | None |
| 19 | [46, 47] The AWS paragraph and its ledger row are cut | Rough numbers, Sources | supported | Searched the page and all three SVG files for AWS, Amazon Web Services, EC2, EBS and "32 months": no match. The only Amazon mentions left are Bezos's letters | None |
| 20 | "Nobody recorded why" is cut, and the Nygard row no longer lists "accepting or changing blindly" | How it fails, Sources | supported | The row now reads "The decision record", which is the one use left (step 3 of "how much care") | None |
| 21 | The Netflix read-next pick is cut; "Reading times are our estimates" | Read or watch next, Sources | supported | The Rangarajan ledger row stays, correctly: all three of its listed uses are still in "Going deeper". No other row lists a use that was cut | None |
| 22 | GitHub row: "GitHub's warning to clients that decode or store IDs" | Sources | supported | Applied as worded. Matches row 1 | None |
| 23 | "Forced, it was an outage." | How it fails | supported | New sentence. Basecamp: "stuck in read-only mode for almost five hours" | None |
| 24 | The first row has a limit: code you deploy is cheap to change only while little else rests on it; a framework, a language or the way services share code is used by most of your files, so treat it as the second row | When to choose what | own inference | Labelled on the page ("by our reasoning") and in the ledger. The reasoning holds, and agrees with the page's own report that Rangarajan treats coupling through shared libraries as a one-way decision | None |
| 25 | "Build a way back" split in two: versions and a trial reversal are put in place when you decide; an interface in front and old-and-new side by side are how the reversal is carried out later | Build a way back | own inference | The sorting is the project's. It holds: Stripe pins an account at its first request; Fowler's prototype is made ahead of the change; branch by abstraction and parallel change are described as ways to make a change. It is not in "Our own reasoning" | Ledger only: see ledger finding 2 |
| 26 | "The records already stored must be copied across too; that step is our addition." | Build a way back, Sources | not supported | Stripe, "Online migrations at scale", Part 1: "The first step is to start duplicating new information so that it's written to both stores. We'll then backfill missing data to the new store so the two stores hold identical information." Later: "We need to backfill existing subscriptions to the new Subscriptions table." The step is Stripe's, in the part of the post the ledger records as read. The page's own "Rough numbers" quotes Stripe on how long this copying takes | Replace "The records already stored must be copied across too; that step is our addition." with "The records already stored must be copied across too; Stripe calls that step a backfill." Then apply ledger finding 1 |
| 27 | Wait if you will know more by a set date, nobody is blocked, and nothing is being built on the gap | Short answer, When to wait, two-questions.svg, alt text | own inference | Labelled ("Our reading") and in the ledger. The four places now use the same three conditions in the same words. The reasoning holds | None on the page |
| 28 | Ledger: "The three conditions for waiting as one test (each comes from Wirfs-Brock or the quoted definition)" | Sources | supported with a wording fix | Round 1 wrote this for a list that began "no option closes", which came from the quoted definition. That condition is gone. All three now come from Wirfs-Brock: "Deferring decisions until you know more is OK, too"; "Delaying decisions may put others in a bind"; one story setting the style for the next. The set date is in no source | Replace "(each comes from Wirfs-Brock or the quoted definition)" with "(each comes from Wirfs-Brock; the set date is ours)" |

## Ledger findings

The ledger no longer lists any use that was cut. Round 1's five ledger
corrections were all applied. Three corrections remain.

1. **Copying stored records (row 26).** In "Our own reasoning", replace
   "That code much of your own system rests on belongs in the second row,
   and that dual writes also needs the stored records copied." with "That
   code much of your own system rests on belongs in the second row." In the
   Jacqueline Xu row, replace "dual writes;" with "dual writes and the
   backfill of existing records;".
2. **The split of the four methods (row 25).** Add to "Our own reasoning":
   "The split of the four ways back into those put in place at the decision
   and those used at the reversal."
3. **Waiting conditions (row 28).** Apply the replacement in row 28.

Access levels were not changed by the revision and were not checked again.
Nothing new rests on `model memory` or a `secondary summary`. With the
Netflix read-next pick gone, no line on the page invites the reader to a
video, and "We watched no video" still stands.

Reading beyond the log, on this checker's reading of 2026-12-24: GitHub's
migration guide in full (it is one short page), and Stripe's migrations
post from the four-step list through the "Backfilling" passage of part 1.
The second is inside the range the log already records.

## Link findings

The seven addresses opened returned HTTP 200 and are the pages the ledger
says they are. The Stripe link redirects to a regional path of the same
site; the GitHub blog links redirect to `blog.github.com`. The link to the
Netflix talk is now only in the ledger and was not opened again. No other
link was added or changed by the revision.

## Honesty rules

- **Copied text.** The revision adds no quotation.
- **Figures.** Only the text of two SVG files changed. Both agree with the
  page and the alt text.
- **Numbers.** None added. One paragraph of numbers (AWS, 32 months) was
  removed whole.
- **Incidents.** Unchanged, first-party.

## What could not be checked

- Sentences removed without replacement were not traced further ("Engineers
  have since borrowed the terms", "Choose which", "Bezos's own 70% advice
  depends on being good at correcting course", "Fowler's methods add the
  abstraction when the change is made"). Nothing left on the page depends
  on them.
- Unchanged text, by instruction.

## Fixes that matter most

1. Row 26: the step that copies existing records is Stripe's, not ours.
   Replace the clause and correct the two ledger cells (ledger finding 1).
2. Row 25: add the split of the four methods to "Our own reasoning".
3. Row 28: the waiting conditions all come from Wirfs-Brock now; the set
   date is ours.
