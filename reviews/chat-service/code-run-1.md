# Chat service: code run 1 (writer, revision after round 1)

2026-12-26. PostgreSQL 16.15, image `postgres:16-alpine`, default settings, no
standby, throwaway container (removed). 24 threads; the machine ran other work
(load average about 3 to 13). Scripts in this folder, mounted at `/w`.

Changes since the fact check: the function now sets the sender's read position
and returns only members with `joined_seq < n`; `messages` has a `kind`
column; the member index covers left rows; the list query returns them.
Redis was not re-run (unchanged); the page uses the fact checker's range.

Size of one million 100-byte messages with indexes: 304.1 MB.

## edge.sh

- First send: number 1, recipients {900001,900002}.
- After 900003 joined (notice at 2), retry: 1, dup, {900001,900002}.
- After 900002 left at 3, next send: number 4, {900001,900003}.
- List row for 900002: last 3, left true. Sender read position: 4.
- Removed user's send: `ERROR: not a member`; last number stayed 4.

## cancel.sh

Standby name set to one that does not exist, insert waiting on `SyncRep`,
then `pg_cancel_backend`:

```
WARNING:  canceling wait for synchronous replication due to user request
DETAIL:  The transaction has already committed locally, but might not have been replicated to the standby.
```

The insert reported success (exit 0) and the row was there (count 1).

## t.sh

One ID sent 3,000 times by 100 connections: 1 message. 3,000 different
messages in one conversation: numbers 1 to 3001, no gap, none failed.

## bench.sh, three rounds, 20 s each (raw)

```
### round 1
load average: 2.96, 3.25, 4.06
== mix c=8
number of failed transactions: 0 (0.000%)
latency average = 5.973 ms
tps = 1339.263914 (without initial connection time)
== mix c=64
number of failed transactions: 0 (0.000%)
latency average = 6.478 ms
tps = 9879.639373 (without initial connection time)
== hot c=8
number of failed transactions: 0 (0.000%)
latency average = 18.715 ms
tps = 427.471887 (without initial connection time)
== hot c=64
number of failed transactions: 0 (0.000%)
latency average = 154.331 ms
tps = 414.693752 (without initial connection time)
== sync c=8
number of failed transactions: 0 (0.000%)
latency average = 0.580 ms
tps = 13787.314537 (without initial connection time)
== sync c=64
number of failed transactions: 0 (0.000%)
latency average = 2.905 ms
tps = 22029.088381 (without initial connection time)
== mark c=8
number of failed transactions: 0 (0.000%)
latency average = 3.833 ms
tps = 2086.880106 (without initial connection time)
== mark c=64
number of failed transactions: 0 (0.000%)
latency average = 5.162 ms
tps = 12397.668201 (without initial connection time)
### round 2
load average: 8.54, 5.41, 4.71
== mix c=8
number of failed transactions: 0 (0.000%)
latency average = 4.179 ms
tps = 1914.157561 (without initial connection time)
== mix c=64
number of failed transactions: 0 (0.000%)
latency average = 5.563 ms
tps = 11503.566518 (without initial connection time)
== hot c=8
number of failed transactions: 0 (0.000%)
latency average = 16.673 ms
tps = 479.827043 (without initial connection time)
== hot c=64
number of failed transactions: 0 (0.000%)
latency average = 312.244 ms
tps = 204.967711 (without initial connection time)
== sync c=8
number of failed transactions: 0 (0.000%)
latency average = 0.578 ms
tps = 13843.106361 (without initial connection time)
== sync c=64
number of failed transactions: 0 (0.000%)
latency average = 2.949 ms
tps = 21701.154935 (without initial connection time)
== mark c=8
number of failed transactions: 0 (0.000%)
latency average = 3.805 ms
tps = 2102.520985 (without initial connection time)
== mark c=64
number of failed transactions: 0 (0.000%)
latency average = 4.312 ms
tps = 14841.682978 (without initial connection time)
### round 3
load average: 8.45, 6.39, 5.14
== mix c=8
number of failed transactions: 0 (0.000%)
latency average = 5.069 ms
tps = 1578.123251 (without initial connection time)
== mix c=64
number of failed transactions: 0 (0.000%)
latency average = 5.364 ms
tps = 11932.212105 (without initial connection time)
== hot c=8
number of failed transactions: 0 (0.000%)
latency average = 17.054 ms
tps = 469.105737 (without initial connection time)
== hot c=64
number of failed transactions: 0 (0.000%)
latency average = 151.191 ms
tps = 423.304659 (without initial connection time)
== sync c=8
number of failed transactions: 0 (0.000%)
latency average = 0.592 ms
tps = 13520.806218 (without initial connection time)
== sync c=64
number of failed transactions: 0 (0.000%)
latency average = 2.924 ms
tps = 21886.660848 (without initial connection time)
== mark c=8
number of failed transactions: 0 (0.000%)
latency average = 3.781 ms
tps = 2115.891936 (without initial connection time)
== mark c=64
number of failed transactions: 0 (0.000%)
latency average = 4.814 ms
tps = 13295.483940 (without initial connection time)
```
