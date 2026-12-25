# Research notes: "How do machines agree on one answer?" (written sources)

Researcher pass over written sources for step 20 of the path, the last building block (slug
`agreement`): papers, official documentation, lecture notes and one free official book chapter.
Talks, slides and first-party incident reports are in the companion file
`talks-and-incidents.md`; its IDs (T-rows, I-rows) are used here for cross-reference. Date of
access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. Two web searches were used only to
find incident candidates; nothing is cited from a search digest. Where only part of a document was
read the level is `partial read` and the row says which part. Figures and diagrams did not survive
text extraction: nothing that lives only in a picture is cited (this matters for the Raft paper's
Figures 8 and 16 and the ZooKeeper paper's throughput graphs, where only the captions and the
prose about them were read).

**Robots files.** The robots file of every host was read before fetching from it.

- No robots file (the address answers not-found): `raft.github.io`, `fpaxos.github.io`,
  `lamport.azurewebsites.net`, `static.googleusercontent.com` (the host that Google's old research
  address redirects to), `api.repository.cam.ac.uk`.
- A file with no rule against AI clients and no rule against the paths used:
  `www.usenix.org` (asks for a crawl delay of 10 seconds; two files were fetched, well apart),
  `groups.csail.mit.edu`, `research.google`, `zookeeper.apache.org`, `etcd.io` (one line, no
  rules), `developer.hashicorp.com`, `sre.google`, `www.cl.cam.ac.uk`, `www.microsoft.com` (allows
  the uploads folder used), `arxiv.org` (allows the abstract and PDF paths for everyone),
  `jepsen.io` (disallows one folder, not requested).
- `storage.googleapis.com`: the robots address answers with a not-found error document. The one
  file fetched there is the PDF that Google Research's own publication page for the Chubby paper
  links to.
