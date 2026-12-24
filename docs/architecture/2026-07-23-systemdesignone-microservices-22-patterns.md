---
title: "I struggled with \"microservices\" until I learned these 22 patterns"
source: "The System Design Newsletter"
date: 2026-07-23
topic: architecture
tags: [microservices, design-patterns, api-gateway, circuit-breaker, retries, bounded-contexts]
link: "https://newsletter.systemdesign.one/p/microservices-design-patterns"
gmail_thread: "19f8e825a0d57011"
---

## Summary

A field guide to 22 microservice patterns (API gateway through event sourcing), each explained with how it works, an analogy, trade-offs and when to use it. The free part covers the first seven: API gateway, database per service, circuit breaker, event-driven messaging, service discovery, retry with backoff, and decomposing by business capability; the remaining 15 (saga, outbox, CQRS, bulkhead, strangler fig, sidecar and more) are for paid members. Partial note: the email is a teaser.

## Key takeaways

- Keep the API gateway thin and run several instances behind a load balancer: it centralises auth, rate limits, TLS and caching, but adds a hop and turns into a mini-monolith if business logic creeps in.
- Treat a shared database between services as a red flag; database per service costs cross-service joins and foreign keys, so consistency then needs saga, API composition or a transactional outbox.
- Circuit breaker states: closed (traffic flows), open after a failure threshold (fail fast), half-open after a cool-down (one trial call); it turns slow timeouts into cheap rejections but needs tuned thresholds and alerting on open circuits.
- Event-driven messaging trades request-reply for eventual consistency; at-least-once delivery means duplicates, so pair it with idempotent consumers.
- Retry only idempotent operations, with exponential backoff, jitter, a retry cap and a timeout, and combine it with a circuit breaker so retries don't become a retry storm.
- Draw service boundaries by business capability or DDD subdomain (bounded contexts), because the business changes more slowly than code; wrong cuts give chatty services that are hard to re-split once each owns its data.

## Links

- [Microservices design patterns (full post)](https://newsletter.systemdesign.one/p/microservices-design-patterns) — The full list of 22 patterns; patterns 8 to 22 are behind the paywall. (not read: paywall)

## Packages and tools

- [Kong](https://github.com/Kong/kong) — Open-source API gateway. · area: http-networking
- [NGINX](https://nginx.org/) — Web server and reverse proxy often used as a gateway. · area: http-networking
- [Envoy](https://github.com/envoyproxy/envoy) — L7 proxy used as gateway and service-mesh sidecar, with built-in circuit breaking. · area: http-networking
- [AWS API Gateway](https://aws.amazon.com/api-gateway/) — Managed API gateway on AWS. · area: devops-infra
- [Apigee](https://cloud.google.com/apigee) — Google Cloud API management and gateway. · area: devops-infra
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Java library for circuit breakers, retries with backoff and bulkheads. · area: utilities
- [Polly](https://github.com/App-vNext/Polly) — .NET resilience library for retries and circuit breakers. · area: utilities
- [Istio](https://istio.io/) — Service mesh that applies circuit breaking and discovery without code changes. · area: devops-infra
- [Apache Kafka](https://kafka.apache.org/) — Event streaming broker for event-driven messaging. · area: messaging-queues
- [RabbitMQ](https://www.rabbitmq.com/) — Message broker for publish-subscribe and queues. · area: messaging-queues
- [Amazon SQS](https://aws.amazon.com/sqs/) — Managed message queue on AWS (with SNS for fan-out). · area: messaging-queues
- [Google Pub/Sub](https://cloud.google.com/pubsub) — Managed pub/sub messaging on Google Cloud. · area: messaging-queues
- [Consul](https://github.com/hashicorp/consul) — Service registry and discovery. · area: devops-infra
- [etcd](https://github.com/etcd-io/etcd) — Distributed key-value store used as a service registry. · area: devops-infra
- [Eureka](https://github.com/Netflix/eureka) — Netflix's service registry for client-side discovery. · area: devops-infra
- [Superblocks](https://www.superblocks.com/) — Sponsor's platform for governed internal AI apps deployed in your own AWS VPC. · area: devops-infra

## Worth learning next

- Implement timeout + retry with jittered backoff + circuit breaker around a third-party call in a Node.js service (e.g. with opossum) and test it under failure.
- Transactional outbox with Kafka for keeping a service's database and its events consistent.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/microservices-design-patterns
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f8e825a0d57011)
