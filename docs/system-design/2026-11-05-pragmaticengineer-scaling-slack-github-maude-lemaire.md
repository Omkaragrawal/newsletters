---
title: "Scaling Slack and GitHub with Maude Lemaire"
source: "The Pragmatic Engineer"
date: 2026-11-05
topic: system-design
tags: [scalability, thundering-herd, websockets, sharding, orm]
link: "https://newsletter.pragmaticengineer.com/p/scaling-slack-and-github-with-maude"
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

## Worth learning next

- Fan-out strategies for WebSocket notifications in Node.js (batching, coalescing, per-client rate limits).
- Load-testing WebSocket services with k6 or Artillery at high connection counts on Kubernetes.
