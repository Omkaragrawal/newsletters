---
title: "Booking.com found a 38% Node.js performance win"
source: "Hungry Minds"
date: 2026-10-05
topic: nodejs
tags: [nodejs, performance, worker-threads, load-balancing, cost-optimization]
link: "https://hungrymindsdev.substack.com/p/bookingcom-found-a-38-nodejs-performance"
gmail_thread: "1a10cb29982c7eb6"
---

## Summary

This weekly digest's deep dive summarises how Booking.com cut the cost of its 70+ Node.js server-side rendering services by 38% by replacing years-old pm2 defaults with wattpm. The rest lists engineering articles (LinkedIn QA agents, HNSW vector search, distributed databases, DoorDash's Triton auto-tuner, WhatsApp scam alerts, Pinterest's embedding retrieval, an agent leaking data over DNS) and AI news (GPT-6.1 Sol, OpenAI's Decisions API, Claude Sonnet 5.5, Gemini 4 Argon), plus a tip on cursor-based streaming.

## Key takeaways

- Booking.com's SSR services had run 4 to 8 pm2 worker processes for years; nothing alerted because aggregate metrics looked healthy.
- wattpm uses worker threads with kernel-level connection distribution (`SO_REUSEPORT`), removing pm2's supervisor hop per request and duplicated memory at startup.
- Kernel connection reuse plus hash-based worker selection caused a 20 to 40% load imbalance across workers; nginx balancing across workers on separate ports fixed it. Only per-worker metrics revealed it.
- Results: the same traffic on 30% fewer pods with 20% less memory per pod, and up to 10% lower p75/p99 latency, with no rewrites or new hardware.
- Rollout discipline: synthetic tests under three load profiles, then two identical installations in production with a 50/50 traffic split and equal resources, and an opt-in startup-time feature flag with a documented rollback for 70+ teams.
- Synthetic benchmarks missed a moderate-load latency regression that only showed in production. Tip of the week: stream query results with database cursors so exports and pagination keep constant memory.

## Packages and tools

- [pm2](https://www.npmjs.com/package/pm2) — Node.js process manager that ran multiple worker processes per pod before the change. · area: devops-infra
- [wattpm](https://www.npmjs.com/package/wattpm) — Platformatic's Node.js application server running workers as threads with `SO_REUSEPORT` distribution. · area: runtime
- [nginx](https://nginx.org/) — Reverse proxy used to balance load evenly across per-port workers. · area: http-networking

## Worth learning next

- Measuring per-worker event loop utilisation and imbalance in Node.js services
- Cursor streaming with `pg-query-stream` or Mongoose cursors for large exports

## Source

- Issue on the web: https://hungrymindsdev.substack.com/p/bookingcom-found-a-38-nodejs-performance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10cb29982c7eb6)
