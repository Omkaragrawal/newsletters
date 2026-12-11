---
title: "How DNS Actually Resolves a Name"
source: "The Coding Gopher"
date: 2026-11-16
topic: backend-apis
tags: [dns, networking, caching, ttl, migrations]
link: "https://thecodinggopher.substack.com/p/how-dns-actually-resolves-a-name"
---

## Summary

A walkthrough of a DNS lookup from the OS stub resolver through a recursive resolver to root, TLD and authoritative servers, with caching at every step. It covers the delegation tree, the record types engineers actually use, why "propagation" is just caches expiring, how to migrate records safely, and how DNS transport, privacy and outages work.

## Key takeaways

- The OS checks /etc/hosts and its cache, then asks one recursive resolver; on a miss the resolver follows referrals root -> TLD -> authoritative and caches every answer for its TTL.
- `dig +trace <name>` shows the whole delegation walk.
- 13 root server names front 1,800+ anycast instances; glue records solve the chicken-and-egg problem when name servers live inside their own zone.
- CNAME cannot sit at the zone apex, hence provider ALIAS/ANAME flattening; negative answers (NXDOMAIN) are cached too, for the SOA-defined time.
- Safe migration: lower the TTL a day ahead, wait out the old TTL, switch, and keep the old server running because some clients (connection pools, JVMs, mobile apps) cache addresses much longer.
- UDP first with TCP fallback on truncation (EDNS buffer around 1,232 bytes); DoH/DoT encrypt the hop to the resolver, DNSSEC signs but does not encrypt; DNS is a single point of failure (Dyn 2016, Facebook 2021).

## Worth learning next

- DNS caching behaviour in Node.js (dns.lookup vs dns.resolve, libuv threadpool, keep-alive agents holding stale IPs).
- Route 53 routing policies and health checks for failover.
- CoreDNS and service discovery inside Kubernetes.
