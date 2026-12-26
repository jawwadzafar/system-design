---
title: "How does a phone find your app?"
slug: how-your-phone-finds-it
type: start
stage: one-computer
summary: "A phone finds your app by its address. A name points at the address, and localhost only ever means the device you are holding."
minutes: 5
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/how-your-phone-finds-it/fact-check-3.md
comprehension: pass       # round 3, 2026-12-26, reviews/how-your-phone-finds-it/comprehension-3.md
last_reviewed: 2026-12-26
---

# How does a phone find your app?

Your app works on your laptop. The web address at the top says something like `localhost:3000`. You send that to your sister to try.

She taps it and gets an error. Is the app broken?

No. You sent her an address that means "look inside your own phone".

## Every computer on a network has an address

A **network** is a group of devices that can send messages to each other. Your home Wi-Fi is one. The internet is a huge one made of many smaller ones.

To send a message, a device needs to know where to send it. So each device on a network has a number, called an **IP address** (IP stands for Internet Protocol, the rules for moving messages between networks). It works like a street address for a building.

`localhost` is a special name. It always means "this device, the one I am on". On your laptop it means your laptop. On your sister's phone it means your sister's phone, where your app is not running.

The number after the colon, `3000`, is a **port**. One computer can run many programs that use the network. The port says which one the message is for, like a flat number inside a building.

## Names, because nobody remembers numbers

Customers will not type a string of numbers. You give them a **domain name**, such as `yourbakery.example`. (Names ending in `.example` are set aside for examples.)

The internet keeps a giant address book that turns names into numbers. It is called **DNS** (Domain Name System). When a customer types your name:

1. Their phone asks the address book, "What is the number for this name?"
2. The address book answers with the IP address.
3. The phone sends its message to that address.

![The customer's phone, showing the screen, asks an address book to turn a name into a number, then goes to your laptop, which has the rules and saved data.](../assets/start/picture-2.svg)

*New in the picture: the phone and the address book. The screen now appears on the phone, and the rest stays on your laptop.*

You normally pay to use a domain name, for a year or more at a time. If you stop paying, you lose the name.

## Why the laptop is still out of reach

You might try your laptop's IP address instead of `localhost`. On your home Wi-Fi, that can work. Some apps and laptops block it until you change a setting, and your AI can tell you which.

From outside your home it usually will not. A laptop at home typically has a **private address**: a number that only means something inside your own Wi-Fi. The rest of the internet sees one number for your whole home, shared by all your devices. That is your **public address**. A message arriving from outside reaches your Wi-Fi box, which does not know which device it is for.

So the picture above normally works only for a phone on your own Wi-Fi. There you can use your laptop's number, so you do not need to buy a name to try it. Customers elsewhere cannot reach your app until it runs on a computer with an address they can get to. That is page 6.

## When customers still reach the old computer

Devices and networks remember answers from the address book for a while, so they do not ask every time. If you change the address book so that your name leads to a new computer, some people may still be sent to the old one for a while. Waiting is often the fix.

## Try it on your app

1. Look at the address bar while your app is open. Does it say `localhost`? Then only your own laptop can use that link. If it starts with something else, ask your AI who can open it.
2. Put your phone on the same Wi-Fi as your laptop. Ask your AI: "Give me a link to open my app from my phone on the same Wi-Fi." Open that link on the phone.
3. If it did not work, ask your AI why. If it worked, turn Wi-Fi off on the phone, so it uses mobile data, and try the same link. While the app runs only on your laptop, it will most likely fail. Now you know why.

## Go deeper

[Book 1, step 9: What happens to one request?](../blocks/one-request.md) follows a message all the way there and back, including the address lookup. It goes much further than this page.

## Sources

| Source | Access | Used for |
|---|---|---|
| [Zero to Prod: Networks from zero](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/networks-from-zero) | partial read | IP addresses, ports, localhost, private addresses, the shared public address |
| [MDN: What is a domain name?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name) | partial read | Names for addresses, paying to use a name, answers kept for a while |
