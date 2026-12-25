# Leak protection

The repository is public (since 2026-12-25) and every push to `main` deploys
the site. Everything committed is published the moment it is pushed, so it
must be safe to publish before it is committed. This page is
the rule book; [release-checklist.md](release-checklist.md) is the gate.

## What must never enter the repository

| Kind | Examples | Use instead |
|---|---|---|
| Credentials | API keys, tokens, passwords, private keys, connection strings with passwords, cookies | `$API_KEY`, `<token>` |
| Real network details | Real IP addresses, internal hostnames, personal domains | `203.0.113.10`, `192.0.2.1`, `example.com`, `db.example.internal` |
| Personal data | E-mail addresses, phone numbers, home paths with a user name, real names of private people | `user@example.com`, `/home/user` |
| Employer or private project material | Names, code, architecture, incidents, customers, internal tools of any employer or private project | Public, first-party published accounts only, linked |
| Tool attribution | Co-author lines, session links, "generated with" notes | Nothing. Commits are authored by the repo's git user |
| Copied material | Book text, figures, transcripts | Own words, with credit |

The only real incidents a page may describe are ones the organisation itself
published. Anything known from private experience stays out, however
instructive.

## Rules for agents

1. Never read credentials: no `.env` files, key stores, shell history, cloud
   configuration, or password managers, in this repository or elsewhere.
2. Never read private repositories or employer material to inform a page.
   The only sibling repository an agent may read is the public `zero-to-prod`.
3. Never copy a local path, hostname or user name into a file. Reports use
   paths relative to the repository root.
4. Work files (downloads, extracted text, renders) go in a temporary directory
   outside the repository, never in it.
5. If something private is found in the repository, stop, tell the owner, and
   do not print the value.
6. Do not weaken the scanner to make a commit pass. Fix the content. A
   deliberate exception needs the allow marker on that line and a reason in
   the commit message.

## The layers

| Layer | When | What runs | Catches |
|---|---|---|---|
| **Pre-commit hook** | Every commit, locally | `scripts/leak-scan.py --staged`, then `gitleaks git --staged` if installed | A leak before it enters history |
| **Commit-msg hook** | Every commit, locally | `scripts/leak-scan.py --message-file` | Attribution lines, session links and private details in the message |
| **CI check** | Every push and pull request | `leak-scan.py --history` and `--tree`, then gitleaks over the full history | Anything a local hook missed, or a clone without hooks |
| **Release check** | Before going public | The full checklist, including a full-history scan with the private-terms list, and a human read | What pattern matching cannot judge |

### Two scanners, because they catch different things

- **gitleaks** recognises a large catalogue of credential formats and
  high-entropy strings. Configuration: `.gitleaks.toml` (the default rules,
  nothing allowlisted).
- **`scripts/leak-scan.py`** catches what this project forbids that is not a
  credential: IP addresses outside the documentation ranges, e-mail addresses
  outside `example.com`, home-directory paths, internal hostnames, attribution
  lines, and any term in the private-terms list. It needs only Python 3.

### The private-terms list

`.leak-denylist` is a file in the repository root that is **ignored by git**.
It holds one private term per line: an employer's name, internal project and
product names, internal domains, a personal host name, a real surname that
should not appear. The scanner fails if any of them appears in the files, in
the history, or in a commit message.

The list itself is private, which is why it is not committed. The owner
creates it; an agent does not guess its contents. Until it exists the scanner
prints "no .leak-denylist present", and the release check refuses to pass.

## Setting up a clone

```bash
scripts/setup.sh
```

This sets `core.hooksPath` to `.githooks`. Then:

1. Install gitleaks (see its project page) so the pre-commit hook has full
   credential coverage. Without it the hook still runs `leak-scan.py` and says
   so.
2. Create `.leak-denylist` with your private terms.

## Running the scans by hand

```bash
python3 scripts/leak-scan.py --staged     # what is about to be committed
python3 scripts/leak-scan.py --tree       # every tracked file
python3 scripts/leak-scan.py --history    # every commit and message, all refs
gitleaks git . --config .gitleaks.toml --redact
```

## If a scan finds something

- **Not yet committed:** remove it and commit again.
- **Committed, not pushed:** amend or rebuild the commit so the value never
  reaches the remote.
- **Pushed:** tell the owner. A pushed credential is compromised and must be
  revoked, whatever is done to the history. Rewriting history is the owner's
  decision and action.
- **A false positive:** prefer rewording. If the text must stay, add
  `leak-scan: allow` on the line and explain why in the commit message.

## What was verified when this was set up (2026-12-24)

- The scanner's rules were tested against a set of positive and negative
  examples.
- The pre-commit hook blocked a real commit during setup (an IP-shaped string
  in a comment), which was then reworded.
- gitleaks 8.30.1 was downloaded to a temporary directory, its checksum
  verified, and run with this configuration: clean on the staged files and on
  the history, and it flagged a planted token in a separate scratch repository.
- The CI job "Leak scan" passed on the first push that included it.
- gitleaks is not installed on the development machine, so the local hook
  currently runs `leak-scan.py` only. See [owner-decisions.md](owner-decisions.md).

## Limits

Scanners match patterns. They do not know that a paragraph describes a private
system. That is why the agent rules above come first, and why the release
check includes a human read.

## Two scanner rules added in Phase 2

- **Package checksums.** The denylist rule skips lines of the form
  `"integrity": "sha512-…"` in a package lock file. A checksum is random
  letters, and a short private term matched inside two of them by chance.
  Every other rule still applies to those lines, and the denylist applies to
  every other line of the same file.
- **Private terms are never printed.** A denylist finding reports only the
  file, the line and the length of the term, because scanner output is copied
  into logs and review reports. No agent reads, quotes or copies
  `.leak-denylist`.
