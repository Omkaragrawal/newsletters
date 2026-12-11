---
title: "Rebuilding the original GTA engine in JavaScript"
source: "JavaScript Weekly"
date: 2026-10-27
topic: nodejs
tags: [javascript-weekly, typescript, security-releases, npm, nodejs-releases]
link: "https://javascriptweekly.com/issues/808"
---

## Summary

JavaScript Weekly #808 headlines a JS/WebGL reimplementation of the 1997 GTA engine, but the parts that matter for backend work are the Node.js security releases fixing ten CVEs including the "Node2Shell" Brotli RCE (with exploit traffic now seen in the wild), TypeScript 7.1 beta, TanStack AI 1.0, and Verdaccio 7's staged publishing. It also covers Bun's new formatter, a usable implementation of the TC39 shared structs proposal, and how Sentry removed 28,000 lines of dead code with Knip.

## Key takeaways

- Patch now: Node v26.12.1, v24.22.1 and v22.23.4 fix ten CVEs; "Node2Shell" (Brotli decoder) can give RCE when an app decompresses attacker-supplied data. The bug is in Google's Brotli library, so bundled copies elsewhere need patching too. Node 26 becomes LTS the next day.
- TypeScript 7.1 beta: a programmatic API, "content mappers" to type-check code embedded in Vue/Svelte/Astro/CSS modules/.graphql files (TS 7 ignores tsserver plugins), source phase imports and `--target es2026`.
- TanStack AI 1.0: vendor-neutral toolkit with stable chat/tools/media APIs and 23 provider adapters; its long-running agent harness is still experimental.
- Verdaccio 7 (self-hosted npm registry/proxy) adds staged publishing (approval before a version goes live), 2FA and stricter ownership checks: useful supply-chain controls for private registries.
- Structs: a usable implementation of the Stage 2 shared-structs proposal so worker threads can share objects instead of serialising copies.
- Chrome 156 stops caching failed module fetches, so a failed dynamic `import()` can be retried. Knip helped Sentry delete 28,000 unused lines; Bun 1.4.4 adds a Prettier-compatible `bun fmt`.

## Worth learning next

- Auditing where your Node services decompress untrusted input (zlib/Brotli) and adding size limits.
- Running a private npm proxy with staged publishing as part of supply-chain hardening.
