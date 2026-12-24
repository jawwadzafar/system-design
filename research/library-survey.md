# Source library survey

Survey date: 2026-12-24. Purpose: a verified bibliography of the sources Loadbearing
should draw on. This is a bibliographic survey only. No source listed here was read or
watched in full for this survey; what was accessed is the landing page, publisher page or
index page named in the URL column (or a search result, where the row says so).

## How to read the verification column

Web access was available (page fetch and web search). Each row carries exactly one label:

- `details confirmed on official page`: I fetched a page run by the author, publisher,
  venue or host and it showed the title and author. Where that page did not state the
  year or edition, the Notes column says where the year came from.
- `confirmed via secondary page`: the official page could not be fetched or did not
  state the details; a search result, retailer, library catalogue or aggregator did.
- `not confirmed (model memory)`: nothing fetched confirmed it. Treat as a lead only.

Known access limits during this survey:

- `oreilly.com` returned HTTP 403 for every direct fetch. O'Reilly titles were verified
  through author sites or through search-result listings of the O'Reilly pages.
- `queue.acm.org` and `dl.acm.org` returned HTTP 403.
- YouTube pages returned only the page title (content truncated). A YouTube URL below
  therefore confirms that a channel or playlist of that name exists, nothing more.
  No video was watched and no subscriber count was read from YouTube itself.
- CMU course sites (`15445.courses.cs.cmu.edu`, `db.cs.cmu.edu`) timed out on every try.
- `streamingsystems.net`, `architecturethehardparts.com`, `nil.csail.mit.edu` (old 6.824
  video schedule) and the LinkedIn Engineering URL for "The Log" failed (refused,
  bad certificate, refused, 404).

Availability values: `free full text online (legal)`, `free video`, `free transcript`,
`paid`, `partly free (sample chapter)`.

## Books

