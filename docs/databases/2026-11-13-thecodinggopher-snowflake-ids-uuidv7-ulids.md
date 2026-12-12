---
title: "Snowflake IDs vs UUIDv7 vs ULIDs"
source: "The Coding Gopher"
date: 2026-11-13
topic: databases
tags: [primary-keys, uuid, b-tree, indexing, postgresql]
link: "https://thecodinggopher.substack.com/p/snowflake-ids-vs-uuidv7-vs-ulids"
gmail_thread: "1a1d190fea430278"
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

## Links

- [Snowflake IDs vs UUIDv7 vs ULIDs](https://thecodinggopher.substack.com/p/snowflake-ids-vs-uuidv7-vs-ulids) — The article itself, which has no outbound content links: it explains why random UUIDv4 keys scatter B-tree inserts, breaks down the bit layouts of Snowflake, UUIDv7 (RFC 9562) and ULID, and covers same-millisecond ordering and when each fits.

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database used for the B-tree discussion; Postgres 18 adds a native uuidv7() function · area: databases-orms
- [MySQL InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-storage-engine.html) — Storage engine whose clustered B-tree primary key suffers from random UUID inserts · area: databases-orms
- [Twitter Snowflake](https://github.com/twitter-archive/snowflake) — Twitter's 2010 ID service: 64-bit IDs from a timestamp, machine ID and sequence (archived) · area: utilities
- [ULID spec](https://github.com/ulid/spec) — Specification for 128-bit, Crockford base32, lexicographically sortable IDs with a monotonic mode · area: utilities
- [Apache ZooKeeper](https://zookeeper.apache.org/) — Named as one way to hand out unique Snowflake machine IDs · area: devops-infra
- [etcd](https://etcd.io/) — Named as another way to assign Snowflake machine IDs · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — StatefulSet ordinals are suggested as a source of machine IDs · area: devops-infra

## Worth learning next

- Migrating a Postgres table from UUIDv4 to UUIDv7 keys and measuring index size and insert latency.
- Generating UUIDv7 in Node.js and handling 64-bit IDs safely with BigInt.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/snowflake-ids-vs-uuidv7-vs-ulids
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1d190fea430278)
