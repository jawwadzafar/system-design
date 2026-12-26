---
title: "Where does state live?"
slug: where-state-lives
type: decision
stage: decisions
learned:
  - "Place any piece of between-request data by asking four questions about it."
  - "Say what a user loses when a machine dies, for each place state can live."
  - "Choose between a signed cookie and a server-side session by what you must be able to take back."
summary: "Keep nothing in a server process that you cannot lose. Put sessions in the database until their traffic is a measured load, and keep on the client only what you never need to take back."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/where-state-lives/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/where-state-lives/comprehension-1.md
last_reviewed: 2026-12-26
---

# Where does state live?

## The short answer

**Not only in the server process.** Keep nothing there that you cannot lose.

Keep the login as a **session**, a record on the server found by an ID in a
cookie. Put it in the database you already run. Move it to a shared in-memory
store when session traffic is a measured load and losing sessions is
acceptable.

Let the client hold only what may safely come back old, such as a language
choice.

Tie a user to one server only for speed, or for an open connection.

## Before you read

- [How is traffic spread across machines?](../blocks/load-balancing.md) Step
  17. Sticky choice, health check, draining.
- [Bigger machine or more machines?](scale-up-or-out.md) Step 29. A stateless server.
- [Should you add a cache?](add-a-cache.md) Step 27. A copy with an expiry.

## In plain words

A customer signs in to the parcel tracker. On the next click the server has
to know who they are. Each request arrives on its own, so something must
remember. What it remembers is **state**: data a later request needs.

The quickest answer is a variable in the server's memory.
With one server that works until it restarts. With two, the load balancer
may send the next request to the other one, which has never heard of this
customer.

![A customer signs in through a load balancer. Server A stores the session in its own memory. The next request goes to server B, which has no such session, so the customer is asked to sign in again. If A restarts, the session is gone altogether.](../assets/where-state-lives/the-other-server.svg)

*A session held in one server's memory. Our own drawing.*

There are four places to put state:

- **The server process's memory.**
- **The client**, usually in a **cookie**: a small value the server gives the
  browser, which sends it back with later requests.
- **A shared in-memory store**, such as Redis, that all servers reach.
- **The database.**

Moving state out of the process does not remove it. It moves to something
that now has to stay up and carry the load.

## When to choose what

### Four questions, for each piece of data

Ask them in order and stop at the first that answers. Ask about each piece of
data, not about the application.

**1. Is it an open connection?** A WebSocket or a stream belongs to the
process holding it. Keep it there. Whatever is needed to carry on after a
reconnect goes elsewhere, by the questions below.

**2. Is it only a copy that can be fetched again, and may it be a little
old?** Then process memory is fine, with an expiry. This is a cache. A
permission that must change at once fails this question.

**3. May the client hold it?** All of these must be true:

- it is small: cookies have a practical limit of about 4 kB;
- the user may read it, or you encrypt the cookie;
- it does no harm if they send back an old copy before it expires.

Then use a signed cookie, encrypted if the user must not read it. A language
choice passes. A balance or a role does not. A cookie also stays in that one
browser and goes when cookies are cleared.

**4. Everything else stays on the server.** Use a shared in-memory store only
if both are true: you can afford to lose it, and it is used so often that
your database feels it. We know of no threshold: look at how much of the
database's load is session queries. Otherwise use the database, which also
counts as step 29's "shared store". Large files go to
[object storage](blob-storage.md), and work waiting to be done to
[a jobs table or queue](queue-or-log.md).

![Four questions in order. Is it an open connection: it stays in the process that holds it. Is it a copy that can be fetched again and may be a little old: process memory, with an expiry. Is it small and harmless if sent back old: a signed cookie, encrypted if the user must not read it. Otherwise, can you lose it and does its traffic load the database: a shared in-memory store. If not: the database.](../assets/where-state-lives/four-questions.svg)

*Our rule. No source states it.*

### Why a login usually stays on the server

A signed cookie carries the data and a **signature**, a code made with a
secret key that changes if the data is altered. No lookup is needed. Run
this to see what that does and does not give you:

```python
import base64, hashlib, hmac, json, time

KEY = b"suppose-a-long-random-secret"

def mac(body):
    h = hmac.new(KEY, body, hashlib.sha256)
    return h.hexdigest().encode()

def sign(data):
    text = json.dumps(data).encode()
    body = base64.urlsafe_b64encode(text)
    return body + b"." + mac(body)

def verify(cookie):
    body, tag = cookie.split(b".")
    good = mac(body)
    if not hmac.compare_digest(tag, good):
        raise ValueError("altered")
    raw = base64.urlsafe_b64decode(body)
    data = json.loads(raw)
    if data["exp"] < time.time():
        raise ValueError("expired")
    return data

cookie = sign({"user": 7,
    "exp": time.time() + 900})
stolen = cookie
# anyone can read it
print(base64.urlsafe_b64decode(
    cookie.split(b".")[0]))
cookie = None          # "log out"
print(verify(stolen))  # still accepted
```

