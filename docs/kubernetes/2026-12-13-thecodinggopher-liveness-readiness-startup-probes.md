---
title: "Kubernetes Liveness, Readiness, and Startup Probes"
source: "The Coding Gopher"
date: 2026-12-13
topic: kubernetes
tags: [kubernetes, health-checks, graceful-shutdown, resilience]
link: "https://thecodinggopher.substack.com/p/kubernetes-liveness-readiness-and"
gmail_thread: "1a26c0ecde42224b"
---

## Summary

Why pointing both Kubernetes probes at one `/health` endpoint that checks the database turns a 30-second database blip into a fleet-wide outage. The post explains what liveness, readiness and startup probes should each check, when readiness should not fail for a shared dependency, how to shut down without dropping requests, and how to tune and keep the checks cheap.

## Key takeaways

- A liveness probe must never check a dependency: if every pod's liveness checks the database, a short DB failover kills all pods at once, and their cold restart and reconnect storm extends the outage. Restarting doesn't fix a dependency.
- Liveness asks "is this process wedged?" and restarts it; a handler that simply returns is usually enough (optionally check internal loops). Readiness asks "can this instance serve now?" and only removes it from Service endpoints, keeping warm state.
- Fail readiness only for problems specific to this instance (pool exhausted, warming up, shutting down). If a shared database is down for everyone, staying ready and returning real errors beats leaving the load balancer with zero targets. Ask: would another instance handle this better?
- Startup probes suspend liveness and readiness during slow boots, so you don't have to choose between a huge initialDelaySeconds and killing pods mid-startup.
- Graceful shutdown: on SIGTERM start failing readiness, keep serving, wait a few seconds for endpoint removal to propagate (preStop sleep), drain in-flight work, then exit.
- Tune the two oppositely (readiness can be trigger-happy, liveness should be conservative), and keep checks cheap: a real query every 2 s across 50 pods is 25 QPS of overhead that gets slower exactly when the DB struggles; check pool state or cache the result.

## Links

- [Kubernetes Liveness, Readiness, and Startup Probes](https://thecodinggopher.substack.com/p/kubernetes-liveness-readiness-and) — The post itself, read from the email. Its other links are the author's courses, a sponsor and an affiliate partner, so none are listed.

## Packages and tools

- [Kubernetes](https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/) — Container orchestrator; the post covers its liveness, readiness and startup probes and preStop hooks. · area: devops-infra

## Worth learning next

- Split `/livez` and `/readyz` in your Node.js services, and flip readiness on SIGTERM before `server.close()` drains connections.
- How endpoint propagation (EndpointSlices, kube-proxy, ALB target deregistration delay) interacts with terminationGracePeriodSeconds.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/kubernetes-liveness-readiness-and
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a26c0ecde42224b)
