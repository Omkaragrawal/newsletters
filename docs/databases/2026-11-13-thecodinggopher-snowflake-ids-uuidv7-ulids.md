---
title: "Snowflake IDs vs UUIDv7 vs ULIDs"
source: "The Coding Gopher"
date: 2026-11-13
topic: databases
tags: [primary-keys, uuid, b-tree, indexing, postgresql]
link: "https://thecodinggopher.substack.com/p/snowflake-ids-vs-uuidv7-vs-ulids"
---

## Summary

Explains why random UUIDv4 primary keys slow inserts and bloat B-tree indexes, and compares the three time-ordered alternatives: Snowflake IDs, UUIDv7 and ULIDs. All three put a millisecond timestamp first so inserts append to the rightmost index page, but they differ in size, coordination needs, same-millisecond ordering and text format.

## Key takeaways

- Random keys land on random B-tree leaf pages: more disk reads once the index exceeds memory, more page splits, half-empty pages and indexes larger than the data. Time-ordered keys keep inserts on one hot page.
- Snowflake: 64-bit (41-bit ms timestamp, 10-bit machine ID, 12-bit sequence) gives ~69.7 years, 1,024 generators, 4,096 IDs/ms each, but needs unique machine IDs (etcd, ZooKeeper, StatefulSet ordinal) and clock-rollback handling.
- Send Snowflake IDs to browsers as strings: 19-digit integers lose precision in a JavaScript number.
- UUIDv7 (RFC 9562): 48-bit ms timestamp + 74 random bits, no coordination, fits existing `uuid` columns; Postgres 18 has native `uuidv7()`. The default choice for new systems and the drop-in fix for UUIDv4.
- ULID: 128 bits as 26 Crockford base32 chars that sort correctly as strings; good for logs, URLs and object keys, but store as 16-byte binary where possible. Monotonic mode increments within a millisecond.
- All three leak creation time (Snowflake also leaks the machine); keep fully random values for reset tokens and invite codes.

## Worth learning next

- Migrating a Postgres table from UUIDv4 to UUIDv7 keys and measuring index size and insert latency.
- Generating UUIDv7 in Node.js and handling 64-bit IDs safely with BigInt.
