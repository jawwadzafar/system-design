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
