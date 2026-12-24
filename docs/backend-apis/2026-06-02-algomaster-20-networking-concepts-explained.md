---
title: "20 Networking Concepts Explained in 15 Minutes"
source: "AlgoMaster"
date: 2026-06-02
topic: backend-apis
tags: [networking, dns, tls, load-balancing, cdn, system-design-interview]
link: "https://blog.algomaster.io/p/20-networking-concepts-explained"
gmail_thread: "19e86ce9f3f6b5d8"
---

## Summary

A compact primer on the twenty networking ideas that come up most in system design interviews and production work, in five groups: addressing (IP, DNS, ports, MAC, NAT, DHCP), packets and layers (packets, OSI, subnetting and CIDR, routers vs switches), protocols (TCP vs UDP, HTTP/HTTPS, TLS, WebSocket), infrastructure (firewalls, VPNs, forward vs reverse proxies, load balancers, CDNs) and performance (latency vs bandwidth vs throughput). Each concept gets a short explanation with concrete examples.

## Key takeaways

- Latency, bandwidth and throughput are different levers: caches and CDNs cut latency, more capacity raises bandwidth, and compression, fewer round trips and better protocols raise throughput; a 1 Gbps link to a server across the world still feels slow.
- For most backend work layers 3 (IP, routing), 4 (TCP/UDP) and 7 (HTTP, DNS) matter most; layer separation is why you can swap Wi-Fi for fibre without touching the app.
- NAT maps many private IP:port pairs onto one public IP with new ports and keeps a table to route replies; it saved IPv4 but is why peer-to-peer needs help across NATs.
- Write firewall and security-group rules as CIDR ranges with a final deny-all (for example allow 10.0.1.0/24 to the database); stateful firewalls let replies back automatically, stateless ones check each packet alone.
- Load balancers are usually reverse proxies with an algorithm (round robin, least connections, IP hash, weighted) plus health checks that drop a dead instance from rotation.
- QUIC (HTTP/3) runs on UDP but adds reliability in the protocol; TLS 1.3 cuts handshake round trips and session resumption makes repeat connections faster.
- Use WebSockets for two-way real-time traffic; for one-way server pushes, Server-Sent Events are simpler.

## Links

- [IP address](https://algomaster.io/learn/system-design/ip-address) — AlgoMaster lesson expanding on IPv4 vs IPv6 and public vs private addresses. (not read: fetch limit)
- [Domain Name System (DNS)](https://algomaster.io/learn/system-design/domain-name-system-dns) — Lesson on the resolver walk from root to TLD to authoritative server and caching. (not read: fetch limit)
- [Address Resolution Protocol](https://en.wikipedia.org/wiki/Address_Resolution_Protocol) — Wikipedia's reference on how a host maps an IP on the local network to a MAC address. (not read: fetch limit)
- [OSI model](https://algomaster.io/learn/system-design/osi) — Lesson on the seven layers and what each is responsible for. (not read: fetch limit)
- [TCP vs UDP](https://algomaster.io/learn/system-design/tcp-vs-udp) — Lesson comparing reliable ordered delivery with lightweight connectionless delivery. (not read: fetch limit)
- [HTTP/HTTPS](https://algomaster.io/learn/system-design/http-https) — Lesson on the stateless request-response model and HTTP over TLS. (not read: fetch limit)
- [SSL/TLS](https://algomaster.io/learn/system-design/ssl-tls) — Lesson on the handshake, certificates and the guarantees TLS gives. (not read: fetch limit)
- [WebSockets](https://algomaster.io/learn/system-design/websockets) — Lesson on upgrading an HTTP connection to a persistent two-way channel. (not read: fetch limit)
- [Proxy vs reverse proxy](https://algomaster.io/learn/system-design/proxy-vs-reverse-proxy) — Lesson on which side each proxy represents and what reverse proxies do in production. (not read: fetch limit)
- [Load balancers](https://algomaster.io/learn/system-design/load-balancers) — Lesson on balancing algorithms and health checks. (not read: fetch limit)
- [Content delivery network (CDN)](https://algomaster.io/learn/system-design/content-delivery-network-cdn) — Lesson on edge caching, TLS termination and DDoS absorption. (not read: fetch limit)
- [Latency vs throughput](https://algomaster.io/learn/system-design/latency-vs-throughput) — Lesson separating latency, bandwidth and throughput. (not read: fetch limit)

## Packages and tools

- [Nginx](https://nginx.org/) — Web server often used as a reverse proxy and load balancer · area: http-networking
- [HAProxy](https://www.haproxy.org/) — TCP/HTTP load balancer and reverse proxy · area: http-networking
- [Envoy](https://www.envoyproxy.io/) — Cloud-native proxy used at the edge and in service meshes · area: http-networking
- [WireGuard](https://www.wireguard.com/) — Modern VPN protocol named among VPN building blocks · area: security

## Worth learning next

- AWS VPC design: CIDR planning per availability zone and security groups
- HTTP/3 and QUIC behaviour behind load balancers for Node.js services
- WebSockets vs SSE for real-time features in Node.js

## Source

- Issue on the web: https://blog.algomaster.io/p/20-networking-concepts-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e86ce9f3f6b5d8)
