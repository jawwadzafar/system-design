# Code run 1: counting (step 64)

Run by the writer on a throwaway `postgres:16` container (PostgreSQL 16.15),
started for this run and stopped afterwards.

| Check | Result |
|---|---|
| A: printed statement (psql variables), same id twice, event dated earlier | Counted once; `happened_at` kept, `arrived_at` later |
| B: 16 pgbench clients, 16,000 attempts, 500 ids | No failures; total 500, events 500 |
| C: repair beside 16 writers, 40 repairs a run, 3 runs each | Unlocked short by 29, 9, 19; locked short by 0, 0, 0 |
| D (E1): repair with a batched +1 waiting; repair on 10 parts | 2 events, total 3; 2 events, parts sum 20 |
| E (E3): writer begins before the cut-off and commits after it | No wait: run 1 = 0, run 2 = 1, next statement 0. Waiting longer than the transaction: 1, 1, 0 |

For B and C, pgbench ran the statement with generated ids in place of the psql
variables.

## Script

```bash
#!/bin/bash
# Run inside the container. Concurrent checks of the counting page SQL.
export PGUSER=postgres
q(){ psql -X -qAt -v ON_ERROR_STOP=1 "$@"; }
q -c "select version()"
q <<'S'
CREATE TABLE views(event_id text primary key, video text, happened_at timestamptz, arrived_at timestamptz);
CREATE INDEX ON views (video);
CREATE TABLE totals(video text primary key, n bigint);
S
cat > /tmp/page.sql <<'S'
WITH new AS (
  INSERT INTO views (event_id, video, happened_at, arrived_at)
  VALUES (:'id', :'video',
          :'happened_at', now())
  ON CONFLICT (event_id) DO NOTHING
  RETURNING video
)
INSERT INTO totals AS t (video, n)
SELECT video, 1 FROM new
ON CONFLICT (video) DO UPDATE
  SET n = t.n + 1;
S
echo "-- A: printed statement, same id twice, offline event dated Monday"
for i in 1 2; do q -v id=a -v video=v0 -v happened_at='2026-12-21 10:00Z' -f /tmp/page.sql; done
q -c "set timezone='UTC'; select n, happened_at, arrived_at>happened_at from totals join views using(video) where video='v0'"
echo "-- B: 16 clients, 16000 attempts, 500 ids"
sed -e "s/:'id'/'e' || :i/" -e "s/:'video'/'v1'/" -e "s/:'happened_at'/'2026-12-21 10:00Z'/" /tmp/page.sql | tr '\n' ' ' > /tmp/b.sql
{ echo '\set i random(1, 500)'; cat /tmp/b.sql; echo; } > /tmp/bench.sql
pgbench -n -c 16 -j 4 -t 1000 -f /tmp/bench.sql postgres 2>&1 | grep -E 'processed|failed'
q -c "select (select n from totals where video='v1'), (select count(*) from views where video='v1')"
echo "-- C: repair beside 16 writers of new ids, three runs each"
{ echo '\set i random(1, 2000000000)'; sed 's/v1/v2/' /tmp/b.sql; echo; } > /tmp/new.sql
q -c "insert into views select 'seed'||g,'v2',now(),now() from generate_series(1,200000) g; insert into totals values('v2',200000)"
UPD="UPDATE totals SET n = (SELECT count(*) FROM views WHERE video = 'v2') WHERE video = 'v2';"
for mode in unlocked locked; do for r in 1 2 3; do
  pgbench -n -c 16 -j 4 -T 6 -f /tmp/new.sql postgres >/tmp/w.log 2>&1 & w=$!
  sleep 1
  for k in $(seq 40); do
    if [ $mode = locked ]; then q -c "BEGIN" -c "SELECT n FROM totals WHERE video='v2' FOR UPDATE" -c "$UPD" -c "COMMIT" >/dev/null
    else q -c "$UPD"; fi
  done
  wait $w
  echo "$mode run $r: events-total=$(q -c "select (select count(*) from views where video='v2') - n from totals where video='v2'")"
  q -c "$UPD"
done; done
echo "-- D (E1): repair while a batched +1 is waiting"
q <<'S'
INSERT INTO views VALUES('b1','v3',now(),now()),('b2','v3',now(),now());
INSERT INTO totals VALUES('v3',1);  -- b2's +1 still in the batch
BEGIN; SELECT n FROM totals WHERE video='v3' FOR UPDATE;
UPDATE totals SET n=(SELECT count(*) FROM views WHERE video='v3') WHERE video='v3'; COMMIT;
UPDATE totals SET n=n+1 WHERE video='v3';  -- the flush
SELECT 'events', count(*), 'total', (SELECT n FROM totals WHERE video='v3') FROM views WHERE video='v3';
CREATE TABLE parts(video text, slot int, n bigint, primary key(video,slot));
INSERT INTO parts SELECT 'v4', g, CASE WHEN g<2 THEN 1 ELSE 0 END FROM generate_series(0,9) g;
INSERT INTO views VALUES('s1','v4',now(),now()),('s2','v4',now(),now());
UPDATE parts SET n=(SELECT count(*) FROM views WHERE video='v4') WHERE video='v4';
SELECT 'split sum', sum(n) FROM parts WHERE video='v4';
S
echo "-- E (E3): writer begins before the cut-off, commits after it"
bill(){ q -c "select count(*) from views where video='$1' and arrived_at < '$2'"; }
for wait in no yes; do
  v=c$wait
  (printf "BEGIN;\nINSERT INTO views VALUES('%s','%s',now(),now());\nSELECT pg_sleep(3);\nCOMMIT;\n" $v $v | q >/dev/null) & w=$!
  sleep 1; cut=$(q -c "select clock_timestamp()"); 
  [ $wait = yes ] && sleep 4   # longer than the 3 s writing transaction
  r1=$(bill $v "$cut"); wait $w; r2=$(bill $v "$cut")
  adj=$(q -c "select count(*) from views where video='$v' and arrived_at >= '$cut'")
  echo "wait=$wait run1=$r1 run2=$r2 next_statement=$adj"
done
```

## Output

```text
PostgreSQL 16.15 (Debian 16.15-1.pgdg13+2) on x86_64-pc-linux-gnu, compiled by gcc (Debian 14.2.0-19) 14.2.0, 64-bit
-- A: printed statement, same id twice, offline event dated Monday
1|2026-12-21 10:00:00+00|t
-- B: 16 clients, 16000 attempts, 500 ids
number of transactions actually processed: 16000/16000
number of failed transactions: 0 (0.000%)
500|500
-- C: repair beside 16 writers of new ids, three runs each
unlocked run 1: events-total=29
unlocked run 2: events-total=9
unlocked run 3: events-total=19
locked run 1: events-total=0
locked run 2: events-total=0
locked run 3: events-total=0
-- D (E1): repair while a batched +1 is waiting
1
events|2|total|3
split sum|20
-- E (E3): writer begins before the cut-off, commits after it
wait=no run1=0 run2=1 next_statement=0
wait=yes run1=1 run2=1 next_statement=0
```

## Batched a, b, a (staff review 2, E4)

Run on a second throwaway `postgres:16` container, stopped afterwards. A queue
table held ids `a`, `b`, `a` at positions 1 to 3, handled as one batch.

| Way of saving the batch | Total |
|---|---|
| Count the queue rows and save with the position, no events stored | 3 |
| In one transaction, insert the events (`ON CONFLICT DO NOTHING`) and add only the new ones | 2 (2 events) |
