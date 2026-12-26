**Verdict: FAIL**

# Staff review 1: Where does state live?

Checked: the page, both SVGs (from source; not rendered, no renderer here), both
research notes, steps 17, 27 and 29. Ran the Python (Python 3.14: output as the
page describes) and the SQL (PostgreSQL 16 in a throwaway container: runs). The
traffic sum is correct.

## Errors

**E1. The "If that machine dies" table answers a restart, not a dead machine.**
The database row says "Committed writes survive a restart". A restart is not the
machine dying. Scenario: sessions (and everything else) are in one database on
the machine's own disk, with no replica. The machine or disk is lost. The reader
expected committed writes to survive; what is left is the last backup, and no one
can be served until it is restored. The shared-store row ("about a second") has
the same hidden assumption: the disk comes back. The sentence after the table
covers failover to a copy, not the case with no copy. This is one of the page's
three learning goals.

Smallest fix: one sentence under the table, for example "The last two rows assume
the machine comes back with its disk. If it does not, you have only what a
replica or a backup holds." Change the database cell to "Committed writes, if its
disk survives".

## Gaps

- **The stop-a-server test contradicts question 1.** "If a user loses anything
  except speed, the state is in the wrong place." Stop a WebSocket server and
  the user loses the connection and perhaps messages in flight, yet question 1
  says to keep it there. Narrow it: "apart from speed, and a connection that
  reconnects by itself".
- **"You encrypt it" then "use a signed cookie".** Question 3 admits data the
  user must not read if you encrypt it, then names only a signed cookie, which
  the page's own code shows is readable. The picture drops the encrypt branch.
  Fix: "use a signed cookie, encrypted if the user must not read it".
- **Framework defaults.** After the code: "Use your framework's version". Rails'
  default session store is an encrypted cookie (the Rails guide already in
  Sources), so a Rails reader following that sentence keeps the login on the
  client, against this page's rule. Say so in half a sentence.
- **Step 29 says "shared store" for sessions** ("Move those to a shared store,
  then scale out", table and picture). Here "shared store" means in-memory, and
  the advice is database first. A reader who just did step 29 sees a reversal.
  Add one line here: for step 29's purpose the database is a shared store too.
- **No cookie settings.** The reader is told to put a session ID in a cookie,
  with nothing on Secure, HttpOnly or SameSite. One sentence; the OWASP cheat
  sheet already listed covers them (its cookie sections are not in the parts
  recorded as read).
- **"Must not evict them" has a cost the page omits.** A full store that does not
  evict refuses writes, so new sign-ins fail. Say: its own store (not the cache),
  an expiry on every session, and watch memory. Expiry in the store is what
  Twelve-Factor suggests (in the research notes).
- **Redis default.** Under "Defaults that decide what you lose", the once-a-second
  append-only file is not the default; snapshots are. A reader may assume they
  lose a second when a default install can lose minutes. Say which is which (the
  Redis persistence page already listed).
- **When to move to the shared store is not decidable.** "A measured load" and
  "your database feels it" give no measure. Either say what to look at (session
  queries as a large share of the database's load) or say plainly that there is
  no threshold. The 20 kB sum does not help: the page's own table holds no 20 kB
  and writes at most once a minute.

## Notes

- The `UPDATE` relies on the comment "if found". Run unconditionally it revives
  an idle-expired session (I reproduced this). Repeating the two time conditions
  in its `WHERE` costs two lines and removes the trap.
- With Django's cached database engine, a bulk `DELETE` on the table (the page's
  "log out everywhere") leaves the cached copies alive. The "Going deeper"
  warning could name this case.
- Question 3 does not ask "can you afford to lose it?". A cart or draft in a
  cookie does not follow the user to another device and goes when cookies are
  cleared.
- Say the session ID hash must be a plain fast hash such as SHA-256; a salted
  password hash cannot be looked up by equality.
- Slack's channel servers are a loose fit for question 2: that memory is kept
  current, not "a little old".

## Consistency

Summary, short answer, rule, picture and self-check agree, apart from the
encrypt branch above. The alternatives are compared fairly except for the table
in E1.
