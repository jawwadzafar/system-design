---
title: "Where do the orders get saved?"
slug: where-data-is-saved
type: start
stage: one-computer
summary: "Orders held only in memory vanish on restart. A database writes them to disk and copes with many people ordering at once."
minutes: 4
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/where-data-is-saved/fact-check-3.md
comprehension: pass       # round 3, 2026-12-26, reviews/where-data-is-saved/comprehension-3.md
last_reviewed: 2026-12-26
---

# Where do the orders get saved?

You restart your app after a small change. Yesterday's orders are gone. The menu is back to the three sample cakes.

Where were the orders?

## Two places a computer keeps things

**Memory** is where a running program keeps what it is working on. It is very fast. It is emptied when the program stops.

**Disk** is where files live. It is slower, and it keeps things when the power is off.

If your server program keeps orders only in a list in memory, every restart wipes them. AI tools sometimes start this way, because it is quick to build and it looks like it works.

## A file is a start, not the answer

The next idea is to write the orders into a file on disk. Now they survive a restart. But a shop soon hits trouble:

- Two customers order at the same moment. For each order, the program reads the file, adds an order and writes it back. One can overwrite the other.
- The power cuts halfway through writing. The file is left half written.
- You want "all orders for Saturday". The program must read every order to find them.

## A database handles this

A **database** is a program built to keep data safely and find it again. You do not open its files yourself. Your server program asks it: "Add this order." "Give me Saturday's orders."

When your app uses it correctly, many people can add orders without overwriting each other. After it says "saved", the order should survive a restart. And it can find one order among very many without reading them all.

![The server program asks the database, and the database writes to and reads from the disk, which keeps the data when power goes off.](../assets/start/picture-5.svg)

*New in the picture: "saved data" has become a database that writes to the disk.*

The most common kind of database keeps data in **tables**, like sheets in a spreadsheet. Your shop might have one table for cakes, one for customers and one for orders. Each row is one thing. You ask questions in a language called **SQL**, which your AI can write for you.

## Small can be fine

You do not need a big system. One well-known database, **SQLite**, keeps the whole database in one file on the disk, and your app reads and writes that file through it. It takes care of the troubles listed above, and its makers say it works well for most websites with a low or medium number of visitors. Others, such as **PostgreSQL**, run on their own, apart from your app, sometimes on another computer.

What matters is that it is a real database, and that you know where it is.

## Saved in the browser is not saved in your shop

Some apps save data inside the browser, on the phone or laptop where it was typed. It survives closing the page, so it looks saved.

But an order stored in your customer's browser is on their phone. You will never see it. Orders must reach a database that you can look at.

## One database is still one copy

A database does not protect you from a lost or broken computer, or from deleting the wrong thing. For that you need a second copy kept elsewhere, called a **backup**. That gets its own page later in this book.

## Try it on your app

1. Place a test order. Stop the app completely and start it again. Is the order still there?
2. Order from a private window (in your browser's menu, often called "private" or "incognito"), which starts with nothing saved. Can you see that order in your normal window, signed in as the owner? If not, ask your AI where that order went.
3. Ask your AI: "Where is each kind of data saved in my app: memory, a file, the browser, or a database? Show me the order I just placed, inside the database."

## Go deeper

[Book 1, step 12: How does a database store and find data?](../blocks/how-databases-work.md) opens the database up and shows how it keeps its promises.

## Sources

| Source | Access | Used for |
|---|---|---|
| [Zero to Prod: Why databases exist](https://jawwadzafar.github.io/zero-to-prod/learn/data/why-databases) | partial read | Memory and files, two writers at once, half-written files, what a database adds, tables |
| [SQLite: Appropriate uses for SQLite](https://www.sqlite.org/whentouse.html) | partial read | A database in one file; suited to most websites with low or medium traffic |
| [MDN: localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) | partial read | Browser storage lasts after the page closes and belongs to that browser |
