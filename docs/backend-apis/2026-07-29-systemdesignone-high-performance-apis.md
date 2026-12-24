---
title: "What You Need to Master (And Avoid) to Build Fast, Reliable, and Scalable APIs"
source: "The System Design Newsletter"
date: 2026-07-29
topic: backend-apis
tags: [performance, caching, compression, load-balancing, autoscaling, background-jobs]
link: "https://newsletter.systemdesign.one/p/api-performance"
gmail_thread: "19fad6ad6967449b"
---

## Summary

Neo Kim's issue #165 argues that fast APIs come from doing less work, not from faster code: every request parses a payload, queries a database and builds a response, and those small costs add up under load. The free part covers three technique pairs in detail (caching and compression, load balancing and autoscaling, asynchronous processing), each with how it works, its downsides and a takeaway. The paid remainder adds connection pooling, rate limiting, circuit breakers, the failure modes of each optimisation (stale caches, pool exhaustion, retry storms, payload bloat, badly tuned autoscaling) and nine review prompts for auditing an API.

## Key takeaways

- An API is only as fast as its slowest dependency: databases, downstream services, network round trips and oversized payloads usually dominate latency long before application code does.
- Compression pays off only for larger payloads (the issue suggests above about 1 KB); for small responses the CPU cost of gzip/Brotli can outweigh the bandwidth saved. Negotiate it with `Accept-Encoding` / `Content-Encoding`.
- Caching suits data that rarely changes (profiles, catalogue searches); the cost is invalidation (TTL, manual eviction, cache-control headers), stale reads and timing-dependent bugs.
- Load balancers can become a single point of failure without redundancy and break stateful sessions; sticky sessions or shared session storage fix that at the cost of complexity.
- Autoscaling rules are sensitive: scale too early and you waste money, too late and latency suffers, and slow instance start-up hurts during spikes.
- Async processing (queue + workers, return a job ID) helps I/O-bound work like emails and file processing but does little for CPU-bound work, and adds retries, re-queueing and harder debugging.

## Links

- [Redis](https://redis.io/) — In-memory data store, given as the common choice for an application-level response cache. (not read: fetch limit)
- [Memcached](https://memcached.org/) — Simple distributed in-memory key-value cache, the other in-memory cache example. (not read: fetch limit)
- [Fastly](https://www.fastly.com/) — Edge cloud/CDN used for caching responses close to users. (not read: fetch limit)
- [Cloudflare cache docs](https://developers.cloudflare.com/cache/) — Cloudflare's documentation on caching at its edge network. (not read: fetch limit)
- [Gzip](https://www.gzip.org/) — The classic compression format used for HTTP responses. (not read: fetch limit)
- [Brotli (RFC 7932)](https://www.ietf.org/rfc/rfc7932.txt) — The specification of the Brotli compression format, usually smaller than gzip for text. (not read: fetch limit)
- [Protocol Buffers](https://protobuf.dev/) — Google's binary serialisation format, cited as a way to shrink payloads by design. (not read: fetch limit)
- [Apache Avro](https://avro.apache.org/) — Schema-based binary serialisation format, another compact alternative to JSON. (not read: fetch limit)
- [AWS Elastic Load Balancing](https://aws.amazon.com/elasticloadbalancing/) — AWS's managed load balancers. (not read: fetch limit)
- [HAProxy documentation](https://www.haproxy.com/documentation/) — Docs for the widely used open-source TCP/HTTP load balancer. (not read: fetch limit)
- [Nginx](https://nginx.org/) — Web server and reverse proxy often used for load balancing. (not read: fetch limit)
- [Kubernetes Horizontal Pod Autoscaler](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) — Kubernetes docs on scaling pod counts from CPU, memory or custom metrics. (not read: fetch limit)
- [AWS Auto Scaling groups](https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-groups.html) — AWS docs on groups of EC2 instances that grow and shrink with load. (not read: fetch limit)
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker used to hand slow work to background workers. (not read: fetch limit)
- [Apache Kafka](https://kafka.apache.org/) — Distributed event log, also used as the queue between API and workers. (not read: fetch limit)
- [Celery](https://docs.celeryq.dev/en/stable/index.html) — Python distributed task queue for background jobs. (not read: fetch limit)

## Packages and tools

- [Redis](https://redis.io/) — In-memory data store used as an API response cache. · area: databases-orms
- [Memcached](https://memcached.org/) — Distributed in-memory key-value cache. · area: databases-orms
- [Fastly](https://www.fastly.com/) — Edge cloud and CDN for caching. · area: devops-infra
- [Cloudflare](https://developers.cloudflare.com/cache/) — CDN and edge cache. · area: devops-infra
- [Protocol Buffers](https://protobuf.dev/) — Binary serialisation format for compact payloads. · area: data-validation
- [Apache Avro](https://avro.apache.org/) — Schema-based binary serialisation. · area: data-validation
- [AWS Elastic Load Balancing](https://aws.amazon.com/elasticloadbalancing/) — Managed load balancers on AWS. · area: devops-infra
- [HAProxy](https://www.haproxy.com/documentation/) — Open-source TCP/HTTP load balancer. · area: http-networking
- [Nginx](https://nginx.org/) — Web server and reverse proxy. · area: http-networking
- [Kubernetes HPA](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) — Horizontal pod autoscaling on Kubernetes. · area: devops-infra
- [AWS Auto Scaling](https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-groups.html) — Auto scaling groups for EC2. · area: devops-infra
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker for background work. · area: messaging-queues
- [Apache Kafka](https://kafka.apache.org/) — Distributed event streaming platform. · area: messaging-queues
- [Celery](https://docs.celeryq.dev/en/stable/index.html) — Python task queue. · area: messaging-queues

## Worth learning next

- Connection pooling in Node.js database drivers (pg, mysql2) and how pool exhaustion shows up under load.
- Retry storms and circuit breakers: exponential backoff with jitter and libraries like opossum.
- HTTP compression thresholds in Express/Fastify (`compression`, `@fastify/compress`).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/api-performance
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19fad6ad6967449b)
