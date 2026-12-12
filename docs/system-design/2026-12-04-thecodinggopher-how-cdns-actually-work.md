---
title: "How CDNs Actually Work"
source: "The Coding Gopher"
date: 2026-12-04
topic: system-design
tags: [cdn, caching, http, latency, anycast]
link: "https://thecodinggopher.substack.com/p/how-cdns-actually-work"
gmail_thread: "1a23db64698b9b98"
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

## Links

- [How CDNs Actually Work](https://thecodinggopher.substack.com/p/how-cdns-actually-work) — The post itself; it has no outbound content links. It starts from the speed of light in fibre, then covers DNS and anycast routing to edge PoPs, what belongs in a cache key, origin shields and request collapsing, Cache-Control and ETag semantics, and hashed asset names instead of purges on deploy.

## Packages and tools

- [Brotli](https://github.com/google/brotli) — Compression format named as one response variant a CDN must keep separate via Accept-Encoding. · area: http-networking
- [gzip](https://www.gnu.org/software/gzip/) — The older compression format the post contrasts with Brotli when explaining Vary and cache keys. · area: utilities

## Worth learning next

- Setting correct Cache-Control and ETag headers from an Express/Fastify API behind CloudFront.
- CloudFront cache policies, origin shield and cache-key configuration.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-cdns-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a23db64698b9b98)
