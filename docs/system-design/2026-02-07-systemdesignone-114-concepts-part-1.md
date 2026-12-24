---
title: "I struggled with system design until I learned these 114 concepts (Part 1)"
source: "System Design One"
date: 2026-02-07
topic: system-design
tags: [scalability, availability, latency, database-selection, system-design-fundamentals]
link: "https://newsletter.systemdesign.one/p/system-design-concepts"
gmail_thread: "19c3867b361e792e"
---

## Summary

Part 1 of Neo Kim's glossary of 114 system design concepts (#120 in the series). Each entry gives a plain definition, an analogy, the trade-off and when it matters. The free email covers the first seven of 38 part-1 concepts in full: scalability, availability, reliability, latency vs throughput vs bandwidth, client-server architecture, databases, and SQL vs NoSQL. The remaining entries (load balancing, caching, CDN, DNS, auth, rate limiting, CAP, replication, sharding, consistent hashing, microservices, event-driven design, queues and more) are behind the paid tier; parts 2 and 3 follow.

## Key takeaways

- Each extra "nine" of availability costs much more: 99.9 percent allows about 8.76 hours of downtime a year, 99.99 percent about 52.6 minutes, and 99.999 percent about 5 minutes.
- Availability and reliability differ: a system can always answer but still give wrong results (the taxi that always arrives but goes to the wrong address); prioritise reliability where wrong output is worse than downtime, such as payments.
- Latency, throughput and bandwidth move independently: more servers raise throughput but don't cut latency, caching or a CDN cuts latency but doesn't add throughput, and more bandwidth only helps large transfers.
- Start with vertical scaling for simplicity, and switch to horizontal scaling when you need high availability, millions of users or when a bigger machine gets too expensive; horizontal scaling buys capacity at the cost of coordination and consistency.
- Most companies end up using both: SQL for transactional data that needs ACID and joins (orders, payments, auth), NoSQL for flexible or high-scale data (profiles, catalogues, sessions, analytics).

## Packages and tools

- [PostgreSQL](https://www.postgresql.org/) — Relational database given as the SQL example · area: databases-orms
- [MySQL](https://www.mysql.com/) — Relational database given as the SQL example · area: databases-orms
- [MongoDB](https://www.mongodb.com/) — Document database given as a NoSQL example · area: databases-orms
- [Redis](https://github.com/redis/redis) — Key-value store given as a NoSQL example · area: databases-orms
- [Apache Cassandra](https://github.com/apache/cassandra) — Wide-column store given as a NoSQL example · area: databases-orms
- [Neo4j](https://github.com/neo4j/neo4j) — Graph database given as a NoSQL example · area: databases-orms
- [Eraser](https://www.eraser.io/) — Diagramming tool used for the post's block diagrams · area: utilities

## Worth learning next

- Work out the availability budget for a service you own: what each dependency's uptime does to yours when they are chained.
- Measure p50 and p99 latency separately from throughput in a Node.js API load test to see which one a change actually moves.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/system-design-concepts
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c3867b361e792e)
