---
title: "HTTP1 vs HTTP2 vs HTTP3 (Part 2)"
source: "System Design One"
date: 2026-10-17
topic: backend-apis
tags: [http, http3, quic, networking, performance]
link: "https://newsletter.systemdesign.one/p/http2-vs-http3-explained"
gmail_thread: "1a14a1488ff30630"
---

## Summary

Part 2 of a "concepts every engineer must know" series walks through the features of HTTP/2 and why HTTP/3 was still needed. The free part covers multiplexing, HPACK header compression, flow control, stream prioritization, server push versus 103 Early Hints, and TCP head-of-line blocking, each with a short analogy and a way to verify it in practice. The thread running through it: HTTP/2 fixed application-level queuing, but one lost TCP packet still stalls every stream on the connection, which is why HTTP/3 moved to QUIC over UDP. The QUIC sections are subscriber-only.

## Key takeaways

- Multiplexing interleaves frames of many requests over one connection, so a slow response no longer blocks the others; it also makes many small cacheable files cheaper than one big bundle.
- HPACK uses a static table, a per-connection dynamic table and Huffman coding, so repeated headers (cookies, auth tokens, user agent) shrink to index references after the first request.
- Flow control works per stream and per connection with a default initial window of 65,535 bytes extended by WINDOW_UPDATE frames; large uploads and gRPC streams often hit this limit before bandwidth.
- HTTP/2's dependency-tree prioritization was replaced by a simpler scheme: urgency 0 to 7 plus an incremental flag. Browsers expose hints via `fetchpriority="high"`.
- Server push is effectively dead (disabled in Chrome, removed from Firefox); 103 Early Hints sends Link headers for preconnect/preload instead, but only about 2.9% of desktop pages use it.
- TCP head-of-line blocking: TCP delivers one ordered byte stream, so a single lost packet stalls all HTTP/2 streams; on lossy networks HTTP/2 can lose to HTTP/1.1's six parallel connections.
- Useful tools: the devtools protocol and priority columns, WebPageTest, Wireshark, `nghttp`, `ss -i` and `tcpdump`.

## Links

- [HTTP1 vs HTTP2 vs HTTP3 (Part 2)](https://newsletter.systemdesign.one/p/http2-vs-http3-explained) — The article itself, whose free part has no outbound references: it explains HTTP/2 multiplexing, HPACK, flow control, prioritization, server push versus 103 Early Hints and TCP head-of-line blocking, each with a tool to verify it. The QUIC sections and any reference list sit behind the paywall.

## Packages and tools

- [Wireshark](https://www.wireshark.org/) — Packet analyzer, suggested for inspecting HPACK-encoded header sizes. · area: observability
- [Chrome DevTools](https://developer.chrome.com/docs/devtools) — Browser developer tools; the Network panel's protocol and priority columns show which HTTP version and priority each asset got. · area: frontend-ui
- [WebPageTest](https://www.webpagetest.org/) — Web performance testing service, suggested for measuring the effect of changing how assets are bundled. · area: observability
- [nghttp2](https://github.com/nghttp2/nghttp2) — HTTP/2 C library whose `nghttp` client shows frames such as WINDOW_UPDATE, used to watch flow control. · area: http-networking
- [ss (iproute2)](https://wiki.linuxfoundation.org/networking/iproute2) — Linux socket statistics tool; `ss -i` shows retransmits and socket throughput. · area: cli-terminal
- [tcpdump](https://www.tcpdump.org/) — Command-line packet capture, suggested for capturing a TCP head-of-line stall. · area: cli-terminal
- [Cloudflare](https://www.cloudflare.com/) — CDN named as a place to switch on 103 Early Hints. · area: devops-infra
- [Fastly](https://www.fastly.com/) — CDN also named for enabling Early Hints. · area: devops-infra
- [gRPC](https://grpc.io/) — RPC framework over HTTP/2 whose long streams often hit flow-control windows before bandwidth limits. · area: http-networking

## Worth learning next

- QUIC: per-stream loss recovery, connection IDs and connection migration
- HTTP/2 flow-control windows and keepalive tuning for gRPC services in Node.js
- Serving 103 Early Hints from a CDN or reverse proxy

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/http2-vs-http3-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a14a1488ff30630)
