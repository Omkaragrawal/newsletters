---
title: "API testing was \"hard\" until I learned these 53 techniques"
source: "System Design One (Neo Kim)"
date: 2026-09-07
topic: backend-apis
tags: [api-testing, fuzz-testing, chaos-engineering, api-security, reliability]
link: "https://newsletter.systemdesign.one/p/types-of-api-testing"
gmail_thread: "1a07cd0c24b683bf"
---

## Summary

Part 2 of a paid two-part series listing API testing techniques (numbers 26 to 53). The free preview explains seven of them in detail, each with how it works, an analogy, the trade-off and why it matters: fuzz, penetration, injection, encryption/TLS, policy/compliance, reliability and chaos testing. The rest (circuit breaker, backpressure, fault injection, failover, idempotency, timeout and retry, caching, consistency, rate limiting, backward compatibility, mutation, contract-style mock testing, synthetic monitoring and more) are only named. Free preview only.

## Key takeaways

- Run fuzz tests continuously against input-parsing endpoints and treat every crash as a potential security bug; expect noisy, duplicate results that need triage.
- Test every input vector (fields, headers, query params, path segments) with known SQL, NoSQL, command, LDAP and header injection payloads, then verify parameterized queries and sanitization actually hold.
- Enforce TLS 1.2+ everywhere, reject plain HTTP, monitor certificate expiry and scan TLS config on every deploy (testssl.sh, sslyze, nmap).
- Map each regulatory rule (GDPR, HIPAA, PCI-DSS, SOC 2) to a specific automated test: encryption of personal data, audit logs, retention, consent.
- Reliability is measured over weeks, not one run: define SLOs for error rate and availability, track MTBF and alert on degradation; a randomly failing API loses users faster than a consistently slow one.
- Start chaos experiments small and in staging (kill one instance, add 200 ms latency to one dependency) with a clear blast radius, then widen.
- Pen tests find chained exploits and business-logic flaws scanners miss; schedule them before major launches and at least yearly.

## Links

- [Types of API testing, part 2](https://newsletter.systemdesign.one/p/types-of-api-testing) — The issue itself (paid post; the email is a free preview).

## Packages and tools

- [AFL](https://github.com/google/AFL) — Coverage-guided fuzzer named for automating fuzz tests · area: testing
- [Burp Suite](https://portswigger.net/burp) — Web security testing proxy used for fuzzing and pen testing APIs · area: security
- [RESTler](https://github.com/microsoft/restler-fuzzer) — Stateful REST API fuzzer that generates requests from an OpenAPI spec · area: testing
- [testssl.sh](https://github.com/testssl/testssl.sh) — CLI that checks a server's TLS versions, ciphers and certificates · area: security
- [SSLyze](https://github.com/nabla-c0d3/sslyze) — Fast TLS configuration scanner · area: security
- [Nmap](https://nmap.org) — Network scanner whose scripts can audit TLS setup · area: security
- [Chaos Monkey](https://github.com/Netflix/chaosmonkey) — Netflix tool that randomly terminates production instances to test resilience · area: devops-infra

## Worth learning next

- Add a fuzzing step (for example RESTler or a schema-based fuzzer) to CI for your Node.js APIs.
- Idempotency and retry testing for webhook consumers.

## Source

- Issue on the web: https://newsletter.systemdesign.one/p/types-of-api-testing
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a07cd0c24b683bf)
