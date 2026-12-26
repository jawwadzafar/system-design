# Loadbearing: instructions for agents

Read `docs/brief.md` fully before doing anything. Keep every decision, process and
standard in `docs/`, so a new session can resume from the repo alone.
Keep `docs/status.md` current: what is done, what is next, what is blocked.

- Commit and push after each meaningful unit of work.
- Commits are authored by the repo's configured git user. No Co-Authored-By,
  session links or AI attribution anywhere.
- No secrets, real IPs or personal hostnames. No employer or private project details.
- The repo is PUBLIC and every push to `main` deploys the site to
  https://jawwadzafar.github.io/system-design/. Treat every commit as published:
  never skip the hooks. Do not change repository settings or visibility.

## Books

The site has Book 0 "Start here", Book 1 (the 72-step path) and Book 2 "Hard
problems" (later, nothing written). See `docs/books.md`.

**"Resume" must not write any further Book 0 page until the owner says so.**
Only part A (pages 1 to 6) exists; parts B to E stay unwritten and closed
(`content/books.json`). Do not rewrite Book 1 pages, and keep their URLs.

## When the owner says "resume"

Carry on writing without asking questions.

1. Run `scripts/setup.sh`, then read `docs/status.md`, `docs/workflow.md` and
   `content/topic-map.json`.
2. Check `git status` for unfinished drafts and finish those first.
3. Take unpublished steps strictly in path order. Spin up the agents in
   `.claude/agents/` for each: `researcher-written` and `researcher-talks`,
   then `writer` (with `diagrammer`), then `fact-checker` and
   `comprehension-reviewer`. Publish only when both reviews pass.
4. Keep two pages in progress (one if the owner wants to save usage). Commit and
   push each finished page, check the deploy, and update `docs/status.md`.
5. A number limits the run: "resume 5" means publish five pages, then stop.

Use whichever model the session is running; no agent depends on a specific one.

In a fork or without push access: commit on a branch and open a pull request instead,
and skip the deploy check.
