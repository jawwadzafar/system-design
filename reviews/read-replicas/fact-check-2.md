# Fact check: read-replicas, round 2

**Verdict: PASS**

Every round 1 finding was fixed correctly. Every claim that is new or changed
in the diff is supported by the source itself or is the project's own
reasoning, labelled as such. Nothing is `not supported`. Nothing is `could
not verify`. No site refused a request this round. The ledger is honest. Two
wording fixes remain; neither blocks the pass.

Checked on 2026-12-24. Page: `content/decisions/read-replicas.md` as it
stands, `content/assets/read-replicas/three-questions.svg` (text only), and
`reviews/read-replicas/changes-after-round-1.diff`.

Scope of this round: every round 1 finding; every claim, number, name and
ledger row that is new or changed in the diff; the links. Claims that round 1
marked `supported` and the diff did not touch were not checked again.

## Counts

| Verdict | Count |
|---|---|
| supported | 26 |
| supported with a wording fix | 1 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 5 |
| Total | 32 |

All five own inferences are labelled on the page and hold. One of them
(claim 13) is loosely worded; a fix is given.

## How sources were opened

Ten pages were downloaded again this round, each with one plain scripted
request, into a temporary directory outside the repository, and converted to
text with `w3m`: the MongoDB manual, the PostgreSQL pages "Hot Standby" and
"Log-Shipping Standby Servers", the GitLab load-balancing documentation, the
Cloudflare post, the GitLab postmortem, the Shopify post, the GitHub incident
post, the freno post, and the PostgreSQL tutorial page "Transactions" (not in
the ledger; opened only to check a definition). Every request returned HTTP
200. I read the passages in the source text. No summarising tool was used. No
video was watched. Figures inside the sources were not seen.

## Round 1 findings

| Round 1 claim | Finding | State now |
|---|---|---|
| 24 (blocked the pass) | "before 2017" is not in the source | Fixed. The page says "once used five seconds" |
| 20 | Shopify does not say "permanent damage" | Fixed with the wording given |
| 27 | Applying pauses, not copying; cancelled at the cap, not instead | Fixed with the wording given, plus two new sentences (claims 10 and 12 below) |
| 50 | Fallback is for unavailable secondaries | Fixed: "if none is available" |
| 79 | Engineers responded within two minutes | Fixed: "When database engineers investigated" |
| 56 | "mostly reads" | Fixed: "many reads" |
| 18 | Mistaken-delete reasoning not in the list | Fixed: added to the list |
| Ledger notes | GitLab docs row, Shopify row, GitLab postmortem row | All three fixed as asked |
| 83 (optional) | "hours ago" | Taken: "minutes ago" |
| 37, 69, 29 (optional) | Small optional points | Not taken. They remain optional |

## Claims

