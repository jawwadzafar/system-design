for i in 1 2 3 4 5 6 7 8; do timeout 60 redis-cli subscribe chat >/dev/null & done
sleep 1; redis-cli pubsub numsub chat
for size in 1000 5000; do
  msg=$(head -c $size /dev/zero | tr '\0' x)
  echo "size $size"; redis-benchmark -q -n 200000 -c 50 publish chat "$msg" | tr '\r' '\n' | tail -2 | cut -c1-15,1000-
  redis-benchmark --csv -n 200000 -c 50 publish chat "$msg" | tail -1 | awk -F'","' '{print "rps="$2}'
done
redis-cli pubsub numsub chat
