---
title: "Node Weekly #574: Another way to package Node apps into small executables"
source: "Node Weekly"
date: 2025-04-15
topic: nodejs
tags: [node-weekly, fastify, react, single-executable, typescript, npm]
link: "https://nodeweekly.com/issues/574"
gmail_thread: "19639fb50391bf6a"
---

## Summary

Jonas Galvez shows how Fastify's Vite plugin and the new @fastify/react 1.0 can serve React apps up to seven times faster than Next.js, with fewer built-in features. Lexe packages Node apps into binaries under 10MB using Amazon's LLRT engine, at the cost of supporting only part of the Node API. Also: Axel Rauschmayer's new TypeScript book, ESLint bulk suppressions, an npm incident that wiped access tokens, Prisma 6.6 with ESM support and an MCP server, and Chrono 2.8.

## Key takeaways

- @fastify/react 1.0 with @fastify/vite gives a lean React SSR setup that can outperform Next.js, trading away features.
- Lexe builds sub-10MB executables on AWS's LLRT, but it is not a drop-in replacement for Node; compare with Node's built-in single executable apps.
- ESLint bulk suppressions let you adopt stricter rules without fixing every existing violation first.
- A late-week npm registry incident wiped users' access tokens; regenerate CI tokens if publishing broke.
- Prisma 6.6 adds a more flexible `prisma-client` generator with ESM output and previews an MCP server for managing Postgres from AI agents.
- The OWASP npm Security Cheat Sheet is a handy checklist for package security.

## Links

### Featured

