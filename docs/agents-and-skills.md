# Agents and skills

The project's roles are defined as files in the repository, so any session can
run the workflow the same way. This page is the index; the workflow they fit
into is in [workflow.md](workflow.md).

## Two kinds of file

- **An agent** (`.claude/agents/<name>.md`) defines a role: who it is, which
  tools it has, what it may touch.
- **A skill** (`.claude/skills/<name>/SKILL.md`) defines a procedure: the
  steps, the output format, the rules.

Each agent follows one skill. They are kept apart so that a procedure can also
be run by the main session or read by a person, and so that a role's
permissions are visible in one short file.

## The set

| Stage | Agent | Skill | Tools | Output |
|---|---|---|---|---|
| Research: books, papers, articles | `researcher-written` | `research-written` | read, write, web, shell for downloads | `research/<slug>/written-sources.md` |
| Research: talks, YouTube, incidents | `researcher-talks` | `research-talks` | read, write, web, shell for downloads | `research/<slug>/talks-and-incidents.md` |
| Writing | `writer` | `write-page` | read, write. No web | `content/decisions/<slug>.md` |
| Diagrams | `diagrammer` | `make-diagram` | read, write, shell for rendering | Mermaid in the page, SVG in `content/assets/<slug>/` |
| Fact check | `fact-checker` | `fact-check` | read, write, web, shell for downloads | `reviews/<slug>/fact-check-N.md` |
| Comprehension review | `comprehension-reviewer` | `comprehension-review` | read, and write of its own report | `reviews/<slug>/comprehension-N.md` | |
| Release | `release-checker` | `release-check` | read, write, shell | `reviews/release/<date>.md` |

## Why the tools differ

- **The writer has no web access.** It can only state what the research notes
  support. A gap shows up as a gap, not as a confident sentence from memory.
- **The comprehension reviewer can only read.** It is told to read the page and
  its images and nothing else. Its value is that it knows only what the page
  says.
- **The fact checker has the web but does not edit the page.** The one who
  finds a problem is not the one who fixes it.
- **The release checker cannot publish.** It reports; the owner acts.
- **No agent runs git.** The orchestrator commits, so there is one history and
  no races.

## Using them

In a session started in this repository, the agents are available by name:

```text
Use the researcher-written agent on slug read-replicas.
Brief: should you add read replicas; in scope: lag, failover,
read-your-writes; out of scope: sharding.
```

Agents defined during a session are picked up by the next session. In the
session that created them (Phase 1), general-purpose agents were pointed at
the same agent and skill files instead; the procedure was identical.

## Research across books, talks and YouTube

- Books and papers: `researcher-written`. Paid books are used only through a
  legally obtained copy or the publisher's sample.
- Talks and YouTube: `researcher-talks`. Agents cannot watch video. They read
  official transcripts, slides and written versions, and log exactly that. In
  Phase 1, YouTube returned no captions to the agent; talks with transcripts
  on InfoQ and slides on USENIX were usable.
- The owner can add what agents cannot: notes from watching a talk, or from a
  book they own. See [sources.md](sources.md).

## Changing an agent or skill

Edit the file, and note the change in [status.md](status.md). If a rule in a
skill and a rule in a standard disagree, the standard in `docs/` wins and the
skill is corrected.
