---
title: "Node Weekly #534: The newest Node.js runtime features"
source: "Node Weekly"
date: 2024-06-04
topic: nodejs
tags: [node-weekly, nodejs-features, performance-hooks, testing, llm, worker-threads]
link: "https://nodeweekly.com/issues/534"
gmail_thread: "18fe3dbb72f5d6d8"
---

## Summary

Back after a week off, the issue opens with Liran Tal's tour of ten modern Node runtime features and Pavel Romanov's mental model for Node's performance hooks. It also covers `Promise.withResolvers()`, minor LTS releases 20.14.0 and 18.20.3, Node turning 15, ESLint approving TypeScript config files, LLM summarisation from Node, why APIs should not redirect HTTP to HTTPS, and tools like Zigar, Tinypool 1.0, Experts.js and a long list of releases.

## Key takeaways

- Node keeps adding modern runtime features (test runner, watch mode, env files, permissions and more), keeping pace with Bun and Deno.
- `perf_hooks` measures specific things; understanding what each API captures avoids misleading numbers.
- `Promise.withResolvers()` returns a promise with its resolve and reject functions, removing a common boilerplate pattern.
- ESLint approved an RFC to support TypeScript config files.
- APIs should fail on plain HTTP rather than redirect to HTTPS, so leaked credentials and mistakes are caught early.
- Tinypool 1.0 is a smaller-footprint fork of Piscina; MongoDB driver 6.7 adds MONGODB-OIDC auth.

## Links