Anyone holding it can read it. Logging out removed one copy, and the other
still works until it expires. Use your framework's version in real code, and
check where it keeps sessions: Rails by default puts them in an encrypted
cookie.

A signed cookie is one kind of **token**, a value that carries its own proof.
To take a token back at once, the server has to keep and check something,
which is state again. The standard for revoking access tokens says immediate
revocation may need extra communication inside the service, and offers short
lifetimes, renewed often, as another design.

So with a **server-side session** the cookie holds only a random ID, with at
least 128 bits of randomness. It ends after idle time (`seen_at`, 30 minutes
here) or at a fixed maximum (`ends_at`):

```sql
CREATE TABLE sessions (
  id_hash   text PRIMARY KEY,
  user_id   bigint NOT NULL,
  seen_at   timestamptz NOT NULL,
  ends_at   timestamptz NOT NULL
);
CREATE INDEX ON sessions (user_id);

-- every request; $1 is the ID's hash
SELECT user_id FROM sessions
WHERE id_hash = $1
  AND ends_at > now()
  AND seen_at
      > now() - interval '30 minutes';

-- at most once a minute
UPDATE sessions SET seen_at = now()
WHERE id_hash = $1
  AND ends_at > now()
  AND seen_at
      > now() - interval '30 minutes'
  AND seen_at
      < now() - interval '1 minute';

-- log out everywhere
DELETE FROM sessions WHERE user_id = 7;
```

We store a hash of the ID, so that someone who reads the table cannot use
what they find. Use a plain hash such as SHA-256, since a salted password
hash cannot be looked up. Issue a new ID at sign-in. Cookie security settings
are outside this page: read the OWASP cheat sheet below before you set one.

### When tying a user to a server is acceptable

A balancer can send a user back to the same server each time: **sticky
routing**, or pinning. Accept it when the server holds only a copy, so that losing it
costs time and nothing else. An open connection is stuck to its server
anyway.

The test: stop that server. If a user loses anything except speed, or a
connection that reconnects by itself, the state is in the wrong place. The Twelve-Factor App, a set of rules for web
applications, rejects sticky sessions outright. We allow them for speed.

## What it costs

- **A lookup on each request.** A server-side session is read every time,
  and written now and then to track idle time.
- **Clean-up work.** Expired rows stay in the table until you delete them, so
  run a regular delete and watch that it keeps up.
- **A thing that must stay up.** If whatever holds the sessions is
  unreachable, no signed-in request can be served.
- **A second system,** if you add the shared store, with its own failures.
- **Uneven load,** if you pin users. The balancer then spreads users, not
  requests, and one heavy user stays on one server.
- **Weaker control,** if the client holds state. You cannot edit or withdraw
  what it holds before it expires without keeping state on the server.
  Changing the signing key can end every session at once.
- **Bytes on the wire.** A cookie travels with each request the browser sends
  to your site, so a large one is paid for every time.

## Rough numbers

**Size.** A browser should accept cookies of at least 4,096 bytes, by the
2011 cookie standard. Two common web frameworks, Rails and Django, treat
about 4 kB as the limit.

**Traffic.** Suppose 1,000 requests a second, each reading and writing a
20 kB session. That is 1,000 × 20 kB = 20,000 kB, or 20 MB, a second in each
direction. At 1 kB a session it is 1 MB.

**One measurement, old.** A 2004 research paper on session storage ran an
email-by-telephone application on one application server with two 700 MHz
processors. The third row added three machines for the memory store.

| Sessions kept | Users served | Response |
|---|---|---|
| In the server's memory | 160 | 0.79 s |
| On its disk | 120 | 1.72 s |
| In a replicated memory store | 120 | 0.86 s |

Moving sessions out cost capacity. The hardware is far too old for the values
to mean anything now; the direction is the lesson.

**Settings that decide what you lose.** An AWS Application Load Balancer by default waits
up to 300 seconds when you remove a server. That gives requests in flight time
to finish; it does not move memory. Redis with its append-only file (a log of writes
on disk), synced once a second, can lose about a second of writes. With only periodic snapshots (copies of
the data, taken now and then) it
can lose minutes. Check which yours uses.

We have no trustworthy figure for how long a session lookup takes.

