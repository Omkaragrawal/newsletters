---
title: "What NGINX actually Does in Production"
source: "Better Engineering from Better Engineers"
date: 2026-12-07
topic: backend-apis
tags: [nginx, reverse-proxy, load-balancing, tls, caching]
link: "https://betterengineers.substack.com/p/what-nginx-actually-does-in-production"
---

## Summary

A short interview-style explainer of the five jobs NGINX does in production on top of its master/worker process model: static web server, reverse proxy, load balancer, content cache and TLS terminator. It includes a sample config combining all of them (marked by the author as untested).

## Key takeaways

- One master process reads config and manages workers; event-driven, non-blocking workers each handle many connections without a thread per connection.
- Serve static frontend builds (for example a React bundle) directly from NGINX so the backend never sees those requests; use `try_files $uri /index.html` for SPA routing.
- As a reverse proxy it hides backends; `upstream` blocks load balance round-robin by default.
- Open-source NGINX detects failing backends passively via failed real requests (`max_fails`, `fail_timeout`); active health checks are an NGINX Plus feature.
- `proxy_cache_path` plus `proxy_cache` caches responses; a cache loader restores metadata after restart and a cache manager evicts old entries. Never cache personalised responses without care, or users can see each other's data.
- TLS termination at the edge centralises certificate management; re-encrypt to backends when policy demands it.

## Worth learning next

- NGINX vs an AWS ALB or Kubernetes ingress controller for Node.js services.
- Cache keys, `Cache-Control` and `Vary` headers for safely caching API responses.
- Keepalive connections to upstreams and how they affect Node.js server load.
