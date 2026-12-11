---
title: "Service Discovery: Client-Side vs. Server-Side"
source: "The Coding Gopher"
date: 2026-11-06
topic: architecture
tags: [service-discovery, load-balancing, service-mesh, kubernetes]
link: "https://thecodinggopher.substack.com/p/service-discovery-client-side-vs"
---

## Summary

Compares the two places discovery logic can live once services run on many changing hosts: in the calling client, or in a load balancer/router in front of the service. Both rely on a service registry (Consul, etcd, ZooKeeper, or Kubernetes' etcd-backed registry) that tracks healthy instances via registration and heartbeats. It explains why server-side discovery became the default (polyglot stacks and orchestrators like Kubernetes) and how service meshes bring client-side routing smarts back without library code in every language.

## Key takeaways

- Client-side discovery: the caller queries the registry and load-balances in-process (round robin, least connections, zone or latency aware). No extra hop, but every language needs a discovery library and protocol changes touch every client. Netflix's Eureka + Ribbon is the classic example.
- Server-side discovery: the client calls a stable address; the load balancer queries the registry and forwards. One implementation for all languages, but an extra hop and another highly available component to run.
- A Kubernetes Service is server-side discovery: kube-proxy (or a sidecar) routes a stable virtual IP to healthy pods; AWS ALB/ELB in front of EC2/ECS works the same way.
- Service mesh sidecars give client-side-style routing (full instance list, smart picks) while the app only talks to localhost, at the cost of operating the mesh.
- On Kubernetes or ECS, use the platform's discovery; build custom client-side logic only for routing needs it cannot meet.
- Polyglot stack with advanced routing needs (retry budgets, zone awareness) across languages is exactly what a mesh is for.

## Worth learning next

- How kube-proxy iptables/IPVS modes and EndpointSlices route Service traffic.
- Topology-aware routing in Kubernetes to cut cross-zone traffic costs on AWS.
