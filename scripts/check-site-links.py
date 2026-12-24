#!/usr/bin/env python3
"""Check that every internal link and asset in the built site resolves.

    python3 scripts/check-site-links.py site/dist [base-path]

External links are checked by the fact checker when a page is reviewed, not
here, so a build never fails because someone else's site is down.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

dist = Path(sys.argv[1]).resolve()
base = (sys.argv[2] if len(sys.argv) > 2 else "/").rstrip("/") + "/"
broken = 0
pages = sorted(dist.rglob("*.html"))
for page in pages:
    if "pagefind" in page.parts:
        continue
    here = base + page.relative_to(dist).as_posix()
    html = page.read_text()
    for ref in set(re.findall(r'(?:href|src)="([^"]+)"', html)):
        if re.match(r"(https?:|mailto:|data:|#)", ref):
            continue
        path = unquote(urlparse(urljoin(here, ref)).path)
        if not path.startswith(base):
            print(f"{page.relative_to(dist)}: link leaves the site base: {ref}")
            broken += 1
            continue
        target = dist / path[len(base):]
        if path.endswith("/"):
            target = target / "index.html"
        if not target.is_file():
            print(f"{page.relative_to(dist)}: broken link {ref}")
            broken += 1
print(f"check-site-links: {len(pages)} pages, {broken} broken")
# No pages means the build failed or was never run: that is not a pass.
sys.exit(1 if broken or not pages else 0)
