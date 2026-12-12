---
title: "Lesson 70: Service Discovery"
source: "Hands On Kafka"
date: 2026-10-22
topic: kafka-messaging
tags: [kafka-streams, service-discovery, kubernetes, dns, jvm]
link: "https://handsonkafka.substack.com/p/lesson-70-service-discovery"
gmail_thread: "1a162bd76779aa5a"
---

## Summary

Part of the "Uber-Lite" course module on Kafka Streams interactive queries. Moving instances from Docker Compose to Kubernetes breaks the naive setup where `application.server` is the pod IP: pods get new IPs on restart and Kubernetes quickly reuses old IPs, so stale metadata can route an RPC query to the wrong, unrelated pod that answers successfully. The fix separates logical ownership (Kafka Streams metadata) from physical reachability (Kubernetes DNS) by running instances as a StatefulSet behind a headless Service and advertising the stable per-pod DNS name.

## Key takeaways

- The dangerous failure is not a timeout but a well-formed response from the wrong instance, which bypasses timeouts, `InvalidStateStoreException` handling and staleness checks.
- Use a headless Service (`clusterIP: None`) with a StatefulSet; each pod gets `<pod>.<service>.<namespace>.svc.cluster.local`, tied to its ordinal, which CoreDNS resolves to the current IP.
- Set `application.server` from `HOSTNAME` and `POD_NAMESPACE` (via the downward API) instead of `InetAddress.getLocalHost()`.
- A normal ClusterIP Service is the wrong tool: interactive queries must reach the one instance that owns a key, not a load-balanced random pod.
- The JVM caches successful DNS lookups forever by default (`networkaddress.cache.ttl = -1`); set it to about 30 seconds before any lookup or the stable name is useless.
- Monitor DNS resolution failures and p99 latency, and add a peer-identity header echoed back by the callee so "connected to wrong instance" can be counted and alerted on (should be zero).

## Links

- [Lesson 70 Uber-Lite source code](https://github.com/sysdr/uber-lite-p/tree/main/lesson70/uber-lite-lesson70) — The lesson's companion project in the course repository, with the StatefulSet, headless Service and DNS-based `application.server` setup plus a `verify.sh` check. (not read: failed)

## Packages and tools

- [Apache Kafka](https://kafka.apache.org) — Distributed event streaming platform the whole course is built on. · area: messaging-queues
- [Kafka Streams](https://kafka.apache.org/documentation/streams/) — Stream processing library; its interactive-query metadata (`application.server`) decides which instance owns a key. · area: messaging-queues
- [Kubernetes](https://kubernetes.io) — Container orchestrator; StatefulSets and headless Services give each pod a stable DNS name. · area: devops-infra
- [kubectl](https://kubernetes.io/docs/reference/kubectl/) — Kubernetes CLI; `kubectl rollout restart` is used to force pods onto new IPs. · area: cli-terminal
- [CoreDNS](https://coredns.io) — Cluster DNS server that resolves the per-pod names to current IPs. · area: devops-infra
- [kube-state-metrics](https://github.com/kubernetes/kube-state-metrics) — Exports Kubernetes object state as metrics, suggested for monitoring pod restarts. · area: observability
- [Docker Compose](https://docs.docker.com/compose/) — Multi-container definitions used to start the local lab environment. · area: devops-infra
- [Docker](https://www.docker.com) — Container runtime used to run the local Kafka cluster and supporting services. · area: devops-infra
- [OpenJDK (Java 21)](https://openjdk.org) — Java runtime; the lessons run with Java 21 and the `--enable-preview` flag. · area: runtime
- [Apache Maven](https://maven.apache.org) — Java build tool; the lesson builds and runs modules with `mvn`. · area: build-tooling
- [H3](https://h3geo.org) — Hexagonal geospatial index the Uber-Lite course uses to key locations. · area: utilities

## Worth learning next

- StatefulSets and headless Services for stateful consumers on Kubernetes.
- DNS caching behaviour in Node.js (no built-in cache, `dns.lookup` vs `dns.resolve`, agent keep-alive pinning old IPs).

## Source

- Issue on the web: https://handsonkafka.substack.com/p/lesson-70-service-discovery
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a162bd76779aa5a)
