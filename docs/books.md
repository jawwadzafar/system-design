# The books

Decided by the owner on 2026-12-26. The site has three books.

| Book | For | State |
|---|---|---|
| 0, Start here | Someone who has built something, often with AI, and cannot explain it. Skippable | Part A written; the rest not to be written yet |
| 1, the path | Experienced engineers learning system design ([topic-map.md](topic-map.md)) | All 72 steps published; URLs do not change |
| 2, Hard problems | Named only | Later. Write nothing |

## Book 0 outline

The same outline, as data, is `content/books.json`; change both together.

| Part | Pages |
|---|---|
| A. One computer (written) | 1 What an app really is; 2 How your phone finds it; 3 How they talk: ask and reply; 4 What a server is; 5 Where data is saved; 6 Putting it live |
| B. People like it | 7 The database moves out; 8 Bigger machine or more machines; 9 Load balancer; 10 Why any machine must be able to serve you; 11 Database copies; 12 Cache; 13 Photos, videos and CDN |
| C. It gets big | 14 Queues; 15 Splitting the database; 16 Users on the other side of the world; 17 How you know it is broken |
| D. Is your app safe? | 18 Secret keys; 19 Who can see whose data; 20 Backups |
| E. Talk like an engineer | 21 Speed and uptime words; 22 Rough maths; 23 Interview: link shortener; 24 Interview: chat app |

**Parts B to E are closed.** The owner reads part A first and may change the
style. Do not research or write them until the owner says so. Opening a part
means setting its `open` to `true` in `content/books.json`; the content check
rejects pages in a closed part.

The rules for writing a Book 0 page are in
[writing-standard.md](writing-standard.md), "Book 0".

## Zero to Prod

The owner's other handbook (github.com/jawwadzafar/zero-to-prod) already
explains servers, addresses and ports, HTTP, databases and shipping, in more
depth and around a different project (a link shortener, with code to run).
Part A does not copy it: it is shorter, assumes no code, and walks through one
single-server setup, with a bakery's order app as the example. Its chapters are used as checked sources and listed at the bottom of
each page. Look there first when writing later parts.

## Choices made while building

- Page addresses are `/start/<slug>/`. Book 1 keeps the home page and its
  addresses; a chooser at the top of the home page leads to Book 0.
- The example app is a bakery's, so that "order" always means a cake.
- On 2026-12-27 the owner asked for Part A to be rewritten in the style of
  ByteByteGo's "Scale from zero to millions of users": topic and diagram first,
  real terms, numbered request flow, each page ending on the limit that leads
  to the next. The story style is gone. Old page addresses redirect.
