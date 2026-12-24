---
title: "Onbarding roulette, \"Aha\" AI meetings, and weekly readings"
source: "Refactoring"
date: 2026-08-31
topic: engineering-career
tags: [onboarding, dogfooding, engineering-culture, ai-adoption, postgres]
link: "https://refactoring.fm/p/onbarding-roulette-aha-ai-meetings"
gmail_thread: "1a056a7b96c79bb3"
---

## Summary

Refactoring's Monday Ideas (edition 223) with two team practices and three readings. Graphite randomly deletes one employee's account each day so that person goes through the full onboarding again, which keeps a usually forgotten flow polished. Lara Hogan's AI "Aha" meetings have everyone, managers included, share an AI win, failure or surprise every week or two so the team's instincts don't go stale. The readings are Steve Yegge on running about 50 agents for ten weeks, a short piece on leaders taking their share of blame, and a reminder of how much PostgreSQL can do. A sponsor slot is left out.

## Key takeaways

- Make the team feel what users feel, regularly: Graphite's "onboarding roulette" means everyone re-onboards about once a month, and the flow is now down to about three minutes. Gentler versions: sign up with a fresh account each quarter, go through your own support flow, use your app on a slow connection.
- Run short, frequent, mandatory knowledge-sharing on AI tools: what someone learns this week can be stale next week, so a tight loop beats occasional training.
- When a project fails, look for your own share of the blame rather than explaining why it wasn't your fault; people tell a leader the truth when they know someone has their back.
- Reach for Postgres before adding specialised infrastructure; it covers far more use cases (queues, search, JSON documents and more) than most teams use it for.

## Links

- [How Graphite ships](https://refactoring.fm/p/how-graphite-ships) — The fuller Refactoring piece on Graphite's practices, including onboarding roulette. (not read: fetch limit)
- [Onboarding roulette (Graphite)](https://graphite.com/blog/onboarding-roulette) — Graphite's own post on deleting a random employee's account each day. (not read: fetch limit)
- [Understanding engineers' needs, with Lara Hogan](https://refactoring.fm/p/understanding-engineers-needs-with) — The conversation where the AI "Aha" meeting idea came from. (not read: fetch limit)
- Fences, not Sandboxes (Steve Yegge) — Ten weeks of running about 50 agents on frontier models to ship a game, and how they ended up with something like a legal system of rules. (not read: failed)
- Stealing Blame (Aviv Ben-Yosef) — Three-minute piece arguing leaders should claim their share of a failure to get honest information. (not read: failed)
- PostgreSQL for Everything (Raphael Bauer) — A reminder that Postgres handles most needs without extra technology. (not read: failed)

## Packages and tools

- [Graphite](https://graphite.com/) — Code review and stacked-PR platform whose team practises onboarding roulette. · area: devops-infra
- [PostgreSQL](https://www.postgresql.org/) — Relational database put forward as the default for most workloads. · area: databases-orms

## Worth learning next

- Pick one critical user flow in your product and schedule the team to go through it from scratch every month.
- Inventory which of your services (queue, cache, search) Postgres could replace, and what load would make it a bad fit.

## Source

- Issue on the web: https://refactoring.fm/p/onbarding-roulette-aha-ai-meetings
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a056a7b96c79bb3)
