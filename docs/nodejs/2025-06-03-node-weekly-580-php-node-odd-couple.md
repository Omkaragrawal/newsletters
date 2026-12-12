---
title: "Node Weekly #580: PHP + Node: The odd couple of backend?"
source: "Node Weekly"
date: 2025-06-03
topic: nodejs
tags: [node-weekly, php, native-modules, zig, openai, security]
link: "https://nodeweekly.com/issues/580"
gmail_thread: "1973699e1e2e2eb2"
---

## Summary

Platformatic's php-node is a native module that runs PHP apps inside a Node process, aimed at migrating legacy apps or calling PHP code such as WordPress from Node. Zigar makes it easier to bring Zig (and C/C++) code into Node and Electron projects, and OpenAI's Node client hits v5 with Realtime API support. Other news: the OpenJS Foundation becomes a CVE Numbering Authority, Joyee Cheung's slides on bridging CJS and ESM, a DigitalOcean MCP server, and Bun gains `bun audit`.

## Key takeaways

- php-node embeds PHP in Node, so a Node server can serve or call into PHP apps without a separate PHP-FPM tier.
- The OpenJS Foundation is now a CNA and can issue CVEs for 40+ projects including Express, ESLint and Electron.
- OpenAI's Node SDK v5 adds the latest models and the Realtime API and runs on Deno and Bun; check the changelog for breaking changes.
- Opossum 8.5 provides a circuit breaker that fails calls after timeouts or error thresholds.
- `npx qnm doctor` shows which packages take the most space in `node_modules`.
- Bun 1.2.15 adds `bun audit`; Ink 6 requires Node 20 and supports React 19; Express Zod API 24 supports Zod 4.

## Links

### Featured

