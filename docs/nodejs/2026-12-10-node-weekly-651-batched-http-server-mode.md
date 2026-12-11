---
title: "Node Weekly #651: A proposal that could double Node HTTP server throughput"
source: "Node Weekly"
date: 2026-12-10
topic: nodejs
tags: [node-weekly, http, performance, security-releases, fetch]
link: "https://nodeweekly.com/issues/651"
---

## Summary
The lead item is a PR adding an option to http.createServer() so native code handles sockets and HTTP parsing and passes requests to JavaScript in batches. A basic benchmark goes from 36k to 83k req/s, and Express and Fastify tests already pass with it. Also in this issue: scheduled security releases for Node 26, 24 and 22 fixing 17 vulnerabilities (four high), a fetch response.clone() memory trap, Hono 5.0, and an experimental built-in YAML parser landing on main.

## Key takeaways
- The batched HTTP mode could become the default and speed up the whole ecosystem without framework changes. Worth tracking.
- The December security releases fix an HTTP/2 respondWithFD() crash and tighten TLS client-cert and IPv6 hostname checks. Some users report socket hang-ups on outgoing HTTPS through proxies after upgrading.
- response.clone() buffers the whole body in memory while the clone goes unread. Use a TransformStream to peek at the first few KB instead.
- Fastify 6 RC requires Node 24+, and dependencies are dropping Node 20/22. Plan runtime upgrades.
- 47.6% of popular npm packages now ship ESM. Hono 5 is ESM-only with Standard Schema validation via defineHandler().
- Tools: Helmet 9 for security headers, Postgres.js 4.3 adds an onerror callback for sql.listen, and Aedes MQTT broker 2.x fixes a high-severity DoS.

## Worth learning next
- How Node's HTTP parser (llhttp) and native/JS boundary costs affect throughput
- Web Streams tee/clone semantics and backpressure in Node fetch
