---
title: "System Design Is Not HARD: A Practical 5-Step Roadmap to Master It"
source: "Better Engineering from Better Engineers"
date: 2026-12-22
topic: system-design
tags: [system-design, interview-prep, scalability, caching, replication, load-balancing]
link: "https://betterengineers.substack.com/p/system-design-is-not-hard-a-practical"
gmail_thread: "1a29b9e5f370b959"
---

## Summary

A learning roadmap for system design in five ordered steps: fundamentals (networking, APIs, databases, caching), scalability and performance, architecture patterns, data management, and practice on real designs. Each step ends with a concrete goal, and the post doubles as an index into the author's archive, with a deep-dive link for nearly every concept. It closes with a 30-day plan and six common mistakes.

## Key takeaways

- Learn system design in order: building blocks, then scaling, then architecture patterns, then data management, then timed practice. Each step's goal is something you can explain out loud (for example how one request travels from client to database and back).
- Find the real bottleneck before scaling: more app servers behind a load balancer don't help if every request waits on the same overloaded database.
- Replication and sharding solve different problems: replicas spread reads (but lag), shards spread data and load (but bring shard-key, hot-partition, cross-shard query and resharding problems).
- Use one repeatable framework for every design: requirements, scale estimates, APIs and data model, high-level diagram, bottlenecks, failures, trade-offs.
- A strong answer names the problem, the fix and its costs ("cache feed data, define expiry and invalidation, watch hit rate vs memory if personalisation makes keys too specific"), not just "caching improves performance".
- Common mistakes: memorising diagrams, microservices by default, adding Kafka/Redis/Kubernetes to every design, skipping capacity estimates, ignoring failure cases, reading without practising.
- 30-day plan: week 1 fundamentals and a URL shortener, week 2 scale it, week 3 patterns plus a notification service or feed, week 4 two timed mock designs.

## Links

### Overview

