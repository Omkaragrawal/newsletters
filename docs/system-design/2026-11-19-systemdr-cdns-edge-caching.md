---
title: "CDNs: What the Edge Keeps, What It Throws Away, and How the Origin Stays Quiet"
source: "System Design Interview Roadmap"
date: 2026-11-19
topic: system-design
tags: [cdn, caching, http-caching, cache-stampede]
link: "https://systemdr.systemdrd.com/p/cdns-what-the-edge-keeps-what-it"
gmail_thread: "1a1f1dc9a9357335"
---

## Summary

Frames CDN design as three questions: what counts as the same request (cache key), how long a copy is good (TTL and staleness), and who may hit the origin when copies expire (stampede protection). It ends with how to invalidate content and how to present CDN choices at different interview levels.

## Key takeaways

- The default cache key often includes the full query string, so tracking params such as UTM tags fragment the cache; strip what doesn't change the response and add only meaningful variants (language, device).
- Cache-Control max-age sets freshness; stale-while-revalidate serves stale content while refetching in the background, and stale-if-error serves the last good copy when the origin returns 5xx.
- Simultaneous expiry across hundreds of edges causes an origin stampede; tiered caching (only upper tiers talk to origin) or request collapsing fixes it.
- Use versioned, hashed URLs with year-long TTLs for static assets; use short TTLs or purge APIs for mutable URLs.
- Classic bug: a long TTL on index.html pointing at old versioned bundles.
- Metrics to watch: edge hit ratio, origin request rate and share of stale responses.

## Links

- [Cache keys (Cloudflare docs)](https://developers.cloudflare.com/cache/how-to/cache-keys/) — Explains that a cache key is the identifier Cloudflare uses to store and find a cached response, set per request through a cache key template; by default it includes the full URL with scheme, host, path and query string, plus the Origin header and a few forwarding headers.
- [RFC 5861: HTTP Cache-Control Extensions for Stale Content](https://www.rfc-editor.org/rfc/rfc5861) — Defines two independent Cache-Control extensions: stale-while-revalidate, which lets a cache answer with a stale copy while it refreshes in the background, and stale-if-error, which lets it serve the stale copy when the origin returns errors such as 500, 502, 503 or 504.
- [Tiered Cache (Cloudflare docs)](https://developers.cloudflare.com/cache/how-to/tiered-cache/) — Describes Tiered Cache, which splits Cloudflare's data centers into lower and upper tiers so that only an upper tier may fetch uncached content from the origin, cutting origin load and connection counts; it also lists the Smart, Generic Global, Regional and Custom topologies and how to turn the feature on.

## Packages and tools

- [Cloudflare Cache](https://developers.cloudflare.com/cache/) — Cloudflare's CDN caching layer, the article's running example for cache keys and Tiered Cache. · area: devops-infra

## Worth learning next

- Setting Cache-Control and surrogate keys correctly from a Node.js API behind CloudFront.
- CloudFront origin shield and cache policies.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/cdns-what-the-edge-keeps-what-it
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f1dc9a9357335)
