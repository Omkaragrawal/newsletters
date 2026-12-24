---
title: "Pushing software engineering limits with \"napkin math\""
source: "The Pragmatic Engineer"
date: 2026-07-21
topic: system-design
tags: [estimation, benchmarking, vector-search, object-storage, fault-injection, venture-capital]
link: "https://newsletter.pragmaticengineer.com/p/pushing-software-engineering-limits"
gmail_thread: "19f859e3b181426b"
---

## Summary

A write-up of Gergely Orosz's on-stage interview with turbopuffer co-founder Simon Eskildsen at the AI Engineer World's Fair. It covers his path from the informatics olympiad to eight years on Shopify infrastructure (sharding before Black Friday, multi-DC databases, building Toxiproxy), his habit of "napkin math" (knowing roughly 50 hardware and cloud cost numbers by heart and using them to sanity-check benchmarks and designs), and how that math showed search was far more expensive than it needed to be, leading to turbopuffer: vector search on S3 with caching, with Cursor as its first customer. It closes with his six reasons to raise venture capital.

## Key takeaways

- Napkin math gives a first-principles lower bound: three search terms, known posting-list sizes and ~100 GB/s DRAM bandwidth say a query should take ~10 ms; if a benchmark says 10 s, either your model or the benchmark is wrong (often it unknowingly measured a distributed, 100-node query).
- The "first-principle gap" is the interesting part: MySQL did ~5,300 inserts/s against a napkin limit of ~1,000 fsyncs/s, because it groups transactions and merges parallel fsyncs (group commit); the same batching later cut latency and cost for writes on S3.
- Keep a table of cost and latency numbers (a GB of RAM ~$2, a GB of S3 ~2 cents, S3 round trips, spot vs commit pricing) and review designs against it.
- turbopuffer v1 was deliberately simple: cluster the vectors, write each cluster to an S3 file plus a centroids file, query by fetching centroids then the nearest clusters, with plain NGINX caching S3 objects in front; all writes commit to blob storage, so losing every VM loses no data.
- Cursor's indexing and search bill fell from about $80K to $4K a month; a 90%+ cost cut, not 20 to 50%, is what gets attention when entering a crowded market late.
- Toxiproxy sits between the app and its dependencies and is driven by an API to inject latency or outages, so failure handling can be tested in CI without mocking drivers; Shopify still runs it about 12 years later.
- Long tenure teaches you which software ages well: the simple one-to-two-week solution often outlived big multi-team RFC designs. "You cannot cache writes" is why Shopify had to shard.
- Six reasons to raise VC: R&D, growth, founder ego (dangerous, dilutes employees), letting employees sell equity, strategic partners, and M&A. turbopuffer raised under $1M early and passed $100M annual run rate two years later.

## Links

- [Divide-and-conquer algorithm](https://en.wikipedia.org/wiki/Divide-and-conquer_algorithm) — Background on one of the olympiad bootcamp techniques: split a problem into subproblems, solve them recursively and combine. (not read: fetch limit)
- [Dynamic programming](https://en.wikipedia.org/wiki/Dynamic_programming) — Background on the technique the article calls one of the trickiest to master for algorithmic contests. (not read: fetch limit)
- [Simon Eskildsen's blog](https://sirupsen.com/) — His personal site, started in 2010 with short posts on problems he solved, including the IOI write-up and the napkin math series. (not read: fetch limit)
- [Why I'm glad my iPhone broke](https://sirupsen.com/iphone) — His post about switching to a basic phone after breaking his iPhone, which went viral and led to Shopify recruiting him. (not read: fetch limit)
- [Hacker News discussion of the iPhone post](https://news.ycombinator.com/item?id=5109439) — The front-page thread on that post. (not read: fetch limit)
- [MySQL transactions per second vs fsyncs per second](https://sirupsen.com/napkin/problem-10-mysql-transactions-per-second) — The napkin problem where measured inserts beat the fsync-based limit by 5x, explained by group commit. (not read: fetch limit)
- [Napkin math series](https://sirupsen.com/napkin) — Index of his napkin math problems and the reference numbers table. (not read: fetch limit)
- [Log-structured merge-tree](https://en.wikipedia.org/wiki/Log-structured_merge-tree) — The write-optimised storage structure he admits barely reading about before building turbopuffer v1. (not read: fetch limit)
- [Real-world engineering challenges: building Cursor](https://newsletter.pragmaticengineer.com/p/cursor) — The earlier deep dive where Cursor explained moving vector search to turbopuffer to escape repeated manual re-sharding. (not read: fetch limit)
- [Routine vacuuming (PostgreSQL docs)](https://www.postgresql.org/docs/current/routine-vacuuming.html) — Autovacuum not running often enough was Cursor's Postgres problem, pushing queries to heap fetches instead of index scans. (not read: fetch limit)

## Packages and tools

- [turbopuffer](https://turbopuffer.com/) — Serverless vector and full-text search built on object storage with caching; cut Cursor's search bill about 95%. · area: databases-orms
- [Toxiproxy](https://github.com/Shopify/toxiproxy) — TCP proxy with an API for injecting latency, timeouts and outages into integration tests. · area: testing
- [napkin-math](https://github.com/sirupsen/napkin-math) — Table of latency, throughput and cost numbers plus the script that measures them. · area: utilities
- [Unicorn](https://yhbt.net/unicorn/) — Ruby HTTP server he ran behind NGINX in an early blog post. · area: web-frameworks
- [NGINX](https://nginx.org/) — Reverse proxy used as turbopuffer v1's only cache layer in front of S3. · area: http-networking
- [pganalyze](https://pganalyze.com/) — Postgres monitoring used to diagnose Cursor's autovacuum issue. · area: observability
- [tmux](https://github.com/tmux/tmux) — Terminal multiplexer; turbopuffer launched as a single tmux session on one 8-core GCP node. · area: cli-terminal
- [Amazon S3](https://aws.amazon.com/s3/) — Object storage as the durable, cheap base layer for search data. · area: devops-infra

## Worth learning next

- Build your own napkin numbers table for Node.js work (DRAM vs SSD vs network round trip, S3 GET latency and price, Kafka produce latency) and check one existing benchmark against it.
- Group commit and write batching: how Postgres and MySQL amortise fsync, and how Kafka producer batching does the same.
- Add Toxiproxy to an integration test suite to test timeouts and retries against a real database.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/pushing-software-engineering-limits
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f859e3b181426b)
