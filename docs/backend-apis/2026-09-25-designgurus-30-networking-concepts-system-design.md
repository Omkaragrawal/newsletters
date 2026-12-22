---
title: "30 Networking Concepts for System Design Interviews in 90 Minutes [2026 Edition]"
source: "System Design Nuggets"
date: 2026-09-25
topic: backend-apis
tags: [networking, system-design-interview, latency, cdn, dns, tls]
link: "https://designgurus.substack.com/p/30-networking-concepts-for-system"
gmail_thread: "1a0d5e4a57226225"
---

## Summary

A tiered guide to the networking knowledge that system design interviewers probe after the high-level boxes are drawn: ten foundational, ten intermediate and ten advanced concepts, each with its mechanism and how to use it in an answer. Free preview only: the email covers the first eight foundational items (IP and ports, DNS, TCP, UDP, HTTP/HTTPS, status codes, latency vs bandwidth, CDNs) before the paywall.

## Key takeaways

- A first HTTPS request costs DNS (20-100 ms) plus three round trips (TCP handshake, TLS 1.3 handshake, HTTP request) before the first byte; keep-alive, session resumption and HTTP/2 multiplexing exist to cut those trips.
- Lower DNS TTL to about 60 s a day before a planned migration, make the change, then restore it; short TTLs are also what make DNS failover work.
- CDNs cut latency mainly by moving the TCP/TLS endpoint near the user (Tokyo to New York handshake ~170 ms vs under 10 ms to a local edge); cache hit rate is the key CDN metric.
- Latency and bandwidth are independent; rough budgets: in-DC ~0.5 ms, cross-AZ 1-2 ms, US cross-region ~60 ms, US-Europe 80-120 ms, US-Asia 150-200 ms.
- Status codes carry design meaning: 301 is cached by browsers (less load) while 302 hits the server every time (analytics); a rate limiter should return 429 with Retry-After; 401 is unauthenticated, 403 is forbidden.
- Use UDP for latency-sensitive paths that tolerate loss (video, games, DNS, QUIC), TCP where integrity matters.

## Links

- [30 Networking Concepts for System Design Interviews](https://designgurus.substack.com/p/30-networking-concepts-for-system) — The post itself (paywalled after concept 8).

## Worth learning next

- HTTP/2 and HTTP/3 (QUIC) in Node.js: what `undici` connection pooling and keep-alive change for service-to-service latency.
- Connection vs read timeouts and how to set both on outbound calls.

## Source

- Issue on the web: https://designgurus.substack.com/p/30-networking-concepts-for-system
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a0d5e4a57226225)
