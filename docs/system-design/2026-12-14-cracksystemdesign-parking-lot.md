---
title: "System Design: The Parking Lot"
source: "System Design A to Z"
date: 2026-12-14
topic: system-design
tags: [system-design-interview, low-level-design, concurrency, object-oriented-design]
link: "https://cracksystemdesign.substack.com/p/system-design-the-parking-lot"
gmail_thread: "1a27410d723d56d3"
---

## Summary

The opening of a walkthrough of the classic multi-level parking lot interview question. The email and the public page carry only the framing and requirements; the class design, pricing approach and concurrency handling are behind the paywall. The framing is that the interviewer is really checking three things: sensible classes, pricing logic that stays out of an if-else tangle, and correctness when two cars race for the last spot.

## Key takeaways

- Worth reading because it reframes a "draw some boxes" low-level design question as a concurrency question: two gates showing "1 spot left" is the whole test.
- Functional scope: several levels with compact, large and handicapped spots; motorcycles, cars and trucks that only fit matching spots; a ticket with entry time on entry; fee, payment and spot release on exit; availability per level and spot type.
- Non-functional goals: never assign one spot to two vehicles, keep gate entry and exit fast, change pricing without touching parking logic, and add vehicle types (an EV needing a charger) without a rewrite.
- State what is out of scope early: online reservations, valet, plate-recognition hardware, multi-city fleets; reservations come back as a follow-up.

## Links

- [System Design: The Parking Lot](https://cracksystemdesign.substack.com/p/system-design-the-parking-lot) — The post has no outbound links; only the requirements section is free, the rest of the design is for paid subscribers.

## Worth learning next

- Atomic spot allocation: a conditional update or row lock on the spot record versus an in-memory lock per level, and what changes with several gate servers.
- Strategy pattern for pricing rules so new rates or vehicle types don't touch allocation code.

## Source

- Issue on the web: https://cracksystemdesign.substack.com/p/system-design-the-parking-lot
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a27410d723d56d3)