| Title | Author | Year / edition | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Designing Data-Intensive Applications, 2nd ed. | Martin Kleppmann, Chris Riccomini | 2nd ed., O'Reilly, 2026 (author page says March 2026) | book | https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html | paid | details confirmed on official page | replication, partitioning, transactions, consistency, stream processing, storage engines | intermediate to senior | Published and on sale. Print ISBN 9781098119065. Retailer dates vary between Feb and Mar 2026. |
| Designing Data-Intensive Applications, 1st ed. | Martin Kleppmann | 1st ed., O'Reilly (2017, year from memory) | book | https://dataintensive.net/ | paid | details confirmed on official page | same as above | intermediate to senior | dataintensive.net still describes only the 1st edition and names only Kleppmann. |
| System Design Interview: An Insider's Guide (vol. 1) | Alex Xu | 2nd ed., 2020, self-published / Byte Code LLC | book | https://bytebytego.com/ | paid | confirmed via secondary page | interview framework, estimation, rate limiter, consistent hashing, feed, chat | beginner to intermediate | ByteByteGo site does not name the books; edition, date (12 Jun 2020) and ISBN 9798664653403 from retailer and Goodreads listings. |
| System Design Interview: An Insider's Guide, Volume 2 | Alex Xu, Sahn Lam | 2022, Byte Code LLC | book | https://bytebytego.com/ | paid | confirmed via secondary page | proximity service, payment system, metrics, ad click aggregation, object storage | intermediate | March 2022, ISBN 9781736049112, from retailer listings. |
| Site Reliability Engineering | eds. Betsy Beyer, Chris Jones, Jennifer Petoff, Niall Richard Murphy | 1st ed., O'Reilly (2016, year from memory) | book | https://sre.google/sre-book/table-of-contents/ | free full text online (legal) | details confirmed on official page | SLOs, error budgets, overload, cascading failure, on-call, postmortems | intermediate to senior | See surprise below: sre.google also lists a "2nd Edition". |
| Site Reliability Engineering, 2nd Edition | eds. Betsy Beyer, Chris Jones, Christof Leng, David Huska, Jennifer Petoff, Niall Richard Murphy | 2nd ed.; year not stated on page | book | https://sre.google/books/ | paid | details confirmed on official page | as above | intermediate to senior | Listed with a purchase link only, no free reading link. Publication date and status not checked further. |
| The Site Reliability Workbook | eds. Betsy Beyer, Niall Richard Murphy, David K. Rensin, Kent Kawahara, Stephen Thorne | O'Reilly (2018, year from memory) | book | https://sre.google/workbook/table-of-contents/ | free full text online (legal) | details confirmed on official page | SLO implementation, alerting, incident response, toil, canarying | intermediate | |
| Building Secure and Reliable Systems | Heather Adkins, Betsy Beyer, Paul Blankinship, Ana Oprea, Piotr Lewandowski, Adam Stubblefield | O'Reilly (2020, year from memory) | book | https://google.github.io/building-secure-and-reliable-systems/raw/toc.html | free full text online (legal) | details confirmed on official page | security design, least privilege, resilience, recovery, threat modelling | senior | Link taken from sre.google/books. |
| Release It! Second Edition | Michael Nygard | 2nd ed., Pragmatic Bookshelf, Jan 2018 | book | https://pragprog.com/titles/mnee2/release-it-second-edition/ | paid | details confirmed on official page | stability patterns, circuit breaker, bulkhead, timeouts, cascading failure, deployment | intermediate | ISBN 9781680502398. |
| Database Internals | Alex Petrov | O'Reilly (2019, year from memory) | book | https://www.databass.dev/ | paid | details confirmed on official page | B-trees, LSM trees, storage engines, consensus, failure detection, replication | senior | Author site confirms title, author and O'Reilly; year not stated there. |
| Understanding Distributed Systems, 2nd ed. | Roberto Vitillo | 2nd ed., 2022, self-published | book | https://understandingdistributed.systems/ | paid | confirmed via secondary page | networking, coordination, scalability, resiliency, maintainability | beginner to intermediate | Official page rendered with empty fields. Leanpub page for the 1st edition is marked "Retired". Feb 2022 date and ISBN 9781838430214 from retailer listings. |
| Building Microservices, 2nd ed. | Sam Newman | 2nd ed., O'Reilly (2021, year from memory) | book | https://samnewman.io/books/building_microservices_2nd_edition/ | paid | details confirmed on official page | service boundaries, communication styles, deployment, resilience, organisational fit | intermediate | Author page confirms 2nd edition as a full rewrite; no year on page. |
| Monolith to Microservices | Sam Newman | O'Reilly (2019, year from memory) | book | https://samnewman.io/books/monolith-to-microservices/ | paid | details confirmed on official page | migration, strangler fig, database decomposition, incremental change | intermediate | |
| Software Architecture: The Hard Parts | Neal Ford, Mark Richards, Pramod Sadalage, Zhamak Dehghani | O'Reilly, Oct 2021 | book | https://www.oreilly.com/library/view/software-architecture-the/9781492086888/ | paid | confirmed via secondary page | trade-off analysis, service granularity, distributed transactions, sagas, data ownership | senior | O'Reilly page blocked (403); details from search listing of that page. Companion site had a certificate error. |
| Fundamentals of Software Architecture, 2nd ed. | Mark Richards, Neal Ford | 2nd ed., O'Reilly, Mar 2025 (1st ed. Jan 2020) | book | https://fundamentalsofsoftwarearchitecture.com/ | paid | confirmed via secondary page | architecture styles, architecture characteristics, modularity, trade-offs, architect role | beginner to intermediate | Companion site confirms title and authors only; edition and date from search listing of O'Reilly page. |
| Web Scalability for Startup Engineers | Artur Ejsmont | McGraw-Hill Education, 2015 | book | none fetched (no publisher page reached) | paid | confirmed via secondary page | web tier scaling, caching, async processing, search, data layer | beginner to intermediate | ISBN 9780071843652 from retailer and Open Library listings. Find the publisher page before citing. |
| The Art of Scalability, 2nd ed. | Martin L. Abbott, Michael T. Fisher | 2nd ed., Addison-Wesley, 2015 | book | https://www.informit.com/store/art-of-scalability-scalable-web-architecture-processes-9780134032801 | paid | confirmed via secondary page | scale cube, organisation and process, capacity planning, fault isolation | intermediate | URL came from search results, not fetched. |
| Systems Performance: Enterprise and the Cloud, 2nd ed. | Brendan Gregg | 2nd ed., Addison-Wesley, 2020 | book | https://www.brendangregg.com/systems-performance-2nd-edition-book.html | paid | details confirmed on official page | performance methodology, USE method, CPU, memory, disk, observability tools | senior | |
| A Philosophy of Software Design, 2nd ed. | John Ousterhout | 2nd ed., July 2021 (1st ed. 2018, from memory) | book | https://web.stanford.edu/~ouster/cgi-bin/aposd.php | partly free (sample chapter) | details confirmed on official page | complexity, deep modules, information hiding, interfaces | beginner to intermediate | Free extract PDF of the two new 2nd-edition chapters; book itself is paid. |
| Enterprise Integration Patterns | Gregor Hohpe, Bobby Woolf | Addison-Wesley (2003, authors and year from memory) | book | https://www.enterpriseintegrationpatterns.com/ | partly free (sample chapter) | details confirmed on official page | messaging, routing, message channels, transformation, idempotent receiver | intermediate | Site confirms the 65-pattern catalogue is free online and names Woolf; Hohpe's name and the year did not appear on the fetched page. |
| Patterns of Distributed Systems | Unmesh Joshi | Addison-Wesley / Pearson, 2023 | book | https://martinfowler.com/books/patterns-distributed.html | partly free (sample chapter) | details confirmed on official page | write-ahead log, leader and followers, quorum, heartbeat, logical clocks, leases | intermediate to senior | Pattern catalogue with summaries is free on martinfowler.com; full text is paid. |
| Distributed Systems, 4th ed. | Maarten van Steen, Andrew S. Tanenbaum | 4th ed., 2023 | book | https://www.distributed-systems.net/index.php/books/ds4/ | free full text online (legal) | details confirmed on official page | architectures, communication, naming, coordination, consistency, fault tolerance | intermediate | Free personalised digital copy from the authors' site. |
| Kafka: The Definitive Guide, 2nd ed. | Gwen Shapira, Todd Palino, Rajini Sivaram, Krit Petty | 2nd ed., O'Reilly, Nov 2021 | book | https://www.oreilly.com/library/view/kafka-the-definitive/9781492043072/ | paid | confirmed via secondary page | log-based messaging, producers and consumers, replication, delivery semantics, stream processing | intermediate | Confluent offers a free e-book download (https://www.confluent.io/resources/kafka-the-definitive-guide-v2/, fetched) but that page names the 1st-edition authors (Narkhede, Shapira, Palino) and no edition. |
| Streaming Systems | Tyler Akidau, Slava Chernyak, Reuven Lax | O'Reilly (2018, from memory) | book | none fetched | paid | not confirmed (model memory) | event time, watermarks, windowing, triggers, exactly-once | senior | streamingsystems.net refused the connection; O'Reilly blocked. |
| Designing Distributed Systems, 2nd ed. | Brendan Burns | 2nd ed., O'Reilly, Dec 2024 (1st ed. Feb 2018) | book | https://www.oreilly.com/library/view/designing-distributed-systems/9781098156343/ | paid | confirmed via secondary page | sidecar, ambassador, sharding, scatter-gather, work queues, container patterns | beginner to intermediate | Details from search listing and a library catalogue record. |
| The Architecture of Open Source Applications (vols 1 and 2, plus The Performance of Open Source Applications, 500 Lines or Less) | intro. Amy Brown and Greg Wilson (vols 1, 2); Tavish Armstrong; Michael DiBernardo | 2011 to 2016 (years from memory) | book | https://aosabook.org/en/ | free full text online (legal) | details confirmed on official page | real system architectures, case studies, design rationale | intermediate to senior | CC BY 3.0; page gives no years. |
| Distributed Systems for Fun and Profit (addition) | Mikito Takada | 2013 | book | https://book.mixu.net/distsys/ | free full text online (legal) | details confirmed on official page | CAP, time and order, replication, eventual consistency, CRDTs | beginner to intermediate | Short and free; a good on-ramp before DDIA. |

