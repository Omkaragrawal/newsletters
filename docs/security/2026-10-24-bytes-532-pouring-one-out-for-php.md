---
title: "Bytes: Pouring One Out for PHP"
source: "Bytes"
date: 2026-10-24
topic: security
tags: [vulnerabilities, patching, nodejs, security-news]
link: "https://bytes.dev/archives/532"
---

## Summary

Bytes #532 is dedicated to php2shell, the PHP flaws that let attackers get a shell on any unpatched server regardless of the application running on it. The attack sends a multipart POST padded with huge numbers of headers and empty file fields and no content length, so PHP runs out of memory mid-parse and leaves the attacker's fake data structures in memory. The shutdown cleanup then follows a planted pointer and runs the payload with the server's permissions. The fix is upgrading to the patched 8.2-8.5 releases, with a WAF only as a stopgap. The issue warns JavaScript developers that Node.js also just shipped a high-severity fix in its Brotli decoder.

## Key takeaways

- Bugs in the runtime itself put every app on it at risk, so runtime versions need the same patch urgency as application dependencies.
- Error and cleanup paths (out-of-memory during parsing, shutdown handlers) are a real attack surface when they walk half-built state.
- Request parsing limits (header counts, multipart field counts, required content length) are a defensive layer worth enforcing at the proxy.
- WAF rules can block known exploit patterns while you patch, but upgrading is the only complete fix.
- Expect a steady stream of security releases; the newsletter jokes that Q4 feature plans will give way to patching.
- Other items: OpenAI's coordinated-disclosure programme for package maintainers, TanStack AI 1.0, and a library that imports .sql files into TypeScript with inferred types.

## Worth learning next

- The Node.js security release process and how to track and roll out fixes such as the Brotli decoder CVE
- Hardening request parsing limits in Node.js servers and ingress proxies (body size, header count, multipart limits)
- Automating base-image and runtime upgrades in Docker builds
