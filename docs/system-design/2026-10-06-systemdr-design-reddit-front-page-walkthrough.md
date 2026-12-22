---
title: "Design Reddit's Front Page — Walkthrough"
source: "System Design Roadmap"
date: 2026-10-06
topic: system-design
tags: [ranking, redis-sorted-sets, kafka, feed-design, system-design-interview]
link: "https://systemdr.systemdrd.com/p/design-reddits-front-page-walkthrough"
gmail_thread: "1a10f44e4766e683"
---

## Summary

A short system design walkthrough of Reddit's front page: keeping ranked lists across thousands of subreddits and millions of voters without recomputing the whole ranking on every vote. It covers the "hot" formula, the vote pipeline, Redis sorted sets per subreddit, the r/all aggregation problem, and separate sets for the new and controversial sorts.

## Key takeaways

- Hot score: `log10(max(abs(ups - downs), 1)) + sign(ups - downs) * seconds_since_epoch / 45000`. The time term makes old posts decay without a cron job; an hour-old post needs about 10x more net upvotes to outrank a brand-new one.
- Votes flow through Kafka to an aggregation worker that updates the post's score, decoupling vote spikes from the ranking store.
- Each subreddit keeps a precomputed Redis ZSET keyed by hot score; a vote re-scores one post with `ZADD`, and reading the front page is `ZREVRANGE ... 0 24`, O(log N) instead of a full sort.
- r/all gets its own ZSET, updated only when a post enters its subreddit's top 1,000, so the global list never competes millions of posts on every vote.
- The "new" tab is just another ZSET per subreddit ordered by `created_at`; "controversial" (many upvotes and many downvotes) is a separate sorted set.

## Packages and tools

- [Redis](https://redis.io/) — In-memory store whose sorted sets (ZSET) hold each ranked list · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event log carrying vote events to aggregation workers · area: messaging-queues

## Worth learning next

- Redis sorted set commands and memory cost at millions of members
- Leaderboard and feed ranking patterns: fan-out on write vs on read

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/design-reddits-front-page-walkthrough
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a10f44e4766e683)
