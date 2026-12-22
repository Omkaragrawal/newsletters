---
title: "10 Distributed Systems Algorithms Every Senior Engineer Should Know"
source: "System Design Nuggets"
date: 2026-09-20
topic: system-design
tags: [consistent-hashing, bloom-filters, rate-limiting, retries, distributed-systems, system-design-interview]
link: "https://designgurus.substack.com/p/10-top-system-design-algorithms-every"
gmail_thread: "1a0bbf94330a230e"
---

## Summary

The post argues that senior system design answers explain the algorithms inside the boxes (cache, rate limiter, replicas), not just the boxes. It promises ten algorithms, each with the problem, mechanism, trade-off, real systems and interview phrasing. The email covers consistent hashing, Bloom filters, token and leaky buckets in full and is cut off at the start of exponential backoff with jitter, so the other six (including consensus and conflict resolution) are not covered here.

## Key takeaways

- Modulo hashing remaps almost every key when the node count changes; consistent hashing on a ring remaps about 1/N of keys, and 100-200 virtual nodes per physical node even out ownership and spread rebalancing across many nodes.
- Redis Cluster's 16,384 hash slots are a discrete form of consistent hashing; Cassandra uses vnodes.
- A Bloom filter answers "definitely not" or "probably yes": with optimal k = (m/n)·ln 2, a 1% false-positive rate needs about 9.6 bits per item (about 1.2 MB per million keys), and it cannot delete items unless you use a counting variant.
- Put a Bloom filter in front of an expensive lookup (BigTable and Cassandra do this per SSTable) to skip disk reads for missing keys.
- Token bucket allows bursts up to capacity B while enforcing refill rate R, which suits human-driven API traffic; leaky bucket queues and drains at a fixed rate, which suits protecting a downstream that needs smooth load.
- For a fleet-wide limiter keep bucket state in Redis and do refill, check and decrement in one Lua script so concurrent requests cannot both spend the same token.

## Links

- [10 Distributed Systems Algorithms Every Senior Engineer Should Know](https://designgurus.substack.com/p/10-top-system-design-algorithms-every) — The post itself; the email stops at algorithm 4 (not read: from issue text).

## Packages and tools

- [Apache Cassandra](https://cassandra.apache.org/) — Uses consistent hashing with vnodes and per-SSTable Bloom filters · area: databases-orms
- [Redis Cluster](https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/) — Shards keys over 16,384 hash slots; plain Redis plus Lua scripts back distributed rate limiters · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — Originally used consistent hashing for partition assignment · area: databases-orms

## Worth learning next

- Write a token-bucket limiter for an Express or Fastify API with a Redis Lua script and test it under concurrent requests.
- Exponential backoff with full jitter and retry budgets, the part this email cut off.

## Source

- Issue on the web: https://designgurus.substack.com/p/10-top-system-design-algorithms-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0bbf94330a230e)
