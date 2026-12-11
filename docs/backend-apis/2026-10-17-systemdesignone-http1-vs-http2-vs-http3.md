---
title: "HTTP1 vs HTTP2 vs HTTP3 (Part 2)"
source: "System Design One"
date: 2026-10-17
topic: backend-apis
tags: [http, http3, quic, networking, performance]
link: "https://newsletter.systemdesign.one/p/http2-vs-http3-explained"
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

## Worth learning next

- QUIC: per-stream loss recovery, connection IDs and connection migration
- HTTP/2 flow-control windows and keepalive tuning for gRPC services in Node.js
- Serving 103 Early Hints from a CDN or reverse proxy