- [Fastify + React: 7x Faster than Next.js?](https://hire.jonasgalvez.com.br/2025/apr/9/fastify-speed/) — Jonas Galvez benchmarks a Fastify, Vite and React stack against Next.js (summary from the issue)
- [Exploring React SSR with Fastify](https://blog.platformatic.dev/exploring-react-ssr-with-fastify) — Explainer on Fastify's Vite plugin (summary from the issue)
- [@fastify/react 1.0 release](https://github.com/fastify/fastify-vite/releases/tag/react-v1.0.0) — The 1.0 release of Fastify's React renderer (summary from the issue)
- [Waku](https://waku.gg/) — A lighter alternative to Next.js with good docs (summary from the issue)

### In brief

- [Exploring TypeScript: TS 5.8 Edition](https://exploringjs.com/ts/) — Axel Rauschmayer's new TypeScript book (summary from the issue)
- [Exploring TypeScript free online](https://exploringjs.com/ts/book/index.html) — The free HTML edition (summary from the issue)
- [Introducing ESLint bulk suppressions](https://eslint.org/blog/2025/04/introducing-bulk-suppressions/) — Adopt stricter rules while suppressing existing violations (summary from the issue)
- [npm access tokens wiped discussion](https://github.com/orgs/community/discussions/156354) — Community thread on the npm incident that removed access tokens (summary from the issue)
- [npm incident summary](https://status.npmjs.org/incidents/bndr0gf8nnsq) — npm status page entry for the incident (summary from the issue)
- [Bun 1.2.9](https://bun.sh/blog/bun-v1.2.9) — Bun release with more Node compatibility (summary from the issue)

### Articles

- [Comparing Tauri and Electron for Building Desktop Apps](https://gethopp.app/blog/tauri-vs-electron) — Costa Alexoglou compares Electron, Neutralinojs and Tauri (summary from the issue)
- [Some Features Every JavaScript Developer Should Know in 2025](https://waspdev.com/articles/2025-04-06/features-that-every-js-developer-must-know-in-2025) — Iterator helpers, structuredClone, set operations and more (summary from the issue)
- [Master Docker and VS Code](https://www.docker.com/blog/master-docker-vs-code-supercharge-your-dev-workflow/) — Docker and VS Code workflow tips with a Node example (summary from the issue)
- [Deploying TypeScript: Recent Advances and Possible Future Directions](https://2ality.com/2025/04/deploying-typescript-present-future.html) — Where TypeScript deployment is heading (summary from the issue)
- [NPM Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html) — OWASP's npm security practices reference (summary from the issue)
- [Debugging JavaScript Memory Leaks in Bun](https://bun.sh/blog/debugging-memory-leaks) — Jarred Sumner on tracking down leaks in Bun (summary from the issue)

### Code and tools

- [Lexe](https://github.com/Ray-D-Song/lexe) — Packages Node apps into sub-10MB binaries using LLRT (summary from the issue)
- [Node single executable applications](https://nodejs.org/api/single-executable-applications.html) — Node's built-in SEA docs, for comparison (summary from the issue)
- [LLRT](https://github.com/awslabs/llrt) — AWS's lightweight JavaScript runtime used by Lexe (summary from the issue)
- [Prisma ORM 6.6.0](https://www.prisma.io/blog/prisma-orm-6-6-0-esm-support-d1-migrations-and-prisma-mcp-server) — ESM support, D1 migrations and a preview MCP server (summary from the issue)
- [Chrono](https://github.com/wanasit/chrono) — Natural language date parser; 2.8 (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — 4.94 supports the GPT-4.1 models (summary from the issue)
- [GPT-4.1 announcement](https://openai.com/index/gpt-4-1/) — OpenAI's post on the new API models (summary from the issue)
- [Spacetime](https://github.com/spencermountain/spacetime) — Lightweight timezone library; 7.9 formats SQL ISO times (summary from the issue)
- [xero-node](https://github.com/XeroAPI/xero-node) — Node SDK for Xero accounting; 11.0 (summary from the issue)
- [Tesseract.js](https://github.com/naptha/tesseract.js) — Pure JS OCR for 100+ languages; 6.0.1 (summary from the issue)
- [Javet](https://github.com/caoccao/Javet) — Embed Node and V8 inside Java; 4.1.2 (summary from the issue)

### Elsewhere in JavaScript

- [Default values with the nullish coalescing operator](https://allthingssmitty.com/2025/04/10/mastering-default-values-in-javascript-with-the-nullish-coalescing-operator/) — Why `??` beats `||` for defaults (summary from the issue)
- [Firebase Studio](https://firebase.studio/) — Google's online agentic AI dev environment (summary from the issue)
- [Deploying Next.js apps to Cloudflare Workers with OpenNext](https://blog.cloudflare.com/deploying-nextjs-apps-to-cloudflare-workers-with-the-opennext-adapter/) — Cloudflare's OpenNext adapter for Next.js (summary from the issue)
- [Deploy Workers applications in seconds](https://blog.cloudflare.com/deploy-workers-applications-in-seconds/) — A deploy-to-Workers button for git repos (summary from the issue)
- [Full-stack development on Cloudflare Workers](https://blog.cloudflare.com/full-stack-development-on-cloudflare-workers/) — Frontend, backend and database in one Worker (summary from the issue)
- [Developer Week 2025 wrap-up](https://blog.cloudflare.com/developer-week-2025-wrap-up/) — Cloudflare's roundup of the week's announcements (summary from the issue)

## Packages and tools

- [fastify](https://fastify.dev/) — Web framework used for fast React SSR. · area: web-frameworks
- [@fastify/react](https://github.com/fastify/fastify-vite) — React renderer for @fastify/vite; 1.0. · area: web-frameworks
- [Waku](https://waku.gg/) — Minimal React framework. · area: frontend-ui
- [eslint](https://eslint.org/) — Linter; adds bulk suppressions. · area: build-tooling
- [Bun](https://bun.sh/) — Runtime; 1.2.9. · area: runtime
- [Electron](https://www.electronjs.org/) — Desktop framework. · area: frontend-ui
- [Neutralinojs](https://neutralino.js.org/) — Lightweight desktop framework. · area: frontend-ui
- [Tauri](https://v2.tauri.app/) — Rust-based desktop app framework. · area: frontend-ui
- [lexe](https://github.com/Ray-D-Song/lexe) — Small single-binary packager on LLRT. · area: build-tooling
- [LLRT](https://github.com/awslabs/llrt) — AWS's low-latency JavaScript runtime. · area: runtime
- [prisma](https://www.prisma.io/blog/prisma-orm-6-6-0-esm-support-d1-migrations-and-prisma-mcp-server) — ORM; 6.6 adds ESM client generator and MCP server preview. · area: databases-orms
- [chrono-node](https://github.com/wanasit/chrono) — Natural language date parsing; 2.8. · area: utilities
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.94. · area: ai-llm
- [spacetime](https://github.com/spencermountain/spacetime) — Timezone library; 7.9. · area: utilities
- [xero-node](https://github.com/XeroAPI/xero-node) — Xero SDK; 11.0. · area: utilities
- [tesseract.js](https://github.com/naptha/tesseract.js) — OCR; 6.0.1. · area: utilities
- [Javet](https://github.com/caoccao/Javet) — Node and V8 in Java; 4.1.2. · area: runtime

## Worth learning next

- Compare Node's built-in SEA with LLRT-based packaging for CLI distribution.
- Fastify + Vite SSR as a lighter alternative to a full meta-framework.
- Token hygiene for npm publishing (granular tokens, trusted publishing).

## Source

- Issue on the web: https://nodeweekly.com/issues/574
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19639fb50391bf6a)