## Free article libraries and pattern catalogues

| Title | Author | Year / edition | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes |
|---|---|---|---|---|---|---|---|---|---|
| The Amazon Builders' Library | Amazon engineers (e.g. Marc Brooker, David Yanacek, Colm MacCárthaigh, Jacob Gabrielson, Malcolm Featonby) | 2019 onward (start year from memory) | blog | https://builder.aws.com/learn/topics/builders-library | free full text online (legal) | details confirmed on official page | timeouts and retries, backoff and jitter, idempotency, shuffle sharding, health checks, load shedding | intermediate to senior | Old URL aws.amazon.com/builders-library/ now 301-redirects here. Page shows no paywall but does not state terms. |
| Cloud Design Patterns (Azure Architecture Center) | Microsoft | living document, page updated 2026-11-24 | blog | https://learn.microsoft.com/en-us/azure/architecture/patterns/ | free full text online (legal) | details confirmed on official page | circuit breaker, CQRS, saga, sharding, cache-aside, queue-based load levelling | beginner to intermediate | 44 patterns listed on the day of the survey; described as technology-agnostic. |
| Catalog of Patterns of Distributed Systems | Unmesh Joshi | 2023 | blog | https://martinfowler.com/books/patterns-distributed.html | free full text online (legal) | details confirmed on official page | see book row | intermediate | Summaries only; counted with the book row, not separately. |

## Papers and articles

