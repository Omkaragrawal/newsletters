---
title: "Caching doesn't mean Redis"
source: "System Design From Scratch"
date: 2026-09-27
topic: system-design
tags: [caching, case-study, cache-invalidation, observability]
link: "https://systemdesignfromscratch.org/p/caching-doesnt-mean-redis"
gmail_thread: "1a0e26c9b662316b"
---

## Summary

A walk through DoorDash's move from per-team caching (Caffeine locally, Redis via Lettuce) to a shared multi-layer caching library behind one interface. It lists the problems of independent implementations, describes the three layers (request-scoped map, instance-local cache, shared Redis), the platform features that came with centralising it, and two ways to invalidate.

## Key takeaways

- "Add Redis" is not the only answer: any datastore can cache, and the real question is whether caching helps and at which layer.
- One API, `cache.get(cache_name, key)`, walks the layers in order (request cache → local Caffeine → Redis) and back-fills upper layers on a lower-layer hit.
- A request-scoped cache (a hash map living for one request) guarantees each piece of data is fetched once per request.
- Problems with per-team caches: staleness drift, Redis as a single point of failure, no runtime control to add or remove a layer, inconsistent key schemas and metrics, duplicated effort.
- Centralised features: per-layer on/off switches and TTLs, a standard key schema, consistent hit/freshness/staleness metrics, and shadow reads that send a small percentage of requests to the source to measure staleness.
- Invalidate by CDC events from the database or synchronously in write code, and keep a long TTL (for example 1 day) as a backstop either way.

## Links

- [Caching doesn't mean Redis](https://systemdesignfromscratch.org/p/caching-doesnt-mean-redis) — The post itself; its links to DoorDash's write-up, Caffeine, Lettuce and the author's O'Reilly book were tracking redirects that could not be resolved.

## Packages and tools

- [Caffeine](https://github.com/ben-manes/caffeine) — High-performance in-process Java cache used for the local layer. · area: utilities
- [Lettuce](https://lettuce.io/) — Java Redis client used for the shared layer. · area: databases-orms
- [Valkey](https://valkey.io/) — Open-source Redis fork mentioned as an alternative in-memory store. · area: databases-orms

## Worth learning next

- A layered cache in Node.js: per-request `AsyncLocalStorage` map, in-process LRU (`lru-cache`), then Redis, behind one helper.
- Shadow-read sampling to measure cache staleness in production.

## Source

- Issue on the web: https://systemdesignfromscratch.org/p/caching-doesnt-mean-redis
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0e26c9b662316b)
