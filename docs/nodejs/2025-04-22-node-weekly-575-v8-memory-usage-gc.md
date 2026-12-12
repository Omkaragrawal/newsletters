---
title: "Node Weekly #575: Handling V8's memory usage and GC"
source: "Node Weekly"
date: 2025-04-22
topic: nodejs
tags: [node-weekly, v8, garbage-collection, performance, malware, cli-tools]
link: "https://nodeweekly.com/issues/575"
gmail_thread: "1965e4ceb8f290b4"
---

## Summary

Matteo Collina turns his dotJS talk into a post on V8's garbage collector, explaining why high memory use isn't always a leak and how to tune GC for Node apps. Microsoft's security team warns that attackers increasingly use Node.js to deliver malware, and Node 20.19.1 is a small LTS update. Tools include node-mlx for machine learning on Apple silicon, Repomix for packing repos into AI-friendly formats, and pnpm 10.9 with JSR support.

## Key takeaways

- High heap usage in Node is often the GC working as designed; tune young and old generation sizes (for example `--max-semi-space-size`, `--max-old-space-size`) before assuming a leak.
- Microsoft reports a sharp rise in malware delivered with Node.js, often via bundled scripts in fake installers.
- Node 20.19.1 is mostly dependency bumps; Node 22 "Jod" is the recommended LTS.
- Liran Tal shows how far CLI apps can go using only core modules like `util.parseArgs` and `readline`.
- pnpm 10.9 can install packages from the JSR registry.
- The Records and Tuples proposal was withdrawn, while enums advanced and Firefox 139 ships Temporal by default.

## Links

### Featured

