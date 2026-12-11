---
title: "How CDNs Actually Work"
source: "The Coding Gopher"
date: 2026-12-04
topic: system-design
tags: [cdn, caching, http, latency, anycast]
link: "https://thecodinggopher.substack.com/p/how-cdns-actually-work"
---

## Summary

Explains CDNs from first principles: why physical distance dominates latency, how DNS routing and anycast send users to a nearby point of presence, how cache keys decide hits and misses, and how origin shields and request collapsing protect the origin. It finishes with Cache-Control freshness semantics and the safe way to handle invalidation on deploys.

## Key takeaways

- Light in fibre is about 200,000 km/s; a Sydney-Virginia round trip is about 200 ms, and a new HTTPS connection needs TCP + TLS 1.3 handshakes before the first request (~400 ms). An edge PoP nearby cuts that to ~20 ms.
- Routing: DNS-based (CNAME to CDN, answer based on resolver IP or EDNS Client Subnet) or anycast (all PoPs announce the same IPs via BGP; also spreads DDoS traffic).
- The cache key must contain everything that changes the response and nothing else: tracking query params kill hit ratio; forgetting to vary on Accept-Encoding serves wrong bytes; never cache cookie/Authorization-dependent responses unless that is in the key.
- Tiered caching (origin shield) and request collapsing turn N edge misses or 1,000 concurrent requests into one origin fetch, preventing thundering herds.
- Freshness: `max-age`, `s-maxage` for shared caches, `private` to keep CDNs out, `stale-while-revalidate`, and ETag/If-None-Match revalidation returning 304.
- Deploy pattern: content-hashed asset filenames with `max-age=31536000, immutable` plus short-TTL HTML; purges (by URL or surrogate key) are for mistakes, not deploys.

## Worth learning next

- Setting correct Cache-Control and ETag headers from an Express/Fastify API behind CloudFront.
- CloudFront cache policies, origin shield and cache-key configuration.