"PG hot standby" and "PG standby" are the PostgreSQL pages "Hot Standby" and
"Log-Shipping Standby Servers". "freno" is the 2017 GitHub post.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | GitHub "once used five seconds" | Then: which reads | supported | freno: "Before freno, web and API GET requests were routed to the replicas only if the last write happened more than five seconds ago." No date is claimed now | none |
| 2 | Shopify "warns of real trouble when mismatched replica data feeds a write" | Then: which reads | supported | Shopify: "if these mangled datasets are used to inform future writes, then we're really in trouble" | none |
| 3 | The stock example: a replica says one in stock, the primary says none, the code sells it | Then: which reads | own inference | Labelled in the list ("The stock example ... The warning beside it is Shopify's"). Holds: it is a stale read deciding a write. It is a simpler case than Shopify's (one old answer, not a mismatched result from several replicas), and the label keeps the two apart | none |
| 4 | A transaction is "a group of steps the database treats as one" | Then: which reads | supported | PostgreSQL tutorial, "Transactions": a transaction "bundles multiple steps into a single, all-or-nothing operation". This page is not in the ledger; see Ledger findings | none |
| 5 | "MongoDB requires a transaction that reads to use the primary" | Then: which reads | supported | MongoDB manual, "Read Preference", in the mode table, in the description of `primary`, and under "Read Preference and Transactions": "Transactions that contain read operations must use read preference primary. All operations in a given transaction must route to the same member." | none |
| 6 | "a PostgreSQL replica refuses writes" | Then: which reads | supported | PG hot standby: connections are "strictly read-only; not even temporary tables may be written"; the list of rejected commands includes setting a transaction to read-write | none |
| 7 | GitLab "includes a load balancer, software that shares reads among replicas" | Then: which reads | supported | GitLab docs: "read queries are distributed across multiple PostgreSQL nodes"; "GitLab handles query routing automatically with no external load balancer required" | none |
| 8 | It uses up to 30 seconds and goes back to replicas sooner if they have caught up | Then: which reads | supported | GitLab docs, "Primary sticking": "for up to 30 seconds. GitLab reverts to using replicas as soon as they have caught up" | none |
| 9 | A replica for long queries "may need to hold back changes while a query runs" | Give each replica one job | supported | PG hot standby: the standby "must either delay application of the WAL records (and everything after them, too) or else cancel the conflicting query"; for long-running queries "a high or even infinite delay value may be preferable" | none |
| 10 | "The reason: an incoming change can conflict with a query that is still running" | Give each replica one job | supported | PG hot standby: "The WAL change records come through to the standby while the standby query is still running, causing a conflict" | none |
| 11 | During the pause everyone on that replica sees older data; "If the pause is capped, the query is cancelled at the cap" | Give each replica one job | supported | PG hot standby: a long query "could cause other sessions on the standby server to not see recent changes"; "Once the delay ... has been exceeded, conflicting queries will be canceled" | none |
| 12 | "The cap is a setting you choose" | Give each replica one job | supported | PG hot standby: the parameters `max_standby_archive_delay` and `max_standby_streaming_delay` "define the maximum allowed delay"; "It is important that the administrator select appropriate settings" | none |
| 13 | What the primary can do is "a limit you know from its busiest day so far or get from a test" | The decision in one picture | own inference | Labelled in the list. The test half holds. The busiest-day half is loose: a busiest day shows a load the primary has carried, which is a floor, not its limit. And once replicas are in use, that day did not include the reads they took | "Compare the total with the most the primary has carried: on its busiest day so far, or in a test." (four words shorter) |
| 14 | If yes, "the replicas are headroom: spare capacity you could live without" | The decision in one picture | own inference | Labelled in the list. Matches the diagram's "They are headroom" branch and its description | none |
| 15 | Rebuilding a replica "means making it again from a fresh full copy" | What it costs | supported | PG standby: the standby "will need to be reinitialized from a new base backup". GitLab postmortem: wipe the secondary and run `pg_basebackup` to copy the database over | none |
| 16 | "We found no independent measurement" | Rough numbers | supported | A statement about the project's own search; the research log agrees. The cut words ("of lag under load") are clear from the sentence before | none |
| 17 | "A load balancer often stops using a replica that lags" | How it fails | supported | GitLab docs: a secondary lagging too far "is skipped until it catches up". freno: "Our automation removes lagging replicas from the serving pool" | none |
| 18 | GitLab's skips a replica more than 60 seconds behind, "and sends reads to the primary if none is available" | How it fails | supported | GitLab docs: `max_replication_lag_time`, default 60 seconds; "Failover handling": "If no secondaries are available, reads fall back to the primary." The step from skipped to unavailable now sits under "That last step is our reasoning" and in the list | none |
| 19 | "A defect in the software managing them" meant every replica had to be rebuilt | How it fails | supported | Cloudflare: "a defect in our cluster management system that requires a rebuild of all database replicas when a new primary database is promoted" | none |
| 20 | One group handled authentication, "many reads" | How it fails | supported | Cloudflare: "it takes a lot of reads, and one replica was heavily utilized to spare the primary the load" | none |
| 21 | "A primary keeps a record of recent changes and discards the oldest. It discarded records the standby still needed" | How it fails | supported | PG standby: "the server might recycle old WAL segments before the standby has received them". GitLab postmortem: "WAL segments needed by the secondary were already removed from the primary" | none |
| 22 | Heading: "Replacing a dead primary (failover) can split your data" | Going deeper | supported with a wording fix | The gloss is a fair meaning of failover. But in the incident under this heading no primary was dead: GitHub lost a network link for 43 seconds and the old primaries were still running, which is why two sides held different writes. "Dead" works against the example | "Replacing a primary (failover) can split your data." (one word shorter) |
| 23 | "When database engineers investigated", the new primaries had taken nearly 40 minutes of writes | Going deeper | supported | Incident post, entry for 23:13 UTC: engineers from "GitHub's database engineering team were paged. They began investigating"; "by this point the West Coast database cluster had ingested writes from our application tier for nearly 40 minutes" | none |
| 24 | Self-check 3: changes saved "minutes ago" go missing and come back | Check yourself | own inference | Covered by the arithmetic-and-examples entries of the list. Consistent with "One big write makes every replica fall behind", and now within reach of the 60-second figure on the page | none |
| 25 | "A replica copies a mistaken delete: it follows from replicas applying every change" | Own-reasoning list | own inference | Now labelled. Holds: it follows from the primary sending every change in order | none |
| 26 | Ledger, MongoDB row: "a transaction that reads must use the primary" added | Sources | supported | The sentence is in the mode table and the `primary` mode description, both inside the parts the row says were read. The research log records it (section on transactions that mix reads and writes) | none |
| 27 | Ledger, GitLab documentation row: "failover handling" added | Sources | supported | The fallback sentence is under that heading | none |
| 28 | Ledger, Shopify row: "Mismatched reads used to decide a write" | Sources | supported | Matches claim 2. The pinning claim was cut from the page, and from the row | none |
| 29 | Ledger, GitLab postmortem row: "full text read; closing FAQ read in part" | Sources | supported | Matches the research log as round 1 reported it | none |
| 30 | Ledger, Amazon RDS and Datadog rows: the synchronous-standby use removed | Sources | supported | The paragraph they supported ("A common shape") was cut. What remains in each row is still used on the page | none |
| 31 | Ledger: rows for the GitHub high-availability post and the Terry paper removed; closing note about the Terry copy removed | Sources | supported | The 500 millisecond figure and the "Time going backwards" paragraph were cut. I searched the page: nothing left rests on either source | none |
| 32 | Three new entries in the own-reasoning list (mistaken delete; stock example; busiest day, test and headroom) | Sources | supported | Each matches a passage on the page and none claims a source's statement as the project's own | none |

