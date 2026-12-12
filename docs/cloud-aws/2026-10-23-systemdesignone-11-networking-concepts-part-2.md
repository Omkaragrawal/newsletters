---
title: "11 Networking Concepts Explained in 11 Minutes"
source: "System Design One"
date: 2026-10-23
topic: cloud-aws
tags: [networking, dns, mtu, debugging]
link: "https://newsletter.systemdesign.one/p/computer-networking-fundamentals-for-software-engineers"
gmail_thread: "1a16986382922f89"
---

## Summary

This is part 2 of the networking series and covers how data moves inside and between local networks, each concept with a short analogy. It explains Ethernet framing, MAC addresses and ARP, and how switches learn MAC-to-port mappings. It then covers Wi-Fi channel sharing, static IPs, DHCP leases, default gateways, static routes and OSPF dynamic routing. It closes with ICMP and ping as diagnostic tools and suggests practising with ping, mtr and tcpdump. A sponsored webinar block at the top is unrelated to the content.

## Key takeaways

- IP addresses move packets between networks; MAC addresses move frames within one network, and ARP maps one to the other and caches the answer.
- Switches learn which MAC is behind each port from incoming frames and flood frames to unknown destinations within the VLAN; routers forward IP packets between networks.
- DHCP follows Discover, Offer, Request, Acknowledge (DORA) and hands out leases that must be renewed, along with subnet mask, gateway and DNS servers.
- A wrong default gateway breaks external reachability while local traffic still works, a classic misleading symptom.
- Static routes do not adapt when a path fails; OSPF floods link-state advertisements and runs Dijkstra to recompute lowest-cost paths.
- ICMP reports unreachable destinations, expired TTLs and "packet too big" (MTU) errors, but firewalls may drop it, so silence from ping does not prove a host is down.

## Links

### References
- [Google IPv6 Statistics](https://www.google.com/intl/en/ipv6/statistics.html) — Google's running measurement of the share of its users who reach Google over IPv6, with per-country adoption and availability maps.
- [More details about the October 4 outage](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) — Meta's account of its 2021 outage: a maintenance command cut every backbone link between data centres, an audit-tool bug failed to stop it, and the DNS servers then withdrew their BGP routes and became unreachable.
- [RFC 9293, Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html) — The 2022 consolidated TCP specification that gathers decades of updates and replaces the original RFC 793.
- [RFC 9000, QUIC: A UDP-Based Multiplexed and Secure Transport](https://www.rfc-editor.org/rfc/rfc9000.html) — The 2021 QUIC transport standard, covering flow-controlled streams, faster connection setup and moving a connection to a new network path.
- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) — The 2022 standard for HTTP's architecture, terminology and the features common to all HTTP versions.
- [RFC 9111, HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) — The 2022 spec for how HTTP caches behave and which headers control what may be stored.
- [RFC 8446, The Transport Layer Security Protocol Version 1.3](https://www.rfc-editor.org/rfc/rfc8446.html) — The 2018 TLS 1.3 standard that lets clients and servers talk over the internet without eavesdropping, tampering or forgery.
- [RFC 1035, Domain Names: Implementation and Specification](https://www.rfc-editor.org/rfc/rfc1035.html) — The 1987 DNS protocol specification that turns the concepts of its companion RFC 1034 into wire formats and behaviour.
- [RFC 4632, Classless Inter-domain Routing](https://www.rfc-editor.org/rfc/rfc4632.html) — The 2006 CIDR plan for assigning IPv4 space to save addresses and limit global routing-table growth, replacing RFC 1519.
- [RFC 4271, A Border Gateway Protocol 4](https://www.rfc-editor.org/rfc/rfc4271.html) — The 2006 BGP-4 specification for exchanging reachability between autonomous systems, including AS paths for loop prevention and policy, CIDR support and route aggregation.
- [Web Almanac 2025](https://almanac.httparchive.org/en/2025/) — Home of HTTP Archive's 2025 state-of-the-web report, with 16 data-driven chapters on page content, user experience, publishing platforms and content delivery.

## Packages and tools

- [ethtool](https://www.kernel.org/pub/software/network/ethtool/) — Linux tool for querying and setting Ethernet interface parameters such as speed and duplex. · area: cli-terminal
- [iproute2 (ip neigh, ip route, bridge fdb)](https://wiki.linuxfoundation.org/networking/iproute2) — Linux networking utilities: `ip neigh` shows the ARP table, `ip route` and `ip route add` show and add routes, and `bridge fdb` shows a switch's learned MAC table. · area: cli-terminal
- [Wireshark](https://www.wireshark.org/) — Packet analyzer, one of the tools suggested for practising these concepts. · area: observability
- [GNS3](https://www.gns3.com/) — Network emulator for building practice topologies with switches and routers. · area: devops-infra
- [iperf3](https://github.com/esnet/iperf) — Network throughput measurement tool. · area: observability
- [ISC Kea](https://www.isc.org/kea/) — Open-source DHCP server from ISC. · area: devops-infra
- [Terraform](https://www.terraform.io/) — Infrastructure-as-code tool, named in the article for managing network configuration. · area: devops-infra
- [ping](https://man7.org/linux/man-pages/man8/ping.8.html) — ICMP echo tool for checking reachability and round-trip time. · area: cli-terminal
- [mtr](https://github.com/traviscross/mtr) — Traceroute plus ping that reports latency and loss at each hop. · area: cli-terminal
- [tcpdump](https://www.tcpdump.org/) — Command-line packet capture, suggested with ping and mtr for hands-on practice. · area: cli-terminal
- [traceroute](https://github.com/openbsd/src/tree/master/usr.sbin/traceroute) — Path tracer that uses ICMP and TTL expiry to list the routers along a path. · area: cli-terminal

## Worth learning next

- AWS VPC route tables, subnets and gateways mapped to these concepts
- Path MTU discovery problems when ICMP is blocked in cloud networks
- Troubleshooting pod and service connectivity in Kubernetes with tcpdump and mtr

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/computer-networking-fundamentals-for-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a16986382922f89)
