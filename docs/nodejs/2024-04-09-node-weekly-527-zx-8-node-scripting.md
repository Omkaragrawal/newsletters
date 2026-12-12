---
title: "Node Weekly #527: zx 8.0 for better Node scripting"
source: "Node Weekly"
date: 2024-04-09
topic: nodejs
tags: [node-weekly, shell-scripting, security-releases, bun, deno, testing]
link: "https://nodeweekly.com/issues/527"
gmail_thread: "18ec30f9a2c196da"
---

## Summary

Google's zx 8.0 leads the issue, now smaller and faster with easier process killing and input piping. Node shipped April 3 security releases for HTTP flaws in llhttp and Undici with another round due the same day, Bun 1.1 arrived with native Windows support, and Deno 1.42 made JSR first-class. Articles cover debugging Node in Chrome DevTools, Astro moving 500+ test suites from Mocha to the Node test runner, Express rate limiting, Amazon Bedrock from Node, and why pm2 may be unnecessary.

## Key takeaways

- zx 8.0 is much smaller and faster than v7 and makes killing processes and piping input easier.
- Upgrade to 18.20.1, 20.12.1 or 21.7.2 for two HTTP vulnerabilities in llhttp and Undici; a second set of releases followed on April 9.
- Bun 1.1 runs natively on Windows 10+, adds `node:http2`, and supports IPC between Bun and Node processes.
- Astro migrated over 500 test suites from Mocha to Node's built-in test runner and wrote up what it learned.
- The V8 Sandbox limits how far memory corruption inside V8 can reach into the rest of the process.
- A simple Express rate limiter helps against basic bots but will not stop a real DDoS.
- James Sumners argues pm2 is often unnecessary and explains alternatives for managing Node processes.

## Links

