**Verdict: PASS**

# Staff review 3: A metrics pipeline (confirming fixes)

No error stands. Two small gaps, each a clause.

## From review 2

| Item | Now |
|---|---|
| N1 gauge sum doubles on replacement | Fixed. Sum and count are added across instances, then averaged over time. `rules_test.yml` rerun here: SUCCESS, including case 8 (sum 10, count 1) |
| Gap: pass-on assumption, unnamed sender | Fixed. Alertmanager and its two intervals are named, with a fallback straight to the watcher. See gaps below |

## Gaps

1. **One minute and one minute gives a beat every two minutes.** Run here:
   Alertmanager 0.35.1, `group_wait: 5s`, `group_interval: 1m`,
   `repeat_interval: 1m`, one firing alert, a webhook logging arrivals. They
   came at 14:38:13, 14:40:13, 14:42:13, 14:44:13. A watcher told to expect a
   beat each minute would page falsely (loud, not silent). Fix, after "to one
   minute": "In our test a beat then arrived every two minutes, so let the
   watcher wait several minutes before it pages."
2. **Where Alertmanager runs is not said.** A reader who runs one, on machine
   A, loses both collectors' alerts when that machine dies, against the brief
   (the watcher would notice, since heartbeats pass through it). Fix: "Run one
   on each machine."

The containers and network I started were removed. The `prom/alertmanager`
image I pulled for the test is still on this computer.
