---
title: "Node Weekly #608: require(esm) now stable in Node 25"
source: "Node Weekly"
date: 2026-01-22
topic: nodejs
tags: [node-weekly, esm, nodejs-releases, ai-agents, electron, postgres]
link: "https://nodeweekly.com/issues/608"
gmail_thread: "19be6487ca2209cd"
---

## Summary

Node 25.4.0 makes `require(esm)` stable and adds the module compile cache, closing a long chapter of CommonJS/ESM interop pain. Mastra 1.0, an AI app and agent framework from the former Gatsby team, adds adapters for Express, Hono, Fastify and Koa, and the issue closes with Ryan Dahl's and Matteo Collina's views on how agents change a developer's job. Other items: Node tightened HackerOne report requirements, AdonisJS v7 is feature complete, Electron 40 moves to Node 24, and a Postgres article proposes alternatives to soft-delete flags.

## Key takeaways

- `require(esm)` is stable in Node 25.4.0, so CommonJS code can load ESM-only packages without dynamic `import()`.
- The module compile cache (also in 25.4) can speed up startup by caching compiled code on disk.
- Mastra 1.0 can run inside existing Express, Hono, Fastify or Koa apps and supports Vercel AI SDK v6.
- Electron 40 ships Node 24.11.1, V8 14.4 and Chromium 144.
- Matteo Collina's take on agents: the bottleneck is now code review, not writing code.
- Instead of a soft-delete column in Postgres, move deleted rows to an archive table with a trigger, or capture them from the WAL.
- Dynamic configuration can replace restart-to-change environment variables for values that change at runtime.

## Links

### Top stories

