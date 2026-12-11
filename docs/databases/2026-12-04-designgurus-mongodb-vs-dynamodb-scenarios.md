---
title: "MongoDB or DynamoDB? 6 Scenarios That Show When to Use Each"
source: "System Design Nuggets (Design Gurus)"
date: 2026-12-04
topic: databases
tags: [mongodb, dynamodb, nosql, data-modeling, aws]
link: "https://designgurus.substack.com/p/mongodb-vs-dynamodb-explained-data"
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

## Worth learning next

- DynamoDB single-table design for a Node.js service (access-pattern list, PK/SK patterns, GSI overloading).
- MongoDB schema design patterns (bucket, outlier, extended reference) and aggregation pipeline performance.
