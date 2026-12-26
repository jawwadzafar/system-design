# Code run 1: multi-tenancy

Run 2026-12-26 by the writer on a throwaway `postgres:16` container (16.15), removed afterwards. Covers the page's SQL and claims and the reproductions in staff review 1.

## Script

````bash
#!/bin/bash
# Throwaway test of the row-security claims in the multi-tenancy page.
# Usage: bash run.sh   (needs docker and the postgres:16 image)
set -u
C=lb-mt-rls-$$
docker run -d --rm --name "$C" -e POSTGRES_HOST_AUTH_METHOD=trust postgres:16 >/dev/null || exit 1
trap 'docker stop "$C" >/dev/null' EXIT
until docker exec "$C" pg_isready -q -h localhost -U postgres; do sleep 1; done
Q() { # role, label; SQL on stdin
  echo "### [$1] $2"
  docker exec -i "$C" psql -X -a -U "$1" -d postgres 2>&1; echo; }
D() { # label, command run inside the container
  echo "### $1"; echo "\$ $2"; docker exec -i "$C" sh -c "$2" 2>&1; echo "exit=$?"; echo; }

Q postgres "setup" <<'S'
SELECT version();
CREATE ROLE owner LOGIN;
CREATE ROLE app LOGIN;
CREATE ROLE bypass LOGIN BYPASSRLS;
GRANT CREATE, USAGE ON SCHEMA public TO owner;
GRANT USAGE ON SCHEMA public TO app, bypass;
SET ROLE owner;
CREATE TABLE parcels (id serial PRIMARY KEY, tenant_id bigint NOT NULL, status text);
INSERT INTO parcels (tenant_id, status) VALUES (1,'late'),(2,'late'),(3,'late');
GRANT SELECT, INSERT, UPDATE, DELETE ON parcels TO app, bypass;
GRANT USAGE, SELECT ON SEQUENCE parcels_id_seq TO app;
ALTER TABLE parcels
  ENABLE ROW LEVEL SECURITY;
ALTER TABLE parcels
  FORCE ROW LEVEL SECURITY;

CREATE POLICY one_tenant ON parcels
  USING (tenant_id = nullif(
    current_setting('app.tenant', true),
    '')::bigint);
S
Q app "request code, reused connection, other tenant id, insert for another tenant" <<'S'
BEGIN;
SELECT set_config('app.tenant', '1', true);
SELECT * FROM parcels;  -- tenant 1 only
COMMIT;
SELECT current_setting('app.tenant', true) = '' AS empty_string;
SELECT * FROM parcels;
BEGIN;
SELECT set_config('app.tenant', '1', true);
INSERT INTO parcels (tenant_id, status) VALUES (2,'x');
ROLLBACK;
SELECT set_config('app.tenant', '2', false);
BEGIN; SELECT * FROM parcels; COMMIT;
BEGIN; SELECT set_config('app.tenant', '1', true); SELECT * FROM parcels; COMMIT;
SELECT * FROM parcels;  -- the session value is back
S
Q owner "FORCE binds the owner: backfill and materialised view with no tenant" <<'S'
UPDATE parcels SET status = 'x';
CREATE MATERIALIZED VIEW mv_owner AS SELECT * FROM parcels;
SELECT count(*) FROM mv_owner;
S
Q bypass "backfill by a BYPASSRLS role" <<'S'
BEGIN; UPDATE parcels SET status = 'x'; ROLLBACK;
S
Q postgres "materialised view, definer function, views, unprotected table" <<'S'
CREATE MATERIALIZED VIEW mv_super AS SELECT * FROM parcels;
CREATE FUNCTION all_parcels() RETURNS SETOF parcels LANGUAGE sql
  SECURITY DEFINER AS 'SELECT * FROM parcels';
