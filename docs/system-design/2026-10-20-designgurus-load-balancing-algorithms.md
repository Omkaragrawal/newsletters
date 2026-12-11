---
title: "Load Balancing Algorithms: How They Work, When to Use Each, and What the Choice Actually Changes"
source: "System Design Nuggets"
date: 2026-10-20
topic: system-design
tags: [load-balancing, canary-deployment, nginx, system-design-interview, latency]
link: "https://designgurus.substack.com/p/load-balancing-algorithms-how-they"
---

## Summary

A guide arguing that the load-balancing algorithm is not a configuration detail: with the same hardware and traffic, different algorithms give different utilization, tail latency and failure behaviour. It frames the choice around four workload properties: how much request duration varies, whether servers have equal capacity, whether sessions are sticky, and how widely users and servers are spread geographically. The free part explains round robin and weighted round robin in depth (mechanism, where they work, where they fail, sample interview answers) and starts on least connections; the remaining algorithms (IP hash, random, least response time, consistent hashing) are behind the paywall.

## Key takeaways

- Round robin cycles through servers with an atomic counter; it suits identical servers handling similar, stateless requests, such as a static-asset origin.
- Round robin balances request counts, not load: with mixed fast and slow requests, one server can build a backlog while another sits idle.
- Weighted round robin sends traffic in proportion to capacity; Nginx's smooth weighted round robin spreads picks evenly instead of in bursts.
- Weighted round robin is the standard tool for canary releases and gradual traffic shifts (5-10%, then 50%, then 100%) while watching error rates and latency.
- Capacity weights still assume every request costs the same, so variable request duration breaks them too.
- Least connections routes to the server with the fewest active connections, which follows actual busyness better when request durations vary.

## Worth learning next

- Configuring least_conn and weighted upstreams in Nginx in front of Node.js services
- Kubernetes Service and ingress load-balancing behaviour, and consistent hashing for sticky routing
