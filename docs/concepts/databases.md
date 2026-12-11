---
title: "Databases: concepts"
topic: databases
updated: 2026-12-12
---

# Databases

What the archive teaches about databases: how storage engines lay data out, how MVCC and isolation levels behave in Postgres and MySQL, keys and indexing, replication and quorum consistency, sharding, safe schema changes, and how to choose between Postgres, MySQL, MongoDB, DynamoDB, Redis and edge SQLite. It draws on all 26 notes in `databases/` plus 12 related notes from system-design, architecture, devops-observability and nodejs. The centre of gravity is Postgres internals, which fits a Node.js backend on RDS.

## Key ideas

### Storage engines: pages, WAL, B-trees and LSM trees
- Databases read and write whole pages, never single rows: a lookup pulls the page into the buffer pool. Default page sizes are 8 KB (Postgres, SQL Server, Oracle), 16 KB (InnoDB), 32 KB (WiredTiger). Narrow rows mean more useful rows per I/O; if a query touches many pages to do a little work, revisit the model.
  Sources: [Database pages deep dive](../databases/2026-12-07-hnasr-database-pages-deep-dive.md)
- The write-ahead log makes commits cheap: one sequential WAL append plus one fsync per commit, shared across concurrent transactions by group commit. A dirty page cannot reach disk until the WAL up to its LSN is flushed. Postgres needs only redo (MVCC hides uncommitted work); InnoDB uses redo plus undo.
  Sources: [Write-ahead logging](../databases/2026-11-22-thecodinggopher-write-ahead-logging-wal.md)
- The durability knobs differ in kind: `synchronous_commit = off` can lose roughly the last 600 ms of commits on a crash but never corrupts data; `fsync = off` can corrupt the cluster. Checkpoints (every 5 min or 1 GB of WAL by default) trigger full-page writes that inflate WAL; busy systems raise `max_wal_size` to 10 GB or more.
  Sources: [Write-ahead logging](../databases/2026-11-22-thecodinggopher-write-ahead-logging-wal.md)
- B+trees (Postgres, InnoDB) need 3-4 levels for billions of rows, so a point lookup is about one disk read; each write rewrites a page at a random location and splits leave pages 50-70% full. LSM trees (RocksDB, Cassandra) append to a WAL and memtable, flush to immutable SSTables and compact in the background.
  Sources: [B-trees vs LSM trees](../databases/2026-11-14-thecodinggopher-b-trees-vs-lsm-trees.md)
- You cannot minimise write, read and space amplification together. Leveled compaction writes 10-30x but keeps reads and space tight; size-tiered writes less but can need about 2x disk. Default to B-tree stores for read-heavy OLTP with range queries; choose LSM for append-mostly events, metrics and logs.
  Sources: [B-trees vs LSM trees](../databases/2026-11-14-thecodinggopher-b-trees-vs-lsm-trees.md)
- Bloom filters are what keep LSM reads cheap: per-SSTable filters answer "definitely not here" without touching disk. Rule of thumb: about 10 bits per key gives about 1% false positives, and every extra ~4.8 bits per key cuts that 10x; size depends on key count, not key size, and you must know the count up front.
  Sources: [How Bloom filters work](../databases/2026-11-15-thecodinggopher-how-bloom-filters-work.md), [Distributed key-value store design](../system-design/2026-12-03-systemdesignone-design-distributed-key-value-store.md)
- Row stores pack whole rows per page (good for OLTP writes); column stores pack one column per page (good for aggregates). Datadog's metrics engine gets its speed from partitioning by time and series ID and streaming Arrow batches between stages: about 420 ms on 4 cores down to 42 ms on 16 in a local benchmark.
  Sources: [Database pages deep dive](../databases/2026-12-07-hnasr-database-pages-deep-dive.md), [Datadog metrics query](../databases/2026-12-07-hungrymindsdev-datadog-metrics-query-420ms-to-42ms.md)

