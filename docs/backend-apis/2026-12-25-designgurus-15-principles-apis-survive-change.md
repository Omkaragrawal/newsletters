---
title: "15 Principles for Designing APIs That Survive Five Years of Change"
source: "System Design Nuggets"
date: 2026-12-25
topic: backend-apis
tags: [api-design, api-versioning, interview-prep, system-design]
link: "https://designgurus.substack.com/p/15-principles-for-designing-apis"
gmail_thread: "1a2ae273d70f2f98"
---

## Summary

A guide to designing public APIs so they can change for years without breaking clients you do not control, told through one orders API that grows from a single currency to 40 partner integrations. It opens with a two-minute field rename (`total` to `total_amount`) that took down a partner's checkout, and argues the real mistake was made five years earlier. The email carries the first four of the 15 principles, each with its trade-off; the rest (adding fields, fixing mistakes, retiring versions, interview language) are in the full post.

## Key takeaways

- You can refactor your own code any afternoon, but every API client is someone else's code: a harmless-looking rename broke a partner within an hour, so design for change on day one.
- Model the API on the caller's task, not your tables: offer a single `cancel` operation instead of asking clients to set `status` and adjust stock. Refunds or a database split can then change behind it. The cost is maintaining a mapping between internal models and API shapes.
- Publish as little as possible: adding a field takes a day, removing one can take a year. Clients also rely on undocumented behaviour such as an incidental sort order, which a new index can break.
- Leave room to grow: `"payment": { "method": "card" }` can gain fields where `"payment": "card"` cannot; return `{ "items": [...] }` instead of a bare array so paging can be added; prefer a status field over booleans like `is_shipped`, which fail once partial shipping exists.
- Treat IDs as opaque prefixed strings (`"ord_8f3k2"`, not `10482`): numbers invite clients to store them in small int columns, sort or guess them, and JavaScript loses precision past about 9 quadrillion. Keep integers internally and convert at the edge, and document a maximum length.

## Links

- [15 Principles for Designing APIs That Survive Five Years of Change](https://designgurus.substack.com/p/15-principles-for-designing-apis) — The full post with all 15 principles and interview phrasing; the email has no other content links. (not read: from issue text)

## Worth learning next

- Additive-only change rules and deprecation policy (Sunset and Deprecation headers) for the REST APIs you run on Node.js.
- Contract testing between providers and consumers so a rename like this fails in CI, not in a partner's checkout.

## Source

- Issue on the web: https://designgurus.substack.com/p/15-principles-for-designing-apis
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2ae273d70f2f98)
