---
title: "IPv6-Only Backends: The NAT64 Tollbooth for Modern Services"
source: "The Backend Developers"
date: 2026-11-30
topic: backend-apis
tags: [networking, ipv6, nat64, dns, mtu]
link: "https://thebackenddevelopers.substack.com/p/ipv6-only-backends-the-nat64-tollbooth"
gmail_thread: "1a22b52cb445ac04"
---

## Summary

With the IPv4 pool exhausted and addresses now expensive, large operators run IPv6-only backends and reach IPv4-only services through NAT64 plus DNS64. The issue explains how the pair works, the stateful vs stateless trade-off, where production incidents actually come from (MTU, fragmentation, ICMP translation), and why most application code needs no change.

## Key takeaways

- NAT64 (RFC 6146/6052) translates IPv6 to IPv4 at a gateway; IPv4 destinations are embedded in the well-known prefix `64:ff9b::/96` (e.g. 192.0.2.1 becomes `64:ff9b::c000:201`).
- DNS64 (RFC 6147) synthesises AAAA records from A records using that prefix; DNS64 and NAT64 must be deployed together and co-located, or you get routing asymmetries.
- Stateful NAT64 shares one IPv4 address across many clients via ports (the usual choice when IPv4 is scarce); stateless maps 1:1 and needs one IPv4 address per IPv6 host.
- Outages happen at the translation boundary: IPv6 minimum MTU 1,280 and end-to-end fragmentation vs IPv4 router fragmentation, translators reassembling fragments, and ICMPv6 "Packet Too Big" mapping imperfectly to ICMPv4. Clamp TCP MSS at the gateway, never blanket-block ICMPv6, and monitor ICMP error rates there.
- Applications mostly just work if they resolve with `getaddrinfo` (with `AI_ADDRCONFIG`) and try addresses in order; browsers use Happy Eyeballs (RFC 8305). Test in an IPv6-only environment to catch regressions.
- Tooling: Jool (kernel/Netfilter, high throughput), Tayga (userspace, simpler), BIND 9 and Unbound support DNS64; cloud providers and gateways like Envoy now offer it as a managed feature.

## Links

- [IPv6-Only Backends: The NAT64 Tollbooth for Modern Services](https://thebackenddevelopers.substack.com/p/ipv6-only-backends-the-nat64-tollbooth) — The issue itself; its numbered citations are plain text with no URLs, so there are no outbound links. It explains NAT64 with DNS64, stateful versus stateless translation, MTU and ICMP pitfalls at the translation boundary, and why most application code needs no change.

## Packages and tools

- [Jool](https://jool.mx/) — Netfilter-based NAT64 and SIIT translator for Linux, the high-throughput option. · area: http-networking
- [TAYGA](https://github.com/apalrd/tayga) — Userspace stateless NAT64 daemon, simpler to run than kernel-based translators. · area: http-networking
- [BIND 9](https://www.isc.org/bind/) — DNS server that can synthesise AAAA records for DNS64. · area: http-networking
- [Unbound](https://nlnetlabs.nl/projects/unbound/about/) — Recursive DNS resolver with a DNS64 module. · area: http-networking
- [getdns](https://getdnsapi.net/) — Modern DNS resolution library named in the article. · area: http-networking
- [Envoy](https://www.envoyproxy.io/) — Proxy and API gateway named among gateways that handle IPv6 and NAT64 setups. · area: http-networking
- [Kong](https://konghq.com/) — API gateway named alongside Envoy. · area: http-networking

## Worth learning next

- How Node.js resolves addresses (`dns.lookup` vs `dns.resolve`, `autoSelectFamily`/Happy Eyeballs in `net.connect`) on IPv6-only hosts.
- IPv6-only subnets and NAT64/DNS64 options in AWS VPCs.

## Source

- Issue on the web: https://thebackenddevelopers.substack.com/p/ipv6-only-backends-the-nat64-tollbooth
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a22b52cb445ac04)
