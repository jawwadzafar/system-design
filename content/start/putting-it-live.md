---
title: "How do you put it live?"
slug: putting-it-live
type: start
stage: one-computer
summary: "Going live means running your app on a computer that stays on, with a name customers can use, and data that stays put."
minutes: 5
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/putting-it-live/fact-check-3.md
comprehension: pass       # round 3, 2026-12-26, reviews/putting-it-live/comprehension-3.md
last_reviewed: 2026-12-26
---

# How do you put it live?

It is 11 at night. A customer wants a cake for Saturday. Your laptop is shut in your bag.

Can they order? Not yet. Your shop only exists while your laptop is awake.

## Live means: on a computer that stays on

**Putting it live**, or **deploying**, means copying your app to a computer that is always on and reachable from the internet, and starting it there.

You rarely buy that computer. You rent space on one from a company. This is called **hosting**, and the company is a **host**. Some plans are free for small sites, usually with limits; others have a monthly fee.

![The server is now a rented computer that is always on, holding the server program, database and disk; you send new code to it from your laptop.](../assets/start/picture-6.svg)

*New in the picture: everything moves to a rented computer. Your laptop is now only where you make changes.*

## What has to happen

1. **The code goes to the host.** **Code** is the written instructions that make your app. You upload it, or let the host fetch it from a website that stores code, if you use one.
2. **The host installs and starts it.** It fetches the other pieces your code relies on, then runs your server program and keeps it running.
3. **The host gets your secrets.** Your app may need passwords, or **keys**: long secret strings of letters and numbers that let your app use another company's system. Treat a key as secret unless you are told it is public. You type them into the host's settings. Do not write them into the code.
4. **The database gets a lasting home.** Often the host, or another company, runs the database for you and keeps its files safe. The picture shows the simplest case, with everything on one rented computer.
5. **Your name points there.** You set your domain name so the address book gives out the host's address. Many hosts also give you a free name to start with.

## The trap: files that vanish

Your laptop keeps its files. Some hosts do not. On those, any file your app writes is thrown away when the app restarts, and that can happen on its own.

If your orders live in a file there, even a SQLite database file, they will disappear one day. Before you choose a host, ask: "Where will my database live, and does it survive a restart?"

## Two copies of your shop

After you deploy, there are two copies of your app: the one on your laptop and the **live** one that customers use.

Changing the laptop copy changes nothing for customers until you deploy again. Try changes on your laptop first, then send them.

Each copy should also have its own database, so that testing never touches real orders. Check this: some apps use one online database for both, and deleting a "test" order there deletes it for real. Ask your AI: "Do my laptop copy and my live copy use the same database?"

## Before real customers arrive

Ordering cakes means holding people's names and phone numbers. So before you share the link, find out two things. Can one customer see another's orders? Can a stranger find your passwords or secret keys? The screen part of your app is sent to every customer's phone, so anything secret inside it can be read. Step 1 below asks your AI to check. Later pages in this book cover both. They are not written yet.

## Try it on your app

1. Ask your AI: "Can one customer see or change another customer's orders? Are any passwords or secret keys inside the screen code that is sent to the phone, or in any code stored on a website? Show me how you checked." Fix any problem before going on.
2. Ask: "Suggest a simple way to deploy my app. Where will the database live? Will it survive a restart and a new deploy? What could it cost?"
3. Then ask: "Take me through it step by step." Follow the steps. You will get a new web address for the live app.
4. Turn off your laptop. On your phone, using mobile data, open the new address and place a test order. Your menu may be missing on the live copy; if so, ask your AI how to add it there.
5. Turn the laptop on. Ask your AI: "How do I see the orders in the live database?" Find your test order.
6. Ask: "How do I restart the live app, and how do I deploy again?" Do both, then check the order is still there.

## Go deeper

[Book 1, step 57: How do you ship a change without betting the system?](../decisions/safe-deploys.md) is about updating a live app without breaking it for everyone at once. It is near the end of Book 1, because it builds on much that comes before.

## Sources

| Source | Access | Used for |
|---|---|---|
| [MDN: Publishing your website](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Your_first_website/Publishing_your_website) | partial read | Hosting, renting space, uploading, domain names |
| [Heroku: Dynos](https://devcenter.heroku.com/articles/dynos) | partial read | One host where files written by the app are discarded on restart |
| [Zero to Prod: How software ships](https://jawwadzafar.github.io/zero-to-prod/learn/shipping/how-software-ships) | partial read | Code going from a laptop to the live system |