### MVCC, transactions and isolation
- Postgres MVCC stamps every tuple with `xmin` and `xmax`; an UPDATE marks the old version dead and inserts a new one. Readers never block writers, but dead tuples pile up until VACUUM reclaims them. Plain VACUUM makes space reusable; VACUUM FULL shrinks files under an exclusive lock (use pg_repack online).
  Sources: [How Postgres MVCC works](../databases/2026-11-12-thecodinggopher-how-postgres-mvcc-works.md), [Postgres vs MySQL](../databases/2026-10-14-designgurus-postgresql-vs-mysql-trade-offs.md)
- Autovacuum triggers at 50 rows plus 20% of the table, which is far too late for huge hot tables: lower `autovacuum_vacuum_scale_factor` per table. One long-open or idle-in-transaction session blocks cleanup for the whole database, so set `idle_in_transaction_session_timeout` and alert on old transactions.
  Sources: [How Postgres MVCC works](../databases/2026-11-12-thecodinggopher-how-postgres-mvcc-works.md), [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md)
- HOT (heap-only tuple) updates skip index writes when no indexed column changes and the page has room, thanks to the page's item-pointer indirection. Avoid indexing frequently updated columns, lower `fillfactor` (around 85) on update-heavy tables, and watch the HOT ratio.
  Sources: [How Postgres MVCC works](../databases/2026-11-12-thecodinggopher-how-postgres-mvcc-works.md), [Database pages deep dive](../databases/2026-12-07-hnasr-database-pages-deep-dive.md)
- Defaults differ: Postgres is READ COMMITTED (snapshot per statement), InnoDB is REPEATABLE READ. Postgres REPEATABLE READ is snapshot isolation and raises a serialization error on a lost update; InnoDB REPEATABLE READ silently overwrites.
  Sources: [Isolation levels and five anomalies](../databases/2026-11-23-thecodinggopher-isolation-levels-five-anomalies.md)
- Lost updates have isolation-independent fixes: `SET x = x + 1`, `SELECT ... FOR UPDATE`, or a version column checked in the WHERE clause. Write skew needs SERIALIZABLE, explicit locks on the rows you read, or a database constraint. Postgres SERIALIZABLE aborts with SQLSTATE 40001, so the app needs a retry loop.
  Sources: [Isolation levels and five anomalies](../databases/2026-11-23-thecodinggopher-isolation-levels-five-anomalies.md), [How systems lose data silently](../databases/2026-11-27-designgurus-distributed-system-loses-data-silently.md)
- Postgres can be the queue: `SELECT ... FOR UPDATE SKIP LOCKED` lets many workers each claim a different row without a broker.
  Sources: [Airbnb query replay digest](../databases/2026-10-12-hungrymindsdev-airbnb-db-migrations-production-traffic.md)

### Keys, indexes and query performance
- Random UUIDv4 keys scatter inserts across B-tree leaves: more page splits, half-empty pages and indexes bigger than the data, and InnoDB (which stores rows in the primary key tree) suffers most. UUIDv7 is the default fix (fits a `uuid` column; native `uuidv7()` in Postgres 18); Snowflake IDs fit in 64 bits but need unique machine IDs; ULIDs sort as strings.
  Sources: [Snowflake, UUIDv7, ULID](../databases/2026-11-13-thecodinggopher-snowflake-ids-uuidv7-ulids.md), [Postgres vs MySQL](../databases/2026-10-14-designgurus-postgresql-vs-mysql-trade-offs.md)
- Time-ordered IDs leak creation time, so keep fully random values for reset tokens and invite codes. Send 64-bit IDs to browsers as strings: JavaScript numbers lose precision past 2^53.
  Sources: [Snowflake, UUIDv7, ULID](../databases/2026-11-13-thecodinggopher-snowflake-ids-uuidv7-ulids.md)
- Find slow queries by total time (calls x average) from `pg_stat_statements`, not by the single slowest query, and read plans with `EXPLAIN (ANALYZE, BUFFERS)`. Separate "busy" (CPU, I/O) from "waiting" (locks, connections).
  Sources: [Why your database is slow](../databases/2026-11-17-designgurus-why-your-database-is-slow.md), [Scaling bottlenecks](../system-design/2026-10-15-designgurus-10-scaling-bottlenecks-backend.md)
