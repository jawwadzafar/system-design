---
name: release-check
description: Run the Loadbearing release checklist, including the leak scan over the full git history, and write a go or no-go report. Use before the owner makes the repository public or publishes the site. Never changes visibility or deploys.
---

# Release check

Output: `reviews/release/<date>.md`. You check and report. You do not publish,
deploy, change repository visibility or settings, or rewrite git history.
Those are the owner's actions.

Read first: `docs/release-checklist.md` and `docs/leak-protection.md`.

## Steps

1. **Run every item in `docs/release-checklist.md` in order.** Record the
   command, its result and the date for each. Do not skip an item because it
   passed last time.
2. **Leak scan, full history.**
   - `python3 scripts/leak-scan.py --history`
   - `python3 scripts/leak-scan.py --tree`
   - `gitleaks git . --config .gitleaks.toml --redact` (all commits). If
     gitleaks is not installed locally, confirm the CI job "Leak scan" passed
     on the commit being released and record its run.
   - If `.leak-denylist` is missing, stop and ask the owner to create it. The
     private-terms check is not optional for a release.
3. **Read what a scanner cannot judge.** Skim every file that will be public
   for private project or employer details, real people's personal data, and
   internal names. Check commit messages and author details across the history.
4. **Content gates.** Every page marked `published` or `approved` has a passing
   fact check and comprehension review on its current text, and an honest
   ledger.
5. **Licences and attribution.** No copied text or figures. A licence file
   exists for text and for code.
6. **Write the report**: `GO` or `NO-GO`, the table of checks, every finding
   with file and commit, and what the owner must do.

## If something is found in history

Report the commit and file, masked. Do not print the secret. Do not rewrite
history yourself. A leaked credential must be revoked by the owner whether or
not history is rewritten; say so.
