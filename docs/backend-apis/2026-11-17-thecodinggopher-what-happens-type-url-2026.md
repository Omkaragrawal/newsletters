---
title: "What Happens When You Type a URL (2026 Edition)"
source: "The Coding Gopher"
date: 2026-11-17
topic: backend-apis
tags: [networking, dns, http3, quic, tls, cdn]
link: "https://thecodinggopher.substack.com/p/what-happens-when-you-type-a-url"
---

## Summary

A step-by-step walk from pressing Enter to pixels on screen, updated for current protocols. It covers browser-side short circuits (HSTS, service workers, HTTP cache, connection reuse), DNS including the HTTPS record type, TCP+TLS versus QUIC handshakes, post-quantum key exchange, anycast CDN edges, origin processing, and the rendering pipeline. It ends with where the latency actually goes on a cold visit.

## Key takeaways

- Most requests never hit the network: HSTS rewrites, service workers, fresh cache entries and open connections are checked first.
- The DNS HTTPS record (type 65) can advertise alpn=h3, IP hints and ECH keys, letting browsers use HTTP/3 on the first visit; otherwise Alt-Svc upgrades later.
- Round trips: TCP + TLS 1.3 costs two before the request, QUIC one, and 0-RTT none on resume (only for idempotent requests because of replay risk).
- Happy Eyeballs (RFC 8305) races IPv4 if IPv6 has not connected in about 250 ms.
- Browsers now default to hybrid post-quantum key exchange (X25519MLKEM768); public TLS cert lifetimes are capped at 200 days, heading to 47 days by 2029.
- 103 Early Hints lets the server trigger preloads while the origin is still computing; CDNs give the biggest latency win by shrinking each round trip.

## Worth learning next

- HTTP/3 and QUIC support in Node.js and in load balancers (ALB, CloudFront).
- Cache-Control, ETag revalidation and CDN caching strategy for APIs.
- Automating short-lived TLS certificate renewal on AWS (ACM) and Kubernetes (cert-manager).
