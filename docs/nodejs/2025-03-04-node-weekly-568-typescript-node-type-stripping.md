---
title: "Node Weekly #568: TypeScript gets on board with Node's type stripping"
source: "Node Weekly"
date: 2025-03-04
topic: nodejs
tags: [node-weekly, typescript, type-stripping, v8, electron, nextjs]
link: "https://nodeweekly.com/issues/568"
gmail_thread: "19561c2a977cb085"
---

## Summary

TypeScript 5.8 is final, bringing `require()` of ES modules under `nodenext`, a `node18` module setting and `--erasableSyntaxOnly` to match Node's type stripping. The V8 team explains a mutable heap numbers optimization that sped one benchmark about 2.5x, and Next.js 15.2 can now run middleware on Node. Node also proposes a JSON config file for its flags, and there's bad news about QUIC support.

## Key takeaways

- TypeScript 5.8 ships `--erasableSyntaxOnly`, so the compiler can enforce that your code runs under Node's built-in type stripping.
- V8's mutable heap numbers optimization gave about a 2.5x speedup on JetStream2's async-fs test, with gains elsewhere.
- Next.js 15.2 adds experimental Node.js runtime support for Middleware.
- A Node PR proposes an experimental JSON config file to replace long lists of CLI flags (for example for the test runner).
- A Node issue reports a setback for QUIC support in core.
- Small useful tools: Malibu (zero-dependency CSRF middleware), Nano ID 5.1, LogTape for cross-runtime logging, and node-oracledb 6.8 with sparse vectors.

## Links

### Featured