- [Optimizing Node Performance with V8 GC Optimization](https://blog.platformatic.dev/optimizing-nodejs-performance-v8-memory-management-and-gc-tuning) — Matteo Collina on V8 memory management, why high memory isn't always a leak, and GC tuning (summary from the issue)
- [Matteo Collina's dotJS talk](https://www.youtube.com/watch?v=_OnTUIYxGRs) — The talk the post expands on (summary from the issue)
- [Microsoft Warns About Node.js' Role in Modern Malware](https://www.microsoft.com/en-us/security/blog/2025/04/15/threat-actors-misuse-node-js-to-deliver-malware-and-other-malicious-payloads/) — Microsoft documents attackers' growing use of Node to deliver payloads (summary from the issue)
- [Node v20.19.1 (LTS) Released](https://nodejs.org/en/blog/release/v20.19.1) — Mostly dependency updates, with Node 22 suggested as the better LTS (summary from the issue)

### Articles

- [Dependency-Free Command-Line Apps Powered by Node's Core Modules](https://lirantal.com/blog/dependency-free-command-line-apps-powered-by-node-js-core-modules) — Liran Tal builds CLIs without external packages (summary from the issue)
- [Float16Array in JavaScript](https://www.trevorlasn.com/blog/float16array-javascript) — Trevor Lasn on the 16-bit float typed array coming to Node (summary from the issue)
- [The Best Node.js Observability Tools in 2025](https://nodesource.com/blog/nodejs-observability-tools-2025) — NodeSource compares seven observability approaches (summary from the issue)
- [When to Use map() vs. forEach()](https://allthingssmitty.com/2025/04/21/when-to-use-map-vs-foreach/) — Matt Smith on choosing between the two array methods (summary from the issue)

### Code and tools

- [node-mlx](https://github.com/frost-beta/node-mlx) — Machine learning framework for Node based on Apple's MLX; 0.4 (summary from the issue)
- [MLX](https://github.com/ml-explore/mlx) — Apple's array framework for its chips (summary from the issue)
- [Repomix](https://repomix.com/) — Packs a codebase into XML or Markdown for AI tools (summary from the issue)
- [Repomix GitHub repo](https://github.com/yamadashy/repomix) — Source for Repomix, also usable as a library (summary from the issue)
- [pnpm 10.9 release](https://github.com/pnpm/pnpm/releases/tag/v10.9.0) — pnpm can now install JSR packages (summary from the issue)
- [WebStorm 2025.1](https://blog.jetbrains.com/webstorm/2025/04/webstorm-2025-1/) — JetBrains IDE adds AI, Angular, monorepo and Next.js improvements (summary from the issue)
- [node-base64-image](https://github.com/riyadhalnur/node-base64-image) — Encode and decode images to Base64 or Buffers; 2.1 (summary from the issue)
- [express-sse](https://github.com/dpskvn/express-sse) — Server-Sent Events middleware for Express; 1.0 (summary from the issue)
- [MongoDB Node.js Driver 6.16 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.16.0) — Official MongoDB driver release (summary from the issue)
- [Dax](https://github.com/dsherret/dax) — zx-inspired cross-platform shell tools for Deno and Node; 0.43 (summary from the issue)
- [Gitbeaker](https://github.com/jdalrymple/gitbeaker) — Typed GitLab SDK; 42.4 (summary from the issue)
- [@nestjs/schedule](https://github.com/nestjs/schedule) — Scheduling module for NestJS; 6.0 (summary from the issue)
- [Fastify 5.3.2 release](https://github.com/fastify/fastify/releases/tag/v5.3.2) — Web framework patch release (summary from the issue)
- [zx 8.5.3 release](https://github.com/google/zx/releases/tag/8.5.3) — Shell scripting tool patch (summary from the issue)

### Elsewhere in JavaScript

- [Records and Tuples proposal withdrawn](https://github.com/tc39/proposal-record-tuple/issues/394) — Withdrawn for lack of TC39 consensus (summary from the issue)
- [Enum proposal](https://github.com/tc39/proposal-enum) — The enums proposal that advanced at TC39 (summary from the issue)
- [Shipping Temporal in Firefox](https://spidermonkey.dev/blog/2025/04/11/shipping-temporal.html) — Temporal is on by default from Firefox 139 (summary from the issue)
- [Hako](https://andrews.substack.com/p/hako) — A QuickJS-based engine that compiles to WebAssembly for embedding (summary from the issue)
- [VS Code agent mode demo](https://www.youtube.com/watch?v=dutyOc_cAEU) — Burke Holland shows VS Code's new agent mode (summary from the issue)

## Packages and tools

- [V8](https://v8.dev/) — JavaScript engine whose GC tuning the issue covers. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 20.19.1 LTS. · area: runtime
- [node-mlx](https://github.com/frost-beta/node-mlx) — ML framework on Apple MLX; 0.4. · area: ai-llm
- [repomix](https://github.com/yamadashy/repomix) — Packs repos for LLM context. · area: ai-llm
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.9 installs JSR packages. · area: build-tooling
- [JSR](https://jsr.io/) — JavaScript registry now installable via pnpm. · area: build-tooling
- [WebStorm](https://blog.jetbrains.com/webstorm/2025/04/webstorm-2025-1/) — JetBrains JavaScript IDE; 2025.1. · area: build-tooling
- [node-base64-image](https://github.com/riyadhalnur/node-base64-image) — Image Base64 conversion; 2.1. · area: utilities
- [express-sse](https://github.com/dpskvn/express-sse) — SSE for Express; 1.0. · area: http-networking
- [mongodb](https://github.com/mongodb/node-mongodb-native) — MongoDB driver; 6.16. · area: databases-orms
- [dax](https://github.com/dsherret/dax) — Cross-platform shell scripting; 0.43. · area: cli-terminal
- [@gitbeaker/rest](https://github.com/jdalrymple/gitbeaker) — GitLab SDK; 42.4. · area: utilities
- [@nestjs/schedule](https://github.com/nestjs/schedule) — NestJS cron and intervals; 6.0. · area: web-frameworks
- [@nestjs/core](https://nestjs.com/) — NestJS framework. · area: web-frameworks
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.3.2. · area: web-frameworks
- [zx](https://github.com/google/zx) — Shell scripting; 8.5.3. · area: cli-terminal

## Worth learning next

- Read GC traces (`--trace-gc`) and heap snapshots to tell leaks from normal heap growth.
- Building small CLIs with `util.parseArgs`, `readline/promises` and `styleText`.
- How attackers abuse Node in malware chains, to harden developer endpoints.

## Source

- Issue on the web: https://nodeweekly.com/issues/575
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1965e4ceb8f290b4)
