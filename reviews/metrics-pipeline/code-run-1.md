# Code run 1: metrics-pipeline revision

26 December 2026, `prom/prometheus:v3.5.0`. All containers and the network were
removed afterwards.

## Rule tests (`promtool test rules rules_test.yml`): SUCCESS

Cases 1 to 4 as before. New:

- 5. Gauge at 1, at 100 for four reads between evaluations:
  `max by (service) (mem)` recorded 1; with `max_over_time(mem[5m])` inside,
  100. Sum of averages 20.8, instance count 1.
- 6. Read at 5m00s missed, 600 requests between 4m45s and 5m15s: the recorded
  total was 0.
- 7. Missing job time: the age rule is empty, `absent` fires. A service with no
  successful read: `absent(up{service="checkout"} == 1)` fires (no labels on
  the result).

## Configs (`run_config.sh`, output in `run_config.out`)

- `sample_limit: 150`, 100 series with new label values each read, 75 s at one
  read a second: `up` = 1, 7,000 distinct `job_rows` series, 7,006 in the head.
- `write_relabel_configs` keeping `service:.*`: the receiver held only
  `service:job_rows:sum`.

`run_memory.sh` was not changed and not rerun here (see fact check 1).

## After staff review 2: SUCCESS

Gauge and count rules now add across instances first, then average over time
(subquery). Rerun of `rules_test.yml`, cases 1 to 8, in a throwaway
`prom/prometheus:v3.5.0` container, removed afterwards.

- 8. Instance using 10 replaced by another using 10 half way through the
  window: adding each instance's average gives 20; the new rules record a sum
  of 10 and a count of 1. Case 5 still gives 20.8 and 1.
