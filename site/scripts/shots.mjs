// Phone screenshots of built pages, for review and for checking diagrams.
//
//   npm run build && npm run shots -- decisions/add-a-cache [--dark] [--width 390]
//   npm run shots -- /            (the home page)
//
// Writes numbered slices to site/.shots/<name>/, which git ignores. Serves
// dist/ itself, so nothing else needs to be running. LB_CHROMIUM may point at
// a Chromium binary; otherwise Playwright's own is used.
import { createServer } from 'node:http';
import { readFile, mkdir, rm } from 'node:fs/promises';
import { extname, join, resolve } from 'node:path';
import { chromium } from 'playwright';

const args = process.argv.slice(2);
const dark = args.includes('--dark');
const wi = args.indexOf('--width');
const width = wi >= 0 ? Number(args[wi + 1]) : 390;
const target = args.find((a, i) => !a.startsWith('--') && args[i - 1] !== '--width') || '/';
const dist = resolve(import.meta.dirname, '../dist');
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.webmanifest': 'application/manifest+json' };

const server = createServer(async (req, res) => {
  let path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (path.endsWith('/')) path += 'index.html';
  try {
    const body = await readFile(join(dist, path));
    res.writeHead(200, { 'content-type': types[extname(path)] || 'application/octet-stream' });
    res.end(body);
  } catch {
    res.writeHead(404).end('not found');
  }
});
await new Promise((r) => server.listen(0, 'localhost', r));
const port = server.address().port;

const name = target.replace(/^\/|\/$/g, '').replace(/\//g, '-') || 'home';
const out = resolve(import.meta.dirname, '../.shots', name);
if (!dark) await rm(out, { recursive: true, force: true });
await mkdir(out, { recursive: true });

const browser = await chromium.launch(process.env.LB_CHROMIUM ? { executablePath: process.env.LB_CHROMIUM } : {});
const page = await browser.newPage({ viewport: { width, height: 844 }, deviceScaleFactor: 2, colorScheme: dark ? 'dark' : 'light' });
const res = await page.goto(`http://localhost:${port}/${target.replace(/^\/|\/$/g, '')}${target === '/' ? '' : '/'}`);
if (!res.ok()) { console.error(`page not found: ${target}`); process.exit(1); }
// Open the self-check answers only when asked: reviewers answer first.
if (args.includes('--open')) await page.evaluate(() => document.querySelectorAll('details').forEach((d) => (d.open = true)));
await page.addStyleTag({ content: '.jump{display:none}' });
// Images load lazily on the site; a screenshot does not scroll, so load them all first.
await page.evaluate(async () => {
  const imgs = [...document.images];
  imgs.forEach((img) => (img.loading = 'eager'));
  await Promise.all(imgs.map((img) => img.decode().catch(() => {})));
});
const missing = await page.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).length);
if (missing) { console.error(`${missing} image(s) failed to load`); process.exit(3); }
const height = await page.evaluate(() => document.documentElement.scrollHeight);
const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
const wide = overflow
  ? await page.evaluate(() => [...document.querySelectorAll('main *')]
      .filter((e) => e.getBoundingClientRect().right > window.innerWidth + 1)
      .slice(0, 5)
      .map((e) => `${e.tagName.toLowerCase()}: ${e.textContent.trim().slice(0, 60)}`))
  : [];
const slice = 1300;
let n = 0;
for (let y = 0; y < height; y += slice) {
  n += 1;
  await page.screenshot({
    path: join(out, `${String(n).padStart(2, '0')}-${dark ? 'dark' : 'light'}.png`),
    clip: { x: 0, y, width, height: Math.min(slice, height - y) },
    fullPage: true,
  });
}
await browser.close();
server.close();
console.log(`${n} slices in ${out}${overflow ? `\nWARNING: the page scrolls sideways at this width. Too wide:\n  ${wide.join('\n  ')}` : ''}`);
if (overflow) process.exit(2);
