# Fact check: reversible-or-not, round 1

**Verdict: FAIL**

One claim is `not supported`: that some of GitHub's clients decoded its IDs
and many had stored them (claim 56). GitHub's pages warn clients that do
these things; they do not say that any did, or how many. The fix is one
sentence and one ledger cell. Eighteen wording fixes follow. Every link
resolves. The month counts in the GitHub chart are right.

Checked on 2026-12-24. Page: `content/decisions/reversible-or-not.md` as
drafted, with the three SVG files in `content/assets/reversible-or-not/`.

## Counts

| Verdict | Count |
|---|---|
| supported | 48 |
| supported with a wording fix | 18 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 14 |
| Total | 81 |

Thirteen of the 14 own inferences are labelled and hold. One is not
labelled (claim 52). One part of claim 78 could not be verified; it is
counted under its wording fix.

## How sources were opened

Every source in the ledger was downloaded again on 2026-12-24 with an
ordinary request and converted to plain text (`pdftotext`, `w3m`). All 25
addresses answered with HTTP 200. The research notes were used only to find
passages. One further page was tried and refused: Amazon's investor-relations
index returned HTTP 403 and was not retried (see claim 78). One web search
was run for a descriptor that no listed source carries (claim 29).

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Few are; sort by what undoing would change; costly ones get reasons, a reader, a way back; default to deciding now | Short answer | own inference | Labelled in "Our own reasoning". Consistent with the page | None |
| 2 | Step 1 said to spend your care on decisions that are hard to undo | Before you read | supported | `content/foundations/what-is-system-design.md`: "spend your care on the hard ones" | None |
| 3 | requirements-first said to spend longer only where a wrong guess is costly to undo | Before you read | supported | That page, line 31. Link resolves | None |
| 4 | Jeff Bezos, founder of Amazon, used the door picture in his letter for 2015 | In plain words | supported | Letter signed "Jeffrey P. Bezos, Founder and Chief Executive Officer". "If you walk through and don't like what you see on the other side, you can't get back" | None |
| 5 | Consequential and irreversible or nearly so; "Type 1, or one-way doors"; slowly and with consultation | In plain words | supported | "Some decisions are consequential and irreversible or nearly irreversible – one-way doors – and these decisions must be made methodically, carefully, slowly, with great deliberation and consultation... We can call these Type 1 decisions." Both names are his | None |
| 6 | Type 2 can be changed; one person or a small group should make them quickly | In plain words | supported | "Type 2 decisions can and should be made quickly by high judgment individuals or small groups" | None |
| 7 | Most decisions are Type 2 | In plain words | supported | "But most decisions aren't like that – they are changeable, reversible – they're two-way doors" | None |
| 8 | The mistake large organisations make is to put every decision through the slow process | In plain words | supported with a wording fix | "a tendency to use the heavy-weight Type 1 decision-making process on most decisions, including many Type 2 decisions". Most, not every | Replace "put every decision through the slow process" with "put most decisions through the slow process" |
| 9 | He was writing about business decisions; engineers have since borrowed the terms | In plain words | supported | A shareholder letter. Rangarajan's talk applies the two types to service design and quotes the letter | None |
| 10 | In software very little is impossible to undo; what differs is the price | In plain words | own inference | The terms are labelled as ours. Ralph Johnson, in Fowler's article, says nearly this: "There is no theoretical reason that anything is hard to change about software" | None needed |
| 11 | SVG 1 wording, its alt text and its caption | what-rests-on-it.svg | own inference | Labelled ("the picture of things resting on a decision"). SVG text and alt text agree | None |
| 12 | Fowler, 2003 article: architecture could be defined as "things that people perceive as hard to change." | In plain words | supported | IEEE Software, July/August 2003: "So you might end up defining architecture as 'things that people perceive as hard to change.'" Quotation exact | None |
| 13 | The three-row test | When to choose what | own inference | Labelled on the page and in the ledger | None |
| 14 | Stripe, a payments company; an API is the set of requests others' code may send; a provider loses freedom to change an API as soon as one user depends on it | When to choose what | supported | "API developers lose that flexibility as soon as even one user starts consuming their interface" | None |
| 15 | A record that suited one subscription per customer stopped suiting the product as features were added; hundreds of millions of objects moved while the service ran | When to choose what | supported | "each Customer object had, at most, one subscription"; "As we added new features, this data model became problematic"; "hundreds of millions of Subscriptions objects"; "without any downtime" | None |
| 16 | Bezos's 70% advice, placed under "Cheap to reverse" | How much care | supported with a wording fix | "most decisions should probably be made with somewhere around 70% of the information you wish you had". He says it of most decisions, in a separate point from the two-way doors | Replace "Bezos suggests deciding with about 70%" with "Bezos suggests making most decisions with about 70%" |
| 17 | The condition (good at noticing and correcting); the figure is an opinion, not a measurement | How much care | supported | "either way, you need to be good at quickly recognizing and correcting bad decisions". No measurement is offered | None |
| 18 | At Stripe a proposed API change goes through a written review | How much care | supported | "a lightweight API review process where they're written up in a brief supporting document and submitted to a mailing list" (2017) | None |
| 19 | McKinley, an engineer writing about his years at the marketplace Etsy, asks for a written case and a meeting before new technology is adopted | How much care | supported | "In the year since leaving Etsy"; "It's a handful of questions to fill out as homework, followed by a meeting to talk about it" | None |
| 20 | Nygard, 2011: a short note with title, context, decision, status, consequences; a later reader can tell whether the reasons still apply | How much care | supported | 15 November 2011. The five headings are listed. "the time to change old decisions will be clear from changes in the project's context" | None |
| 21 | Your own interface in front; replacement built behind it and switched in gradually; Fowler calls it branch by abstraction | Build a way back | supported | Five-step description. Fowler credits the name to Paul Hammant and uses it as his title | None |
| 22 | Add the new form, move users across, remove the old; dual writes to both stores, then move the reads | Build a way back | supported | Sato: "expand, migrate, and contract". Stripe: "Dual writing to the existing and new tables", then "Changing all read paths" | None |
| 23 | Stripe keeps each account on the API version it first used, so a breaking change does not reach existing users | Build a way back | supported | "The first time a user makes an API request, their account is automatically pinned to the most recent version available". The post adds that a user may upgrade the pin; the page's sentence does not conflict | None |
| 24 | Fowler suggests a throwaway attempt at a future change to learn how hard it would be | Build a way back | supported | Is Design Dead, "Reversibility": "doing a throw-away prototype on a branch of the system" | None |
| 25 | Two writers quote one definition from *Lean Software Development*, which was not opened: "the moment at which failing to make a decision eliminates an important alternative." | When to wait | supported | Atwood and Wirfs-Brock both quote the sentence, and both name the book and Mary and Tom Poppendieck. Quotation exact. The attribution is to those who quote the book, as it should be | None |
| 26 | Our reading: wait when you will learn something by a known date, nobody is blocked, nothing is built that assumes an answer | When to wait | own inference | Labelled. See ledger finding 3: each condition is traceable to a listed source | None on the page |
| 27 | Wirfs-Brock: code written for one feature sets the pattern for the next, so the decision gets made without anyone making it | When to wait | supported with a wording fix | "How I've coded up something for one story may inadvertently dictate the preferred style for implementing future stories". She says "may" | Replace "sets the pattern for the next" with "can set the pattern for the next" |
| 28 | SVG 2 wording and its alt text | two-questions.svg | own inference | Labelled. SVG text, description and alt text agree with the page | None |
| 29 | Fowler quotes Ralph Johnson, a computer scientist: any one aspect can be made easy to change; everything easy to change makes the system very complex | What it costs | supported | "If you pick any one aspect of software then you can make it easy to change... making everything easy to change makes the entire system very complex". The descriptor is in no listed source; a University of Illinois news item confirms it | None |
| 30 | Fowler's three costs (build, delay, carry) and the exception for effort that makes code easier to modify | What it costs | supported | Yagni: "cost of build", "cost of delay", "cost of carry... on every feature built between now and"; "it does not apply to effort to make the software easier to modify" | None |
| 31 | Stripe: every version kept alive is more code to understand and maintain | What it costs | supported | "every new version is more code to understand and maintain" | None |
| 32 | A feature flag turns a code path on or off "without a deploy" | What it costs | supported with a wording fix | Hodgson defines toggles as "allowing teams to modify system behavior without changing code", and says of many: "you'll probably still need to perform a re-deploy in order to re-configure a flag" | Replace "without a deploy" with "without a code change" |
| 33 | Hodgson, on Fowler's site, calls flags inventory with a carrying cost; remove each when done | What it costs | supported | "Savvy teams view the Feature Toggles in their codebase as inventory which comes with a carrying cost"; "proactive in removing feature flags that are no longer needed" | None |
| 34 | Bezos: being slow is certain to be expensive, and being wrong may cost less than you think | What it costs | supported with a wording fix | "If you're good at course correcting, being wrong may be less costly than you think, whereas being slow is going to be expensive for sure". The condition is dropped | Replace the sentence with "Bezos: being slow is certain to be expensive; if you correct course well, being wrong may cost less than you think." |
| 35 | No first-party figure for the engineering effort of any reversal; counts and elapsed time only | Rough numbers | own inference | A statement about our search. True of every passage read here | None |
| 36 | August 2017: Stripe still served every API version since 2011, across almost a hundred breaking changes in six years | Rough numbers | supported | Dated August 5, 2017. "compatibility with every version of our API since the company's inception in 2011"; "almost a hundred backwards-incompatible upgrades over the past six years" | None |
| 37 | "That is 100 ÷ 6, or about 16 a year" | Rough numbers | supported with a wording fix | 100 ÷ 6 is 16.7. "About 16" is right only because the count is "almost" a hundred | Replace "That is 100 ÷ 6, or about 16 a year" with "Almost 100 ÷ 6 is about 16 a year" |
| 38 | Stripe's own illustration: one second per object, 100 million objects, over three years one after another | Rough numbers | supported | "in sequential fashion, it would take over three years to migrate one hundred million objects" | None |
| 39 | 100,000,000 ÷ 86,400 is about 1,157 days; 1,157 ÷ 365 is about 3.2 years | Rough numbers | supported | Redone: 1,157.4 days; 3.17 years | None |
| 40 | February 2021: GitHub said the ID format in one of its public APIs would not support its projected growth | Rough numbers | supported | 10 February 2021: "the current format of Global IDs in our GraphQL API will not support our projected growth over the coming years" | None |
| 41 | It planned three phases over nine months | Rough numbers | supported | Three phases, each "expected duration... 3 months"; "Overall, the whole process should take 9 months" | None |
| 42 | Phase one alone was declared complete nine months later | Rough numbers | supported | 16 November 2021: "we have now completed the first phase". 10 Feb to 16 Nov 2021 is 9 months and 6 days | None |
| 43 | Warnings about old IDs began after 21 months | Rough numbers | supported | Changelog, 10 November 2022: "you will begin to see deprecation warnings for GraphQL node queries using the legacy ID format". 10 Feb 2021 to 10 Nov 2022 is 21 months exactly | None |
| 44 | The guide, read on 24 December 2026, about 70 months after the announcement, still said both formats were supported | Rough numbers | supported | Read today: "The GitHub GraphQL API currently supports two types of global node ID formats. The legacy format will be closing down and replaced with a new format." No date is given. 10 Feb 2021 to 24 Dec 2026 is 70 months and 14 days | None |
| 45 | Chart: planned 9, phase one 9, warnings 21, still supported 70, all in months from the announcement | github-id-months.svg, alt text, caption | supported with a wording fix | All four figures are right, and the bar widths match the stated scale (months ÷ 70 × 300: 39, 90, 300; dashed 38). Two points. (a) The post gives the nine months as a length with no start date; counting it from the announcement is ours. (b) The SVG description says the change "took" several times longer, and calls it "reversing"; the change is not finished | (a) Replace the caption with "*Months run from the announcement to the dates on GitHub's posts and the day we read its guide. The plan's nine months had no start date.*" (b) In the SVG `desc`, replace the last sentence with "Changing an ID format that users had stored has taken several times longer than planned, and is not finished." |
| 46 | AWS: from the first announcement in November 2015 to the new format becoming the default for the last resource types in July 2018 is about 32 months | Rough numbers | supported with a wording fix | 4 November 2015 and 14 December 2017 posts. The second says "Beginning in July 2018, all newly created EC2 resources receive longer IDs". That is a date announced in advance; neither post reports it happening. 32 months is right | Replace "to the new format becoming the default for the last resource types in July 2018" with "to July 2018, the date it set for the last resource types to switch," |
| 47 | Existing resources kept their short IDs | Rough numbers | supported with a wording fix | "these will not change and will continue to be supported" (2015); "which won't change and will continue to be supported" (2017). A promise, not a report | Replace with "AWS said existing resources would keep their short IDs." |
| 48 | November 2018: Basecamp 3 could not accept changes for almost five hours | How it fails | supported | Posted 8 November 2018: "we were stuck in read-only mode for almost five hours". The page gives no start time, which is right: the title says 9:22am and the timeline starts at 7:21am | None |
| 49 | An ID column on a large table was a 32-bit integer and reached its largest value, 2,147,483,647 | How it fails | supported | "we had run out of ID numbers on an important tracking table"; "configured as an integer rather than a big integer. The integer runs out of numbers at 2147483647"; "That table in the database is very large". "32-bit" is the page's own correct gloss: the value is 2^31 − 1 | None |
| 50 | The fix was to widen the column, estimated at about one hour and forty minutes for that table | How it fails | supported | "change the column type from the regular integer to the big integer type"; "estimated to take about one hour and forty minutes" | None |
| 51 | The account says the limit was a known problem; the framework's default had moved to larger integers two years before | How it fails | supported with a wording fix | "a known problem in our technical community"; "the default setting for that framework move from integer to big integer two years ago". Known in the community, not stated as known inside the company | Replace "the limit was a known problem" with "the limit was a known problem among users of its framework", and "the default in the framework Basecamp is built on had moved" with "the framework's default had moved" |
| 52 | "The change was cheap on any earlier day." | How it fails | own inference | The post does not say this. It says the issue was "avoidable". Not labelled on the page or in the ledger | Replace with "Our reading: on any earlier day the change was cheap." |
| 53 | Defence: a known limit on stored data gets a date, not a wish | How it fails | own inference | Labelled in the ledger | None |
| 54 | "Hyrum Wright, an engineer at Google, observed..." | How it fails | supported with a wording fix | His own page: "I'm a Principal Scientist at Adobe, and before that, a software engineer at Google." The law is as stated: "all observable behaviors of your system will be depended on by somebody" | Replace "an engineer at Google" with "then an engineer at Google" |
| 55 | GitHub's old IDs carried encoded data; GitHub says IDs are not meant to be decoded | How it fails | supported | "limitations with the data encoded in the IDs"; "Object identifiers will continue to be opaque strings and should not be decoded" | None |
| 56 | "yet some clients decoded them to learn an object's type, and many had stored them" | How it fails | not supported | No GitHub page read says that clients did either, or how many. Each passage is a conditional warning: "If you currently decode IDs, your service may break"; "if you currently decode the legacy IDs to extract type information... your service will break"; "You only need to follow the migration steps if you store references"; "in case you were storing the ID". "Many" has no source at all | Replace "yet some clients decoded them to learn an object's type, and many had stored them." with "yet its guide warns clients that decode them to learn an object's type, or that stored them, that they must change." |
| 57 | Defence, ours: treat anything users can see or store as an interface | How it fails | own inference | Labelled on the page. Close to Wright's own words ("the implementation has become the interface"); the prescription is ours | None |
| 58 | "In 2023 GitHub upgraded its MySQL databases from version 5.7 to 8.0" | How it fails | supported with a wording fix | Post dated 7 December 2023. "Preparation for the upgrade started in July 2022"; the work "took over a year". The post does not place the whole upgrade in 2023 | Replace "In 2023 GitHub upgraded" with "In a 2023 account, GitHub describes upgrading" |
| 59 | To go back without losing data it kept servers on the old version, fed every change from the new one | How it fails | supported | "in order to roll back without data loss or service disruption, we needed to be able to maintain backwards data replication between 8.0 and 5.7" | None |
| 60 | "On clusters used by many kinds of client, that feed broke within hours." | How it fails | supported with a wording fix | "for some of our MySQL clusters with connections from multiple different clients in different frameworks/languages, we saw backwards replication break in a matter of hours which shortened the window of opportunity for rollback. Luckily, those cases were few and we didn't have an instance where the replication broke before we needed to rollback." The page drops "some" and "few", and the heading says the way back closed; the source says the window shortened and was never needed after a break | Replace the sentence with "On a few clusters used by several kinds of client, that feed broke within hours, shortening the time GitHub had to go back. It never needed to after a break." |
| 61 | Our reading: a way back has an expiry; once new writes use something the old system cannot represent, the door has closed | How it fails | own inference | Labelled. Consistent with the post, which names a text collation and a privilege feature that version 5.7 lacks | None |
| 62 | Heavy process on cheap decisions is the failure Bezos names | How it fails | supported | See claim 8 | None |
| 63 | Nygard: without the reasons, a newcomer can only accept a decision blindly or change it blindly | How it fails | supported | "Without understanding the rationale or consequences, this person has only two choices: Blindly accept the decision... Blindly change it" | None |
| 64 | Bezos writes as if a decision has a type; Fowler's project where a method for changing the schema and migrating data made the schema "no longer architectural" | Going deeper | supported | "devised a system that let us change the database schema (and migrate the data) easily... he made it so that the database schema was no longer architectural" | None |
| 65 | So the sorting is not fixed: tooling moves a decision from one column to the other | Going deeper | own inference | Labelled. See ledger finding 4: Fowler goes further than "one project" | None on the page |
| 66 | Atwood argues for deciding late: "you know most then", and early decisions often produce work that is thrown away | Going deeper | supported with a wording fix | "Early decisions often result in work that has to be thrown away" is Atwood. "that is the point at which you have the most information" is Jeremy Miller, whom Atwood quotes | Replace "argues for deciding late: you know most then, and early decisions often produce work that is thrown away." with "argues for deciding late: early decisions often produce work that is thrown away, and, quoting Jeremy Miller, you know most at the end." |
| 67 | Wirfs-Brock: the phrase tempts you to believe there will always be time to change your mind; she proposes the "most responsible moment"; neither gives a test | Going deeper | supported | "can at times lull me (erroneously) into thinking that I'll always have time to change my mind"; "the 'most responsible moment'"; "make decisions when the time is right. Which can be hard to figure out sometimes" | None |
| 68 | Fowler still says to use a database from the first day "where large data and many users are evident" | Going deeper | supported with a wording fix | "If you see a large amount of data with multiple users, go ahead and use a database from day 1". Multiple, not many | Replace "many users" with "several users" |
| 69 | No source read recommends an interface in front of everything; Fowler's methods add the abstraction when the change is made | Going deeper | supported | Branch By Abstraction begins "with a situation where various parts... are dependent on a module... that we wish to replace", then creates the layer, and may delete it afterwards | None |
| 70 | Rangarajan of Netflix, 2018 conference talk: if you will not give a data source its own service, at least put a layer of abstraction in front of it | Going deeper | supported | QCon San Francisco 2018 transcript: "at least if you don't want to isolate the data, at least ensure that there is a layer of abstraction" | None |
| 71 | He names three: coupling through shared libraries, synchronous or asynchronous handling, the data architecture | Going deeper | supported | "appropriate coupling"; "The next Type 1 question is around synchronous and asynchronous choices"; "The third Type 1 Decision is around data architecture" | None |
| 72 | Spend 80% of the debating time on such choices; guidance, not a measurement | Going deeper | supported | "spend 80% of the time debating and aligning on the Type 1 choices" | None |
| 73 | What we could not source: freshness of reads, separation of customers' data, choice of regions | Going deeper | own inference | Labelled on the page ("our reasoning only") and in the ledger | None |
| 74 | Self-check answers 1 to 3 | Check yourself | own inference | Labelled. Consistent with the page | None |
| 75 | Fowler's article is three pages; Nygard's post is the decision record written as an example of itself | Read or watch next | supported | The PDF's article runs over journal pages 2 to 4. Nygard's post uses its own headings | None |
| 76 | Leach: "How Stripe kept a public interface unchanged for six years" | Read or watch next | supported with a wording fix | The interface changed almost a hundred times. What was kept was compatibility with every old version | Replace with "How Stripe kept every old version of its API working for six years." |
| 77 | Basecamp's account of 8 November 2018; Rangarajan's talk is 42 minutes with a transcript | Read or watch next | supported | Post dated November 8, 2018. InfoQ page: 42:02, transcript present | None |
| 78 | "Both Bezos letters were read on Amazon's own sites"; the regulator's copies refused the request | Sources, opening lines | supported with a wording fix | The 2016 letter is on `aboutamazon.com`: Amazon's own site. The 2015 letter is at `s2.q4cdn.com`, which is not an Amazon domain. The ledger row calls it "Amazon's investor-relations file host". I tried to confirm that Amazon's investor pages link to that file; `ir.aboutamazon.com` returned HTTP 403 and I did not retry. The file itself is the letter, signed by Bezos, nine pages. The regulator's copies were not requested again | Replace "Both Bezos letters were read on Amazon's own sites, at the addresses below" with "The 2016 Bezos letter was read on Amazon's own site and the 2015 letter on an investor-relations file host, at the addresses below". In the 2015 row, replace "on Amazon's investor-relations file host" with "on an investor-relations file host (q4cdn.com), not an Amazon address" |
| 79 | Ledger rows: access levels and "Used for" | Sources | supported | Every level matches the research log. See ledger findings 1 and 5 for two cells to correct | See ledger findings |
| 80 | "Our own reasoning" lists "the door image in the first lines of 'In plain words'" | Sources | supported with a wording fix | The image is Bezos's: "one-way doors", "two-way doors", "You can reopen the door and go back through". The page itself says "Jeff Bezos... used this picture" | Replace 'the door image in the first lines of "In plain words", and' with "and" (so the bullet reads: The terms "cheap to reverse" and "costly to reverse", and the picture of things resting on a decision.) |
| 81 | Not established: the date the 2015 letter was published; McKinley's talk version is not used | Sources, last lines | supported | The letter's text carries no date. The PDF's metadata gives a creation date of 5 April 2016, which is not a publication date. The essay says only "Update, July 27th 2015: I wrote a talk based on this article" | None |

