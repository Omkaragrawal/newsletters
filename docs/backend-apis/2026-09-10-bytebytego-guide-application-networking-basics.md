---
title: "A Guide to Application Networking Basics"
source: "ByteByteGo"
date: 2026-09-10
topic: backend-apis
tags: [networking, http, tls, dns, load-balancing]
link: "https://blog.bytebytego.com/p/a-guide-to-application-networking"
gmail_thread: "1a08bf7063e61b74"
---

## Summary

A guide to the networking behind a single API call. Free preview only: the email covers just the opening walkthrough of what happens when a web app calls an order endpoint (DNS lookup, routing, TCP and TLS handshakes, the load balancer choosing an instance) before the paywall.

## Key takeaways

- One "simple" HTTPS call involves a DNS lookup (often returning a load balancer's address, not a server's), OS routing decisions across local networks and ISPs, a TCP handshake, a TLS handshake, and then the request.
- The load balancer picks a healthy instance and the response travels back the same path, so latency and failures can come from any of these hops, not only your application code.
- Connection setup (TCP plus TLS) happens before any HTTP bytes move, which is why connection reuse and keep-alive matter for latency.

## Links

- [A Guide to Application Networking Basics](https://blog.bytebytego.com/p/a-guide-to-application-networking) — The full guide (not read: paywall, free preview only).

## Worth learning next

- HTTP keep-alive and connection pooling in Node.js (undici agents) to avoid repeated TCP/TLS handshakes.
- How DNS TTLs interact with load balancers and client-side caching.

## Source

- Issue on the web: https://blog.bytebytego.com/p/a-guide-to-application-networking
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a08bf7063e61b74)
