---
title: "LinkedIn's 9× Infrastructure Rewrite"
source: "Hungry Minds"
date: 2026-10-26
topic: kafka-messaging
tags: [kafka, migration, grpc, shadow-traffic, case-study, avro]
link: "https://hungrymindsdev.substack.com/p/linkedins-9-infrastructure-rewrite"
---

## Summary

A weekly digest whose main item is a summary of how LinkedIn rebuilt its tracking pipeline, which ingests hundreds of billions of events a day and millions per second at peak into Kafka. The legacy Java 8 REST service mixed very different event types in one resource pool. LinkedIn rebuilt it on gRPC and modern Java in parallel, compared outputs on a sample of live traffic and moved traffic by routing so it could roll back without a deploy. The rest of the issue is short link summaries, including Cloudflare cutting its AI code review cost by 68%, burn-rate alerting on low-traffic services and a Rust lifetime tip.

## Key takeaways

- Parallel rebuild with comparison: 10% of eligible events went through both pipelines, outputs were matched by a comparison ID, and traffic moved only after validation passed.
- Workload isolation: compact engagement signals, bursty media events and deeply nested observability payloads got separate capacity, metrics and deploy controls, so media bursts no longer starved experimentation events.
- Sending shared client and session context once per request instead of once per event cut inbound network traffic by about 89% while keeping the downstream contract.
- Precompiled inline Avro encoders and zstd instead of gzip for batch compression improved throughput by 13-25% and cut Kafka producer CPU with no downstream schema change.
- Sequential benchmarks hid a shared-cache contention problem that only production profiling under real concurrency revealed.
- Success at the API boundary does not mean Kafka delivery: validate at the request, the producer callback and downstream consumption separately.
- From the link briefs: Cloudflare cut AI code review cost from $2.46 to $0.77 per review with prompt caching and model routing; standard SRE burn-rate pages fire for nearly every error below about 900 requests a day on a 99.9% SLO.

## Worth learning next

- Kafka producer tuning in Node.js (kafkajs batching, compression type, acks and the delivery callback).
- Shadow traffic and dual-write comparison strategies for migrating an event pipeline without data loss.
- Burn-rate alerting for low-traffic services.
