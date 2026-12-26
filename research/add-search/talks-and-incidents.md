# Add search (step 63): talks and incidents

Researched 2026-12-26. No video was watched or heard. Robots files checked by
script; pages fetched with curl (default client name).

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | Kleppmann, *Using logs to build a solid data infrastructure*, 2015, Confluent's edited version of the talk, https://www.confluent.io/blog/using-logs-to-build-a-solid-data-infrastructure-or-why-dual-writes-are-a-bad-idea/ | partial read | Written version, dual-write and search passages |
| I1 | GitHub availability report, April 2026, https://github.blog/news-insights/company-news/github-availability-report-april-2026/ | partial read | April 1 code search and April 27 search incidents |
| I2 | GitHub, *An update on GitHub availability*, 2026, https://github.blog/?p=95627 | partial read | April 27 passage |
| I3 | GitHub, *Recent Code Search Outages*, 2013, https://github.blog/news-insights/the-library/recent-code-search-outages/ | partial read | Background, upgrade, shard loss, fixes |
| I4 | GitHub status page incident, https://www.githubstatus.com/incidents/x69zbgdyfzg0 | partial read | Fetched; not used for any claim |
| V1 | Shopify search talk listed at av.tib.eu | could not access | Seen only as a search result; not opened, not recommended |

## What it teaches
- T1: keep the database as the record, feed the index from an ordered log of
  changes, and rebuild by replaying. [verified: read in source]

## Real incidents
- I1, April 1, 2026: an infrastructure upgrade broke coordination and halted
  indexing, so results went stale; a later deployment cleared routing state and
  code search failed completely for about 2 h 20 min. The index was reset to a
  point before the disruption and rebuilt from Git, which was unaffected.
  Current data by 23:45 UTC. Lesson: a search index is derived data and can be
  rebuilt, but the rebuild takes hours. [verified]
- I1 and I2, April 27, 2026: scraping traffic saturated the load balancers in
  front of search; I2 says parts of the interface that depended on search showed
  no results while Git and APIs worked. Lesson: decide what a page does when
  search is down. I2 was written before the analysis finished and describes the
  cluster as overloaded; prefer I1 for the cause. [verified]
- I3, January 2013: after an Elasticsearch upgrade, shards failed to recover
  and some lost data. Causes included configuration, two bugs and an old Java.
  [verified; old software]
- Discord's 2025 post (written notes, S10) reports dropped index work and a
  full index. [verified]

## Numbers
- I1: 100% of code search queries failed for 2 h 20 min; 30% of one day's
  search traffic was the scraping, within four hours, from over 600,000 addresses.

## Watch or read next (none watched)
- Beginner: T1 (read time stated as 29 minutes).
- Senior: I1, the April 1 entry, short.
- Senior: Discord 2025 post (written notes).

## Open items for the fact checker
- Re-check I1 times and percentages.
- No video talk with a transcript on search was found and read; only T1's
  written version.
