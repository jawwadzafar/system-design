---
title: "How do you add search?"
slug: add-search
type: decision
stage: strategies
learned:
  - "Say when the database's own search is enough, and what would make you add a search engine."
  - "Keep a search index in step with edits, deletes and permission changes."
  - "Plan a rebuild of the index while the old one keeps answering."
summary: "Start with your database's built-in search. Add a search engine only if ranking, load or a missing feature still falls short after cheaper fixes. Feed it from a log of changes, check permissions before showing results, and be able to rebuild it."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/add-search/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/add-search/comprehension-1.md
last_reviewed: 2026-12-26
---

# How do you add search?

## The short answer

**Start with the search built into your database.** It is one system, and its
index can change in the same transaction as your data.

Add a separate **search engine** only if, after cheaper fixes, your test
searches still come out in the wrong order, search load still slows other work,
or you still lack a feature you need.

The engine holds a copy. Feed it from an ordered log of changes, check
permissions before showing a result, and be able to rebuild it from the
database.

## Before you read

- [How databases work](../blocks/how-databases-work.md): an **index** finds
  rows without reading them all.
- [One action, two services](cross-service-transactions.md): an **outbox**
  saves a message with the change that caused it.

## In plain words

A customer of the parcel tracker types "delayed parcel" and expects the note
that says "Two parcels were delayed".

A query with `LIKE` looks for those exact characters and finds nothing. The
PostgreSQL manual lists what it lacks: it does not know that "parcels" is a
form of "parcel", it cannot rank results, and it has no index support for finding
words this way.

**Full-text search** fixes this. It first turns text into normalised words, so
that different forms match. Then it builds an **inverted index**: for each
word, a list of the places it occurs. A search reads the lists for its words
instead of reading every note.

![Three parcel notes become a list per word. The word delay points to notes 1 and 3, parcel to notes 1 and 2, depot to note 1. A search for delayed parcel reads two lists and finds note 1 in both.](../assets/add-search/inverted-index.svg)

*An inverted index, simplified. Our own drawing.*

A search engine is a separate server built around such indexes. Your database
stays the true record. The engine holds a copy made for searching, and some
program has to keep that copy up to date.

## When to choose what

### First: try the database

PostgreSQL has full-text search with an index type for it, called GIN. A
**trigger**, code the database runs on each write, keeps the searchable column
current. SQLite and MySQL have their own full-text indexes. For similar
spellings, PostgreSQL has an extension that compares runs of three characters.

```sql
ALTER TABLE note ADD search tsvector;

CREATE TRIGGER note_search
BEFORE INSERT OR UPDATE ON note
FOR EACH ROW EXECUTE FUNCTION
  tsvector_update_trigger(search,
    'pg_catalog.english', title, body);

CREATE INDEX CONCURRENTLY note_search_ix
  ON note USING gin (search);

SELECT id, title FROM note
WHERE tenant_id = 7
  AND search @@ plainto_tsquery(
    'english', 'delayed parcel')
ORDER BY ts_rank(search, plainto_tsquery(
    'english', 'delayed parcel')) DESC
LIMIT 20;
```

A `tsvector` is the list of normalised words for one row. The trigger fills it
on insert, and on an update that sets `title` or `body`. Backfill old rows in
batches:

```sql
UPDATE note SET title = title
WHERE id BETWEEN 1 AND 1000;
```

Move users to the new search only when no row has a null `search`. The
[schema changes](schema-changes.md) page explains batches and `CONCURRENTLY`.

The manual now calls this trigger method obsolete and prefers a **stored
generated column**, which the database computes and keeps itself. We show the
trigger because adding such a column rewrites an existing table.

Look at `tenant_id`. Who may see a row is an ordinary condition in the same
query, so an edit, a delete or a lost permission counts from the next search.
A rule for each user goes there too, as a join or an `EXISTS` test.

Stay here while your test searches, described next, come out well, the database
carries the search load beside its other work, and it has the features you
need. If users only look up a
parcel number or the start of a name, an ordinary index may serve. That is our
judgement.

### Know what its ranking does

**Ranking** decides which matches come first. PostgreSQL's built-in ranking
looks at each matching document, not at the whole collection. So it cannot
give a word extra weight for being rare across all your notes.

Before launch, write down 20 searches your users will make and the result each
should put first. Run them. Sort by your own columns too, such as date, where
that is what people want. To make a title match count for more than a body
match, you need **weights**: a mark on each word for the column it came from,
which ranking can score higher. The trigger above cannot set them: use your own
trigger function or a generated column.