- No host used in this file refused. Two fetches failed for other reasons and are logged (X1, X2).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[verified earlier: <file>]`: verified by the researcher of a published page and recorded in that
  page's research folder; not re-opened by me. Reused; the fact checker should treat it as that
  folder's claim.
- `[unverified: memory]`: from model memory, not checked.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact checker
can find the passage. They are **for checking, not for the page**.

Vocabulary: the sources say server, node, replica, member, process, acceptor. These notes say
"machine" or "member". "Majority" and "quorum" are used as the sources use them; for the page, the
replication page already taught "quorum", and here a quorum is a majority unless stated.

**What this page must not repeat or decide.** `unreliable-networks` taught lost, late and
duplicated messages, the unknowable outcome and a careful statement of the impossibility result.
`replication` taught leader and followers, logs, failover, quorum overlap for reads and writes and
fencing. `time-and-order` taught that clocks cannot order events safely. When to rely on consensus
is for the later pages `consensus`, `distributed-locks` and `cross-service-transactions`: no
decisions here.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W18 (eighteen). Reused without re-opening: R1, R2.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | In Search of an Understandable Consensus Algorithm (Extended Version) | Diego Ongaro, John Ousterhout (Stanford) | Tech report dated 20 May 2014; the shorter version is USENIX ATC 2014 | https://raft.github.io/raft.pdf (the authors' project site; 18 pages) | 1 | `partial read` | In full: abstract, sections 1, 2, 3, 4, 5 (5.1 to 5.6, including the Figure 2 summary box, the Figure 3 property list and the captions of Figures 4 to 9), the start of 6 (why switching configurations directly is unsafe; the disruptive-server paragraph), 8 (client interaction), 9.1 to 9.3 and the caption of Figure 16, the part of 10 on Paxos, Viewstamped Replication and ZooKeeper. Not read: 7 (log compaction) and most of 6. Figures seen only as captions. |
| W2 | The Raft Consensus Algorithm (project home page) | Raft project (Ongaro and others) | page as served 2026-12-24, undated | https://raft.github.io/ | 1 | `partial read` | "What is Raft?", "Hold on, what is consensus?", the publications list and the talks list. The implementations table was not read. |
| W3 | Paxos Made Simple | Leslie Lamport | 1 November 2001 (ACM SIGACT News 32(4)) | https://lamport.azurewebsites.net/pubs/paxos-simple.pdf (the author's own site; 14 pages) | 1 | `partial read` | Sections 1 and 2 in full (the problem, choosing a value, learning a value, progress, the implementation) and the first two paragraphs of section 3. The rest of section 3 (the state machine) was not read. |
| W4 | Impossibility of Distributed Consensus with One Faulty Process (JACM 32(2)) | Michael Fischer, Nancy Lynch, Michael Paterson | April 1985 | https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf (Lynch's research group at MIT; 9 pages) | 1 | `partial read` | Abstract, the whole introduction, the paragraph of section 2 that defines "partially correct", "admissible run" and "totally correct in spite of one fault", the statement of Theorem 2, and the conclusion. The proof (sections 3 and 4) was not read. The scan's text extraction drops some spaces. Same copy the `unreliable-networks` page cites; this pass read more of it. |
| W5 | Paxos Made Live: An Engineering Perspective | Tushar Chandra, Robert Griesemer, Joshua Redstone (Google) | 26 June 2007 (a minor revision of the PODC 2007 paper) | https://research.google/pubs/paxos-made-live-an-engineering-perspective-2006-invited-talk/ (abstract page); PDF read at Google's older research address, research.google.com/archive/paxos_made_live.pdf, which redirects to Google's static file host (16 pages) | 1 | `partial read` | Sections 1 to 4 in full, 5.1 to 5.4 and the start of 5.5, the end of 6 (testing), all of 7 (unexpected failures) and the first paragraph of 8. Not read: the rest of 5.5, 5.6, most of 6, the measurements table, 9 and 10. The current publication page shows the abstract and no PDF link. |
| W6 | The Chubby lock service for loosely-coupled distributed systems (OSDI '06) | Mike Burrows (Google) | 2006 | https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/ and the PDF that page links (16 pages) | 1 | `partial read` | Abstract, section 1, 2.1 (rationale), the first half of 2.2 (system structure), 2.4 (locks and sequencers), and in 4.1 the paragraphs on outages and data loss. Not read: 2.3, 2.5 to 2.12 except passages found by searching for fail-over and lease, section 3, the rest of 4. |
| W7 | ZooKeeper: Wait-free coordination for Internet-scale systems (USENIX ATC '10) | Patrick Hunt, Mahadev Konar, Flavio Junqueira, Benjamin Reed (Yahoo!) | 2010 | https://www.usenix.org/legacy/event/atc10/tech/full_papers/Hunt.pdf (USENIX open access; 14 pages) | 1 | `partial read` | Abstract, section 1, the liveness and durability paragraph under "ZooKeeper guarantees", the examples of primitives for configuration, group membership and simple locks, the opening of the implementation section and 4.2 (atomic broadcast), and in the evaluation section the set-up paragraph, the paragraph on Figure 5 and the failure experiment (Figure 8) prose. Graphs not seen. Section numbers other than 4.2 were not clear in the extracted text, so sections are named. |
| W8 | ZooKeeper Administrator's Guide | Apache ZooKeeper project | documentation for release 3.9.4 (page header "ZooKeeper 3.9 Documentation") | https://zookeeper.apache.org/doc/r3.9.4/zookeeperAdmin.html | 1 | `partial read` | "Clustered (Multi-Server) Setup" opening, "Designing a ZooKeeper Deployment" with "Cross Machine Requirements", the notes on the transaction log device and on swapping, the definition of `tickTime`. The rest of this long page was not read. The site's home page links a newer 3.10.0 documentation tree, which was not opened. |
| W9 | etcd documentation: "Frequently asked questions" | etcd project | docs for v3.6; page footer "Last modified December 5, 2024" | https://etcd.io/docs/v3.6/faq/ | 1 | `full text read` | The whole FAQ. The site's version menu lists v3.7 and v3.8 trees, which were not opened. |
| W10 | etcd documentation: "Tuning" | etcd project | docs for v3.6; footer "Last modified February 28, 2022" | https://etcd.io/docs/v3.6/tuning/ | 1 | `full text read` | The whole page: time parameters, snapshots, disk, network, CPU. |
| W11 | etcd documentation: "Failure modes", "Hardware recommendations", "Configuration options" | etcd project | docs for v3.6; footers "Last modified February 20, 2023" (failure modes) and "December 5, 2024" (hardware) | https://etcd.io/docs/v3.6/op-guide/failures/ ; https://etcd.io/docs/v3.6/op-guide/hardware/ ; https://etcd.io/docs/v3.6/op-guide/configuration/ | 1 | `partial read` | Failure modes: the sections on leader failure, majority failure, network partition and bootstrapping (the opening sections on follower failures were not read). Hardware: the "Disks" section and one sentence on networks. Configuration: only the lines for `--heartbeat-interval`, `--election-timeout`, `--pre-vote` and the strict reconfiguration check. |
| W12 | Consul documentation: "Consensus" | HashiCorp | page as served 2026-12-24; version menu shows v1.22.x as the newest listed | https://developer.hashicorp.com/consul/docs/architecture/consensus (redirects to .../consul/docs/concept/consensus) | 1 | `full text read` | The whole page, including the table of quorum sizes. The page it links for more ("quorum size") was not opened. |
| W13 | Site Reliability Engineering, chapter 23 "Managing Critical State: Distributed Consensus for Reliability" | Laura Nolan, ed. Tim Harvey (Google; O'Reilly) | 2016 book; free official copy | https://sre.google/sre-book/managing-critical-state/ | 1 | `partial read` | Read this session, beyond what `replication` read: "How Distributed Consensus Works", "Paxos Overview", "System Architecture Patterns" through the locking paragraph, the opening of "Distributed Consensus Performance", "Performance and Network Latency", "Stable Leaders", "Batching", "Disk Access", and "Number of Replicas". Not read: the Multi-Paxos message flow, read scaling, quorum leases, Fast Paxos, location of replicas, capacity, quorum composition, monitoring. Figures not seen. |
| W14 | Consensus on Transaction Commit (MSR-TR-2003-96; later ACM TODS) | Jim Gray, Leslie Lamport (Microsoft Research) | 1 January 2004, revised 19 April 2004 and 8 September 2005 | https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-2003-96.pdf (the authors' employer; 37 pages) | 1 | `partial read` | Abstract, sections 1, 2 and 3 in full (the commit problem, two-phase commit, its cost, its problem) and the first paragraphs of 4.1. Paxos Commit itself (4.2 onward) and the appendix were not read. |
| W15 | Distributed Systems lecture notes (University of Cambridge, 2021/22) | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf (the author's department at the time; 91 pages) | 2 | `partial read` | Read this session: the opening of chapter 6, all of 6.1 (slides 105 to 110), the first page of 6.2 (slide 111 and the paragraph on slide 112), and in 7.1 slides 122 to 125 with their text and the first paragraphs on fault-tolerant two-phase commit. The Raft pseudocode walk-through (slides 112 to 121) was not read. Earlier pages read other chapters of the same file. |
| W16 | Flexible Paxos: Quorum intersection revisited (preprint), and the authors' project page | Heidi Howard, Dahlia Malkhi, Alexander Spiegelman | preprint dated 24 August 2016 | Project page https://fpaxos.github.io/ ; the paper at the address that page links, https://arxiv.org/pdf/1608.06696v1.pdf | 1 | `partial read` | The project page's opening paragraph and lists; the paper's abstract and the first page and a half of the introduction. The algorithm, proof and evaluation were not read. |
| W17 | Paxos vs Raft: Have we reached consensus on distributed consensus? (PaPoC '20) | Heidi Howard, Richard Mortier (Cambridge) | preprint v2, 27 April 2020 | https://arxiv.org/pdf/2004.05074 (the authors' own deposit; 8 pages) | 1 | `partial read` | Abstract, the first column of the introduction, the first paragraph of section 4 and the closing sentence of the conclusion. The two algorithm descriptions were not read. |
| W18 | Site Reliability Engineering, chapter 4 "Service Level Objectives", sidebar "The Global Chubby Planned Outage" | Marc Alvidrez (sidebar); chapter by Chris Jones, John Wilkes and Niall Murphy with Cody Smith (Google; O'Reilly) | 2016 book | https://sre.google/sre-book/service-level-objectives/ | 1 | `partial read` | Only the sidebar and the sentence that points to it. Used in the talks file (I5). |
| R1 | Jepsen analysis: MongoDB 3.4.0-rc3 | Kyle Kingsbury (Jepsen) | 7 February 2017 | https://jepsen.io/analyses/mongodb-3-4-0-rc3 | 1 | reused: `partial read` by the `replication` researcher (its S19) | Not re-opened. Used for one point: ordering by an election counter (term) before anything else, and what went wrong without it. |
| R2 | Notes on Data Base Operating Systems | Jim Gray | 1978 | https://jimgray.azurewebsites.net/papers/dbos.pdf | 1 | reused: `partial read` by the `unreliable-networks` researcher (its S4) | Not re-opened. Only as the origin of two-phase commit; W14 and W15 carry the claims. |
| X1 | Raft Refloated: Do We Have Consensus? (ACM SIGOPS OSR, January 2015) | Heidi Howard, Malte Schwarzkopf, Anil Madhavapeddy, Jon Crowcroft | 2015 | The link on the Raft project page (a University of Cambridge repository address) | 1 | `could not access` | The repository answered with a server error (500). A co-author's copy on the department site answered 403, a refusal. Neither was retried and no other copy was sought. Supports no claim. |
| X2 | "Elastic Cloud Outage: Root Cause and Impact Analysis" (a ZooKeeper quorum loss, April 2016) | Elastic | 2016 | https://www.elastic.co/blog/elastic-cloud-outage-april-2016 | 1 | `could not access` | The address now redirects to the blog's index page; the article was not served. No archive was tried (the incident is a nice-to-have, and other first-party incidents were read). What a search digest said about it is not used. |
| X3 | Designing Data-Intensive Applications, chapter 9; Database Internals, part II | Martin Kleppmann; Alex Petrov | 2017; 2019 | paid books | 2 | `model memory` | Nothing opened. Supports no claim. |
| X4 | Viewstamped Replication; the Zab paper; Ongaro's dissertation; Chandra and Toueg on failure detectors; Dwork, Lynch and Stockmeyer on partial synchrony | various | various | not fetched | 1 | `model memory` | Not opened this session. Named in W1, W4, W13 or W15 as references only. Support no claim. |

Addresses tried and not found, for the record: a guessed address for the Gray and Lamport paper on
Lamport's site (404; the Microsoft Research copy was then read), the "current" alias of the
ZooKeeper admin guide (404; the 3.9.4 path was read).

---

## 2. Findings

### 2.1 What must be agreed, and why it is hard

1. **The thing agreed is one value, and in practice one log.** Lamport states the single-value
   problem: processes propose values and the algorithm ensures a single one of them is chosen
   (W3, 2.1). Practical systems agree on a sequence: each machine stores a log of commands, its
   state machine executes them in order, and because the state machines are deterministic each
   computes the same state (W1, section 2). `[verified: read in source]` The Raft site's wording of
   the goal: if any machine applies a command as the nth, no other machine ever applies a different
   nth command (W2). `[verified: read in source]`
2. **One leader, one order, one decision to commit are the same problem.** Kleppmann: agreeing on
   a value and delivering messages to everyone in the same order (total order broadcast) are
   formally equivalent, each can be built from the other (W15, 6.1, citing Chandra and Toueg).
   The SRE chapter: leader election "is an equivalent problem to distributed consensus", and group
   membership, locking and leasing, and reliable queuing are versions of it (W13).
   `[verified: read in source]` Fischer, Lynch and Paterson open with transaction commit as a
   well-known form of the agreement problem (W4). `[verified: read in source]`
3. **Why one leader is not enough on its own.** A single fixed leader ordering all changes is a
   single point of failure; replacing it by hand takes minutes at best; replacing it automatically
   is what consensus algorithms do (W15, opening of chapter 6). `[verified: read in source]`
   A single acceptor of proposals fails the same way: its failure "makes any further progress
   impossible" (W3, 2.2). `[verified: read in source]`
4. **The fault model.** Lamport's: agents run at arbitrary speed, may stop and restart; messages
   may take arbitrarily long, be duplicated or lost, but are not corrupted. Because every agent
   may fail after a value is chosen and then restart, something must be remembered across a
   restart (W3, 2.1). Raft's: safety under "network delays, partitions, and packet loss,
   duplication, and reordering"; machines fail by stopping and may recover from stable storage
   (W1, section 2). `[verified: read in source]` Neither covers machines that lie (Byzantine
   faults); the SRE chapter says those are costlier to handle and met less often (W13).
   `[verified: read in source]`
5. **Why timeouts make it hard.** A timeout-based detector may suspect a working leader, for
   instance after a spike in network delay, so two machines can each believe they lead at the same
   moment (W15, slide 109). Paxos Made Live says the same of Paxos: several replicas may
   simultaneously believe they are the coordinator (W5, 4.1). `[verified: read in source]` This is
   the direct continuation of the `unreliable-networks` page: slow and dead look the same.

### 2.2 What "agreement" promises, precisely

6. **Safety, in Lamport's words (W3, 2.1):** only a value that was proposed may be chosen; only a
   single value is chosen; a process never learns a value was chosen unless it was.
   `[verified: read in source]`
   **Quote for checking:** "Only a value that has been proposed may be chosen" (W3).
7. **The same three in Kleppmann's notes (W15, 6.1):** the decided value is one of the proposed
   values; all nodes decide the same value (faulty nodes may decide nothing); the decision is
   final. `[verified: read in source]` The Raft site adds the plain version of finality: once a
   decision is reached, "that decision is final" (W2). `[verified: read in source]`
8. **Liveness is conditional, and the sources say so.** Lamport declines to state precise
   liveness requirements; the goal is that some proposed value is eventually chosen (W3, 2.1).
   Paxos Made Live: if eventually a majority run long enough without crashing and there are no
   failures, all running replicas agree on a submitted value (W5, 4.1). Raft: fully functional "as
   long as any majority of the servers are operational and can communicate with each other and
   with clients" (W1, section 2). Gray and Lamport: a value is eventually chosen if a large enough
   part of the network is nonfaulty for long enough (W14, 4.1). `[verified: read in source]`
   The page's sentence "eventually something is decided if enough machines are up and can talk"
   is supported by these four.
9. **Safety never depends on timing; progress does.** Raft: faulty clocks and extreme delays "can,
   at worst, cause availability problems" (W1, section 2); safety "must not depend on timing"
   (W1, 5.6). Lamport: safety holds "regardless of the success or failure of the election" (W3,
   2.4). Chubby paper: Paxos keeps safety without timing assumptions, "but clocks must be
   introduced to ensure liveness" (W6, section 1). Kleppmann: only liveness depends on clocks
   (W15, slide 107). `[verified: read in source]`
10. **Raft's own list of guarantees (W1, Figure 3),** each true at all times: at most one leader
    per term; a leader only appends to its own log; two logs with an entry of the same index and
    term are identical up to that entry; an entry committed in one term is in the log of every
    later leader; if one machine has applied an entry at an index, no machine applies a different
    entry there. `[verified: read in source]`

### 2.3 Why a majority is the trick

11. **Any two majorities share a member.** Lamport: "any two majorities have at least one acceptor
    in common", so if each acceptor accepts at most one value, at most one value can be chosen by a
    majority (W3, 2.2). The SRE chapter repeats it: "any two majorities will overlap in at least
    one node" (W13). `[verified: read in source]`
12. **The same overlap, used for elections.** Each machine votes at most once per term and a
    candidate needs votes from a majority of the full group, so at most one candidate can win a
    term (W1, 5.2; W15, slide 108, whose picture shows the second candidate blocked because one
    member has already voted). `[verified: read in source]`
13. **The arithmetic, as the documentation prints it.** etcd: for n members the quorum is
    (n/2)+1, with a table (W9); Consul: the same formula and a table (W12); ZooKeeper's paper:
    with 2f + 1 servers it tolerates f failures (W7, 4.2); the SRE chapter: 2f + 1 replicas
    tolerate f failures, 3f + 1 if replicas may lie (W13). `[verified: read in source]`

    | Members | Majority | Failures survived | Source rows |
    |---|---|---|---|
    | 1 | 1 | 0 | W9, W12 |
    | 2 | 2 | 0 | W9, W12 |
    | 3 | 2 | 1 | W9, W12 |
    | 4 | 3 | 1 | W9, W12 |
    | 5 | 3 | 2 | W9, W12 |
    | 6 | 4 | 2 | W9, W12 |
    | 7 | 4 | 3 | W9, W12 |
    | 8 | 5 | 3 | W9, W12 |
    | 9 | 5 | 4 | W9 only |

    Both tables were read as text and agree on every row they share. The formula uses integer
    division; neither page says so in words. `[derived]` for that remark.
14. **Why odd sizes.** Going from an odd size to the next even size raises the majority by one
    without raising the failures survived, and there are more machines that can fail (W9). The
    ZooKeeper guide: four machines survive one failure, as three do; six survive two, as five do,
    while costing extra connections and data transfer (W8). `[verified: read in source]` etcd adds
    a second reason: with an odd number, a partition always leaves a majority side (W9).
    `[verified: read in source]` Caution: that sentence assumes a split into two parts; a
    three-way split of five can leave no majority. `[derived]`
15. **Why not very large.** etcd: no hard limit, but "probably should have no more than seven
    nodes"; write performance suffers because data goes to more machines; it cites Chubby's five
    (W9). Chubby: usually five replicas per cell, three of which must run for the cell to be up
    (W6, 2.1). Raft: five is typical (W1, 5.1). Consul recommends 3 or 5 for production (W12).
    The SRE chapter argues for five over three: with three, one unplanned failure during planned
    maintenance of another stops the system (W13). ZooKeeper's paper measured that more servers
    lower write throughput (W7, evaluation section; the amounts are in a graph and a table not read).
    `[verified: read in source]`
16. **A majority is sufficient, not necessary (for "Going deeper" only).** Lamport notes "an
    obvious generalization of a majority" (W3, 2.2). Flexible Paxos shows the overlap is needed
    only between the leader-election phase and the replication phase, not within each: with 10
    members, 3 may suffice to replicate provided 8 take part in electing a leader (W16).
    `[verified: read in source]` (abstract and introduction only; the proof was not read).

### 2.4 How Raft does it, step by step

17. **Shape.** Elect one leader; the leader alone accepts new log entries, replicates them and
    tells the others when an entry is safe to apply. Three sub-problems: leader election, log
    replication, safety (W1, section 5). `[verified: read in source]`
18. **Terms.** Time is divided into terms numbered with consecutive integers; each begins with an
    election; a term has at most one leader and may have none (a split vote). Each machine stores
    its current term, which only increases. Terms are exchanged in every message; a machine that
    sees a larger term adopts it; a candidate or leader that learns its term is out of date
    "immediately reverts to follower state" (W1, 5.1). Terms "act as a logical clock" that lets
    machines detect stale leaders (W1, 5.1). `[verified: read in source]` This connects to
    `time-and-order` (a counter, not a clock) and to the fencing number on the `replication` page.
19. **What a follower does with a message from an old term.** It rejects it: "If a server receives
    a request with a stale term number, it rejects the request" (W1, 5.1), and both message
    handlers in Figure 2 begin "Reply false if term < currentTerm". The reply carries the
    follower's term so the stale leader can update itself and step down (W1, Figure 2).
    `[verified: read in source]`
    **Quote for checking:** "If a server receives a request with a stale term number, it rejects the request" (W1).
20. **Election.** A follower that hears nothing for an election timeout increments its term,
    becomes a candidate, votes for itself and asks all others for votes. It wins with votes from a
    majority of the full group; each machine gives one vote per term, first come first served;
    the winner sends heartbeats to stop new elections. If it instead hears from a leader whose
    term is at least its own, it returns to follower. If nobody wins, candidates time out and try
    again with a higher term (W1, 5.2). `[verified: read in source]`
21. **Why randomised timeouts.** Without them split votes "could repeat indefinitely". Each
    machine picks its election timeout at random from a fixed interval (the paper's example: 150
    to 300 ms), so usually one times out first, wins and sends heartbeats before the others time
    out (W1, 5.2). `[verified: read in source]`
22. **The vote, the term and the log must be on disk before answering.** Figure 2 lists
    `currentTerm`, `votedFor` and the log as persistent state, "Updated on stable storage before
    responding to RPCs" (W1). Lamport gives the reason for Paxos: an acceptor must remember its
    promises even if it fails and restarts, and records its intended response in stable storage
    before sending it (W3, 2.2 and 2.5). The SRE chapter: without the log on disk a restarted
    member could break a commitment it made (W13, "Disk Access"). `[verified: read in source]`
    This is where the cost in 2.6 comes from.
23. **Appending and committing.** The leader appends the command to its own log, sends it to all
    followers in parallel, and once the entry is stored on a majority it is committed: the leader
    applies it and answers the client. Committing an entry also commits everything before it in
    the leader's log. The leader keeps retrying slow or crashed followers indefinitely. It
    includes the highest committed index in later messages so followers learn what to apply
    (W1, 5.3). `[verified: read in source]`
    **Quote for checking:** "A log entry is committed once the leader that created the entry has replicated it on a majority of the servers" (W1).
24. **How logs are kept identical.** Each append message carries the index and term of the entry
    just before the new ones; a follower that lacks that exact entry refuses. So an accepted
    append proves the follower's log matches the leader's up to that point (an induction from the
    empty log). After a leader change, followers may lack entries or hold extra uncommitted ones;
    the leader walks back to the last matching entry, the follower deletes what follows and takes
    the leader's entries. A leader never deletes or overwrites its own entries (W1, 5.3).
    `[verified: read in source]`
25. **Why a new leader cannot lose a committed entry: the argument in two overlaps.**
    (a) *The voting rule.* A voter refuses its vote if its own log is more up to date than the
    candidate's. "More up to date" compares the last entries: the later term wins; with equal
    terms the longer log wins (W1, 5.4.1). (b) *The overlap.* A committed entry is on a majority;
    a winning candidate got votes from a majority; so at least one voter both holds the entry and
    voted for the winner, and that voter would have refused a candidate whose log lacked it (W1,
    5.4.1 and the proof sketch in 5.4.3, Figure 9 caption). `[verified: read in source]`
    **Quote for checking:** "every committed entry must be present in at least one of those servers" (W1).
    The page can state this as the consequence of 2.3, item 11: two majorities, one shared member.
    I read the full nine-step sketch in 5.4.3; the page needs only the two-step version, and must
    not present it as a complete proof. The paper says the proof was written out and partly
    machine-checked (W1, 9.2). `[verified: read in source]`
26. **The subtlety a careful page should mention in one sentence (or leave to "Going deeper").**
    A leader may not count an entry from an *earlier* term as committed merely because it now sits
    on a majority: such an entry can still be overwritten by a later leader (Figure 8's scenario).
    Raft commits by counting copies only for entries of the leader's current term; earlier entries
    become committed indirectly once a current-term entry is (W1, 5.4.2). `[verified: read in
    source]` Figure 8 itself was not seen, only its caption and the prose. A page that says
    "committed once a majority has stored it" is using the paper's own sentence from 5.3 (item 23),
    which says "the leader that created the entry"; keep those words or the claim is too loose.
27. **A new leader starts by committing an empty entry.** It holds every committed entry but may
    not know which ones are committed until it commits one of its own term, so it commits a blank
    entry at the start of its term (W1, section 8). `[verified: read in source]`
28. **Reads.** A leader answering a read from its own copy could be stale if it has been replaced
    without knowing. Raft has it exchange heartbeats with a majority before answering a read; the
    alternative, a lease, "would rely on timing for safety" (W1, section 8). Chubby takes the
    lease route: the master is promised by a majority that no other master will be elected for a
    few seconds, and serves reads alone while that lease lasts (W6, 2.2). Paxos Made Live adds
    that the master uses a shorter lease timeout than the replicas to allow for clock drift
    (W5, 5.2). `[verified: read in source]` This is a decision for the later pages; the block
    needs one sentence at most.
29. **Clients and duplicates.** If a leader crashes after committing but before answering, the
    client retries and the command could run twice; the remedy is a serial number per command and
    a table of the latest one applied per client (W1, section 8). `[verified: read in source]`
    Same idea as the `idempotency` page.
30. **Changing the members is itself a decision made through the log.** Switching directly from
    the old set to the new is unsafe: machines switch at different moments, so there is a point
    where a majority of the old set and a majority of the new set could each elect a leader for
    the same term (W1, section 6, Figure 10 caption). etcd: membership changes go through quorum,
    and a botched add can make quorum unreachable (W9). `[verified: read in source]`
31. **Paxos, in one paragraph, for comparison.** Two phases. A proposer picks a number n and asks
    a majority to promise not to accept anything numbered lower, and to report the
    highest-numbered proposal they have accepted. With a majority of promises it must propose the
    value of the highest-numbered reported proposal, or its own value if none was reported, and a
    value is chosen when a majority accept (W3, 2.2). The promise plays the role of Raft's term
    check and the "must adopt the reported value" rule plays the role of Raft's voting rule; that
    mapping is mine. `[derived]` Paxos Made Live describes the same thing as ordering successive
    coordinators by number and restricting what each may choose (W5, 4.1), and notes that a stable
    coordinator can skip the first phase for later entries (W5, 4.2). `[verified: read in source]`
32. **How different are Raft and Paxos?** Raft's authors: equivalent to multi-Paxos in result and
    efficiency, different in structure (W1, abstract). Howard and Mortier: the two take a very
    similar approach and differ mainly in leader election; Raft allows only a machine with an
    up-to-date log to lead, Paxos lets any machine lead and then bring its log up to date (W17,
    abstract). ZooKeeper uses its own leader-based protocol, Zab (W7, 4.2). `[verified: read in
    source]` Do not say etcd, Consul or ZooKeeper "use Paxos": etcd and Consul use Raft (W9, W12),
    ZooKeeper uses Zab (W7).

### 2.5 The impossibility result, and how practical systems sidestep it

33. **What the theorem says, in the authors' words.** Abstract: in an asynchronous system, "every
    protocol for this problem has the possibility of nontermination, even with only one faulty
    process". Introduction: "no completely asynchronous consensus protocol can tolerate even a
    single unannounced process death" (W4). `[verified: read in source]`
34. **What the model assumes.** No assumptions about relative speeds of processes or message
    delay; no synchronized clocks, "so algorithms based on time-outs, for example, cannot be
    used"; no way to detect a death. The message system is *reliable*: every message is delivered
    correctly and exactly once, though possibly late and out of order (W4, introduction).
    `[verified: read in source]` So the result is not about lost messages.
35. **What exactly is impossible.** The paper defines a protocol as "partially correct" if no
    reachable state has two decision values and both values are possible, and "totally correct in
    spite of one fault" if in addition every admissible run decides. The main theorem: every
    partially correct protocol has some admissible run that never decides (W4, section 2).
    `[verified: read in source]` In plain words: a protocol that never decides wrongly cannot also
    be *guaranteed* to finish. It does not say such a protocol usually fails to finish, and it
    does not say agreement is impossible. The published `unreliable-networks` page states it this
    way and adds "deterministic"; the fact checker of that page read the sentence in the model
    section that processes act deterministically. I did not re-read that sentence; Kleppmann
    (W15) and Gray and Lamport (W14) both attach "deterministic" to the result.
    `[verified: read in source]` for W14 and W15.
36. **The authors' own reading of what it means for practice.** Conclusion: the results "do not
    show that such problems cannot be 'solved' in practice"; they call for models with more
    realistic timing assumptions, or weaker requirements, for example termination with
    probability 1 (W4, section 5). `[verified: read in source]`
    **Quote for checking:** "These results do not show that such problems cannot be “solved” in practice" (W4).
37. **A second theorem worth one clause.** If no process dies during the run and a strict majority
    are alive at the start, there is a protocol in which all live processes always decide (W4,
    Theorem 2). `[verified: read in source]`
38. **How practical systems sidestep it.** Lamport: the result implies a reliable way of electing
    a proposer "must use either randomness or real time", for example timeouts, and safety holds
    whether or not the election succeeds (W3, 2.4). Chubby: clocks are introduced for liveness
    (W6). Kleppmann: Paxos and Raft assume a *partially synchronous* model and use clocks only for
    timeouts; safety does not depend on timing; a randomised algorithm is the other way round the
    result (W15, slide 107). Raft does both in a small way: timeouts to suspect the leader,
    randomised to break ties (W1, 5.2). `[verified: read in source]`
    **Quote for checking:** "must use either randomness or real time—for example, by using timeouts" (W3).
39. **What the sidestep costs.** Liveness is given up exactly when the timing assumption fails:
    Raft needs broadcast time to be much less than the election timeout, which must be much less
    than the time between machine failures, or it cannot keep a steady leader (W1, 5.6). Lamport
    shows the non-terminating run concretely for Paxos: two proposers each keep outbidding the
    other so nothing is ever chosen (W3, 2.4). `[verified: read in source]` The Cloudflare
    incident (talks file, I2) is that shape in production.
40. **A looser statement to avoid copying.** The SRE chapter says no asynchronous consensus
    algorithm "can guarantee progress in the presence of an unreliable network" (W13). The paper
    assumes a reliable message system and one process that may die (item 34). Follow the paper.
    See 4.1.

### 2.6 What it costs

41. **A round trip to a majority, and a disk write on each, per write.** Raft: in the common case
    a command completes after "a single round of remote procedure calls" to a majority; a minority
    of slow machines need not slow it (W1, section 2); the paper calls this the minimal number of
    messages, a single round trip from the leader to half the group (W1, 9.3). The SRE chapter
    lists what one operation takes: a disk write on the proposer, parallel messages, parallel disk
    writes on the acceptors, the replies (W13, "Disk Access"). etcd: a majority of members "must
    write every request down to disk" (W11, hardware). `[verified: read in source]`
42. **Writes go through the leader.** All state-changing operations go via the leader, which adds
    a network trip for clients far from it, makes the leader's outgoing bandwidth a bottleneck,
    and ties the whole group's speed to the leader's machine (W13, "Stable Leaders"). etcd
    forwards a follower's consensus requests to the leader (W9). `[verified: read in source]`
43. **Slow disks.** etcd: "very sensitive to disk write latency"; a slow disk delays requests and
    can make heartbeats time out and trigger an election; a leader that takes a minute to flush
    its log is "effectively unavailable" even though it can still send heartbeats, and losing
    leadership in that case is intentional (W9, W10, W11). ZooKeeper: put the transaction log on a
    dedicated device; never let the process swap (W8). Paxos Made Live met the same thing from the
    other side: a kernel that could take seconds to flush a small log write just after a large
    snapshot write (W5, section 7). `[verified: read in source]`
44. **Slow or long links.** The majority must answer, so a group spread across data centres pays
    the round trip to the nearest majority on every write; with longer delays etcd's default
    timeouts can cause frequent elections (W9). ZooKeeper's paper: more servers lower broadcast
    throughput (W7). `[verified: read in source]`
45. **No majority, no progress.** Raft site: with more failures than tolerated the group stops
    making progress "but will never return an incorrect result" (W2). etcd: when a majority fails
    the cluster "cannot accept more writes"; during an election it processes no writes; the
    minority side of a partition is unavailable (W11, failure modes). Consul: without a quorum no
    entries can be committed, and recovery typically needs manual intervention (W12).
    `[verified: read in source]`
46. **Losing a majority for good can lose data.** etcd: "permanent quorum loss is catastrophic"
    (W9). SRE chapter: without a quorum a decision seen only by the missing members may have been
    made; forcing a new membership risks data loss (W13). `[verified: read in source]`
47. **Uncommitted writes can vanish at a leader change, committed ones cannot.** etcd: the new
    leader may rewrite uncommitted entries from the old one, some client requests time out, "no
    committed writes are ever lost" (W11). `[verified: read in source]` For the client this is the
    unknown outcome of `unreliable-networks` again: a timed-out write may or may not have been
    committed. `[derived]`
48. **It is hard to build.** Paxos Made Live: a page of pseudo-code became several thousand lines
    of C++; disk corruption, leases, membership and snapshots all needed mechanisms the papers do
    not spell out; and the failures they met in production were mostly not in the algorithm (W5,
    sections 1, 5 and 7). The SRE chapter's advice: use implementations that are proven and
    extensively tested, not ad hoc heartbeats (W13). `[verified: read in source]`

### 2.7 Two-phase commit is a different thing

49. **The problem it solves.** A transaction touching several machines must commit on all or on
    none. It may commit only if every participant is willing (W14, sections 1 and 2).
    `[verified: read in source]`
50. **The protocol in outline.** A coordinator asks every participant to prepare; each that can
    commit records that and answers prepared (in Kleppmann's telling it must have written the
    transaction's changes to disk and it keeps holding its locks); when all have answered, the
    coordinator records the decision and tells everyone to commit; if any refuses or does not
    answer in time, it tells everyone to abort (W14, 3.1; W15, slides 124 and 125).
    `[verified: read in source]`
51. **Why it blocks.** If the coordinator fails after every participant has said prepared, the
    participants "have no way of knowing whether the TM committed or aborted" and must wait for
    its repair (W14, 3.3; TM is the paper's name for the coordinator). Kleppmann: a prepared
    participant cannot decide alone either way without risking a different outcome from the
    others; the algorithm is blocked until the coordinator recovers (W15, slide 125).
    `[verified: read in source]`
    **Quote for checking:** "the failure of the TM can cause the protocol to block until the TM is repaired" (W14).
52. **The difference from consensus, as a table Kleppmann gives (W15, slide 123):** in consensus
    any one proposed value may be decided and crashed members are tolerated while a quorum works;
    in atomic commit every member votes, commit needs all votes, and one no or one crash forces
    abort. `[verified: read in source]` So: consensus needs a majority to say yes to *anything*;
    commit needs *everyone* to say yes to *this*.
53. **How the two combine.** Gray and Lamport: two-phase commit is the special case of their
    Paxos Commit with a single coordinator (F = 0); with 2F + 1 coordinators it makes progress
    while F + 1 work (W14, abstract). Kleppmann sketches a fault-tolerant commit built on total
    order broadcast (W15). `[verified: read in source]` Only the abstract-level claim was read for
    Paxos Commit; the algorithm was not. One sentence on the page at most; the rest belongs to
    `cross-service-transactions`.
54. **Three-phase commit.** Gray and Lamport say they know of no non-blocking commit protocol of
    that family with a complete algorithm proven against a clear condition (W14, 3.3); Kleppmann
    says three-phase commit assumes an unrealistic synchronous model (W15). `[verified: read in
    source]` Mention only if a reader would otherwise ask.

### 2.8 What consensus is used for in practice

55. **Choosing a leader for some other system.** Chubby was built above all for electing a
    primary among equivalent servers: the Google File System uses a Chubby lock to appoint its
    master, Bigtable to elect a master and let clients find it (W6, section 1). Raft's paper:
    large systems with a single leader "typically use a separate replicated state machine to
    manage leader election and store configuration" (W1, section 2). `[verified: read in source]`
56. **Configuration and membership.** ZooKeeper's paper lists configuration, group membership and
    leader election as the common needs, and shows each built from its primitives (W7, introduction
    and "Examples of primitives"). etcd describes itself as a consistent key-value store used as a coordination service
    for small amounts of data that fit in memory (W9). Consul's log holds cluster changes: adding
    nodes, registering services, key-value updates (W12). `[verified: read in source]`
57. **Locks and leases.** Chubby exposes advisory locks; ZooKeeper can implement locks from
    ephemeral entries (W6, W7). Both papers warn in their own way that a lock held across a
    network is weaker than it looks: Chubby adds a "sequencer" (a string naming the lock and its
    generation) that the protected server must check, because a delayed request from a former
    holder can arrive after the lock has moved (W6, 2.4). The SRE chapter: use renewable leases
    with timeouts, not indefinite locks (W13). `[verified: read in source]` The decision belongs to
    `distributed-locks`; the block only names the use.
58. **A replicated log under a database.** Paxos Made Live: a fault-tolerant log at the bottom, a
    replicated database on top of it, Chubby on top of that (W5, section 3). The SRE chapter: in a
    replicated datastore the consensus algorithm is in the critical path of every write, unlike a
    leader-election service where it is not (W13). `[verified: read in source]` Spanner and the
    Raft-based databases the audience note mentions were not opened this session.
    `[unverified: memory]` for any named database beyond those in W13's text.
59. **Why a service and not a library.** Chubby's argument: a client that uses a lock service can
    make progress safely with even one of its own members up, because the service supplies the
    electorate; it also suits programs not written as state machines (W6, 2.1). The SRE chapter
    notes ZooKeeper, Consul and etcd fill this role outside Google (W13).
    `[verified: read in source]`

---

## 3. Numbers

Every number has its source row, version and date. None was read from a chart.

| # | Number | What it measures, and under what conditions | Source |
|---|--------|---------------------------------------------|--------|
| N1 | Majority and failures survived for 1 to 9 members (table in 2.3, item 13) | Arithmetic printed in the etcd v3.6 FAQ (rows 1 to 9) and the Consul consensus page (rows 1 to 8) | W9, W12 |
| N2 | Election timeout example: chosen at random from 150 to 300 ms | The Raft paper's illustrative interval (5.2) and its recommended "conservative" setting (9.3), 2014 | W1 |
| N3 | Broadcast time 0.5 ms to 20 ms depending on storage; election timeout "likely" between 10 ms and 500 ms | Raft paper, 5.6, the authors' estimate for sending to all members and getting replies when each must write to stable storage, 2014 | W1 |
| N4 | With no randomness, elections "consistently took longer than 10 seconds"; with 5 ms of randomness, median downtime 287 ms; with 50 ms, worst case over 1000 trials 513 ms | Raft paper, 9.3: the authors' implementation, a five-machine cluster, broadcast time roughly 15 ms, leader crashed repeatedly, logs of different lengths and a synchronized heartbeat before the crash to provoke split votes; heartbeat interval half the minimum election timeout. Read in the prose; the graph was not seen | W1 |
| N5 | With election timeout 12 to 24 ms: 35 ms on average to elect a leader, longest trial 152 ms | Same experiment as N4. The paper warns that going lower breaks the timing requirement | W1 |
| N6 | etcd defaults: heartbeat interval 100 ms, election timeout 1000 ms; upper limit of election timeout 50000 ms | etcd v3.6 tuning page (footer: last modified 28 February 2022) and the v3.6 configuration flags list | W10, W11 |
| N7 | etcd guidance: heartbeat interval about 0.5 to 1.5 times the round-trip time between members; election timeout at least 10 times the round-trip time (the FAQ says at least 5 times the heartbeat interval) | etcd v3.6 tuning page and FAQ. The two rules are stated on different pages and are not the same rule | W10, W9 |
| N8 | Round-trip examples used by etcd: continental United States 130 ms; United States to Japan 350 to 400 ms | etcd v3.6 tuning page; stated as "reasonable", no measurement given | W10 |
| N9 | etcd disk and apply thresholds: log flush (`wal_fsync_duration_seconds`) 99th percentile under 10 ms; backend commit 99th percentile under 25 ms; applying a request "should normally take fewer than 50 milliseconds"; warning when the average apply exceeds 100 ms | etcd v3.6 FAQ (footer: last modified 5 December 2024). Guidance, not measurements | W9 |
| N10 | etcd disk guidance: "Typically 50 sequential IOPS (e.g., a 7200 RPM disk) is required"; 500 for heavily loaded clusters | etcd v3.6 hardware page | W11 |
| N11 | etcd: "probably should have no more than seven nodes"; storage quota 2 GB by default, 8 GB suggested maximum | etcd v3.6 FAQ | W9 |
| N12 | Consul: "We recommend either 3 or 5 servers for production deployments" | Consul consensus page as served 2026-12-24 | W12 |
| N13 | ZooKeeper: "a minimum of three servers" for a fault-tolerant setup; four machines survive one failure, five survive two, six survive two | ZooKeeper 3.9.4 administrator's guide | W8 |
| N14 | ZooKeeper "takes less than 200ms to elect a new leader" | ZooKeeper paper, evaluation section, 2010: the authors' observation in a failure-injection run on a five-machine service at saturation with 30% writes. The throughput graph was not seen | W7 |
| N15 | Chubby: typically five replicas, three must be running; a new master "will typically be elected in a few seconds"; two recent elections took 6 s and 4 s, with values as high as 30 s seen | Chubby paper, 2.1 and 2.2, 2006, Google's production cells | W6 |
| N16 | Chubby: 61 outages over 700 cell-days in a sample of cells; "Most outages were 15s or less", 52 under 30 s; the other nine: network maintenance (4), suspected network connectivity problems (2), software errors (2), overload (1). Data lost on six occasions in "a few dozen cell-years": database software errors (4), operator error (2) | Chubby paper, 4.1, 2006. A cell counted as up if it had a master willing to serve; maintenance shutdowns of the data centre excluded. This is the paper itself, replacing the second-hand N11 of `unreliable-networks` | W6 |
| N17 | Paxos Made Live: "well over 100 machine years" in production; one rollback lost 15 hours of data, one upgrade lost about 30 minutes; three times a replica's database differed from the others; "under one percent of the Paxos instances run the full Paxos algorithm" in a loaded system | Paxos Made Live, sections 7 and 5.2 footnote, 2007 | W5 |
| N18 | Disk and network magnitudes: a log write "between one and several milliseconds"; if a small random write takes about 10 ms, about 100 consensus operations per second (without batching); round trip within a data centre "on the order of a millisecond", 45 ms typical within the United States, 70 ms New York to London | SRE book chapter 23, 2016. The authors' working figures, not measurements with a method. The 100 per second is their arithmetic, assuming negligible network time | W13 |
| N19 | Two-phase commit, normal case with N participants: 3N − 1 messages and four message delays; 3N − 3 messages and three delays when the coordinator shares a machine with the initiator | Gray and Lamport, 3.2 | W14 |
| N20 | Flexible Paxos example: of 10 members, 3 to replicate provided 8 to elect | Howard, Malkhi and Spiegelman, introduction, 2016 | W16 |
| N21 | Raft user study: 43 students at two universities; 33 answered the Raft quiz better; mean scores 25.7 (Raft) and 20.8 (Paxos) out of 60 | Raft paper, abstract and 9.1. Howard and Mortier later argue the understandability comes largely from presentation (W17) | W1 |

### Derived arithmetic

- For n members a majority is floor(n/2) + 1, and the group keeps working with up to
  floor((n − 1)/2) members down. For n = 3: 2 and 1. For n = 5: 3 and 2. For n = 7: 4 and 3.
  `[derived]`, and it matches N1 row for row.
- Two majorities of n members hold at least 2 × (floor(n/2) + 1) memberships between them, which
  is more than n, so at least one member is in both. `[derived]` (the claim itself is W3 and W13).
- With etcd's defaults (N6) a crashed leader is noticed after about one election timeout, about a
  second, during which the cluster takes no writes (W11 says an election takes "about an election
  timeout"). `[derived]` from N6 and W11. Not a measured failover time: no source read gives one
  for etcd.
- The default election timeout is 10 times the default heartbeat interval (1000 / 100). `[derived]`

---

## 4. Disagreements, open questions, and what could not be verified

### 4.1 Disagreements between sources

1. **How to state the impossibility result.** The paper: a reliable message system, no clocks, one
   process that may die, and the conclusion is the *possibility* of never terminating (W4). The
   SRE chapter states it as no guarantee of progress "in the presence of an unreliable network"
   and as impossibility "in bounded time" (W13). Kleppmann: no deterministic algorithm is
   guaranteed to terminate in an asynchronous crash-stop model (W15). The page should follow W4
   and W15 and the wording already published on `unreliable-networks`.
2. **How many members.** etcd: no more than seven, five is enough in most cases (W9). Consul: 3 or
   5 (W12). The SRE chapter: five, because three cannot survive a failure during maintenance
   (W13). Raft and Chubby: five is typical (W1, W6). ZooKeeper: at least three, odd (W8). These
   agree on the range and differ on the default; the choice belongs to the `consensus` page.
3. **Is Raft simpler than Paxos?** The Raft authors say yes, with a user study (W1, N21). Lamport
   says Paxos "is among the simplest and most obvious of distributed algorithms" (W3). Howard and
   Mortier conclude the two are not significantly different in understandability and credit
   Raft's presentation (W17). The page can say Raft is the one most often taught and implemented
   in the tools the reader has used, without ruling on simplicity.
4. **Election timeout guidance.** The Raft paper recommends 150 to 300 ms (N2); etcd ships 1000 ms
   (N6); Chubby's elections took seconds (N15); ZooKeeper's paper reports under 200 ms (N14).
   These are different systems and different things measured (a configured timeout, an observed
   election, a master lease expiry). Never put them in one sentence as if comparable.
5. **The 5 times and 10 times rules in etcd's own docs** (N7): the FAQ ties the election timeout
   to the heartbeat interval, the tuning page to the round-trip time. Quote one and name the page.
6. **"Odd numbers guarantee a majority side in a partition"** (W9): true for a two-way split only
   (2.3, item 14). The page should not repeat the sentence unqualified.

### 4.2 Not verified, or weak

- The Raft paper's Figure 8 (why earlier-term entries are not committed by counting) and Figure 16
  (election times) were read only as captions and prose. The numbers in N4 and N5 are from prose.
- The FLP proof was not read. Nothing on the page should describe *how* the proof works.
- "Deterministic" as a condition of FLP: read in W14 and W15, and recorded as read in the model
  section by the `unreliable-networks` fact checker; not located by me in the paper's text.
- Paxos Commit (W14, section 4 onward) and the Raft pseudocode in W15 were not read.
- Whether any named production database (CockroachDB, TiDB, Spanner, Kafka's KRaft, MongoDB's
  current protocol) uses Raft or Paxos was not checked against first-party documents this session.
  `[unverified: memory]` The `replication` research (R1) verified that MongoDB's newer protocol
  borrows the term from Raft; nothing more.
- Pre-vote: the etcd v3.6 flag list shows `--pre-vote 'true'` with the description "prevent
  disruption when a node that has been partitioned away rejoins the cluster" (W11). The mechanism
  itself is in Ongaro's dissertation, which was not opened. `[unverified: memory]` for how it
  works. The Raft paper read here describes a related defence only for removed servers (W1,
  section 6).
- Version drift: etcd pages read are the v3.6 tree while the site lists v3.7 and v3.8; the
  ZooKeeper guide read is 3.9.4 while a 3.10.0 tree exists. Defaults could differ in newer trees;
  cite the version read.
- The Consul page carries no date; cite it as served on the access date.

### 4.3 What the fact checker should re-check first

1. Item 26 against W1 section 5.4.2: the page's wording of "committed once a majority has stored
   it" must keep "by the leader that created it" or equivalent.
2. Item 25: that the page's two-step argument matches 5.4.1 and does not claim to be the proof.
3. Items 33 to 38 against W4's introduction and conclusion and W3's section 2.4, and against the
   published wording on `unreliable-networks`.
4. N6 and N7 (etcd defaults and rules) against the v3.6 pages, with the version stated.
5. N4 and N5 against the prose of W1 section 9.3, including the conditions.
6. The table in 2.3 against both W9 and W12.
7. Item 51 against W14 section 3.3.
8. N16 against W6 section 4.1 (the breakdown of the nine longer outages).

---

## 5. Further reading picks

1. **Ongaro and Ousterhout, "In Search of an Understandable Consensus Algorithm (Extended
   Version)"** (W1). 18 pages; sections 5 and 8 are the core, about 8 pages. Written to be
   followed; the one consensus paper this reader can read in an evening. `partial read`.
2. **Kleppmann, lecture notes, chapter 6** (W15). About 12 pages of a free PDF. The gentlest
   written route from "one leader" to terms and quorums, with the system model stated carefully.
   `partial read`.
3. **Lamport, "Paxos Made Simple"** (W3). 14 short pages. Derives the algorithm from the safety
   requirements; section 2 is where "any two majorities share a member" is put to work. Senior.
   `partial read`.
4. **Chandra, Griesemer and Redstone, "Paxos Made Live"** (W5). 16 pages. What it took to turn the
   algorithm into a production system, and the failures that were not in the algorithm. Senior.
   `partial read`.
5. **Burrows, "The Chubby lock service"** (W6). 16 pages. Why a lock service and not a library,
   what leader election looks like to a client, sequencers, and honest outage figures. `partial
   read`.
6. **SRE book, chapter 23** (W13). Free online, a long chapter. Deployment view: how many
   replicas, where, what limits performance. `partial read`.

---

## 6. Could not source

- **Howard and others, "Raft Refloated"** (X1): the repository link on the Raft site returned a
  server error and a co-author's copy refused the request. Not read. Supports no claim. Howard's
  later work was read in part instead (W16, W17).
- **Elastic's April 2016 ZooKeeper quorum-loss report** (X2): the address no longer serves the
  article. Not read; no archive tried.
- **A measured failover or election time for etcd or Consul in production** from a first-party
  document: not found. What exists: etcd's default timeouts (N6), its statement that an election
  takes "about an election timeout" (W11), the Raft paper's laboratory figures (N4, N5),
  ZooKeeper's "less than 200ms" (N14), Chubby's seconds (N15), and one incident's "~10 seconds"
  (talks file, I3). The page must not say "no number exists"; it should say which of these it is
  quoting.
- **A first-party measurement of write latency added by consensus** against the same system
  without it: not found. The SRE chapter gives working magnitudes only (N18).
- **The FLP proof and the exact sentence on determinism in the paper**: not read by me.
- **How pre-vote works**: only the etcd flag's one-line description was read.
- **Which protocol named databases use today**: not checked (see 4.2).
- **Paid books** (X3): `model memory` only; support no claim.
- **Viewstamped Replication, Zab, Ongaro's dissertation, Chandra and Toueg, Dwork and others**
  (X4): not opened.
