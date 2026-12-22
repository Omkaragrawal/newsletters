---
title: "Day 79: Clustering for Pattern Discovery in Log Streams"
source: "System Design Course"
date: 2026-10-06
topic: devops-observability
tags: [log-processing, clustering, kafka, anomaly-detection, stream-processing]
link: "https://sdcourse.substack.com/p/day-79-clustering-for-pattern-discovery"
gmail_thread: "1a1107fe991ca776"
---

## Summary

Day 79 of the Java log-processing system design course builds a clustering service that reads classified logs from Kafka, turns them into numeric feature vectors and groups them with online K-Means plus a density check, so that new kinds of incidents show up as new clusters. It covers the design trade-offs, the implementation, and production guards against centroid collapse. Free preview only; the email stops partway through the production considerations.

## Key takeaways

- Classification only finds categories you defined; clustering finds groups of logs that behave alike without labels, turning thousands of similar alerts into one incident.
- Online K-Means updates centroids per event with a decay factor; a minimum cluster "mass" before a centroid can move much trades responsiveness for stability under bursty traffic.
- Instead of a fixed k, a point farther than a threshold from every centroid seeds a new cluster (a cheap relative of DBSCAN's core-point idea, without the quadratic neighbour search that would fail at 30K events/sec).
- Features are a bounded vector: hashed message n-grams folded into 32 buckets plus severity, response-time bucket, error-code flag, service-id hash and hour of day. Coarser than transformer embeddings, but it runs on commodity CPUs.
- Clustering runs off the Kafka listener thread and its failure is non-fatal, so it never blocks offset commits: enrichment stages should degrade, not stop ingestion.
- Multiple instances share centroids through a PostgreSQL table refreshed every 30 seconds, accepting eventual consistency instead of a distributed lock per log line.
- Guard against centroid collapse by merging centroids closer than a merge threshold, and monitor cluster count, average intra-cluster distance and new-cluster rate, which are early anomaly signals. Resilience4j wraps persistence so slow Postgres degrades to in-memory clustering.

## Packages and tools

- [Apache Kafka](https://kafka.apache.org/) — Source (`logs-classified`) and sink (`logs-clustered`) topics for the service · area: messaging-queues
- [PostgreSQL](https://www.postgresql.org/) — Shared centroid registry and cluster activity history · area: databases-orms
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Java fault-tolerance library wrapping the persistence calls · area: http-networking

## Worth learning next

- Log template mining (Drain-style parsers) as an alternative to hashed n-grams
- Keeping slow enrichment off the consumer path in a Node.js Kafka consumer (kafkajs) without losing offsets

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-79-clustering-for-pattern-discovery
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1107fe991ca776)