### Then: add an engine for a measured gap

| Signal | Try first |
|---|---|
| Your test searches come out in the wrong order | Weights and sorting in the database |
| Search load slows other work | Check that searches use the index, then a [read replica](read-replicas.md) |
| You need a feature the database lacks, such as matching similar spellings | Check its extensions |

A replica answers from a copy that can lag, so the permission check above can
be briefly out of date there. Check access on the primary database if that
matters.

If a signal stays, add the engine. We found no row or traffic count at which a
database stops being enough.

### If you add one: how changes reach it

Give each row a version number, a new column such as `version`, and raise it on
every change. Save an outbox row in the same transaction as the change. A **relay** hands
each row to a [queue or log](../blocks/queues-and-logs.md). The **indexer**, a
program of yours, reads it and updates the engine.

The message can stay small: "note 81 changed, version 4". The indexer then
reads that row from the **primary database** and writes what it finds, with the
row's version. The write to the engine must refuse a version older than the one
it has, so check how your engine does that. A lagging replica could hand it old data, or no row at all, and
no later message would repair that. If the row is gone, it deletes the
document, using the version in the message. For a delete, the transaction that
removes the row puts the old version plus one in the outbox row. With that
check, a repeated message does no harm.

One change can touch many documents. If each note's document carries its
folder's name, renaming the folder means indexing every note in it. Raise the
version of every note whose document changes, including for a folder rename,
and add an outbox row for each. Copy into
the document only what you search, filter or sort by.

### The decision in one picture

![Three questions in order. Do your test searches rank well enough in the database? Does the database carry the search load? Does it have the features you need? Each is asked after cheaper fixes. If all are yes, keep search in the database. If any is no, add a search engine as a copy, fed from a log, with permissions checked and a way to rebuild.](../assets/add-search/which-search.svg)

*The decision in one picture. Our own drawing.*

## What it costs

A separate engine adds:

- **A second system** to size, watch, upgrade and secure.
- **A pipeline** that carries every change from the database to the index.
- **Lag.** A saved note is not searchable at once.
- **Rebuilds.** New ways of splitting text, new features and new versions can
  mean indexing everything again.

Do not let your application write to the database and then to the engine. That
**dual write** fails as [step 34](cross-service-transactions.md) showed: one
write lands without the other, or two arrive in different orders. Martin
Kleppmann, an author on data systems, argues for one ordered log of changes
that the index reads.

Search in the database is not free either. Every write does more work, and
searches share the machine with all your other queries. PostgreSQL notes that ranking
can be slow, because it reads the word list of every match.

## Rough numbers

**Freshness.** Elasticsearch, a widely used search engine, makes new writes
searchable at a **refresh**. By default this happens every second, for indexes
searched in the last 30 seconds (documentation read 2026). Time spent in your
pipeline comes on top. Discord, a chat company, wrote in 2017 that constant
refreshing cost too much, so it refreshed mostly only when a search needed
it, with an hourly fallback.

**A limit in the database.** PostgreSQL's word list for one document must be
under 1 MB. With the trigger above, an oversized document makes the save fail,
and a backfill batch with one such row fails whole. Our advice: limit how long
the text can be, and look for very long rows before a backfill.

**Rebuild time.** It is at least the number of documents divided by the rate
you can index them. Suppose 20 million notes at 2,000 a second:

20,000,000 ÷ 2,000 = 10,000 seconds, or about 2.8 hours.

Measure your own rate before you need it. SoundCloud
reported in 2019 that changes to Elasticsearch settings and bulk
loading cut a rebuild of over 720
million documents from about a week to about an hour, on version 5.6.

**Space.** A rebuild beside the live index needs room for both, so plan for
at least twice the index size.

## How it fails

### The copy drifts

Messages can arrive twice or late. This is why each row has a version number
and the index refuses anything older.

A delete needs care. We tried it with a database table standing in for the
index: once a document's row was removed, a late copy of it, read before the
delete, put it back.

*Defence:* log deletes like other changes, and have the index keep a marker
with the delete's version. Check how long your engine remembers it:
it must outlive the longest gap between reading a row and writing it to the
index, retries included. Now and then, compare IDs
and versions on both sides and repair the differences.

### Someone sees what they should not

A user loses access to a folder. If you show results from the engine's copy, it
keeps returning those notes, with their text, until the index catches up.

*Defence:*

1. **Filter in the engine.** Your server adds the values to each query: the
   tenant, the folders this user may see, and the IDs of notes shared with them
   directly. Each document carries its tenant and folder. See
   [one shared system](multi-tenancy.md).
