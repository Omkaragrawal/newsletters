---
title: "Node Weekly #577: Node.js 24 released"
source: "Node Weekly"
date: 2025-05-06
topic: nodejs
tags: [node-weekly, nodejs-releases, node-24, kafka, deno, llm]
link: "https://nodeweekly.com/issues/577"
gmail_thread: "196a6816a5fc56f6"
---

## Summary

Node 24 is the new Current release, shipping npm 11, V8 13.6, Undici 7 and a global `URLPattern`, as Node 18 goes end of life and Node 23 retires. The Linux Foundation opened the Node.js Next 10 survey, and Bun 1.2.12 and Deno 2.3 both landed. Platformatic explains why it wrote a new Kafka client for Node, and the tools section covers mono-jsx, PGlite 0.3, Prisma 6.7, Piscina 5 and more.

## Key takeaways

- Node 24 ships V8 13.6, npm 11 and Undici 7, and exposes `URLPattern` globally; it becomes LTS in October.
- Explicit Resource Management (`using` declarations) is available in Node 24 via V8.
- Deno 2.3 can compile single binaries that use FFI and Node native add-ons, and supports local npm packages.
- Platformatic's new Kafka client targets modern Node practices and native TypeScript.
- Prisma 6.7 continues moving its engine from Rust to TypeScript; Piscina 5.0 is a new major of the worker pool.
- Redis is open source again from version 8.0, and GSAP is now free for commercial use.

## Links

### Featured