- [php-node: A New Way to Bring PHP and Node Together](https://blog.platformatic.dev/seamlessly-blend-php-with-nodejs) — Platformatic's native module for running PHP apps inside Node (summary from the issue)
- [php-node GitHub repo](https://github.com/platformatic/php-node) — Source for php-node (summary from the issue)

### In brief

- [Bridging CommonJS and ESM in Node.js (slides)](https://github.com/joyeecheung/talks/blob/master/webhackfest_2025/bridging-commonjs-and-esm-in-nodejs.pdf) — Joyee Cheung's talk slides on CJS and ESM interop (summary from the issue)
- [OpenJS Foundation is now a CNA](https://socket.dev/blog/openjs-foundation-is-now-a-cna) — OpenJS can now assign CVEs for its hosted projects (summary from the issue)
- [SQLite-JS](https://github.com/sqliteai/sqlite-js) — SQLite extension for writing custom SQL functions in JavaScript (summary from the issue)
- [Control apps using the DigitalOcean MCP server](https://www.digitalocean.com/community/tutorials/control-apps-using-mcp-server) — A Node-powered MCP server that lets AI agents manage hosted apps (summary from the issue)
- [Implement AI Safeguards with Node.js and Llama Stack](https://developers.redhat.com/articles/2025/05/28/implement-ai-safeguards-nodejs-and-llama-stack) — Michael Dawson adds safety shields to Llama Stack apps (summary from the issue)
- [A Practical Guide to Llama Stack for Node.js Developers](https://developers.redhat.com/articles/2025/04/02/practical-guide-llama-stack-nodejs-developers) — The earlier introductory guide (summary from the issue)

### Articles

- [Managing Feature Flags in Express with Trunker](https://blog.migliorelli.dev/posts/managing-feature-flags-in-express-js-with-trunker) — Miguel Migliorelli introduces feature flag middleware for Express (summary from the issue)
- [Trunker GitHub repo](https://github.com/migliorelli/trunker) — Source for Trunker (summary from the issue)
- [Write More Reliable JavaScript with Optional Chaining](https://allthingssmitty.com/2025/06/02/write-more-reliable-javascript-with-optional-chaining/) — Matt Smith on safer property access (summary from the issue)
- [Building a Linux Electron App](https://www.dolthub.com/blog/2025-05-29-building-a-linux-electron-app/) — DoltHub on Linux-specific Electron quirks (summary from the issue)
- [Production-Grade Logging in Node.js with Pino](https://www.dash0.com/guides/logging-in-node-js-with-pino) — Ayooluwa Isaiah's guide to production logging with Pino (summary from the issue)

### Code and tools

- [qnm](https://github.com/ranyitz/qnm) — CLI to explore node_modules with fuzzy search and size reports (summary from the issue)
- [Zigar](https://github.com/chung-leong/zigar) — Use Zig (and C/C++) code in Node and Electron projects (summary from the issue)
- [Zig](https://ziglang.org/) — The Zig programming language (summary from the issue)
- [OpenAI Node](https://github.com/openai/openai-node) — Official client; v5 adds latest models and the Realtime API (summary from the issue)
- [OpenAI Node v5.0.0 changelog](https://github.com/openai/openai-node/releases/tag/v5.0.0) — Changes in the v5 release (summary from the issue)
- [Opossum](https://nodeshift.dev/opossum/) — Circuit breaker for async functions; 8.5 (summary from the issue)
- [Opossum GitHub repo](https://github.com/nodeshift/opossum) — Source for Opossum (summary from the issue)
- [Beachpatrol](https://github.com/sebastiancarlos/beachpatrol) — CLI that automates your everyday visible browser via Playwright (summary from the issue)
- [ESLint v9.28.0 released](https://eslint.org/blog/2025/05/eslint-v9.28.0-released/) — More TypeScript syntax support in core rules (summary from the issue)
- [Express Zod API 24.0 release](https://github.com/RobinTail/express-zod-api/releases/tag/v24.0.0) — Schema-validated Express APIs, now with Zod 4 (summary from the issue)
- [Zod 4](https://zod.dev/v4) — The Zod 4 release notes (summary from the issue)
- [Bun v1.2.15](https://bun.sh/blog/bun-v1.2.15) — Adds `bun audit` for dependency security audits (summary from the issue)
- [pdf2html](https://github.com/shebinleo/pdf2html) — Converts PDFs to HTML via Apache Tika and PDFBox; 4.0 (summary from the issue)
- [Ink](https://github.com/vadimdemedes/ink) — React for CLI apps; 6.0 supports React 19 and needs Node 20 (summary from the issue)
- [Ts.ED](https://github.com/tsedio/tsed) — TypeScript framework on Express; 8.11 (summary from the issue)
- [Tinypool](https://github.com/tinylibs/tinypool) — Minimal worker thread pool; 1.1 (summary from the issue)

### Elsewhere in JavaScript

- [TC39 108th meeting agenda](https://github.com/tc39/agendas/blob/main/2025/05.md) — Meeting where several proposals advanced (summary from the issue)
- [Seeded pseudo-random numbers proposal](https://github.com/tc39/proposal-seeded-random) — Advanced to stage 2 (summary from the issue)
- [Error.isError proposal](https://github.com/tc39/proposal-is-error) — Advanced to stage 4 (summary from the issue)
- [Stack Overflow Developer Survey 2025](https://stackoverflow.blog/2025/05/29/not-just-a-vibe-the-stack-overflow-developer-survey-is-really-here/) — The survey returns for its fifteenth year (summary from the issue)
- [A look at the upcoming Temporal API](https://waspdev.com/articles/2025-05-24/temporal-api) — The date and time problems Temporal solves (summary from the issue)
- [The ingredients of a productive monorepo](https://blog.swgillespie.me/posts/monorepo-ingredients/) — Sean Gillespie on what makes monorepos work (summary from the issue)

## Packages and tools

- [@platformatic/php-node](https://github.com/platformatic/php-node) — Runs PHP inside Node. · area: runtime
- [sqlite-js](https://github.com/sqliteai/sqlite-js) — JavaScript functions inside SQLite. · area: databases-orms
- [DigitalOcean MCP server](https://www.digitalocean.com/community/tutorials/control-apps-using-mcp-server) — MCP server for managing DigitalOcean apps. · area: ai-llm
- [Llama Stack](https://developers.redhat.com/articles/2025/05/28/implement-ai-safeguards-nodejs-and-llama-stack) — Meta's framework for AI apps, with safety shields. · area: ai-llm
- [trunker](https://github.com/migliorelli/trunker) — Feature flag middleware for Express. · area: web-frameworks
- [pino](https://www.npmjs.com/package/pino) — Fast JSON logger. · area: observability
- [qnm](https://github.com/ranyitz/qnm) — node_modules explorer CLI. · area: cli-terminal
- [zigar](https://github.com/chung-leong/zigar) — Zig code in Node and Electron. · area: runtime
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; v5 with Realtime API. · area: ai-llm
- [opossum](https://github.com/nodeshift/opossum) — Circuit breaker; 8.5. · area: http-networking
- [beachpatrol](https://github.com/sebastiancarlos/beachpatrol) — Everyday browser automation CLI. · area: cli-terminal
- [eslint](https://eslint.org/) — Linter; 9.28. · area: build-tooling
- [express-zod-api](https://github.com/RobinTail/express-zod-api) — Zod-validated Express APIs; 24.0. · area: web-frameworks
- [zod](https://zod.dev/v4) — Schema validation; version 4. · area: data-validation
- [Bun](https://bun.sh/) — Runtime; 1.2.15 adds bun audit. · area: runtime
- [pdf2html](https://github.com/shebinleo/pdf2html) — PDF to HTML conversion; 4.0. · area: utilities
- [ink](https://github.com/vadimdemedes/ink) — React for CLIs; 6.0. · area: cli-terminal
- [Ts.ED](https://github.com/tsedio/tsed) — TypeScript framework; 8.11. · area: web-frameworks
- [tinypool](https://github.com/tinylibs/tinypool) — Worker pool; 1.1. · area: runtime

## Worth learning next

- Circuit breakers and retries for outbound calls (Opossum plus timeouts).
- Strategies for incrementally migrating a PHP backend to Node.
- Native addon options compared: Node-API in C++, Rust (napi-rs) and Zig (Zigar).

## Source

- Issue on the web: https://nodeweekly.com/issues/580
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1973699e1e2e2eb2)