| Title | Author | Year / venue | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Dynamo: Amazon's Highly Available Key-value Store | DeCandia, Hastorun, Jampani, Kakulapati, Lakshman, Pilchin, Sivasubramanian, Vosshall, Vogels | SOSP 2007 | paper | https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html | free full text online (legal) | details confirmed on official page | consistent hashing, quorums, vector clocks, hinted handoff, eventual consistency | senior | Full text hosted on Vogels's own site. |
| Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service (addition) | Elhemali, Gallagher, Gordon et al. | USENIX ATC 2022 | paper | https://www.usenix.org/conference/atc22/presentation/elhemali | free full text online (legal) | details confirmed on official page | partitioning, admission control, predictable latency, operations at scale | senior | The useful counterweight to the 2007 paper. |
| Bigtable: A Distributed Storage System for Structured Data | Chang, Dean, Ghemawat, Hsieh, Wallach, Burrows, Chandra, Fikes, Gruber | OSDI 2006 | paper | https://research.google/pubs/bigtable-a-distributed-storage-system-for-structured-data/ | free full text online (legal) | details confirmed on official page | wide-column model, SSTables, tablets, compaction | senior | |
| The Google File System | Ghemawat, Gobioff, Leung | SOSP 2003 | paper | https://research.google/pubs/the-google-file-system/ | free full text online (legal) | details confirmed on official page | distributed file storage, chunking, single master, append workloads | senior | |
| MapReduce: Simplified Data Processing on Large Clusters | Dean, Ghemawat | OSDI 2004 | paper | https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/ | free full text online (legal) | details confirmed on official page | batch processing, fault tolerance by re-execution, stragglers | intermediate | |
| Spanner: Google's Globally-Distributed Database | Corbett, Dean, Epstein, Fikes et al. | OSDI 2012 | paper | https://research.google/pubs/spanner-googles-globally-distributed-database-2/ | free full text online (legal) | details confirmed on official page | TrueTime, external consistency, global transactions, Paxos groups | senior | |
| In Search of an Understandable Consensus Algorithm (Raft) | Diego Ongaro, John Ousterhout | USENIX ATC 2014 (Best Paper) | paper | https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro | free full text online (legal) | details confirmed on official page | consensus, leader election, log replication, membership change | intermediate to senior | |
| Paxos Made Simple | Leslie Lamport | ACM SIGACT News 32(4), Dec 2001 | paper | https://lamport.azurewebsites.net/pubs/pubs.html | free full text online (legal) | details confirmed on official page | consensus, proposers and acceptors, safety | senior | Entry 140 on Lamport's publications page. |
| Time, Clocks, and the Ordering of Events in a Distributed System | Leslie Lamport | CACM 21(7), July 1978 | paper | https://lamport.azurewebsites.net/pubs/pubs.html | free full text online (legal) | details confirmed on official page | logical clocks, partial order, causality, state machines | senior | |
| Scaling Memcache at Facebook | Nishtala, Fugal, Grimm, Kwiatkowski, Lee, Li, McElroy, Paleczny, Peek, Saab, Stafford, Tung, Venkataramani | NSDI 2013 | paper | https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala | free full text online (legal) | details confirmed on official page | caching at scale, leases, thundering herd, invalidation, regional replication | intermediate to senior | |
| TAO: Facebook's Distributed Data Store for the Social Graph | Bronson, Amsden, Cabrera et al. | USENIX ATC 2013 | paper | https://www.usenix.org/conference/atc13/technical-sessions/presentation/bronson | free full text online (legal) | details confirmed on official page | graph store, read-heavy caching, read-after-write, geo-distribution | senior | |
| Kafka: a Distributed Messaging System for Log Processing | Jay Kreps, Neha Narkhede, Jun Rao | NetDB 2011 | paper | none fetched; course-hosted PDF copies only | free full text online (legal) | confirmed via secondary page | log abstraction, pull consumers, batching, partitions | intermediate | Microsoft Research URL I tried returned 404. No single canonical host found; locate one before citing. |
| Zanzibar: Google's Consistent, Global Authorization System | Pang, Caceres, Burrows, Chen, Dave et al. | USENIX ATC 2019 | paper | https://www.usenix.org/conference/atc19/presentation/pang | free full text online (legal) | details confirmed on official page | authorisation, relationship tuples, consistency tokens, caching | senior | |
| Metastable Failures in Distributed Systems | Nathan Bronson, Abutalib Aghayev, Aleksey Charapko, Timothy Zhu | HotOS 2021 | paper | https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf | free full text online (legal) | details confirmed on official page | overload, retry storms, feedback loops, recovery | senior | First page of the PDF read to confirm title and authors; venue taken from the SIGOPS HotOS 2021 path. |
| The Tail at Scale | Jeffrey Dean, Luiz André Barroso | CACM 56, 2013 | paper | https://research.google/pubs/the-tail-at-scale/ | free full text online (legal) | details confirmed on official page | tail latency, hedged requests, fan-out, variability | intermediate to senior | Free-access status of the CACM text itself not checked (ACM blocked). |
| Harvest, Yield, and Scalable Tolerant Systems | Armando Fox, Eric Brewer | HotOS 1999 | paper | https://radlab.cs.berkeley.edu/people/fox/static/pubs/pdf/c18.pdf | free full text online (legal) | confirmed via secondary page | graceful degradation, partial results, availability metrics | senior | URL is the first author's university page, found by search and not fetched. |
| CAP Twelve Years Later: How the "Rules" Have Changed | Eric Brewer | IEEE Computer, 2012 | paper | https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed/ | free full text online (legal) | details confirmed on official page | CAP, partition handling, consistency versus availability | intermediate | InfoQ republication in partnership with IEEE Computer Society, dated 30 May 2012. |
| On Designing and Deploying Internet-Scale Services | James Hamilton | LISA 2007 | paper | https://www.usenix.org/conference/lisa-07/designing-and-deploying-internet-scale-services | free full text online (legal) | details confirmed on official page | operations-friendly design, automation, failure handling, rollout | intermediate | |
| Fallacies of Distributed Computing | attributed to L. Peter Deutsch and others at Sun (1994 onward) | no original paper | paper | https://en.wikipedia.org/wiki/Fallacies_of_distributed_computing | free full text online (legal) | confirmed via secondary page | network unreliability, latency, bandwidth, topology change | beginner | There is no primary paper. The usual citation is Arnon Rotem-Gal-Oz's "Fallacies of Distributed Computing Explained" (only a course-hosted PDF found). Sources disagree on attribution details. |
| Jepsen analyses | Jepsen (Kyle Kingsbury) | 2016 to 2026 | paper | https://jepsen.io/analyses | free full text online (legal) | details confirmed on official page | consistency testing, isolation anomalies, partitions, vendor claims | senior | 34 analyses listed, from RethinkDB (Jan 2016) to one dated Oct 2026. Earlier blog-era posts are not on this index. |
| Life beyond Distributed Transactions: an Apostate's Opinion | Pat Helland | CIDR 2007; revised in ACM Queue (2016) | paper | https://queue.acm.org/detail.cfm?id=3025012 | free full text online (legal) | confirmed via secondary page | entities, idempotence, at-least-once messaging, scale without 2PC | senior | Queue page returned 403 to the fetcher; details from the search-result listing of that page. |
| Immutability Changes Everything | Pat Helland | CIDR 2015 (also CACM Jan 2016) | paper | https://www.cidrdb.org/cidr2015/Papers/CIDR15_Paper16.pdf | free full text online (legal) | details confirmed on official page | append-only data, logs, derived data, versioning | intermediate to senior | First page of the PDF read to confirm title and author. |
| Conflict-free Replicated Data Types | Marc Shapiro, Nuno Preguiça, Carlos Baquero, Marek Zawirski | SSS 2011 | paper | https://crdt.tech/papers.html | free full text online (legal) | details confirmed on official page | CRDTs, strong eventual consistency, convergence | senior | crdt.tech is maintained by Kleppmann, Bieniusa and Shapiro. Companion: "A comprehensive study of Convergent and Commutative Replicated Data Types", INRIA RR-7506, Jan 2011. |
| Conflict-free Replicated Data Types: An Overview | Nuno Preguiça | 2018 preprint, arXiv:1806.10254 | paper | https://crdt.tech/papers.html | free full text online (legal) | details confirmed on official page | CRDT survey, state versus operation based | intermediate to senior | The most readable entry point of the CRDT papers. |
| Eventually Consistent, Revisited (addition) | Werner Vogels | Dec 2008; revised for ACM Queue | blog | https://www.allthingsdistributed.com/2008/12/eventually_consistent.html | free full text online (legal) | details confirmed on official page | consistency models, read-your-writes, quorum parameters | beginner to intermediate | |
| How Complex Systems Fail (addition) | Richard I. Cook | 1998 to 2000 | paper | https://how.complexsystems.fail/ | free full text online (legal) | details confirmed on official page | failure, human factors, safety, hindsight bias | beginner | |
| The Log: What every software engineer should know about real-time data's unifying abstraction (addition) | Jay Kreps | 2013 (from memory) | blog | none (LinkedIn Engineering URL returned 404) | free full text online (legal) | not confirmed (model memory) | logs, replication, data integration, stream processing | intermediate | Find the current URL before citing. |

