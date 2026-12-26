**Verdict: PASS**

No blocking confusion from the top through "How it fails". The fence and the steps of an actual failover are the weakest parts.

## Short answer restated

Zones already cover losing a zone, so add a region only if waiting out a regional outage costs more than running a second one, or a rule or distant users demand it. To survive a lost region, keep a small running copy elsewhere that a person switches to, accepting tens of minutes of downtime and some lost recent writes; losing no confirmed write usually takes three regions, two confirming each write.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| First: whether | "unless you need recovery within minutes or a few hours, waiting out ... may be better" | Seems to clash with the tree, where "hours of downtime OK" still leads to backups or a pilot light. I had to work out that the tree's first question already filters out those who can wait. | slowing |
| First: whether | "Your promise cannot absorb" | Which promise? I guessed an availability or uptime commitment. | minor |
| Which design | table and ladder | No rough recovery time or data loss for pilot light, warm or hot standby. "You can wait for servers to start" does not say how long, so I cannot place my limit on the ladder. | slowing |
| Decision picture and default | "Is your limit under tens of minutes?" | "Under tens of minutes" is not a number. With a 20 or 30 minute limit I do not know which branch I am on. | slowing |
| Default, step 4 | "Keep capacity, records and instructions in B" | "Records" means database rows elsewhere on the page. Here it may mean DNS records. It recurs under "The failover needs the thing that failed". | slowing |
| Rough numbers, Downtime | "recovery from one problem to take 30 to 45" | Unit is implied, and I could not tell what kind of recovery or design this describes. | slowing |
| Rough numbers, Is it worth it? | "must avoid 6 hours of outage ... after subtracting the time failover takes" | Had to re-read. I think it means net hours saved. The sum is for a full region, while the default is a small one with no figure. | minor |
| Two regions both take writes | "a lease it must renew from a majority of three places in three different regions" | What are these places (a lock service, a database, something I build)? What in A does the renewing, and how is a database made to stop writing? I could not set this up from the page. | slowing |
| Same | "three different regions" | The design is two regions, and this needs a third. I only noticed on re-reading. Neither the default nor "What it costs" says so plainly. | slowing |
| Same | "make that majority refuse A's renewals" | How? What does the person actually do? | slowing |
| Same | "Leave a wide margin between A stopping and the lease ending" | Read twice. I think A must stop itself well before expiry. How wide is wide, and how long is a lease here? | slowing |
| Same | "The number check on the locks page does not help here" | "Before you read" only says a lease is a lock that expires. I do not know what the number check is. | slowing |
| Order to rehearse | "Promote B's database", "Move users over" | "Promote" is never explained. How users are moved (DNS, load balancer, something else) is never said, so this step is not actionable. | slowing |
| What it costs, and moving back | "reconcile" | Said four or more times with no hint of what it involves: compare by hand, replay, pick a winner? | slowing |
| In plain words | "recovery time", "recovery point" | Defined, then the page says "downtime limit" and "lose writes" instead. The terms are never used again in the body. | minor |

## Terms used before or without explanation

- promise (availability commitment)
- active/active (named in the ladder before the table describes it)
- promote
- reconcile
- records (in the DNS or other sense in step 4)
- number check (locks page)
- continuity goals
- caches "start cold" (guessable)
- Going deeper only: voting copies, outbox, switchover (the last is explained by contrast)

## Check yourself

The answers are visible in the Markdown source I was given, so these were not fully blind.

1. When waiting out a lost region costs more than a second one, or a rule or distance requires it; a zone failure is no reason. Matched.
2. About 50 x 120 = 6,000 confirmed writes are missing in B; they may be recoverable from A and need reconciling. Matched. I would not have thought to mention keeping A fenced or that the figure comes from the last lag reading, though both make sense.
3. Orders made before promotion and only in A were lag; if A took orders after B was promoted, A was not fenced (split brain). Matched.

## Pictures

- **Lag diagram:** users write to A, B gets writes later, and the ones in flight are lost. Readable in light and dark. "Copied later: missing in B" could read as everything on that arrow never arriving; the text around it clears this up.
- **Decision tree:** four questions down the left, exits to the right, warm standby at the bottom. Readable in both themes. The "yes" labels sit tight above their short arrows but are legible. It answers rules and distance not at all, which the text says first.
- **Design table:** readable at phone width; narrow columns but no clipping.
- **Failover order flowchart:** clear and legible. It does not show the lease wait inside "Fence region A".

## Where I would stop

After "The default, spelled out" on a first sitting. By then I had a complete and, as far as I can tell, consistent answer about whether and which. The one thing hanging is step 5, which points forward to the lease. I did read through "How it fails".

## Layers

Everything through "How it fails" can be followed. The lease passage needed the most re-reading. "Going deeper" mostly holds; "voting copies", "agreement across the continent" and the outbox paragraph are the places I half lost the thread.

## Three changes that would help most

1. Make the fence concrete: what the three places are, that one is a third region, who refuses renewals and how, and roughly how long the lease and margin are.
2. Say how the failover steps are done at a high level: what "promote" means, how users are moved, what "records" are, and what reconciling involves.
3. Give rough downtime figures for each design and replace "under tens of minutes" with a clear threshold.