- [10 Modern Node.js Runtime Features to Start Using in 2024](https://snyk.io/blog/10-modern-node-js-runtime-features/) — Liran Tal on newer Node features that keep it competitive. (summary from the issue)
- [Bun](https://bun.sh/) — Bun's homepage. (summary from the issue)
- [Deno blog](https://deno.com/blog) — Deno's blog. (summary from the issue)
- [Mastering Node.js Performance Hooks](https://pavel-romanov.com/nodejs-performance-hooks-mastering-the-mental-model) — What Node's performance APIs measure and when to use them. (summary from the issue)
- [perf_hooks docs](https://nodejs.org/api/perf_hooks.html) — Node's performance measurement reference. (summary from the issue)
- [Digging Into the Promise.withResolvers() Proposal](https://2ality.com/2024/05/proposal-promise-with-resolvers.html) — Axel Rauschmayer on the stage 4 proposal. (summary from the issue)
- [Promise.withResolvers proposal](https://github.com/tc39/proposal-promise-with-resolvers) — The TC39 proposal repository. (summary from the issue)

### Quick bits

- [Node v20.14.0 (LTS)](https://nodejs.org/en/blog/release/v20.14.0) — LTS release with minor fixes. (summary from the issue)
- [Node v18.20.3 (LTS)](https://nodejs.org/en/blog/release/v18.20.3) — LTS release with minor fixes. (summary from the issue)
- [Node.js turns 15](https://x.com/nodejs/status/1795110360510300397) — The Node.js account marks the project's 15th anniversary. (summary from the issue)
- [ESLint approves RFC for TypeScript config files](https://socket.dev/blog/eslint-approves-rfc-to-add-support-for-typescript-config-files) — ESLint will support TypeScript configuration files. (summary from the issue)
- [Node.js Test Runner: A Beginner's Guide](https://betterstack.com/community/guides/testing/nodejs-test-runner/) — Introduction to Node's built-in test runner. (summary from the issue)

### Articles

- [Duplicate named capturing groups for regular expressions](https://2ality.com/2024/05/proposal-duplicate-named-capturing-groups.html) — Proposal allowing the same group name in different regex alternatives. (summary from the issue)
- [Summarize Substack articles using ChatGPT and Node.js](https://implementing.substack.com/p/summarize-substack-articles-using-chatgpt-nodejs) — Marco Moauro summarises articles with OpenAI from Node. (summary from the issue)
- [Integrating a (Somewhat) Custom CMS with Eleventy](https://coryd.dev/posts/2024/integrating-a-somewhat-custom-cms-with-eleventy/) — Connecting a partly custom CMS to Eleventy. (summary from the issue)
- [Summarizing Audio with LLMs in Node.js](https://www.assemblyai.com/blog/summarize-audio-with-llms-nodejs/) — Using AssemblyAI to summarise audio with LLMs. (summary from the issue)
- [Your API Shouldn't Redirect HTTP to HTTPS](https://jviide.iki.fi/http-redirects) — Joachim Viide argues APIs should reject plain HTTP instead of redirecting. (summary from the issue)

### Code and tools

- [Zigar](https://github.com/chung-leong/zigar) — Use Zig (and C/C++) code in Node and Electron projects. (summary from the issue)
- [Zig](https://ziglang.org/) — The Zig programming language. (summary from the issue)
- [Tinypool 1.0](https://github.com/tinylibs/tinypool) — Smaller worker pool forked from Piscina. (summary from the issue)
- [Piscina](https://github.com/piscinajs/piscina) — The worker pool Tinypool was forked from. (summary from the issue)
- [Tinypool 1.0 release notes](https://github.com/tinylibs/tinypool/releases/tag/v1.0.0) — Key updates in 1.0. (summary from the issue)
- [TypeScriptToLua](https://typescripttolua.github.io/) — Compiles TypeScript to Lua for games, Redis and NGINX. (summary from the issue)
- [Experts.js](https://github.com/metaskills/experts) — Create OpenAI Assistants and link them into a panel of experts. (summary from the issue)
- [node-jq 4.4](https://github.com/sanack/node-jq) — Node wrapper for the jq JSON tool. (summary from the issue)
- [node-usb 2.13.0](https://github.com/node-usb/node-usb) — Low-level USB access from Node. (summary from the issue)
- [Regexper](https://regexper.com/) — Draws regular expressions as diagrams. (summary from the issue)
- [LightAPI](https://github.com/sharko99/light-api) — Lightweight Express API boilerplate. (summary from the issue)
- [PyMiniRacer v0.12.2](https://bpcreech.com/post/mini-racer-v0.12.2/) — Python and V8 JavaScript interop. (summary from the issue)

### Releases

- [express-openapi-validator 5.2](https://github.com/cdimascio/express-openapi-validator) — Validates Express requests and responses against OpenAPI 3.x. (summary from the issue)
- [MongoDB Node.js Driver 6.7](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.7.0) — Adds MONGODB-OIDC authentication. (summary from the issue)
- [fnm 1.37](https://github.com/Schniz/fnm) — Rust-based Node version manager. (summary from the issue)
- [Hono 4.4](https://github.com/honojs/hono/releases/tag/v4.4.0) — Web-standards framework release. (summary from the issue)
- [PM2 5.4](https://github.com/Unitech/pm2) — Production process manager. (summary from the issue)
- [Middy 5.4](https://github.com/middyjs/middy) — Middleware engine for AWS Lambda. (summary from the issue)
- [better-sqlite3 11.0](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node. (summary from the issue)
- [express-rate-limit 7.3](https://github.com/express-rate-limit/express-rate-limit) — Basic rate limiting middleware. (summary from the issue)
- [node-hid 3.1](https://github.com/node-hid/node-hid) — USB and Bluetooth HID device access. (summary from the issue)
- [Vine 2.1](https://github.com/vinejs/vine) — Form data validation library. (summary from the issue)
- [pg-promise 11.8](https://github.com/vitaly-t/pg-promise) — Postgres interface for Node. (summary from the issue)
- [ESLint 9.4.0](https://eslint.org/blog/2024/05/eslint-v9.4.0-released/) — ESLint release post. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.14.0) — Runtime; 20.14.0 and 18.20.3 LTS fix releases. · area: runtime
- [perf_hooks](https://nodejs.org/api/perf_hooks.html) — Built-in performance measurement API. · area: observability
- [eslint](https://eslint.org/blog/2024/05/eslint-v9.4.0-released/) — Linter; TypeScript configs approved, 9.4.0 released. · area: build-tooling
- [Eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator connected to a custom CMS. · area: frontend-ui
- [zigar](https://github.com/chung-leong/zigar) — Zig code in Node and Electron. · area: build-tooling
- [tinypool](https://github.com/tinylibs/tinypool) — Worker pool; 1.0 released. · area: runtime
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool. · area: runtime
- [TypeScriptToLua](https://typescripttolua.github.io/) — TypeScript-to-Lua compiler. · area: build-tooling
- [experts](https://github.com/metaskills/experts) — Linked OpenAI Assistants. · area: ai-llm
- [node-jq](https://github.com/sanack/node-jq) — jq wrapper; 4.4 released. · area: cli-terminal
- [usb](https://github.com/node-usb/node-usb) — USB library; 2.13.0 released. · area: utilities
- [Regexper](https://regexper.com/) — Regex visualiser. · area: utilities
- [light-api](https://github.com/sharko99/light-api) — Express API boilerplate. · area: web-frameworks
- [PyMiniRacer](https://bpcreech.com/post/mini-racer-v0.12.2/) — Python to V8 bridge. · area: runtime
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — OpenAPI validation for Express; 5.2. · area: data-validation
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.7.0) — MongoDB driver; 6.7 adds OIDC auth. · area: databases-orms
- [fnm](https://github.com/Schniz/fnm) — Rust Node version manager; 1.37. · area: devops-infra
- [hono](https://github.com/honojs/hono/releases/tag/v4.4.0) — Web framework; 4.4 released. · area: web-frameworks
- [pm2](https://github.com/Unitech/pm2) — Process manager; 5.4 released. · area: devops-infra
- [middy](https://github.com/middyjs/middy) — Lambda middleware; 5.4 released. · area: devops-infra
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 11.0 released. · area: databases-orms
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting; 7.3 released. · area: security
- [node-hid](https://github.com/node-hid/node-hid) — HID devices; 3.1 released. · area: utilities
- [vine](https://github.com/vinejs/vine) — Validation; 2.1 released. · area: data-validation
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres interface; 11.8 released. · area: databases-orms

## Worth learning next

- `Promise.withResolvers()` for wrapping event-based APIs in promises.
- HTTPS enforcement for APIs: rejecting HTTP, HSTS and credential leakage.
- Measuring event loop delay and custom timings with perf_hooks.

## Source

- Issue on the web: https://nodeweekly.com/issues/534
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18fe3dbb72f5d6d8)
