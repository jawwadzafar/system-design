---
title: "Deploying the server"
slug: deployment
type: start
stage: one-computer
summary: "To go live, move the code to a server that stays on, give it its settings and database, and point your domain at it."
minutes: 4
status: published
fact_check: pass          # round 4, 2026-12-27, reviews/deployment/fact-check-4.md
comprehension: pass       # round 3, 2026-12-27, reviews/deployment/comprehension-3.md
last_reviewed: 2026-12-27
---

# Deploying the server

**Deploying** means putting your code on a server and starting it, so that clients can use it. A **host** is a company that rents you that server.

![Code goes from your laptop to a Git repository, then to a server at a host, which gets settings, runs the web server and database, and is named by DNS.](../assets/start/picture-6.svg)

## From laptop to live

Hosts differ. A common path:

1. You **push** (upload) the code to an online **Git repository**, such as one on GitHub. It stores your code and its saved history; **Git** is the tool that records that history.
2. The host fetches it and **builds** it: installs the **dependencies** (other people's code that yours needs) and prepares it to run.
3. You give the host your **environment variables**: settings handed to the program from outside the code, such as the database password.
4. The host starts your web server and keeps it running. In this one-server setup, the database goes on the same server, with its tables. Ask your AI for the exact steps for your host.
5. You point your domain at it, with a **DNS record** (the entry that says where a name leads). Your host tells you which record to add.
6. Turn on **HTTPS** (encrypted web traffic). It needs a **certificate**, a file that proves your server may use your name. Many hosts set this up for you.

## Keep secrets out

A **secret** is a password or key that gives access to something. Keep it in environment variables on the server, never in the repository, and never in client code: anyone can read what their browser or phone receives.

## Files can vanish

Some hosts throw away files your app has written whenever the app restarts or you deploy again. A SQLite database is a file. Ask where your database is kept and whether it survives both.

## Two copies

You now have a copy on your laptop and a **production** copy, the one customers use. Changes reach customers only when you deploy. Give each copy its own database, so a test never touches real orders.

## The limits of one server

The app is live on one server. That setup has clear problems:

- **It is a single point of failure**: one part whose failure stops everything. If the server stops, the app stops.
- **The web server and database compete** for the computing power, memory and disk they share.
- **One machine can only grow so far.** You can rent a bigger one, but there is a biggest size.
- **The data is in one place.** If that disk is lost and there is no **backup** (a copy kept elsewhere), the orders are gone.

The next part of this book takes these on: the database moves to its own server, more servers share the work, and the database gets copies. It is not written yet.

## Try it on your app

1. Before you share the link, ask your AI: "Can one customer see another's orders? Is any secret in the client code or the repository?" Fix what it finds.
2. Ask: "Where will my database live, does it survive a restart and a new deploy, and is it backed up?"

## Go deeper

[Book 1, step 57: How do you ship a change without betting the system?](../decisions/safe-deploys.md) is about updating a live system safely.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: Publishing your website](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/Publishing_your_website) | partial read | Hosting, domain names, uploading code |
| [The Twelve-Factor App: Config](https://12factor.net/config) | partial read | Settings and secrets in environment variables |
| [Heroku: Dynos](https://devcenter.heroku.com/articles/dynos) | partial read | One host that discards written files on restart |
| [Zero to Prod: How software ships](https://jawwadzafar.github.io/zero-to-prod/learn/shipping/how-software-ships) | partial read | Repository, build, deploy, production |
| [MDN: Digital certificate](https://developer.mozilla.org/en-US/docs/Glossary/Digital_certificate) | partial read | What a certificate is for |
| [Zero to Prod: What a server is](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/what-a-server-is) | partial read | No secrets in client code |
