# Pretends to be many instances. /i/<n> serves
# SERIES counters that grow with time.
import os, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SERIES = int(os.environ.get("SERIES", "1000"))
NAMES = [
    'app_requests_total{endpoint="/api/items/%02d",status="%d",method="GET"}'
    % (e, s)
    for e in range(SERIES // 5)
    for s in (200, 201, 400, 404, 500)
]
cache = (0, b"")


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        global cache
        t = int(time.time())
        if cache[0] != t:
            body = "".join("%s %d\n" % (n, t % 100000 * 7 + i)
                           for i, n in enumerate(NAMES))
            cache = (t, body.encode())
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; version=0.0.4")
        self.send_header("Content-Length", str(len(cache[1])))
        self.end_headers()
        self.wfile.write(cache[1])

    def log_message(self, *a):
        pass


ThreadingHTTPServer(("", 8000), H).serve_forever()
