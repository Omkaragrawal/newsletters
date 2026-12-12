---
title: "Node Weekly #626: Deno hits 76% Node.js compatibility"
source: "Node Weekly"
date: 2026-05-28
topic: nodejs
tags: [node-weekly, deno, streams, npm, nodejs-releases, ai-agents]
link: "https://nodeweekly.com/issues/626"
gmail_thread: "19e6f770d8c9c616"
---

## Summary

Deno 2.8 raises its Node.js compatibility score from 42% to 76.4% and drops the need for the `npm:` prefix in `deno install`, while a Frontend Masters piece lists five stream-leak failure modes that only show up under production traffic. Node 24.16.0 LTS adds `crypto.randomUUIDv7()`, npm 11.16 starts warning about an opt-in install-script policy, and the tools section covers Astro's Flue agent framework, Helmet 8.2, DOCX 9.7 and Kysely 0.29.

## Key takeaways

- Deno 2.8 passes about 76% of Node's compatibility tests (up from 42%) and `deno install` no longer needs `npm:` specifiers.
- Node 24.16.0 LTS adds `crypto.randomUUIDv7()`, hex colours in `util.styleText` and test-order randomisation in the test runner.
- npm 11.16.0 adds warning-only support for an `allowScripts` install-script policy, a preview of npm 12's default-off install scripts.
- Intel macOS (x64) is now a tier 2 platform for Node 26: a failing x64 macOS build no longer blocks releases for other platforms.
- The Node team is reconsidering the ABI-stability rule for V8 upgrades in majors after it delayed Node 26.
- Kysely 0.29 adds compile-time table scoping, type-level read-only enforcement and AbortSignal query cancellation; Helmet 8.2 is its first release in a year.

## Links

### Featured