## Talks

| Title | Speaker | Year / event | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Turning the database inside-out with Apache Samza | Martin Kleppmann | Strange Loop 2014 | talk | https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html | free transcript | details confirmed on official page | logs, materialised views, stream processing, derived data | intermediate | Author's edited transcript; video embedded (https://www.youtube.com/watch?v=fU9hR3kiOK0). |
| Simple Made Easy | Rich Hickey | Strange Loop 2011 | talk | https://www.infoq.com/presentations/Simple-Made-Easy/ | free video | details confirmed on official page | simplicity, complexity, coupling, design judgement | beginner to senior | 61 min. No transcript on the InfoQ page. |
| Jepsen talk series (e.g. Strange Loop 2014, GOTO Chicago 2015 and 2018, Systems Distributed 2024) | Kyle Kingsbury | 2014 to 2024 | talk | https://jepsen.io/talks | free video | details confirmed on official page | consistency anomalies, partitions, testing claims | intermediate to senior | Index page lists the talks; individual video links were not visible in the fetched text. |
| Debugging Under Fire: Keeping Your Head When Systems Have Lost Their Mind | Bryan Cantrill | GOTO Chicago 2017 keynote | talk | https://gotopia.tech/sessions/86/keynote-debugging-under-fire-keeping-your-head-when-systems-have-lost-their-mind | free video | confirmed via secondary page | incident debugging, outage psychology, production systems | intermediate | URL and video id (youtube.com/watch?v=30jNsCVLpAE) from search results, not fetched. |
| Zebras All the Way Down: the engineering challenges of the data path | Bryan Cantrill | Uptime 2017 | talk | https://speakerdeck.com/bcantrill/zebras-all-the-way-down-the-engineering-challenges-of-the-data-path | free video | confirmed via secondary page | storage stack failure, data path, firmware | senior | From search results. A third talk, "The Hurricane's Butterfly" (Jane Street), also surfaced. |
| Try again: The tools and techniques behind resilient systems (ARC403) | Marc Brooker | AWS re:Invent 2024 | talk | none fetched (Class Central listing of the AWS Events YouTube upload) | free video | confirmed via secondary page | retries, backoff, jitter, token buckets, metastability | intermediate to senior | Only one Brooker re:Invent talk was confirmed. Official YouTube URL not located. |
| re:Invent keynotes: "The Frugal Architect" (2023), "Simplexity" / managing complexity (2024) | Werner Vogels | AWS re:Invent 2023, 2024 | talk | https://aws.amazon.com/video/watch/091641d60f9/ | free video | confirmed via secondary page | cost as a requirement, managing complexity, evolvability | beginner to intermediate | URLs from search results, not fetched; which keynote the AWS URL holds was not checked. |
| How NOT to Measure Latency | Gil Tene | QCon San Francisco 2015 recording (page dated 26 Mar 2016) | talk | https://www.infoq.com/presentations/latency-response-time/ | free video | details confirmed on official page | percentiles, coordinated omission, latency measurement | intermediate | 54 min. Other recordings of this talk exist (e.g. Strange Loop); not checked. |
| Applying the Saga Pattern | Caitie McCaffrey | GOTO Chicago 2015 | talk | https://speakerdeck.com/caitiem20/applying-the-saga-pattern | free video | confirmed via secondary page | sagas, compensation, long-running transactions | intermediate | Slides URL from search results; video is on the GOTO Conferences YouTube channel per Class Central. |
| Architectural Patterns of Resilient Distributed Systems | Ines Sombra | Strange Loop 2015 | talk | https://github.com/Randommood/Strangeloop2015 | free video | confirmed via secondary page | resilience, redundancy, operational thinking, literature review | intermediate | The brief guessed RICON; search results place it at Strange Loop 2015 (later versions at YOW 2016 and Full Stack Fest). |

