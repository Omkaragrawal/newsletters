---
title: "Top 13 Microservices Interview Questions Answered"
source: "System Design One (Neo Kim)"
date: 2026-11-20
topic: architecture
tags: [microservices, interview-prep, saga, api-gateway, rate-limiting]
link: "https://newsletter.systemdesign.one/p/microservices-interview-questions"
gmail_thread: "1a1f912181308c2a"
---

## Summary

Thirteen common microservices interview questions, each with what a strong answer covers, a likely follow-up and a common mistake. Topics span microservices vs monolith, API gateways, service discovery, database per service, sagas, circuit breakers, service mesh, observability, SOA, bounded contexts, distributed rate limiting and REST design.

## Key takeaways

- Microservices solve team coordination and independent scaling but add network failures, split data (no cross-service transactions) and up-front tooling needs; with five engineers, start with a modular monolith.
- Split services by business capability or bounded context, not technical layers; services that always deploy together belong together.
- Database per service: never read another service's tables; call its API or keep a local event-fed copy, and publish events via a transactional outbox.
- Sagas: local transactions with idempotent, retried compensations and persisted saga state; intermediate states are visible, so mark records "pending".
- Circuit breakers (closed/open/half-open) need timeouts and fallbacks; use failure rate over a sliding window with a minimum call count.
- Distributed rate limiting across gateway instances needs a shared store (Redis); decide fail-open vs fail-closed per endpoint. Use idempotency keys so retried POSTs do not create duplicates.

## Links