## Ledger findings

Access levels match the research log in every row. Nothing on the page rests
on `model memory` or a `secondary summary` alone: the one Poppendieck
sentence is attributed on the page to the two writers who quote it, and the
row says the book was not opened. No talk or video is implied to have been
watched; the page says twice that none was. Five corrections.

1. **GitHub ID row, "Used for" (claim 56).** Replace "IDs decoded and stored
   by clients" with "GitHub's warning to clients that decode or store IDs".
2. **Door image (claim 80).** Remove it from "Our own reasoning". It is
   Bezos's.
3. **"The three conditions for waiting".** Each condition is in a listed
   source: no option closes (the quoted definition), nobody is blocked
   (Wirfs-Brock: "Delaying decisions may put others in a bind"), nothing
   built on the gap (Wirfs-Brock on one story setting the style for the
   next). Replace the bullet with: "The three conditions for waiting as one
   test (each comes from Wirfs-Brock or the quoted definition), and 'default
   to deciding now'."
4. **"Fowler reports one project".** He also generalises: "one of an
   architect's most important tasks is to remove architecture by finding
   ways to eliminate irreversibility in software designs." Replace "Fowler
   reports one project." with "Fowler reports one project and says an
   architect should look for ways to remove irreversibility."
5. **Basecamp (claim 52).** If the page sentence is not reworded, add to the
   bullet on "A known limit on stored data gets a date": "and that
   Basecamp's change was cheap on any earlier day".

