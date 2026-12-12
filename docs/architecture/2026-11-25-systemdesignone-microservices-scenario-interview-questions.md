---
title: "Master Microservices: Top 14 Scenario-Based Interview Questions You Need to Know in 2027"
source: "System Design One"
date: 2026-11-25
topic: architecture
tags: [microservices, interview-prep, distributed-transactions, resilience, grpc]
link: "https://newsletter.systemdesign.one/p/microservices-scenario-based-interview-questions"
gmail_thread: "1a21321570660d4c"
---

## Summary

Fourteen scenario-style microservices interview questions, each with an explanation, tips for a strong answer, a likely follow-up and a common mistake. Topics run from async messaging, eventual consistency and retries through distributed transactions (2PC, saga, TCC), independent deployability, BFF, bulkheads, service discovery, config management, monolith-first and Conway's law.

## Key takeaways

- Use queues when the caller does not need an immediate answer; assume at-least-once delivery with idempotent consumers and DLQs; get per-entity ordering by keying messages (e.g. order ID) to one partition.
- Eventual consistency is not no consistency: fix the user's own view with read-your-writes, keep strong consistency for money and stock, and use version numbers to detect conflicting writes instead of silent last-write-wins.
- Retries: timeout slightly above normal worst-case latency, retry only transient errors and idempotent operations, exponential backoff with jitter and a cap, and retry at one layer only to avoid 3x3 amplification.
- Cross-database money movement: explain the crash case first, then choose saga or try-confirm-cancel with a transfer ID, idempotent steps and a reconciliation job; 2PC holds locks and blocks if the coordinator dies after votes.
- Independent deploys need backward-compatible contracts, contract tests and expand-and-contract renames; if services must ship together you have a distributed monolith.
- Size bulkhead pools from load tests (calls per second times normal latency, plus headroom); start with a modular monolith with enforced module boundaries and own tables, extracting services on clear signals; one owning team per service (Conway's law).

## Links

### References
- [Microservices (Martin Fowler and James Lewis)](https://martinfowler.com/articles/microservices.html) — The 2014 article that defined microservices as suites of small, independently deployable services and listed nine common traits, such as organising around business capabilities, decentralised data and governance, infrastructure automation and design for failure.
- [MonolithFirst (Martin Fowler)](https://martinfowler.com/bliki/MonolithFirst.html) — Fowler notes that most successful microservice systems started as monoliths and argues for building a monolith first, because the microservice premium is high and stable boundaries are hard to see early.
- [BoundedContext (Martin Fowler)](https://martinfowler.com/bliki/BoundedContext.html) — Short explainer of the Domain-Driven Design pattern of splitting a large domain into contexts that each keep their own consistent model, with explicit relationships between them.
- [CircuitBreaker (Martin Fowler)](https://martinfowler.com/bliki/CircuitBreaker.html) — Describes a breaker that trips after failures cross a threshold, blocks calls to the failing remote service, then tests whether it has recovered, and advises monitoring breaker state.
- [How Do Committees Invent? (Melvin Conway)](https://www.melconway.com/Home/Committees_Paper.html) — Conway's 1968 Datamation article, the source of Conway's law, arguing that a system's design copies the communication structure of the organisation that builds it.
- [Backends For Frontends (Sam Newman)](https://samnewman.io/patterns/architectural/bff/) — Newman's write-up of the BFF pattern: a dedicated server-side backend per user experience, usually owned by the UI team, summed up as one experience, one BFF.
- [Pattern: Database per service (Chris Richardson)](https://microservices.io/patterns/data/database-per-service.html) — The microservices.io pattern for keeping each service's data private behind its API, with options from separate tables to separate servers and the Saga, API Composition and CQRS patterns for cross-service work.
- [Netflix Eureka](https://github.com/Netflix/eureka) — Netflix's open-source service registry where instances register and clients look up live addresses. (summary from the article)
- [HashiCorp Consul documentation](https://developer.hashicorp.com/consul/docs) — Docs for Consul, a service discovery, health checking and configuration tool cited for service registries. (summary from the article)
- [Kubernetes: Service](https://kubernetes.io/docs/concepts/services-networking/service/) — Kubernetes docs on Services, which give pods a stable DNS name and route to healthy endpoints, the article's example of server-side discovery. (summary from the article)
- [Spring Cloud Config](https://docs.spring.io/spring-cloud-config/reference/) — Reference docs for Spring's centralised configuration server, cited for managing settings across many services. (summary from the article)
- [Istio: What is a service mesh?](https://istio.io/latest/about/service-mesh/) — Istio's overview of a mesh that adds mutual TLS, observability and percentage-based traffic splitting without code changes, in sidecar or ambient mode, as a graduated CNCF project.
- [OpenTelemetry documentation](https://opentelemetry.io/docs/) — Docs for the vendor-neutral standard for traces, metrics and logs, cited for distributed tracing with shared trace IDs. (summary from the article)
- [Dapper, a Large-Scale Distributed Systems Tracing Infrastructure](https://research.google/pubs/dapper-a-large-scale-distributed-systems-tracing-infrastructure/) — Google's 2010 paper on its internal tracing system for diagnosing latency across large distributed services, which grew into a wider monitoring platform.
- [RFC 6585: Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585) — The RFC that defines status codes including 429 Too Many Requests, used for rate limiting. (summary from the article)
- [Architectural Styles and the Design of Network-based Software Architectures (Roy Fielding)](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm) — Fielding's dissertation that introduced REST, cited for the REST API design question. (summary from the article)
- [Introduction to gRPC](https://grpc.io/docs/what-is-grpc/introduction/) — gRPC's intro to defining services in Protocol Buffers and generating clients and servers, cited for RPC between internal services. (summary from the article)
- [Timeouts, retries, and backoff with jitter (Amazon Builders' Library)](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) — Amazon's 2019 guide (now hosted on AWS Builder Center) on using timeouts to free resources, capping retries, pairing them with backoff and idempotent APIs, and adding jitter to break up synchronised bursts.
- [Netflix Hystrix](https://github.com/Netflix/Hystrix) — Netflix's latency and fault tolerance library that popularised circuit breakers in Java, now in maintenance mode. (summary from the article)
- [Resilience4j: Bulkhead](https://resilience4j.readme.io/docs/bulkhead) — Resilience4j docs on bulkheads that cap concurrent calls per downstream dependency. (summary from the article)
- [PostgreSQL: PREPARE TRANSACTION](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) — PostgreSQL's command for the prepare phase of two-phase commit. (summary from the article)
- [Apache Seata: TCC Mode](https://seata.apache.org/docs/user/mode/tcc/) — Seata docs on its Try-Confirm-Cancel mode, where a coordinator drives each service's try, confirm and cancel steps. (summary from the article)
- [Sagas (Garcia-Molina and Salem)](https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf) — The 1987 paper that introduced sagas: long-lived transactions split into sub-transactions that can interleave with others, with compensating transactions to undo completed steps on failure.
- [Eventually Consistent (Werner Vogels)](https://queue.acm.org/detail.cfm?id=1466448) — Vogels' ACM Queue article on eventual consistency and its trade-offs, cited for the consistency questions. (not read: failed)

## Packages and tools

- [gRPC](https://grpc.io) — RPC framework over HTTP/2 with binary Protocol Buffers messages, preferred for internal service calls. · area: http-networking
- [Protocol Buffers](https://github.com/protocolbuffers/protobuf) — Schema and binary encoding for gRPC contracts; evolve by adding new field numbers and reserving removed ones. · area: data-validation
- [GraphQL](https://graphql.org) — Query language mentioned as an alternative to a BFF so clients ask for exact fields. · area: web-frameworks
- [ArchUnit](https://github.com/TNG/ArchUnit) — Java library that fails the build when code breaks module boundary rules. · area: testing
- [Spring Modulith](https://github.com/spring-projects/spring-modulith) — Spring project for enforcing and verifying module boundaries in a modular monolith. · area: web-frameworks
- [Apache Seata](https://seata.apache.org) — Distributed transaction framework that runs the TCC coordinator for you. · area: databases-orms
- [Resilience4j](https://github.com/resilience4j/resilience4j) — Java resilience library whose bulkhead docs are cited. · area: utilities
- [Netflix Eureka](https://github.com/Netflix/eureka) — Service registry cited for the registry question. · area: devops-infra
- [HashiCorp Consul](https://github.com/hashicorp/consul) — Service registry and configuration store cited in the references. · area: devops-infra
- [Spring Cloud Config](https://github.com/spring-cloud/spring-cloud-config) — Centralised configuration server for the configuration manager question. · area: devops-infra
- [Istio](https://github.com/istio/istio) — Service mesh cited in the references. · area: devops-infra
- [OpenTelemetry](https://opentelemetry.io) — Observability standard cited in the references. · area: observability
- [Netflix Hystrix](https://github.com/Netflix/Hystrix) — Circuit breaker library cited in the references. · area: utilities
- [PostgreSQL](https://www.postgresql.org) — Database whose PREPARE TRANSACTION backs the two-phase commit question. · area: databases-orms

## Worth learning next

- Implementing saga or TCC for a payment flow in Node.js with an outbox.
- Consumer-driven contract testing (Pact) for Node.js services.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/microservices-scenario-based-interview-questions
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a21321570660d4c)
