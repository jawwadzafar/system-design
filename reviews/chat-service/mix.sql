\set r random(1, 10)
\set c random(1, 4500000)
\set g random(1, 10000)
\if :r = 1
SELECT n FROM send_message(4500000+:g, 1 + (:g*100) % 200000, gen_random_uuid(), repeat('x',100));
\else
SELECT n FROM send_message(:c, 1 + (:c*2) % 200000, gen_random_uuid(), repeat('x',100));
\endif
