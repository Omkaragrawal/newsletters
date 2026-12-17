---
title: "Load Balancing: Round Robin, Least Connections, and the Power of Two Choices"
source: "systemdr"
date: 2026-12-17
topic: system-design
tags: [load-balancing, envoy, interview-prep, scalability, health-checks]
link: "https://systemdr.systemdrd.com/p/load-balancing-round-robin-least"
gmail_thread: "1a2820dbe57aaec8"
---

## Summary

With 20 servers and one stuck in a GC pause, the load-balancing algorithm decides whether that's a blip or an incident. The post compares round robin, least connections and power of two choices, explains herding when many balancers act independently, shows what Envoy does, and adds health checks, outlier detection and slow start as the other half of balancing.

## Key takeaways

- Power of two choices: pick two servers at random and send to the one with fewer active requests. Randomness keeps many balancers from piling onto the same server, and comparing two avoids the worst choice; the max load drops from about log n / log log n to about log log n, and a third choice adds little.
- Least connections herds with many balancers: a new server with zero connections looks emptiest to every balancer at once (same with stale shared load data), so the cleverness causes the spike.
- Round robin counts requests, not work, so it keeps feeding a server that's already behind; fine for uniform, short requests behind one balancer.
- Envoy's least-request balancer samples two random hosts by default and picks the one with fewer active requests; with unequal weights it uses weighted round robin whose effective weight drops as active requests rise.
- Balancing only works among servers believed healthy: add outlier ejection (remove servers that error or slow down, restore after cool-off) and slow start (ramp a new instance's share over a minute or two while caches and JIT warm).
- For long-lived WebSockets use least connections on connection count and plan for rebalancing, since existing sockets don't move when servers are added.

## Links

- [Load Balancing: Round Robin, Least Connections, and the Power of Two Choices](https://systemdr.systemdrd.com/p/load-balancing-round-robin-least) — The post itself, with three self-check scenarios and an L4/L5/L6 interview framing.
- [The Power of Two Random Choices: A Survey of Techniques and Results (Mitzenmacher, Richa, Sitaraman)](https://www.eecs.harvard.edu/~michaelm/postscripts/handbook2001.pdf) — Survey of the balls-into-bins results showing two random choices cut maximum load exponentially compared with one. (not read: from issue text)
- [Envoy supported load balancers](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/load_balancers) — Envoy docs describing its least-request (power of N choices) and weighted round robin balancers and their resistance to herding. (not read: from issue text)

## Packages and tools

- [Envoy](https://www.envoyproxy.io/) — L7 proxy used in many service meshes; its least-request balancer is power of two choices. · area: http-networking

## Worth learning next

- Configure least-request plus outlier detection and slow start in Envoy (or an Istio mesh) in front of a Node.js service with variable request cost.
- Client-side load balancing for gRPC services on Kubernetes, where many clients each act as a balancer.

## Source

- Issue on the web: https://systemdr.systemdrd.com/p/load-balancing-round-robin-least
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a2820dbe57aaec8)
