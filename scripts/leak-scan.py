#!/usr/bin/env python3
"""Leak scanner for Loadbearing. No dependencies beyond Python 3 and git.

It complements gitleaks (which knows hundreds of credential formats) by also
catching what this project forbids and gitleaks ignores: real IP addresses,
personal e-mail addresses, home-directory paths, internal hostnames, AI
attribution, and any private term listed in the untracked file `.leak-denylist`.

Usage:
  scripts/leak-scan.py --staged     what is about to be committed (pre-commit)
  scripts/leak-scan.py --tree       every tracked file as it is now (default)
  scripts/leak-scan.py --history    every line ever added, in every commit and
                                    commit message, on every ref (before release)

Exit status 0 means nothing found, 1 means findings, 2 means the scan could not run.
Findings print the rule and location; values that look like credentials are masked.

To allow a deliberate example, put `leak-scan: allow` on the same line and say why
in the commit message. Rules live in docs/leak-protection.md.
"""
from __future__ import annotations

import argparse
import ipaddress
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(
    subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True
    ).stdout.strip()
)
ALLOW_MARK = "leak-scan: allow"
DENYLIST_FILE = ROOT / ".leak-denylist"

# Files whose content is not scanned line by line (binary or generated).
SKIP_SUFFIXES = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".woff", ".woff2", ".lock")

# --- credential shapes (gitleaks covers far more; these are the common ones) ---
SECRET_RULES = [
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("api-key-sk", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("url-with-password", re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s/:@]+:[^\s/@]{3,}@[^\s/]+")),
    (
        "assigned-secret",
        re.compile(
            r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret)\b"
            r"\s*[:=]\s*[\"']?([A-Za-z0-9+/_\-]{16,})[\"']?"
        ),
    ),
]

# --- project rules ---
IPV4 = re.compile(r"(?<![\d.])(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})(?![\d.])")
# Ranges that are safe to print: reserved for documentation, loopback, unspecified, broadcast.
SAFE_NETS = [
    ipaddress.ip_network(n)
    for n in ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "127.0.0.0/8", "0.0.0.0/32", "255.255.255.255/32")
]
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)\b")
SAFE_EMAIL_DOMAINS = ("example.com", "example.org", "example.net", "users.noreply.github.com")
HOME_PATH = re.compile(r"(?:/home/|/Users/|C:\\Users\\)(?!user\b|you\b|me\b|runner\b|<)[A-Za-z0-9._-]+")
INTERNAL_HOST = re.compile(r"\b[a-z0-9][a-z0-9-]*(?:\.[a-z0-9-]+)*\.(?:internal|corp|lan|intranet|local)\b(?!\.)")
SAFE_HOSTS = ("localhost.local", "example.internal", "example.local", "settings.local")
AI_ATTRIBUTION = re.compile(
    r"(?i)co-authored-by:|generated with \[?claude|claude\.ai/code/session|claude-session:"
)


def mask(value: str) -> str:
    return value if len(value) <= 8 else f"{value[:4]}…({len(value)} chars)"


def load_denylist() -> list[tuple[str, re.Pattern[str]]]:
    """One private term per line in .leak-denylist (untracked). `#` starts a comment."""
    terms = []
    if DENYLIST_FILE.exists():
        for raw in DENYLIST_FILE.read_text(encoding="utf-8").splitlines():
            term = raw.strip()
            if term and not term.startswith("#"):
                terms.append((term, re.compile(re.escape(term), re.IGNORECASE)))
    return terms


DENYLIST = load_denylist()
NPM_CHECKSUM = re.compile(r'^\s*"integrity": "sha(1|256|384|512)-[A-Za-z0-9+/=]+",?\s*$')