## Courses

| Title | Lecturer | Year / edition | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Distributed Systems lecture series (University of Cambridge) | Martin Kleppmann | 2020 recordings; notes for 2021/22 | course | https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB | free video | details confirmed on official page | time and clocks, broadcast, replication, consensus, consistency | beginner to intermediate | Kleppmann's own post confirms 8 lectures and the playlist URL. Notes PDF: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf (timed out when fetched). |
| MIT 6.5840 Distributed Systems (formerly 6.824) | lecturers shown only as "rtm" and "fk" on the schedule (Robert Morris and Frans Kaashoek, from memory) | Spring 2026 | course | https://pdos.csail.mit.edu/6.824/ | free full text online (legal) | details confirmed on official page | Raft, fault tolerance, replication, Spanner, linearizability | senior | Current site links lecture notes and papers, not videos. The well-known 2020 lecture videos: a YouTube page titled "MIT 6.824: Distributed Systems" exists at https://www.youtube.com/@6.824, but the 2020 video schedule page could not be fetched, so the video set is unverified. |
| CMU 15-445/645 Intro to Database Systems; CMU 15-721 Advanced Database Systems | Andy Pavlo (from memory) | yearly | course | https://www.youtube.com/@CMUDatabaseGroup | free video | not confirmed (model memory) | storage, indexes, query execution, concurrency control, recovery | intermediate to senior | Course sites timed out three times. Only the YouTube channel name "CMU Database Group" was confirmed. Lecturer, semesters and playlists are from memory. |

## Blogs and curated lists (secondary sources)

| Title | Author | Year / edition | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Marc's Blog | Marc Brooker (AWS) | 2012 to Dec 2026, active | blog | https://brooker.co.za/blog/ | free full text online (legal) | details confirmed on official page | retries, metastability, caches, distributed databases, formal reasoning | senior | Latest post dated 8 Dec 2026. |
| danluu.com | Dan Luu | active | blog | https://danluu.com/ | free full text online (legal) | details confirmed on official page | postmortems, tail latency, measurement pitfalls, file-system safety | intermediate to senior | Relevant posts seen on the index: "Reading postmortems", "A decade of major cache incidents at Twitter", "Some latency measurement pitfalls", "Files are fraught with peril". |
| Brave New Geek | Tyler Treat | posts through 2025 | blog | https://bravenewgeek.com/ | free full text online (legal) | details confirmed on official page | messaging semantics, delivery guarantees, distributed-systems trade-offs | intermediate | Front page now shows platform-engineering posts; the older messaging posts (e.g. "You Cannot Have Exactly-Once Delivery") were not seen on the fetched page and are cited from memory. |
| Highly Available, Seldom Consistent | Peter Bailis | 2012 to 2015 | blog | http://www.bailis.org/blog/ | free full text online (legal) | details confirmed on official page | isolation levels, HATs, linearizability versus serializability, coordination avoidance | senior | Dormant since 2015 but still up. |
| All Things Distributed | Werner Vogels | 2007 onward | blog | https://www.allthingsdistributed.com/ | free full text online (legal) | details confirmed on official page | eventual consistency, Dynamo, operational lessons | intermediate | Two article pages fetched; the home page was not. |
| The System Design Primer | Donne Martin | living repo | blog | https://github.com/donnemartin/system-design-primer | free full text online (legal) | details confirmed on official page | topic index, interview prep, trade-off summaries, further-reading links | beginner | About 381k stars on the day of the survey. Licence and last-commit date not read. Use as an index, not as an authority. |
| High Scalability | not named on site (Todd Hoff, from memory) | newest post seen: 9 May 2024 | blog | https://highscalability.com/ | free full text online (legal) | details confirmed on official page | real-world architecture write-ups, link roundups | beginner to intermediate | Appears largely dormant; recent items include reposts and sponsored posts. |
| Papers We Love | community | active | blog | https://paperswelove.org/ | free video | details confirmed on official page | paper repository, recorded paper talks | intermediate to senior | Good for finding a talk that explains a paper. |
| InfoQ presentations (QCon recordings) | InfoQ / C4Media | active | blog | https://www.infoq.com/presentations/ | free transcript | details confirmed on official page | practitioner architecture talks, case studies | intermediate | Site states it offers videos with transcripts; coverage varies by talk (the two older talk pages above showed no transcript). |
| SREcon | USENIX | twice yearly; SREcon27 Americas is 12 to 14 Apr 2027 | blog | https://www.usenix.org/srecon | free video | details confirmed on official page | reliability practice, incident stories, operations at scale | intermediate to senior | The page itself does not state the open-access policy; USENIX paper pages state proceedings are free once an event begins. Video availability per talk not checked. |
| Strange Loop (archive) | Strange Loop conference | 2009 to 2023, ended | blog | https://www.thestrangeloop.com/ | free video | details confirmed on official page | broad systems and language talks | intermediate | Videos archived at https://www.youtube.com/c/strangeloopconf (link from the official site, not fetched). |

## Channels (beginner-friendly watch options)

Reliability notes in this table are my judgement from model memory unless the Notes
column cites something fetched. None of these channels' videos were watched for this survey.
They are watch options for readers, not citable authorities: every factual claim taken
from them should be checked against a primary source above.

