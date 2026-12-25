# Sources

How Loadbearing uses sources, how access is recorded, and the library the
project draws on.

## Rules

1. **Own words, credited.** We write ideas in our own words and name where they
   came from. No copied text, figures or transcripts. No chapter-by-chapter
   summary of any book.
2. **Legal access only.** Free official text, the publisher's own samples, a
   copy the owner has bought, official video and official transcripts. No
   pirated copies, no scraped paywalled text.
3. **Record what was really accessed.** Every source used for a page gets an
   access level from the table below, in the page's ledger and in the research
   notes. Never imply a book was read or a talk was watched when it was not.
4. **Memory is a lead, not evidence.** What a model remembers about a source
   may point research in a direction. It cannot be the only support for a
   factual claim on a page.
5. **Mark what is unverified.** A claim that could not be checked is removed or
   labelled as unverified on the page.
6. **No invented numbers.** See [writing-standard.md](writing-standard.md).

## Access levels

Use exactly these labels.

| Label | Meaning |
|---|---|
| `full text read` | The whole work, or the whole relevant chapter or paper, was opened and read |
| `partial read` | An excerpt, sample chapter or part of the page was read. Say which part |
| `transcript read` | The full official transcript of a talk was read. The video was not watched |
| `slides read` | Only the slides were read |
| `abstract only` | Abstract, description or table of contents |
| `secondary summary` | A review or someone else's summary was read, not the work |
| `model memory` | Nothing was opened. Recalled from training |
| `could not access` | Tried and failed. Say why |

A tool's summary of a page is not the page. If an agent read only a
summarising tool's digest and did not see the source text, the level is
`secondary summary`. If it checked some passages in the source text, the level
is `partial read`, naming those passages. A reviewer who later reads more of a
source may raise its level, and the ledger says who did.

Agents cannot watch video. A talk is therefore never recorded as "watched".
The strongest honest level for a talk is `transcript read`.

## How a talk or YouTube video is researched

1. Confirm it exists: title, speaker, event, year, official URL.
2. Look for an official transcript (InfoQ publishes them), the speaker's own
   written version, or the slides. Fetch captions only where a tool returns
   them from the official source.
3. If none is available, record `abstract only` or `could not access`. The talk
   can still be listed as a watch-next pick only if a reliable description
   supports the recommendation, and the ledger says so.
4. The owner can raise the access level by watching a talk and adding notes.
   Record that as "watched by owner" with the date.

## The ledger on each page

The last section of every page is a table:

| Source | Access | Used for |
|---|---|---|
| Author, *Title*, year, link | An access level | Which claims on the page rest on it |

Research notes in `research/<slug>/` carry the longer log, including failed
fetches.

## The library

The verified survey is in
[../research/library-survey.md](../research/library-survey.md). It lists each
book, paper, talk and channel with its confirmed URL, whether it is free, how
its details were verified, and what it is strongest on. That file is the
working list; this section states policy.

### How sources are ranked

| Tier | What | Use |
|---|---|---|
| 1 | Primary: papers, first-party engineering articles and postmortems, official docs, free official books | Can support any claim |
| 2 | Respected books and talks by practitioners | Can support claims; cite the specific part |
| 3 | Educational channels and curated lists | Leads and beginner-friendly watch options. Not sole support for a claim |

### Paid books

Several of the most valuable books are not free. Until the owner supplies a
legally obtained copy, they are used at `abstract only`, `partial read` (the
publisher's sample) or `model memory`, and the ledger says so. Which books to
buy is an owner decision listed in [owner-decisions.md](owner-decisions.md).

## Adding a source

Add it to `research/library-survey.md` with a URL that was opened and
confirmed, its availability, and its verification level. Do not add a source
from memory without marking it `not confirmed (model memory)`.

## When a site refuses the request

From 2026-12-24: if a site refuses an agent's request (an error such as 403,
a login wall, a block page), the agent does not route around the refusal: no
browser-like headers, no alternative fetch tool, no archive side door. The
source is logged as `could not access`, and a fact checker marks the claims
that rest on it `could not verify`. Those claims are then cut, or kept only
with a plain label on the page saying who read the source and that the fact
check could not reach it. An archive copy is used when the archive itself is
the evidence (what a page said on a past date), or when the publisher has
removed or moved the page so that its address no longer serves it. It is not
a side door past a refusal. The ledger says an archive copy was read.

A copy that the authors or their employer publish themselves (an author's
own page, a company's research site) is a source in its own right, and may be
read when the journal's site refuses. The ledger names the copy that was
read, not the journal's address. A copy hosted by anyone else (a course
page, a file-sharing site) is not used: the source is recorded as `could
not access` and supports no claim.

Two published pages were researched before this rule and say so in their
ledgers: `estimate-load` cites an archived copy of one post.

A site's robots file that refuses AI clients is a refusal too. This holds
even when the file names particular AI clients and ours is not among them:
the site's wish is plain. Such a source is `could not access` and supports
no claim, unless the owner rules otherwise for that site.

A robots file with no rule against the path, for anyone, is not a refusal,
even if it carries a preamble that sets no value. A path the file disallows
is not opened, whatever the page says it holds.

A block that names AI clients but disallows only certain folders refuses
those folders, not the site: other paths may be read, and the access log
says what the block disallows. (Orchestrator's reading, 2026-12-25, first
applied to `about.gitlab.com` for step 23; the owner may rule otherwise, and
then the claims resting on that source come out.)

When an author's own page links to a host that refuses, and the same file
sits unchallenged in the author's own directory beside that page, the copy
in the author's directory is the author's copy and may be read. The ledger
names it and says the linked host refused. The refusing host is not retried.

The same holds for documentation whose authors publish its source in their
own public repository: when the documentation site answers with a bot
challenge, the files in the authors' repository may be read. The ledger
names the repository and branch, and says the branch may describe a newer
release than the site. This does not apply when the site's robots file
refuses AI clients: then the authors have said no, and no copy of theirs is
read.

Requests to outside sites carry nothing about this project or its owner:
no project name, repository name, person's name or email in the client
name, a header, a URL or a query. Use the tool's default client name. Check it
before fetching from a personal site. If a page was fetched before the
refusal was noticed, its text is deleted and nothing from it is used; the
notes record that this happened.