CREATE VIEW v_super AS SELECT * FROM parcels;
CREATE VIEW v_bypass AS SELECT * FROM parcels;
ALTER VIEW v_bypass OWNER TO bypass;
CREATE VIEW v_owner AS SELECT * FROM parcels;
ALTER VIEW v_owner OWNER TO owner;
CREATE VIEW v_invoker WITH (security_invoker) AS SELECT * FROM parcels;
CREATE MATERIALIZED VIEW mv_app AS SELECT 1 AS n WITH NO DATA;
CREATE TABLE new_table (tenant_id bigint);
INSERT INTO new_table VALUES (1),(2),(3);
GRANT SELECT ON mv_super, v_super, v_bypass, v_owner, v_invoker, new_table TO app;
S
Q app "what the application role sees, no tenant set" <<'S'
SELECT count(*) AS mv_super FROM mv_super;
SELECT count(*) AS definer FROM all_parcels();
SELECT count(*) AS view_superuser FROM v_super;
SELECT count(*) AS view_bypass FROM v_bypass;
SELECT count(*) AS view_owner_forced FROM v_owner;
SELECT count(*) AS view_invoker FROM v_invoker;
SELECT count(*) AS never_enabled FROM new_table;
S
Q postgres "superuser and no FORCE" <<'S'
SELECT count(*) AS superuser FROM parcels;
ALTER TABLE parcels NO FORCE ROW LEVEL SECURITY;
SET ROLE owner;
SELECT count(*) AS owner_without_force FROM parcels;
SELECT count(*) AS view_owner_not_forced_read_by_owner FROM v_owner;
SET ROLE app;
SELECT count(*) AS view_owner_not_forced_read_by_app FROM v_owner;
RESET ROLE;
ALTER TABLE parcels FORCE ROW LEVEL SECURITY;
S
Q postgres "second permissive policy; TRUNCATE" <<'S'
CREATE POLICY also_late ON parcels FOR SELECT USING (status = 'late');
SET ROLE app;
BEGIN; SELECT set_config('app.tenant','1',true); SELECT * FROM parcels; COMMIT;
RESET ROLE;
DROP POLICY also_late ON parcels;
BEGIN;
GRANT TRUNCATE ON parcels TO app;
SET LOCAL ROLE app;
TRUNCATE parcels;
RESET ROLE;
SELECT count(*) AS left_after_truncate FROM parcels;
ROLLBACK;
S
D "pg_dump as app" "pg_dump -U app --data-only -t parcels postgres"
D "pg_dump --enable-row-security, no tenant (protected and unprotected table)" \
  "pg_dump -U app --enable-row-security --data-only -t parcels -t new_table postgres"
D "pg_dump --enable-row-security, tenant 1" \
  "PGOPTIONS='-c app.tenant=1' pg_dump -U app --enable-row-security --data-only -t parcels postgres > /tmp/copy.sql; s=\$?; cat /tmp/copy.sql; exit \$s"
D "pg_dump --enable-row-security --inserts, tenant 1" \
  "PGOPTIONS='-c app.tenant=1' pg_dump -U app --enable-row-security --inserts --data-only -t parcels postgres > /tmp/ins.sql; s=\$?; cat /tmp/ins.sql; exit \$s"
Q postgres "remove tenant 1 rows before loading them back" <<'S'
DELETE FROM parcels WHERE tenant_id = 1;
S
D "load COPY dump as app" "PGOPTIONS='-c app.tenant=1' psql -X -U app -v ON_ERROR_STOP=1 -d postgres -f /tmp/copy.sql"
# The dump empties search_path and names app.tenant nowhere, so pass it in.
D "load --inserts dump as app (no UPDATE on the sequence)" \
  "PGOPTIONS='-c app.tenant=1' psql -X -U app -v ON_ERROR_STOP=1 -1 -d postgres -f /tmp/ins.sql"
Q postgres "grant sequence UPDATE" <<'S'
GRANT UPDATE ON SEQUENCE parcels_id_seq TO app;
S
D "load --inserts dump as app (with UPDATE on the sequence)" \
  "PGOPTIONS='-c app.tenant=1' psql -X -U app -v ON_ERROR_STOP=1 -1 -d postgres -f /tmp/ins.sql"
````

## Output

````text
### [postgres] setup
SELECT version();
                                                       version                                                        
