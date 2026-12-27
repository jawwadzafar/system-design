# Status

Last updated: 2026-12-26. **All 72 steps are published.** The handbook is one
ordered path ([decisions.md](decisions.md), "Change of direction"). The last
pages were written under the owner's instruction of 2026-12-26: finish through
step 72 without stopping for review, with the same gates.

## Book 0, 2026-12-27

Part A was rewritten at the owner's request, in the style of ByteByteGo's
"Scale from zero to millions of users": topic and diagram first, real terms,
numbered request flow, each page ending on the limit that leads on. All six are
published under new addresses (the old ones redirect):
`single-server`, `domain-dns-ip`, `http-and-api`, `web-server`, `database`,
`deployment`. Rules: [writing-standard.md](writing-standard.md), "Book 0".

**Waiting on the owner to re-read Part A.** Do not write parts B to E.

- Reading time is counted at 150 words a minute (pages show 3 minutes).
- The "Try it on your app" steps have not been run against a real app.
- Reports: `reviews/<new slug>/`. Those under the old slugs are for the
  replaced pages.

## What is next

No step is left to write. In order of value:

1. **Re-review by a stronger model** of the pages in the table below.
2. **The owner's rulings** under "Blocked or waiting on the owner", above all
   InfoQ.
3. **Older pages** (steps 2, 4, 21, 27, 28, 32, 33, 38, 48) were written
   before the path existed and do not yet point back at earlier steps.

To check the state: `scripts/setup.sh`, then `python3 scripts/check-content.py`
and `python3 scripts/progress.py`.

**Read before the re-review.** On many pages a last readability pass, or a few
wording fixes, went in after the final fact check, staff review or
comprehension review, and was not reviewed again. Where a pass added design
detail to a case study, a narrow check usually followed, but not by every
reviewer. Check the published text, not only the review reports.

## Three case studies, 2026-12-26

The owner asked for exactly three, out of path order: `payment-ledger` (70),
`url-shortener` (65) and `news-feed` (68). All three are published and writing
has stopped. Path order applies again from step 39.

What the higher bar taught:

- The staff review found design errors in all three drafts that the fact and
  comprehension reviews are not built to find. Keep it for case studies.
- Every round of fixes added mechanisms with their own errors, so each revision
  needed another narrow check. Prefer a smaller design to more machinery.
- Ask the writer up front for sizing of every alternative on the same basis;
  the news feed changed its pick late because it had not.
- Give the comprehension reviewer exact screenshot file names; it cannot list a
  folder. Case pages: `node scripts/shots.mjs cases/<slug> --open` after
  `scripts/shots.sh`.
- Do not cite RFC sections with four dotted parts in reports: the leak scan
  reads them as IP addresses.

## For re-review by a stronger model

Since 2026-12-26 the strongest model is unavailable and pages are made on
Claude Sonnet 5.6, with a staff review on decision, strategy and case-study
pages ([workflow.md](workflow.md)). Add each page here when it is published.

| Page | What this model did |
|---|---|
| 39 queue-or-log | revised after review, staff-reviewed, published (first draft predates the change) |
| 40 delivery-guarantees | written, staff-reviewed, published |
| 41 api-style | written, staff-reviewed, published |
| 42 push-or-poll | written, staff-reviewed, published |
| 43 api-gateway | written, staff-reviewed, published |
| 44 monolith-or-services | written, staff-reviewed, published |
| 45 service-boundaries | written, staff-reviewed, published |
| 46 where-state-lives | written, staff-reviewed, published |
| 47 batch-or-stream | written, staff-reviewed, published |
| 49 overload | written, staff-reviewed, published |
| 50 rate-limiting | written, staff-reviewed, published |
| 51 redundancy | written, staff-reviewed, published |
| 52 degrade-gracefully | written, staff-reviewed, published |
| 53 hot-keys | written, staff-reviewed, published |
| 54 multi-region | written, staff-reviewed, published |
| 55 backup-and-recovery | written, staff-reviewed, published |
| 56 what-to-measure | written, staff-reviewed, published |
| 57 safe-deploys | written, staff-reviewed, published |
| 58 capacity-headroom | written, staff-reviewed, published |
| 59 cost | written, staff-reviewed, published |
| 60 multi-tenancy | written, staff-reviewed, published |
| 61 event-driven | written, staff-reviewed, published |
| 62 fan-out | written, staff-reviewed, published |
| 63 add-search | written, staff-reviewed, published |
| 64 counting | written, staff-reviewed, published |
| 66 rate-limiter | written, staff-reviewed, published |
| 67 notification-service | written, staff-reviewed, published |
| 71 file-sharing | written, staff-reviewed, published |
| 69 chat-service | written, staff-reviewed, published |
| 72 metrics-pipeline | written, staff-reviewed, published |

