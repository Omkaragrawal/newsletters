---
title: "MongoDB or DynamoDB? 6 Scenarios That Show When to Use Each"
source: "System Design Nuggets (Design Gurus)"
date: 2026-12-04
topic: databases
tags: [mongodb, dynamodb, nosql, data-modeling, aws]
link: "https://designgurus.substack.com/p/mongodb-vs-dynamodb-explained-data"
gmail_thread: "1a2419b917bc764d"
---

## Summary

Compares MongoDB and DynamoDB as opposite bets: MongoDB trades predictability for flexible schemas and expressive queries, while DynamoDB trades flexibility for predictable performance and zero operations. The email covers what each database is, how data modelling differs (model the data then query it vs model the queries then the data), and the start of the querying section; the scenarios and decision table are in the full post.

## Key takeaways

- MongoDB: JSON-like documents with flexible schema (optional validation), runs anywhere (self-managed or Atlas on AWS/GCP/Azure), rich queries, many index types, aggregation pipeline, text/geo/vector search.
- DynamoDB: AWS-only, fully managed and serverless key-value/document store; you choose keys and capacity mode and AWS handles partitioning, replication and failover. Choosing it is choosing AWS.
- MongoDB modelling: embed data read together and bounded in size (atomic single-document updates); reference unbounded, shared or independently changing data. 16 MB document limit; avoid unbounded arrays. Indexes can be added later as queries evolve.
- DynamoDB modelling: list every access pattern first, then design partition and sort keys; single-table design with generic PK/SK lets one query fetch related entities. GSIs add alternate access paths, LSIs alternate sort orders. 400 KB item limit; put large blobs in S3.
- Trade-off: DynamoDB's queries stay fast and predictable at scale, but a new access pattern may need a new index, migration or scan, and key-design mistakes are expensive to undo.
- Neither choice is wrong; pick based on how stable and known your access patterns are, ops appetite and cloud lock-in tolerance.

## Links

- [MongoDB or DynamoDB? 6 Scenarios That Show When to Use Each](https://designgurus.substack.com/p/mongodb-vs-dynamodb-explained-data) — The article itself, which has no outbound links. The free part describes each database, contrasts data-first modelling in MongoDB with access-pattern-first modelling in DynamoDB, and covers MongoDB querying; the DynamoDB querying section, the six scenarios and the decision table are for paid subscribers.

## Packages and tools

- [MongoDB](https://www.mongodb.com/) — General-purpose document database with flexible schemas, rich queries, many index types and an aggregation pipeline; the article notes version 8.0 went GA in October 2024. · area: databases-orms
- [MongoDB Atlas](https://www.mongodb.com/atlas) — MongoDB's managed cloud service on AWS, Google Cloud and Azure, with built-in search and vector search. · area: databases-orms
- [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) — AWS's fully managed, serverless key-value and document database with partition and sort keys, GSIs and LSIs, and a 400 KB item limit. · area: databases-orms
- [Amazon S3](https://aws.amazon.com/s3/) — AWS object storage, recommended for large blobs that exceed DynamoDB's item size limit. · area: devops-infra

## Worth learning next

- DynamoDB single-table design for a Node.js service (access-pattern list, PK/SK patterns, GSI overloading).
- MongoDB schema design patterns (bucket, outlier, extended reference) and aggregation pipeline performance.

## Source

- Issue on the web: https://designgurus.substack.com/p/mongodb-vs-dynamodb-explained-data
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2419b917bc764d)