- [Announcing TypeScript 5.8](https://devblogs.microsoft.com/typescript/announcing-typescript-5-8/) — Final release with require(esm) under nodenext, `--module node18` and `--erasableSyntaxOnly` (summary from the issue)
- [Node docs: type stripping](https://nodejs.org/api/typescript.html#type-stripping) — How Node runs TypeScript by removing type annotations (summary from the issue)
- [Turbocharging V8 with Mutable Heap Numbers](https://v8.dev/blog/mutable-heap-number) — Victor Gomes on a V8 optimization found via JetStream2 that 2.5x'd the async-fs benchmark (summary from the issue)

### In brief

- [Node v23.9.0 (Current)](https://nodejs.org/en/blog/release/v23.9.0) — Minor release mostly of bug fixes and tweaks (summary from the issue)
- [Next.js 15.2: Node.js Middleware (experimental)](https://nextjs.org/blog/next-15-2#nodejs-middleware-experimental) — Next.js can now run its Middleware on Node.js (summary from the issue)
- [PR: experimental JSON config file](https://github.com/nodejs/node/pull/57016) — Proposal for a JSON file to configure Node options instead of many flags (summary from the issue)
- [Node test runner docs](https://nodejs.org/api/test.html#test-runner) — The test runner, one feature the config file would simplify (summary from the issue)
- [Issue: an update on QUIC support](https://github.com/nodejs/node/issues/57281) — A GitHub issue with unfortunate news about QUIC in Node (summary from the issue)

### Articles

- [Web Scraping with Playwright](https://wanago.io/2025/02/24/web-scraping-playwright/) — Marcin Wanago scrapes YouTube with Playwright, with techniques that apply widely (summary from the issue)
- [Creating a CLI Chatbot with LangChain and OpenAI](https://www.robinwieruch.de/langchain-node-js-openai/) — Robin Wieruch builds a terminal chatbot with LangChain and OpenAI (summary from the issue)
- [Node.js Writable Streams: A Practical Guide](https://pavel-romanov.com/writable-streams-in-nodejs-a-practical-guide) — Pavel Romanov explains writable streams hands-on (summary from the issue)
- [Simple TypeScript Playgrounds with node --watch](https://2ality.com/2025/02/node-watch-typescript-playground.html) — Axel Rauschmayer sets up a quick TypeScript playground using watch mode (summary from the issue)

### Code and tools

- [Electron App Boilerplate](https://github.com/daltonmenezes/electron-app) — Starter with React 19, Tailwind 4, shadcn/ui, Electron Vite, Biome and a release workflow (summary from the issue)
- [fast-png](https://github.com/image-js/fast-png) — Pure JS PNG decoder and encoder; 6.3 (summary from the issue)
- [Jira.js](https://github.com/MrRefactoring/jira.js) — Wrapper for Atlassian Jira Cloud APIs; 4.1 (summary from the issue)
- [Jira.js docs](https://mrrefactoring.github.io/jira.js/) — Documentation and examples for Jira.js (summary from the issue)
- [InversifyJS](https://inversify.io/) — Lightweight inversion of control container; 7.0 (summary from the issue)
- [Malibu](https://github.com/tinyhttp/malibu) — ESM-only, zero-dependency CSRF middleware for Express, tinyhttp and others (summary from the issue)
- [wacat](https://github.com/mikesmallhelp/wacat) — Tests web apps with random clicks and form input, now with AI-generated inputs; 1.4 (summary from the issue)
- [LogTape](https://github.com/dahlia/logtape) — Zero-dependency logging for JS and TS across runtimes; 0.9 (summary from the issue)
- [node-oracledb 6.8 release](https://github.com/oracle/node-oracledb/releases/tag/v6.8.0) — Oracle driver adds interval types and sparse vectors (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer library; 11.6 (summary from the issue)
- [Typegoose](https://github.com/typegoose/typegoose) — Mongoose models as TypeScript classes; 12.13 (summary from the issue)
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modeling; 8.12 (summary from the issue)
- [NodeBB 4.1 release](https://github.com/NodeBB/NodeBB/releases/tag/v4.1.0) — Node-powered forum software release (summary from the issue)
- [Nano ID](https://github.com/ai/nanoid) — Unique string ID generator; 5.1 (summary from the issue)
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.5.2 (summary from the issue)

### Elsewhere in JavaScript

- [Ajax: A New Approach to Web Applications (archived)](https://web.archive.org/web/20080302121152/http://adaptivepath.com/ideas/essays/archives/000385.php) — The 20-year-old essay that coined the term Ajax (summary from the issue)
- [Windows 95 in Electron v4.0](https://github.com/felixrieseberg/windows95/releases/tag/v4.0.0) — Windows 95 in an Electron app, now with Office 95 and limited IE 5.5 (summary from the issue)
- [BenchJS](https://benchjs.com/) — Online sandbox for benchmarking JavaScript (summary from the issue)
- [free-for.dev](https://free-for.dev/#/) — List of 1,000+ services with free developer tiers (summary from the issue)

## Packages and tools

- [TypeScript](https://www.npmjs.com/package/typescript) — 5.8 adds --erasableSyntaxOnly, --module node18 and require(esm) in nodenext. · area: build-tooling
- [V8](https://v8.dev/) — JavaScript engine with a new mutable heap numbers optimization. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; 23.9 bug-fix release. · area: runtime
- [next](https://www.npmjs.com/package/next) — React framework; 15.2 runs Middleware on Node experimentally. · area: web-frameworks
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation used for scraping. · area: testing
- [langchain](https://www.npmjs.com/package/langchain) — LLM application framework. · area: ai-llm
- [electron-app](https://github.com/daltonmenezes/electron-app) — Modern Electron boilerplate. · area: frontend-ui
- [fast-png](https://github.com/image-js/fast-png) — PNG encode/decode; 6.3. · area: utilities
- [jira.js](https://github.com/MrRefactoring/jira.js) — Jira Cloud API client; 4.1. · area: utilities
- [inversify](https://inversify.io/) — IoC container; 7.0. · area: utilities
- [malibu](https://github.com/tinyhttp/malibu) — CSRF middleware. · area: security
- [wacat](https://github.com/mikesmallhelp/wacat) — Chaos-style web app tester; 1.4. · area: testing
- [logtape](https://github.com/dahlia/logtape) — Cross-runtime logging; 0.9. · area: observability
- [oracledb](https://github.com/oracle/node-oracledb) — Oracle Database driver; 6.8. · area: databases-orms
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer; 11.6. · area: messaging-queues
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — Class-based Mongoose models; 12.13. · area: databases-orms
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.12. · area: databases-orms
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 4.1. · area: web-frameworks
- [nanoid](https://github.com/ai/nanoid) — ID generator; 5.1. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 10.5.2. · area: build-tooling
- [BenchJS](https://benchjs.com/) — Online JS benchmarking sandbox. · area: testing

## Worth learning next

- How V8 represents numbers (Smis vs heap numbers) and why it matters for hot loops.
- Writable stream backpressure handling in Node.
- Dependency injection containers like InversifyJS versus plain module wiring.

## Source

- Issue on the web: https://nodeweekly.com/issues/568
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19561c2a977cb085)
