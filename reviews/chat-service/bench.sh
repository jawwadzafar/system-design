for f in mix hot sync mark; do
  for c in 8 64; do
    echo "== $f c=$c"
    pgbench -U postgres -n -M prepared -c $c -j 8 -T 20 -f /w/$f.sql postgres | grep -E 'tps|latency average|failed'
  done
done
