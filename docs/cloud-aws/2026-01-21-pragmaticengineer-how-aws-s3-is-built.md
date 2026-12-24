---
title: "How AWS S3 is built"
source: "The Pragmatic Engineer"
date: 2026-01-21
topic: cloud-aws
tags: [aws, distributed-systems, durability, consistency, formal-methods, vector-search]
link: "https://newsletter.pragmaticengineer.com/p/how-aws-s3-is-built"
gmail_thread: "19be1bd29e116f76"
---

## Summary

A podcast episode in which Gergely Orosz talks with Mai-Lan Tomsen Bukovec, AWS VP of Data and Analytics, who has run Amazon S3 for more than a decade. The email lists ten lessons: S3's scale, how it moved from eventual to strong consistency without raising cost or hurting availability, the gradual rewrite of hot request-path code in Rust, how 11 nines of durability is continuously measured, formal methods run on every check-in to the consistency-critical index subsystem, correlated failures as the main threat, roughly 200 microservices behind each regional endpoint, how S3 Vectors does nearest-neighbour search at billions of vectors, crash consistency as a design habit, and the principle that scale must be to your advantage.

## Key takeaways

- S3 reached strong consistency with a replicated journal (nodes chained so writes flow through each in order) plus a cache-coherency protocol with a "failure allowance" that keeps serving while some servers fail, at no extra cost to customers.
- Durability is an observed metric, not a promise: auditor services keep inspecting every byte and repair systems kick in automatically, so the team can state actual durability for any week or month.
- Formal proofs run automatically when code is checked into the index subsystem to catch consistency-model regressions; past a certain scale you can't test every edge case, but you can prove properties.
- Individual failures are routine; correlated failures from shared fault domains (rack, AZ, power) cause most incidents, so data is spread across AZs and fault domains and quorum algorithms absorb single-node loss.
- Service count doesn't track scale: S3 runs on about 200 microservices (versus Uber's 4,500+), many devoted to durability (health checks, repair, auditing), each kept narrowly focused.
- S3 Vectors precomputes "vector neighbourhoods" offline, assigns new vectors to them on insert and loads only the nearest neighbourhoods into memory at query time: sub-100 ms warm queries, 2 billion vectors per index and 20 trillion per bucket.
- Design rule: performance must not degrade as the system grows; at S3's size, more tenants make workloads more de-correlated, which improves reliability for everyone.
- Scale numbers: hundreds of millions of transactions per second, over 500 trillion objects, hundreds of exabytes on tens of millions of drives.

## Links

### Amazon papers recommended in the episode

