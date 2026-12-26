-- Step 3 throughput test of the page, PostgreSQL 16 (postgres:16 container), default settings,
-- 24 processors, fsync and synchronous_commit on. Table not partitioned, no content, fresh per run.
-- Run with pgbench: batched -c 8 -T 30 -D n=100; single row -c 64 -T 20 -D n=1.
-- A client can claim nothing in the single-row jobs script; guard the empty array if it errors.

-- ==== schema.sql
DROP TABLE IF EXISTS sends, opt_outs, campaign_cursor;
CREATE TABLE sends (
  id bigserial PRIMARY KEY, request_day date NOT NULL DEFAULT current_date,
  request_id bigint NOT NULL, user_id bigint NOT NULL,
  channel text NOT NULL, lane smallint NOT NULL, category text NOT NULL,
  state text NOT NULL DEFAULT 'waiting',
  due_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL DEFAULT now() + interval '1 day',
  claimed_at timestamptz, attempts int NOT NULL DEFAULT 0,
  UNIQUE (request_day, request_id, user_id, channel));
CREATE INDEX sends_due ON sends (channel, lane, due_at) WHERE state='waiting';
CREATE TABLE opt_outs (user_id bigint, category text, channel text, PRIMARY KEY (user_id, category, channel));
INSERT INTO opt_outs SELECT g*20,'news','push' FROM generate_series(1,500000) g;
CREATE SEQUENCE IF NOT EXISTS req;

-- ==== a.sql
INSERT INTO sends (request_id,user_id,channel,lane,category)
 SELECT r, (random()*10000000)::bigint + g*10000001, 'push', 1, 'news'
 FROM (SELECT nextval('req') r) x, generate_series(1,:n) g;
WITH due AS (
  SELECT id FROM sends
  WHERE channel = 'push' AND lane = 1
    AND state = 'waiting' AND due_at <= now()
  ORDER BY due_at
  LIMIT :n
  FOR UPDATE SKIP LOCKED
), done AS (
UPDATE sends s
SET state = CASE
      WHEN s.expires_at <= now() THEN 'expired'
      WHEN EXISTS (SELECT 1 FROM opt_outs o
        WHERE o.user_id = s.user_id
          AND o.category = s.category
          AND o.channel = s.channel)
        THEN 'suppressed'
      ELSE 'sending' END,
    claimed_at = now(), attempts = attempts + 1
FROM due WHERE s.id = due.id
RETURNING s.id)
SELECT array_agg(id) AS ids FROM done \gset
UPDATE sends SET state='sent' WHERE id = ANY (':ids'::bigint[]);

-- ==== b.sql
WITH i AS (INSERT INTO sends (request_id,user_id,channel,lane,category,state)
 SELECT x.r, v.u, 'push', 1, 'news', 'sending'
 FROM (SELECT nextval('req') r) x,
 (SELECT (random()*10000000)::bigint + g*10000001 AS u FROM generate_series(1,:n) g) v
 WHERE NOT EXISTS (SELECT 1 FROM opt_outs o WHERE o.user_id = v.u AND o.category='news' AND o.channel='push')
 RETURNING id)
SELECT array_agg(id) AS ids FROM i \gset
UPDATE sends SET state='sent' WHERE id = ANY (':ids'::bigint[]);

-- ==== i.sql
INSERT INTO sends (request_id,user_id,channel,lane,category)
VALUES (nextval('req'), (random()*10000000)::bigint, 'push', 1, 'news');
