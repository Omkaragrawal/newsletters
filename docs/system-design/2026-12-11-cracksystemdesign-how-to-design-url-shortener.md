---
title: "How to Design a URL Shortener"
source: "System Design A to Z"
date: 2026-12-11
topic: system-design
tags: [system-design-interview, url-shortener, capacity-estimation, read-heavy, base62]
link: "https://cracksystemdesign.substack.com/p/how-to-design-a-url-shortener"
gmail_thread: "1a26432e0ecb0d4a"
---

## Summary

The opening of a staff-level walkthrough of a Bitly-style URL shortener. The email only carries the first part (requirements and capacity estimation); the rest of the design is behind the paywall. The core message is that the 100:1 read-to-write ratio decides almost every later choice, and the redirect path is the one thing that must stay fast.

## Key takeaways

- The 100:1 read-to-write ratio is the number that shapes the design: the redirect path is sacred and everything else (analytics, abuse checks) is secondary and can be eventually consistent.
- Functional scope: create short URL and redirect, custom aliases, expiry (TTL), click analytics (count, referrer, device, geography), abuse detection.
- Non-functional targets: redirects under 50 ms, writes under 200 ms, 99.99% availability, because downtime breaks links all over the internet.
- Back-of-envelope: 100M new URLs/day and 10B redirects/day gives about 3,500 peak write QPS and 350,000 peak read QPS, and about 54 TB of storage over 10 years.
- Base62 with 7 characters gives 62^7, about 3.5 trillion codes, which lasts about 95 years at 100M/day.
- The hard parts named up front: collision-free code generation at billions scale, tracking every click without slowing the redirect, and surviving a viral link that suddenly gets ten million hits.

## Links

- [How to Design a URL Shortener](https://cracksystemdesign.substack.com/p/how-to-design-a-url-shortener) — The post has no outbound links; the free part sets out functional and non-functional requirements and the capacity maths (100:1 reads to writes, about 350,000 peak read QPS, 54 TB over ten years, 7-character base62 codes), and the rest of the design is for paid subscribers.

## Packages and tools

- [Bitly](https://bitly.com/) — Commercial link-shortening service used as the model for the system being designed · area: utilities

## Worth learning next

- Code generation options (counter plus base62, pre-allocated ID ranges, hashing with collision checks) and their trade-offs.
- Keeping analytics off the redirect path: fire-and-forget events into Kafka, then aggregate.
- Hot-key handling for a viral link: CDN or edge caching of 301/302 responses and local in-process caches.

## Source

- Issue on the web: https://cracksystemdesign.substack.com/p/how-to-design-a-url-shortener
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26432e0ecb0d4a)