----------------------------------------------------------------------------------------------------------------------
 PostgreSQL 16.15 (Debian 16.15-1.pgdg13+2) on x86_64-pc-linux-gnu, compiled by gcc (Debian 14.2.0-19) 14.2.0, 64-bit
(1 row)

CREATE ROLE owner LOGIN;
CREATE ROLE
CREATE ROLE app LOGIN;
CREATE ROLE
CREATE ROLE bypass LOGIN BYPASSRLS;
CREATE ROLE
GRANT CREATE, USAGE ON SCHEMA public TO owner;
GRANT
GRANT USAGE ON SCHEMA public TO app, bypass;
GRANT
SET ROLE owner;
SET
CREATE TABLE parcels (id serial PRIMARY KEY, tenant_id bigint NOT NULL, status text);
CREATE TABLE
INSERT INTO parcels (tenant_id, status) VALUES (1,'late'),(2,'late'),(3,'late');
INSERT 0 3
GRANT SELECT, INSERT, UPDATE, DELETE ON parcels TO app, bypass;
GRANT
GRANT USAGE, SELECT ON SEQUENCE parcels_id_seq TO app;
GRANT
ALTER TABLE parcels
  ENABLE ROW LEVEL SECURITY;
ALTER TABLE
ALTER TABLE parcels
  FORCE ROW LEVEL SECURITY;
ALTER TABLE
CREATE POLICY one_tenant ON parcels
  USING (tenant_id = nullif(
    current_setting('app.tenant', true),
    '')::bigint);
CREATE POLICY

### [app] request code, reused connection, other tenant id, insert for another tenant
BEGIN;
BEGIN
SELECT set_config('app.tenant', '1', true);
 set_config 
------------
 1
(1 row)

SELECT * FROM parcels;  -- tenant 1 only
 id | tenant_id | status 
----+-----------+--------
  1 |         1 | late
(1 row)

COMMIT;
COMMIT
SELECT current_setting('app.tenant', true) = '' AS empty_string;
 empty_string 
--------------
 t
(1 row)

SELECT * FROM parcels;
 id | tenant_id | status 
----+-----------+--------
(0 rows)

BEGIN;
BEGIN
SELECT set_config('app.tenant', '1', true);
 set_config 
------------
 1
(1 row)

INSERT INTO parcels (tenant_id, status) VALUES (2,'x');
ERROR:  new row violates row-level security policy for table "parcels"
ROLLBACK;
ROLLBACK
SELECT set_config('app.tenant', '2', false);
 set_config 
------------
 2
(1 row)

BEGIN; SELECT * FROM parcels; COMMIT;
BEGIN
 id | tenant_id | status 
----+-----------+--------
  2 |         2 | late
(1 row)

COMMIT
BEGIN; SELECT set_config('app.tenant', '1', true); SELECT * FROM parcels; COMMIT;
BEGIN
 set_config 
------------
 1
(1 row)

 id | tenant_id | status 
----+-----------+--------
  1 |         1 | late
(1 row)

COMMIT
SELECT * FROM parcels;  -- the session value is back
 id | tenant_id | status 
----+-----------+--------
  2 |         2 | late
(1 row)


### [owner] FORCE binds the owner: backfill and materialised view with no tenant
UPDATE parcels SET status = 'x';
UPDATE 0
CREATE MATERIALIZED VIEW mv_owner AS SELECT * FROM parcels;
SELECT 0
SELECT count(*) FROM mv_owner;
 count 
-------
     0
(1 row)


### [bypass] backfill by a BYPASSRLS role
BEGIN; UPDATE parcels SET status = 'x'; ROLLBACK;
BEGIN
UPDATE 3
ROLLBACK

### [postgres] materialised view, definer function, views, unprotected table
CREATE MATERIALIZED VIEW mv_super AS SELECT * FROM parcels;
SELECT 3
CREATE FUNCTION all_parcels() RETURNS SETOF parcels LANGUAGE sql
  SECURITY DEFINER AS 'SELECT * FROM parcels';
