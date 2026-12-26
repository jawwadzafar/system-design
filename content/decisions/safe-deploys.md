---
title: "How do you ship a change without betting the system?"
slug: safe-deploys
type: decision
stage: strategies
learned:
  - "Choose between a rolling update, blue-green, canary waves and a feature flag for a given change."
  - "Write a stop rule with limits, a comparison, a minimum sample and a minimum wait."
  - "Check whether a change can be rolled back, and split it into two releases when it cannot."
summary: "Ship code, configuration, data and flags to a small part first, judge it by a rule written beforehand, widen in stages, and make sure the old version can cope with what the new one leaves behind."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/safe-deploys/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/safe-deploys/comprehension-1.md
last_reviewed: 2026-12-26
---

# How do you ship a change without betting the system?

## The short answer

**A little at a time, with a rule for stopping written before you start.**

By default, give code, configuration and data changes to a few servers or
users first. Compare them with the old version running alongside, widen in
stages, and go back automatically when the rule fails. Put risky features
behind an off switch.

Before shipping, ask: can the old version still work with what the new one
leaves behind, meaning what it writes, removes or changes? If not, split into
two releases. Shorten the stages only when a mistake would be
small and quickly undone.

## Before you read

- [How do you change a schema safely?](schema-changes.md): old and new code
  must both work during a change.
- [How good does it need to be?](choose-slos.md): measure what users feel.

## In plain words

A restaurant with a new sauce does not put it on every plate at once. A few
tables get it, someone watches what comes back, and the old recipe stays within
reach.

Software does the same. A **rollout** is the time during which a new version
replaces the old one. Giving it to a small part first and judging the result
before going on is a **canary**. Going back to the old version is a
**rollback**.

```mermaid
flowchart TD
    A["Change a small part"] --> B["Compare with old"]
    B --> C(["Within the<br/>limits?"])
    C -- "yes" --> D["Widen one stage"]
    C -- "no" --> E["Roll back"]
```

Tests before release cannot reproduce everything in production, the live system
your users touch. A change applied everywhere at once puts its defects
everywhere at once. A staged change limits how many people meet the defect, and
for how long.

It does not remove the defect. It works only if three things are true. The
small part runs the new behaviour. You can see it going wrong. Going back
repairs the damage.

The rest of this page is about choosing how to widen, and about the cases where
one of those three is false.

## When to choose what

### First: count every kind of change

Code is one way to change what a system does. So are a configuration value, a
data file the code loads, and a **feature flag**, a setting that turns a
behaviour on or off without a new release. Google's book of reliability
practice reports that pushes of programs or configuration trigger most of its
incidents. Give each kind a staged path.

### Then: pick how the new version goes out

These combine. A canary can be the first step of a rolling update.

| Method | What happens | Choose it when |
|---|---|---|
| **Rolling update** | Replace servers in batches while the rest serve | The usual way to replace servers; judge the first batch as a canary |
| **Blue-green** | Build a second full copy, then switch traffic to it | You want a quick switch back and can pay for both |
| **Canary, then waves** | Judge a small share before each widening | The usual way to judge; more waves when harm would be larger |
| **Feature flag** | Ship the code switched off, turn it on separately | One behaviour needs its own off switch |

A rolling update or a blue-green switch on its own compares nothing with the
old version, and blue-green moves every user at once. The judging is what you
add: with blue-green, send a small share of traffic to the new copy and compare
before switching the rest. A blue-green switch also does not copy your database. Both sides share it, or it
needs its own plan.

### Widen in waves

Amazon describes starting with one server, then one zone (a separate site in a
region) or one cell (a self-contained slice of the service), then more regions
in growing groups, with waiting time between. Slack described an internal
audience first, then about 2% of traffic, then 10, 25, 50, 75 and 100%.

### Write the stop rule before the rollout

- **What you watch.** A few measures close to user harm, such as failed
  requests and slow requests. A Netflix engineer described watching how many
  videos start playing each second.
- **Against what.** A **control**: old-version servers measured at the same
  time. Before-and-after comparisons mix your change with the time of day.
- **An absolute limit too.** A fixed threshold the new version must stay under,
  whatever the control shows. The two groups share databases and other
  services, so a bad canary can hurt both and they still look alike.
