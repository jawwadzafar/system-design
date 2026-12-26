# Multi-tenancy (step 60): talks and incidents

Researched 2026-12-26. Nothing was watched. Text fetched with curl after a
robots check (default client name).

## Source access log

| ID | Source | Access | How and what |
|---|---|---|---|
| T1 | Meenakshi Jindal (Netflix), *Survival Strategies for the Noisy Neighbor Apocalypse*, QCon New York 2023, InfoQ, 40:15, https://www.infoq.com/presentations/noisy-neighbor/ | partial read | Raw page transcript; opening part of each paragraph |
| T2 | Athreya Chandramouli (Google), *The Isolation Paradox*, SREcon26 EMEA, https://www.usenix.org/conference/srecon26emea/presentation/chandramouli | abstract only | Abstract page; slides and video not opened |
| I1 | Atlassian, *Post-Incident Review on the April 2022 outage*, https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage | partial read | Raw text; summary, cause, restoration and learnings passages |
| I2 | OpenAI, *March 20 ChatGPT outage*, 2023, https://openai.com/index/march-20-chatgpt-outage/ | partial read | Raw text; what was exposed, the bug, fixes |
| I3 | Wiz, *ChaosDB*, 2021, https://www.wiz.io/blog/chaosdb-how-we-hacked-thousands-of-azure-customers-databases | partial read | Raw text; impact and attack outline. Written by the finders, not by Microsoft |

## What each source teaches

- T1 [verified: transcript passages]: splits multi-tenant setups into shared
  compute with separate data and fully shared; strategies are preventive,
  diagnostic (tag metrics with tenant identity) and corrective (slow one tenant,
  for example by moving its asynchronous work to a secondary path). Also warns
  that retries amplify a noisy tenant.
- T2 [verified: abstract]: aggregate metrics can hide that one client is
  failing; isolating clients removes shared spare capacity and shared recovery
  coordination.

## Real incidents

- Atlassian, April 2022 (I1) [verified]: a script meant to delete a legacy app
  was given site identifiers and deleted 883 sites (775 customers) between
  07:38 and 08:01 UTC. Single sites could be restored, but there was no
  capability for restoring a large batch together. Outage up to 14 days; no
  customer lost more than five minutes of data. Fixes include universal soft
  delete and automated multi-site restore. Lesson for the page [derived]:
  practise restoring one tenant, and many tenants, without rewinding others.
- ChatGPT, March 2023 (I2) [verified]: a bug in the redis-py asyncio cluster
  client let cancelled requests leave a shared connection returning another
  request's data. Some users saw others' chat titles; payment details of 1.2%
  of Plus subscribers active in a nine-hour window may have been visible. Fixes
  included checking that cached data belongs to the requesting user. Lesson
  [derived]: isolation must cover caches and connections, not only tables.
- ChaosDB, 2021 (I3) [verified as the finder's account]: flaws in a notebook
  feature of Azure Cosmos DB let researchers obtain other customers' primary
  keys, giving full read and write access.

## Numbers

All in the incidents above, read in raw text with their dates and conditions.

## Watch or read next (none watched)

- Beginner: T1, 40 minutes, concrete noisy-neighbour practice.
- Senior: I1, long, how recovery fails per tenant.
- Senior: T2 slides, not opened here; the abstract states the trade-off.

## Open items for the fact checker

- Re-read the OpenAI wording on the 1.2% figure and the nine hours.
- T2 is abstract only; do not attribute more than the abstract says.