- [zx v8.0.0 release](https://github.com/google/zx/releases/tag/8.0.0) — Google's shell scripting tool for Node gets smaller, faster and easier process control. (summary from the issue)

### Security and runtimes

- [April 2024 Node.js security releases](https://nodejs.org/en/blog/vulnerability/april-2024-security-releases) — Fixes for two HTTP issues in llhttp and Undici. (summary from the issue)
- [Node v18.20.1](https://nodejs.org/en/blog/release/v18.20.1) — LTS security release. (summary from the issue)
- [Node v20.12.1](https://nodejs.org/en/blog/release/v20.12.1) — LTS security release. (summary from the issue)
- [Node v21.7.2](https://nodejs.org/en/blog/release/v21.7.2) — Current-line security release. (summary from the issue)
- [April 9 security releases notice](https://nodejs.org/en/blog/vulnerability/april-2024-security-releases-2) — Notice of a second batch of security releases. (summary from the issue)
- [Bun 1.1](https://bun.sh/blog/bun-v1.1) — Bun release with native Windows support, `node:http2` and Bun-Node IPC. (summary from the issue)
- [Bun Shell in 1.1](https://bun.sh/blog/bun-v1.1#the-bun-shell) — The section on the Bun Shell. (summary from the issue)

### In brief

- [Deno 1.42](https://deno.com/blog/v1.42) — Deno makes JSR first-class and improves Node and npm compatibility. (summary from the issue)
- [JSR](https://jsr.io/) — The JSR registry. (summary from the issue)
- [Deno 1.42 Node and npm compatibility](https://deno.com/blog/v1.42#nodejs-and-npm-compatibility) — Details of the compatibility work. (summary from the issue)
- [Why use Node, Deno, Bun, QuickJS and txiki.js](https://gist.github.com/guest271314/da04334bb0dce19fcd970415bb003b02) — A developer lists what each runtime is good for. (summary from the issue)
- [txiki.js](https://github.com/saghul/txiki.js) — Small JavaScript runtime built on QuickJS. (summary from the issue)
- [The V8 Sandbox](https://v8.dev/blog/sandbox) — Samuel Groß explains V8's sandbox for containing memory corruption. (summary from the issue)

### Articles and tutorials

- [Node.js Debugging in Chrome DevTools](https://frontendmasters.com/blog/node-js-debugging-in-chrome-devtools/) — Chris Coyier shows a simple setup for debugging Node in DevTools. (summary from the issue)
- [Migrating 500+ tests from Mocha to Node.js](https://astro.build/blog/node-test-migration/) — Astro's retrospective on moving to the Node test runner. (summary from the issue)
- [How to Implement Rate Limiting in Express](https://blog.appsignal.com/2024/04/03/how-to-implement-rate-limiting-in-express-for-nodejs.html) — Walkthrough of a simple Express rate limiter and its limits. (summary from the issue)
- [A Quick First Look at Amazon Bedrock with Node](https://www.raymondcamden.com/2024/04/04/a-quick-first-look-at-amazon-bedrock-with-nodejs) — Raymond Camden calls AWS's model service from Node. (summary from the issue)
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — AWS's managed service for foundation models. (summary from the issue)
- [Building an Article Recommendation System with Upstash, Fly and OpenAI](https://upstash.com/blog/article-recommendation-system) — Rishi Raj Jain builds recommendations with those services. (summary from the issue)
- [Managing Node.js Processes](https://jrfom.com/posts/2023/12/15/node-process-management/) — James Sumners on why pm2 is often unnecessary and what to do instead. (summary from the issue)
- [Building a Modular Monolith with Fastify](https://www.youtube.com/watch?v=e1jkA-ee_aY) — Video on structuring a modular monolith with Fastify. (summary from the issue)
- [Understanding Threads in Node.js](https://pavel-romanov.com/understanding-nodejs-threads) — Pavel Romanov explains how threads work in Node. (summary from the issue)

### Code and tools

- [JS-Torch](https://github.com/eduardoleao052/js-torch) — Early-stage PyTorch-like machine learning library for JavaScript. (summary from the issue)
- [PyTorch](https://pytorch.org/) — The Python ML framework JS-Torch imitates. (summary from the issue)
- [Flyweight](https://github.com/thebinarysearchtree/flyweight) — An ORM designed specifically for SQLite with an unusual approach. (summary from the issue)
- [Counterscale](https://counterscale.dev/) — Web analytics tracker and dashboard that runs on Cloudflare. (summary from the issue)
- [Janeway](https://github.com/11ways/janeway) — Node console REPL with object inspection and a hex viewer for buffers. (summary from the issue)

### Releases

- [PGlite 0.1.2](https://github.com/electric-sql/pglite) — Postgres in WASM as a TypeScript library for browsers, Node, Bun and Deno. (summary from the issue)
- [VineJS 2.0](https://vinejs.dev/docs/introduction) — Form data validation library for Node. (summary from the issue)
- [better-sqlite3 9.4.5](https://github.com/WiseLibs/better-sqlite3) — SQLite for Node and Electron, now supporting Electron 29. (summary from the issue)
- [js-bson 6.6](https://github.com/mongodb/js-bson/releases/tag/v6.6.0) — BSON parser where `Binary.toString` and `toJSON` now match serialization. (summary from the issue)
- [node-source-walk 7.0](https://github.com/dependents/node-source-walk) — Runs a callback on every AST node of source code. (summary from the issue)
- [Nightwatch.js 3.6](https://nightwatchjs.org/) — End-to-end testing framework. (summary from the issue)
- [Electron 29.2](https://github.com/electron/electron/releases/tag/v29.2.0) — Electron release linked under the Electron Packager entry. (summary from the issue)
- [stream-to-it 1.0](https://github.com/alanshaw/stream-to-it) — Turns Node streams into streaming iterables. (summary from the issue)
- [Mongoose 8.3](https://github.com/Automattic/mongoose) — MongoDB object modelling. (summary from the issue)
- [Octokit.js 3.2](https://github.com/octokit/octokit.js) — Batteries-included GitHub SDK. (summary from the issue)
- [TIFF 6.0](https://github.com/image-js/tiff) — Pure JavaScript TIFF decoder. (summary from the issue)
- [Pino 8.20](https://github.com/pinojs/pino/releases/tag/v8.20.0) — Fast JSON logger release. (summary from the issue)

## Packages and tools

- [zx](https://github.com/google/zx/releases/tag/8.0.0) — Shell scripting with Node; 8.0 is smaller and faster. · area: cli-terminal
- [Node.js](https://nodejs.org/en/blog/vulnerability/april-2024-security-releases) — Runtime; 18.20.1, 20.12.1 and 21.7.2 security releases. · area: runtime
- [llhttp](https://www.npmjs.com/package/llhttp) — Node's HTTP parser, patched in the security release. · area: http-networking
- [undici](https://www.npmjs.com/package/undici) — HTTP client, patched in the security release. · area: http-networking
- [Bun](https://bun.sh/blog/bun-v1.1) — Runtime; 1.1 adds Windows support and node:http2. · area: runtime
- [Deno](https://deno.com/blog/v1.42) — Runtime; 1.42 makes JSR first-class. · area: runtime
- [txiki.js](https://github.com/saghul/txiki.js) — Tiny JavaScript runtime on QuickJS. · area: runtime
- [V8](https://v8.dev/blog/sandbox) — JavaScript engine; sandbox explained. · area: security
- [Amazon Bedrock](https://aws.amazon.com/bedrock/) — Managed foundation model service. · area: ai-llm
- [Upstash](https://upstash.com/blog/article-recommendation-system) — Serverless Redis and vector store used for recommendations. · area: databases-orms
- [pm2](https://www.npmjs.com/package/pm2) — Process manager the author argues is often unnecessary. · area: devops-infra
- [fastify](https://www.npmjs.com/package/fastify) — Web framework used for a modular monolith. · area: web-frameworks
- [js-torch](https://github.com/eduardoleao052/js-torch) — PyTorch-like ML library for JavaScript. · area: ai-llm
- [flyweight](https://github.com/thebinarysearchtree/flyweight) — SQLite-specific ORM. · area: databases-orms
- [Counterscale](https://counterscale.dev/) — Web analytics on Cloudflare. · area: observability
- [janeway](https://github.com/11ways/janeway) — Node REPL with object inspection. · area: cli-terminal
- [PGlite](https://github.com/electric-sql/pglite) — Postgres in WASM; 0.1.2 released. · area: databases-orms
- [VineJS](https://vinejs.dev/docs/introduction) — Validation library; 2.0 released. · area: data-validation
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite driver; 9.4.5 adds Electron 29 support. · area: databases-orms
- [bson](https://github.com/mongodb/js-bson/releases/tag/v6.6.0) — BSON parser; 6.6 released. · area: databases-orms
- [node-source-walk](https://github.com/dependents/node-source-walk) — AST walker; 7.0 released. · area: build-tooling
- [nightwatch](https://nightwatchjs.org/) — End-to-end testing; 3.6 released. · area: testing
- [Electron](https://github.com/electron/electron/releases/tag/v29.2.0) — Desktop app framework; 29.2 released. · area: frontend-ui
- [stream-to-it](https://github.com/alanshaw/stream-to-it) — Node streams to iterables; 1.0 released. · area: utilities
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.3 released. · area: databases-orms
- [octokit](https://github.com/octokit/octokit.js) — GitHub SDK; 3.2 released. · area: devops-infra
- [tiff](https://github.com/image-js/tiff) — TIFF decoder; 6.0 released. · area: utilities
- [pino](https://github.com/pinojs/pino/releases/tag/v8.20.0) — JSON logger; 8.20 released. · area: observability

## Worth learning next

- Moving a Mocha or Jest suite to `node:test` and what you give up.
- Running Node without pm2: systemd, containers and graceful shutdown.
- How V8's sandbox and Node's permission model each limit the blast radius of bugs.

## Source

- Issue on the web: https://nodeweekly.com/issues/527
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18ec30f9a2c196da)
