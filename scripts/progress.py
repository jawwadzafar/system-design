#!/usr/bin/env python3
"""Rewrite the path tables in docs/status.md and docs/topic-map.md.

    python3 scripts/progress.py

Both tables come from content/topic-map.json (the order of the path) and from
the files in the repository (how far each page has got). Nothing in them is
typed by hand.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = json.loads((ROOT / "content/topic-map.json").read_text())
START, END = "<!-- progress:start -->", "<!-- progress:end -->"


def state(folder, slug):
    page = ROOT / "content" / folder / f"{slug}.md"
    reviews = ROOT / "reviews" / slug
    rounds = len(list(reviews.glob("fact-check-*.md"))) if reviews.is_dir() else 0
    if page.is_file():
        status = re.search(r"^status:\s*(\S+)", page.read_text(), re.M).group(1)
        if status == "published":
            return "**published**"
        return f"written, in review (round {rounds})" if rounds else "written, awaiting review"
    if (ROOT / "research" / slug).is_dir():
        return "researched, not written"
    return "planned"


def fill(path, table):
    text = path.read_text()
    if START in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: table, text, flags=re.S)
        path.write_text(text)


status_rows, map_rows, done, n = [], [], 0, 0
for stage in MAP["stages"]:
    map_rows += ["", f"### {stage['title']}", "", stage["intro"], "",
                 "| # | Page | Format |", "|---|---|---|"]
    planned = []
    for page in stage["pages"]:
        n += 1
        s = state(page["folder"], page["slug"])
        done += s == "**published**"
        mark = " (published)" if s == "**published**" else ""
        map_rows.append(f"| {n} | {page['title']} `{page['slug']}`{mark} | {page['format']} |")
        if s == "planned":
            planned.append(f"{n} {page['slug']}")
        else:
            status_rows.append(f"| {n} | {page['slug']} | {s} |")
    if planned:
        status_rows.append(f"| | {stage['title']}: {', '.join(planned)} | planned |")
head = f"{done} of {n} pages published."
fill(ROOT / "docs/status.md", "\n".join(
    [START, head, "", "| # | Page | State |", "|---|---|---|", *status_rows, END]))
fill(ROOT / "docs/topic-map.md", "\n".join([START, head, *map_rows, END]))
print(head)
