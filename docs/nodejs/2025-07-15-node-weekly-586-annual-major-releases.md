---
title: "Node Weekly #586: Should Node switch to annual major releases?"
source: "Node Weekly"
date: 2025-07-15
topic: nodejs
tags: [node-weekly, nodejs-releases, release-schedule, security-releases, typescript, supply-chain-security]
link: "https://nodeweekly.com/issues/586"
gmail_thread: "1980f40e482b7b6c"
---

## Summary

Node 24.4.0 lands with a `--watch-kill-signal` flag, alongside July security releases for the 24, 22 and 20 lines, and a proposal to move Node to one major release a year with a shorter LTS window. The issue also covers the TypeScript 5.9 beta, 67 malicious npm packages from a North Korean campaign, a benchmark of Node version managers, and a comparison of Kysely and Drizzle.

## Key takeaways

- Node 24.4.0 adds `--watch-kill-signal` to choose the signal sent on watch-mode restarts, and `spawn`/`spawnSync` now pass permission-model flags on to child processes.
- Security releases for Node 24.x, 22.x and 20.x shipped in July 2025; patch all supported lines.
- A Release WG proposal suggests annual majors and cutting even-numbered LTS support from 30 to 24 months (feedback was invited).
- TypeScript 5.9 beta adds `import defer` and a `node20` module mode targeting ES2023; the Go-native port is planned as TypeScript 7.
- Ubuntu Pro extends Node 18 support to 2032; Callstack added Node-API support to React Native.
- Version-manager speed differences (up to 500x) mostly matter only if you spawn many new shells.

## Links

