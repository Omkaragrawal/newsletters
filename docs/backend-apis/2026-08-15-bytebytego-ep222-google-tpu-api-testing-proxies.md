---
title: "EP222: What is Google's TPU?"
source: "ByteByteGo"
date: 2026-08-15
topic: backend-apis
tags: [tpu, api-testing, reverse-proxy, api-gateway, agent-guardrails]
link: "https://blog.bytebytego.com/p/ep222-what-is-googles-tpu"
gmail_thread: "1a006135b292fdb4"
---

## Summary

ByteByteGo's weekly system design refresher covers five short topics: what Google's TPU is and how the 8th generation splits into a training chip (8t) and an inference chip (8i), nine kinds of API testing, the layers of guardrails around a production AI agent, and how a forward proxy, a reverse proxy and an API gateway differ. A video on HTTP vs HTTPS is linked but not described in the email. Sponsor slots (AWS re:Invent, an FDE jobs report) are left out.

## Key takeaways

- Forward proxy represents the client (hides its IP, enforces outbound policy, caches); reverse proxy represents the server (picks the backend, terminates TLS, hides the fleet); an API gateway is a reverse proxy that also centralises auth, rate limits, API keys, versioning and request shaping, so ten services don't each reimplement them. Real systems run all three at different layers.
- API test types catch different failures: smoke (critical endpoints after deploy), functional (right answer, not just a 200), contract (don't break a field or status code a consumer relies on), integration (the whole workflow across inventory, payment, notifications), regression, load (expected traffic), stress (push until it breaks), security (auth, access control, input, error leakage) and fuzz (invalid inputs).
- Production agent guardrails are layered: screen input for prompt injection, sensitive data and off-scope requests; verify context; let the model reason only over verified context; validate output for groundedness, format and safety with up to two retries then a safe fallback; and enforce limits, log every call and route low-confidence or high-risk actions to a human.
- TPUs are built for the matrix multiplications deep learning runs on; Google's 8th generation ships as TPU 8t for throughput-bound training and TPU 8i for latency- and interconnect-bound inference, sharing Axion CPUs, liquid cooling and one software stack so code runs on both.

## Links

- [EP222: What is Google's TPU?](https://blog.bytebytego.com/p/ep222-what-is-googles-tpu) — The issue itself, with diagrams for each topic. The HTTP vs HTTPS YouTube video and the sponsor links were tracking redirects and are omitted. (not read: fetch limit)

## Packages and tools

- [NGINX](https://nginx.org/) — Web server and reverse proxy, often in front of application servers. · area: http-networking
- [HAProxy](https://www.haproxy.org/) — Load balancer and reverse proxy. · area: http-networking
- [Google Cloud TPU](https://cloud.google.com/tpu) — Google's custom AI accelerators; 8th generation split into 8t (training) and 8i (inference). · area: ai-llm

## Worth learning next

- Contract testing between Node.js services (Pact or schema checks in CI) so providers can't silently break consumers.
- Putting rate limiting, auth and API-key checks in a gateway (Kong, AWS API Gateway, Envoy) instead of each service.
- An output-validation layer for LLM features: schema checks, groundedness checks, bounded retries and a safe fallback.

## Source

- Issue on the web: https://blog.bytebytego.com/p/ep222-what-is-googles-tpu
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a006135b292fdb4)