- [Using lightweight formal methods to validate a key-value storage node in Amazon S3](https://www.amazon.science/publications/using-lightweight-formal-methods-to-validate-a-key-value-storage-node-in-amazon-s3) — Amazon Science paper, recommended by Mai-Lan, on applying lightweight formal methods to validate one of S3's key-value storage nodes. (not read: fetch limit)

She also recommends the papers "Formally verified cloud-scale authorization" and "Analyzing metastable failures"; their links in the email are tracking redirects that couldn't be resolved.

- [Amazon principal engineering tenets](https://www.amazon.jobs/content/en/teams/principal-engineering/tenets) — The tenets Amazon's principal engineers are expected to follow. (not read: fetch limit)

### Concepts and AWS references

- [Quorum (distributed computing)](https://en.wikipedia.org/wiki/Quorum_(distributed_computing)) — Wikipedia's explanation of quorum reads and writes that tolerate failed replicas. (not read: fetch limit)
- [What is automated reasoning?](https://aws.amazon.com/what-is/automated-reasoning) — AWS primer on using logic and proofs to verify system behaviour. (not read: fetch limit)
- [An unexpected discovery: automated reasoning often makes systems more efficient and easier to maintain](https://aws.amazon.com/blogs/security/an-unexpected-discovery-automated-reasoning-often-makes-systems-more-efficient-and-easier-to-maintain) — AWS Security blog arguing that proof-driven work also yielded faster, simpler code. (not read: fetch limit)
- [How automated reasoning helps Amazon S3 innovate at scale](https://aws.amazon.com/blogs/storage/how-automated-reasoning-helps-us-innovate-at-s3-scale) — AWS Storage blog on where S3 applies formal methods. (not read: fetch limit)
- [AWS research on automated reasoning](https://www.amazon.science/research-areas/automated-reasoning) — Amazon Science's index of automated-reasoning publications. (not read: fetch limit)
- [What is Apache Iceberg?](https://aws.amazon.com/what-is/apache-iceberg) — AWS explainer on the open table format behind S3 Tables. (not read: fetch limit)
- [Apache Parquet on the AWS Big Data blog](https://aws.amazon.com/blogs/big-data/tag/apache-parquet) — AWS posts tagged Parquet, the columnar format S3 Tables builds on. (not read: fetch limit)
- [S3 Tables](https://aws.amazon.com/s3/features/tables) — Managed Iceberg tables stored in S3. (not read: fetch limit)
- [S3 Intelligent-Tiering](https://aws.amazon.com/s3/storage-classes/intelligent-tiering) — Storage class that moves objects between access tiers automatically. (not read: fetch limit)
- [S3 Glacier](https://aws.amazon.com/s3/storage-classes/glacier) — Archive storage classes. (not read: fetch limit)
- [Amazon S3 Vectors](https://aws.amazon.com/s3/features/vectors) — S3's native vector storage and similarity search. (not read: fetch limit)
- [Amazon Nova Multimodal Embeddings](https://aws.amazon.com/blogs/aws/amazon-nova-multimodal-embeddings-now-available-in-amazon-bedrock/) — Bedrock embedding model for text, images, audio and video, relevant to her point about multimodal semantic search over data lakes. (not read: fetch limit)

### Related Pragmatic Engineer deep dives

- [How AWS deals with a major outage](https://newsletter.pragmaticengineer.com/p/how-aws-deals-with-a-major-outage) — Earlier deep dive into AWS incident handling. (not read: fetch limit)
- [Inside Amazon's engineering culture](https://newsletter.pragmaticengineer.com/p/amazon) — How Amazon's teams and engineering practices work. (not read: fetch limit)
- [Working at Amazon as a software engineer, with Dave Anderson](https://newsletter.pragmaticengineer.com/p/working-at-amazon-as-a-software-engineer) — Career-focused look at engineering at Amazon. (not read: fetch limit)
- [The Pulse #144: Rare look into AWS's PR/FAQ process](https://newsletter.pragmaticengineer.com/p/the-pulse-144) — How AWS writes press-release-first product proposals. (not read: fetch limit)

## Packages and tools

- [Amazon S3](https://aws.amazon.com/s3) — The object store discussed. · area: devops-infra
- [Amazon S3 Vectors](https://aws.amazon.com/s3/features/vectors) — Vector index inside S3 using precomputed neighbourhoods. · area: databases-orms
- [S3 Tables](https://aws.amazon.com/s3/features/tables) — Managed Apache Iceberg tables on S3. · area: databases-orms
- [turbopuffer](https://turbopuffer.com) — Vector and full-text search engine built on object storage, mentioned in the episode. · area: databases-orms
- [Apache Parquet](https://parquet.apache.org/) — Columnar file format underlying S3 Tables. · area: databases-orms
- [Apache Iceberg](https://iceberg.apache.org/) — Open table format for analytics on object storage. · area: databases-orms
- [Rust](https://www.rust-lang.org/) — Language S3 used to rewrite its performance-critical request path. · area: runtime

## Worth learning next

- Quorum reads/writes and how S3's chained replicated journal differs from leader-based replication.
- Failure-domain-aware placement on AWS (multi-AZ, shuffle sharding) for your own services.
- Lightweight formal methods for backend code: property-based testing with fast-check and model checking with TLA+.

## Source

- Issue on the web: https://newsletter.pragmaticengineer.com/p/how-aws-s3-is-built
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be1bd29e116f76)
