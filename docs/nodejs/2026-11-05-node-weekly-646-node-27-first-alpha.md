---
title: "Node Weekly #646: Node 27's first alpha brings breaking changes"
source: "Node Weekly"
date: 2026-11-05
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, supply-chain-security, npm]
link: "https://nodeweekly.com/issues/646"
---

## Summary

Node.js 27 is the first release under the new schedule: six months in alpha (built from main, meant for library authors and testing) with the stable release due next April. It brings V8 15.6, a new default heap limit, a new serialization format, native fs.glob and bundled npm 12. The issue also covers a busy week of server-framework security fixes (Express, Fastify, Hono, Nuxt/Nitro), supply-chain hardening, and releases like Postgres.js 4.0 and a NestJS node:http adapter.

## Key takeaways

- New default heap limit is half of physical memory, clamped to 256 MB-4 GB, and Buffer memory now counts toward it; set --max-old-space-size explicitly in containers if you relied on the old defaults.
- v8.serialize(), structuredClone() and postMessage() use a new format older Node versions can't read, so beware mixed-version clusters and caches.
- V8 15.6 adds Math.sumPrecise(), Iterator.zip() and iterator helpers; npm 12 ships bundled with breaking changes; --allow-env joins the permission model.
- Security: Express fixes DoS issues in body-parser and multer, Fastify has a critical http-proxy prefix escape, and express-fileupload fixes a ReDoS that could stall the event loop.
- Supply chain: a 7-day release cooldown proxy, Vercel blocking known-malicious npm versions, and a survey of signing/provenance across registries.
- Postgres.js 4.0 adds a scheduler so fast queries don't wait behind slow ones, AbortSignal support, and goes ESM-only.

## Worth learning next

- Audit memory limits for Node services on Kubernetes against the new heap-limit default.
- npm provenance and trusted publishing for internal packages.