- [Node.js 25.4.0 (Current) Released](https://nodejs.org/en/blog/release/v25.4.0) — Makes `require(esm)` stable and adds the module compile cache. (summary from the issue)
- [Joyee Cheung's thread on Node 25.4](https://bsky.app/profile/joyeecheung.bsky.social/post/3mcsca6j5cs2w) — A Bluesky thread going deeper into the release. (summary from the issue)
- [Module compile cache docs](https://nodejs.org/api/module.html#module-compile-cache) — Documentation for Node's on-disk compile cache. (summary from the issue)
- [Node.js 25.4.0 ships with stable require(esm)](https://socket.dev/blog/node-js-25-4-0-ships-with-stable-require-esm) — Socket's round-up of the release. (summary from the issue)
- [Mastra 1.0](https://mastra.ai/blog/announcing-mastra-1) — The AI app and agent framework reaches 1.0 with adapters for popular Node web frameworks and AI SDK v6 support. (summary from the issue)
- [Mastra](https://mastra.ai/) — Project homepage. (summary from the issue)
- [AI SDK docs](https://ai-sdk.dev/docs/introduction) — Documentation for Vercel's AI SDK. (summary from the issue)

### In brief

- [HackerOne signal requirement](https://nodejs.org/en/blog/announcements/hackerone-signal-requirement) — Node raised the minimum Signal score for reports it reviews because of low-quality submissions. (summary from the issue)
- [Evan You on Markdown CPU profiles](https://x.com/youyuxi/status/2013926354857996595) — Evan You highlights a planned Bun feature exporting CPU profiles as Markdown and suggests Node do the same. (summary from the issue)
- [pprof-to-md](https://github.com/platformatic/pprof-to-md) — Matteo Collina's tool that converts pprof profiles into Markdown. (summary from the issue)
- [AdonisJS v7 feature complete](https://adonisjs.com/blog/v7-feature-complete-update) — v7 is in final testing with a release a few weeks away. (summary from the issue)
- [The Boring JavaScript Stack](https://github.com/sailscastshq/boring-stack) — Opinionated full-stack starter on Sails, Inertia and Tailwind with Vue, React or Svelte, now 1.0. (summary from the issue)

### Articles

- [Dynamic Configuration in Node.js: Beyond Environment Variables](https://replane.dev/blog/dynamic-configuration-nodejs/) — Replane argues for runtime-changeable config instead of only env vars. (summary from the issue)
- [What Changed in the Node.js January 2026 Security Releases](https://nodesource.com/blog/nodejs-security-release-january-2026) — NodeSource explains the January security fixes and why they matter. (summary from the issue)

### Code and tools

- [Superdiff 4.0](https://github.com/DoneDeal0/superdiff) — Diffs arrays and objects, now faster, with streamed input and worker-thread diffing. (summary from the issue)
- [Superdiff docs](https://donedeal0.gitbook.io/superdiff/) — Documentation site. (summary from the issue)
- [Electron 40.0.0](https://www.electronjs.org/blog/electron-40-0) — Moves to Node 24.11.1, V8 14.4 and Chromium 144. (summary from the issue)
- [Electron window resize behaviour on Windows](https://www.electronjs.org/blog/tech-talk-window-resize-behavior) — The Electron team on improving window resizing on Windows. (summary from the issue)
- [np 11.0](https://github.com/sindresorhus/np) — A better `npm publish` with an interactive UI and pre-publish checks, meant for local use. (summary from the issue)
- [cli-spinners 3.4](https://github.com/sindresorhus/cli-spinners) — 70+ terminal spinners. (summary from the issue)
- [fast-json-stringify 6.2](https://github.com/fastify/fast-json-stringify) — Schema-based serializer, much faster than `JSON.stringify()` for small payloads. (summary from the issue)
- [Orange ORM v4.9](https://github.com/alfateam/orange-orm) — Uses better-sqlite3 for SQLite on Node below 22.5. (summary from the issue)
- [Turbowatch 2.30.0](https://github.com/gajus/turbowatch) — Fast file change detector and task orchestrator. (summary from the issue)
- [Typegoose v13.1.0](https://github.com/typegoose/typegoose) — Define Mongoose models with TypeScript classes. (summary from the issue)
- [ArangoDB.js v10.2.0](https://github.com/arangodb/arangojs) — Official ArangoDB client. (summary from the issue)
- [npm 11.8.0](https://github.com/npm/cli/releases/tag/v11.8.0) — Latest npm release. (summary from the issue)
- [BSON Parser 7.1](https://github.com/mongodb/js-bson) — BSON parser for JavaScript. (summary from the issue)

### Elsewhere in the ecosystem

- [Ryan Dahl on the changing role of software engineers](https://x.com/rough__sea/status/2013280952370573666) — Node and Deno's creator on what engineers do in an agentic world. (summary from the issue)
- [The Human in the Loop](https://adventures.nodeland.dev/archive/the-human-in-the-loop/) — Matteo Collina says his bottleneck is now review rather than coding. (summary from the issue)
- [jQuery 4.0.0](https://blog.jquery.com/2026/01/17/jquery-4-0-0/) — jQuery turns 20 and ships 4.0 with its codebase fully on ES modules. (summary from the issue)
- [Temporal Playground](https://temporal-playground.vercel.app/) — Online sandbox for trying the Temporal API. (summary from the issue)
- [Soft delete alternatives](https://atlas9.dev/blog/soft-delete.html) — Postgres approaches using archive tables via triggers or WAL capture instead of delete flags. (summary from the issue)
- [Deno 2.6.5](https://github.com/denoland/deno/releases/tag/v2.6.5) — Deno patch release. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v25.4.0) — Runtime; 25.4 stabilises `require(esm)` and adds the module compile cache. · area: runtime
- [@mastra/core](https://mastra.ai/blog/announcing-mastra-1) — Mastra AI agent framework; 1.0 adds web framework adapters. · area: ai-llm
- [ai](https://ai-sdk.dev/docs/introduction) — Vercel AI SDK; v6 supported by Mastra. · area: ai-llm
- [pprof-to-md](https://github.com/platformatic/pprof-to-md) — Converts CPU profiles to Markdown. · area: observability
- [Bun](https://bun.sh/) — Runtime planning Markdown CPU profile export. · area: runtime
- [AdonisJS](https://adonisjs.com/blog/v7-feature-complete-update) — Framework; v7 feature complete. · area: web-frameworks
- [The Boring JavaScript Stack](https://github.com/sailscastshq/boring-stack) — Sails, Inertia and Tailwind starter; 1.0. · area: web-frameworks
- [Replane](https://replane.dev/blog/dynamic-configuration-nodejs/) — Dynamic configuration service for Node. · area: devops-infra
- [@donedeal0/superdiff](https://github.com/DoneDeal0/superdiff) — Object and array diffing; 4.0 adds streaming and workers. · area: utilities
- [electron](https://www.electronjs.org/blog/electron-40-0) — Desktop framework; 40 moves to Node 24. · area: frontend-ui
- [np](https://github.com/sindresorhus/np) — Better `npm publish`; 11.0 released. · area: build-tooling
- [cli-spinners](https://github.com/sindresorhus/cli-spinners) — Terminal spinners; 3.4 released. · area: cli-terminal
- [fast-json-stringify](https://github.com/fastify/fast-json-stringify) — Fast schema-based JSON serializer; 6.2 released. · area: utilities
- [orange-orm](https://github.com/alfateam/orange-orm) — ORM; 4.9 uses better-sqlite3 on older Node. · area: databases-orms
- [turbowatch](https://github.com/gajus/turbowatch) — File watcher and task runner; 2.30.0 released. · area: build-tooling
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — Mongoose models from TypeScript classes; 13.1.0 released. · area: databases-orms
- [arangojs](https://github.com/arangodb/arangojs) — ArangoDB client; 10.2.0 released. · area: databases-orms
- [npm](https://github.com/npm/cli/releases/tag/v11.8.0) — Package manager; 11.8.0 released. · area: build-tooling
- [bson](https://github.com/mongodb/js-bson) — BSON parser; 7.1 released. · area: databases-orms
- [jquery](https://blog.jquery.com/2026/01/17/jquery-4-0-0/) — DOM library; 4.0 is fully ESM. · area: frontend-ui
- [Deno](https://github.com/denoland/deno/releases/tag/v2.6.5) — Runtime; 2.6.5 released. · area: runtime

## Worth learning next

- Drop dynamic `import()` workarounds now that `require(esm)` is stable, and test ESM-only dependencies from CommonJS services.
- Soft delete versus archive tables and CDC (WAL) in Postgres for audit-heavy data.
- Running an agent framework like Mastra inside an existing Express or Fastify service.

## Source

- Issue on the web: https://nodeweekly.com/issues/608
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19be6487ca2209cd)
