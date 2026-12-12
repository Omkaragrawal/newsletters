---
title: "Why Lady Gaga's Tweets Broke Twitter's Architecture"
source: "Better Engineering (Better Engineers)"
date: 2026-11-13
topic: system-design
tags: [fanout, news-feed, redis, write-amplification, case-study]
link: "https://betterengineers.substack.com/p/why-lady-gagas-tweets-broke-twitters"
gmail_thread: "1a1d4babfff40d36"
---

## Summary

A case study of Twitter's home-timeline "fanout problem". It explains how the original fanout-on-write design precomputed every user's timeline in Redis so reads were a single list lookup, and why that model broke once celebrity accounts with tens of millions of followers arrived. The email covers the push model and its costs; the hybrid push/pull design that fixed it continues in the full post.

## Key takeaways

- A home timeline is a merged, reverse-chronological stream from every followed account, and had to be assembled in under ~100 ms for hundreds of millions of users.
- Fanout on write (push): on each tweet, read the follower list from the social graph and insert the tweet ID into every follower's Redis timeline list.
- Reads become trivial (one `LRANGE` for top N IDs, then hydrate tweet content): no joins or real-time merging.
- The cost is write amplification proportional to follower count: 1,000 followers means 1,000 Redis writes per tweet, fine for average users.
- Accounts with millions of followers turn one tweet into millions of writes and delay delivery, which is what broke the model.
- The general lesson: pick push vs pull per producer based on fan-out size; the eventual fix was a hybrid of both.

## Links

- [Why Lady Gaga's Tweets Broke Twitter's Architecture](https://betterengineers.substack.com/p/why-lady-gagas-tweets-broke-twitters) — The post itself, which has no outbound references. The free part explains how Twitter precomputed each home timeline in Redis by pushing tweet IDs to every follower, and why accounts with millions of followers made that push model too costly; the hybrid design is behind the paywall.

## Packages and tools

- [Redis](https://redis.io/) — In-memory data store; Twitter kept each user's precomputed home timeline as a Redis list of tweet IDs and read it with `LRANGE`. · area: databases-orms

## Worth learning next

- Designing a news feed with hybrid fanout (push for normal users, pull-and-merge for celebrities).
- Redis data structures for timelines and capped lists, and fanout workers on Kafka.

## Source

- Issue on the web: https://betterengineers.substack.com/p/why-lady-gagas-tweets-broke-twitters
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d4babfff40d36)
