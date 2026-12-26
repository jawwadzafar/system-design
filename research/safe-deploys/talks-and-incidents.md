# Safe deploys (step 57): talks and incidents

Researched 2026-12-26. Same question and scope as `written-sources.md`.
No talk was watched. Fetched with curl (default client name) after a
robots.txt check by script; raw text read by section or keyword.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| T1 | Anika Mukherji, "Prod Lessons: Deployment Validation and Graceful Degradation", InfoQ, page dated 2022, https://www.infoq.com/presentations/pinterest-deployment-validation-degradation/ | partial read | Official transcript: the whole canary section and the next |
| T2 | Haley Tucker, "A Sticky Situation: How Netflix Gains Confidence in Changes", InfoQ, page dated 2021, https://www.infoq.com/presentations/sticky-canaries/ | partial read | Transcript passages by keyword |
| T3 | James Governor, "Progressive Delivery", https://www.infoq.com/presentations/progressive-delivery/ | partial read | A few transcript passages. Year not recorded |
| T4 | Roy Rapoport, "Canary Analyze All The Things", https://www.infoq.com/presentations/canary-analysis-deployment-pattern/ | abstract only | Description |
| T5 | Slack, "Deploys at Slack", https://slack.engineering/deploys-at-slack/ | partial read | Deploy steps and rollback (written account) |
| I1 | Cloudflare, 2 July 2019, https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ | partial read | Timeline, deploy process, rule rollout |
| I2 | Cloudflare, 18 November 2025, https://blog.cloudflare.com/18-november-2025-outage/ | partial read | Mechanism, timeline, remediation |
| I3 | Google Cloud, 12 June 2025, https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW | partial read | Root cause and remediation |
| I4 | Cloudflare, 5 December 2025, https://blog.cloudflare.com/5-december-2025-outage/ | partial read | Mechanism, kill switch, remediation |
| I5 | CrowdStrike, Channel File 291 root cause analysis, 2024, https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf | partial read | Findings and mitigations found by keyword |
| I6 | Slack, 22 February 2022, https://slack.engineering/slacks-incident-on-2-22-22/ | partial read | Mechanism and rollout passages |

Failed or discarded:

- US SEC order on Knight Capital (2013): robots request and file answered 403.
  `could not access`; do not use the story from memory.
- Netflix TechBlog (Kayenta): refuses named AI clients. Not opened.
- Several InfoQ and USENIX addresses guessed from memory answered 404.

## What the talks teach
- T1 [verified]: canary and control take equal traffic and differ only in the
  build; dashboards give the verdict; a failure pauses and pages a person who
  rolls back or overrides. A small canary fleet (20 to 30 hosts against
  thousands) is quick to roll back.
- T2 [verified in passages]: Netflix watches playback starts per second, a
  user-facing measure; a normal canary lets a retry fall onto the old version,
  so keeping chosen users on the canary shows what they really see.
- T3 [verified in passages]: names the practice progressive delivery: a subset
  of users first, evaluate, then widen or roll back.
- T5 [verified]: about 12 deploys a day; a dogfood tier, then about 2% of
  traffic, then 10, 25, 50, 75, 100%; roll back first, investigate after.

## Real incidents

| Incident | What happened | Mechanism | Fix or lesson stated | Access |
|---|---|---|---|---|
| Cloudflare 2019 (I1) | Global outage, 27 minutes | A WAF rule went everywhere in seconds; software releases are staged, rules by design were not | Global kill switch; change the rule process | partial |
| Cloudflare Nov 2025 (I2) | Core traffic failed for hours | Permission change made a generated feature file too large; pushed network-wide every few minutes | Validate own config like user input; more kill switches | partial |
| Google Cloud 2025 (I3) | Crash loop across regions | New code went through region-by-region rollout, but the failing path needed a policy change to run; no feature flag; the policy data replicated globally at once | Flags off by default; propagate data in increments | partial |
| Cloudflare Dec 2025 (I4) | About 25 minutes, about 28% of HTTP traffic | A second change went through the non-gradual config system; the kill switch hit an untested code path | Give config the same staged, health-checked rollout | partial |
| CrowdStrike 2024 (I5) | Sensor crashes from a content update | The validator passed content the sensor could not handle (21 inputs expected, 20 supplied) | Staged rollout of content | partial |
| Slack 2022 (I6) | Outage at peak | A 25% step of an agent upgrade passed twice, then at peak triggered cache churn and database overload | Change the rollout process | partial |

Common thread [derived]: the change that hurt often was not the binary, or its
dangerous path did not run during the rollout.

## Numbers
- I1: merged 13:31, deployed 13:42, first page 13:45, kill executed 14:07,
  recovered 14:09. Propagation p99 2.29 s. Read in text.
- I3: triage within 2 minutes, cause found within 10, switch ready about 25,
  rolled out within about 40 minutes of start. Read in text.
- I4: 08:47 to 09:12 UTC. Read in text.

## Watch or read next
None watched.
- Beginner: T5, a short written account of percentage rollouts.
- Beginner: T1 transcript, canary against control.
- Senior: I3, a staged rollout that did not exercise the fault.
- Senior: T2 transcript, sticky canaries.

## Open items for the fact checker
- CrowdStrike: confirm the 21 and 20 inputs and what the RCA says on staging;
  no fleet count was read, so give none.
- I4: confirm the 28% and the order of the two changes.
- T2: read the surrounding transcript before stating retry behaviour.