CREATE FUNCTION
CREATE VIEW v_super AS SELECT * FROM parcels;
CREATE VIEW
CREATE VIEW v_bypass AS SELECT * FROM parcels;
CREATE VIEW
ALTER VIEW v_bypass OWNER TO bypass;
ALTER VIEW
CREATE VIEW v_owner AS SELECT * FROM parcels;
CREATE VIEW
ALTER VIEW v_owner OWNER TO owner;
ALTER VIEW
CREATE VIEW v_invoker WITH (security_invoker) AS SELECT * FROM parcels;
CREATE VIEW
CREATE MATERIALIZED VIEW mv_app AS SELECT 1 AS n WITH NO DATA;
CREATE MATERIALIZED VIEW
CREATE TABLE new_table (tenant_id bigint);
CREATE TABLE
INSERT INTO new_table VALUES (1),(2),(3);
INSERT 0 3
GRANT SELECT ON mv_super, v_super, v_bypass, v_owner, v_invoker, new_table TO app;
GRANT

### [app] what the application role sees, no tenant set
SELECT count(*) AS mv_super FROM mv_super;
 mv_super 
----------
        3
(1 row)

SELECT count(*) AS definer FROM all_parcels();
 definer 
---------
       3
(1 row)

SELECT count(*) AS view_superuser FROM v_super;
 view_superuser 
----------------
              3
(1 row)

SELECT count(*) AS view_bypass FROM v_bypass;
 view_bypass 
-------------
           3
(1 row)

SELECT count(*) AS view_owner_forced FROM v_owner;
 view_owner_forced 
-------------------
                 0
(1 row)

SELECT count(*) AS view_invoker FROM v_invoker;
 view_invoker 
--------------
            0
(1 row)

SELECT count(*) AS never_enabled FROM new_table;
 never_enabled 
---------------
             3
(1 row)


### [postgres] superuser and no FORCE
SELECT count(*) AS superuser FROM parcels;
 superuser 
-----------
         3
(1 row)

ALTER TABLE parcels NO FORCE ROW LEVEL SECURITY;
ALTER TABLE
SET ROLE owner;
SET
SELECT count(*) AS owner_without_force FROM parcels;
 owner_without_force 
---------------------
                   3
(1 row)

SELECT count(*) AS view_owner_not_forced_read_by_owner FROM v_owner;
 view_owner_not_forced_read_by_owner 
-------------------------------------
                                   3
(1 row)

SET ROLE app;
SET
SELECT count(*) AS view_owner_not_forced_read_by_app FROM v_owner;
 view_owner_not_forced_read_by_app 
-----------------------------------
                                 3
(1 row)

RESET ROLE;
RESET
ALTER TABLE parcels FORCE ROW LEVEL SECURITY;
ALTER TABLE

### [postgres] second permissive policy; TRUNCATE
CREATE POLICY also_late ON parcels FOR SELECT USING (status = 'late');
CREATE POLICY
SET ROLE app;
SET
BEGIN; SELECT set_config('app.tenant','1',true); SELECT * FROM parcels; COMMIT;
BEGIN
 set_config 
------------
 1
(1 row)

 id | tenant_id | status 
----+-----------+--------
  1 |         1 | late
  2 |         2 | late
  3 |         3 | late
(3 rows)

COMMIT
RESET ROLE;
RESET
DROP POLICY also_late ON parcels;
DROP POLICY
BEGIN;
BEGIN
GRANT TRUNCATE ON parcels TO app;
GRANT
SET LOCAL ROLE app;
SET
TRUNCATE parcels;
TRUNCATE TABLE
RESET ROLE;
RESET
SELECT count(*) AS left_after_truncate FROM parcels;
 left_after_truncate 
---------------------
                   0
(1 row)

ROLLBACK;
ROLLBACK

### pg_dump as app
$ pg_dump -U app --data-only -t parcels postgres
pg_dump: error: query failed: ERROR:  query would be affected by row-level security policy for table "parcels"
pg_dump: detail: Query was: COPY public.parcels (id, tenant_id, status) TO stdout;
--
-- PostgreSQL database dump
--

