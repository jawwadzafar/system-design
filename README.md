<img src="brand/logo-mark.svg" width="56" alt="Loadbearing mark">

# Loadbearing

**The decisions that hold a system up.**

System design judgment for engineers short on time. One decision per page,
about ten minutes each, written to be read on a phone: the answer first, then
when it changes, what it costs, the numbers, how it fails, and the one or two
sources worth your own evening.

Status: private and in design. One exemplar page exists:
[Should you add a cache?](content/decisions/add-a-cache.md)

- How the project is run: [docs/](docs/README.md)
- Where things stand: [docs/status.md](docs/status.md)
- What is planned: [docs/topic-map.md](docs/topic-map.md)

For the basics, see the sibling handbook
[Zero to Prod](https://jawwadzafar.github.io/zero-to-prod/).

## Working in this repository

```bash
scripts/setup.sh    # once per clone: turns on the leak-scanning git hooks
```

Read [docs/brief.md](docs/brief.md) and
[docs/leak-protection.md](docs/leak-protection.md) before committing anything.
