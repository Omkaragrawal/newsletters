---
title: "How Bloom Filters Actually Work"
source: "The Coding Gopher"
date: 2026-11-15
topic: databases
tags: [bloom-filters, data-structures, lsm-trees, redis, caching]
link: "https://thecodinggopher.substack.com/p/how-bloom-filters-actually-work"
---

## Summary

An explainer on Bloom filters: a bit array plus k hash functions that answers "definitely not present" or "probably present". It shows a short implementation, the sizing math, where real systems use them (LSM-tree databases, CDNs, Redis, Postgres, distributed joins), and alternatives when you need deletes or smaller filters.

## Key takeaways

- Add sets k bits; lookup checks k bits. False positives are possible, false negatives are not, so the filter guards an expensive check.
- Derive k positions from two hashes (h1 + i*h2); production filters use fast hashes like xxHash or MurmurHash and keep the k bits in one cache line.
- Rule of thumb: about 10 bits per key gives about 1% false positives, and each extra ~4.8 bits per key cuts that by 10x; size is independent of key size.
- You must know n up front; doubling the keys beyond plan pushes the rate from ~1% to ~15%. Scalable Bloom filters chain new filters.
- Used per SSTable in RocksDB, Cassandra (bloom_filter_fp_chance) and HBase; CDNs use them to skip caching one-hit wonders; Redis has BF.ADD/BF.EXISTS; Postgres has a bloom index extension; Spark pushes join-side filters to scans.
- No deletes or listing; counting Bloom filters (3-4x memory), cuckoo filters (deletes), and ribbon/xor filters (about 30% smaller but built once) are alternatives.

## Worth learning next

- Redis Bloom filters in a Node.js service for "already seen" or dedup checks.
- LSM-tree storage engines and read amplification.
- Kafka consumer deduplication strategies using probabilistic structures.
