# Add search (step 63): written sources

Question: how do you add search? In scope: database built-in search against a
separate search engine; keeping the index in step; freshness; rebuilding the
index. Out of scope: ranking models, vector search, which database
(which-database), analytics stores (analytics), event design (event-driven).

Researched 2026-12-26. Robots files checked by script; pages fetched with curl
(default client name). "Partial" rows were read by search and nearby passages.
Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| S1 | PostgreSQL docs, text search introduction, https://www.postgresql.org/docs/current/textsearch-intro.html | partial read | Definition, why LIKE falls short, preprocessing |
| S2 | PostgreSQL docs, index types, https://www.postgresql.org/docs/current/textsearch-indexes.html | full text read | Whole page |
| S3 | PostgreSQL docs, limitations, https://www.postgresql.org/docs/current/textsearch-limitations.html | full text read | Whole page |
| S4 | PostgreSQL docs, controlling and extra features, https://www.postgresql.org/docs/current/textsearch-controls.html and textsearch-features.html | partial read | Ranking; triggers |
| S5 | PostgreSQL docs, pg_trgm, https://www.postgresql.org/docs/current/pgtrgm.html | partial read | Trigram concept and functions |
| S6 | SQLite, FTS5, https://www.sqlite.org/fts5.html | partial read | External content tables and triggers |
| S7 | Elastic docs, near real-time search, https://www.elastic.co/docs/manage-data/data-store/near-real-time-search | full text read | Whole page |
| S8 | Elastic docs, aliases and size shards, https://www.elastic.co/docs/manage-data/data-store/aliases and https://www.elastic.co/docs/deploy-manage/production-guidance/optimize-performance/size-shards | partial read | Atomic swap; shard trade-offs |
| S9 | Heinz, *How Discord Indexes Billions of Messages*, 2017, https://discord.com/blog/how-discord-indexes-billions-of-messages | partial read | Requirements, queue, refresh, scale |
| S10 | Niu, *How Discord Indexes Trillions of Messages*, 2025, https://discord.com/blog/how-discord-indexes-trillions-of-messages | partial read | Failures, fixes, results |
| S11 | Selvan, Lund, Sadekar, *Rebuilding Notion's lexical search reindexer*, https://www.notion.com/blog/rebuilding-notions-lexical-search-reindexer | partial read | Reasons to rebuild, pipeline, alias catch-up, results |
| S12 | Abbasi, *Reindex One Billion Documents in One Hour at SoundCloud*, 2019, https://developers.soundcloud.com/blog/how-to-reindex-1-billion-documents-in-1-hour-at-soundcloud | partial read | Pipeline, settings, results |
| S13 | Kleppmann, *Using logs to build a solid data infrastructure*, 2015, https://www.confluent.io/blog/using-logs-to-build-a-solid-data-infrastructure-or-why-dual-writes-are-a-bad-idea/ (edited talk) | partial read | Search index and dual-write passages |
| S14 | Slack Engineering, search ranking post, https://slack.engineering/search-at-slack/ | partial read | Relevance against recency |
| S15 | MySQL 8.4 manual, full-text search, https://dev.mysql.com/doc/refman/8.4/en/fulltext-search.html | partial read | Opening restrictions |
| X1 | Manning, Raghavan, Schutze, *Introduction to Information Retrieval* | could not access | No connection to nlp.stanford.edu |
| X2 | Debezium outbox documentation | could not access | Robots file refuses AI clients |
| X3 | Figma and Instacart search posts | could not access | Robots files refuse AI clients |


## Findings

### What it is
- Text search finds documents matching a query and can rank them. LIKE and
  regular expressions lack word forms, ranking and, for this use, index support.
  Search preprocesses text into normalised words and stores an index (S1).
  [verified: read in source]
- An inverted index lists, per word, where it occurs (S2). [verified: read in source]

### Options
- **In the database.** PostgreSQL has a GIN index, preferred for text search,
  and triggers that keep the search column current in the same write (S2, S4).
  SQLite FTS5 can index another table and be kept in step by triggers; MySQL has
  FULLTEXT indexes (S6, S15). Trigram matching helps with similar spellings
  (S5). [verified: read in source]
- **Limits of that.** PostgreSQL ranking uses no corpus-wide information and can
  be slow because each match's vector must be read (S4); there are hard size
  limits, for example under 1 MB per document vector (S3).
  [verified: read in source]
- **A separate engine** holds a copy: the database stays the record and the
  index is not meant to be (S13). [verified: read in source]

### Keeping the copy in step
- Writing to database and index from application code (dual writes) goes wrong
  through races and partial failure, often silently. One ordered log that the
  index consumes avoids this (S13). [verified: read in source]
- SoundCloud keeps documents in a compacted Kafka topic and rebuilds a cluster
  by replaying it (S12). [verified: read in source]
- Discord queues messages and indexes them in bulk, accepting a delay (S9).
  [verified: read in source]

### Freshness
- Elasticsearch makes writes searchable at refresh, by default every second for
  indices searched in the last 30 seconds (S7). [verified: read in source]
- Discord turned refresh far down and refreshed only when a search needed it,
  because continuous refreshing cost too much (S9). [verified: read in source]

### Rebuilding
- Rebuilds are needed for new features, changed text analysis and new versions
  (S11). The primary shard count cannot be changed in place (Elastic index
  docs, partial read, https://www.elastic.co/docs/manage-data/data-store/index-basics).
  [verified: read in source]
- Pattern: build a new index beside the old, send live writes to both sides of
  the gap, move an alias atomically, then copy what was missed using document
  versions so older data cannot overwrite newer (S8, S11). Deletions need their
  own reconciliation (S11). [verified: read in source]

### Failure modes
- A Redis queue dropped messages when indexing backed up; bulk batches spanning
  many nodes let one dead node fail about 40% of batches; an index hit Lucene's
  limit of about 2 billion documents and stopped accepting writes (S10).
  [verified: read in source]
- Very large clusters had master nodes running out of memory; the fix was many
  smaller clusters and a durable queue (S10). [verified: read in source]

## Numbers

| Number | Conditions | Source |
|---|---|---|
| Searchable within about 1 s | Elasticsearch defaults | S7 |
| Almost 26 billion documents, 14 nodes, peak about 30,000 messages/s indexed | Discord, 2017 | S9 |
| Median query 500 ms to under 100 ms, p99 1 s to under 500 ms | Discord after redesign, 2025 | S10 |
| Full reindex 2+ weeks to under 2 days; catch-up 2 days to under 1 hour | Notion | S11 |
| Reindex of over 720 million documents from about a week to about 1 hour | SoundCloud, Elasticsearch 5.6, 2019 | S12 |

Derived: a rebuild takes at least documents divided by indexing rate; measure
that before it is needed. [derived]

## Disagreements and open questions
- None of the sources gives a size at which a database stops being enough. The
  page must give signals (ranking quality, load on the main database, features),
  not a number. [derived]
- S11 builds snapshots offline; most teams will not need that.

## Further reading picks
- S1, short: what search adds over LIKE.
- S13, long: why the copy should follow a log.
- S10, medium: what goes wrong at scale.
- S11, medium: rebuilding without stopping.