\restrict (token removed)

-- Dumped from database version 16.15 (Debian 16.15-1.pgdg13+2)
-- Dumped by pg_dump version 16.15 (Debian 16.15-1.pgdg13+2)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Data for Name: parcels; Type: TABLE DATA; Schema: public; Owner: owner
--

COPY public.parcels (id, tenant_id, status) FROM stdin;
exit=1

### pg_dump --enable-row-security, no tenant (protected and unprotected table)
$ pg_dump -U app --enable-row-security --data-only -t parcels -t new_table postgres
--
-- PostgreSQL database dump
--

\restrict (token removed)

-- Dumped from database version 16.15 (Debian 16.15-1.pgdg13+2)
-- Dumped by pg_dump version 16.15 (Debian 16.15-1.pgdg13+2)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = on;

--
-- Data for Name: new_table; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.new_table (tenant_id) FROM stdin;
1
2
3
\.


--
-- Data for Name: parcels; Type: TABLE DATA; Schema: public; Owner: owner
--

COPY public.parcels (id, tenant_id, status) FROM stdin;
\.


--
-- Name: parcels_id_seq; Type: SEQUENCE SET; Schema: public; Owner: owner
--

SELECT pg_catalog.setval('public.parcels_id_seq', 4, true);


--
-- PostgreSQL database dump complete
--

\unrestrict (token removed)

exit=0

### pg_dump --enable-row-security, tenant 1
$ PGOPTIONS='-c app.tenant=1' pg_dump -U app --enable-row-security --data-only -t parcels postgres > /tmp/copy.sql; s=$?; cat /tmp/copy.sql; exit $s
--
-- PostgreSQL database dump
--

\restrict (token removed)

-- Dumped from database version 16.15 (Debian 16.15-1.pgdg13+2)
-- Dumped by pg_dump version 16.15 (Debian 16.15-1.pgdg13+2)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = on;

--
-- Data for Name: parcels; Type: TABLE DATA; Schema: public; Owner: owner
--

COPY public.parcels (id, tenant_id, status) FROM stdin;
1	1	late
\.


--
-- Name: parcels_id_seq; Type: SEQUENCE SET; Schema: public; Owner: owner
--

SELECT pg_catalog.setval('public.parcels_id_seq', 4, true);


--
-- PostgreSQL database dump complete
--

\unrestrict (token removed)

exit=0

### pg_dump --enable-row-security --inserts, tenant 1
$ PGOPTIONS='-c app.tenant=1' pg_dump -U app --enable-row-security --inserts --data-only -t parcels postgres > /tmp/ins.sql; s=$?; cat /tmp/ins.sql; exit $s
--
-- PostgreSQL database dump
--

\restrict (token removed)

-- Dumped from database version 16.15 (Debian 16.15-1.pgdg13+2)
-- Dumped by pg_dump version 16.15 (Debian 16.15-1.pgdg13+2)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = on;

--
-- Data for Name: parcels; Type: TABLE DATA; Schema: public; Owner: owner
--

INSERT INTO public.parcels VALUES (1, 1, 'late');


--
-- Name: parcels_id_seq; Type: SEQUENCE SET; Schema: public; Owner: owner
--

SELECT pg_catalog.setval('public.parcels_id_seq', 4, true);


--
-- PostgreSQL database dump complete
--

\unrestrict (token removed)

exit=0

### [postgres] remove tenant 1 rows before loading them back
DELETE FROM parcels WHERE tenant_id = 1;
DELETE 1

### load COPY dump as app
$ PGOPTIONS='-c app.tenant=1' psql -X -U app -v ON_ERROR_STOP=1 -d postgres -f /tmp/copy.sql
SET
SET
SET
SET
SET
 set_config 
------------
 
(1 row)

SET
SET
SET
SET
psql:/tmp/copy.sql:25: ERROR:  COPY FROM not supported with row-level security
HINT:  Use INSERT statements instead.
exit=3

