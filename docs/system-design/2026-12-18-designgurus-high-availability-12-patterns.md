---
title: "High Availability in System Design: 12 Patterns and Their Trade-offs"
source: "System Design Nuggets"
date: 2026-12-18
topic: system-design
tags: [availability, fault-tolerance, redundancy, load-balancing, health-checks, reliability]
link: "https://designgurus.substack.com/p/12-high-availability-patterns-every"
gmail_thread: "1a28987287e5e8ee"
---

## Summary

A long guide to high availability that opens with a "four nines" payments service that still loses nearly three hours in a quarter, from a bad deploy, a slow manual failover, a blocking dependency and a retry storm, none of them hardware failures. It sets out the maths (nines, MTBF and MTTR, series and parallel composition), failure domains and single points of failure, then walks through twelve patterns from redundancy and load balancing to cell-based isolation, with safe deployment, testing and a decision guide. The email shows the foundations and the first two patterns; the rest of the post goes beyond what the email covers.

## Key takeaways

- Redundancy only helps across failure domains that fail independently: three servers on the same buggy build have the availability of one for that bug, and most real outages are correlated software or operational failures, not hardware.
- Availability = MTBF / (MTBF + MTTR); cutting recovery time through automation, fast detection and safe rollbacks is usually cheaper than preventing every failure. At five nines recovery must be fully automatic.
- Dependencies in series multiply: four required components at 99.9% give about 99.6%. Two independent replicas at 99% give 99.99%, and the word "independent" carries the whole formula.
- Size redundancy for the failure case: four servers at 80% become three at about 107% after one fails; for zone failure across three zones, keep each under about 66%. Autoscaling takes minutes, so headroom must already exist.
- Hunt single points of failure along the request path: a lone load balancer, database primary, DNS provider, shared broker, cron host, an expiring certificate, or the one person holding credentials.
- Layer 4 balancers route connections fast and protocol-agnostic; layer 7 balancers understand HTTP, so they can route by path or header, terminate TLS and retry safely; DNS and anycast spread traffic across regions.

## Links

- [High Availability in System Design: 12 Patterns and Their Trade-offs](https://designgurus.substack.com/p/12-high-availability-patterns-every) — The post itself; beyond the email it covers failover, active-active, stateless services, replication, multi-region, leader election, load shedding, queue decoupling, cell-based isolation, safe deploys and a pattern trade-off table.

## Worth learning next

- Compute the composite availability of your own service's request path and find which required dependency costs the most nines.
- Cell-based architecture and safe deployment (canaries, automatic rollback), since change causes most outages.
- Retry budgets and load shedding to stop retry storms turning a blip into an outage.

## Source

- Issue on the web: https://designgurus.substack.com/p/12-high-availability-patterns-every
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a28987287e5e8ee)
