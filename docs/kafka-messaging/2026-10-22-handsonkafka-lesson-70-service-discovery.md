---
title: "Lesson 70: Service Discovery"
source: "Hands On Kafka"
date: 2026-10-22
topic: kafka-messaging
tags: [kafka-streams, service-discovery, kubernetes, dns, jvm]
link: "https://handsonkafka.substack.com/p/lesson-70-service-discovery"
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

## Worth learning next

- StatefulSets and headless Services for stateful consumers on Kubernetes.
- DNS caching behaviour in Node.js (no built-in cache, `dns.lookup` vs `dns.resolve`, agent keep-alive pinning old IPs).
