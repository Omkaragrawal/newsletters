---
title: "HTTP1 vs HTTP2 vs HTTP3 (Part 1)"
source: "System Design One"
date: 2026-10-15
topic: backend-apis
tags: [http, networking, performance, http-caching, tls, nginx]
link: "https://newsletter.systemdesign.one/p/http-concepts-explained"
gmail_thread: "1a13f81619b665ab"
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

## Links

### References
- [RFC 9110, HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html) — The June 2022 standard that describes HTTP's overall architecture and terminology and the features shared by every HTTP version, including the http and https URI schemes.
- [RFC 9111, HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.html) — The June 2022 spec for how HTTP caches behave and which header fields control caching or mark responses as storable; it replaces RFC 7234.
- [RFC 9112, HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html) — The June 2022 spec for HTTP/1.1 message syntax and parsing, connection management and the related security concerns.
- [RFC 9113, HTTP/2](https://www.rfc-editor.org/rfc/rfc9113.html) — The June 2022 HTTP/2 standard, which expresses the same HTTP semantics more efficiently through header compression and many concurrent exchanges on one connection.
- [RFC 7541, HPACK: Header Compression for HTTP/2](https://www.rfc-editor.org/rfc/rfc7541.html) — The 2015 spec for HPACK, the header compression format designed for HTTP/2.
- [RFC 9218, Extensible Prioritization Scheme for HTTP](https://www.rfc-editor.org/rfc/rfc9218.html) — The 2022 replacement for HTTP/2's priority tree: a version-independent Priority header plus PRIORITY_UPDATE frames for HTTP/2 and HTTP/3, letting clients signal how responses should be ordered.
- [RFC 8297, An HTTP Status Code for Indicating Hints](https://www.rfc-editor.org/rfc/rfc8297.html) — The 2017 spec for the 103 Early Hints informational status, which lets a server send hints so the client can start work before the final response.
- [RFC 9000, QUIC: A UDP-Based Multiplexed and Secure Transport](https://www.rfc-editor.org/rfc/rfc9000.html) — The 2021 QUIC transport standard, covering flow-controlled streams, faster connection setup and migrating a connection to a new network path.
- [RFC 9114, HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html) — The 2022 spec for carrying HTTP over QUIC, including which HTTP/2 features QUIC already provides and how HTTP/2 extensions carry over.
- [RFC 9204, QPACK: Field Compression for HTTP/3](https://www.rfc-editor.org/rfc/rfc9204.html) — The 2022 spec for QPACK, HPACK's adaptation for HTTP/3 designed to avoid head-of-line blocking during header decoding.
- [Web Almanac 2024, HTTP chapter](https://almanac.httparchive.org/en/2024/http) — HTTP Archive's yearly data: about 78 to 79% of home pages and 85% of requests use HTTP/2 or newer, HTTP/3 is under-measured because it is found via alt-svc or HTTPS DNS records, and Early Hints appear on only 2.9% of desktop pages, mostly Shopify.
- [Remove HTTP/2 Server Push from Chrome](https://developer.chrome.com/blog/removing-push) — Chrome's 2022 announcement that Server Push is off by default from Chrome 106, because gains were hard to get and adoption was tiny, recommending 103 Early Hints and preload instead.

## Packages and tools

- [Wireshark](https://www.wireshark.org/) — Packet analyzer, one of the tools the article suggests for seeing these mechanics on the wire. · area: observability
- [Lighthouse](https://developer.chrome.com/docs/lighthouse) — Google's page performance auditing tool, named among the measurement tools. · area: observability
- [curl](https://curl.se/) — Command-line HTTP client, named for inspecting requests and response headers. · area: cli-terminal
- [Chrome DevTools](https://developer.chrome.com/docs/devtools) — Browser developer tools whose Network tab shows connection reuse, protocol and caching per request. · area: frontend-ui
- [WebPageTest](https://www.webpagetest.org/) — Web performance testing service with waterfall views of connections and requests. · area: observability
- [nginx](https://nginx.org/) — Web server and reverse proxy; its keepalive and `proxy_buffering` settings decide whether connections are reused and streams arrive chunk by chunk. · area: http-networking
- [Node.js](https://nodejs.org/) — JavaScript runtime whose `server.keepAliveTimeout` must line up with the load balancer's idle timeout. · area: runtime
- [Express](https://www.npmjs.com/package/express) — Minimal Node.js web framework, named in the article's server examples. · area: web-frameworks
- [Cloudflare](https://www.cloudflare.com/) — CDN and edge network, named in the article. · area: devops-infra
- [Varnish](https://varnish-cache.org/) — HTTP caching reverse proxy, named in the caching discussion. · area: http-networking
- [Envoy](https://www.envoyproxy.io/) — Cloud-native L7 proxy, named in the article alongside nginx. · area: http-networking
- [nghttp2](https://github.com/nghttp2/nghttp2) — HTTP/2 library and `nghttp` client for inspecting binary frames and streams. · area: http-networking

## Worth learning next

- Measure handshake, TLS and time-to-first-byte for your Node.js APIs with `curl -w` and confirm keep-alive is reused behind the load balancer.
- Read Part 2 on HTTP/2 vs HTTP/3, especially how QUIC removes TCP-level head-of-line blocking.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/http-concepts-explained
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a13f81619b665ab)