- Indexes are defeated by functions on columns, leading-wildcard LIKE, implicit casts, wrong composite order and low selectivity. Put equality columns first, then the range or sort column (e.g. `(project_id, created_at DESC)`), and build with `CREATE INDEX CONCURRENTLY`. Postgres offers GIN, GiST, BRIN, partial and covering indexes; InnoDB is mostly B-tree.
  Sources: [Why your database is slow](../databases/2026-11-17-designgurus-why-your-database-is-slow.md), [Scaling bottlenecks](../system-design/2026-10-15-designgurus-10-scaling-bottlenecks-backend.md), [Postgres vs MySQL](../databases/2026-10-14-designgurus-postgresql-vs-mysql-trade-offs.md)
- N+1 queries never show up in the slow log; detect them by counting queries per request and fix with batching (`WHERE id IN (...)`, DataLoader).
  Sources: [Why your database is slow](../databases/2026-11-17-designgurus-why-your-database-is-slow.md)
- Postgres forks a process per connection, so pool sizes must be counted against `max_connections` (leave 20-30 spare) and fronted by PgBouncer; bigger pools usually make exhaustion worse. Transaction-mode PgBouncer breaks session features like prepared statements and advisory locks. Never hold a transaction open across a network call.
  Sources: [Postgres vs MySQL](../databases/2026-10-14-designgurus-postgresql-vs-mysql-trade-offs.md), [Scaling bottlenecks](../system-design/2026-10-15-designgurus-10-scaling-bottlenecks-backend.md), [On-call guide](../devops-observability/2026-11-26-designgurus-backend-on-call-guide-12-incidents.md)