### load --inserts dump as app (no UPDATE on the sequence)
$ PGOPTIONS='-c app.tenant=1' psql -X -U app -v ON_ERROR_STOP=1 -1 -d postgres -f /tmp/ins.sql
SET
SET
SET
SET
SET
 set_config 
------------
 
(1 row)

SET
SET
SET
SET
INSERT 0 1
psql:/tmp/ins.sql:32: ERROR:  permission denied for sequence parcels_id_seq
exit=3

### [postgres] grant sequence UPDATE
GRANT UPDATE ON SEQUENCE parcels_id_seq TO app;
GRANT

### load --inserts dump as app (with UPDATE on the sequence)
$ PGOPTIONS='-c app.tenant=1' psql -X -U app -v ON_ERROR_STOP=1 -1 -d postgres -f /tmp/ins.sql
SET
SET
SET
SET
SET
 set_config 
------------
 
(1 row)

SET
SET
SET
SET
INSERT 0 1
 setval 
--------
      4
(1 row)

exit=0

````

## Run 2: E4, setval lines rewind the shared sequence

Run 2026-12-26 on a throwaway `postgres:16` container, removed afterwards. The side copy is a second database cloned before the later live inserts.

### Script

````bash
#!/bin/bash
# E4: a data-only dump's setval lines rewind the shared sequence.
# Usage: bash run.sh   (needs docker and the postgres:16 image)
set -u
C=lb-mt-e4-$$
docker run -d --rm --name "$C" -e POSTGRES_HOST_AUTH_METHOD=trust postgres:16 >/dev/null || exit 1
trap 'docker stop "$C" >/dev/null' EXIT
until docker exec "$C" pg_isready -q -h localhost -U postgres; do sleep 1; done
Q() { # role, database, label; SQL on stdin
  echo "### [$1 on $2] $3"
  docker exec -i -e PGOPTIONS="${T:-}" "$C" psql -X -a -U "$1" -d "$2" 2>&1; echo; }
D() { # label, command run inside the container
  echo "### $1"; echo "\$ $2"; docker exec -i "$C" sh -c "$2" 2>&1; echo "exit=$?"; echo; }

Q postgres postgres "setup" <<'S'
CREATE ROLE app LOGIN;
CREATE TABLE parcels (id serial PRIMARY KEY, tenant_id bigint NOT NULL, status text);
INSERT INTO parcels (tenant_id, status) VALUES (1,'late'),(2,'late'),(3,'late');
GRANT SELECT, INSERT, DELETE ON parcels TO app;
GRANT USAGE, SELECT, UPDATE ON SEQUENCE parcels_id_seq TO app;
ALTER TABLE parcels ENABLE ROW LEVEL SECURITY;
ALTER TABLE parcels FORCE ROW LEVEL SECURITY;
CREATE POLICY one_tenant ON parcels
  USING (tenant_id = nullif(current_setting('app.tenant', true), '')::bigint);
CREATE DATABASE side TEMPLATE postgres;
S
Q postgres postgres "live carries on after the backup; tenant 1 loses its row" <<'S'
INSERT INTO parcels (tenant_id, status) VALUES (2,'new'),(3,'new');
DELETE FROM parcels WHERE tenant_id = 1;
CREATE DATABASE broken TEMPLATE postgres;
S
D "export tenant 1 from the side copy" \
  "PGOPTIONS='-c app.tenant=1' pg_dump -U app --enable-row-security --inserts --data-only -t parcels side > /tmp/ins.sql; s=\$?; grep -E '^(INSERT|SELECT pg_catalog.setval)' /tmp/ins.sql; exit \$s"

D "load the dump unchanged" \
  "PGOPTIONS='-c app.tenant=1' psql -X -q -U app -v ON_ERROR_STOP=1 -1 -d broken -f /tmp/ins.sql"
T='-c app.tenant=2' Q app broken "next ordinary insert, tenant 2" <<'S'
INSERT INTO parcels (tenant_id, status) VALUES (2,'next');
S

