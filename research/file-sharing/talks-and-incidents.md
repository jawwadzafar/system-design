# Talks and incidents: file upload and sharing (step 71)

Researched 2026-12-26. No talk or podcast was heard or watched.

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | Sujay Jayakar (early Dropbox sync engineer), localfirst.fm episode 23, https://www.localfirst.fm/23/transcript | partial read | Published transcript; passages from about 0:23 to 0:28 and searched lines |
| T2 | Preslav Le, Dropbox infrastructure talk (InfoQ, 2016-12-20), 41:02, https://www.infoq.com/presentations/dropbox-infrastructure/ | abstract only | Summary and speaker note; no transcript |
| I1 | Zulip, "Uploaded file data loss incident", 2023-08-25, https://blog.zulip.com/2023/08/25/uploaded-file-data-loss-incident/ | full text read | Whole post |
| I2 | UploadThing, incident of 2024-09-10, https://docs.uploadthing.com/blog/incident-report-2024-09-10 | full text read | Whole post |
| I3 | Uploadcare, 15 December 2025 disruption, https://status.uploadcare.com/incidents/wbb64j910d6l | partial read | Cause, timeline, actions |
| I4 | Dropbox, "Yesterday's Authentication Bug", 2011-06-20, https://blog.dropbox.com/topics/company/yesterdays-authentication-bug | full text read | Post and updates |
| - | Dropbox shared-link vulnerability post | could not access | 404 |
| - | WeTransfer 2019 misdelivery | not used | Only press coverage found |

## What the talk teaches (T1)
- Blocks of 4 MB stored by hash; the client asked which the server had and sent
  the rest. [verified: read in source]
- Much content is incompressible and unique, so he says deduplication saved less
  than one might expect, and it made garbage collection hard: a block may be
  re-uploaded just as it is being deleted. [verified]
- The check changed from "does this block exist anywhere" to "does this user
  have access to it"; otherwise the client uploads it anyway and the server
  discards the copy. This closes the existence leak. [verified]
- Server-side consistency checkers found metadata problems. [verified]

This is one engineer's recollection in an interview, not a company statement.

## Real incidents
- **Zulip, 2023 (I1).** Deleting one message deleted its attachments even when
  other messages used them; permanent after 30 days. No extra copies of uploads
  were kept, so most could not be recovered. Lesson [derived]: reference
  tracking and delayed, reversible deletion need tests of the shared case.
- **UploadThing, 2024 (I2).** A URL-rewrite in an edge key-value cache corrupted
  entries on every request; all file URLs failed from 08:51 to 09:44 UTC. No
  data lost; the cache was rebuilt from the database.
- **Uploadcare, 2025 (I3).** A monitoring agent's recursive file listing on a
  shared network file system starved workers that held database transactions
  open while doing file I/O; the connection pool filled and uploads failed for
  about ten hours. Already uploaded files stayed served on a separate path.
  Orphaned files had to be removed by hand.
- **Dropbox, 2011 (I4).** A code change let logins succeed without the correct
  password for about four hours; fewer than a hundred affected accounts.

## Numbers
- I1: 0.87% of organisations had a file affected. I2: 53 minutes (derived from
  the two times). I3: staging file count rose from about 40 to about 7,000.

## Watch or read next (none watched or heard)
- Beginner: I1, a few minutes, why deletion is hard.
- Beginner: I2, a few minutes, the link layer as a single point of failure
  (note: casual, profane tone).
- Senior: T1 transcript around 0:23 to 0:28, deduplication trade-offs.
- Senior: I3, coupling of storage, database and monitoring.

## Open items for the fact checker
- Confirm T1's date and the speaker's role from the episode page.
- Do not attribute anything to T2 beyond its summary.
