---
title: "Networking - A Deep Dive"
source: "System Design One"
date: 2026-10-19
topic: cloud-aws
tags: [networking, vpc, ipv6, latency, connection-pooling]
link: "https://newsletter.systemdesign.one/p/networking-fundamentals-software-engineers"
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

## Worth learning next

- Designing an AWS VPC with Terraform: public, private and isolated subnets, route tables and NAT gateways
- Kubernetes pod and service CIDR planning with a CNI such as the AWS VPC CNI
- Keep-alive agents and connection pooling in Node.js to avoid ephemeral port exhaustion