- [Node v24.4.0 (Current) Released](https://nodejs.org/en/blog/release/v24.4.0) — Adds `--watch-kill-signal`, makes `spawn` and `spawnSync` propagate permission-model flags, and updates V8 and dependencies. (summary from the issue)
- [Node watch mode docs](https://nodejs.org/api/cli.html#--watch) — CLI reference for `--watch`. (summary from the issue)
- [July 2025 security releases](https://nodejs.org/en/blog/vulnerability/july-2025-security-releases) — Security fixes across the 24.x, 22.x and 20.x lines. (summary from the issue)
- [Proposal: Shift Node.js to Annual Major Releases](https://github.com/nodejs/Release/issues/1113) — Release WG discussion on one major per year and a 24-month LTS window instead of 30. (summary from the issue)
- [Announcing TypeScript 5.9 Beta](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9-beta/#support-for---module-node20) — Beta with `import defer` support and a new `node20` module mode targeting ES2023. (summary from the issue)
- [TypeScript 5.9 beta: import defer](https://devblogs.microsoft.com/typescript/announcing-typescript-5-9-beta/#support-for-import-defer) — The section on deferred module evaluation. (summary from the issue)
- [TypeScript PR #61805](https://github.com/microsoft/TypeScript/pull/61805) — The pull request behind the new Node module mode. (summary from the issue)
- [A 10x faster TypeScript](https://devblogs.microsoft.com/typescript/typescript-native-port/) — The Go-based native port of the compiler, due as TypeScript 7. (summary from the issue)

### In brief

- [Node.js 18 LTS EOL extended to 2032 on Ubuntu](https://ubuntu.com/blog/nodejs-18-lts-eol-extended-from-april-2025-to-may-2032-on-ubuntu) — Canonical extends Node 18 support for Ubuntu Pro users past its April 2025 end of life. (summary from the issue)
- [Announcing Node-API support for React Native](https://www.callstack.com/blog/announcing-node-api-support-for-react-native) — Callstack brings Node-API native modules to React Native. (summary from the issue)
- [Summary of the May 2025 TC39 plenary](https://blogs.igalia.com/compilers/2025/07/03/summary-of-the-may-2025-tc39-plenary/) — Igalia's detailed recap of recent ECMAScript proposal progress. (summary from the issue)
- [Contagious Interview campaign escalates with 67 malicious npm packages](https://socket.dev/blog/contagious-interview-campaign-escalates-67-malicious-npm-packages) — How North Korean actors' malicious npm packages work. (summary from the issue)

### Benchmarks and articles

- [The 500x Performance Gap Between Node Version Managers](https://nodevibe.substack.com/p/the-500x-performance-gap-between) — Benchmarks version managers and concludes the gap mostly matters when spawning many shells. (summary from the issue)
- [JavaScript Scope Hoisting is Broken](https://devongovett.me/blog/scope-hoisting.html) — Parcel's creator argues scope hoisting clashes with modern JavaScript patterns. (summary from the issue)
- [Parcel scope hoisting docs](https://parceljs.org/features/scope-hoisting/) — Parcel's documentation on its scope hoisting feature. (summary from the issue)
- [Modern Async Iteration with Array.fromAsync()](https://allthingssmitty.com/2025/07/14/modern-async-iteration-in-javascript-with-array-fromasync/) — Introduces `Array.fromAsync()` for collecting async iterables. (summary from the issue)
- [Typed Query Builders: Comparing Kysely and Drizzle](https://marmelab.com/blog/2025/06/26/kysely-vs-drizzle.html) — A side-by-side look at the two TypeScript query builders. (summary from the issue)

### Code and tools

- [Necord](https://necord.org/) — Framework for Discord bots built on NestJS and Discord.js. (summary from the issue)
- [Necord slash commands example](https://github.com/necordjs/examples/blob/master/02-slash-commands/src/app.commands.ts) — Sample code for slash commands with Necord. (summary from the issue)
- [Upyo](https://upyo.org/) — Cross-runtime email library with a type-safe API over SMTP and HTTP providers. (summary from the issue)
- [Rewire](https://github.com/jhnns/rewire) — Monkey-patching for unit tests that adds getters and setters to CommonJS modules, now at 9.0. (summary from the issue)
- [Envalid](https://github.com/af/envalid) — Environment variable validation; 8.1 is its first release in two years. (summary from the issue)
- [cRonstrue](https://github.com/bradymholt/cRonstrue) — Turns cron expressions into readable text in about thirty locales, now at 3.0. (summary from the issue)
- [cRonstrue demo](https://bradymholt.github.io/cRonstrue/) — Online demo of the cron-to-text converter. (summary from the issue)
- [ESLint v9.31.0 released](https://eslint.org/blog/2025/07/eslint-v9.31.0-released/) — Four core rules now understand explicit resource management. (summary from the issue)
- [Serverless Express](https://github.com/CodeGenieApp/serverless-express) — Runs Express apps on AWS Lambda and API Gateway, now at 4.17. (summary from the issue)
- [NATS.js 3.1 release](https://github.com/nats-io/nats.js/releases/tag/v3.1.0) — JavaScript client for the NATS messaging system. (summary from the issue)
- [open](https://github.com/sindresorhus/open) — Opens URLs, files and executables cross-platform, now at 10.2. (summary from the issue)
- [openai-node](https://github.com/openai/openai-node) — Official OpenAI library, now at 5.9. (summary from the issue)
- [snakecase-keys](https://github.com/bendrucker/snakecase-keys) — Converts object keys to snake case, now at 9.0. (summary from the issue)
- [Poolifier](https://github.com/poolifier/poolifier) — Worker threads and cluster pool, now at 5.1. (summary from the issue)

### Elsewhere in the ecosystem

- [new Date("wtf")](https://jsdate.wtf/) — A quiz on the odd corners of JavaScript date parsing. (summary from the issue)
- [ANSI.tools](https://ansi.tools/) — Analyses and looks up ANSI escape codes. (summary from the issue)
- [Parsing 1 billion rows in Bun](https://www.taekim.dev/writing/parsing-1b-rows-in-bun) — Tackling the One Billion Row Challenge in under 10 seconds with Bun. (summary from the issue)
- [QuickJS engine support for njs](https://blog.nginx.org/blog/quickjs-engine-support-for-njs) — Nginx's njs scripting module now supports ES2023 through QuickJS. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.4.0 adds --watch-kill-signal and permission flag propagation to child processes. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — Typed JavaScript; 5.9 beta adds import defer and a node20 module mode. · area: build-tooling
- [Parcel](https://parceljs.org/) — Bundler whose creator discusses scope hoisting's limits. · area: build-tooling
- [Kysely](https://www.npmjs.com/package/kysely) — Type-safe SQL query builder, compared with Drizzle. · area: databases-orms
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM and query builder, compared with Kysely. · area: databases-orms
- [Necord](https://github.com/necordjs/necord) — Discord bot framework on NestJS and Discord.js. · area: web-frameworks
- [Upyo](https://upyo.org/) — Cross-runtime, type-safe email sending library. · area: messaging-queues
- [rewire](https://github.com/jhnns/rewire) — Monkey-patching module internals for tests; 9.0 released. · area: testing
- [envalid](https://github.com/af/envalid) — Validates environment variables at startup; 8.1 released. · area: data-validation
- [cRonstrue](https://github.com/bradymholt/cRonstrue) — Cron expression to natural language; 3.0 released. · area: utilities
- [ESLint](https://eslint.org/) — Linter; 9.31.0 adds resource-management support to four core rules. · area: build-tooling
- [serverless-express](https://github.com/CodeGenieApp/serverless-express) — Express on AWS Lambda and API Gateway; 4.17 released. · area: devops-infra
- [nats.js](https://github.com/nats-io/nats.js) — NATS messaging client; 3.1 released. · area: messaging-queues
- [open](https://github.com/sindresorhus/open) — Opens URLs, files and apps cross-platform; 10.2 released. · area: cli-terminal
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; 5.9 released. · area: ai-llm
- [snakecase-keys](https://github.com/bendrucker/snakecase-keys) — Converts object keys to snake_case; 9.0 released. · area: utilities
- [poolifier](https://github.com/poolifier/poolifier) — Worker pool for worker_threads and cluster; 5.1 released. · area: runtime
- [ANSI.tools](https://ansi.tools/) — Web tool to analyse ANSI escape codes. · area: cli-terminal
- [njs](https://blog.nginx.org/blog/quickjs-engine-support-for-njs) — Nginx JavaScript module, now on QuickJS with ES2023 support. · area: devops-infra

## Worth learning next

- How Node's release and LTS schedule affects upgrade planning for production services.
- Kysely vs Drizzle trade-offs for type-safe SQL in a Node backend.
- Validating environment config at startup (envalid or a schema library) to fail fast.

## Source

- Issue on the web: https://nodeweekly.com/issues/586
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1980f40e482b7b6c)
