PASS

# Comprehension review, round 1: A metrics pipeline

No blocking confusion from the top through "Where designs go wrong" (this page's "How it fails"). Step 5, and the forwarding paragraph in step 7, cost the most re-reading.

## Short answer, restated

Run two identical, independent machines that each pull every instance, keep 15 days of raw data and 5-minute per-service summaries for 400 days, and evaluate all alerts, with series limits to protect memory. Send alerts to a hosted pager, and have each machine send a constant heartbeat to an outside watcher that pages when it stops.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Step 4 | "history store on its own machine" | What it is. Another Prometheus, a different product? Later I must "require" it to drop duplicates and accept old times, and I do not know what to pick or how to set it. | slowing |
| Step 4, table | "Ours, 92-196 GB" | The text just above says 86-173 GB. The extra comes from step 5, which I had not read. | slowing |
| Step 4 | "before the index" | How big the index is, so whether the total is safe. | minor |
| Step 4 | "46 million points against about 115,000" | No working shown. I had to work out reads per day times 20. | minor |
| Step 5, list | "`[5m:15s]`", "subquery", "`max_over_time` inside the `max`" | Query syntax I cannot read. The words around it carry only part of it. | slowing |
| Step 5, list | "`up == 1`" | `up` is never introduced. I guessed it marks a successful read. | slowing |
| Step 5, list | "for durations, the rate of each histogram range" | Histogram and its ranges are not taught here or listed under "Before you start". This also weakens the percentile example. | slowing |
| Step 5 | "over the last 5 minutes" then "We use 5 minutes 15 seconds" | The list says one window, a later paragraph another. | slowing |
| Step 5 | "which with 15-second reads covers every step once" | Why 15 extra seconds are needed. "Step" also reads like the design steps. The fix is asserted, not explained. | slowing |
| Step 5 | "does not survive a missed read at a window's edge: that drops the interval" | Which interval, how long, and why all 600 requests go. | slowing |
| Step 5 | "Where a counter starts at zero, expect an estimate." | I could not tell what this warns about or what to do. | slowing |
| Step 5 | "A rule that runs every 5 minutes ... the record said 1" | Until here "rule" meant alert rule. That summaries are made by rules that record a result is never said. | slowing |
| Step 5 | "Add first, then average over time." | It follows "rate first, then add" and seems to contradict it. The heading does not say it is about gauges. | minor |
| Step 6 | "time buckets with a window for admission" | Dense. I got "very old points are dropped". | minor |
| Step 7 | "If the outage outlasts the log's clean-up ... lost to forwarding" | Took two reads: the raw data is still there, but it will never be sent. | slowing |
| Step 7 | "A blocked queue also stops forwarding ... More parallel senders cost memory." | What blocks a queue, how it differs from the store being away, and why senders are suddenly mentioned. I could not act on this. | slowing |
| Step 7 | "Something must report that number" | What that something is. | minor |
| Step 8 | heartbeat goes "to the paging service" | It is an alert that always fires, and alerts page people. Nothing says the service must be set not to page anyone for it. | slowing |
| Step 8 | "set that and `group_interval` ... to one minute. In our test a beat then arrived every two minutes" | Why two, when both are one. | slowing |
| Check yourself 3 | "errors falling to zero" | The page says no data gives an empty result, so I expected a gap on the graph, not zero. | minor |

## Terms used before explanation, or never explained

- Never explained: histogram (range), subquery, `up`, scraping, object storage, index.
- Used loosely: record (a recording rule), history store (never said what software), queues and parallel senders in remote write.
- Going deeper: "global query layer", "containers and more labels" as a cause of "possible series".

## Check yourself

1. Mine: a rate function takes any fall as a restart from zero, so one instance restarting makes the whole remaining sum count as new traffic. **Matched.**
2. Mine: no. 40 times 2,000 is 80,000 series per instance, about 1.6 million in all, far over the 1,500 cap, so reads would fail. Use logs or traces. **Matched**, except I did not think of separate counts for a few large customers.
3. Mine: check whether data arrived at all (failed reads, cap, empty list, full disk), then why the heartbeat did not stop. **Matched.**

## Pictures

- **Whole design:** two identical machines read all instances and send alerts and heartbeats to a pager, which pages the person and passes heartbeats to an outside watcher with its own route. Readable at phone width, and the dashed lines are clear. The summaries moving from collector to history store appear only as a line of text inside each box, so the picture does not show that they are two parts.
- **Sum then rate:** one counter drops to zero on restart, so the sum drops by about half, and rating the sum gives 173 instead of 2. Readable at phone width and the most useful thing in step 5.
- Screenshots: nothing blank or unreadable. The long query code wraps mid-expression and is hard to parse (pages 7 and 8).

## Where I would stop

Partway through step 5, around the window-length and missed-read paragraph. By then I would have collection, series limits and the two-machine design, which seem complete. I would not have the failure cases or the heartbeat, which the brief requires.

## Layers

I could follow everything through "Where designs go wrong", with the slow spots above. "Going deeper" mostly holds; the "A hundred times" paragraph is the densest and ends in a figure about "possible series" that I could not use.

## Three changes that would help most

1. Explain the window rule in step 5 in plain terms: why 15 extra seconds, what a missed edge read loses, and what the zero-start sentence means. Make the list agree with it.
2. Say what the history store is and how summaries are produced (recording rules), and gloss histogram, `up` and the subquery.
3. Rework the forwarding and heartbeat mechanics: what blocks a queue and why it matters, that the heartbeat must not page a person, and why beats arrive every two minutes.
