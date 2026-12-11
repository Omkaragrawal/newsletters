---
title: "22 Node, Bun and Deno stacks benchmarked"
source: "Node Weekly"
date: 2026-11-12
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, supply-chain-security, worker-threads]
link: "https://nodeweekly.com/issues/647"
---

## Summary

Node Weekly #647 leads with an experimental "green threads" PR for Node, a batch of high-severity security releases, and a tour of Node.js 27 (alpha). It also covers X rebuilding its web app on Fastify and Node 26, a malicious npm release published through trusted publishing with valid provenance, AWS's official local emulator, and a benchmark of the same Postgres-backed API across Node, Bun and Deno frameworks.

## Key takeaways

- Upgrade now: Node v26.13.1, v24.22.3 and v22.23.5 fix many HTTP/2 and TLS bugs plus zlib and permission-model issues (seven high severity); the worst lets a remote client read memory belonging to other connections. Several were found with AI assistance.
- Experimental lightweight workers share a small OS thread pool with one V8 isolate each (no Node APIs): ~1 GB for a thousand vs ~6.7 GB for regular worker threads.
- Node 27 alpha brings iterator helpers, a promise-based `node:net/promises`, an unflagged virtual file system and breaking changes to prepare for; browser-style Web Workers are enabled by default on main, and a built-in `node:yaml` is proposed.
- Provenance is not proof of safety: the bee-js compromise shipped a backdoored version via a hijacked trusted-publishing pipeline with valid provenance.
- X consolidated three servers into one Fastify + Platformatic Watt service using worker threads on Node 26, and had to fix event-loop stalls in its streaming architecture.
- In a cross-runtime benchmark of the same app, runtime choice (Node vs Bun vs Deno) mattered more than framework choice. Also notable: AWS's official local emulator for SDK/CLI testing, and Postgres.js 4.1 adds `sql.batch()` and `query_timeout`.

## Worth learning next

- Hardening npm publishing and consumption beyond provenance (lockfile review, install-script policies, release-pipeline access).
- Diagnosing event-loop stalls and using worker threads for CPU-bound work in Node.js services.
