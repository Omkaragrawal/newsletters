---
title: "How DNS Actually Resolves a Name"
source: "The Coding Gopher"
date: 2026-11-16
topic: backend-apis
tags: [dns, networking, caching, ttl, migrations]
link: "https://thecodinggopher.substack.com/p/how-dns-actually-resolves-a-name"
gmail_thread: "1a1e103a6f204e07"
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

## Links

- [How DNS Actually Resolves a Name](https://thecodinggopher.substack.com/p/how-dns-actually-resolves-a-name) — The article itself; it has no outbound references. It follows one lookup from the OS stub resolver through a recursive resolver to the root, TLD and authoritative servers, explains caching and TTLs at each hop, and covers record types, safe migrations, UDP/TCP transport, encrypted DNS and famous outages.

## Packages and tools

- [dig](https://www.isc.org/bind/) — DNS query CLI shipped with ISC BIND; `dig +trace` shows the full delegation walk from the root. · area: cli-terminal
- [systemd-resolved](https://www.freedesktop.org/software/systemd/man/latest/systemd-resolved.service.html) — Linux system service that caches DNS answers for local programs. · area: http-networking
- [mDNSResponder](https://github.com/apple-oss-distributions/mDNSResponder) — Apple's resolver daemon that caches DNS lookups on macOS. · area: http-networking
- [Cloudflare 1.1.1.1](https://one.one.one.one/) — Public recursive resolver named as a common alternative to an ISP resolver. · area: http-networking
- [Google Public DNS](https://developers.google.com/speed/public-dns) — Public recursive resolver at 8.8.8.8. · area: http-networking

## Worth learning next

- DNS caching behaviour in Node.js (dns.lookup vs dns.resolve, libuv threadpool, keep-alive agents holding stale IPs).
- Route 53 routing policies and health checks for failover.
- CoreDNS and service discovery inside Kubernetes.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/how-dns-actually-resolves-a-name
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a1e103a6f204e07)
