# Research notes: "Where does state live?" (talks and incidents)

Step 46 (slug `where-state-lives`). Companion to `written-sources.md`. Date of access: 2026-12-26.
Nothing was watched or heard.

**How read.** One plain `curl` request per page under its default client name, text through `w3m`;
robots files of the hosts checked first. Three web searches and two follow-ups found candidates;
nothing is cited from a search digest.

## 1. Source access log

| ID | Source | Year | URL | Length | Access | What was read |
|---|---|---|---|---|---|---|
| T1 | McCaffrey, "Building Scalable Stateful Services", Strange Loop, slides | 2015 | https://speakerdeck.com/caitiem20/building-scalable-stateful-services | not stated | slides read, in part | The slide-text transcript on the page, searched for stateless, sticky, connection and example slides. Images not seen |
| T2 | InfoQ news write-up of the same talk | 2015 | https://www.infoq.com/news/2015/11/scaling-stateful-services/ | not stated | secondary summary | The article body |
| T3 | Aroskar (Netflix), "Scaling Push Messaging for Millions of Devices", QCon New York, InfoQ | 2018 | https://www.infoq.com/presentations/neflix-push-messaging-scale/ (spelling is the site's) | 49:09 | abstract only | Summary and bio. No transcript in the fetched page |
| I1 | GitHub, "How we found and fixed a rare race condition in our session handling" | 2021 | https://blog.github.com/security/vulnerability-research/how-we-found-and-fixed-a-rare-race-condition-in-our-session-handling/ | - | full text read | Whole article (diagram not seen) |
| I2 | GitHub, "A bug related to handling of authenticated sessions" | 2021 | https://blog.github.com/news-insights/company-news/github-security-update-a-bug-related-to-handling-of-authenticated-sessions/ | - | full text read | Whole post |
| I3 | OpenAI, "March 20 ChatGPT outage" | 2023 | https://openai.com/index/march-20-chatgpt-outage/ | - | full text read | Whole post |
| I4 | Square, "Incident Summary: 2017-03-16" | 2017 | https://developer.squareup.com/blog/incident-summary-2017-03-16/ | - | partial read | Summary, timeline, start of action items |
| I5 | Mezmo status page postmortem, user sessions timing out | 2023 | https://status.mezmo.com/incidents/qhrtfbpx0w46 | - | full text read | Whole page |
| A1 | Asana, "Scaling Stateful Backend Processes at Asana: Sync Server Process Warming" | 2025 | https://asana.com/inside-asana/scaling-stateful-backend-processes-asana | 7 min read | partial read | Background, constraint, start of the solution |
| A2 | Thangudu (Slack), "Real-time Messaging" | 2023 | https://slack.engineering/real-time-messaging/ | 8 min read | partial read | Server roles, client setup, message flow |

Failed or discarded: `caitiem.com` (robots request refused with 403) and `thestrangeloop.com`
(same), not fetched further. Figma's June 2022 postmortem: robots file disallows this client, not
fetched. High Scalability write-up of T1 and a third-party analysis of I4: not opened. Personal-blog
"postmortems" from search: discarded. The T1 video link seen only in a search digest: not
confirmed, do not link it. USENIX SREcon talks on stateful deploys: titles only, discarded.

## 2. What the sources teach

- Stateless services fetch the data again on every request ("data shipping"); stateful ones route
  the request to where the data already is, for lower latency and, with sticky connections, easier
  read-your-writes. T2 (secondary), T1 slide titles. `[verified: in summary and slides]`
- The costs named for stateful services: unbounded in-memory structures, long memory-management
  pauses, and reloading state after a crash or a deploy. T2. `[secondary]`
- Persistent connections cause balancing trouble: stickiness ends when the connection breaks. T1
  slide headings only. `[unverified beyond headings]`
- Asana: websocket servers with sticky sessions could not be rebalanced by adding pods; moving
  sessions at once caused a thundering herd, so they drained slowly; blue-green deploys with cache
  warming took 1 to 2 hours and often failed transiently. A1 `[verified]`
- Slack: Gateway and Channel Servers are stateful and in memory; consistent hashing maps channels to
  servers; replacing a Channel Server takes under 20 s, with slower delivery for affected teams.
  A2 `[verified]` A large system can keep state in process when rebuilding it is planned.
- Netflix push: millions of persistent connections and a separate routing layer to find the right
  one. T3 abstract `[abstract only]`.

## 3. Real incidents

- **GitHub, 2021 (I1, I2): state leaked between requests inside one process.** The Unicorn server
  reused one request-environment object; a background thread added for performance held a reference
  through exception reporting; in a rare sequence one user's response got another user's session
  cookie. Fixed by removing the thread and patching the server to allocate a new object per request;
  all sessions created before 12:03 UTC on 8 March were revoked. Under 0.001% of authenticated
  sessions; bug present under two weeks in total. `[verified]` Lesson `[derived]`: "stateless" must
  cover process memory between requests; and server-side sessions could be revoked in bulk.
- **OpenAI, March 2023 (I3): a shared store returned one user's data to another.** A redis-py
  asyncio bug: a request cancelled after sending left its reply on a pooled connection, read by the
  next request. A server change raised cancellations. Payment details of 1.2% of Plus subscribers
  active in a nine-hour window may have been visible. Fix: patched library, check that cached data
  belongs to the requester. The store held cached user data; the post does not call it a session
  store. `[verified]`
- **Square, March 2017 (I4): the authentication service's Redis became the single point.** An
  optimistic transaction retried up to 500 times with no backoff overloaded it; merchants lost most
  services from 10:02 to 11:55. Fix: fewer retries. The post does not say session tokens were in
  that Redis. `[verified]`
- **Mezmo, June 2023 (I5): sessions held in a cache that kept being cleared.** Users were logged
  out within 1 to 2 minutes for 124 minutes; restarting the Redis pods fixed it; cause unknown at
  the time of the report. `[verified]`

## 4. Numbers
All from pages read as text, above: I2 (0.001%, 12:03 UTC), I3 (1.2%, nine hours), I4 (500 retries,
10:02 to 11:55), I5 (124 minutes), A1 (1 to 2 hours), A2 (under 20 s).

## 5. Watch or read next (none watched)

Beginner friendly:
- InfoQ write-up of McCaffrey's talk (T2), a few minutes: the case for stateful services.
- GitHub's race condition article (I1), 11 minutes: how in-process leftovers hurt.

Senior:
- McCaffrey's slides (T1): routing and placement for stateful services.
- Netflix push messaging talk (T3), 49 min: recommended on its abstract only.
- Asana's process warming article (A1), 7 minutes: what sticky connections do to deploys.

## 6. For the fact checker
T2 is a journalist's summary: do not attribute its wording to McCaffrey as a quotation. I1 and I2
are dated March 2021; confirm the dates if cited. Do not call I3 or I4 a session-store failure
beyond what the post says. No full talk transcript was obtained: the gate rests on the incident
reports and first-party articles.
