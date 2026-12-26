// Rerun of the connection test: plain HTTP/2 (not gRPC) through a
// round-robin TCP forwarder. Usage: node connections.mjs
import http2 from 'node:http2';
import net from 'node:net';

const listen = (s) => new Promise((r) => s.listen(0, 'localhost', () => r(s.address().port)));
const counts = [0, 0, 0];
const ports = [];
for (let i = 0; i < 3; i++) {
  const s = http2.createServer();
  s.on('stream', (st) => { counts[i]++; st.respond({ ':status': 200 }); st.end(); });
  ports.push(await listen(s));
}
let next = 0;
const lb = net.createServer((c) => {
  const b = net.connect(ports[next++ % 3], 'localhost');
  c.pipe(b).pipe(c);
});
const port = await listen(lb);

async function run(connections) {
  counts.fill(0);
  const clients = Array.from({ length: connections }, () => http2.connect(`http://localhost:${port}`));
  await Promise.all(clients.map((c) => new Promise((r) => c.once('connect', r))));
  for (let i = 0; i < 300; i++) {
    await new Promise((r) => {
      const q = clients[i % connections].request();
      q.resume(); q.on('end', r); q.end();
    });
  }
  console.log(connections, 'connection(s):', counts.join(' / '));
  clients.forEach((c) => c.close());
}
await run(1);
await run(3);
process.exit(0);
