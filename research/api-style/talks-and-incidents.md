# api-style: talks and incidents

Accessed 2026-12-26. Nothing was watched or listened to. Text was fetched raw.

## 1. Source access log

| ID | Title, speaker, event, year | URL | Access | How read |
|---|---|---|---|---|
| T1 | API Showdown: REST vs GraphQL vs gRPC; Garrett, McLarty, Borysov; QCon Plus 2021 (InfoQ podcast, 2022) | https://www.infoq.com/podcasts/api-showdown-rest-graphql-grpc/ | transcript read | Raw text to the end; one long paragraph cut short |
| T2 | Scaling GraphQL Adoption at Netflix; Tejas Shikhare; QCon Plus 2022; page states 49:23 | https://www.infoq.com/presentations/netflix-scaling-graphql/ | partial read | Transcript paragraphs selected by keyword, not all |
| T3 | Datadog, It's always DNS... except when it's not (incident) | https://www.datadoghq.com/blog/engineering/grpc-dns-and-load-balancing-incident/ | partial read | Prose paragraphs; captions, code and short lines skipped |
| T4 | Datadog, Lessons learned from running a large gRPC mesh | https://www.datadoghq.com/blog/grpc-at-datadog/ | partial read | Prose paragraphs, as above |
| T5 | Intelligent Load Balancing in Kubernetes; Nanda, Cheng (Databricks); SREcon 2026 | https://www.usenix.org/system/files/sre26amer_slides_nanda.pdf | slides read | PDF text |
| T6 | Courier: Dropbox migration to gRPC; Nigmatullin, Ivanov; 2019 | https://dropbox.tech/infrastructure/courier-dropbox-migration-to-grpc | partial read | Intro through start of migration steps |
| T7 | gRPC Load Balancing on Kubernetes without Tears; Kubernetes blog; 2018 (written by a mesh vendor) | https://kubernetes.io/blog/2018/11/07/grpc-load-balancing-on-kubernetes-without-tears/ | full text read | Short lines skipped |
| T8 | The rise and fall of GraphQL at sennder; 2019 | https://www.sennder.com/blog/the-rise-and-fall-of-graphql-at-sennder | full text read | Raw text |
| T9 | K. Silz, InfoQ report of Ramgopal and Chen, LinkedIn gRPC migration, QCon London 2024 | https://www.infoq.com/news/2024/04/qcon-london-grpc-linkedin/ | secondary summary | News report, not the talk |

Failed or discarded: https://www.infoq.com/presentations/grpc-linkedin/ (404,
a guessed address). Search found no first-party GraphQL outage postmortem that
was opened; blog anecdotes about expensive queries were discarded.

## 2. What the sources teach
- T1: Borysov: consider gRPC for low-latency service fleets (compact encoding,
  deadline propagation, streaming); poor choice when consumers cannot use
  generated clients or the only caller is a browser. Garrett: GraphQL for many
  clients over shared data or one client over many sources; not for
  server-to-server. McLarty: REST when you do not know who will consume it;
  start from consumers' needs. [verified]
- T2: GraphQL cuts round trips; at Netflix many teams own subgraphs behind a
  gateway, which brought schema inconsistency, no standard error shape, a high
  learning barrier and a long migration (nearly a year), needing linters and a
  working group. Netflix still uses gRPC for backend calls. [verified]
- T6: Dropbox chose gRPC for existing protobufs, HTTP/2 multiplexing and
  streaming, then built much around it; made deadlines mandatory, which fixed
  classes of reliability problems. [verified]
- T8: sennder dropped GraphQL after about three years: hard-to-optimise database
  queries and per-relationship access control; moved to one endpoint per use
  case. [verified; one company's account]
- T9: LinkedIn is moving 50,000 endpoints from its Rest.li (JSON over HTTP) to
  gRPC through a bridged mode, for streaming, deadlines, speed and language
  support. [verified only as InfoQ's report]

## 3. Real incidents and production failures
- T3, Datadog, 2021 to later: rollouts caused errors. Clients kept dialling
  deleted pods for about 60 s (DNS delay); an old, aggressive reconnect setting
  plus a switch to the round_robin policy caused a flood of connection attempts
  that filled the cloud network's connection-tracking table, so DNS failed.
  Fix: restore default reconnect backoff (and an upstream network-plugin change
  so dead addresses answer). Lesson: long-lived connections make client
  settings part of server rollout safety. [verified]
- T4: default pick_first sends everything to one address; a layer-4 cluster
  service balances connections only; after scaling out, new pods got no traffic
  until servers capped connection age (they use 5 minutes); silently dead
  connections could linger about 15 minutes without keepalive tuning. [verified]
- T5, Databricks: identical pods received very unequal load because requests
  multiplex on connections; they built client-side balancing fed by a control
  plane, using power of two choices. [verified: slides]
- T7: all requests can pin to one pod under default Kubernetes balancing.
  [verified]

## 4. Numbers

| Number | Context | Source |
|---|---|---|
| 3 to 5 times difference in per-pod request rate | Databricks, "in some cases", 2026 | T5 |
| About 900 clients retrying about every 300 ms, up to 30,000 connection attempts a second | Datadog incident | T3 |
| Tens of millions of gRPC requests a second | Datadog, date not captured | T4 |
| 159 teams contributing to one graph | Netflix studio graph, 2022 | T2 |
| 50,000 production endpoints | LinkedIn, 2024, secondhand | T9 |

## 5. Watch or read next (none watched)
- Beginner: API Showdown (T1), transcript about 20 min of reading.
- Beginner: Kubernetes post on gRPC balancing (T7), short.
- Senior: Shikhare, Scaling GraphQL Adoption at Netflix (T2), 49:23.
- Senior: Datadog incident (T3), long, detailed.

## 6. Open items for the fact checker
- Re-read T2 passages in full before citing the one-year migration or 159 teams.
- T3 figures and causal chain: re-read, including which fix ended the errors.
- T4 publication date; T9 is secondhand, label it or drop it.
