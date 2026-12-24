---
title: "How LinkedIn Built a Next-Gen Service Discovery for 1000s of Services"
source: "ByteByteGo"
date: 2026-02-10
topic: system-design
tags: [service-discovery, kafka, zookeeper, grpc, migration, case-study]
link: "https://blog.bytebytego.com/p/how-linkedin-built-a-next-gen-service"
gmail_thread: "19c486741a971050"
---

## Summary

LinkedIn ran service discovery on Apache ZooKeeper for a decade: servers registered ephemeral "D2 URI" nodes and clients set watchers on them. At hundreds of thousands of instances this hit read storms, queue backlogs that dropped every session, and a projected capacity wall in early 2025, plus a custom schema that blocked gRPC and Envoy. The replacement splits the paths: servers write announcements and heartbeats to Kafka, and a Go "Observer" consumes them into memory and pushes updates to clients over gRPC streams using Envoy's xDS protocol. The article also walks through the dual-read and dual-write migration and the metrics that made it safe.

## Key takeaways

- Service discovery data only needs to converge eventually, so LinkedIn chose availability over ZooKeeper's strong consistency; Observers keep serving cached data even when Kafka lags or is down, which stops cascading failures.
- ZooKeeper's single request queue for reads, writes and session health checks is the failure mode: a read backlog during big deployments blocked writes and timed out sessions, deleting ephemeral nodes and removing live capacity.
- One Go Observer holds about 40,000 client streams, sends 10,000 updates per second and consumes 11,000 Kafka events per second; about 100 Observers are planned for a 3-million-instance fleet.
- Decouple a read/write migration by serving a merged dataset (Kafka primary, ZooKeeper fallback), run dual read in a background thread that compares results and reports mismatches, then dual write with a per-cluster "URI similarity score" that must hit 100% before cutover.
- Cron jobs snapshotted ZooKeeper watchers to find which apps still read each server's data; a server could stop writing to ZooKeeper only after two weeks with no readers, and reports ranked the biggest blockers.
- Result: propagation latency went from P50 under 10 s and P99 under 30 s to P50 under 1 s and P99 under 5 s, and the xDS control plane opens the door to central load balancing, service mesh features and cross-data-center failover.

## Links

- [LinkedIn replaces ZooKeeper with Kafka and xDS for service discovery (InfoQ)](https://www.infoq.com/news/2026/02/linkedin-service-discovery) — News coverage of LinkedIn's engineering post "Scalable, multi-language service discovery at LinkedIn", which this article is based on. (not read: fetch limit)

## Packages and tools

- [Apache ZooKeeper](https://github.com/apache/zookeeper) — Strongly consistent coordination service; LinkedIn's old discovery registry, still used for D2 configs. · area: devops-infra
- [Apache Kafka](https://github.com/apache/kafka) — Now the write path for service announcements and heartbeats. · area: messaging-queues
- [Envoy](https://github.com/envoyproxy/envoy) — Proxy whose xDS protocol the new control plane speaks, giving multi-language support. · area: http-networking
- [gRPC](https://github.com/grpc/grpc) — Clients open bidirectional gRPC streams to the Observer and can subscribe via xDS without Envoy. · area: http-networking
- [Rest.li](https://github.com/linkedin/rest.li) — LinkedIn's REST framework that formed the old data plane with D2. · area: web-frameworks

## Worth learning next

- The xDS protocol (LDS, CDS, EDS) and how gRPC clients use it for proxyless service mesh.
- Shadow/dual-run migration patterns for critical infrastructure, and how to design comparison metrics before cutover.
- ZooKeeper vs etcd vs Kubernetes endpoints for service registries, and the CAP trade-off for discovery data.

## Source

- Issue on the web: https://blog.bytebytego.com/p/how-linkedin-built-a-next-gen-service
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c486741a971050)
