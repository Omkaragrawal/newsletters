---
title: "The Story Behind Creating DNS | Paul Mockapetris"
source: "Developing Dev"
date: 2026-10-19
topic: backend-apis
tags: [dns, networking, caching, distributed-systems, ttl]
link: "https://www.developing.dev/p/e071-paul-mockapetris"
---

## Summary

A podcast transcript in which Paul Mockapetris, the inventor of DNS, explains how the Internet went from one centrally maintained hosts file to a delegated, hierarchical naming system. He covers the design choices (a tree namespace of any depth, delegated management, lookups that walk down from the root), how TTL-based caching answered worries about performance, and how he migrated the network by loading the old host table into DNS every day. He also discusses why DNS is becoming more centralized at hyperscalers, the odd economics of country-code domains such as .nu and .ai, and how the RFC process changed once the IETF formed.

## Key takeaways

- Before DNS, every machine relied on a single hosts file maintained by the SRI NIC; registrations went through a growing phone-staffed office, which did not scale.
- DNS is a tree: resolution starts at the root, and each server only needs to know how to reach one level further down, so a resolver configured with the root servers can always find any name.
- There were three root servers at launch; today there are 13 root "clouds" of servers.
- Every answer carries a TTL, so resolvers cache records for seconds to a day; most lookups hit the cache and the network round-trips are paid rarely.
- Migration ran both systems side by side: the official host table was loaded into DNS daily, so DNS users saw everything while early adopters added names only to DNS.
- DNS hosting is drifting to a few large providers because running it has become complex; for big companies, faster resolution means more revenue.
- The original DNS RFCs (1983) predate the IETF (first met in 1986); RFCs now range from informational notes to standards-track documents with heavy process.

## Worth learning next

- How recursive resolvers, TTLs and negative caching interact with Node.js `dns.lookup` versus `dns.resolve`
- DNS-based service discovery and failover on AWS Route 53 and in Kubernetes CoreDNS
