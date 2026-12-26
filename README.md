<img src="brand/logo-mark.svg" width="56" alt="Loadbearing mark">

# Loadbearing: System Design

**The decisions that hold a system up.**

System design as one ordered path, for an experienced engineer who wants to
learn it properly: how to approach and capture a design, the building blocks
from first principles, the decisions and trade-offs, the strategies, then
full case studies. Each step is about ten minutes, written to be read on a
phone, and states what it rests on and how much of each source was read.

**Read it: https://jawwadzafar.github.io/system-design/**

Three books:

- **[Start here](https://jawwadzafar.github.io/system-design/start/)**: you built
  an app, often with AI, it works, and you cannot explain it yet. Short pages,
  everyday words, one story. Skippable. Part A is written ([docs/books.md](docs/books.md)).
- **The path**: the 72 steps described above.
- **Hard problems**: later.

Status: public. The path is complete; Book 0 has its first part.

- The path, in order: [docs/topic-map.md](docs/topic-map.md)
- Where things stand: [docs/status.md](docs/status.md)
- How the project is run: [docs/](docs/README.md)

## Continue the writing

Anyone can clone this and carry on. The research method, writing standard,
agents (`.claude/agents/`) and skills (`.claude/skills/`) are all in the repo.

You need Git, Python 3, Node 24 and [Claude Code](https://claude.com/claude-code)
with web search and fetch allowed. [gitleaks](https://github.com/gitleaks/gitleaks)
is recommended.

```bash
git clone https://github.com/jawwadzafar/system-design
cd system-design
scripts/setup.sh                       # turns on the leak-scanning git hooks
(cd site && npm ci && npx playwright install chromium)
claude                                 # then say: resume   (or: resume 5)
```

[CLAUDE.md](CLAUDE.md) says what "resume" does. Without push access, work in a
fork and open a pull request; pushing to `main` here deploys the site.

Read [docs/leak-protection.md](docs/leak-protection.md) before committing anything.
