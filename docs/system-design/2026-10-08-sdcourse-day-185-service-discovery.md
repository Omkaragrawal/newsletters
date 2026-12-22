---
title: "Day 185: Service Discovery — Teaching Your Cluster to Find Itself"
source: "System Design Course"
date: 2026-10-08
topic: system-design
tags: [service-discovery, leases, heartbeats, sse, distributed-systems]
link: "https://sdcourse.substack.com/p/day-185-service-discovery-teaching"
gmail_thread: "1a11ad6ed4990cbf"
---

## Summary

A hands-on lesson in a long system design course that builds a lease-based service registry: instances register with a TTL, heartbeat to stay alive, a reaper removes expired leases, a discovery API returns only healthy instances, an SSE watch stream pushes changes, and a client-side round-robin balancer picks instances. It includes a runnable repo, verification steps and a weighted-discovery assignment.

## Key takeaways

- Discovery is a lease applied to "who is serving this traffic": presence by renewal, expiry by default, so a crashed instance disappears on its own without anyone deregistering it.
- Clean shutdowns should still deregister immediately rather than waiting out the TTL.
- Push changes over a watch stream (SSE) instead of having every client poll `/discover`; balance client-side so not every call hits the registry.
- TTL is a dial: a 5 s TTL on 500 instances is about 100 registry writes per second; Consul-style defaults sit around 10-30 s to balance detection speed and load.
- The same idea underlies Kubernetes Endpoints, Consul and Netflix Eureka.
- Assignment: weighted picks by repeating instances in the rotation, tested statistically with a tolerance band.

## Links

- [day185/service-discovery code](https://github.com/sysdr/course-p/tree/main/day185/service-discovery) — Lesson repo with the registry, reaper, SSE watch, dashboard, tests and start/stop scripts. (not read: from issue text)

## Packages and tools

- [Consul](https://www.consul.io/) — HashiCorp's service registry, cited for its TTL defaults. · area: devops-infra
- [Eureka](https://github.com/Netflix/eureka) — Netflix's service registry, an example of the same lease/heartbeat model. · area: devops-infra
- [SQLite](https://sqlite.org/) — Registry store in WAL mode with a version column for optimistic concurrency. · area: databases-orms

## Worth learning next

- How Kubernetes EndpointSlices and readiness probes implement discovery for Node.js pods.
- Version vectors for reconciling registry views during partitions (the next lesson).

## Source

- Issue on the web: https://sdcourse.substack.com/p/day-185-service-discovery-teaching
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a11ad6ed4990cbf)
