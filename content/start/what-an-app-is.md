---
title: "What is an app, really?"
slug: what-an-app-is
type: start
stage: one-computer
summary: "Every app is three parts: a screen, rules and saved data. Knowing which is which tells you where a problem lives."
minutes: 4
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/what-an-app-is/fact-check-3.md
comprehension: pass       # round 3, 2026-12-26, reviews/what-an-app-is/comprehension-3.md
last_reviewed: 2026-12-26
---

# What is an app, really?

You run a small bakery. You asked an AI tool to build you an app where customers order cakes. It works.

Then you add "Lemon cake" to the menu, close the app and open it again. The lemon cake is gone. What happened?

To answer that, you need to know what your app is made of.

## Every app is three parts

**The screen** is what you see and tap: the menu, the buttons, the form where a customer types their name.

**The rules** are the decisions the app makes. An order needs a phone number. Two cakes cost twice as much as one. You cannot order for yesterday.

**The saved data** is what the app remembers after you close it: the menu, the orders, the customers. **Data** means any facts the app keeps.

![Your laptop holds three parts: the screen sits on the rules, and the rules and the saved data pass things back and forth, as do the screen and the rules.](../assets/start/picture-1.svg)

*This is your app today, all on one computer. The picture grows on each page.*

## One order, through all three

A customer wants one chocolate cake for Saturday.

1. On the **screen**, they choose the cake and tap "Order".
2. The **rules** check it. Is there a phone number? Is Saturday in the future? What is the price?
3. The order goes into **saved data**, so you can see it tomorrow morning.

If any one of the three is missing, you do not have a working shop. A screen with no saved data is a nice poster.

## Where your lemon cake went

The screen showed the lemon cake, so it looked real. But showing something and saving it are two different jobs.

Your app put the cake in the list on the screen and never wrote it into saved data. When you closed the app, the screen was thrown away. When you opened it again, the screen was drawn from saved data, and the cake was never there.

This is common in apps built quickly. The screen is the part you can see, so it gets finished first. The saving behind it may be missing, and nothing looks wrong until you come back.

## The names engineers use

You will meet these words, often from your own AI tool.

- **Front end** means the screen.
- **Back end** means the part you do not see: the rules that run where the customer cannot see them, and the saved data.

Some rules can live in the front end, such as "this box must not be empty". Rules that protect your money should also live in the back end. A clever customer can change what happens on their own phone. They cannot so easily change what happens on a computer that only you control: your laptop today, a rented one later.

## Why this helps you

When something breaks, you can now ask a better question. "The app is broken" gives your AI very little to work with. Compare these:

- "The **screen** shows the wrong price."
- "The **rules** let someone order for yesterday."
- "The order looks fine, but it is **not saved**."

Each one points at a different part.

A quick first test: close the app completely, open it again, and look. If your change is gone, it was not saved. If it is still there, it was kept somewhere, though maybe only on that one device.

## Try it on your app

1. Add something: a menu item or a test order.
2. Close the page or app, then open it again. Is it still there?
3. If your app already opens on a second device, sign in there as the owner and look. If the item is missing, it may be saved only on the first device. If your app only opens on your laptop, skip this; page 2 explains why.
4. Ask your AI: "In my app, which parts are the screen, which are the rules, and where exactly is data saved?"

## Go deeper

[Book 1, step 8: How do you draw a system?](../foundations/draw-a-system.md) shows how engineers draw pictures like the one above. Book 1 is written for people with more experience, so expect new words.

## Sources

| Source | Access | Used for |
|---|---|---|
| [Zero to Prod: What a server is](https://jawwadzafar.github.io/zero-to-prod/learn/foundations/what-a-server-is) | partial read | Front end and back end; why rules must be checked away from the customer's device |
| [MDN: Server-side programming, introduction](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/First_steps/Introduction) | partial read | The split between what runs in the browser and what runs on the server |
| [MDN: localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage) | partial read | Data saved inside one browser stays in that browser |