### Replication, quorums and consistency
- Async replication always lags; the design question is which reads may be stale (feeds, counts) and which may not (a user's own edits, balances, permissions). Read-your-writes options: read from the leader for a window after writing, always read your own data from the leader, or return a log position on write and let a follower answer only once it has caught up.
  Sources: [Replication lag and read-your-writes](../databases/2026-12-02-systemdr-replication-lag-read-your-writes.md)
- Async replication plus failover loses the lag window of committed writes. For data of record use semi-sync or consensus, cap allowed lag and promote the most advanced replica.
  Sources: [How systems lose data silently](../databases/2026-11-27-designgurus-distributed-system-loses-data-silently.md)
- Quorums: with W + R > N every read set overlaps every write set (N=3, W=R=2 is the balanced choice). Waiting for all N makes write latency equal to the slowest replica, so p50 becomes p99; W=1 is only as durable as one node. Stale reads after an acked write usually mean the configuration allows them.
  Sources: [Quorum reads and writes](../databases/2026-10-12-systemdesignprimer-quorum-reads-writes.md), [Quorum and majority](../system-design/2026-10-29-designgurus-quorum-read-write-majority.md)
- Sloppy quorums take W acks from any healthy nodes on the ring and park hinted writes for the real owners, which buys write availability but gives up the overlap guarantee. Cassandra counts hints only at consistency level ANY; Riak is sloppy by default. Fine for a shopping cart, not a balance.
  Sources: [Sloppy quorums and hinted handoff](../databases/2026-12-10-sdcourse-sloppy-quorums-hinted-handoff.md)
- Choose consistency per request: eventual for counters and presence, bounded staleness (a stated maximum age) as a sensible default, session tokens for read-your-writes, strong for ledgers. Strongly consistent cross-region writes pay at least one round trip (60-150 ms+).
  Sources: [Tunable consistency levels](../databases/2026-11-26-sdcourse-tunable-consistency-levels.md), [PACELC](../system-design/2026-11-03-systemdesignprimer-pacelc-theorem.md)
- Last-write-wins with clock skew silently discards newer writes. Prefer version vectors, CRDTs, hybrid logical clocks or a single writer per key, and fencing tokens against split brain.
  Sources: [How systems lose data silently](../databases/2026-11-27-designgurus-distributed-system-loses-data-silently.md), [CRDTs](../system-design/2026-11-19-sdcourse-crdts-conflict-free-replicated-data-types.md)
- Changing two keys on two partitions together needs a cross-partition protocol such as two-phase commit; the commit point is the fsync of the coordinator's decision, and a participant that voted YES must honour it after a reboot.
  Sources: [Cross-partition transactions](../system-design/2026-12-03-sdcourse-cross-partition-transactions.md)

### Partitioning and sharding
- Partitioning on one node (range, hash, list, composite) helps pruning and lets you drop old partitions instead of mass DELETEs, but adds no capacity or availability. Sharding spreads data across nodes and is costly and hard to undo, so exhaust indexing, caching, read replicas, vertical scaling and archiving first.
  Sources: [Sharding vs partitioning vs replication](../databases/2026-11-03-designgurus-sharding-vs-partitioning-vs-replication.md)
- A good shard key has high cardinality, even data and traffic, matches common queries and never changes; timestamps, countries and booleans are bad keys. Consistent hashing with virtual nodes moves about 1/N of keys when a node is added. Cross-shard joins become scatter-gather with growing tail latency, so co-locate related rows.
  Sources: [Sharding vs partitioning vs replication](../databases/2026-11-03-designgurus-sharding-vs-partitioning-vs-replication.md), [Hot keys and hot partitions](../system-design/2026-11-24-designgurus-prevent-hot-keys-hot-partitions.md)
- Slack on Vitess: sharding messages by channel spread load far better than by workspace, because customers vary enormously in size. Live resharding copies a shard with VReplication and cuts over in under a second. They chose the technology the team could operate over "better" alternatives. Numbers: 2.3M QPS peak, 2 ms median, 11 ms p99, about 1 ms of proxy overhead.
  Sources: [Slack scaled MySQL with Vitess](../databases/2026-11-06-betterengineers-slack-scaled-mysql-vitess.md)

### Changing schemas and data safely
- The danger in a migration is often acquiring the lock, not running the DDL: an `ALTER TABLE` queued behind a slow query makes every new query queue behind it. Always set `lock_timeout` (2-5 s) and `statement_timeout` on migration sessions and retry with backoff.
  Sources: [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md)
- Every schema state must work with both the previous and next app version. Expand (add), migrate (dual-write, backfill, verify, switch reads), contract (drop only when no code or rollback target uses it), each as a separate deploy. The same rule is what makes blue-green and rolling deploys safe with a shared database.
  Sources: [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md), [Blue-green deployment](../devops-observability/2026-12-10-betterengineers-blue-green-deployment-zero-downtime.md)
- Big store migrations follow the same shape: start with a low-stakes table, double-write, backfill, double-read and diff, then switch.
  Sources: [Slack scaled MySQL with Vitess](../databases/2026-11-06-betterengineers-slack-scaled-mysql-vitess.md)
- Test upgrades with real traffic: Airbnb captures queries at the ProxySQL layer and replays them with original concurrency; a MySQL 5.7 to 8.0 replay found a query going from 0.03 s to 2.6 s that synthetic benchmarks missed.
  Sources: [Airbnb query replay digest](../databases/2026-10-12-hungrymindsdev-airbnb-db-migrations-production-traffic.md)
- A declarative `schema.sql` as the single source of truth, migrations checked against a shadow database, explicit approval for drops and locks, and a lock file that makes conflicting schema PRs collide in git rather than production. The author argues plain SQL also works better for coding agents than ORM DSLs.
  Sources: [Feeding agents raw SQL](../databases/2026-11-25-bytes-feeding-your-agents-raw-sql.md)

### Choosing a store
- Postgres vs MySQL: Postgres has richer index types, heap storage that is less sensitive to primary-key choice and WAL-based replication, but needs a pooler; InnoDB has cheaper connections, clustered primary keys and binlog replication.
  Sources: [Postgres vs MySQL](../databases/2026-10-14-designgurus-postgresql-vs-mysql-trade-offs.md)
- MongoDB vs DynamoDB: MongoDB models by embedding what is read together and bounded (16 MB documents) and lets indexes evolve with queries; DynamoDB requires listing every access pattern first and designing partition and sort keys (often single-table design) around them, with a 400 KB item limit. DynamoDB stays predictable at scale but new access patterns are expensive; choosing it is choosing AWS.
  Sources: [MongoDB vs DynamoDB](../databases/2026-12-04-designgurus-mongodb-vs-dynamodb-scenarios.md)
- Redis is a working set, not a ledger: pick the structure per problem (sorted set for leaderboards and sliding-window rate limits, hash for sessions, list with blocking pop for job queues, HyperLogLog for distinct counts), `SET key value NX EX 30` for locks, and LMOVE plus a watchdog for crash-safe queues.
  Sources: [Redis data types](../databases/2026-10-12-designgurus-redis-data-types-explained.md), [Redis vs Postgres vs Kafka for state](../architecture/2026-11-20-designgurus-redis-vs-postgres-vs-kafka-state.md)
- Edge SQLite (Cloudflare D1, Turso/libSQL) gives microsecond local reads and a database per tenant, but writes go to a single primary. D1 is tied to Workers (no public SQL endpoint); Turso connects from any runtime including Node.js. Cold starts on new edge nodes can make p95 worse than a regional database. Start with one read-heavy table.
  Sources: [Edge SQL and data gravity](../databases/2026-12-07-thebackenddevelopers-edge-sql-data-gravity.md), [The edge database revolution](../databases/2026-10-26-thebackenddevelopers-edge-database-revolution.md), [D1: millions of databases](../databases/2026-10-19-hungrymindsdev-d1-millions-of-databases-edge.md)
- D1's control-plane design generalises: keep the hot query path free of central dependencies, let CRUD depend on a single-region store, and use heartbeats (every 30 s) to heal orphaned resources. `node:sqlite` is now stable in Node 27, so embedded SQLite no longer needs a native addon.
  Sources: [D1: millions of databases](../databases/2026-10-19-hungrymindsdev-d1-millions-of-databases-edge.md), [Node sqlite stable](../nodejs/2026-11-26-node-weekly-649-node-sqlite-stable.md)
- Graph databases: pointer-chasing engines slow down on multi-hop queries; FalkorDB uses sparse-matrix multiplication instead and reports much lower tail latency than Neo4j (vendor numbers). Graphs complement vector search for multi-hop agent questions.
  Sources: [Why your graph database is slow](../databases/2026-12-04-avichawla-why-your-graph-database-is-slow.md)

## Common pitfalls
- Leaving a transaction open (idle in transaction, or across an HTTP call): it blocks vacuum, holds locks, stalls migrations and exhausts pools. Set timeouts and alert on the oldest transaction. Sources: [How Postgres MVCC works](../databases/2026-11-12-thecodinggopher-how-postgres-mvcc-works.md), [On-call guide](../devops-observability/2026-11-26-designgurus-backend-on-call-guide-12-incidents.md)
- Running DDL without `lock_timeout`, so a waiting ALTER freezes all traffic on the table. Sources: [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md)
- Renames, drops or new NOT NULL columns in one deploy while old code is still running. Use expand-and-contract. Sources: [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md)
- Random UUIDv4 primary keys on large, write-heavy tables. Use UUIDv7 or another time-ordered ID. Sources: [Snowflake, UUIDv7, ULID](../databases/2026-11-13-thecodinggopher-snowflake-ids-uuidv7-ulids.md)
- Read-modify-write in application code (read balance, add, write back): lost updates, silently on InnoDB. Use atomic SQL updates, row locks or a version column. Sources: [Isolation levels and five anomalies](../databases/2026-11-23-thecodinggopher-isolation-levels-five-anomalies.md)
- Reading your own write from a lagging replica, so users see their edit disappear. Route those reads to the leader or use a version token. Sources: [Replication lag and read-your-writes](../databases/2026-12-02-systemdr-replication-lag-read-your-writes.md)
- Trusting durability settings chosen long ago for latency (async replication, `synchronous_commit`, Redis AOF interval, write-behind caches) without crash-testing them. Sources: [How systems lose data silently](../databases/2026-11-27-designgurus-distributed-system-loses-data-silently.md), [Cache write strategies](../system-design/2026-11-05-systemdr-cache-writes-write-through-back-around.md)
- Sharding too early, or by the obvious key (tenant/workspace) when tenant sizes are skewed. Sources: [Sharding vs partitioning vs replication](../databases/2026-11-03-designgurus-sharding-vs-partitioning-vs-replication.md), [Slack scaled MySQL with Vitess](../databases/2026-11-06-betterengineers-slack-scaled-mysql-vitess.md)
- Wrapping indexed columns in functions or casts, which silently turns index scans into sequential scans. Sources: [Why your database is slow](../databases/2026-11-17-designgurus-why-your-database-is-slow.md)
- Undersized Bloom filters: doubling the keys beyond plan takes the false-positive rate from about 1% to about 15%. Sources: [How Bloom filters work](../databases/2026-11-15-thecodinggopher-how-bloom-filters-work.md)

## Open questions
- Notes give different default strategies for read freshness: bounded staleness as "often the right default" versus routing to the leader or version tokens. Which fits a fintech API with read replicas is worth deciding per endpoint. Sources: [Tunable consistency levels](../databases/2026-11-26-sdcourse-tunable-consistency-levels.md), [Replication lag and read-your-writes](../databases/2026-12-02-systemdr-replication-lag-read-your-writes.md)
- Vendor and single-benchmark numbers (FalkorDB vs Neo4j, Datadog's 10x on a local benchmark) are unverified. Sources: [Why your graph database is slow](../databases/2026-12-04-avichawla-why-your-graph-database-is-slow.md), [Datadog metrics query](../databases/2026-12-07-hungrymindsdev-datadog-metrics-query-420ms-to-42ms.md)
- Which DDL rewrites a table depends on the exact Postgres or MySQL version; the migrations note says to check your version's docs rather than trust general rules. Worth testing on your RDS version. Sources: [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md)
- The "ORMs kneecap agents" claim is an opinion from one tool's author, not a measured result. Sources: [Feeding agents raw SQL](../databases/2026-11-25-bytes-feeding-your-agents-raw-sql.md)
- The edge-database notes are enthusiastic but each lists cold-start, multi-writer and key-rotation problems; no note shows a write-heavy production case. Sources: [The edge database revolution](../databases/2026-10-26-thebackenddevelopers-edge-database-revolution.md)
- Worth testing yourself: run two concurrent "decrement balance" transactions under READ COMMITTED and REPEATABLE READ in Postgres and watch which one errors.

## What to learn next
1. Inspect MVCC directly: `SELECT ctid, xmin, xmax, *` before and after updates, then watch `n_dead_tup` and the HOT ratio on a busy table. Start with [How Postgres MVCC works](../databases/2026-11-12-thecodinggopher-how-postgres-mvcc-works.md) and [Database pages deep dive](../databases/2026-12-07-hnasr-database-pages-deep-dive.md).
2. Reproduce lost update and write skew in Postgres from a Node.js script, then fix each with atomic SQL, `FOR UPDATE` and SERIALIZABLE plus a 40001 retry loop. Read [Isolation levels and five anomalies](../databases/2026-11-23-thecodinggopher-isolation-levels-five-anomalies.md).
3. Turn on `pg_stat_statements`, rank your service's queries by total time and fix the top three with `EXPLAIN (ANALYZE, BUFFERS)`. Read [Why your database is slow](../databases/2026-11-17-designgurus-why-your-database-is-slow.md).
4. Write one expand-and-contract migration end to end with `lock_timeout`, a backfill job and a separate contract deploy. Read [Zero-downtime migrations](../databases/2026-12-01-designgurus-zero-downtime-database-migrations.md).
5. Learn the WAL well enough to run logical decoding into Kafka (Debezium), which ties into the Kafka page. Read [Write-ahead logging](../databases/2026-11-22-thecodinggopher-write-ahead-logging-wal.md).
6. Add read-your-writes routing for a user's own data on an RDS read replica setup. Read [Replication lag and read-your-writes](../databases/2026-12-02-systemdr-replication-lag-read-your-writes.md).
7. Model one service's access patterns for DynamoDB single-table design and compare it with the Postgres schema. Read [MongoDB vs DynamoDB](../databases/2026-12-04-designgurus-mongodb-vs-dynamodb-scenarios.md).
8. For system design interviews, be able to explain B-tree vs LSM, quorums and sloppy quorums from memory. Read [B-trees vs LSM trees](../databases/2026-11-14-thecodinggopher-b-trees-vs-lsm-trees.md) and [Sloppy quorums and hinted handoff](../databases/2026-12-10-sdcourse-sloppy-quorums-hinted-handoff.md).
