# Safe deploys (step 57): written sources

Researched 2026-12-26. Question: how do you ship a change without betting the
system? Out of scope: schema migration (published `schema-changes`), which
choices are reversible (`reversible-or-not`), what to measure in general
(`what-to-measure`), targets and error budgets (`choose-slos`), spare copies
(`redundancy`).

Method: pages and PDFs fetched with curl (default client name) after a
robots.txt check by script; raw text read, mostly by section or keyword, as
logged. Figures not seen. Amazon Builders' Library addresses redirect to
builder.aws.com, whose robots file (checked after the fetch) allows the path.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| S1 | Google, *The Site Reliability Workbook*, Canarying Releases, https://sre.google/workbook/canarying-releases/ | partial read | Principles through non-interactive systems; the monitoring requirements and end not read |
| S2 | Liguori, "Automating safe, hands-off deployments", Amazon Builders' Library, 2020, https://aws.amazon.com/builders-library/automating-safe-hands-off-deployments/ | partial read | Pipelines, pre-production, waves, rollback, bake time, time windows; long lines cut |
| S3 | Pokkunuri, "Ensuring rollback safety during deployments", same, 2019, https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/ | partial read | Introduction through upgrade-downgrade testing |
| S4 | Google, *Site Reliability Engineering*, Release Engineering, https://sre.google/sre-book/release-engineering/ | partial read | Passages on builds, branching, canary labels |
| S5 | Pete Hodgson, Feature Toggles, https://martinfowler.com/articles/feature-toggles.html | partial read | Passages on release and ops toggles and testing, by keyword |
| S6 | Danilo Sato, Canary Release, https://martinfowler.com/bliki/CanaryRelease.html | partial read | Passages by keyword |
| S7 | Martin Fowler, Blue Green Deployment, https://martinfowler.com/bliki/BlueGreenDeployment.html | partial read | Switching, rollback and database passages |
| S8 | Kubernetes docs, Deployments, https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ | partial read | Rolling update, surge, unavailable, progress deadline, undo |
| S9 | Tang and others, "Holistic Configuration Management at Facebook", SOSP 2015, https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/008-tang.pdf | partial read | Canary service, one incident, the incident breakdown |
| S10 | Yuan and others, "Simple Testing Can Prevent Most Critical Failures", OSDI 2014, https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf | partial read | Abstract, introduction, findings found by search |
| S11 | Charity Majors, "I test in production", Increment, 2019, https://increment.com/testing/i-test-in-production/ | partial read | A middle section. She co-founded a vendor |
| S12 | DORA, software delivery metrics guide, https://dora.dev/guides/dora-metrics/ | partial read | Metric definitions and batch size |

Not used:

- Netflix TechBlog on Kayenta, and Sridharan's testing-in-production essay:
  the robots files refuse named AI clients. `could not access`.
- ACM Queue, "Canary Analysis Service": 403. Only Google's abstract page was
  read (`abstract only`); it supports nothing beyond the definition.

## Findings

### What it is and why
- Google reports that binary or configuration pushes trigger a majority of
  its incidents. (S1) [verified: read in source]
- Tests cannot cover production; a change applied everywhere at once spreads
  its defects the same way. (S1) [verified] (S11 argues the same.)
- Smaller, more frequent releases are easier to reason about and roll back.
  (S1, S12) [verified]

### The options
- Rolling: replace in batches while the rest serve. Kubernetes defaults allow
  25% unavailable and 25% extra. (S8) [verified] Amazon: at most 33% replaced,
  at least 66% healthy. (S2) [verified] Old and new run together. (S3)
  [verified]
- Blue-green: two environments, switch the router; switch back to undo. The
  database is shared or needs its own plan. (S7) [verified] It needs a second
  environment's worth of capacity. [derived]
- Canary: a partial, time-limited deployment followed by an evaluation; needs
  a subset, a verdict and a hook into the release. (S1) [verified]
