# Fact check: multi-region, round 1

**Verdict: FAIL**

Three claims are not supported. Checked 2026-12-26 against the pages and PDF themselves.

Counts: supported 37, supported with a wording fix 10, not supported 3, could not verify 0, own inference 17 (of 67).

## Fixes that matter most

1. #28: cut the InfoQ 40% figure. It is about a cloud provider building a region.
2. #36: 'of the year' must be 'of the year's downtime allowance'.
3. #62: cut or label 'exercised every day'.
4. #57: say Form3's US standby is on another cloud; #60: the outbox split was part of work in progress.
5. #35: AWS's 15 minutes is a floor.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Several zones in one region survive a lost zone | Short answer | supported | AWS DR options page, strategy choice; redundancy page | - |
| 2 | Add a region for downtime cost, data rules or distant users | Short answer | own inference | Labelled (grouping, order); parts in F1, AWS DR options page, Google | - |
| 3 | Default is a warm standby a person switches to; can lose recent writes | Short answer, summary | own inference | Labelled; lag per AWS fundamentals 2 | - |
| 4 | No confirmed write lost needs synchronous copies, typically three regions, slower writes | Short answer | supported | AWS fundamentals 2, synchronous paragraph | - |
| 5 | Pointers: zones, regions, planes; lag; a lease expires | Before you read | supported | Linked pages exist and cover these | - |
| 6 | Distance delays messages; wait or run behind | In plain words | supported | AWS fundamentals 2 | - |
| 7 | Recovery time and recovery point definitions | In plain words | supported | AWS fundamentals 1 | - |
| 8 | Helps with fire, power, regional service; not bad code, setting, write or delete; backups still needed | In plain words | supported | AWS DR options page covers corruption and deletion; the bad code or setting part is sound reasoning | - |
| 9 | Picture: late writes lost if A is lost (lag.svg, alt, desc) | lag.svg | supported with a wording fix | AWS fundamentals 2: pending writes are unavailable and need reconciling | 'lost if A is lost' -> 'missing in B'. Alt and desc are fine |
| 10 | Most availability and continuity goals fit one region | Whether | supported | AWS fundamentals 1, key guidance | - |
| 11 | Unless recovery is needed in minutes or a few hours, waiting may be better | Whether | supported | AWS fundamentals 1 | - |
| 12 | Reasons: downtime; law or contract; distant users | Whether | supported | AWS fundamentals 1; AWS DR options page (regulatory); Google, use cases | - |
| 13 | Try a CDN for distant readers; a near region with copies leaves writes travelling | Whether | own inference | Labelled; AWS fundamentals 2 supports the mechanics | - |
| 14 | Ladder, cheapest first; hot standby as a variant | Which design | supported | AWS DR options page | - |
| 15 | Table: what each design has in region B | Table | supported | AWS DR options page | - |
| 16 | Table: 'consider it when' column, warm standby default | Table | own inference | Labelled | - |
| 17 | Pilot light needs switching on; warm standby serves at reduced capacity, then grows | Which design | supported | AWS DR options page, pilot light against warm standby note | - |
| 18 | AWS: if you pay for a full environment, using it usually makes sense | Which design | supported with a wording fix | AWS DR options page: it says most customers find this | 'AWS says most customers find that...' |
| 19 | Last writer wins; home region per record | Which design | supported | AWS DR options page, write global and write partitioned | - |
| 20 | Active/active is mostly a data question | Which design | own inference | Reasonable; AWS fundamentals 2 lists routing, sessions, idempotency too. Not in the ledger's own-reasoning list | Add to the list |
| 21 | Asynchronous: fast writes, stranded writes to reconcile | May a write be lost | supported | AWS fundamentals 2 | - |
| 22 | Synchronous: already elsewhere; typically three regions, two needed | May a write be lost | supported | AWS fundamentals 2 | - |
| 23 | With two regions, losing either forces stop or unprotected | May a write be lost | own inference | Labelled; holds | - |
| 24 | Decision picture, alt and SVG desc | decision.svg | own inference | Labelled; matches the text. 'Only distant readers' and hot standby/active-active are simplified away, acceptable for a default | - |
| 25 | Default steps: zones, one writer, backups in B | Default | own inference | Labelled | - |
| 26 | Failover needs nothing in A; no cross-region service calls | Default | supported | AWS fundamentals 3, key guidance | - |
| 27 | Typical multi-region setup can cost about twice | What it costs | supported | AWS fundamentals 1 and 4.f | - |
| 28 | InfoQ: about 40% more infrastructure for a new region | What it costs | not supported | InfoQ, Asthana, 10 Jul 2026, key takeaways and cost anatomy. The figure is incremental infrastructure cost, relative to the existing footprint, for a hyperscaler launching a new cloud region (hardware, facilities, inter-region network, service launches). One author's programme, no method given. It is not what a customer pays to add a region | Cut it, here and in the ledger. It cannot be set beside AWS's 'twice' |
| 29 | AWS: synchronous can raise write latency tenfold | What it costs | supported | AWS fundamentals 2: an order of magnitude | - |
| 30 | Readers away from the primary see old values; Facebook sent some reads to primary | What it costs | supported | NSDI 2013, across regions: remote markers | - |
| 31 | Everything exists twice; one region at a time; watch from outside, including lag | What it costs | supported | AWS fundamentals 4, 3.d, 4.a-4.c | - |
| 32 | Rehearsal costs time, risk and people | What it costs | supported with a wording fix | AWS fundamentals 4 4.f supports time and opportunity cost; the risk to users is ours | Label the risk as ours, or leave it to the list |
| 33 | Failback: reconcile, then move back | What it costs, How it fails | supported | AWS fundamentals 2 and 4 | - |
| 34 | 99.99% of a year is about 52.6 minutes | Rough numbers | supported | 0.0001 x 525,600 = 52.56; F1 table says 52.60 | - |
| 35 | AWS: notice, decide, act can take 15; recovery 30 to 45 | Rough numbers | supported with a wording fix | AWS fundamentals 1: at least 5 minutes to detect plus another 10 to engage, decide and act; 30 to 45 is 'not unusual' for a single issue | 'at least 15 minutes', and 'it is not unusual for recovery to take 30 to 45' |
| 36 | A 45-minute recovery is 45/52.6, 'about 86% of the year' | Rough numbers | not supported | Arithmetic: 0.856 of the yearly downtime allowance, not of the year (86% of a year is about 314 days) | 'about 86% of the year's downtime allowance' |
| 37 | 200 writes/s: 1 s lag = 200; 5 min = 60,000; lag can grow in the fault | Rough numbers | own inference | 200x1, 200x300 correct; labelled. Confirmed writes assume asynchronous copy | - |
| 38 | Cosmos DB strong, p99: twice farthest round trip + 10 ms; 70 ms gives 150 | Rough numbers | supported | Microsoft, consistency levels, latency; 2x70+10=150 | - |
| 39 | 100,000 v 200,000 a month; 200,000 an hour down; 6 hours to break even | Rough numbers | supported with a wording fix | 1,200,000/200,000 = 6. Assumes the second region removes the whole outage | Say 'must avoid 6 hours', net of the time failover itself takes |
| 40 | No trustworthy figure for region failure frequency | Rough numbers | own inference | A statement about this research; acceptable | - |
| 41 | Split brain description | How it fails | supported | Standard definition; scenario is illustrative | - |
| 42 | Fence; lease from a majority of three locations; wait past expiry; stall can overrun; storage checks a number | How it fails | own inference | Labelled; agrees with the distributed locks page | - |
| 43 | A false failover costs data and time; automate action, people trigger | How it fails | supported | AWS DR options page (manual initiation); AWS fundamentals 4 4.d | - |
| 44 | Name a decider and deadline | How it fails | own inference | Labelled | - |
| 45 | Two Form3 engineers, 2026 talk, gave the test: much longer than rehearsed failover, counting failback | How it fails | supported | InfoQ transcript, US failover runbook section (McFarlane presents it); QCon London 2026 | - |
| 46 | They did not fail over in Oct 2025; judged it would have made the customer's outage longer | How it fails | supported | Same section. They add it was probably right | - |
| 47 | Dec 2021: congestion hit control planes, monitoring, and tooling to move the status page | How it fails | supported | AWS message 12721 | - |
| 48 | Fail over with data plane only, everything already in B | How it fails | supported | AWS DR options page; AWS fundamentals 3 | - |
| 49 | Standby lacks quotas, secrets, certificates, has a dependency only in A | How it fails | supported | AWS fundamentals 3 and 4 | - |
| 50 | Cloudflare 2023: thundering herd at DR site; newer products had no tested recovery | How it fails | supported with a wording fix | Post mortem, disaster recovery: products not stood up tended to be newer ones without a fully implemented and tested procedure | 'some products, mostly newer ones, had no fully tested recovery' |
| 51 | Take A away on purpose; capacity first, move in steps, cold caches | How it fails | own inference | Testing by removal is in AWS DR options page; moving in steps is labelled | - |
| 52 | Failover order and diagram; moving back | How it fails | own inference | Labelled; consistent with the text | - |
| 53 | Google 2023: leak, fire; two of three replicas in one building; quorum and control plane lost | Going deeper | supported | Incident report, summary and root cause | - |
| 54 | DynamoDB default copies later, last writer; strong waits for another region, no acknowledged loss | Going deeper | supported | How global tables work, consistency modes | - |
| 55 | Oct 2025: global table customers used other regions, long lag | Going deeper | supported | AWS message 101925; lag was to and from us-east-1 | - |
| 56 | Aurora planned switchover loses no data; differs from failover | Going deeper | supported | Aurora Global Database page; the rehearsal inference is labelled | - |
| 57 | Form3 US: East Coast primary, West Coast standby from backups | Going deeper | supported with a wording fix | Transcript: the primary is AWS East and the standby is Google Cloud West, a cross-cloud move. The page omits this, which changes what the case shows | Say the standby is on a different cloud provider |
| 58 | Because agreement across the continent would have broken delay targets; accepted downtime and loss | Going deeper | supported with a wording fix | Speaker: spreading the quorum design could easily use up their SLAs; customers accepted downtime and some loss | 'could easily have broken'; 'its customers accepted' |
| 59 | After the outage, restore was the bottleneck; they started on continuous copying | Going deeper | supported | Transcript; described as work in progress | - |
| 60 | Form3 copied records but not the outbox | Going deeper | supported with a wording fix | Transcript: a design decision inside that work in progress, between clouds | 'In that work, still in progress, they planned to copy...' |
| 61 | Rippling engineer: each company wholly in one region, routed by company | Going deeper | supported with a wording fix | Strachan 2023: an indivisible unit; Rippling was then still building EU, UK and Canadian residency | 'described a design they were building' |
| 62 | 'Each region then has real users, so it is exercised every day' | Going deeper | not supported | Not in the transcript passages (design, routing, do-the-same-thing sections, Q&A searched). The talk says to use the same code path for every request so it is tested; it makes no claim about regions being exercised daily. Reads as his claim | Cut, or mark as our inference |
| 63 | Does not say where a company goes if its region is lost; rare cross-region paths decay | Going deeper | supported | Talk is about residency, not recovery; rarely used paths section | - |
| 64 | Check 1 | Check yourself | own inference | Matches the page | - |
| 65 | Check 2: 50 x 120 = 6,000 | Check yourself | own inference | Correct | - |
| 66 | Check 3: split brain or lag | Check yourself | own inference | Holds | - |
| 67 | Read-next descriptions; times are estimates; talk not watched | Read or watch next | supported | All four open and match | - |

## Ledger

- Access levels match the research log and none overstates. No claim rests on memory or a secondary summary. No talk or video is implied watched.
- Raise, by the fact checker: AWS fundamentals parts 1 to 4 were read as full text here (figures not seen). This covers 4.d, which is past what 'the opening of each' suggests.
- InfoQ row: name the author (Uttara Asthana) if the source stays for distant users, and drop 'the 40% figure'. The article also argues for CDN and routing work before a new region.
- Rippling row: the talk's title is 'Understanding Architectures for Multi-Region Data Residency'; the ledger shortens it.
- The own-reasoning list should include 'active/active is mostly a data question' and the rehearsal risk.

## Links

All 17 external addresses returned 200 and are the pages described. Internal page links point to existing files. No robots file on those hosts names AI clients.

## Honesty rules

No copied text or figures. Sums are marked with 'suppose'. Incidents are first-party.

## Not checked

- The pictures were checked from their SVG source (text, labels, coordinates); no renderer was available, so layout was not viewed.
- Figures inside sources were not viewed. No video was watched.