| Title | Author | Year / edition | Type | Canonical URL confirmed | Availability | Verification | Strongest on | Level | Notes on reliability |
|---|---|---|---|---|---|---|---|---|---|
| ByteByteGo | Alex Xu, Sahn Lam | active | channel | https://www.youtube.com/@ByteByteGo | free video | details confirmed on official page | short animated explainers, component overviews | beginner | Channel name confirmed. Polished and short; simplifies heavily and rarely gives failure modes or sources. bytebytego.com sells courses. |
| Hello Interview | Optick Labs Inc.; "FAANG hiring managers and staff engineers" (no names on page) | active | channel | https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction | partly free (sample chapter) | details confirmed on official page | interview delivery framework, worked problem breakdowns, core concepts | beginner to intermediate | Written course fetched: core articles and some breakdowns free, many locked behind Premium. YouTube channel not fetched. Interview-shaped, so it optimises for a 45-minute answer. |
| Arpit Bhayani ("Asli Engineering") | Arpit Bhayani | active | channel | https://arpitbhayani.me/ | free video | details confirmed on official page | database internals, paper walkthroughs, real outage dissections | intermediate | Site states 250+ videos and 210k+ subscribers and links youtube.com/c/ArpitBhayani. The "Asli Engineering" name did not appear on the fetched page. Sells masterclasses. |
| Hussein Nasser | Hussein Nasser | active | channel | https://www.husseinnasser.com/ | free video | details confirmed on official page | protocols, proxies, PostgreSQL, backend fundamentals | beginner to intermediate | Site and YouTube page (https://www.youtube.com/@hnasr) both fetched. Long, conversational, opinionated; strong on networking and databases, less structured. Sells courses. |
| Gaurav Sen | Gaurav Sen | active | channel | https://www.youtube.com/@gkcs | free video | details confirmed on official page | classic interview designs, basic building blocks | beginner | Only the channel name was confirmed. Older videos are widely used introductions; depth is limited. |
| Jordan has no life | "Jordan" (ex-Google per his Substack) | active | channel | https://www.youtube.com/@jordanhasnolife5163 | free video | confirmed via secondary page | DDIA-style concept series, interview problems | intermediate | YouTube page title matched; description from an aggregator and his Substack. Community opinion found in search was mixed. |
| System Design Fight Club | host not identified | active | channel | https://www.youtube.com/@SDFC | free video | confirmed via secondary page | long-form interview problem walkthroughs | intermediate | YouTube page title matched; nothing else confirmed. One forum post called it shallow, another preferred it to Alex Xu. Treat as unverified. |

## (a) The 12 sources that carry most of the weight

1. **Designing Data-Intensive Applications, 2nd ed. (Kleppmann and Riccomini, 2026).** The single broadest treatment of data-system trade-offs, and now current; most data pages will lean on it.
2. **Google SRE book and Workbook (free).** The reference for SLOs, overload, cascading failure and operational practice, and legally linkable chapter by chapter.
3. **The Amazon Builders' Library (free).** Short, decision-shaped articles on timeouts, retries, idempotency, load shedding and isolation that map almost one to one onto handbook pages.
4. **Release It! 2nd ed. (Nygard).** The standard vocabulary for stability patterns and anti-patterns; the "how it fails" section of many pages starts here.
5. **Kleppmann's Cambridge distributed systems lectures and notes (free).** The best free, beginner-reachable path into clocks, replication and consensus, with a matching written text.
6. **Dynamo (2007) with the DynamoDB paper (2022).** Together they show a design and what fifteen years of operating it changed, which is exactly the trade-off story the handbook wants.
7. **Raft (Ongaro and Ousterhout).** The consensus paper a reader with basics can actually follow; supports every leader-election and replicated-log page.
8. **The Tail at Scale (Dean and Barroso) with Gil Tene's "How NOT to Measure Latency".** The pair that makes latency pages honest: why tails dominate and how measurement goes wrong.
9. **Metastable Failures in Distributed Systems, with Marc Brooker's blog.** The modern account of overload and retry storms, and the most active practitioner writing on it.
10. **Scaling Memcache at Facebook.** The most concrete public source on caching decisions at scale, including the failure cases.
11. **Jepsen analyses.** The corrective for vendor consistency claims; needed whenever a page names a specific database's guarantees.
12. **Azure Cloud Design Patterns and Patterns of Distributed Systems catalogue (free).** Stable, linkable names and definitions for patterns, useful as the "read more" target for beginners.

Close runners-up: Database Internals (storage engines), Software Architecture: The Hard
Parts (service-boundary trade-offs), Helland's two papers (life without distributed
transactions), MIT 6.5840 (depth for seniors).

## (b) Gaps: topics where good sources are thin