# Grants on sequences are per database: withdraw UPDATE to show it is not needed.
Q postgres postgres "fix: no sequence UPDATE for the application" <<'S'
REVOKE UPDATE ON SEQUENCE parcels_id_seq FROM app;
S
D "delete the setval lines, then load" \
  "sed '/^SELECT pg_catalog.setval(/d' /tmp/ins.sql > /tmp/fixed.sql && PGOPTIONS='-c app.tenant=1' psql -X -q -U app -v ON_ERROR_STOP=1 -1 -d postgres -f /tmp/fixed.sql"
T='-c app.tenant=2' Q app postgres "next ordinary insert, tenant 2" <<'S'
INSERT INTO parcels (tenant_id, status) VALUES (2,'next');
S
Q postgres postgres "live table afterwards" <<'S'
SELECT * FROM parcels ORDER BY id;
S
````

### Output

````text
### [postgres on postgres] setup
CREATE ROLE app LOGIN;
CREATE ROLE
CREATE TABLE parcels (id serial PRIMARY KEY, tenant_id bigint NOT NULL, status text);
CREATE TABLE
INSERT INTO parcels (tenant_id, status) VALUES (1,'late'),(2,'late'),(3,'late');
INSERT 0 3
GRANT SELECT, INSERT, DELETE ON parcels TO app;
GRANT
GRANT USAGE, SELECT, UPDATE ON SEQUENCE parcels_id_seq TO app;
GRANT
ALTER TABLE parcels ENABLE ROW LEVEL SECURITY;
ALTER TABLE
ALTER TABLE parcels FORCE ROW LEVEL SECURITY;
ALTER TABLE
CREATE POLICY one_tenant ON parcels
  USING (tenant_id = nullif(current_setting('app.tenant', true), '')::bigint);
CREATE POLICY
CREATE DATABASE side TEMPLATE postgres;
CREATE DATABASE

### [postgres on postgres] live carries on after the backup; tenant 1 loses its row
INSERT INTO parcels (tenant_id, status) VALUES (2,'new'),(3,'new');
INSERT 0 2
DELETE FROM parcels WHERE tenant_id = 1;
DELETE 1
CREATE DATABASE broken TEMPLATE postgres;
CREATE DATABASE

### export tenant 1 from the side copy
$ PGOPTIONS='-c app.tenant=1' pg_dump -U app --enable-row-security --inserts --data-only -t parcels side > /tmp/ins.sql; s=$?; grep -E '^(INSERT|SELECT pg_catalog.setval)' /tmp/ins.sql; exit $s
INSERT INTO public.parcels VALUES (1, 1, 'late');
SELECT pg_catalog.setval('public.parcels_id_seq', 3, true);
exit=0

### load the dump unchanged
$ PGOPTIONS='-c app.tenant=1' psql -X -q -U app -v ON_ERROR_STOP=1 -1 -d broken -f /tmp/ins.sql
 set_config 
------------
 
(1 row)

 setval 
--------
      3
(1 row)

exit=0

### [app on broken] next ordinary insert, tenant 2
INSERT INTO parcels (tenant_id, status) VALUES (2,'next');
ERROR:  duplicate key value violates unique constraint "parcels_pkey"

### [postgres on postgres] fix: no sequence UPDATE for the application
REVOKE UPDATE ON SEQUENCE parcels_id_seq FROM app;
REVOKE

### delete the setval lines, then load
$ sed '/^SELECT pg_catalog.setval(/d' /tmp/ins.sql > /tmp/fixed.sql && PGOPTIONS='-c app.tenant=1' psql -X -q -U app -v ON_ERROR_STOP=1 -1 -d postgres -f /tmp/fixed.sql
 set_config 
------------
 
(1 row)

exit=0

### [app on postgres] next ordinary insert, tenant 2
INSERT INTO parcels (tenant_id, status) VALUES (2,'next');
INSERT 0 1

### [postgres on postgres] live table afterwards
SELECT * FROM parcels ORDER BY id;
 id | tenant_id | status 
----+-----------+--------
  1 |         1 | late
  2 |         2 | late
  3 |         3 | late
  4 |         2 | new
  5 |         3 | new
  6 |         2 | next
(6 rows)


````
