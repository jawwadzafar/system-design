# Decision log

Choices made while setting the project up, with the reason for each. The
brief's working assumptions are listed first, with what was kept and what was
changed. Later choices are appended at the bottom, dated.

## The brief's working assumptions

| Assumption | Outcome | Why |
|---|---|---|
| Name "Loadbearing", tagline "The decisions that hold a system up" | **Kept** | The name states the editorial idea: a few decisions carry the load. The tagline already says it plainly |
| One decision per page, about 10 minutes | **Kept, made precise** | Fixed at 1,600 to 2,200 words at 200 words a minute, with a budget per section, so "about 10 minutes" can be checked |
| Sections: plain-words opening, when to choose what, trade-offs, rough numbers, how it fails, where to read or watch more | **Kept, with four additions** | See below |
| Depth is layered | **Kept, made testable** | The top seven sections must stand without "Going deeper", and the comprehension reviewer checks exactly that |
| Design drills | **Kept, sequenced** | A drill is written only after the decision pages it uses, and links back to them |
| Link to Zero to Prod for basics | **Kept, bounded** | At most three prerequisite links per page, each with the one fact needed, so a page never depends on a click |

### The four additions to the page

1. **"The short answer" comes first**, before the plain-words opening. The
   reader has little time and a phone; the verdict must be on the first
   screen. It also disciplines the writer: a page whose answer cannot be
   written in a hundred words is two pages.
2. **"Check yourself"**: three questions with hidden answers. It lets the
   reader test themselves, and it gives the comprehension reviewer an
   objective test instead of an opinion.
3. **"Sources" as a ledger with access levels** on every page. The brief asks
   that we never imply a source was read when it was not. Putting the access
   level on the page makes that promise visible to the reader.
4. **"Before you read"**: the bounded link to basics described above.

## Choices made in Phase 1

| Date | Choice | Why |
|---|---|---|
| 2026-12-24 | The exemplar page is "Should you add a cache?" | A decision nearly every engineer meets; strong free primary sources (so the honesty rules could be shown working); real published incidents; numbers that drive the decision; and the central idea, a cache that has become load-bearing, is the project's name in miniature |
| 2026-12-24 | Content is plain Markdown with YAML front matter, no site-specific components | The site generator can change without touching content; pages render on GitHub during private development |
| 2026-12-24 | The site is not built in Phase 1 | The brief asks for a build plan and an exemplar, then review. Building before the stack is approved risks rework |
| 2026-12-24 | Astro is recommended over Docusaurus | No JavaScript needed to read a page, which matters most for phone reading. Owner to confirm |
| 2026-12-24 | System fonts | No download on a weak connection, native look, no licence |
| 2026-12-24 | One brand colour (oxide) plus diagram roles | A small palette is easier to keep accessible; every value was contrast-checked in light and dark |
| 2026-12-24 | Decision flows with side exits are hand-written SVG, not Mermaid | Rendering the exemplar at phone width showed Mermaid shrinking such diagrams to about 10px text |
| 2026-12-24 | Agents cannot watch video, and the access levels say so | YouTube returned no captions to the research agent. Talks are used through transcripts and slides, and labelled |
| 2026-12-24 | A tool's digest of a page counts as `secondary summary` | A researcher reported reading some sources only through a summarising tool. That is not the same as reading the source |
| 2026-12-24 | Research notes and review reports are kept in the repository | The brief asks that how the handbook is built be documented. They are the evidence behind each page |
| 2026-12-24 | Two leak scanners | gitleaks for credential formats; a small project scanner for IPs, e-mail addresses, home paths, attribution and private terms, which gitleaks does not look for |
| 2026-12-24 | A commit-msg hook rejects attribution lines and session links | The project rule is that commits carry no such lines; a hook makes it hold for every session |
| 2026-12-24 | Only the orchestrator runs git | One history, no races between agents |

## Choices made in Phase 2

| Date | Choice | Why |
|---|---|---|
| 2026-12-24 | Owner approved all recommendations and removed the per-page owner gate | Recorded in [owner-decisions.md](owner-decisions.md). A page is published when both agent reviews pass on its final text |
| 2026-12-24 | One research agent per page runs both research skills; one agent writes and draws | 47 pages and 8 drills under a usage limit. The two review gates, the fresh reviewers and the confirming round are unchanged |
| 2026-12-24 | The site follows the device theme; no manual switch | Page images are SVG files that follow the device, so a switch would leave them in the wrong theme |
| 2026-12-24 | The standards are tests: `scripts/check-content.py` | Anatomy, budgets, gates, ledger labels, links and images are checked on every push, so quality does not rest on memory |
| 2026-12-24 | Pages link only to pages whose file exists | The site must be complete at every commit; a link to an unwritten page would be broken |
| 2026-12-24 | The deploy workflow has only a manual trigger with a typed confirmation | Release is a single step that only the owner takes |
| 2026-12-25 | Released: the repository is public, renamed `system-design`, and the deploy workflow runs on every push to `main` (replaces the manual trigger) | The owner approved publishing. Every commit is treated as published; the leak scan and content checks gate each deploy |
| 2026-12-25 | The site's title is "Loadbearing: System Design" | The name alone does not say what the handbook is about; the repository and the address now say "system design" too |
| 2026-12-24 | Area ids live in `content/topic-map.json`, which the site and the checks read | One machine-readable map; `docs/topic-map.md` stays the readable plan |
| 2026-12-24 | An official inquiry or audit counts as a source for an incident, if named as such | Raised by the fact checker on `requirements-first` (a government auditor's report on a government system). Such reports are primary, public and accountable; press reports still do not count |

## Change of direction, 2026-12-24

The owner gave new direction after six pages were published.

| Decision | Why |
|---|---|
| The primary reader is the owner: an experienced engineer learning system design from the foundation to the end | Owner's instruction. Replaces "a reader with only the basics" as the level every page is written for |
| One ordered path of 72 steps in five stages, replacing 48 separate decision pages in three waves plus drills | Owner's instruction: approach and capture first, then building blocks, then decisions, then strategies, then case studies. Caching and similar come after the blocks they rest on |
| Foundations are taught here, not by linking to Zero to Prod | Owner's instruction: this repository is the single source of guidance |
| Four page formats (foundation, building block, decision, case study), each with fixed headings | A method and a mechanism do not fit the decision anatomy. Strategy pages keep the decision format |
| Every page states three things the reader can now do (`learned`), shown at the end with the next step | So a reader knows what they learned and what comes next. The next step is generated from the map, so it cannot go stale |
| 16 new pages: 4 foundations and 12 building blocks. No page was dropped | The old map assumed the blocks were known. All 48 decisions and 8 drills keep a place |
| Existing pages stay in `content/decisions/` and keep their text; three sit in stage 1 with the decision format | Reuse, as instructed. Their "Before you read" sections are revisited when the steps before them are written |
| One fact check and one comprehension review per page; a second round only on a failed gate | Owner's instruction, for speed. No rounds on wording polish |
| Pages are written strictly in path order from step 1 | Owner's instruction. The three pages already in review are finished first |

## 2026-12-26: three case studies ahead of path order

The owner asked for exactly three case studies, out of path order:
`url-shortener`, `news-feed`, `payment-ledger`, held to a higher bar (fresh
research, attempt before answer, recomputed numbers, at least two rejected
alternatives, an extra staff-engineer review). Writing then stops; path order
applies again to later runs. Steps of a worked answer are hidden until opened,
which needs no site change.
