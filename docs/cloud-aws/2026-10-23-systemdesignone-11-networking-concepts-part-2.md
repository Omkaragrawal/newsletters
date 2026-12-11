---
title: "11 Networking Concepts Explained in 11 Minutes"
source: "System Design One"
date: 2026-10-23
topic: cloud-aws
tags: [networking, dns, mtu, debugging]
link: "https://newsletter.systemdesign.one/p/computer-networking-fundamentals-for-software-engineers"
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

## Worth learning next

- AWS VPC route tables, subnets and gateways mapped to these concepts
- Path MTU discovery problems when ICMP is blocked in cloud networks
- Troubleshooting pod and service connectivity in Kubernetes with tcpdump and mtr