## Progress

Each finished page is its own commit. Pages written before the path existed
sit at their new step numbers; the gaps before them are the next work.

<!-- progress:start -->
72 of 72 pages published.

| # | Page | State |
|---|---|---|
| 1 | what-is-system-design | **published** |
| 2 | requirements-first | **published** |
| 3 | choose-slos | **published** |
| 4 | estimate-load | **published** |
| 5 | reversible-or-not | **published** |
| 6 | design-method | **published** |
| 7 | write-it-down | **published** |
| 8 | draw-a-system | **published** |
| 9 | one-request | **published** |
| 10 | one-machine | **published** |
| 11 | unreliable-networks | **published** |
| 12 | how-databases-work | **published** |
| 13 | transactions | **published** |
| 14 | replication | **published** |
| 15 | partitioning | **published** |
| 16 | how-caches-work | **published** |
| 17 | load-balancing | **published** |
| 18 | queues-and-logs | **published** |
| 19 | time-and-order | **published** |
| 20 | agreement | **published** |
| 21 | which-database | **published** |
| 22 | denormalise | **published** |
| 23 | shared-or-separate-database | **published** |
| 24 | choose-ids | **published** |
| 25 | blob-storage | **published** |
| 26 | schema-changes | **published** |
| 27 | add-a-cache | **published** |
| 28 | read-replicas | **published** |
| 29 | scale-up-or-out | **published** |
| 30 | shard-a-database | **published** |
| 31 | use-a-cdn | **published** |
| 32 | how-consistent | **published** |
| 33 | idempotency | **published** |
| 34 | cross-service-transactions | **published** |
| 35 | distributed-locks | **published** |
| 36 | ordering | **published** |
| 37 | consensus | **published** |
| 38 | sync-or-async | **published** |
| 39 | queue-or-log | **published** |
| 40 | delivery-guarantees | **published** |
| 41 | api-style | **published** |
| 42 | push-or-poll | **published** |
| 43 | api-gateway | **published** |
| 44 | monolith-or-services | **published** |
| 45 | service-boundaries | **published** |
| 46 | where-state-lives | **published** |
| 47 | batch-or-stream | **published** |
| 48 | timeouts-and-retries | **published** |
| 49 | overload | **published** |
| 50 | rate-limiting | **published** |
| 51 | redundancy | **published** |
| 52 | degrade-gracefully | **published** |
| 53 | hot-keys | **published** |
| 54 | multi-region | **published** |
| 55 | backup-and-recovery | **published** |
| 56 | what-to-measure | **published** |
| 57 | safe-deploys | **published** |
| 58 | capacity-headroom | **published** |
| 59 | cost | **published** |
| 60 | multi-tenancy | **published** |
| 61 | event-driven | **published** |
| 62 | fan-out | **published** |
| 63 | add-search | **published** |
| 64 | counting | **published** |
| 65 | url-shortener | **published** |
| 66 | rate-limiter | **published** |
| 67 | notification-service | **published** |
| 68 | news-feed | **published** |
| 69 | chat-service | **published** |
| 70 | payment-ledger | **published** |
| 71 | file-sharing | **published** |
| 72 | metrics-pipeline | **published** |
<!-- progress:end -->

This table is written by `python3 scripts/progress.py` from the files in the
repository. `python3 scripts/publish.py <slug> <fact round> <comprehension round>`
marks a page published after checking that both reports open with PASS.

## Done

- **Phase 1**: all documents in `docs/`, the brand, seven agents and seven
  skills, leak protection, and the exemplar page with its review record.
- **Owner decisions** recorded. Licences added: `LICENSE` (MIT, code) and
  `LICENSE-CONTENT.md` (CC BY-SA 4.0, content).