### References
- [Microservices (Martin Fowler and James Lewis)](https://martinfowler.com/articles/microservices.html) — The 2014 article that defined microservices as suites of small, independently deployable services and listed nine common traits, such as organising around business capabilities, decentralised data and governance, infrastructure automation and design for failure.
- [MonolithFirst (Martin Fowler)](https://martinfowler.com/bliki/MonolithFirst.html) — Fowler notes that most successful microservice systems started as monoliths and argues for building a monolith first, because the microservice premium is high and stable boundaries are hard to see early.
- [BoundedContext (Martin Fowler)](https://martinfowler.com/bliki/BoundedContext.html) — Short explainer of the Domain-Driven Design pattern of splitting a large domain into contexts that each keep their own consistent model, with explicit relationships between them.
- [CircuitBreaker (Martin Fowler)](https://martinfowler.com/bliki/CircuitBreaker.html) — Describes a breaker that trips after failures cross a threshold, blocks calls to the failing remote service, then tests whether it has recovered, and advises monitoring breaker state.
- [How Do Committees Invent? (Melvin Conway)](https://www.melconway.com/Home/Committees_Paper.html) — Conway's 1968 Datamation article, the source of Conway's law, arguing that a system's design copies the communication structure of the organisation that builds it.
- [Backends For Frontends (Sam Newman)](https://samnewman.io/patterns/architectural/bff/) — Newman's write-up of the BFF pattern: a dedicated server-side backend per user experience, usually owned by the UI team, summed up as one experience, one BFF.
- [Pattern: Database per service (Chris Richardson)](https://microservices.io/patterns/data/database-per-service.html) — The microservices.io pattern for keeping each service's data private behind its API, with options from separate tables to separate servers and the Saga, API Composition and CQRS patterns for cross-service work.
- [Netflix Eureka](https://github.com/Netflix/eureka) — Netflix's GitHub repository for Eureka, the REST-based service registry it uses in AWS for discovering, load-balancing and failing over mid-tier servers, with build notes and links to the wiki.
- [HashiCorp Consul documentation](https://developer.hashicorp.com/consul/docs) — The entry point to HashiCorp's Consul docs, covering setup and operations, registering and discovering services, service mesh traffic and API gateways across VMs, Kubernetes, Nomad and AWS.
- [Kubernetes: Service](https://kubernetes.io/docs/concepts/services-networking/service/) — The Kubernetes docs on Services, which put a set of Pods behind one stable endpoint picked by label selectors, with notes on Services without selectors, EndpointSlices and how Ingress and the Gateway API relate.
- [Spring Cloud Config](https://docs.spring.io/spring-cloud-config/reference/) — Reference docs for Spring Cloud Config, a central config server backed by Git or other stores, with sections on the server, the client, encryption and refreshing settings across environments.
- [Istio: What is a service mesh?](https://istio.io/latest/about/service-mesh/) — Istio's overview of a mesh that adds mutual TLS, observability and percentage-based traffic splitting without code changes, in sidecar or ambient mode, as a graduated CNCF project.
- [OpenTelemetry documentation](https://opentelemetry.io/docs/) — The OpenTelemetry documentation home, describing the vendor-neutral framework for producing and exporting traces, metrics and logs, with links to concepts, language SDKs and the Collector.
- [Dapper, a Large-Scale Distributed Systems Tracing Infrastructure](https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/) — Google's 2010 paper on its internal tracing system for diagnosing latency across large distributed services, which grew into a wider monitoring platform.
- [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585) — The 2012 RFC that adds four HTTP status codes: 428 Precondition Required, 429 Too Many Requests for rate limiting, 431 Request Header Fields Too Large and 511 Network Authentication Required.
- [Architectural Styles and the Design of Network-based Software Architectures (Roy Fielding)](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm) — The landing page for Roy Fielding's 2000 dissertation, with links to each chapter, showing how he derived the REST architectural style and applied it to HTTP and URIs.
- [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) — gRPC's introduction to calling methods on a remote server as if they were local, with services defined in Protocol Buffers files and client stubs generated from them.
- [Timeouts, retries, and backoff with jitter (Amazon Builders' Library)](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) — Amazon's 2019 guide (now hosted on AWS Builder Center) on using timeouts to free resources, capping retries, pairing them with backoff and idempotent APIs, and adding jitter to break up synchronised bursts.
- [Netflix Hystrix](https://github.com/Netflix/Hystrix) — Netflix's GitHub repository for Hystrix, the Java library that isolates remote calls with circuit breakers, fallbacks and thread pools; it is in maintenance mode and recommends resilience4j instead.
- [Resilience4j: Bulkhead](https://resilience4j.readme.io/docs/bulkhead) — Resilience4j's guide to its bulkhead module, which caps concurrent calls using a semaphore or a thread pool, with Java examples of the settings, decorators and events.
- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — PostgreSQL's reference for PREPARE TRANSACTION, the first step of two-phase commit, explaining how a prepared transaction is later committed or rolled back from any session and why leaving one open holds locks and blocks VACUUM.
- [Apache Seata: TCC Mode](https://seata.apache.org/docs/user/mode/tcc/) — Seata's user guide to TCC mode, where each service implements try, confirm and cancel steps for a global transaction, with the annotations used and the trade-off of more intrusive business code.
- [Sagas (Garcia-Molina and Salem)](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf) — The 1987 paper that introduced sagas: long-lived transactions split into sub-transactions that can interleave with others, with compensating transactions to undo completed steps on failure.
- [Eventually Consistent (Werner Vogels)](https://queue.acm.org/detail.cfm?id=1466448) — Vogels' ACM Queue article on eventual consistency and its trade-offs, cited for the consistency questions. (not read: failed)

## Packages and tools

- [Kubernetes](https://kubernetes.io) — Container platform whose Services give built-in server-side discovery. · area: devops-infra
- [Elasticsearch](https://github.com/elastic/elasticsearch) — Search engine given as an example of a service picking its own data store. · area: databases-orms
- [PostgreSQL](https://www.postgresql.org) — Relational database in the database-per-service example, with PREPARE TRANSACTION for two-phase commit. · area: databases-orms
- [Redis](https://redis.io) — Shared counter store so all gateway instances enforce the same rate limit. · area: databases-orms
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Java resilience library for retries, timeouts, circuit breakers and bulkheads, suggested instead of a mesh for small fleets. · area: utilities
- [Netflix Eureka](https://github.com/Netflix/eureka) — Service registry for client-side discovery. · area: devops-infra
- [HashiCorp Consul](https://github.com/hashicorp/consul) — Service discovery, health checks and key-value configuration. · area: devops-infra
- [Spring Cloud Config](https://github.com/spring-cloud/spring-cloud-config) — Centralised configuration server for Spring services. · area: devops-infra
- [Istio](https://github.com/istio/istio) — Service mesh with sidecar proxies for mTLS, retries, timeouts and metrics. · area: devops-infra
- [OpenTelemetry](https://opentelemetry.io) — Tracing, metrics and logs standard for following a request across services. · area: observability
- [gRPC](https://grpc.io) — RPC framework cited in the references. · area: http-networking
- [Netflix Hystrix](https://github.com/Netflix/Hystrix) — Original Netflix circuit breaker library, now in maintenance mode. · area: utilities
- [Apache Seata](https://seata.apache.org) — Distributed transaction framework with a TCC mode. · area: databases-orms
- [Ruby on Rails](https://rubyonrails.org) — Framework behind Shopify's very large monolith, the article's counterexample to monoliths not scaling. · area: web-frameworks

## Worth learning next

- Transactional outbox and saga orchestration in Node.js (e.g. with Kafka).
- OpenTelemetry tracing with sampling (keep all error and slow traces).

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/microservices-interview-questions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1f912181308c2a)