- [Distributed System Learning Roadmap](https://betterengineers.substack.com/p/distributed-system-learning-roadmap) — A map of distributed-systems topics to learn first. (not read: from issue text)
- [System Design Cheat Sheet](https://betterengineers.substack.com/p/system-design-cheat-sheet) — One-page summary of core system design building blocks. (not read: from issue text)

### Step 1: Fundamentals

- [HTTP/1 vs HTTP/2 vs HTTP/3](https://betterengineers.substack.com/p/http1-vs-http2-vs-http3) — How the HTTP versions differ in connections, multiplexing and transport. (not read: from issue text)
- [SSL/TLS in Distributed Systems](https://betterengineers.substack.com/p/security-in-distributed-systems-ssltls) — How TLS secures traffic between clients and services. (not read: from issue text)
- [Networking Essentials for System Design](https://betterengineers.substack.com/p/networking-essentials-for-system) — TCP/IP, DNS and connection management basics. (not read: from issue text)
- [Crash Course on Load Balancing Algorithms](https://betterengineers.substack.com/p/crash-course-on-load-balancing-algorithms) — Round robin, weighted, least connections and other strategies. (not read: from issue text)
- [What NGINX Actually Does in Production](https://betterengineers.substack.com/p/what-nginx-actually-does-in-production) — NGINX as reverse proxy and load balancer. Filed earlier as its own note. (not read: from issue text)
- [Improve API Performance](https://betterengineers.substack.com/p/improve-api-performance) — Where API latency comes from and how to cut it. (not read: from issue text)
- [API Design Roadmap](https://betterengineers.substack.com/p/api-design-roadmap) — Ordered topics for learning API design. (not read: from issue text)
- [Crack the API Design Interview](https://betterengineers.substack.com/p/crack-the-api-design-interview-everything) — Interview-oriented guide to API design questions. (not read: from issue text)
- [API Security Best Practices](https://betterengineers.substack.com/p/api-security-best-practices) — Authentication, authorisation and other API protections. (not read: from issue text)
- [Rate Limiting: How APIs Stay Alive](https://betterengineers.substack.com/p/rate-limiting-how-apis-stay-alive) — Why APIs throttle and how. (not read: from issue text)
- [Rate Limiting Algorithms Explained](https://betterengineers.substack.com/p/rate-limiting-algorithms-explained) — Token bucket, leaky bucket, fixed and sliding windows. (not read: from issue text)
- [How Delivery Apps Prevent Double Orders](https://betterengineers.substack.com/p/how-delivery-apps-prevent-double) — Idempotency for retried or double-clicked order requests. (not read: from issue text)
- [One iPhone, Two Buyers: The Race Condition](https://betterengineers.substack.com/p/one-iphone-two-buyers-the-race-condition) — Preventing overselling under concurrent purchases. Filed earlier as its own note. (not read: from issue text)
- [Types of Databases: A Complete Guide](https://betterengineers.substack.com/p/types-of-database-a-complete-guide) — Relational, document, key-value, wide-column and other stores and when to use each. (not read: from issue text)
- [Video Series #1: Is NoSQL Actually Faster?](https://betterengineers.substack.com/p/video-series-1-is-nosql-actually) — Video on whether NoSQL is really faster than SQL. (not read: from issue text)
- [Why We Stopped Using UUIDs as Primary Keys](https://betterengineers.substack.com/p/why-we-stopped-using-uuids-as-primary) — Index and storage costs of random UUID primary keys. (not read: from issue text)
- [The Database Index Playbook: When and When Not to Index](https://betterengineers.substack.com/p/the-database-index-playbook-when) — When indexes help and when their write and storage cost isn't worth it. (not read: from issue text)
- [Data Structures That Power Your Database](https://betterengineers.substack.com/p/data-structures-that-power-your-database) — B-trees, LSM trees and other structures behind storage engines. (not read: from issue text)
- [ACID Transaction Cheat Sheet](https://betterengineers.substack.com/p/acid-transaction-cheat-sheet) — Quick reference for atomicity, consistency, isolation and durability. (not read: from issue text)
- [Understanding Database Transactions](https://betterengineers.substack.com/p/understanding-database-transactions) — How transactions and isolation work. (not read: from issue text)
- [Data Partitioning and Sharding](https://betterengineers.substack.com/p/data-partitioning-and-sharding) — Splitting data across nodes and choosing partition keys. (not read: from issue text)
- [SQL Roadmap](https://betterengineers.substack.com/p/sql-roadmap) — Learning path for SQL. (not read: from issue text)
- [Ace Your SQL Interview series](https://betterengineers.substack.com/p/ace-your-sql-interview-part-1-the) — Series on SQL interview questions. (not read: from issue text)
- [How Redis Will Kill Your Database](https://betterengineers.substack.com/p/how-redis-will-kill-your-database) — Caching pitfalls with Redis that can overload the database behind it. (not read: from issue text)
- [Popular Caching Technologies](https://betterengineers.substack.com/p/popular-caching-technologies-and) — Overview of common caching tools. (not read: from issue text)
- [Caching Techniques in Distributed Systems](https://betterengineers.substack.com/p/caching-techniques-in-distributed) — Cache-aside, read-through, write-through and write-behind. (not read: from issue text)

### Step 2: Scalability and performance

- [What Is Scalability in System Design?](https://betterengineers.substack.com/p/what-is-scalability-in-system-design) — Defining scalability and its dimensions. (not read: from issue text)
- [15 Battle-Tested Scaling Techniques](https://betterengineers.substack.com/p/15-battle-tested-scaling-techniques) — A catalogue of scaling techniques. (not read: from issue text)
- [System Design: Scale from 0 to Millions](https://betterengineers.substack.com/p/system-design-scale-0-to-millions) — Growing an architecture step by step as users grow. (not read: from issue text)
- [Stateless vs Stateful, Explained With One Login](https://betterengineers.substack.com/p/stateless-vs-stateful-explained-with) — Session handling as the example of why stateless services scale out easily. (not read: from issue text)
- [Stateful vs Stateless Architecture](https://betterengineers.substack.com/p/stateful-architecture-vs-stateless) — Trade-offs between the two styles. (not read: from issue text)
- [10 Problems of Distributed Systems](https://betterengineers.substack.com/p/10-problems-of-distributed-system) — Coordination, partial failure and other problems horizontal scaling brings. (not read: from issue text)
- [The Algorithm That Keeps Your Distributed System Balanced](https://betterengineers.substack.com/p/the-algorithm-that-keeps-your-distributed) — Consistent hashing for affinity and rebalancing. (not read: from issue text)
- [Reverse Proxy vs Forward Proxy](https://betterengineers.substack.com/p/deep-drive-into-reverse-proxy-forward) — What each proxy type does and where it sits. (not read: from issue text)
- [How to Implement the Read Replica Pattern](https://betterengineers.substack.com/p/how-to-implement-the-read-replica) — Routing reads to replicas and handling replica lag. (not read: from issue text)
- [How Slack Scaled MySQL to 2.3 Million Queries Per Second](https://betterengineers.substack.com/p/how-slack-scaled-mysql-to-23-million) — Live resharding with Vitess. Filed earlier as its own note. (not read: from issue text)
- [Message Queues: The Backbone of Every Scalable System](https://betterengineers.substack.com/p/message-queues-the-backbone-of-every) — Decoupling request handling from background work. (not read: from issue text)
- [Apache Kafka](https://betterengineers.substack.com/p/apache-kafka-af2423709fc7) — Introduction to Kafka as an event broker. (not read: from issue text)
- [Dead Letter Queue (DLQ) Explained](https://betterengineers.substack.com/p/dead-letter-queue-dlq-explained-with) — Parking messages that keep failing. (not read: from issue text)
- [Pub/Sub vs Request-Response](https://betterengineers.substack.com/p/pub-sub-vs-request-response-which) — When to use each communication model. (not read: from issue text)

### Step 3: Architecture patterns

- [10 Architecture Types You Should Know](https://betterengineers.substack.com/p/10-architecture-types-you-should) — Survey of common architecture styles. (not read: from issue text)
- [20 System Design Patterns to Crack Interviews](https://betterengineers.substack.com/p/20-system-design-pattern-to-crack) — Patterns that recur in interview designs. (not read: from issue text)
- [Monolith vs Microservices: When Does Each Make Sense?](https://betterengineers.substack.com/p/monolith-vs-microservices-when-does) — Choosing by team, scale and operational maturity. (not read: from issue text)
- [From Monolith to Microservices](https://betterengineers.substack.com/p/from-monolith-to-microservices-how) — How to migrate incrementally. (not read: from issue text)
- [How Uber Migrated from a Monolith](https://betterengineers.substack.com/p/how-uber-migrated-from-a-monolith) — Uber's monolith-to-services story. (not read: from issue text)
- [A Crash Course on Microservices Architecture](https://betterengineers.substack.com/p/a-crash-course-on-microservices-architecture) — Core microservices concepts. (not read: from issue text)
- [How Microservices Find Each Other](https://betterengineers.substack.com/p/how-microservices-find-each-other) — Service discovery. (not read: from issue text)
- [Microservices Design Pattern: Event-Driven](https://betterengineers.substack.com/p/microservices-design-pattern-event) — Event-driven communication between services. (not read: from issue text)
- [5 Common Ways of Inter-Process Communication](https://betterengineers.substack.com/p/5-common-ways-of-inter-process-communication) — IPC options between processes and services. (not read: from issue text)
- [CQRS](https://betterengineers.substack.com/p/cqrs) — Separating write and read models. (not read: from issue text)
- [Handling Failures in Distributed Systems](https://betterengineers.substack.com/p/handling-failures-in-distributed) — Timeouts, bounded retries and other failure handling. (not read: from issue text)
- [Blue-Green Deployment: How to Ship With Zero Downtime](https://betterengineers.substack.com/p/blue-green-deployment-how-to-ship) — Redundancy and switchover for releases. Filed earlier as its own note. (not read: from issue text)
- [You Can't Fix What You Can't See](https://betterengineers.substack.com/p/you-cant-fix-what-you-cant-see) — Monitoring, alerting and tracing. (not read: from issue text)
- [How We Monitor Spring Boot Applications](https://betterengineers.substack.com/p/how-we-monitor-spring-boot-applications) — A concrete monitoring setup for Spring Boot services. (not read: from issue text)
- [How Stripe Achieves 99.999% Uptime](https://betterengineers.substack.com/p/how-stripe-achieves-99999-uptime) — Case study in high availability. (not read: from issue text)
- [Why Lady Gaga's Tweets Broke Twitter's Architecture](https://betterengineers.substack.com/p/why-lady-gagas-tweets-broke-twitters) — Fan-out hot spots from celebrity accounts. (not read: from issue text)

### Step 4: Data management

- [What Is the CAP Theorem?](https://betterengineers.substack.com/p/what-is-the-cap-theorem) — Consistency vs availability during a partition. (not read: from issue text)
- [Transactions in Distributed Systems](https://betterengineers.substack.com/p/transactions-in-distributed-system) — Keeping data consistent across services and nodes. (not read: from issue text)
- [Distributed Systems Cheat Sheet](https://betterengineers.substack.com/p/distributed-systems-cheat-sheet) — Quick reference for distributed-systems concepts. (not read: from issue text)
- [How Discord Stores Trillions of Messages](https://betterengineers.substack.com/p/how-discord-stores-trillions-of-messages) — Wide-column storage at chat scale. (not read: from issue text)
- [How Lyft Supercharged Elasticsearch](https://betterengineers.substack.com/p/how-lyft-supercharged-elasticsearch) — Search engine tuning at Lyft. (not read: from issue text)
- [What Is a Vector Database and How Does It Work?](https://betterengineers.substack.com/p/what-is-a-vector-database-how-does) — Vector storage and similarity search. (not read: from issue text)
- [Optimizing SQL Queries: Best Practices](https://betterengineers.substack.com/p/optimizing-sql-queries-best-practices) — Query plans, indexes and rewrites. (not read: from issue text)

### Step 5: Practice designs

- [How to Design a URL Shortener at Scale](https://betterengineers.substack.com/p/how-to-design-a-url-shortener-at) — Beginner design exercise. (not read: from issue text)
- [System Design of a Rate Limiter](https://betterengineers.substack.com/p/system-design-of-rate-limiter) — Beginner design exercise. (not read: from issue text)
- [How to Design a Notification System](https://betterengineers.substack.com/p/how-to-design-a-notification-system) — Beginner design exercise. (not read: from issue text)
- [System Design Interview: Facebook](https://betterengineers.substack.com/p/system-design-interview-facebook) — News feed design. (not read: from issue text)
- [Instagram System Design](https://betterengineers.substack.com/p/instagram-system-design) — Photo feed design. (not read: from issue text)
- [System Design of a WhatsApp-like App](https://betterengineers.substack.com/p/system-design-of-whatsapp-like) — Chat application design. (not read: from issue text)
- [How WhatsApp Handled 1 Billion Users](https://betterengineers.substack.com/p/how-whatsapp-handled-1-billion-users) — WhatsApp scaling case study. (not read: from issue text)
- [Distributed File Transfer: BitTorrent](https://betterengineers.substack.com/p/distributed-file-transfer-bittorrent) — Peer-to-peer file distribution. (not read: from issue text)
- [System Design: Google Docs](https://betterengineers.substack.com/p/system-design-google-docs) — Collaborative editing design. (not read: from issue text)
- [System Design of YouTube](https://betterengineers.substack.com/p/system-design-of-youtube) — Video streaming design. (not read: from issue text)
- [How to Design a Food Delivery Service](https://betterengineers.substack.com/p/how-to-design-a-food-delivery-service) — Real-time matching and tracking, the closest match to ride-hailing. (not read: from issue text)
- [How to Design a Payment Service](https://betterengineers.substack.com/p/how-to-design-a-payment-service) — Payment processing design. (not read: from issue text)
- [System Design of a Stock Trading App](https://betterengineers.substack.com/p/system-design-of-stock-trading-app) — Trading platform design. (not read: from issue text)
- [Designing a Robust Distributed Logging System](https://betterengineers.substack.com/p/designing-a-robust-distributed-logging) — Event ingestion pipeline design. (not read: from issue text)
- [System Design of Distributed Messaging](https://betterengineers.substack.com/p/system-design-of-distributed-messaging) — Messaging system design. (not read: from issue text)
- [Job Scheduler](https://betterengineers.substack.com/p/job-scheduler-system-design) — Distributed job scheduler design. Filed earlier as its own note. (not read: from issue text)
- [Top-K Elements](https://betterengineers.substack.com/p/system-design-of-top-k-elements) — Heavy-hitters / top-K design. (not read: from issue text)
- [Search Autocomplete](https://betterengineers.substack.com/p/system-design-search-autocomplete) — Typeahead design. (not read: from issue text)
- [Concert Ticket Ordering](https://betterengineers.substack.com/p/how-to-design-a-concert-ticket-ordering) — Ticketing under contention. (not read: from issue text)
- [System Design Template](https://betterengineers.substack.com/p/system-design-template) — A reusable template for working through designs. (not read: from issue text)
- [System Design Trade-offs](https://betterengineers.substack.com/p/system-design-trade-offs) — Common trade-offs to discuss. (not read: from issue text)
- [Crack the System Design Interview](https://betterengineers.substack.com/p/crack-the-system-design-interview-28a) — Interview guide. (not read: from issue text)

## Packages and tools

- [Redis](https://redis.io/) — In-memory cache used in the caching step. · area: databases-orms
- [Apache Kafka](https://kafka.apache.org/) — Event broker for asynchronous processing. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker named as an alternative to Kafka. · area: messaging-queues
- [NGINX](https://nginx.org/) — Reverse proxy and load balancer. · area: http-networking
- [Vitess](https://vitess.io/) — MySQL sharding system used in the Slack case study. · area: databases-orms

## Worth learning next

- Do the 30-day plan with Node.js: a URL shortener on Postgres plus Redis in week 1, then add read replicas, a queue (Kafka) and load tests in week 2.
- Practise the seven-step design framework on a payment service, focusing on idempotency keys and failure handling.

## Source

- Issue on the web: https://betterengineers.substack.com/p/system-design-is-not-hard-a-practical
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a29b9e5f370b959)
