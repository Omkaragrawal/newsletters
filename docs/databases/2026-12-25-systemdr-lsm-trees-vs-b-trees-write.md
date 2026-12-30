---
title: "LSM Trees vs. B-Trees: Where Your Write Actually Goes"
source: "systemdr"
date: 2026-12-25
topic: databases
tags: [lsm-tree, b-tree, write-amplification, rocksdb, storage-engines, bloom-filters]
link: "https://systemdr.systemdrd.com/p/lsm-trees-vs-b-trees-where-your-write"
gmail_thread: "1a2ab414d53074aa"
---

## Summary

A measured comparison of a B+tree engine (LMDB) and an LSM engine (RocksDB) on the same workload: 60,000 random 272-byte keys, committed in batches of 100 with an fsync per commit. The B+tree wrote about 20 bytes to disk per byte stored against about 3 for the LSM, while the B+tree answered cached point reads in about 2 µs against 5 µs. The post explains where each cost comes from (in-place page rewrites versus deferred sorting and compaction), shows how commit size, key order and deletes shift the numbers, and ends with how Meta and Discord chose. The email carries the free part of the post.

## Key takeaways

- Both engines pay to keep keys sorted, just at different times: a B+tree pays at write time by rewriting whole pages (change 272 bytes, rewrite a 4 KB page), an LSM pays later through compaction and on reads. On this bench that was 20x vs 2.9x write amplification, and 2 µs vs 5 µs cached point reads.
- B-tree write amplification depends heavily on key locality and commit size: sequential keys dropped LMDB to 1.76x (below RocksDB's 1.92x); random keys at 2,000 per commit cut it from 17.9x to 8.5x but grew the copy-on-write file to 3x the live data.
- B-tree leaves from random splits sit around 62-69% full (Yao's ln 2 result); RocksDB space amplification was 1.02x until 30% of keys were deleted, then 1.40x from tombstones until a manual compaction.
- Measure below the engine too: the kernel's write_bytes counter showed 4.7x more bytes for LMDB than it passed to pwrite(), because small random page writes get amplified again by filesystem and page-cache granularity; sequential LSM appends matched within 5%.
- LSM reads check memtable, every overlapping L0 file, then one file per level; Bloom filters at 10 bits per key (~1% false positives) skip most of them.
- The LSM failure mode is compaction debt: if ingest outruns compaction, L0 fills, writes are throttled and then stalled, and reads touch more files. It degrades quietly, then falls off a cliff.
- In an interview, answer "which storage engine?" with the write pattern and the amplification you can afford (the RUM conjecture: minimise two of read, update, memory overhead), not a product name.

## Links

- [LSM Trees vs. B-Trees: Where Your Write Actually Goes](https://systemdr.systemdrd.com/p/lsm-trees-vs-b-trees-where-your-write) — The full post with the benchmark and the Meta and Discord examples; the email has no other content links. (not read: from issue text)
- RUM conjecture (Athanassoulis et al., EDBT 2016) — Cited for the read/update/memory trade-off framing. (not read: from issue text; no link in issue)

## Packages and tools

- [LMDB](https://www.symas.com/lmdb) — Copy-on-write B+tree key-value store with 4 KB pages; the B-tree side of the bench. · area: databases-orms
- [RocksDB](https://rocksdb.org/) — LSM-tree storage engine with memtables, SSTs, levelled compaction and Bloom filters; the LSM side. · area: databases-orms
- [MyRocks](https://myrocks.io/) — MySQL on RocksDB; Meta moved its main user database to it from compressed InnoDB and halved storage. · area: databases-orms
- [InnoDB](https://dev.mysql.com/doc/refman/8.0/en/innodb-storage-engine.html) — MySQL's B+tree engine with 16 KB pages and a doublewrite buffer. · area: databases-orms
- [Apache Cassandra](https://cassandra.apache.org/) — LSM-based database whose compaction and tombstone load hurt Discord's 177-node messages cluster. · area: databases-orms
- [ScyllaDB](https://www.scylladb.com/) — Faster LSM engine Discord moved to in 2023, landing on 72 nodes. · area: databases-orms

## Worth learning next

- Compaction strategies (levelled vs tiered) and how to watch compaction debt and write stalls in RocksDB-backed systems, including Kafka Streams state stores.
- How PostgreSQL's heap plus B-tree indexes compare on write amplification (full-page writes, WAL) for the write patterns in your own services.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/lsm-trees-vs-b-trees-where-your-write
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2ab414d53074aa)
