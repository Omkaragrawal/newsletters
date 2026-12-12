---
title: "Latency, Throughput, and Bandwidth in System Design: How They Connect"
source: "System Design Nuggets"
date: 2026-10-27
topic: system-design
tags: [latency, throughput, networking, performance, system-design-interview]
link: "https://designgurus.substack.com/p/performance-basics-every-backend"
gmail_thread: "1a17e267bc476f54"
---

## Summary

A fundamentals piece separating three things engineers lump together as "slow": latency (time for one operation), throughput (achieved work per unit time) and bandwidth (a link's maximum capacity). It uses a highway analogy (car travel time vs lanes vs cars arriving per hour) and breaks latency into propagation, transmission, processing and queuing components. The full guide continues with Little's Law, bandwidth-delay product, percentiles and optimisation trade-offs; the email covers definitions and latency sources.

## Key takeaways

- Latency and throughput describe system behaviour; bandwidth describes a resource ceiling. Throughput over a link is always at or below bandwidth.
- Watch units: 1 Gbps is at most ~125 MB/s before protocol overhead.
- Propagation delay is physics: light in fibre travels ~200,000 km/s, so a New York-London round trip can't beat ~55 ms (70+ ms in practice). Only moving data closer (CDNs, regional deployments) helps.
- Transmission delay = payload size / bandwidth; it matters for big payloads on slow links, not small packets on fast ones.
- Processing delay (parsing, business logic, DB queries) and queuing add on top; user-perceived response time includes all of them.
- Classic mistake: buying more bandwidth to fix a latency problem. Diagnose which of the three is actually the constraint first.

## Links

- [Latency, Throughput, and Bandwidth in System Design: How They Connect](https://designgurus.substack.com/p/performance-basics-every-backend) — The article itself, which has no outbound content links. It defines the three measures with a highway analogy and breaks latency into propagation, transmission, processing and queuing delay; the rest of the guide is behind a paywall.

## Worth learning next

- Little's Law (concurrency = throughput x latency) for sizing Node.js connection pools and worker concurrency.
- Measuring p95/p99 latency rather than averages in service dashboards.

## Source

- Issue on the web: https://designgurus.substack.com/p/performance-basics-every-backend
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a17e267bc476f54)
