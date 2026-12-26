**PASS**: no blocking confusion from the top through "How it fails".

# Comprehension review, round 1: How many copies, and where?

## Short answer, restated

Run enough spare capacity, already switched on, that losing one failure domain (normally a zone) still leaves enough for peak load, and keep a current copy of the data in another zone, using three zones if the store votes by majority. One zone with tested outside backups is enough if hours of downtime and some lost writes are acceptable, a second region is for surviving the loss of a region, and copies that share a cause of failure protect less than their number suggests.

## Confusions

| Section | Words | What I did not understand | How bad |
|---|---|---|---|
| How many servers | "Running one more is N + 1, two more is N + 2" | It is not tied to the zone formula that follows. I could not tell whether N + 2 is a second rule, an extra on top of z ÷ (z − 1), or only background. | slowing |
| How many servers, then What it costs | "Count N at a load you are content to run at during an outage" and "keeping each below about two thirds of what load tests show it can take" | The first says N already has whatever headroom I want. The second implies N is counted at 100% of the tested maximum. I had to re-read to reconcile them. | slowing |
| Have the spare running already | "The same goes for ... caches and connection limits: each must carry the full load" | How a connection limit carries load, or what I should set it to, is not said. | slowing |
| Data is a different problem | "or let it stop waiting ... Before it switches by itself, something must make sure" | Which "it" is which (primary, standby, the system). "Something must make sure" gives me nothing to do or look for. | slowing |
| Data is a different problem | "Majority vote (a quorum). 2f + 1 copies survive f failures" | Why a majority is needed is not said here and quorum is not in "Before you read". The table still let me apply the rule. | minor |
| Decision picture | "Second region (a later step)" as an end branch | It reads as an alternative to "several zones". The short answer says "add a second", so I had to guess that the second region comes on top of zones. | slowing |
| Decision picture | "Data: standby or majority of zones" | The text is about a majority of copies spread over zones. "Majority of zones" is a different phrase and made me stop. | minor |
| Which failure, then Rough numbers | "99.99% for several zones" and later "two zones ... to 99.91% ... do not read 'several zones' as meeting it" | Which figure do I plan with? The difference between a design target and a combination of service agreements is only half explained. | slowing |
| Rough numbers | "one zone comes to 99.78% without even counting the database, which has no agreement there; two zones, database included" | Why the database has no agreement in one zone, and whether the two figures can be compared at all. | slowing |
| Rough numbers | "about 4.4 minutes, not under 3 seconds" | "Under 3 seconds" appears before I was told it is the fully independent case. I worked it out, and the chart below confirms it. | minor |
| A zone is half broken | "parts of its system disagreeing about which servers were up" then "your health checks see health while users see failure" | The story is about disagreement, the definition about checks passing. I had to join them myself. | slowing |
| Recovery eats the spare capacity | "long waits let the trouble spread to the region's control plane" | Who was waiting, on what, and why that reached the control plane. Asserted, not explained. | slowing |
| Going deeper | "for the larger encodings", "copies or fragments" | Lost here: encodings and fragments are never introduced. | slowing |
| Going deeper | "at each of N services" | N meant the number of servers earlier. | minor |

## Terms used before or without explanation

- failover, fail over (used in "What it costs" and "How it fails"; I took it to mean the switch to the standby)
- quorum (given only as "majority vote")
- fleet (title learning list and Going deeper)
- rack, switch, cluster (guessable)
- service agreement
- node, encodings, fragments, rack-aware (Going deeper)
- sharding (only "shuffle sharding" is described)

## Check yourself

1. Enough to lose a zone and still carry the peak, with the spare already running; a current data copy in a second zone, or a majority across three. **Matched.**
2. 10 ÷ 2 = 5 per zone, 15 in total. **Matched.**
3. Losing zone A leaves 2 of 5, which is not a majority; place them 2 + 2 + 1 over three zones. **Matched.**

## Pictures

- **Zones:** two copies in one zone are both lost; split over two zones, one survives. Clear and readable at phone width, light and dark.
- **Decision:** two yes/no questions, then zones split into stateless and data. Readable in both themes. The second region branch is ambiguous (see above).
- **Shared cause chart:** one copy 43.2 minutes, two with some shared failures 4.4, two independent almost nothing. Readable in both themes; the third bar is a sliver, but its label carries it.

The three tables also fit the phone width.

## Where I would stop

After "The decision in one picture". By then I had a usable and, as far as I can tell, consistent rule. I would have missed that several zones need not meet 99.99%, which only appears at the end of "Rough numbers", and the warnings in "How it fails".

## Layers

I could follow everything through "How it fails", with the re-reads listed above. "Going deeper" lost me at "larger encodings" in its first paragraph; the rest I could follow with effort.

## Three changes that would help most

1. Say how N + 1 and N + 2 relate to the per-zone sizing, and make "Count N at a load..." agree with the "two thirds" figure.
2. Make clear, in the decision picture, that a second region is added to several zones and does not replace them.
3. Sort out the availability figures: which of 99.99% (design target) and 99.91% (combined example) a reader should plan with, and why the one-zone case leaves out the database.
