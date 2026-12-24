#!/usr/bin/env python3
"""Mark a page published once both reviews have passed on its final text.

    python3 scripts/publish.py <slug> <fact-check round> <comprehension round>

Sets the two gates to pass with a pointer to the reports, sets status to
published, then runs the content check. It refuses if either report is missing
or does not start with a PASS verdict. It runs no git command.
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
slug, fc, cr = sys.argv[1], sys.argv[2], sys.argv[3]
pages = list((ROOT / "content").glob(f"*/{slug}.md"))
if len(pages) != 1:
    sys.exit(f"no single page for {slug}")
today = date.today().isoformat()
for name, n in (("fact-check", fc), ("comprehension", cr)):
    report = ROOT / "reviews" / slug / f"{name}-{n}.md"
    if not report.is_file():
        sys.exit(f"missing {report}")
    head = report.read_text()[:600]
    if not re.search(r"\bPASS\b", head) or re.search(r"\bFAIL\b", head.split("PASS")[0]):
        sys.exit(f"{report.name} does not open with a PASS verdict")
text = pages[0].read_text()
text = re.sub(r"^fact_check:.*$", f"fact_check: pass          # round {fc}, {today}, reviews/{slug}/fact-check-{fc}.md", text, count=1, flags=re.M)
text = re.sub(r"^comprehension:.*$", f"comprehension: pass       # round {cr}, {today}, reviews/{slug}/comprehension-{cr}.md", text, count=1, flags=re.M)
text = re.sub(r"^status:.*$", "status: published", text, count=1, flags=re.M)
text = re.sub(r"^last_reviewed:.*$", f"last_reviewed: {today}", text, count=1, flags=re.M)
pages[0].write_text(text)
sys.exit(subprocess.call([sys.executable, str(ROOT / "scripts/check-content.py"), slug]))