2. **Let the database have the last word.** Before showing results, ask it which
   of those IDs the user may see now, and build previews from its rows.
3. **Refill the page.** If some results drop out, fetch further ones until the
   page is full or the engine has no more.

Do not filter by tenant alone. Someone who may see one small folder could get an
empty page although matching notes exist. Counts, suggestions and filter lists
from the engine can still reveal hidden matches, so do not show them raw.

### The pipeline stops or drops work

Searches succeed while results get older. Discord reported in 2025 that a
queue of messages waiting to be indexed dropped some when indexing backed up.
It moved to a durable queue. It also reported an index that
reached the roughly 2 billion document limit of the library underneath and
stopped accepting writes.

*Defence:* alert on the age of the oldest change not yet indexed, and on index
size against its limits.

### Search is down

GitHub reported that in April 2026 code search failed completely for about 2
hours 20 minutes, after an upgrade halted indexing and a later deployment
cleared routing state. It reset the index to an earlier point and re-indexed
from there. Its Git repositories were unaffected, and results were current
again only by 23:45 UTC that day. In another incident that month, heavy scraping overloaded the
system in front of search, and searches timed out or failed.

*Defence:* decide what each page shows without search. "Search is unavailable"
is better than an empty list that reads as "nothing found".

## Going deeper

### Rebuild while the old index serves

Have the application search through an **alias**, a name that points at one
index. Elasticsearch can move an alias from one index to another in a single
step. Our order of work:

```mermaid
flowchart TD
    A["Create new index"] --> B["Send new changes<br/>to both"]
    B --> C["Copy existing rows"]
    C --> D["Compare and test"]
    D --> E["Move the alias"]
```

Start sending changes before the copy, and copy from the primary, so the copy is
at least as new as the moment you started. Then nothing falls in between. The
version check stops an older copied row replacing a newer change. Deletes need
their own check: Notion, a software company, runs a separate check for blocks
deleted during catch-up.

Keep feeding the old index for a while, so you can move the alias back.

Rebuilding from the database loads the database, so limit the copy's speed.
SoundCloud described in 2019 keeping the latest version of every document in
a [log](../blocks/queues-and-logs.md), and building a new cluster by replaying
it. Some settings need a new index: Elasticsearch cannot change the number of
primary **shards**, an index's parts, in place.

### Freshness after your own edit

A user saves a note, searches and does not find it. Refreshing on every write
makes this rarer at a price. Our advice: after saving, show the saved item from
the database, and do not depend on search to prove it was saved.

### Permissions that change for many rows

Copying each user's access into every document makes filtering fast, but one
change to a group can mean reindexing thousands of documents, and access stays
old until that finishes. Copying only slow-changing fields, such as tenant and
folder, and checking the rest in the database changes less. A note that moves
folder must be indexed again. Which is right depends on how often access
changes.

## Check yourself

<details>
<summary>1. Where should search start, and what moves it out?</summary>

In the database. It moves only if, after cheaper fixes, test searches still
come out in the wrong order, search load still slows other work, or you still
lack a feature you need.

</details>

<details>
<summary>2. A team plans to save each document, then call the search engine from the same request. What do you change?</summary>

Save an outbox row in the same transaction. An indexer reads it and updates the
engine, refusing older versions. A crash between two direct writes would leave
them different.

</details>

<details>
<summary>3. After an index rebuild, some deleted notes appear in results. Why?</summary>

The copy read them before they were deleted, and wrote them after the delete
reached the new index, which kept no marker or had already forgotten it. Reconcile IDs with the database,
and keep delete markers with versions.

</details>

## Read or watch next

