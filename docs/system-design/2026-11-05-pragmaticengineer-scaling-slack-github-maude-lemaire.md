---
title: "Scaling Slack and GitHub with Maude Lemaire"
source: "The Pragmatic Engineer"
date: 2026-11-05
topic: system-design
tags: [scalability, thundering-herd, websockets, sharding, orm]
link: "https://newsletter.pragmaticengineer.com/p/scaling-slack-and-github-with-maude"
gmail_thread: "1a1ac739fe573f60"
---

## Summary

Podcast episode with principal engineer Maude Lemaire, who led backend performance infrastructure at Slack for nearly eight years, then worked on database scaling at GitHub and performance at Cursor. The write-up lists eight takeaways on fan-out problems, load testing at WebSocket scale, ORM-driven database load and sharding limits. It also covers how she uses AI while verifying everything for foundational platform work.

## Key takeaways

- Slack caps custom emoji reactions at 23 because each reaction fans out to every channel member: 100 reactions in a 100k-member channel means 10 million fan-outs (a thundering herd).
- "Event floods" overwhelm a single power user's client when many busy channels push events through one WebSocket without deduplication.
- Load testing 500,000 WebSocket connections with headless browsers would have cost about $150k per run; a lightweight Go client simulator (Koi Pond) made it affordable.
- At GitHub, Active Record hid database cost: the homepage could trigger around 100 SQL queries across three clusters.
- Scatter queries (no shard key) slow down as shards are added, which capped GitHub at 16 shards; abstractions that ignore the shard key cause infra pain.
- Verify LLM output closely for foundational work, and rotate engineers between platform and product teams so platform stays close to real usage.

## Links

### Takeaways

- [Refactoring at Scale: Regaining Control of Your Codebase](https://www.oreilly.com/library/view/refactoring-at-scale/9781492075523/) — Maude Lemaire's O'Reilly book on planning and executing large refactors in big codebases (summary from the article)
- [Thundering herd problem](https://en.wikipedia.org/wiki/Thundering_herd_problem) — Wikipedia entry on many waiting clients waking at once, used to explain the load spikes caused by fan-out of events such as custom emoji updates at Slack (summary from the article)
- [Load testing with Koi Pond](https://slack.engineering/load-testing-with-koi-pond/) — Slack's post on Koi Pond, a load-testing tool that runs lightweight simulated clients making API calls and holding WebSocket connections to reproduce real usage and sudden surges; it was far cheaper than the earlier browser-based approach and scaled to many more simulated users.
- [Active Record basics](https://guides.rubyonrails.org/active_record_basics.html) — The Rails guide to Active Record, the ORM layer whose generated queries caused unexpected database load at GitHub (summary from the article)
- [Shard (database architecture)](https://en.wikipedia.org/wiki/Shard_%28database_architecture%29) — Wikipedia entry on sharding, relevant to her point that scatter queries must hit every shard instance (summary from the article)

### References

- [Building Koi Pond: simulating millions of Slack clients (Strange Loop)](https://www.thestrangeloop.com/2023/building-koi-pond-simulating-millions-of-slack-clients.html) — Maude's Strange Loop 2023 talk on building Koi Pond (summary from the article)
- [Building Koi Pond (LeadDev)](https://leaddev.com/technical-direction/building-koi-pond-simulating-millions-slack-clients) — The LeadDev version of the same talk (summary from the article)
- [Building Koi Pond slides](https://leaddev.com/wp-content/uploads/2022/12/Building-Koi-Pond-Simulating-Millions-of-Slack-Users.pdf) — Slide deck for the Koi Pond presentation (summary from the article)
- [The Manager's Path](https://www.amazon.com/dp/1491973897) — Camille Fournier's book on the engineering management career ladder, mentioned in the references (summary from the article)
- [Building uChat](https://www.uber.com/us/en/blog/uchat/) — Uber's post on replacing a failing legacy chat system with uChat, a customised Mattermost run with Puppet, in about three months; the team migrated nearly 20,000 rooms and kept the old system running until uChat reached 99.9% availability.
- [Year 2038 problem](https://en.wikipedia.org/wiki/Year_2038_problem) — Wikipedia entry on 32-bit Unix timestamps overflowing in 2038 (summary from the article)
- [HipChat](https://en.wikipedia.org/wiki/HipChat) — Wikipedia entry for Atlassian's discontinued team chat product (summary from the article)

## Packages and tools

- [Koi Pond](https://slack.engineering/load-testing-with-koi-pond/) — Slack's Go-based load-testing tool that simulates huge numbers of WebSocket clients · area: testing
- [Active Record](https://guides.rubyonrails.org/active_record_basics.html) — Ruby on Rails ORM whose query patterns drove database load at GitHub · area: databases-orms
- [Ruby on Rails](https://rubyonrails.org/) — Web framework behind GitHub's monolith · area: web-frameworks
- [Vitess](https://vitess.io/) — Sharding and scaling layer for MySQL, listed in the references · area: databases-orms
- [Prisma](https://www.npmjs.com/package/prisma) — TypeScript ORM, mentioned in the ORM discussion · area: databases-orms
- [Flamework](https://github.com/exflickr/flamework) — Flickr's PHP application framework, an ancestor of Slack's early stack · area: web-frameworks
- [Mattermost](https://mattermost.com/) — Open-source team chat platform that Uber customised into uChat · area: utilities
- [Go](https://go.dev/) — Language Koi Pond is written in · area: runtime
- [GitHub Copilot](https://github.com/features/copilot) — AI coding assistant, mentioned in how she uses AI tools · area: ai-llm
- [Cursor](https://cursor.com) — AI code editor where she worked on performance after GitHub · area: ai-llm

## Worth learning next

- Fan-out strategies for WebSocket notifications in Node.js (batching, coalescing, per-client rate limits).
- Load-testing WebSocket services with k6 or Artillery at high connection counts on Kubernetes.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/scaling-slack-and-github-with-maude
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1ac739fe573f60)