- **The site** (`site/`): Astro, mobile-first, static. Home page is the path in
  order, with a start (or continue) button; unwritten steps are grey with no
  link. Every page ends with "What you can do now" and the next step. Search, offline
  reading of visited pages, read marks on the device. Checked at 390 pixels
  wide in light and dark. See [build-plan.md](build-plan.md), "What was built".
- **Checks**: `scripts/check-content.py` (standards as tests) and
  `scripts/check-site-links.py`, both in CI with the site build.
- **Released 2026-12-25.** The owner approved publishing: the repository is
  public as `jawwadzafar/system-design`, titled "Loadbearing: System Design",
  and `.github/workflows/deploy.yml` deploys every push to `main` to
  https://jawwadzafar.github.io/system-design/ after the leak scan and
  content checks. After each push, check the run with `gh run list`.

## Blocked or waiting on the owner

Nothing is blocked. These rulings are the owner's to make.

**InfoQ.** Its robots file disallows a few named crawlers for the whole site,
one of them `ShapBot`, which fact checkers identify as an AI company's web
crawler. It names none of the better-known AI bots. Earlier researchers read it
as no refusal; the fact checker for step 69 read it as one under
[sources.md](sources.md). The chat and metrics cases use nothing from InfoQ.
Several published pages still link to and rest on InfoQ talks and transcripts
(`grep -l infoq.com content/*/*.md`). If the owner rules it a refusal, those
claims need another source or come out.

One reading the owner may want to overrule: a robots block that names AI
clients but disallows only some folders is treated as refusing those folders
only ([sources.md](sources.md)). It was applied to GitLab's blog for step 23
(`shared-or-separate-database`); the notes there say which claims depend on it. The
opposite call was made for step 24 (`choose-ids`): one source whose host says
no to AI training and yes to AI input was set aside as `could not access`.

Two more readings wait for the owner:

- **Notion's blog, read for step 15 and refused since step 29.** The site's
  robots file allows everyone but shuts out nine named crawlers for the whole
  site, two of them AI crawlers. The published `partitioning` page (step 15)
  rests three things on two of its posts: the "480 on 32" row, the "Why 480"
  paragraph and one reading pick. The researchers for steps 29 and 30 read
  the same file as a refusal under [sources.md](sources.md) and used nothing
  from the site. New pages follow the stricter reading. If the owner agrees
  with it, those three things come out of `partitioning`; if not, later
  pages may use the posts.
- **A page that only redirects to another host** is judged by the robots
  file of the host that serves it. Applied in step 24 (`choose-ids`) to one
  company's article, read and linked at the address that serves it.

## Known limits and honest notes

- **No video is watched.** Talks are used through slides and transcripts, and
  pages say so.
- **Paid books are not read**, bought or pirated. They appear at `model
  memory` at most and support no claim.
- **Every push is published.** Push only finished, checked work; never skip
  the hooks. Research notes and review reports are public too: no long
  quotations and nothing private in them.
- **One research agent per page** runs both research skills.
- **Steps written before the path existed** (2, 4, 21, 27, 28, 32, 33, 38, 48)
  were written for a reader with only the basics and to stand alone. They
  are correct and reviewed, but explain some things the earlier steps will
  now teach, and their "Before you read" sections do not yet point at those
  steps. Revisit each when the steps before it exist.
- **Build tooling has a moderate advisory** (`css-what`, through Astro's
  build-time dependencies). It does not ship to readers. Re-check with
  `npm audit` before release.
- **Page weight and offline support were tested locally only**, not on a real
  phone.

## Changes to agents, skills and standards

| Date | Change |
|---|---|
| 2026-12-24 | All created. Budgets adjusted after the exemplar |
| 2026-12-24 | Visual standard: decision flows and loops are hand-written SVG |
| 2026-12-24 | Sources: a tool's digest of a page counts as `secondary summary` |
| 2026-12-24 | Workflow: a confirming round follows a pass with wording fixes |
| 2026-12-25 | Released: public repository, deploy on every push; docs updated to match; title "Loadbearing: System Design" |
| 2026-12-24 | Owner gate removed; status `approved` retired; pipeline for wave 1 on; drill anatomy; link rule; `check-content.py` |