Smaller, optional: "A way back has an expiry" is close to GitHub's own
phrase, "shortened the window of opportunity for rollback". The bullet says
"drawn from GitHub's account", which is fair. The Hodgson row could carry
its date; the page shows 09 October 2017.

Reading that goes beyond the log, on this checker's reading of 2026-12-24.
The levels below may be raised with "read by the fact checker":

- GitHub migration guide: the whole body (it is one short page).
- GitHub migration update of November 2021: the whole body to the end of
  "How do I migrate my service?".
- Both AWS posts: the whole body of each. They could be `full text read`.
- GitHub MySQL post: all of "Ability to Rollback" and the three paragraphs
  on rollback in "Learnings and takeaways".
- Bezos 2015 letter: the two paragraphs, footnote 1 and the signature.
- Hodgson: also the opening definition.

The research notes mark "Clients had stored them... and some decoded them"
as verified in source. It is not in the source (claim 56). The notes also
say AWS does not state why longer IDs were needed; both posts do ("we will
start to run low on IDs"). The page uses neither point from AWS.

## Link findings

All 25 external addresses returned HTTP 200 and each page is what the ledger
says it is. Both internal links and all three images exist.

- The two `stripe.com/blog` links redirect to a regional path of the same
  site. Content is the cited post.
- The four `github.blog` links redirect to `blog.github.com`. Content is the
  cited post in each case.
- The GitHub migration update carries "Updated July 23, 2024". What changed
  is not stated on the page.

## Honesty rules

- **Copied text.** Three short marked quotations (Fowler's definition, the
  last responsible moment, "most responsible moment"). All exact. Nothing
  else is copied.
- **Figures.** All three diagrams are the project's own.
- **Numbers.** None invented. 70% and 80% are labelled as opinion. The
  estimate of one hour forty minutes is labelled as an estimate. Fixes 37,
  46 and 47 restore conditions.
- **Incidents.** Basecamp and both GitHub accounts are first-party.

## What could not be checked

- Whether Amazon's investor-relations pages link to the 2015 letter at the
  address cited: the index page refused the request (HTTP 403).
- The regulator's copies of the two letters: the log records a refusal, and
  they were not requested again.
- *Lean Software Development* itself. Not opened, and the page says so.
- Images in every source. GitHub's, Stripe's and Fowler's diagrams were not
  seen.
- Whether GitHub's old ID format still works in practice. The guide says it
  is supported; no request was made to the API.
- Slides of the Netflix talk. The 80% figure was checked in the transcript,
  where it appears twice.

## Fixes that matter most

1. Claim 56: GitHub does not say clients decoded or stored its IDs. Use the
   replacement sentence and correct the ledger cell.
2. Claim 60: the feed broke on a few clusters, the window shortened, and no
   rollback was lost. The page says more than the post.
3. Claim 54: Wright's own page says he is now at Adobe. Write "then an
   engineer at Google".
4. Claims 46 and 47: July 2018 and the kept short IDs are AWS's stated plan,
   not a reported outcome.
5. Claims 78 and 80: the 2015 letter was not read on an Amazon address, and
   the door image is Bezos's, not ours.