- **How much evidence.** A minimum number of requests and a minimum wait.
- **What happens.** A breach rolls back automatically, which is safe only if
  the check below has passed. If going back is unsafe, stop widening, page a
  person and fix forward (ship a corrected version). Too little data means
  hold, not pass.

For example, with made-up numbers: after at least 3,000 requests and 1 hour,
roll back if the new version's failure rate is more than 0.5 percentage points
above the control's, or above 2% whatever the control shows.

### Check that you can go back

Ask the question from the short answer. Suppose the new version saves records in a new format, and you roll back. The
old code now meets records it cannot read. Amazon reports that changes of data
or message format are its commonest reason a rollback was not possible.

So release twice. First ship code that can read the new format but still writes
the old one. Confirm every server has it, and wait; Amazon waits days. Then
ship the code that writes the new format. Test upgrade and rollback.
From then on, roll back no further than the first release: older code cannot read the new
records.

A removal splits too. If you drop a column, field or endpoint that the
old code uses, stop using it in one release and remove it in a later one. A rename is
an addition and then a removal, and takes more releases. See
[schema changes](schema-changes.md) for the database case.

### The decision in one picture

[Rough numbers](#rough-numbers) shows how to answer the second question.

![Three questions about a change. Can the old version still work with what the new one leaves behind? If no, split into two releases. Will a small share show a fault in time? If no, wait longer or widen the share, keep a tested off switch, then check the limits. Is there enough data, and is it within the limits? With too little data, hold. On a breach, roll back and then investigate. If yes, widen one stage and ask about the limits again.](../assets/safe-deploys/decision.svg)

## What it costs

- **Time.** Amazon says its typical pipeline takes four or five business days
  to reach all regions. It speeds urgent changes with senior review, keeping
  the same stages. Urgency alone is no reason to shorten them.
- **Two versions at once.** Every interface and stored record must work for
  both, for as long as the rollout lasts.
- **Capacity.** Servers being replaced are not serving, so you need slack or
  extra servers. Blue-green needs a second environment.
- **Flag debt.** Each flag adds combinations to test. Remove release flags soon
  after the feature is on.
- **Measurement.** Someone has to build the comparison and keep its limits
  honest. Noisy limits teach people to override them.
- **Some users still get the bad version.** Staging shrinks the number; it does
  not make it zero. Think about who is in the first group.
- **Waiting releases.** Releases queue through the same stages (a pipeline),
  so a newer one may wait behind an older one, and an urgent fix needs a way
  through.

## Rough numbers

**How much harm.** Google's example: a canary on 5% of traffic failing 20% of
its requests is a 1% failure rate overall. Extending that to time, with evenly
spread traffic, a total failure for 10 minutes costs:

- on everyone: 10 minutes of full outage;
- on 5%: 0.05 × 10 = 0.5 minutes of full outage.

**How much evidence.** Suppose a bug breaks 1 request in 1,000, and the canary
gets 1 request a second. That is one failure every 1,000 seconds, about
17 minutes, on average. A five-minute check will usually see nothing.

Even 3,000 requests, or 50 minutes, leave about a 5% chance of no failure at
all (0.999 multiplied by itself 3,000 times), if failures are independent. And
seeing one failure proves little when the old version also fails sometimes.
Telling two close error rates apart takes far more requests. We did not
research the statistics, so we give no formula.

**Amazon's typical waits**, from 2020: at least 1 hour after each one-server
stage, at least 12 hours after the first regional wave, and at least 2 to 4
hours after later ones. A one-server stage typically takes at most 10% of a
zone's or region's requests.

**Little traffic?** At 1 request a minute, those 3,000 requests take 50 hours.
If the service as a whole gets more than 1 request a minute, give the canary a
larger share. Otherwise
wait longer, or send test requests of your own. If neither gives
enough, say that the canary checks only for loud failures, and rely on a quick way back.

## How it fails

### Rolling back does not repair

The old code returns, but bad data the new code wrote remains, and emails it
sent stay sent.

*Spot it:* before release, list what the new version writes or sends.
*Defence:* for a new format, release the reader first. For the rest, limit who
gets the new behaviour, and plan a forward fix or a data repair.

### A change takes a side door

Cloudflare reported that in July 2019 a new firewall rule, a pattern for
blocking hostile requests, caused a global outage of 27 minutes. Its software
releases went out in stages; these rules, by design, went everywhere in
seconds.

CrowdStrike's 2024 analysis describes a content update that passed its checker,
although the software on customers' machines could not handle it, and crashed
them. Staged rollout of content was among its answers.

*Spot it:* list every way production behaviour can change. *Defence:* check
your own generated files as strictly as user input, stage them, and keep the
last good version to return to.

### The stage passes without running the fault

Google reported that in June 2025 new code had gone out region by region, but
the faulty path ran only when a certain kind of policy data arrived. When it
did, the data spread to all regions at once and the service crashed repeatedly.
The code had no flag.

Load can hide a fault too. Slack reported that in 2022 two earlier 25% steps of
an upgrade had passed; the third, at peak, helped set off a database overload.

*Spot it:* ask whether the canary executed the new path, under real load.
*Defence:* new paths off by default, data released in steps, and a stage that
covers a busy period.

### The alarm cannot see it

A small share may not move a service-wide alarm.

*Defence:* alarm on the new servers' own measures.

### The off switch has not been tried on this case

A **kill switch** is a setting that disables a feature quickly. Cloudflare
reported that in December 2025 it used one to turn off a rule, through a configuration system with no gradual rollout. Kill switches
had never been used on this kind of rule. It reached an untested code path, and about 28% of Cloudflare's web traffic was affected for
about 25 minutes.

*Defence:* exercise the switch in both positions, and stage switch changes
unless the emergency is worse than the risk.

## Going deeper

**Which measures may trigger a rollback?** Google's book warns that processor
use is noisy and prefers measures of user harm, perhaps no more than a dozen.
Amazon also rolls back on processor, memory and disk. Our reading: resource
limits catch slow damage early, at the price of false alarms.

**Who decides.** Amazon often rolls back on alarms before a person arrives. A
Pinterest engineer described a failed canary pausing the release and paging
someone, who rolls back or overrides. Automatic is faster; a person can tell a
real fault from noise, if one is awake.

**Sticky canaries.** In an ordinary canary, a user's retry may land on an old
server. A Netflix talk described keeping chosen users on the canary, to see
what they really experience. The harm to those users is not diluted, so choose
the group with care.

**Valid is not safe.** A Facebook paper looked at three months of serious
incidents: 16% involved configuration. Of those, 42% were plain mistakes, 36%
subtle ones and 22% valid changes that exposed a code bug. Its automated canary
compared error logs from 20 servers with the rest, and stopped a bad
configuration.

**Error handling is the untested path.** A 2014 study of 198 failures in five
distributed data systems found that 92% of the catastrophic ones came from
mishandling errors that the software had signalled and could have survived.
A canary with no errors may never run that code.

**Smaller releases.** Google and the DORA research programme both point to
small, frequent changes: fewer suspects and less to undo. We think stages that
take days can push the other way, towards bundling. Our advice: let several small changes
travel the pipeline one behind another, but judge only one change at a time on
any group of servers.

## Check yourself

<details>
<summary>1. What does a stop rule need?</summary>

A few measures close to user harm, a control running at the same time, an
absolute limit, a minimum number of requests and wait, and what happens on a
breach or too little data.

</details>

<details>
<summary>2. A new version stores a date in a new format. Your canary is ready. What do you do first?</summary>

Ask whether the old version can still work with what the new one leaves behind.
It cannot read the new dates, so release the code that
reads both first, confirm it is everywhere, wait, then release the writing.

</details>

<details>
<summary>3. A canary ran for an hour with no errors, yet the feature broke everywhere when a customer setting changed. What went wrong?</summary>

The canary never ran the new path. Keep it off by default, turn it on for a few
with test data, and release that setting in stages too.

</details>

## Read or watch next

- **Google, "Canarying Releases"** (about 30 minutes). Building and judging a
  canary.
  [Read](https://sre.google/workbook/canarying-releases/)
- **Liguori, "Automating safe, hands-off deployments"** (about 25 minutes). A
  whole pipeline with its waits.
  [Read](https://aws.amazon.com/builders-library/automating-safe-hands-off-deployments/)
- **Pokkunuri, "Ensuring rollback safety during deployments"** (about 20
  minutes). The two-step release.
  [Read](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/)
- **Hodgson, "Feature Toggles"** (about 30 minutes). Kinds of flag and their
  upkeep.
  [Read](https://martinfowler.com/articles/feature-toggles.html)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. Figures were not
seen. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Google, *The Site Reliability Workbook*, [Canarying Releases](https://sre.google/workbook/canarying-releases/) | partial read: principles through non-interactive systems | Pushes and incidents; tests and production; canary; control; few measures; shared backends; slow and load faults; one at a time; 5% example; flags; small releases |
| Liguori, [Automating safe, hands-off deployments](https://aws.amazon.com/builders-library/automating-safe-hands-off-deployments/), Amazon Builders' Library, 2020 | partial read: pipelines, waves, rollback, bake time | Waves; automatic rollback; new-server alarms; resource measures; one server's share; waits; four or five days; urgent changes; flags and configuration staged |
| Pokkunuri, [Ensuring rollback safety during deployments](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/), 2019 | partial read: introduction through upgrade-downgrade testing | Format changes; old and new together; reader first, then writer; not rolling back past the reader release |
| Hodgson, [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html) | partial read: release and ops toggle passages | Flags; short lives; test combinations |
| Fowler, [Blue Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html) | partial read: switching, rollback and database passages | Blue-green; the database |
| Kubernetes, [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) | partial read: rolling update passages | Rolling update |
| Tang and others, [Holistic Configuration Management at Facebook](https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/008-tang.pdf), SOSP 2015 | partial read: canary service, incidents | The 20-server canary; incident shares |
| Yuan and others, [Simple Testing Can Prevent Most Critical Failures](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf), OSDI 2014 | partial read: abstract, introduction, findings | Error handling figures |
| DORA, [software delivery metrics guide](https://dora.dev/guides/dora-metrics/) | partial read: definitions and batch size | Small releases |
| Slack, [Deploys at Slack](https://slack.engineering/deploys-at-slack/) | partial read: deploy steps and rollback | Slack's stages; roll back, then investigate |
| Mukherji, [Deployment Validation](https://www.infoq.com/presentations/pinterest-deployment-validation-degradation/), InfoQ, 2022 | partial read: canary section of the transcript | Pause, page, roll back or override |
| Tucker, [Sticky canaries](https://www.infoq.com/presentations/sticky-canaries/), InfoQ, 2021 | partial read: transcript passages | Playback starts; retries; keeping users on the canary |
| Cloudflare, [2 July 2019 outage](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/) | partial read: timeline and rollout | The firewall rule |
| Cloudflare, [18 November 2025 outage](https://blog.cloudflare.com/18-november-2025-outage/) | partial read: mechanism and remediation | Checking own configuration like user input |
| CrowdStrike, [Channel File 291 analysis](https://www.crowdstrike.com/wp-content/uploads/2024/08/Channel-File-291-Incident-Root-Cause-Analysis-08.06.2024.pdf), 2024 | partial read: findings and mitigations | The content update |
| Google Cloud, [incident report, 12 June 2025](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | partial read: root cause and remediation | The unexercised path; flags off by default; data in steps |
| Slack, [Slack's Incident on 2-22-22](https://slack.engineering/slacks-incident-on-2-22-22/) | partial read: mechanism and rollout | The 25% step |
| Cloudflare, [5 December 2025 outage](https://blog.cloudflare.com/5-december-2025-outage/) | partial read: mechanism and remediation | The kill switch |

**Our own reasoning, not taken from a source:**

- The example stop rule and its numbers.
- The sauce comparison, and the three conditions for staging to work.
- When to choose each method in the table, and the default.
- Treating too little data as hold, not pass, and fixing forward when going
  back is unsafe.
- That a rolling update or blue-green switch alone judges nothing.
- Applying the split to removals and renames.
- The arithmetic over time, the 1 in 1,000 example and the low-traffic options.
- That rolling back leaves written data and sent messages, and the repairs.
- Listing every way behaviour can change; asking whether the canary ran the
  new path; covering a busy period.
- Exercising switches, and when to skip stages for a switch.
- The capacity, measurement and waiting-release costs.
- That a canary with no errors may never run the error-handling code, and that
  long stages can push towards bundling.
- The readings of resource limits and automatic rollback, the caution on sticky
  canaries, and the advice on small changes in a slow pipeline.

The research notes for this page are kept in the project repository.
