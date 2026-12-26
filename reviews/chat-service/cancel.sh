# a commit waiting for a standby that is not there, then cancelled
P="psql -U postgres -At"
$P -c "create table ct(i int)"
$P -c "alter system set synchronous_standby_names = 'absent'" -c "select pg_reload_conf()"
sleep 1
( $P -c "insert into ct values (1)"; echo "exit $?" ) &
sleep 2
$P -c "select wait_event from pg_stat_activity where query like 'insert into ct%'"
$P -c "select pg_cancel_backend(pid) from pg_stat_activity where query like 'insert into ct%'"
wait
$P -c "select count(*) from ct"
$P -c "alter system reset synchronous_standby_names" -c "select pg_reload_conf()"