- [A Production Playbook for Node.js Stream Leaks](https://frontendmasters.com/blog/the-production-playbook-for-node-js-stream-leaks/) — Durgesh Rajubhai Pawar describes five stream failure modes that pass tests and review but appear under real traffic. (summary from the issue)
- [Your Node.js Streams Aren't Backpressuring](https://frontendmasters.com/blog/your-node-js-streams-arent-backpressuring-theyre-silently-eating-your-memory/) — An earlier piece on how missing backpressure quietly eats memory. (summary from the issue)
- [Deno 2.8](https://deno.com/blog/v2.8) — Bartek Iwańczuk reports Node compatibility rising from 42% to 76.4% and `deno install` working without the `npm:` prefix. (summary from the issue)

### In brief

- [npm 11.16.0 release](https://github.com/npm/cli/releases/tag/v11.16.0) — Adds initial, warning-only support for an opt-in install-script policy via `allowScripts`. (summary from the issue)
- [npm CLI PR #9360](https://github.com/npm/cli/pull/9360) — The pull request behind the `allowScripts` policy. (summary from the issue)
- [TSC issue: ABI stability for V8 updates](https://github.com/nodejs/TSC/issues/1852) — The Node team revisits the ABI rule for V8 upgrades in majors after Node 26 waited on V8 14.6. (summary from the issue)
- [NodeConf EU 2026](https://nodeconf.eu/) — The September conference in Italy has a redesigned site and an open call for proposals. (summary from the issue)
- [Intel macOS moves to tier 2](https://github.com/nodejs/node/pull/63153) — From Node 26, failed x64 macOS builds no longer block releases on other platforms. (summary from the issue)
- [Node platform support tiers](https://github.com/nodejs/node/blob/main/BUILDING.md#strategy) — The BUILDING.md section that defines Node's platform support tiers. (summary from the issue)
- [Node.js 24.16.0 (LTS) Released](https://nodejs.org/en/blog/release/v24.16.0) — Antoine du Hamel highlights `crypto.randomUUIDv7()`, hex colour support in `util.styleText` and test-order randomisation. (summary from the issue)
- [util.styleText docs](https://nodejs.org/api/util.html#utilstyletextformat-text-options) — API reference for styling terminal text, now with hex colours. (summary from the issue)
- [Node PR #61747](https://github.com/nodejs/node/pull/61747) — A pull request linked from the 24.16.0 highlights. (summary from the issue)

### Articles

- [Migrating an Express App to Next.js Using AI Agents](https://javascript.plainenglish.io/migrating-express-to-next-js-using-ai-agents-antigravity-f48b4c206a8e) — Google's James O'Reilly uses an AI agent to modernise a legacy Express app into a Next.js App Router and TypeScript project. (summary from the issue)
- [Google Antigravity](https://antigravity.google/) — The agentic coding tool used in the migration. (summary from the issue)
- [Modernizing Express.js demo repo](https://github.com/GoogleCloudPlatform/devrel-demos/tree/main/other/modernizing-expressjs) — Code for the Express-to-Next.js migration example. (summary from the issue)
- [Using AI to Write Better Code More Slowly](https://nolanlawson.com/2026/05/25/using-ai-to-write-better-code-more-slowly/) — Nolan Lawson argues LLMs can raise code quality when used deliberately rather than only for speed. (summary from the issue)
- [Building a Custom MCP Server with Node.js](https://deanhume.com/building-a-custom-mcp-server-with-node-js/) — Dean Hume walks through writing an MCP server in Node. (summary from the issue)

### Code and tools

- [ANSIS 4.3](https://github.com/webdiscus/ansis) — ANSI text styling for Node, Bun, Deno and browsers, now with OSC 8 terminal hyperlinks. (summary from the issue)
- [ANSIS v4.3.0 release](https://github.com/webdiscus/ansis/releases/tag/v4.3.0) — Release notes for the hyperlink support. (summary from the issue)
- [ANSIS issue #44](https://github.com/webdiscus/ansis/issues/44) — The issue that requested hyperlink support. (summary from the issue)
- [OSC 8 adoption list](https://github.com/Alhadis/OSC8-Adoption/) — Which terminals support OSC 8 hyperlinks. (summary from the issue)
- [Flue: An Agent Harness Framework from Astro](https://flueframework.com/) — Fred K. Schott and others offer a headless, programmable TypeScript framework for building agents on Node, with tasks, sandboxing and skills. (summary from the issue)
- [DOCX 9.7](https://docx.js.org/) — Dolan Miu's mature library for generating Word `.docx` files from JavaScript. (summary from the issue)
- [DOCX CodePen demo](https://codepen.io/dolanmiu/pen/RwNeObg) — A live demo of generating a document in the browser. (summary from the issue)
- [DOCX demo folder](https://github.com/dolanmiu/docx/tree/master/demo) — Example scripts in the docx repo. (summary from the issue)
- [Helmet.js 8.2](https://helmet.js.org/) — Security-header middleware for Express, with its first release in a year. (summary from the issue)
- [Helmet 8.2.0 changelog](https://github.com/helmetjs/helmet/blob/main/CHANGELOG.md#820---2026-05-21) — What changed in 8.2.0. (summary from the issue)
- [Kysely 0.29.0 release](https://github.com/kysely-org/kysely/releases/tag/v0.29.0) — Adds compile-time table scoping, type-level read-only enforcement and AbortSignal-based query cancellation. (summary from the issue)
- [officeParser 7.1 release](https://github.com/harshankur/officeParser/releases/tag/v7.1.0) — Parses docx, pptx, xlsx, odt and similar files into an AST. (summary from the issue)
- [TypeSQL 0.24](https://github.com/wsporto/typesql) — Generates typesafe TypeScript APIs from SQL for MySQL, Postgres and SQLite. (summary from the issue)
- [pnpm 11.4](https://pnpm.io/blog/releases/11.4) — A release focused on robustness and security. (summary from the issue)
- [dns2 3.0](https://github.com/lsongdev/node-dns) — A pure JavaScript DNS server and client. (summary from the issue)

### Elsewhere in the ecosystem

- [State of Web Dev AI 2026 results](https://2026.stateofai.dev/en-US) — Results from 7,000+ developers on AI concerns, tools and uses beyond coding. (summary from the issue)
- [State of CSS 2026 survey](https://survey.devographics.com/en-US/survey/state-of-css/2026) — The annual CSS survey is open for responses. (summary from the issue)
- [JavaScript crossword](https://lyra.horse/fun/jscrossword/) — A hard but fun crossword built from JavaScript trivia. (summary from the issue)
- [Saying goodbye to asm.js](https://spidermonkey.dev/blog/2026/05/20/saying-goodbye-to-asmjs.html) — Mozilla's Ryan Hunt explains why SpiderMonkey now disables asm.js optimisations by default. (summary from the issue)

## Packages and tools

- [Deno](https://deno.com/) — JavaScript runtime; 2.8 reaches 76.4% Node compatibility and drops the npm: prefix requirement. · area: runtime
- [npm](https://github.com/npm/cli) — Package manager; 11.16.0 adds a warning-only allowScripts policy. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 24.16.0 LTS adds randomUUIDv7, hex styleText colours and randomised test order. · area: runtime
- [Next.js](https://www.npmjs.com/package/next) — React framework used as the target of an AI-driven Express migration. · area: web-frameworks
- [Express](https://expressjs.com/) — Web framework migrated from in the AI agent case study. · area: web-frameworks
- [Google Antigravity](https://antigravity.google/) — Agentic coding tool used to migrate the Express app. · area: ai-llm
- [ansis](https://github.com/webdiscus/ansis) — ANSI colour and styling library; 4.3 adds OSC 8 hyperlinks. · area: cli-terminal
- [Flue](https://flueframework.com/) — Astro's headless TypeScript agent harness framework. · area: ai-llm
- [docx](https://docx.js.org/) — Generates Word documents from JavaScript; 9.7 released. · area: utilities
- [helmet](https://helmet.js.org/) — Security headers for Express; 8.2 released. · area: security
- [kysely](https://github.com/kysely-org/kysely) — Type-safe SQL query builder; 0.29 adds table scoping, read-only types and AbortSignal cancellation. · area: databases-orms
- [officeParser](https://github.com/harshankur/officeParser) — Parses office documents into an AST; 7.1 released. · area: utilities
- [TypeSQL](https://github.com/wsporto/typesql) — Generates typed TypeScript APIs from SQL queries; 0.24 released. · area: databases-orms
- [pnpm](https://pnpm.io/) — Package manager; 11.4 focuses on robustness and security. · area: build-tooling
- [dns2](https://github.com/lsongdev/node-dns) — Pure JavaScript DNS server and client; 3.0 released. · area: http-networking

## Worth learning next

- Stream backpressure and leak patterns in long-running Node services.
- UUIDv7 for time-ordered database keys now that Node ships `crypto.randomUUIDv7()`.

## Source

- Issue on the web: https://nodeweekly.com/issues/626
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e6f770d8c9c616)
