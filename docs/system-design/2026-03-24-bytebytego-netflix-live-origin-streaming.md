---
title: "How Netflix Live Streams to 100 Million Devices in 60 Seconds"
source: "ByteByteGo"
date: 2026-03-24
topic: system-design
tags: [video-streaming, cdn, cassandra, caching, rate-limiting, load-shedding]
link: "https://blog.bytebytego.com/p/how-netflix-live-streams-to-100-million"
gmail_thread: "19d207cc111f6d0a"
---

## Summary

A walkthrough of Netflix Live Origin, the custom multi-tenant service on EC2 that sits between Netflix's cloud live-encoding pipelines and its Open Connect CDN and decides which video segments reach viewers. Packagers PUT 2-second segments and CDN nodes GET them at the same URL. The article covers redundant regional pipelines with per-segment selection, nginx changes in Open Connect for live traffic, metadata delivered in HTTP headers, versioned cache invalidation and pipeline masking, the move from S3 to a Cassandra-backed key-value store fronted by EVCache, and priority-based protection against DVR and 404 traffic storms. The system carried the 2024 Tyson vs Paul fight at 65 million concurrent streams.

## Key takeaways

- Run two fully independent pipelines (different regions, encoders and contribution feeds) and pick per segment: the packager tags defects in metadata, and the origin serves the first valid candidate, so both rarely fail on the same segment.
- A fixed segment duration and URL template makes the stream predictable: CDN nodes reject out-of-range requests locally, the origin caches 404s with a TTL that ends just before the segment is due, and requests for the very next segment are held open and answered the moment it is published. That needed millisecond-grain caching in nginx, since HTTP Cache-Control only works in seconds.
- S3 met its SLA but not the 2-second retry budget of live video; the replacement (chunked values on Cassandra with local-quorum writes and an LSM engine) cut median write latency from 113 ms to 25 ms and p99 from 267 ms to 129 ms, at higher cost.
- Reads during an "origin storm" could reach 100+ Gbps and hurt writes, so a write-through EVCache layer serves nearly all reads (200+ Gbps) while Cassandra handles writes.
- Isolate by importance: separate EC2 stacks for publishing and CDN traffic, separate read and write clusters, and priority rate limiting where writes beat live-edge reads, which beat DVR reads. Low-priority requests under load get a 503 with `max-age=5` so the CDN absorbs retries.
- Answer 404 storms from in-memory event and rendition metadata (over 90% hit rate) before touching segment data; return 410 Gone for segments that will never exist so clients stop asking.
- Push events (ad breaks, warnings) as cumulative HTTP headers on segments; CDN nodes keep the latest per event and attach it to every response, so every viewer gets it regardless of playback position.

## Links

The mail's two references are tracking redirects; the pages below cover the same material and were found by search.

- [Detailed Netflix engineering post describes the custom origin server it built for live (Streaming Media Blog)](https://www.streamingmediablog.com/2026/01/netflix-origin-live.html) — Coverage of the Netflix Live Origin engineering post this article is based on. (not read: fetch limit)
- [Announcing EVCache: distributed in-memory datastore for cloud (Netflix TechBlog)](https://medium.com/netflix-techblog/announcing-evcache-distributed-in-memory-datastore-for-cloud-c26a698c27f7) — Netflix's introduction of EVCache, the memcached-based cache used here as the write-through read layer. (not read: fetch limit)

## Packages and tools

- [EVCache](https://github.com/Netflix/EVCache) — Netflix's memcached-based distributed cache, used as a write-through cache in front of Cassandra. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — Wide-column store behind Netflix's key-value abstraction; local-quorum writes survive an AZ outage. · area: databases-orms
- [nginx](https://nginx.org/) — Web server inside Open Connect appliances, extended with live-aware proxy caching and millisecond TTLs. · area: http-networking

## Worth learning next

- Priority-based load shedding in a Node.js API: classify requests by impact and shed the low-value ones first with cacheable 503s.
- Negative caching (caching 404s with a TTL) and request coalescing for predictable resources.
- Write-through caching in front of a write-optimised store, and when it beats read replicas.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-netflix-live-streams-to-100-million
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19d207cc111f6d0a)
