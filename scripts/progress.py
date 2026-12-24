#!/usr/bin/env python3
"""Rewrite the progress table in docs/status.md from the files in the repo.

    python3 scripts/progress.py

A page's state is read from what exists: research notes, the page file and
its front matter, and review reports. Nothing here is typed by hand.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = json.loads((ROOT / "content/topic-map.json").read_text())
START, END = "<!-- progress:start -->", "<!-- progress:end -->"


def state(kind, slug):
    page = ROOT / "content" / kind / f"{slug}.md"
    reviews = ROOT / "reviews" / slug
    rounds = len(list(reviews.glob("fact-check-*.md"))) if reviews.is_dir() else 0
    if page.is_file():
        status = re.search(r"^status:\s*(\S+)", page.read_text(), re.M).group(1)
        if status == "published":
            return f"**published** ({rounds} fact-check rounds)"
        return f"written, in review (round {rounds})" if rounds else "written, awaiting review"
    if (ROOT / "research" / slug).is_dir():
        return "researched, not written"
    return "planned"


rows, done, total = [], 0, 0
items = [("decisions", p["slug"], p["wave"]) for a in MAP["areas"] for p in a["pages"]]
items += [("drills", d["slug"], d["wave"]) for d in MAP["drills"]]
for wave in (1, 2, 3):
    planned = []
    for kind, slug, w in items:
        if w != wave:
            continue
        total += 1
        s = state(kind, slug)
        done += s.startswith("**published")
        name = slug if kind == "decisions" else f"drill: {slug}"
        if s == "planned":
            planned.append(name)
        else:
            rows.append(f"| {name} | {wave} | {s} |")
    if planned:
        rows.append(f"| {', '.join(planned)} | {wave} | planned |")
table = "\n".join([START, f"{done} of {total} pages published.", "",
                   "| Page | Wave | State |", "|---|---|---|", *rows, END])
status = ROOT / "docs/status.md"
text = status.read_text()
if START in text:
    text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: table, text, flags=re.S)
    status.write_text(text)
print(f"{done} of {total} published")
