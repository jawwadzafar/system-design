FAIL

# Fact check 1: putting-it-live

Two claims are not supported: separate databases, and the title of the Book 1 link. Sources fetched and read on 2026-12-26.

Sources: MP = MDN, Publishing your website. HD = Heroku, Dynos. ZW = Zero to Prod, How software ships.

Verdicts: 10 supported, 4 wording fix, 2 not supported, 0 own inference, 0 could not verify (16).

| # | Claim (where) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | A shop on a laptop is only there while the laptop is awake (opening) | supported | Follows from page 4 | |
| 2 | Deploying: copy to an always-on computer and start it; you rent space from a host | supported | MP "Web hosting is rented file space" | |
| 3 | Some plans are free for small sites | supported with a wording fix | MP: free for "basic static file hosting". An app with a server and database may not be free | "Some plans are free, often with limits" |
| 4 | Upload code or connect the host to where it is stored; it installs and starts it | supported | MP, publishing to your server | |
| 5 | Put passwords and keys in the host's settings, not in the code | supported | Sound practice; ZW: settings differ per environment, code does not | |
| 6 | The database is often a service beside the app | supported | ZW, environments | |
| 7 | Point your name at the host; many hosts give a free name | supported | MP: host gives an address such as a subdomain; you set DNS records | |
| 8 | Some hosts throw away written files on restart, which can happen on its own | supported | HD "Ephemeral Filesystem": discarded on stop or restart, "including automatic restarts" | |
| 9 | Orders in a file there will disappear | supported with a wording fix | HD. A SQLite database is such a file (page 5 recommends it) | Add: "That includes a SQLite database kept there." |
| 10 | "Each copy usually has its own database too. Your test orders stay on the laptop, and real orders are on the host. This is useful. Try changes on your laptop first" | **not supported** | ZW describes how teams should set up environments, not what AI-built apps do. Many use one online database for both (page 4 describes such services). A reader who believes this may delete or change real orders while testing | "The two should each have their own database. Check: some apps use one online database for both, so a test on your laptop changes real orders." |
| 11 | Check customers cannot see each other's orders and keys are not in screen code; later pages cover both | supported with a wording fix | Pages 18 and 19 in books.json. Some keys are meant to be public | "secret keys" |
| 12 | Try it steps 1 to 4 | supported with a wording fix | A restart test can pass on a host that still drops files at the next deploy | Step 4: "Restart the app, then deploy again, and check the order is still there." |
| 13 | Picture 6, alt and caption | supported | Matches the page. Its "Disk: stays when the power goes off" holds only for a lasting disk, which the text warns about | Optional: label it "Disk that keeps your data" |
| 14 | Skip check 6: customers see changes only after you deploy again | supported | ZW path to production | |
| 15 | Go deeper: title "How do you ship a change safely?" | **not supported** | topic-map.json step 57 and the page are titled "How do you ship a change without betting the system?" | Use that exact title |
| 16 | Step 57 is about updating a live app a little at a time, near the end of Book 1 | supported | safe-deploys.md short answer; 57 of 72 | |

## Ledger

Rows are fair. This check read all three sources' text. HD shows "Last updated December 26, 2026".

## Links

All sources return 200. `../decisions/safe-deploys.md` exists; the link text is wrong (row 15).
