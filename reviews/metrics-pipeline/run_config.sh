#!/usr/bin/env bash
# Two checks. 1: sample_limit against a target whose
# label values are new on every read. 2: remote write
# filtered to recorded series only.
# Starts and removes only containers and a network it names.
set -euo pipefail
work="$(mktemp -d)"
chmod 755 "$work"
cleanup() {
  docker rm -fv mx72r-target mx72r-a mx72r-b >/dev/null 2>&1 || true
  docker network rm mx72r-net >/dev/null 2>&1 || true
  rm -rf "$work"
}
trap cleanup EXIT

cat > "$work/churn.py" <<'PY'
from http.server import BaseHTTPRequestHandler, HTTPServer
n = 0

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        global n
        n += 1
        body = "".join('job_rows{id="%d-%d"} 1\n' % (n, i)
                       for i in range(100)).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass

HTTPServer(("", 8000), H).serve_forever()
PY
cat > "$work/a.yml" <<'YML'
global: {scrape_interval: 1s, scrape_timeout: 1s, evaluation_interval: 5s}
rule_files: [/etc/mx/r.yml]
scrape_configs:
  - job_name: churn
    sample_limit: 150
    static_configs: [{targets: ["mx72r-target:8000"]}]
remote_write:
  - url: http://mx72r-b:9090/api/v1/write
    write_relabel_configs:
      - source_labels: [__name__]
        regex: "service:.*"
        action: keep
YML
cat > "$work/r.yml" <<'YML'
groups:
  - name: history
    rules:
      - record: service:job_rows:sum
        expr: sum by (job) (job_rows)
YML
echo 'global: {}' > "$work/b.yml"
chmod 644 "$work"/*

docker network create mx72r-net >/dev/null
docker run -d --name mx72r-target --network mx72r-net \
  -v "$work/churn.py":/t.py:ro python:3.12-alpine python /t.py >/dev/null
docker run -d --name mx72r-b --network mx72r-net -v "$work":/etc/mx:ro \
  prom/prometheus:v3.5.0 --config.file=/etc/mx/b.yml \
  --web.enable-remote-write-receiver >/dev/null
docker run -d --name mx72r-a --network mx72r-net -v "$work":/etc/mx:ro \
  prom/prometheus:v3.5.0 --config.file=/etc/mx/a.yml >/dev/null
sleep 75

q() { # server, query
  docker exec "$1" promtool query instant http://localhost:9090 "$2"
}
echo "collector up:"; q mx72r-a 'up'
echo "collector head series:"; docker exec mx72r-a wget -qO- localhost:9090/metrics | grep "^prometheus_tsdb_head_series "
echo "series seen in 10m:"; q mx72r-a 'count(count_over_time(job_rows[10m]))'
echo "names in history store:"
q mx72r-b 'count by (__name__) ({__name__=~".+"})'
