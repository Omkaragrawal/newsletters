---
title: "System Design Interview: URL Shortener"
source: "The Coding Gopher"
date: 2026-09-30
topic: system-design
tags: [url-shortener, base62, caching, system-design-interview, sharding]
link: "https://thecodinggopher.substack.com/p/designing-a-url-shortener"
gmail_thread: "1a0eef846fa99176"
---

## Summary

A walkthrough of the classic URL shortener interview question. It starts with requirements (short-code generation, redirects, optional custom aliases and expiry; low-latency, highly available, ~100:1 read-heavy), compares three code-generation approaches (base62 of a unique ID, truncated hash with collision handling, pre-generated key pool), then covers the data model, the cache-first redirect path, 301 vs 302, scaling with replicas, sharding, edge caching and rate limiting, and extras like async analytics and malicious-URL checks. Includes a sponsor block.

## Key takeaways

- Base62 over a unique ID (from a counter or a Snowflake-style generator) avoids collisions; 6 characters give about 56 billion codes.
- Truncated hashes need a collision strategy (check and re-hash with a salt or extend); a pre-generated key pool avoids both collisions and on-the-fly computation but must be refilled.
- Serve redirects cache-first with LRU eviction; link popularity is roughly Zipfian, so a small cache absorbs most traffic.
- Use 302 if you need click tracking or the ability to change destinations; 301 lets browsers cache and cuts load but loses both.
- Push click analytics to a queue and process asynchronously so the redirect path stays fast.
- Rate limit the create endpoint per user or IP, and screen submitted URLs to avoid becoming an open redirect for phishing.

## Links

- [System Design Interview: URL Shortener](https://thecodinggopher.substack.com/p/designing-a-url-shortener) — the post itself; sponsor links omitted.

## Worth learning next

- Snowflake-style distributed ID generation.
- Consistent hashing for sharding key-value data.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/designing-a-url-shortener
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0eef846fa99176)
