---
title: "Kubernetes in 90 Minutes: A Backend Engineer's Guide to 40 Core Concepts"
source: "System Design Nuggets"
date: 2026-09-24
topic: kubernetes
tags: [kubernetes, pods, control-plane, backend, interviews]
link: "https://designgurus.substack.com/p/40-kubernetes-concepts-every-backend"
gmail_thread: "1a0d20c98f2bb291"
---

## Summary

A guide to 40 Kubernetes concepts in four tiers (core infrastructure, workloads and scheduling, networking and storage, advanced operations), written for backend engineers rather than platform teams. The email covers the opening part: why backend engineers need Kubernetes, and the first core concepts (cluster, node, pod, container, control plane). The rest is on the web post.

## Key takeaways

- Never keep anything you need in a pod's local filesystem: pods are ephemeral, get a new name and IP when replaced, so state belongs in a persistent volume, database or external cache.
- How your code handles startup, shutdown, health endpoints and scaling decides how it behaves on Kubernetes, so this is backend knowledge, not only ops.
- A cluster is the unit of administration and isolation; environments are usually separate clusters, and the cluster boundary is also a security boundary.
- Each node runs the kubelet, a container runtime (containerd is standard; Kubernetes no longer runs Docker directly) and kube-proxy; production clusters mix general, memory-optimized, GPU and spot nodes.
- Multi-container pods are for sidecars (mesh proxy, log forwarder, metrics agent) sharing the pod's network namespace via localhost.
- Immutable images make deploys reliable: the exact image tested in staging is the one that runs in production.
- All cluster operations go through the API server, which validates requests and stores state in etcd.
- Interview questions on zero-downtime deploys, service discovery and mid-request pod crashes are Kubernetes questions in disguise.

## Links

- [Kubernetes in 90 Minutes: 40 Core Concepts](https://designgurus.substack.com/p/40-kubernetes-concepts-every-backend) — Full guide with all four tiers (not read: from issue text).

## Packages and tools

- [containerd](https://containerd.io) — Standard container runtime used by Kubernetes nodes · area: devops-infra
- [etcd](https://etcd.io) — Key-value store holding Kubernetes cluster state · area: databases-orms

## Worth learning next

- Graceful shutdown (SIGTERM handling, preStop hooks) and readiness vs liveness probes for a Node.js service.
- Read the remaining tiers on the web post: Deployments, HPA, Services, Ingress, PVCs.

## Source

- Issue on the web: https://designgurus.substack.com/p/40-kubernetes-concepts-every-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d20c98f2bb291)
