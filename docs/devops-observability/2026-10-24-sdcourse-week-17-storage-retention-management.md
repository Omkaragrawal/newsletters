---
title: "Week 17 : Storage and Retention Management"
source: "System Design Course"
date: 2026-10-24
topic: devops-observability
tags: [logging, data-residency, replication, capacity-planning, cost-optimization]
link: "https://sdcourse.substack.com/p/week-17-storage-and-retention-management"
---

## Summary

Week 17 of the log-platform course adds the storage governance layer: where logs live as they age, what they cost and how they stay compliant. The build has hot, warm, cold and archive tiers with age-based migration, per-log-type lifecycle policies, gzip archives with SHA-256 integrity and a searchable index, and time-range restoration. It also adds access-pattern-based tier moves with cost metrics, a simple linear 30-day capacity forecast, multi-region replication with last-write-wins and a sovereignty check that blocks PII from leaving its region. The email covers the goals and core concepts; the implementation is on the web.

## Key takeaways

- Tier economics drive the design: hot SSD storage can cost around 200x more per TB than archive storage.
- Retention rules belong in code per log type (for example debug logs kept 3 days, transaction logs kept 7 years in archive), so audits do not fail silently.
- Archiving is not deleting: compress, keep an index and make archived data restorable by time range.
- Run the data-sovereignty check before replication, so PII never leaves its home region in the first place.
- Forecast growth from usage snapshots to avoid capacity emergencies and surprise bills.
- This is the same job that S3 Intelligent-Tiering and log-platform index lifecycle management features automate.

## Worth learning next

- S3 lifecycle rules and storage classes for log archives on AWS
- Kafka topic retention and tiered storage settings for log pipelines
- Designing per-region data residency rules for multi-region services
