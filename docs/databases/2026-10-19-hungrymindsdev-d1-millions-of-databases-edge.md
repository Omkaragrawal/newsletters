---
title: "How D1 Manages Millions Of Databases At The Edge"
source: "Hungry Minds"
date: 2026-10-19
topic: databases
tags: [sqlite, control-plane, edge-computing, multi-tenancy, eventual-consistency, heartbeats]
link: "https://hungrymindsdev.substack.com/p/how-d1-manages-millions-of-databases"
---

## Summary

This issue's deep dive covers how Cloudflare's D1, a serverless SQLite database built for millions of small databases, scaled its control plane after 15x growth in live databases and 18x growth in daily active databases in a year. The key idea is to keep central coordination off the query path: routing metadata is cached at the edge in Workers KV, while a central Postgres handles slower lifecycle operations. Heartbeats from each database's Durable Object let the system repair stale state without needing strong consistency. The rest of the issue links to articles on MicroVM sandboxes for agents, a large data-lake migration, Anthropic's in-house source control system, Deno joining Cloudflare, and a tip on TypeScript branded types.

## Key takeaways

- Split the system into a data plane (hot query path, no central dependencies), a control plane (CRUD that can tolerate a single-region component) and background async work (eventually consistent).
- Database creation writes metadata near Postgres but creates the backing Durable Object near the user, avoiding long-distance blocking calls.
- Database-ID to Durable-Object-ID mappings live in Workers KV, so queries route straight to the right object without touching Postgres.
- Each Durable Object sends a heartbeat to Postgres every 30 seconds to learn about deletions and limit changes, so the system heals itself.
- Retrying creation with a fresh Durable Object ID, plus heartbeats that detect orphaned objects, avoids subtle split-brain states.
- Load testing above expected growth showed which components needed work and which uncontended paths did not.
- Coding tip: TypeScript branded types stop different string IDs from being mixed up; keep the casts in a few constructor functions.

## Worth learning next

- Control-plane versus data-plane separation in multi-tenant system design
- Caching routing metadata with TTLs and heartbeat-based repair in a Node.js service
