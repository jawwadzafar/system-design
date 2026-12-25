# Release checklist

> **Released 2026-12-25 on the owner's instruction.** The repository is public
> and every push to `main` deploys. The rules below about who releases are
> history; the leak and content checks still apply to every push.

Run before the repository is made public or the site is deployed, and again
before every later release. The release checker agent runs it and writes
`reviews/release/<date>.md`. **The owner makes the release decision and
performs the public actions.** No agent changes visibility, deploys or
publishes.

A release is `GO` only when every box is ticked on the commit being released.

## 1. Leaks: the full history

- [ ] `.leak-denylist` exists and holds the owner's private terms.
- [ ] `python3 scripts/leak-scan.py --history` is clean (every commit and
      commit message, on every branch and tag).
- [ ] `python3 scripts/leak-scan.py --tree` is clean.
- [ ] `gitleaks git . --config .gitleaks.toml --redact` is clean over all
      commits.
- [ ] `git log --all --format='%an <%ae> | %cn <%ce>' | sort -u` shows only
      the intended author identity.
- [ ] No commit message contains a co-author line, session link or tool
      attribution.
- [ ] There are no stray branches, tags or stashes holding unreviewed work
      (`git branch -a`, `git tag`, `git stash list`).
- [ ] A person has read through every file that will be public, looking for
      private project or employer details, internal names and personal data.
- [ ] The repository's issues, pull requests, wiki, Actions logs and releases
      contain nothing private. These become public with the repository and are
      not in the git history.

If anything is found in a pushed commit: revoke any exposed credential first.
Then the owner decides between rewriting history and publishing a fresh
repository made from the clean current tree.

## 2. Content

- [ ] Every page to be published has `fact_check: pass` and
      `comprehension: pass`, on the current text, with reports in `reviews/`.
- [ ] Every such page has a source ledger with honest access levels.
- [ ] No copied text beyond short marked quotations. No copied figures.
- [ ] Every number is sourced, derived or marked illustrative.
- [ ] Unpublished drafts are excluded from the site build, or are acceptable
      to show.
- [ ] Research notes and review reports are acceptable to publish as they are
      (they are part of the repository), or are moved out before release.

## 3. Site

- [ ] The build passes all checks in [build-plan.md](build-plan.md).
- [ ] All links resolve.
- [ ] Pages checked on a real phone, light and dark.
- [ ] Page weight within target.

## 4. Legal and housekeeping

- [ ] A licence for text and a licence for code are chosen and present.
- [ ] The README describes the project accurately.
- [ ] Third-party tools and libraries are credited where their licences ask.
- [ ] [status.md](status.md) is current.

## 5. First release (done on 2026-12-25, kept as history)

Release is one decision and three clicks, all the owner's:

- [ ] Owner has read the release report (`reviews/release/<date>.md`) and
      says go.
- [ ] Settings > General > Change repository visibility > Public.
- [ ] Settings > Pages > Source: **GitHub Actions**.
- [ ] Actions > "Deploy site to GitHub Pages" > Run workflow, typing
      `release` to confirm. The workflow repeats the full-history leak scan
      and the content checks, builds the site for its public address, and
      deploys it. It has no other trigger and has never been run.

## After release

- [ ] Confirm the public repository shows only what was intended.
- [ ] Turn on the hosting platform's own secret scanning and push protection
      for the repository.
- [ ] Record the release in `docs/status.md`.
