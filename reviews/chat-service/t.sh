P="psql -U postgres -At"
$P -c "insert into conversations values (9000001,0); insert into members(conversation_id,user_id) values (9000001,1),(9000001,2)"
echo "SELECT n,dup FROM send_message(9000001,1,'00000000-0000-0000-0000-000000000001','hi');" > /tmp/r.sql
pgbench -U postgres -n -c 100 -j 8 -t 30 -f /tmp/r.sql postgres | grep -E 'processed|failed'
$P -c "select count(*), max(seq) from messages where conversation_id=9000001"
echo "SELECT n FROM send_message(9000001,2,gen_random_uuid(),'x');" > /tmp/s.sql
pgbench -U postgres -n -c 100 -j 8 -t 30 -f /tmp/s.sql postgres | grep -E 'processed|failed'
$P -c "select count(*), min(seq), max(seq), (select last_seq from conversations where id=9000001) from messages where conversation_id=9000001"
# size of one million 100-byte messages
$P -c "create table sz (like messages including all)"
$P -c "insert into sz select 1+g%100000, g, g%200000, gen_random_uuid(), 'msg', now(), repeat('x',100) from generate_series(1,1000000) g"
$P -c "select pg_total_relation_size('sz')/1000000.0"
