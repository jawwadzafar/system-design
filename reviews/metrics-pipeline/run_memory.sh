#!/usr/bin/env bash
# 1,000 pretend instances of 1,000 series each, scraped every
# 15 s by one Prometheus. Then every instance is renamed, as
# in a full redeploy. Also: one target over sample_limit.
# Starts and removes only containers and a network it names.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
chmod 755 "$work"
cleanup() {
  docker rm -fv mx72-target mx72-prom >/dev/null 2>&1 || true
  docker network rm mx72-net >/dev/null 2>&1 || true
  rm -rf "$work"
}
trap cleanup EXIT

targets() { # $1 = release name
  python3 - "$1" > "$work/targets.tmp" <<'PY'
import json, sys
rel = sys.argv[1]
print(json.dumps([{"targets": ["mx72-target:8000"],
    "labels": {"__metrics_path__": "/i/%d" % n,
               "instance": "%s-%d" % (rel, n)}}
    for n in range(1000)]))
PY
  chmod 644 "$work/targets.tmp"
  mv "$work/targets.tmp" "$work/targets.json"
}

cat > "$work/prometheus.yml" <<'YML'
global: {scrape_interval: 15s, scrape_timeout: 10s}
scrape_configs:
  - job_name: app
    file_sd_configs:
      - {files: [/etc/mx/targets.json], refresh_interval: 5s}
  - job_name: limited
    sample_limit: 999
    metrics_path: /i/limited
    static_configs: [{targets: ["mx72-target:8000"]}]
YML
chmod 644 "$work/prometheus.yml"
targets v1

docker network create mx72-net >/dev/null
docker run -d --name mx72-target --network mx72-net \
  -v "$here/target.py":/t.py:ro python:3.12-alpine python /t.py >/dev/null
docker run -d --name mx72-prom --network mx72-net --memory 12g \
  -v "$work":/etc/mx:ro prom/prometheus:v3.5.0 \
  --config.file=/etc/mx/prometheus.yml >/dev/null

q() { # instant query, prints the value or "none"
  docker exec mx72-prom promtool query instant -o json \
    http://localhost:9090 "$1" |
    python3 -c 'import json,sys
r=json.load(sys.stdin); print(r[0]["value"][1] if r else "none")'
}
report() {
  echo "$1 head_series=$(q prometheus_tsdb_head_series)" \
    "rss_bytes=$(q 'process_resident_memory_bytes{job="self"}')" \
    "up=$(q 'count(up{job="app"} == 1)')"
}
# the server scrapes itself too, for its memory figure
cat >> "$work/prometheus.yml" <<'YML'
  - job_name: self
    static_configs: [{targets: ["localhost:9090"]}]
YML
docker kill -s HUP mx72-prom >/dev/null

for m in 1 2 3 4 5 6; do sleep 60; report "v1 minute $m:"; done
echo "limited up=$(q 'up{job="limited"}')" \
  "samples_kept=$(q 'count({job="limited",__name__="app_requests_total"})')"
targets v2
for m in 1 2 3 4 5 6; do sleep 60; report "after rename minute $m:"; done