- [Node 24 (Current) Released](https://nodejs.org/en/blog/release/v24.0.0) — Node 24 with npm 11, V8 13.6, Undici 7 and a global URLPattern (summary from the issue)
- [MDN: URLPattern](https://developer.mozilla.org/en-US/docs/Web/API/URLPattern) — Reference for the now-global URLPattern (summary from the issue)
- [Node release lines](https://nodejs.org/en/about/previous-releases) — Which Node versions are Current, LTS or EOL (summary from the issue)
- [Node.js Next 10 survey](https://linuxfoundation.research.net/r/2025nodenext10) — Linux Foundation survey on Node's direction for the next decade (summary from the issue)
- [Next 10 project](https://github.com/nodejs/next-10) — The Node strategy initiative behind the survey (summary from the issue)

### In brief

- [Bun v1.2.12](https://bun.sh/blog/bun-v1.2.12) — More Node compatibility and browser console logs streamed to the terminal (summary from the issue)
- [Deno 2.3](https://deno.com/blog/v2.3) — Better single-binary compile with FFI and native add-ons, plus local npm packages (summary from the issue)
- [OpenJS Foundation board of directors 2025](https://openjsf.org/blog/openjs-board-directors-2025) — New board members including Jordan Harband and Matteo Collina (summary from the issue)

### Articles

- [RAG with Llama Stack and Node](https://developers.redhat.com/articles/2025/04/30/retrieval-augmented-generation-llama-stack-and-nodejs) — Michael Dawson builds retrieval-augmented generation with Llama Stack (summary from the issue)
- [Llama Stack docs](https://llama-stack.readthedocs.io/en/latest/) — Meta's unified LLM APIs (summary from the issue)
- [A Practical Guide to Llama Stack for Node.js Developers](https://developers.redhat.com/articles/2025/04/02/practical-guide-llama-stack-nodejs-developers) — Michael's earlier introductory guide (summary from the issue)
- [Converting Values to Strings in JavaScript](https://2ality.com/2025/04/stringification-javascript.html) — Axel Rauschmayer on the many ways values become strings (summary from the issue)
- [Electron Ain't Bad, Actually](https://blog.vaxry.net/articles/2025-electronAintBad) — A defence of Electron against common criticism (summary from the issue)
- [npm Targeted by Malware Campaign Mimicking Familiar Library Names](https://socket.dev/blog/npm-targeted-by-malware-campaign-mimicking-familiar-library-names) — Socket on lookalike malicious packages (summary from the issue)
- [npm Should Remove the Default License From New Packages](https://extremq.com/npm-should-remove-the-default-license-from-new-packages-isc/) — Argues against npm defaulting new packages to ISC (summary from the issue)
- [Node.js Streams with TypeScript](https://www.sitepoint.com/node-js-streams-with-typescript/) — Raju Dandigam's guide to typed streams (summary from the issue)

### Code and tools

- [Why We Created Another Kafka Client for Node.js](https://blog.platformatic.dev/why-we-created-another-kafka-client-for-nodejs) — Paolo Insogna on Platformatic's new Kafka client (summary from the issue)
- [Apache Kafka](https://kafka.apache.org/) — The streaming platform the client targets (summary from the issue)
- [mono-jsx](https://github.com/ije/mono-jsx) — Server-side JSX runtime that renders `<html>` to a Response with no build step (summary from the issue)
- [PGlite](https://pglite.dev/) — Postgres in WebAssembly for browsers and Node; 0.3 (summary from the issue)
- [PGlite REPL](https://pglite.dev/repl/) — Try PGlite in the browser (summary from the issue)
- [Prisma 6.7 release](https://github.com/prisma/prisma/releases/tag/6.7.0) — ORM continues its Rust-to-TypeScript shift (summary from the issue)
- [Piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 5.0 (summary from the issue)
- [docx](https://github.com/dolanmiu/docx) — Generate Word documents; 9.5 (summary from the issue)
- [LDAPts 8.0 release](https://github.com/ldapts/ldapts/releases/tag/v8.0.0) — LDAP client major release (summary from the issue)
- [NodeBB](https://github.com/NodeBB/NodeBB) — Node forum system; 4.3 (summary from the issue)
- [RedisSMQ](https://github.com/weyoss/redis-smq) — Redis-backed message queue; 8.3 (summary from the issue)
- [OpenAI Node 4.97 release](https://github.com/openai/openai-node/releases/tag/v4.97.0) — Official OpenAI SDK release (summary from the issue)
- [SVGO 4.0.0 RC4](https://github.com/svg/svgo/releases/tag/v4.0.0-rc.4) — SVG optimizer release candidate (summary from the issue)
- [Jira.js 5.1 release](https://github.com/MrRefactoring/jira.js/releases/tag/v5.1.0) — Jira API wrapper release (summary from the issue)
- [noblox.js](https://github.com/noblox/noblox.js) — Roblox API wrapper; 6.2 (summary from the issue)
- [AVA](https://github.com/avajs/ava) — Test runner; 6.3 (summary from the issue)

### Elsewhere in JavaScript

- [Explicit Resource Management proposal](https://github.com/tc39/proposal-explicit-resource-management) — Stage 3 `using` declarations, implemented in Chrome 134+ and Node 24 (summary from the issue)
- [Exporting Google Analytics data to Google Sheets](https://technicalwriting.dev/analytics/sheets.html) — Automating GA exports with Apps Script (summary from the issue)
- [GSAP 3.13](https://gsap.com/blog/3-13/) — GSAP is now free for all, including commercial use (summary from the issue)
- [Operator Lookup](https://www.joshwcomeau.com/operator-lookup/) — Josh Comeau's site for looking up JavaScript operators (summary from the issue)
- [Redis is open source again](https://antirez.com/news/151) — antirez on Redis 8.0's return to open source (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.0 with V8 13.6, npm 11, Undici 7 and global URLPattern. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; v11 bundled with Node 24. · area: build-tooling
- [undici](https://www.npmjs.com/package/undici) — HTTP client; v7 bundled with Node 24. · area: http-networking
- [Bun](https://bun.sh/) — Runtime; 1.2.12. · area: runtime
- [Deno](https://deno.com/) — Runtime; 2.3 improves compile and npm support. · area: runtime
- [Llama Stack](https://llama-stack.readthedocs.io/en/latest/) — Unified LLM APIs. · area: ai-llm
- [@platformatic/kafka](https://blog.platformatic.dev/why-we-created-another-kafka-client-for-nodejs) — Modern Kafka client for Node. · area: messaging-queues
- [mono-jsx](https://github.com/ije/mono-jsx) — Build-free server JSX runtime. · area: web-frameworks
- [@electric-sql/pglite](https://pglite.dev/) — Postgres in WASM; 0.3. · area: databases-orms
- [prisma](https://github.com/prisma/prisma) — ORM; 6.7. · area: databases-orms
- [piscina](https://github.com/piscinajs/piscina) — Worker pool; 5.0. · area: runtime
- [docx](https://github.com/dolanmiu/docx) — Word generation; 9.5. · area: utilities
- [ldapts](https://github.com/ldapts/ldapts) — LDAP client; 8.0. · area: security
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 4.3. · area: web-frameworks
- [redis-smq](https://github.com/weyoss/redis-smq) — Redis message queue; 8.3. · area: messaging-queues
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.97. · area: ai-llm
- [svgo](https://github.com/svg/svgo) — SVG optimizer; 4.0 RC4. · area: build-tooling
- [jira.js](https://github.com/MrRefactoring/jira.js) — Jira API client; 5.1. · area: utilities
- [noblox.js](https://github.com/noblox/noblox.js) — Roblox API wrapper; 6.2. · area: utilities
- [ava](https://github.com/avajs/ava) — Test runner; 6.3. · area: testing
- [gsap](https://gsap.com/blog/3-13/) — Animation library now free. · area: frontend-ui
- [Redis](https://antirez.com/news/151) — In-memory data store, open source again in 8.0. · area: databases-orms

## Worth learning next

- Test services on Node 24 ahead of its October LTS promotion.
- `using` and `await using` for deterministic cleanup of handles and connections.
- Kafka consumer group and backpressure patterns in Node.

## Source

- Issue on the web: https://nodeweekly.com/issues/577
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/196a6816a5fc56f6)
