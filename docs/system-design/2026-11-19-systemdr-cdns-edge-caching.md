---
title: "CDNs: What the Edge Keeps, What It Throws Away, and How the Origin Stays Quiet"
source: "System Design Interview Roadmap"
date: 2026-11-19
topic: system-design
tags: [cdn, caching, http-caching, cache-stampede]
link: "https://systemdr.systemdrd.com/p/cdns-what-the-edge-keeps-what-it"
---

## Summary

Frames CDN design as three questions: what counts as the same request (cache key), how long a copy is good (TTL and staleness), and who may hit the origin when copies expire (stampede protection). It ends with how to invalidate content and how to present CDN choices at different interview levels.

## Key takeaways

- The default cache key often includes the full query string, so tracking params like utm_* fragment the cache; strip what doesn't change the response and add only meaningful variants (language, device).
- Cache-Control max-age sets freshness; stale-while-revalidate serves stale content while refetching in the background, and stale-if-error serves the last good copy when the origin returns 5xx.
- Simultaneous expiry across hundreds of edges causes an origin stampede; tiered caching (only upper tiers talk to origin) or request collapsing fixes it.
- Use versioned, hashed URLs with year-long TTLs for static assets; use short TTLs or purge APIs for mutable URLs.
- Classic bug: a long TTL on index.html pointing at old versioned bundles.
- Metrics to watch: edge hit ratio, origin request rate and share of stale responses.

## Worth learning next

- Setting Cache-Control and surrogate keys correctly from a Node.js API behind CloudFront.
- CloudFront origin shield and cache policies.
