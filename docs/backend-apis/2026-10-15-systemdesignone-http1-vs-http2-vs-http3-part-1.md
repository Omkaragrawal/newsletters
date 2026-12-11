---
title: "HTTP1 vs HTTP2 vs HTTP3 (Part 1)"
source: "System Design One"
date: 2026-10-15
topic: backend-apis
tags: [http, networking, performance, http-caching, tls, nginx]
link: "https://newsletter.systemdesign.one/p/http-concepts-explained"
---

## Summary

Part 1 of a two-part series explains the HTTP and TCP mechanics behind why a page can load slowly even when the server answers in milliseconds. It goes from the basic request-response cycle and TCP/TLS handshake costs through persistent connections, why pipelining failed, and head-of-line blocking, which was HTTP/1.1's hard limit. It then covers chunked transfer encoding for streaming, caching with Cache-Control and conditional requests, the browser's six parallel connections and domain sharding, and TCP slow start. It ends with HTTP/2's binary framing and the stream, message and frame model that allows multiplexing; Part 2 will cover HTTP/2 and HTTP/3 in depth.

## Key takeaways

- The TCP handshake costs one round trip and TLS 1.2 adds two more (TLS 1.3 one), so connection setup often dominates p99 latency.
- Keep-alive connections spread that cost over many requests; check that Node's `server.keepAliveTimeout` and nginx's keepalive settings agree with your load balancer's idle timeout.
- HTTP/1.1 pipelining was abandoned because responses must come back in order, so one slow response blocks the rest.
- Streaming (SSE, token-by-token LLM output) depends on chunked encoding in HTTP/1.1; proxy buffering (e.g. nginx `proxy_buffering`) is a common reason streams arrive all at once.
- Use Cache-Control (max-age, no-cache, immutable) plus ETag and If-None-Match so unchanged resources return 304 with no body.
- TCP slow start begins at roughly 14 KB, so the first bytes of a response matter most for first render.
- HTTP/2 keeps HTTP semantics but sends binary frames tagged with stream IDs, so many requests share one connection; tune max concurrent streams to real traffic.

## Worth learning next

- Measure handshake, TLS and time-to-first-byte for your Node.js APIs with `curl -w` and confirm keep-alive is reused behind the load balancer.
- Read Part 2 on HTTP/2 vs HTTP/3, especially how QUIC removes TCP-level head-of-line blocking.
