# Hot keys (step 53): talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. Raw text of pages
and slide PDFs fetched with curl after a robots.txt check.

## Source access log

| ID | Title, speaker, event, year, URL | Access | How read |
|---|---|---|---|
| T1 | Jindal, "Survival Strategies for the Noisy Neighbor Apocalypse", QCon New York 2023, 40:15, https://www.infoq.com/presentations/noisy-neighbor | transcript read | Official InfoQ transcript; slides not seen |
| T2 | McKaig and Khan, "How the Metrics Backend Works at Datadog", SREcon22 Americas slides, https://www.usenix.net/system/files/sre22amer_slides_mckaig.pdf | slides read | Text extracted from the PDF; images and spoken content missing |
| I1 | Grafana Labs (Wilkie), outage of Hosted Prometheus, 2021, https://grafana.com/blog/how-we-responded-to-a-2-hour-outage-in-our-grafana-cloud-hosted-prometheus-service/ | full text read | Raw text |
| X1 | Mezmo, incident of 8 June 2020, https://www.mezmo.com/blog/postmortem-of-incident-on-08-june-2020 | could not access | The address returned a blog index, not the post. Nothing used |

Incidents on hot partitions at Discord are already used on the
`partitioning` page and are not repeated.

## What the talks teach
- T1: on a shared platform, one application's migration spike degraded many
  services. Slow that tenant by moving its asynchronous work to a secondary
  stack; synchronous work must be throttled, with a clear error so it does not
  retry. Chunk bulk requests so small ones are not stuck behind a big one;
  separate thread pools by operation; put tenant ids on metrics and logs; hot
  spots show as a few database nodes busy while average use is low, and may
  only appear under spiky load tests. When the tenant was told, they found a
  configuration error on their side. [verified]
- T2: partitioning as `mod(n, hash(customerID))` puts each customer in one
  place, and the slides' stated lessons are that coarse sharding schemes do
  not work for outliers, such as very big customers, and that a smarter
  sharding strategy is eventually needed. [verified: slide text; the spoken
  explanation is unknown]

## Real incidents
- I1, March 2021: a new tenant sent more than expected; a bug meant the limit
  did not hold; the overload cascaded. Error paths cost more CPU than success,
  gateways failed health checks and were removed, and returning senders caused
  further waves. Fix: stricter limits on that tenant and more capacity, then
  the bug, plus more layers of limits. [verified]

## Numbers
- I1: about 2 hours of outage.

## Watch or read next
- Beginner: T1 (40 min, not watched; transcript read).
- Senior: I1 (4 min read) for limits that fail; T2 (slides, spoken part
  unknown).

## Open items for the fact checker
- T2 is slides only; cite just the two stated lessons.
- I1: "noisy tenant" is our framing; the customer was not at fault.