## How it fails

### A machine dies

| State kept in | If that machine dies |
|---|---|
| A server's process | All of it. The balancer reroutes; the memory is gone |
| The client | Nothing: any server can read it |
| A shared in-memory store | Depends on its persistence: all, minutes, or about a second or less |
| The database | No committed writes, if its disk survives |

The last two rows assume the machine comes back with its disk. If it does
not, you have only what a replica or a backup holds. Failing over to a copy of a database or store can still
[lose recent writes](../blocks/replication.md). Requests that were in flight
get no reply, so make retries [safe](idempotency.md).

*Defence:* decide the answer before it happens. If "everyone signs in again"
is not acceptable, sessions belong in the database.

### A release signs everyone out

Releasing new code restarts processes, so sessions in memory go each time.
Sticky routing does not help. It also resists rebalancing: Asana, a work
management company, wrote in 2025 that adding machines did not move its
connected users, and that moving them all at once caused a rush of
reconnections.

*Defence:* sessions outside the process; move connections a few at a time.

### The session store is emptied or overloaded

Mezmo, a log management company, reported that in June 2023 its users were
signed out within a minute or two of signing in, for about two hours, while
the cache holding sessions kept being cleared. Django's documentation warns that
sessions kept only in a cache are lost on eviction (removal to free memory), or on restart unless the
cache persists them.

Square, a payments company, reported in 2017 that software retrying up to
500 times with no pause overloaded the Redis behind its authentication
service, and merchants lost most services for nearly two hours. The report does
not say that Redis held sessions; it shows a shared store failing under
load.

*Defence:* give sessions their own store, not the cache, with an expiry on
each, and do not let it evict them. Watch its memory, since a full store that
cannot evict may refuse new sign-ins. Limit retries.

### One user's state reaches another

GitHub wrote in 2021 that its server program reused one object between
requests, a background thread kept a hold on it, and in a rare case a user
was given another user's session cookie. It removed the thread, stopped the
reuse, and ended every session created before a cut-off time.

*Defence:* share nothing between requests inside a process unless you mean
to. Be able to end sessions in bulk.

### A copied session keeps working

*Defence:* expire sessions on the server after idle time and after a fixed
maximum, and delete them at sign-out. Deleting the cookie does not kill a
copied ID.

## Going deeper

**Stateful servers on purpose.** Some services keep data in memory and route
each request to it. Slack, the messaging company, wrote in 2023 that the
servers holding its channels do so, find the right one by hashing the channel,
and replace one in under 20 seconds, with slower delivery meanwhile. A 2015
talk by the engineer Caitie McCaffrey, as summarised by the news site InfoQ,
names lower latency among the reasons, and among the costs unbounded memory and
reloading after a crash or release. Where such memory is only a copy, our rule
treats it as question 2, pinned for speed. It takes work: a planned way to
rebuild, and a slow rollover.

**State that is only in memory and must not be lost** falls outside the four
questions. The 2004 paper's store wrote each session to three machines and
waited for two, so one could die. That is building a database of a kind.

**Database or store for sessions?** The same paper argues that sessions need
less than a database offers: one user at a time, found by one key. Two
browser tabs break "one at a time", so think before you overwrite a whole
session. Django also offers a middle way: write to the database and a cache,
read from the cache first. With a cache that all servers share, Django's
sign-out removes both copies. With its default, a cache in each process, the
others keep theirs. Rows deleted another way, such as the `DELETE` above, can
stay live in the cache.

**Client storage beyond cookies.** A browser's local storage stays after the
browser closes and need not be encrypted on disk. OWASP says never to put
session IDs or tokens there.

**Which service owns a piece of state** matters once there are several. That
is step 45's subject, where to draw the lines between services.

## Check yourself

<details>
<summary>1. Where does a login go, and why?</summary>

On the server, in the database, with a random ID in a cookie. You must be
able to end it at once.

</details>

<details>
<summary>2. A shop keeps the cart, with prices, in a signed cookie. What goes wrong?</summary>

The signature stops edits, not replay: a customer can send an old cart with
old prices. Keep item IDs on the client if you like, and price them on the
server.

</details>

<details>
<summary>3. After every release, support hears "I was signed out". The balancer uses sticky sessions. Why?</summary>

Sessions live in process memory. Stickiness routes a user back to a process,
which the release replaced. Move sessions to the database.

</details>

## Read or watch next