- **Rough numbers.** Capacity and latency figures that are current and attributable are scarce. Most "numbers every engineer should know" lists are old or unsourced. Hello Interview's "Numbers to Know" is paywalled. Every number on a page will need its own primary citation or an explicit "order of magnitude, unverified" mark.
- **Cost as a design input.** Beyond Vogels's "Frugal Architect" keynote there is little rigorous, vendor-neutral material on cost trade-offs.
- **Multi-tenancy and noisy neighbours.** Covered in scattered Builders' Library articles (fairness, shuffle sharding) but no book-length treatment in this list.
- **Search and ranking systems, and real-time/geo systems.** Mostly interview-style walkthroughs; few primary sources here.
- **Schema and data migrations, backfills, online changes.** Practice lives in company engineering blogs, not in the canon above.
- **API design and evolution (versioning, pagination, idempotency keys).** Thin in this list; needs company API guides (not surveyed).
- **Authentication and authorisation design.** Zanzibar and the Google security book cover parts; a beginner-level source is missing.
- **Observability design decisions.** Gregg covers performance analysis; SRE covers alerting; nothing here is a clear decision guide for metrics versus logs versus traces.
- **Small-scale and "you do not need this yet" guidance.** The canon is biased towards hyperscale. Advice for a system with one database and a few thousand users is under-represented.
- **AI/ML serving and vector search.** Only touched by the 2nd edition of Burns and the new DDIA; not surveyed further.
- **Transcripts.** Few talks have official transcripts (Kleppmann's is the exception), so talk-based claims will mostly need watching the video or finding a written companion.

## (c) Could not verify, or details conflicted

**Editions and dates**

- **DDIA 2nd edition**: exists and is on sale. Authors Kleppmann and Riccomini. The author's page says March 2026; search listings of O'Reilly say February 2026; retailers list 3, 24 and 31 March 2026. Page counts vary from 600 to 670. The old site dataintensive.net has not been updated and still describes the 1st edition with a single author.
- **Site Reliability Engineering "2nd Edition"**: sre.google/books lists it with six editors (adding Christof Leng and David Huska) and only a purchase link. I did not confirm its publication date or whether it is released or pre-order. The original edition remains free online. The owner should decide which edition pages cite.
- **System Design Interview vol. 1**: two different 2020 ISBNs circulate (9798664653403 for the "Second Edition", 9798645383572 for an earlier printing). Publisher is given as "Independently published" by some listings and "Byte Code LLC" by others. No official page naming the book was fetched.
- **Kafka: The Definitive Guide**: the 2nd edition's authors are Shapira, Palino, Sivaram and Petty; a WorldCat record also lists Narkhede. Confluent's free-download page names the 1st-edition authors and no edition, so which edition the free download is was not established.
- **Release It! 2nd ed.**: the publisher page's "Edition" field reads 1 while the title says Second Edition; this looks like a printing counter.
- **Fundamentals of Software Architecture**: 2nd edition (Mar 2025) confirmed only via search listing; the companion site shows a "2e" cover image but states no edition.
- **The Art of Scalability 2nd ed.**: release dates of 23 May, 3 June and 25 June 2015 appear across listings.
- **Understanding Distributed Systems**: official site rendered without details; the Leanpub listing is retired. Current sale channel not established.
- **Life beyond Distributed Transactions**: the ACM Queue revision's exact issue date was not read (403); "2016" comes from a search summary and should be rechecked. The same summary noted that "Immutability Changes Everything" was republished in CACM in January 2016.
- **Years marked "from memory"** in the tables (SRE 2016, Workbook 2018, BSRS 2020, Database Internals 2019, Building Microservices 2e 2021, Monolith to Microservices 2019, EIP 2003, APOSD 1st ed. 2018, DDIA 1st ed. 2017, AOSA volumes, Streaming Systems 2018, "The Log" 2013) were not shown on the pages fetched.

**Attribution**

- **Fallacies of distributed computing**: no primary paper exists. Wikipedia and an O'Reilly-linked page disagree on a contributor's name (Dave Lyon versus Tom Lyon), and versions of the list differ on fallacy wording. Notably, Microsoft's patterns page now lists a modified set of eight. Cite as folklore with attribution to Deutsch, not as a paper.
- **Ines Sombra's talk** was given at Strange Loop 2015, not RICON as assumed.
- **Gil Tene's talk**: the InfoQ recording is tagged QCon San Francisco 2015 and dated March 2016. The commonly linked Strange Loop recording was not checked.
- **MIT 6.5840**: lecturer names are not on the fetched pages (only initials). "Robert Morris" comes from the brief and memory.
- **High Scalability**: no owner named on the site.
- **Hello Interview, System Design Fight Club**: no individual authors identified.
- **"Asli Engineering"**: this name did not appear on Arpit Bhayani's site as fetched.

**Failed fetches (nothing read from these)**

- All `oreilly.com` library pages (403): Hard Parts, Fundamentals 2e, Kafka 2e, Streaming Systems.
- `queue.acm.org/detail.cfm?id=3025012` and `dl.acm.org` (403).
- `streamingsystems.net` (connection refused); `architecturethehardparts.com` (certificate mismatch).
- `15445.courses.cs.cmu.edu`, `15445.courses.cs.cmu.edu/fall2025/`, `db.cs.cmu.edu/courses/` (timeouts).
- `nil.csail.mit.edu/6.824/2020/schedule.html` (connection refused), so the 2020 lecture videos are unverified.
- `www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf` (timeout); its URL is confirmed only by Kleppmann's blog post.
- Microsoft Research URL for the Kafka paper (404); LinkedIn Engineering URL for "The Log" (404).
- All YouTube channel and playlist pages returned titles only.

**Not checked at all**

- Whether any individual YouTube video is still up, its length, or whether captions exist.
- Free-access status of CACM articles on acm.org (The Tail at Scale; Time, Clocks).
- Prices. "paid" means a purchase link or retailer listing was seen, not that a price was read.
- Reliability of the channels beyond what the Notes column says; those judgements are from memory and should be re-made by whoever actually watches the videos.