def check_line(line: str, *, message: bool = False) -> list[tuple[str, str]]:
    """Return (rule, shown value) for each finding in one line of text."""
    if ALLOW_MARK in line:
        return []
    found: list[tuple[str, str]] = []
    for name, rx in SECRET_RULES:
        for m in rx.finditer(line):
            value = m.group(1) if m.groups() else m.group(0)
            # Placeholders such as $API_KEY, <token>, xxxx or "changeme" are not secrets.
            if re.fullmatch(r"(?i)[x*.]+|changeme|placeholder|redacted|example[a-z0-9_-]*", value):
                continue
            found.append((name, mask(value)))
    for m in IPV4.finditer(line):
        try:
            ip = ipaddress.ip_address(m.group(0))
        except ValueError:
            continue
        if any(ip in net for net in SAFE_NETS):
            continue
        # A four-part version string after "v" or "version" is not an address.
        # A product version that appears as a path segment of a URL on the same line
        # (https://docs.example.com/product/<version>/page) is not an address either.
        if re.search(r"[^/\s]/" + re.escape(m.group(0)) + r"(?:/|\b)", line):
            continue
        before = line[max(0, m.start() - 12) : m.start()].lower()
        if before.endswith("v") or "version" in before or "chromium" in before:
            continue
        found.append(("ip-address", m.group(0)))
    for m in EMAIL.finditer(line):
        if not m.group(1).lower().endswith(SAFE_EMAIL_DOMAINS):
            found.append(("email-address", mask(m.group(0))))
    for m in HOME_PATH.finditer(line):
        found.append(("home-path", m.group(0)))
    for m in INTERNAL_HOST.finditer(line):
        host = m.group(0)
        # Names under an "example" label are placeholders, as example.com is.
        if host not in SAFE_HOSTS and ".example." not in f".{host}":
            found.append(("internal-hostname", m.group(0)))
    if message and AI_ATTRIBUTION.search(line):
        found.append(("ai-attribution", line.strip()[:40]))
    # A package checksum is random letters, so a short private term can occur
    # in one by chance. Only the denylist rule is skipped, only on such lines.
    if not NPM_CHECKSUM.match(line):
        for term, rx in DENYLIST:
            if rx.search(line):
                # Never print the term: scanner output ends up in logs.
                found.append(("denylist-term", f"a private term, {len(term)} chars"))
    return found


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, errors="replace", check=True, cwd=ROOT).stdout


def skip(path: str) -> bool:
    return path.lower().endswith(SKIP_SUFFIXES)


def scan_tree() -> list[str]:
    out = []
    for path in git("ls-files").splitlines():
        if skip(path):
            continue
        try:
            text = (ROOT / path).read_text(encoding="utf-8", errors="replace")
        except (FileNotFoundError, IsADirectoryError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for rule, shown in check_line(line):
                out.append(f"{path}:{n}: {rule}: {shown}")
    return out


def scan_diff(diff: str, label: str) -> list[str]:
    """Scan added lines of a unified diff."""
    out, path, lineno = [], "?", 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else line[4:]
        elif line.startswith("@@"):
            m = re.search(r"\+(\d+)", line)
            lineno = int(m.group(1)) - 1 if m else 0
        elif line.startswith("+"):
            lineno += 1
            if not skip(path):
                for rule, shown in check_line(line[1:]):
                    out.append(f"{label}{path}:{lineno}: {rule}: {shown}")
        elif not line.startswith("-"):
            lineno += 1
    return out


def scan_staged() -> list[str]:
    return scan_diff(git("diff", "--cached", "--unified=0", "--no-color", "--diff-filter=ACMR"), "")


def scan_history() -> list[str]:
    out = []
    for commit in git("rev-list", "--all").split():
        short = commit[:9]
        for line in git("show", "-s", "--format=%an <%ae>%n%cn <%ce>%n%B", commit).splitlines()[2:]:
            for rule, shown in check_line(line, message=True):
                out.append(f"{short} (message): {rule}: {shown}")
        out += scan_diff(git("show", "--format=", "--unified=0", "--no-color", "-m", "--first-parent", commit), f"{short} ")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--staged", action="store_true")
    mode.add_argument("--tree", action="store_true")
    mode.add_argument("--history", action="store_true")
    mode.add_argument("--message-file", help="check a commit message file (commit-msg hook)")
    args = ap.parse_args()

    if args.message_file:
        findings = []
        for n, line in enumerate(Path(args.message_file).read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            if not line.startswith("#"):
                findings += [f"commit message:{n}: {r}: {s}" for r, s in check_line(line, message=True)]
        what = "commit message"
    elif args.staged:
        findings, what = scan_staged(), "staged changes"
    elif args.history:
        findings, what = scan_history(), "full history (all refs)"
    else:
        findings, what = scan_tree(), "tracked files"

    if findings:
        print(f"leak-scan: {len(findings)} finding(s) in {what}:", file=sys.stderr)
        for f in sorted(set(findings)):
            print(f"  {f}", file=sys.stderr)
        print("See docs/leak-protection.md. Fix the content; do not silence the scanner.", file=sys.stderr)
        return 1
    note = "" if DENYLIST else " (no .leak-denylist present)"
    print(f"leak-scan: clean: {what}{note}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as e:
        print(f"leak-scan: could not run: {e}", file=sys.stderr)
        sys.exit(2)