- **PostgreSQL manual, "Full Text Search: Introduction"** (about 10 minutes).
  What it adds over `LIKE`.
  [Read](https://www.postgresql.org/docs/current/textsearch-intro.html)
- **Martin Kleppmann, "Using logs to build a solid data infrastructure"**
  (about 30 minutes). Why the index should follow a log.
  [Read](https://www.confluent.io/blog/using-logs-to-build-a-solid-data-infrastructure-or-why-dual-writes-are-a-bad-idea/)
- **Discord, "How Discord Indexes Trillions of Messages"** (about 15 minutes).
  What broke at large size.
  [Read](https://discord.com/blog/how-discord-indexes-trillions-of-messages)
- **Notion, "Rebuilding Notion's lexical search reindexer"** (about 15
  minutes). A rebuild without stopping.
  [Read](https://www.notion.com/blog/rebuilding-notions-lexical-search-reindexer)

## Sources

What each source was used for, and how much of it we read. We watched no video.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL manual, [text search introduction](https://www.postgresql.org/docs/current/textsearch-intro.html) | partial read: definition, why LIKE falls short, preprocessing | What LIKE lacks; normalised words and an index |
| PostgreSQL manual, [text search index types](https://www.postgresql.org/docs/current/textsearch-indexes.html) | full text read | Inverted index; GIN |
| PostgreSQL manual, [controlling text search](https://www.postgresql.org/docs/current/textsearch-controls.html) and [features](https://www.postgresql.org/docs/current/textsearch-features.html) | partial read: ranking and triggers | Ranking uses no collection-wide information and can be slow; the trigger, that it cannot set weights, and that it is obsolete beside generated columns |
| PostgreSQL manual, [limitations](https://www.postgresql.org/docs/current/textsearch-limitations.html) | full text read | The 1 MB limit |
| PostgreSQL manual, [pg_trgm](https://www.postgresql.org/docs/current/pgtrgm.html) | partial read: concept and functions | Similar spellings |
| SQLite, [FTS5](https://www.sqlite.org/fts5.html) | partial read: external content tables and triggers | SQLite full-text index |
| MySQL 8.4 manual, [full-text search](https://dev.mysql.com/doc/refman/8.4/en/fulltext-search.html) | partial read: opening restrictions | MySQL full-text index |
| Elastic, [near real-time search](https://www.elastic.co/docs/manage-data/data-store/near-real-time-search) | full text read | Refresh and its default |
| Elastic, [aliases](https://www.elastic.co/docs/manage-data/data-store/aliases) | partial read: atomic swap | Moving an alias in one step |
| Elastic, [index basics](https://www.elastic.co/docs/manage-data/data-store/index-basics) | partial read | Primary shard count is fixed |
| Martin Kleppmann, [Using logs to build a solid data infrastructure](https://www.confluent.io/blog/using-logs-to-build-a-solid-data-infrastructure-or-why-dual-writes-are-a-bad-idea/), 2015, edited talk | partial read: dual-write and search passages | Dual writes; the database as record; one ordered log |
| Discord, [How Discord Indexes Billions of Messages](https://discord.com/blog/how-discord-indexes-billions-of-messages), 2017 | partial read: requirements, queue, refresh, scale | Refresh cost |
| Discord, [How Discord Indexes Trillions of Messages](https://discord.com/blog/how-discord-indexes-trillions-of-messages), 2025 | partial read: failures, fixes, results | Dropped queue work; the document limit |
| Notion, [Rebuilding Notion's lexical search reindexer](https://www.notion.com/blog/rebuilding-notions-lexical-search-reindexer) | partial read: reasons, pipeline, alias catch-up, results | Reasons to rebuild; versions; deletes reconciled separately |
| SoundCloud, [Reindex one billion documents](https://developers.soundcloud.com/blog/how-to-reindex-1-billion-documents-in-1-hour-at-soundcloud), 2019 | partial read: pipeline, settings, results | Rebuild by replaying a log; the rebuild times |
| GitHub, [availability report, April 2026](https://github.blog/news-insights/company-news/github-availability-report-april-2026/) | partial read: the two search incidents | The April incidents |

**Our own reasoning, not taken from a source:**

- The signals for adding an engine, what to try first, and the 20 test
  searches.
- The indexer design: an outbox and relay, re-reading the row from the primary,
  the delete's version, raising versions for a folder rename, and copying only
  what you search, filter or sort by.
- That built-in ranking cannot weight a rare word. It follows from the manual's
  statement that ranking uses no collection-wide information, and on a
  throwaway PostgreSQL 16 a rare and a common word, once each, scored the same.
- That permission conditions in the database take effect on the next search,
  and everything about permissions, in an engine or in the database.
- The delete marker and how long it must last, comparing IDs and versions, and the stand-in table test.
- The order of the rebuild steps, keeping the old index fed, and limiting the
  copy's speed.
- The advice to limit text length and look for long rows.
- The arithmetic, twice the space for a rebuild, the alerts, what to show when
  search is down, and showing a saved item from the database.

The SQL was run on a throwaway PostgreSQL 16, on a `note` table with `id`,
`tenant_id`, `title` and `body`. There we also saw the trigger leave old rows
empty until `title` or `body` was set, an oversized document fail to save, and
a stored generated column rewrite the table. The research notes for this page are kept in
the project repository.