- **The Twelve-Factor App, "Processes"** (about 2 minutes). The strict
  position. Read in full. [Read](https://12factor.net/processes)
- **Django, "How to use sessions"** (about 15 minutes). The places to keep a
  session, with warnings. Read in part.
  [Read](https://docs.djangoproject.com/en/6.1/topics/http/sessions/)
- **GitHub, "How we found and fixed a rare race condition in our session
  handling"** (about 11 minutes). Read in full.
  [Read](https://blog.github.com/security/vulnerability-research/how-we-found-and-fixed-a-rare-race-condition-in-our-session-handling/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video. Figures and pictures in the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Ling, Kiciman and Fox, [Session State: Beyond Soft State](https://www.usenix.org/legacy/publications/library/proceedings/nsdi04/tech/full_papers/ling/ling.pdf), NSDI 2004 | partial read: the abstract, sections 1 to 3.2, parts of 3.5, section 6, start of 7 | State moved, not removed; what session state needs; pinning users; the measurement; three writes, two awaited |
| Adam Wiggins, The Twelve-Factor App, [Processes](https://12factor.net/processes), updated 2017 | full text read | Keeping nothing in the process; rejecting sticky sessions |
| AWS, [Target group attributes](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html), undated | partial read: sticky sessions, deregistration delay | Sticky routing; connections; 300 seconds |
| Microsoft, [Design to scale out](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out), updated 2024 | full text read | Heavy users not spread |
| Django, [How to use sessions](https://docs.djangoproject.com/en/6.1/topics/http/sessions/), version 6.1 | partial read: the session engines | Database, cache, both and cookie storage; signed is readable; replay; loss from a cache; about 4 kB |
| Django, [`cached_db.py`](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sessions/backends/cached_db.py), branch 6.1.x | full text read | What sign-out removes; reading the cache first |
| Ruby on Rails, [Securing Rails Applications](https://guides.rubyonrails.org/security.html), undated | partial read: sections 3.3 to 3.7 | Cookie storage; about 4 kB; no balances in it; replay; key change; a new ID at sign-in |
| OWASP, [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), undated | partial read: ID length, client storage, expiry, server-side token storage | 128 bits; idle and fixed expiry; ending a session on the server; local storage; hashing the stored ID |
| IETF, [RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html), 2011 | partial read: section 6.1 | 4,096 bytes |
| IETF, [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html), 2013 | partial read: the implementation note | Revoking self-contained tokens; short lifetimes |
| Redis, [Persistence](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/), current | partial read: loss windows | About a second; minutes |
| Microsoft, [Caching guidance](https://learn.microsoft.com/en-us/azure/architecture/best-practices/caching), updated 2026 | partial read: shared caching, session state | Any server can read a shared store |
| InfoQ, [Scaling stateful services](https://www.infoq.com/news/2015/11/scaling-stateful-services/), 2015 | secondary summary | McCaffrey's case and its costs |
| Asana, [Sync server process warming](https://asana.com/inside-asana/scaling-stateful-backend-processes-asana), 2025 | partial read: background, constraint, start of the solution | Rebalancing and reconnections |
| Slack, [Real-time Messaging](https://slack.engineering/real-time-messaging/), 2023 | partial read: server roles, client setup, message flow | Channel servers |
| GitHub, [the race condition](https://blog.github.com/security/vulnerability-research/how-we-found-and-fixed-a-rare-race-condition-in-our-session-handling/) and [the security update](https://blog.github.com/news-insights/company-news/github-security-update-a-bug-related-to-handling-of-authenticated-sessions/), 2021 | full text read | The incident |
| Square, [Incident Summary](https://developer.squareup.com/blog/incident-summary-2017-03-16/), 2017 | partial read: summary, timeline, start of actions | The incident |
| Mezmo, [user sessions timing out](https://status.mezmo.com/incidents/qhrtfbpx0w46), 2023 | full text read | The incident |

**Our own reasoning, not taken from a source:**

- The four questions, their order, and both pictures. Sticky routing as
  acceptable only for copies and connections, and the test of stopping a
  server. Applying question 2 to the Slack and McCaffrey cases.
- State only in memory that must not be lost, "a database of a kind", and the
  two-tabs caveat.
- The failure defences, and the note under "A machine dies".
- The database as the first place for sessions, and when to move.
- The Python and SQL. We ran the Python on Python 3.14 and the SQL on
  PostgreSQL 16. We reproduced on Django 6.1.4 that with a cache in each
  process, another process keeps serving a signed-out session.
- The traffic sum, the parcel tracker and the self-check cases.
- The advice on a separate session store and on rows deleted from under a
  cache.

**Left out because we could not verify it:** how long a session lookup takes
in any store; a full transcript of any talk on stateful services. Square's
post does not say session tokens were in the Redis that failed. The research
notes for this page are kept in the project repository.
