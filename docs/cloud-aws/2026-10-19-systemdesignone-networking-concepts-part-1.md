---
title: "Networking - A Deep Dive"
source: "System Design One"
date: 2026-10-19
topic: cloud-aws
tags: [networking, vpc, ipv6, latency, connection-pooling]
link: "https://newsletter.systemdesign.one/p/networking-fundamentals-software-engineers"
gmail_thread: "1a154a2a77404b6a"
---

## Summary

Part 1 of a series on networking concepts every software engineer should know, framed around a full-stack engineer whose small VPC change took down production. It covers ten topics: the network stack, encapsulation, IP addressing, subnets and CIDR, VPCs, routing and forwarding, NAT, BGP, ports and sockets, and VPNs. Each gets a plain explanation, an analogy and a "why it matters" section with practical tools (tcpdump, Wireshark, traceroute, mtr, ss, sysctl). The focus is on what goes wrong in cloud networks: overlapping CIDR ranges, missing routes, port exhaustion and MTU problems.

## Key takeaways

- Layered thinking speeds up debugging: a lost database connection can be DNS (application), a blocked port or failed TLS handshake (transport), or a routing issue (internet layer).
- Headers add real overhead: a 10-byte payload over TCP/IPv4/Ethernet carries 58 bytes of protocol overhead, so very small messages waste bandwidth.
- CIDR prefix length sets subnet size (/16 = 65,536 addresses, /24 = 256, /28 = 16); a common layout is public subnets for load balancers, private for app servers and isolated ones for databases.
- Plan VPC address ranges up front and check for overlaps with Kubernetes pod ranges and peered or on-prem networks; NAT gateways and cross-region traffic also add cost.
- Routers pick the most specific matching route (longest prefix match) and fall back to a default route; TCP sequence numbers handle reordering and loss.
- A NAT gateway lets private servers reach the internet without public IPs, but NAT is not a firewall; BGP misconfiguration (as in Facebook's 2021 outage) can make services unreachable.
- A TCP connection is a four-tuple; with roughly 28,000 default ephemeral ports on Linux, busy proxies can run out of ports, so use connection pooling and keep-alive.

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

- [tcpdump](https://www.tcpdump.org/) — Command-line packet capture, suggested when a transport-layer problem is suspected. · area: cli-terminal
- [curl](https://curl.se/) — Command-line HTTP client, suggested when an application-layer problem is suspected. · area: cli-terminal
- [Wireshark](https://www.wireshark.org/) — Packet analyzer for reading frames and seeing what each layer's headers add. · area: observability
- [Terraform](https://www.terraform.io/) — Infrastructure-as-code tool, suggested for defining CIDR plans and checking overlaps with the Kubernetes pod range. · area: devops-infra
- [Amazon VPC](https://aws.amazon.com/vpc/) — AWS virtual private cloud, which supports IPv4-only, dual-stack and IPv6-only subnets. · area: devops-infra
- [Kubernetes](https://kubernetes.io/) — Container orchestrator whose IPv4, IPv6 or dual-stack networking depends on cluster and CNI support. · area: devops-infra
- [traceroute](https://github.com/openbsd/src/tree/master/usr.sbin/traceroute) — Classic path tracer for seeing the hops packets take. · area: cli-terminal
- [mtr](https://github.com/traviscross/mtr) — Combined traceroute and ping that shows latency and packet loss per hop. · area: cli-terminal
- [ss and ip (iproute2)](https://wiki.linuxfoundation.org/networking/iproute2) — Linux networking utilities; `ss` lists active sockets, useful when chasing ephemeral port exhaustion. · area: cli-terminal
- [sysctl](https://man7.org/linux/man-pages/man8/sysctl.8.html) — Linux kernel parameter tool, used to check or widen the ephemeral port range. · area: cli-terminal
- [BIRD](https://bird.network.cz/) — Internet routing daemon, suggested for configuring BGP. · area: http-networking
- [RIPE RIS](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) — RIPE NCC's routing information service, suggested for inspecting public BGP announcements. · area: observability
- [WireGuard](https://www.wireguard.com/) — Simple modern VPN with up-to-date cryptography, suggested for straightforward VPN setups (IPsec when enterprise interoperability matters). · area: security

## Worth learning next

- Designing an AWS VPC with Terraform: public, private and isolated subnets, route tables and NAT gateways
- Kubernetes pod and service CIDR planning with a CNI such as the AWS VPC CNI
- Keep-alive agents and connection pooling in Node.js to avoid ephemeral port exhaustion

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/networking-fundamentals-software-engineers
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a154a2a77404b6a)
