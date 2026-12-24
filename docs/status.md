# Status

Last updated: 2026-12-24. **Phase 2 is under way.** The owner approved Phase 1
and every recommendation, and removed the per-page owner gate
([owner-decisions.md](owner-decisions.md)). Agents write and review; the owner
releases.

## How to resume

1. Read this file, then [workflow.md](workflow.md) ("How the pipeline is run
   from wave 1 on").
2. Take the next page in the progress table that is not `published`. Its
   files show how far it got: `research/<slug>/`, `content/`, `reviews/<slug>/`.
3. `scripts/setup.sh` enables the hooks. `cd site && npm ci` for the site.

## Progress

Order of work: wave 1, the URL shortener drill, wave 2 and its drills, wave 3
and its drills. Two pages at a time. Each finished page is its own commit.

<!-- progress:start -->
6 of 56 pages published.

| Page | Wave | State |
|---|---|---|
| requirements-first | 1 | **published** (2 fact-check rounds) |
| estimate-load | 1 | **published** (3 fact-check rounds) |
| which-database | 1 | **published** (3 fact-check rounds) |
| add-a-cache | 1 | **published** (3 fact-check rounds) |
| read-replicas | 1 | **published** (2 fact-check rounds) |
| how-consistent | 1 | **published** (2 fact-check rounds) |
| idempotency, sync-or-async, timeouts-and-retries, monolith-or-services, drill: url-shortener | 1 | planned |
| reversible-or-not, choose-slos, shared-or-separate-database, denormalise, shard-a-database, scale-up-or-out, cross-service-transactions, queue-or-log, delivery-guarantees, overload, rate-limiting, redundancy, service-boundaries, where-state-lives, what-to-measure, safe-deploys, drill: rate-limiter, drill: notification-service | 2 | planned |
| blob-storage, schema-changes, choose-ids, use-a-cdn, hot-keys, distributed-locks, ordering, consensus, api-style, push-or-poll, api-gateway, multi-region, backup-and-recovery, degrade-gracefully, batch-or-stream, multi-tenancy, event-driven, capacity-headroom, cost, fan-out, add-search, counting, drill: news-feed, drill: chat-service, drill: payment-ledger, drill: file-sharing, drill: metrics-pipeline | 3 | planned |
<!-- progress:end -->

This table is written by `python3 scripts/progress.py` from the files in the
repository. `python3 scripts/publish.py <slug> <fact round> <comprehension round>`
marks a page published after checking that both reports open with PASS.

## Done

- **Phase 1**: all documents in `docs/`, the brand, seven agents and seven
  skills, leak protection, and the exemplar page with its review record.
- **Owner decisions** recorded. Licences added: `LICENSE` (MIT, code) and
  `LICENSE-CONTENT.md` (CC BY-SA 4.0, content).
- **The site** (`site/`): Astro, mobile-first, static. Home page is the topic
  map; unwritten pages are listed in grey with no link. Search, offline
  reading of visited pages, read marks on the device. Checked at 390 pixels
  wide in light and dark. See [build-plan.md](build-plan.md), "What was built".
- **Checks**: `scripts/check-content.py` (standards as tests) and
  `scripts/check-site-links.py`, both in CI with the site build.
- **Release path**: `.github/workflows/deploy.yml`, manual trigger only, never
  run. [release-checklist.md](release-checklist.md) section 5 is the owner's
  single step.

## Blocked or waiting on the owner

Nothing blocks the writing. For release, only the owner's actions in
[release-checklist.md](release-checklist.md) section 5.

## Known limits and honest notes

- **No video is watched.** Talks are used through slides and transcripts, and
  pages say so.
- **Paid books are not read**, bought or pirated. They appear at `model
  memory` at most and support no claim.
- **The repository is private and nothing is deployed.** The deploy workflow
  has never run.
- **The project agents are not available by name in the session that created
  them.** General-purpose agents are pointed at the same agent and skill files.
- **One research agent per page** runs both research skills, to fit the usage
  limit. The review gates are unchanged.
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
| 2026-12-24 | Owner gate removed; status `approved` retired; pipeline for wave 1 on; drill anatomy; link rule; `check-content.py` |
