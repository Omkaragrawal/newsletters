---
title: "HTTP/1.1 vs HTTP/2 vs HTTP/3: What Actually Changed"
source: "The Coding Gopher"
date: 2026-12-12
topic: backend-apis
tags: [http, http2, http3, quic, head-of-line-blocking, tls]
link: "https://thecodinggopher.substack.com/p/http1-vs-http2-vs-http3"
gmail_thread: "1a266e898687e84b"
---

## Summary

Each HTTP version removes one specific bottleneck from the one before. HTTP/1.1 allows one request at a time per connection, so browsers open about six connections. HTTP/2 multiplexes streams over a single TCP connection but still stalls every stream when one packet is lost. HTTP/3 replaces TCP with QUIC over UDP so loss only blocks the stream it hit. The post ends with when each version is worth turning on.

## Key takeaways

- HTTP/1.1 is a text protocol with persistent connections but one request in flight at a time. Pipelining was in the spec but responses had to return in order and proxies broke it, so browsers shipped it disabled. Domain sharding, sprites and giant bundles were workarounds for the ~6 connections per host limit.
- HTTP/2 keeps the same semantics but sends binary frames tagged with stream IDs, interleaved on one connection: multiplexing, HPACK header compression (indexes instead of repeated cookies and user-agent), and one TCP and TLS handshake with one congestion window. Server push rarely helped and Chrome removed it in 2022. Sharding hacks become counterproductive.
- TCP doesn't know about streams, so one lost packet holds back bytes for every stream. On lossy mobile networks (1-2% loss) HTTP/2 can be slower than HTTP/1.1's six independent connections. TCP can't be fixed quickly because it lives in kernels and middleboxes.
- HTTP/3 (RFC 9114) runs on QUIC: per-stream loss recovery, a combined transport and TLS 1.3 handshake (1 RTT new, 0-RTT on resumption), connection IDs that survive a Wi-Fi to cellular switch, and encrypted headers that stop middlebox ossification. Accept 0-RTT only for idempotent requests, because the first packet can be replayed.
- Negotiation: HTTP/1.1 and HTTP/2 via ALPN in the TLS handshake (browsers use HTTP/2 only over TLS). HTTP/3 is advertised with `Alt-Svc: h3=":443"` or an HTTPS DNS record and tried on the next connection; if UDP is blocked the browser silently falls back to HTTP/2, so always keep serving HTTP/2.
- Where it matters: turn on HTTP/2 and HTTP/3 at the CDN or load balancer for public sites (mobile users gain most). Inside a data centre HTTP/2 is the sweet spot (gRPC). QUIC runs in user space and encrypts every packet, so it costs noticeably more CPU per byte. HTTP/1.1 is still the easiest to debug with curl.

## Links

- [HTTP/1.1 vs HTTP/2 vs HTTP/3: What Actually Changed](https://thecodinggopher.substack.com/p/http1-vs-http2-vs-http3) — The issue has no outbound content links apart from the author's course and partner plugs. It explains the bottleneck each HTTP version removed (one request per connection, then TCP head-of-line blocking), how versions are negotiated with ALPN and Alt-Svc, and where HTTP/2 and HTTP/3 are worth enabling.

## Packages and tools

- [curl](https://curl.se/) — Command-line HTTP client; the post recommends it as the easiest way to debug HTTP/1.1 traffic. · area: cli-terminal
- [gRPC](https://grpc.io/) — RPC framework built on HTTP/2; cited as the reason HTTP/2 is the sweet spot inside a data centre. · area: http-networking

## Worth learning next

- Check what your Node.js services and load balancer actually speak: `node:http2`, ALPN settings, and whether the ALB or CDN in front advertises `h3`.
- gRPC over HTTP/2 connection pinning and client-side load balancing in Kubernetes.
- QUIC internals: connection IDs, congestion control in user space, and why 0-RTT replay matters for API design.

## Source

- Issue on the web: https://thecodinggopher.substack.com/p/http1-vs-http2-vs-http3
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a266e898687e84b)
