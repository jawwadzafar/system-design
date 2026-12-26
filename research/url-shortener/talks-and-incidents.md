# URL shortener: talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. No official talk
transcript about a URL shortener was found.

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | High Scalability, *Bitly: Lessons Learned Building a Distributed System that Handles 6 Billion Clicks a Month*, 2014-07-14, on Sean O'Connor's Bacon conference talk. https://highscalability.com/bitly-lessons-learned-building-a-distributed-system-that-han/ | secondary summary | Raw text, first part |
| T2 | InfoQ news, *bitly lessons learned*, 2014. https://www.infoq.com/news/2014/07/bitly-lessons-learned | secondary summary | Only the lines giving the talk and click figure |
| T3 | NSQ documentation, *Design* (messaging system begun at Bitly). https://nsq.io/overview/design.html | partial read | Delivery guarantee passage |
| I1 | Cloudflare, *Cloudflare service outage June 12, 2025*, Hartman and Desai. https://blog.cloudflare.com/cloudflare-service-outage-june-12-2025/ | full text read | Raw text |
| I2 | Cloudflare, *Redesigning Workers KV*, 2025. https://blog.cloudflare.com/rearchitecting-workers-kv-for-redundancy/ | partial read | Passages on old and new design, consistency, latency (long lines truncated) |
| I3 | Buttondown, *Custom tracking links broken*, 2026-07-27. https://buttondown.com/blog/incident-0032 | full text read | Raw text |
| I4 | Bitly status page, *Major Service Outage - API* (incident 2025-05-13, postmortem). https://status.bitly.com/incidents/mxgccn303vl2 | full text read | Raw text |
| I5 | Google Developers Blog, *Google URL Shortener links will no longer be available*, 2024-07-18, updated 2025-08-01. https://developers.googleblog.com/en/google-url-shortener-links-will-no-longer-be-available/ | full text read | Raw text |
| I6 | Google Developers Blog, *Transitioning Google URL Shortener to Firebase Dynamic Links*, 2018-03-30. https://developers.googleblog.com/en/transitioning-google-url-shortener-to-firebase-dynamic-links/ | full text read | Raw text |
| I7 | GitHub Changelog, *Git.io deprecation*, 2022-04-25, updated 04-27. https://github.blog/changelog/2022-04-25-git-io-deprecation/ | full text read | Raw text |

Failed or not used: word.bitly.com (robots disallows ClaudeBot);
blog.x.com (403). Rebrandly and Short.io status entries appeared only in
search digests and third-party mirrors; not opened, not used.

## What each source teaches

- T1, T2: as reported from the talk, Bitly ran many small services; the
  redirect is answered synchronously and the click is put on a queue for
  analytics afterwards; a metrics failure should not stop redirects. About
  30 of 400 servers took all outside traffic. [secondary; 2014; old]
- T3: NSQ delivers at least once, so consumers must tolerate duplicates;
  messages held in memory are lost if the process dies uncleanly. For click
  events this means counts can be slightly high or low. [verified; the
  click-count consequence is derived]
- I2: Workers KV is eventually consistent by design (changes can take up to
  60 seconds); it now reads from two backends and reconciles failed writes.
  Non-cached reads to the former third-party store were typically about 80 ms
  at p50 and 200 ms at p99 from the closest location. [verified]

## Real incidents

1. **Cloudflare, 2025-06-12** (I1; Cloudflare's own account). The central
   store behind Workers KV, partly on another provider, failed for 2 h 28 min.
   90.22% of KV requests failed: anything not already cached got 503 or 500;
   cached reads were served. Access failed closed. On recovery, services
   repopulating caches caused further errors and rate limits. Lessons for a
   shortener: a cache in front of one store keeps only hot links alive; the
   long tail needs the store; plan the refill. It was not a shortener.
   [verified; the lessons are derived]
2. **Buttondown, 2026-07-24** (I3). Most click-tracking links on custom
   domains were broken from 15:13 to 21:29 UTC (over six hours): a service
   migration missed that those domains depended on it. Monitoring existed but
   was misconfigured; users reported it. Fixed by reverting DNS. Lesson:
   monitor real redirects from outside. [verified]
3. **Bitly, 2025-05-13** (I4). Public API down 18:12 to 18:34 UTC after a new
   application secret was wrong and the deploy pipeline did not fail. Site
   and link creation affected; existing links kept working. A real example of
   keeping the redirect path separate from the write path. [verified; the
   last sentence is derived]
4. **goo.gl** (I5, I6). New links stopped in 2018 with a promise that
   existing ones would keep redirecting. In July 2024 Google announced all
   would return 404 after 2025-08-25, saying over 99% had no activity in the
   last month; an interstitial was shown first. On 2025-08-01 it changed
   course: only links with no activity in late 2024 would be deactivated.
   Lesson: a quiet link is not an unused link. [verified; lesson derived]
5. **git.io** (I7). Read-only in January 2022; announced that all redirects
   would stop on 2022-04-29, citing the security of the links; two days
   later, after developers and researchers said the links were in papers and
   print, GitHub kept a read-only archive. [verified]

Not found: any first-party report of a hot-link or cache stampede incident at
a link shortener. Say so rather than dress another incident up as one.

## Numbers

| Number | Context | Source |
|---|---|---|
| 6B clicks, 600M shortens a month; 400 servers, about 30 facing outside | Bitly, 2014, third-party write-up | T1 |
| 90.22% of KV requests failed; 2 h 28 min | 2025 outage | I1 |
| About 80 ms p50, 200 ms p99 non-cached reads | Former third-party store, from closest Cloudflare location | I2 |
| Over 99% of goo.gl links had no activity in the last month | Google, 2024 | I5 |

## Watch or read next

Nothing here is a video that was watched.

- Beginner: I5 (5 minutes), what shutting a shortener down involves.
- Beginner: T1 (10 minutes), a third-party write-up of a Bitly talk; dated.
- Senior: I1 (5 minutes), a key-value dependency failing.
- Senior: I2 (15 minutes), the redesign and its consistency limits.

## Open items for the fact checker

- I5's update says links were redirected to a warning "nine months" before;
  the original post says interstitials began 2024-08-23. Quote dates from the
  text only.
- I2 numbers were read from truncated lines; re-read the latency sentence.
- T1 figures are second hand; keep them off the page or label them.