- Staged waves: one box, then one zone or cell, then more regions in growing
  waves, with waiting ("bake") time between. (S2) [verified]
- Feature flags: turn a feature on separately from shipping the binary, and
  off again without a release. (S1, S5) [verified] Release toggles should be
  short-lived; they add test combinations. (S5) [verified in passages]
- Flags and config are deployments: Amazon gives them their own pipelines with
  the same safety and automatic rollback. (S2) [verified] Facebook canaries a
  config on 20 servers, then a full cluster of thousands. (S9) [verified]

### Judging a canary
- Compare canary with a control running at the same time; before-and-after
  comparison is confounded by time of day and week. (S1) [verified]
- Prefer a few metrics close to user harm (errors, latency), no more than
  perhaps a dozen; CPU is noisy. (S1) [verified] Amazon does roll back on CPU,
  memory and disk too. (S2) [verified]
- Roll back on metrics scoped to the new box: a small share does not move the
  service-wide alarm. (S2) [verified]
- Canary and control share backends, so the canary can hurt both; keep
  absolute target checks as well. (S1) [verified]
- Some faults are slow or need load; wait, and require enough requests. An
  off-peak canary may miss load faults. (S1, S2) [verified]
- Run one canary at a time. (S1) [verified]

### Rolling back
- A change of data or protocol format is the commonest reason Amazon could
  not roll back. Ship the reader first, confirm every server has it, wait
  days, then ship the writer; test upgrade and downgrade. (S3) [verified]
- Roll back automatically on alarms, before a person arrives. (S2) [verified]
- Failed-deployment recovery time and change fail rate are two of DORA's five
  measures. (S12) [verified]

### Failure modes
- Code paths not exercised during rollout (see I3 in the talks notes).
  [verified there]
- A side path with no staging: config or data pushed everywhere at once. (I1,
  I2, I4, I5 in the talks notes) [verified there]
- Error handling is untested: in 198 sampled failures of five distributed
  data systems, 92% of catastrophic ones came from mishandled non-fatal
  errors, and 58% could have been found by simple tests of error handling.
  (S10) [verified]
- Valid config exposing a code bug: of high-impact incidents over three
  months at Facebook, 16% involved configuration; of those 42% were plain
  errors, 36% subtle ones, 22% code bugs exposed. (S9) [verified]
- At Facebook an automated canary comparing error logs of 20 servers with the
  rest stopped a bad config. (S9) [verified in passage]

### Costs
- Slowness: Amazon's typical default takes four or five business days to reach
  all Regions; urgent changes are sped up with senior review, same stages.
  (S2) [verified]
- Several versions to run and reason about. (S6) Deployment windows avoid
  nights, weekends and often Fridays. (S2) [verified]

## Numbers

| Number | Source | Conditions |
|---|---|---|
| 20% errors on 5% of traffic = 1% overall | S1 | Worked example; assumes uniform load |
| One box serves at most 10% of a Region or zone's requests | S2 | Amazon, 2020 article |
| Wait at least 1 h after one box, 12 h after first regional wave, 2 to 4 h after later ones | S2 | "Typical" pipeline, same |
| Defaults maxSurge 25%, maxUnavailable 25% | S8 | Kubernetes docs as served 2026-12-26 |

Derived: exposure is roughly share of traffic times time to stop. 100% for 10
minutes = 10 full-outage-equivalent minutes; 5% for 10 minutes = 0.5. A
failure hitting 1 request in 1,000, canary at 1 request a second: about one
failure every 17 minutes, so a short canary cannot see it.

## Disagreements and open questions
- S1 and S2 differ on resource metrics as rollback triggers.
- Canary evaluation statistics were not researched.
- Kayenta and the CAS article unread.

## Further reading picks
- S1: how to build and judge a canary. About 30 minutes (estimate).
- S2: a whole pipeline with its waiting times.
- S3: why rollback fails, and the two-phase fix.
- S5: kinds of flags and their upkeep.
