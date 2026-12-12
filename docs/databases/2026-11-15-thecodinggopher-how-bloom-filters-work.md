---
title: "How Bloom Filters Actually Work"
source: "The Coding Gopher"
date: 2026-11-15
topic: databases
tags: [bloom-filters, data-structures, lsm-trees, redis, caching]
link: "https://thecodinggopher.substack.com/p/how-bloom-filters-actually-work"
gmail_thread: "1a1dbdf6f4df9dda"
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

## Links

- [How Bloom Filters Actually Work](https://thecodinggopher.substack.com/p/how-bloom-filters-actually-work) — The article itself; it has no outbound references. It builds a Bloom filter from a bit array and k hash positions, shows a short Python version, derives the sizing formulas, and tours real uses in storage engines, CDNs, Redis, Postgres and Spark before listing alternatives such as counting, cuckoo and ribbon filters.

## Packages and tools

- [hashlib](https://docs.python.org/3/library/hashlib.html) — Python standard-library hashing module used in the article's sample implementation. · area: utilities
- [xxHash](https://github.com/Cyan4973/xxHash) — Very fast non-cryptographic hash, recommended for production Bloom filters. · area: utilities
- [MurmurHash](https://github.com/aappleby/smhasher) — Fast non-cryptographic hash family (repo hosts MurmurHash3), the other suggested hash for filters. · area: utilities
- [RocksDB](https://rocksdb.org/) — LSM key-value store that keeps a Bloom (or Ribbon) filter per SSTable to skip disk reads. · area: databases-orms
- [LevelDB](https://github.com/google/leveldb) — Embedded LSM store that also uses per-table Bloom filters. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — LSM database whose bloom_filter_fp_chance table option sets the filter's false-positive rate. · area: databases-orms
- [ScyllaDB](https://www.scylladb.com/) — Cassandra-compatible database using the same per-SSTable filters. · area: databases-orms
- [Apache HBase](https://hbase.apache.org/) — Hadoop wide-column store with Bloom filters on its store files. · area: databases-orms
- [Redis](https://redis.io/) — In-memory data store; Redis Stack adds Bloom filter commands BF.ADD and BF.EXISTS. · area: databases-orms
- [RedisBloom](https://github.com/RedisBloom/RedisBloom) — Redis module that provides the Bloom, cuckoo and other probabilistic data types behind the BF.* commands. · area: databases-orms
- [PostgreSQL bloom extension](https://www.postgresql.org/docs/current/bloom.html) — Contrib index type that builds a Bloom-filter signature over several columns for equality queries. · area: databases-orms
- [Apache Spark](https://spark.apache.org/) — Distributed processing engine that pushes Bloom filters from one join side down to the other side's scan. · area: databases-orms

## Worth learning next

- Redis Bloom filters in a Node.js service for "already seen" or dedup checks.
- LSM-tree storage engines and read amplification.
- Kafka consumer deduplication strategies using probabilistic structures.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-bloom-filters-actually-work
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1dbdf6f4df9dda)