## Ledger findings

- **Honest.** Access levels match the research log for every changed row.
  Nothing on the page rests on `model memory` or `secondary summary`. No talk
  is implied to have been watched.
- **No orphaned rows and no orphaned claims.** Every remaining row supports
  something still on the page, and the cut rows support nothing that
  remains.
- **The transaction definition (claim 4) has no ledger row.** It is a
  one-line glossary definition, not a factual claim about a system, and it
  agrees with PostgreSQL's own tutorial. No row is needed. If the writer
  wants one, the page I opened is the PostgreSQL documentation, "Transactions"
  (tutorial chapter), where I read the first paragraph only.
- **PostgreSQL Hot Standby row.** Its "Used for" cell says "pausing replay or
  cancelling the query". That still describes claims 9 to 12. No change
  needed.
- **I read no source more fully than the log records.** No level can be
  raised on my reading.

## Honesty rules

- **Copied text:** none added. The one marked quotation ("in simple cases")
  is unchanged.
- **Copied figures:** none.
- **Invented numbers:** none. The diff adds no number. The stock example uses
  "one" and "none" as an illustration and is labelled.
- **Numbers carry their conditions:** the five seconds no longer carries an
  unsupported date. The 30 and 60 seconds keep "up to" and "by default".
- **Incidents are first-party:** yes, unchanged.

## Link findings

- The diff adds no link and changes no address. It removes three: the
  "Read next" entry for the PostgreSQL chapter (the same address remains in
  the ledger), and the ledger rows for the GitHub high-availability post and
  the Terry paper.
- All seventeen links left in the ledger returned HTTP 200 to one plain
  scripted request each on 2026-12-24. The three "Read next" links are among
  them.
- The MySQL manual link, which round 1 reported as refusing a plain scripted
  request, returned 200 to a plain request this round. I sent no browser
  headers to any site.
- The two GitHub links still redirect to the same articles on a second
  GitHub blog host, as round 1 noted.
- The two internal links and the three image paths are unchanged and the
  files exist.

## What I could not check, and why

- **Claims the diff did not touch.** Out of scope for a confirming round;
  round 1 covers them.
- **Whether the primary's busiest day says anything about its limit for a
  given system** (claim 13). It is the project's own reasoning; I checked the
  logic, not a source.
- **Figures and charts inside the sources**, and how the SVG renders. I read
  text only. No changed claim depends on either.
- **The MySQL page's content.** I confirmed only that the link opens. The
  claim resting on it is unchanged from round 1.

## Fixes, most useful first

None blocks the pass.

1. **Claim 22.** Heading: "Replacing a primary (failover) can split your
   data." The primaries in the example were not dead; that is the point of
   the example.
2. **Claim 13.** "Compare the total with the most the primary has carried: on
   its busiest day so far, or in a test." A busiest day shows what the
   primary has carried, not its limit.
3. **Still optional from round 1.** Claim 37 ("tells the standby"), claim 69
   (Datadog's production result), claim 29 (the diagram's pointer to "How it
   fails").
