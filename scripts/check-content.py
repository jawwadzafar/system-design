#!/usr/bin/env python3
"""Check every content page against the standards in docs/.

    python3 scripts/check-content.py            all pages
    python3 scripts/check-content.py <slug>     one page, with its word counts

Standard library only. Exit status 1 if any page has an error. The rules come
from docs/writing-standard.md, docs/visual-standard.md and docs/sources.md;
change the document and this script together.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
MAP = json.loads((CONTENT / "topic-map.json").read_text())

FIELDS = ["title", "slug", "type", "stage", "learned", "summary", "minutes", "status",
          "fact_check", "comprehension", "last_reviewed"]
STATUS = {"draft", "in-review", "published"}
GATE = {"pending", "pass", "fail"}
ACCESS = ["full text read", "partial read", "transcript read", "slides read",
          "abstract only", "secondary summary", "model memory",
          "could not access"]
DECISION_SECTIONS = [
    "The short answer", "Before you read", "In plain words",
    "When to choose what", "What it costs", "Rough numbers", "How it fails",
    "Going deeper", "Check yourself", "Read or watch next", "Sources"]
FOUNDATION_SECTIONS = [
    "The short version", "Why this matters", "The idea", "How to do it",
    "A worked example", "Where it goes wrong", "Check yourself",
    "Read or watch next", "Sources"]
BLOCK_SECTIONS = [
    "The short version", "Before you read", "In plain words", "How it works",
    "What it costs", "Rough numbers", "How it fails", "Going deeper",
    "Check yourself", "Read or watch next", "Sources"]
CASE_SECTIONS = [
    "The brief", "Before you start", "Your turn", "A worked answer",
    "Where designs go wrong", "Going deeper", "Check yourself",
    "Read or watch next", "Sources"]
SECTIONS = {"decision": DECISION_SECTIONS, "foundation": FOUNDATION_SECTIONS,
            "building-block": BLOCK_SECTIONS, "case-study": CASE_SECTIONS}
FOLDERS = "decisions|foundations|blocks|cases|start"
BOOKS = json.loads((CONTENT / "books.json").read_text())
# Book 0 (docs/writing-standard.md, "Book 0").
START_FIELDS = ["title", "slug", "type", "stage", "summary", "minutes", "status",
                "fact_check", "comprehension", "last_reviewed"]
START_WORDS = (300, 600)
START_WPM = 150
START_TRY = "Try it on your app"  # optional, and brief
START_END = ["Go deeper", "Sources"]
# Story-style pages being replaced one by one; remove each slug as it goes.
START_OLD = {"how-your-phone-finds-it", "ask-and-reply",
             "what-a-server-is", "where-data-is-saved", "putting-it-live"}
REPORT_VOICE = [r"reports? that", r"according to", r"states that"]
# section: (minimum, maximum) words. None means no limit on that side.
BUDGET = {
    "The short answer": (None, 100),
    "Before you read": (None, 60),
    "In plain words": (150, 300),
    "When to choose what": (400, 650),
    "What it costs": (150, 250),
    "Rough numbers": (150, 250),
    "How it fails": (300, 450),
    "Going deeper": (250, 400),
    "Check yourself": (None, 200),
    "Read or watch next": (None, 150),
}
TOTAL = {"decision": (1700, 2300), "foundation": (1700, 2600),
         "building-block": (1900, 2800), "case-study": (2400, 4200)}
AVOID = ["simply", "obviously", "of course", "basically", "leverage",
         "robust", "seamless", "blazing"]


def front_matter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    data = {}
    last = None
    for line in m.group(1).splitlines():
        if line.startswith("  - ") and last:
            if not isinstance(data[last], list):
                data[last] = []
            data[last].append(line[4:].strip().strip('"'))
        elif ":" in line:
            key, value = line.split(":", 1)
            value = re.sub(r"\s+#.*$", "", value).strip().strip('"')
            last = key.strip()
            data[last] = value
    return data, text[m.end():]


def count_words(md):
    """Words a reader reads: no code, diagram source, alt text or addresses."""
    md = re.sub(r"```.*?```", " ", md, flags=re.S)
    md = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md)
    md = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", md)
    md = re.sub(r"<[^>]+>", " ", md)
    md = re.sub(r"^\s*\|[-| :]+\|\s*$", " ", md, flags=re.M)
    md = re.sub(r"[#*_`|>]", " ", md)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’%.,:/×÷-]*", md))


def sections(body):
    parts = re.split(r"^## (.+)$", body, flags=re.M)
    return [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]


def known_slugs():
    """slug -> (format, stage id, folder, position on the path)."""
    out, n = {}, 0
    for stage in MAP["stages"]:
        for page in stage["pages"]:
            n += 1
            out[page["slug"]] = (page["format"], stage["id"], page["folder"], n)
    return out


def check_svg(path, errors):
    svg = path.read_text()
    if "prefers-color-scheme: dark" not in svg:
        errors.append(f"{path.name}: no dark-mode styles")
    for size in re.findall(r"font-size:\s*([0-9.]+)px", svg):
        if float(size) < 13:
            errors.append(f"{path.name}: text at {size}px, under 13px")
    for size in re.findall(r'font-size="([0-9.]+)"', svg):
        if float(size) < 13:
            errors.append(f"{path.name}: text at {size}px, under 13px")
    m = re.search(r'viewBox="0 0 ([0-9.]+) ', svg)
    if not m:
        errors.append(f"{path.name}: no viewBox")
    elif float(m.group(1)) > 400:
        errors.append(f"{path.name}: viewBox wider than 400; draw for a phone")
    if "<title" not in svg:
        errors.append(f"{path.name}: no <title>")


def check_targets(path, body, data, errors):
    """Images exist and are sound; page links point at written pages."""
    for alt, target in re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", body):
        if not alt.strip():
            errors.append(f"image without alt text: {target}")
        file = (path.parent / target).resolve()
        if not file.is_file():
            errors.append(f"image not found: {target}")
        elif file.suffix == ".svg":
            check_svg(file, errors)
        else:
            errors.append(f"image is not SVG: {target}")
    for target in re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)", body):
        if re.match(r"https?://", target) or target.startswith("#"):
            continue
        m = re.match(rf"^(?:\./|\.\./({FOLDERS})/)?([a-z0-9-]+)\.md(#.*)?$", target)
        if not m:
            errors.append(f"link is neither a web address nor a page: {target}")
            continue
        folder = m.group(1) or path.parent.name
        other = CONTENT / folder / f"{m.group(2)}.md"
        if not other.is_file():
            errors.append(f"link to a page that is not written: {target}")
        elif data["status"] == "published":
            other_data, _ = front_matter(other.read_text())
            if other_data.get("status") != "published":
                errors.append(f"published page links to an unpublished one: {target}")


def check_ledger(secs, errors, minimum):
    ledger = dict(secs).get("Sources", "")
    rows = [r for r in ledger.splitlines() if r.startswith("|")][2:]
    if not rows:
        errors.append("no source ledger table")
    strong = 0
    for row in rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        access = cells[1] if len(cells) > 1 else ""
        if not any(access.startswith(label) for label in ACCESS):
            errors.append(f"ledger: unknown access level '{access[:30]}'")
        if access.startswith(("full text read", "partial read", "transcript read")):
            strong += 1
    if rows and strong < minimum:
        errors.append("ledger: too few sources read in full or in part")


def start_pages():
    """slug -> (page number, part) for every Book 0 page with a slug."""
    return {p["slug"]: (p["n"], part) for part in BOOKS["book0"]["parts"]
            for p in part["pages"] if "slug" in p}


def check_start(path, verbose=False):
    """A Book 0 page: the topic, a picture, numbered steps, the limit. Short."""
    errors, notes = [], []
    data, body = front_matter(path.read_text())
    if data is None:
        return ["no front matter"], notes
    errors += [f"front matter: missing {f}" for f in START_FIELDS if f not in data]
    if errors:
        return errors, notes
    known = start_pages()
    if data["slug"] != path.stem or path.stem not in known:
        return ["slug must match the file and be listed in content/books.json"], notes
    number, part = known[path.stem]
    if not part["open"]:
        errors.append(f"part '{part['id']}' is closed: the owner has not asked for it")
    title = next(p["title"] for p in part["pages"] if p["n"] == number)
    if data["title"] != title:
        errors.append("title differs from content/books.json")
    if (data["type"], data["stage"]) != ("start", part["id"]):
        errors.append(f"type and stage should be start and {part['id']}")
    if data["status"] not in STATUS:
        errors.append(f"unknown status {data['status']}")
    for gate in ("fact_check", "comprehension"):
        if data[gate] not in GATE:
            errors.append(f"unknown {gate} value {data[gate]}")
    if data["status"] == "published":
        if data["fact_check"] != "pass" or data["comprehension"] != "pass":
            errors.append("published without both reviews passing")
        for name in ("fact-check", "comprehension"):
            if not list((ROOT / "reviews" / path.stem).glob(f"{name}-*.md")):
                errors.append(f"published with no {name} report in reviews/")
    if not body.lstrip().startswith(f"# {data['title']}"):
        errors.append("the first heading is not the title")
    secs = sections(body)
    names = [name for name, _ in secs]
    old = path.stem in START_OLD
    if names[-2:] != START_END:
        errors.append(f"a Book 0 page ends with {START_END}")
    rest = [n for n in names[:-2] if n != START_TRY]
    if not old:
        if not rest or not rest[-1].startswith("The limit"):
            errors.append('the last section before "Try it" is "The limit…"')
        intro = body.split("\n## ")[0]
        if "![" not in intro or count_words(intro.split("![")[0]) > 60:
            errors.append("open with the topic (60 words at most) and then the picture")
        if not re.search(r"^1\. ", body.split("\n## Try it")[0], re.M):
            errors.append("follow the request with numbered steps")
        if count_words(dict(secs).get(START_TRY, "")) > 90:
            errors.append(f'"{START_TRY}" is over 90 words')
        for block in re.findall(r"```\w*\n(.*?)```", body, re.S):
            errors += [f"code line over 48 characters: {line[:40]}"
                       for line in block.splitlines() if len(line) > 48]
    above = body.split("\n## Sources")[0]
    words = count_words(above)
    if verbose:
        print(f"  {words:5d}  words above Sources")
    low, high = (525, 1000) if old else START_WORDS
    if not low <= words <= high:
        errors.append(f"{words} words; a Book 0 page is {low} to {high}")
    minutes = max(1, round(words / START_WPM))
    if str(minutes) != data["minutes"]:
        errors.append(f"minutes should be {minutes} ({words} words / {START_WPM})")
    for word in AVOID + REPORT_VOICE:
        if re.search(rf"\b{word}\b", above, re.I):
            errors.append(f'wording to avoid: "{word}"')
    if re.search(r"https?://", re.sub(r"\]\([^)]*\)", "]", above)) or re.search(r"\]\(https?:", above):
        errors.append("outside links belong in Sources only")
    pictures = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", body)
    if pictures != [f"../assets/start/picture-{number}.svg"]:
        errors.append(f"exactly one picture: assets/start/picture-{number}.svg")
    deeper = re.search(r"\[Book 1, step (\d+): [^\]]*\]\(\.\./\w+/([a-z0-9-]+)\.md\)",
                       dict(secs).get("Go deeper", ""))
    if not deeper:
        errors.append('Go deeper needs a link "Book 1, step N: title"')
    elif known_slugs().get(deeper.group(2), (0, 0, 0, 0))[3] != int(deeper.group(1)):
        errors.append(f"{deeper.group(2)} is not step {deeper.group(1)}")
    check_targets(path, body, data, errors)
    check_ledger(secs, errors, 2)
    return errors, notes


def check_page(path, verbose=False):
    errors, notes = [], []
    text = path.read_text()
    data, body = front_matter(text)
    if data is None:
        return ["no front matter"], notes
    for field in FIELDS:
        if field not in data:
            errors.append(f"front matter: missing {field}")
    if errors:
        return errors, notes
    slug, kind = data["slug"], data["type"]
    known = known_slugs()
    if slug != path.stem:
        errors.append("slug does not match the file name")
    if slug not in known:
        errors.append("slug is not in content/topic-map.json")
    elif known[slug][:3] != (kind, data["stage"], path.parent.name):
        errors.append(f"type, stage and folder should be {known[slug][:3]}")
    learned = data["learned"] if isinstance(data["learned"], list) else []
    if len(learned) != 3:
        errors.append("learned needs exactly three outcomes")
    for item in learned:
        if len(item.split()) > 22:
            errors.append(f"learned outcome over 22 words: {item[:40]}")
    if data["status"] not in STATUS:
        errors.append(f"unknown status {data['status']}")
    for gate in ("fact_check", "comprehension"):
        if data[gate] not in GATE:
            errors.append(f"unknown {gate} value {data[gate]}")
    if data["status"] == "published":
        if data["fact_check"] != "pass" or data["comprehension"] != "pass":
            errors.append("published without both reviews passing")
        reviews = ROOT / "reviews" / slug
        for name in ("fact-check", "comprehension"):
            if not list(reviews.glob(f"{name}-*.md")):
                errors.append(f"published with no {name} report in reviews/")
    if len(data["title"]) > 60:
        errors.append("title over 60 characters")
    if not body.lstrip().startswith(f"# {data['title']}"):
        errors.append("the first heading is not the title")

    secs = sections(body)
    names = [name for name, _ in secs]
    wanted = SECTIONS.get(kind, DECISION_SECTIONS)
    if names != wanted:
        errors.append(f"sections are {names}; the standard asks for {wanted}")
    total = 0
    for name, content in secs:
        if name == "Sources":
            continue
        words = count_words(content)
        total += words
        low, high = BUDGET.get(name, (None, None)) if kind == "decision" else (None, None)
        if name in ("The short answer", "The short version", "The brief") and words > 100:
            errors.append(f"{name}: {words} words, over 100")
        elif high and words > high * 1.1:
            errors.append(f"{name}: {words} words, budget {low or 0} to {high}")
        elif (high and words > high) or (low and words < low):
            notes.append(f"{name}: {words} words, budget {low or 0} to {high}")
        if verbose:
            print(f"  {words:5d}  {name}")
    low, high = TOTAL.get(kind, (0, 10 ** 6))
    if not low <= total <= high:
        errors.append(f"{total} words; a {kind} is {low} to {high}")
    minutes = max(1, round(total / 200))
    if str(minutes) != data["minutes"]:
        errors.append(f"minutes should be {minutes} ({total} words / 200)")
    if verbose:
        print(f"  {total:5d}  total, {minutes} minutes")

    above = body.split("\n## Sources")[0]
    for line in body.splitlines():
        if line.startswith("|") and not re.match(r"^\|[-| :]+\|$", line):
            cells = re.sub(r"\\\|", "", line).strip().strip("|").split("|")
            if len(cells) > 3:
                errors.append(f"table with {len(cells)} columns: {line[:50]}")
                break
    for block in re.findall(r"```(\w*)\n(.*?)```", body, re.S):
        if block[0] == "mermaid":
            if not re.match(r"\s*(flowchart|graph) TD", block[1]):
                errors.append("Mermaid is only for a top-to-bottom flowchart")
            continue
        for line in block[1].splitlines():
            if len(line) > 48:
                errors.append(f"code line over 48 characters: {line[:40]}")
    for word in AVOID:
        if re.search(rf"\b{word}\b", above, re.I):
            errors.append(f'word to avoid: "{word}"')
    if re.search(r"\bholds? (the |a |your )?\w* ?up\b", above, re.I):
        notes.append('"holds up" can be read as "delays"; reword')
    if "—" in body:
        notes.append("em dash; the house style uses commas, colons or full stops")

    check_targets(path, body, data, errors)

    check_ledger(secs, errors, 3)
    check = dict(secs).get("Check yourself", "")
    if len(re.findall(r"<details>", check)) != 3:
        errors.append("Check yourself needs exactly three <details> questions")
    if kind != "case-study" and len(re.findall(r"<details>", body)) != 3:
        errors.append("only a case study may hide text outside Check yourself")
    if kind == "case-study":
        answer = dict(secs).get("A worked answer", "")
        if len(re.findall(r"<details>", answer)) < 3:
            errors.append("A worked answer needs its steps hidden in <details>")
    return errors, notes


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    failed = 0
    pages = sorted(p for p in CONTENT.glob("*/*.md") if p.parent.name in FOLDERS.split("|"))
    if only:
        pages = [p for p in pages if p.stem == only]
        if not pages:
            sys.exit(f"no page with slug {only}")
    for path in pages:
        if only:
            print(f"{path.relative_to(ROOT)}")
        check = check_start if path.parent.name == "start" else check_page
        errors, notes = check(path, verbose=bool(only))
        for note in notes:
            print(f"note   {path.stem}: {note}")
        for error in errors:
            print(f"ERROR  {path.stem}: {error}")
        failed += bool(errors)
    brand = (ROOT / "brand/tokens.css").read_text()
    site = ROOT / "site/src/styles/tokens.css"
    if site.is_file() and site.read_text() != brand:
        print("ERROR  site/src/styles/tokens.css differs from brand/tokens.css")
        failed += 1
    print(f"check-content: {len(pages)} pages, {failed} with errors")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
