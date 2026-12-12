---
title: "Node Weekly #582: One step closer to TypeScript"
source: "Node Weekly"
date: 2025-06-17
topic: nodejs
tags: [node-weekly, typescript, amaro, pnpm, load-testing, cli-tools]
link: "https://nodeweekly.com/issues/582"
gmail_thread: "1977ed81131f83e2"
---

## Summary

Amaro, the type-stripping library Node uses to run TypeScript, reached 1.0, a step toward stable TypeScript support in Node. pnpm 10.12 adds an experimental global virtual store so projects can share one copy of dependencies. The community remembers longtime Node contributor Mikeal Rogers, and the issue covers scraping libraries, a Hono creator interview, load testing tools, Croner 9.1 and many releases.

## Key takeaways

- Amaro 1.0 (Node's wrapper around SWC for type stripping) signals TypeScript support in Node is heading toward stable.
- pnpm 10.12's experimental global virtual store lets `node_modules` symlink into a shared store across projects, saving disk and install time.
- Top-level `await` works in ES modules in Node (`.mjs` or `"type": "module"`).
- AutoCannon, Artillery and k6 are compared for Node load and stress testing.
- ESLint 9.29 understands explicit resource management syntax (`using`, `await using`).
- Stricli is Bloomberg's open-sourced CLI framework; Croner 9 moved to TypeScript with some breaking changes.

## Links

### Featured

- [Node.js Moves Toward Stable TypeScript Support with Amaro 1.0](https://socket.dev/blog/node-js-moves-toward-stable-typescript-support-with-amaro-1-0) — Sarah Gooding on Amaro reaching 1.0 (summary from the issue)
- [Amaro](https://github.com/nodejs/amaro) — Node's official type-stripping library (summary from the issue)
- [Amaro 1.0 PR](https://github.com/nodejs/amaro/pull/236) — The 1.0 release pull request (summary from the issue)
- [The Path to Native TypeScript](https://www.youtube.com/watch?v=l28lEXaUsak) — Marco Ippolito's Node Congress talk on how TypeScript works in Node and its limits (summary from the issue)
- [pnpm 10.12 Introduces an Experimental Global Virtual Store](https://socket.dev/blog/pnpm-introduces-global-virtual-store-and-expanded-version-catalogs) — Shared dependency store and expanded catalogs in pnpm (summary from the issue)
- [pnpm 10.12.1 release](https://github.com/pnpm/pnpm/releases/tag/v10.12.1) — The release notes (summary from the issue)
- [Using await at the Top Level in ES Modules](https://allthingssmitty.com/2025/06/16/using-await-at-the-top-level-in-es-modules/) — Matt Smith on top-level await in browsers and Node (summary from the issue)

### In brief

- [Mikeal Rogers tribute](https://blog.izs.me/2025/06/mikeal-rogers/) — Isaac Z. Schlueter remembers the longtime Node contributor (summary from the issue)
- [Happy 30th birthday, JavaScript](https://spin.atomicobject.com/happy-birthday-javascript-30/) — Atomic Object marks JavaScript's 30th anniversary (summary from the issue)

### Articles and videos

- [The Best JavaScript Web Scraping Libraries](https://blog.apify.com/best-javascript-web-scraping-libraries/) — Apify reviews Crawlee, Cheerio and browser-based scraping (summary from the issue)
- [The Creator of Hono on Bringing It to Node.js](https://www.youtube.com/watch?v=4ks1RvEM99Y) — Interview with Yusuke Wada about Hono on Node (summary from the issue)
- [Performance and Stress Testing in Node.js](https://blog.appsignal.com/2025/06/04/performance-and-stress-testing-in-nodejs.html) — Antonello Zanini compares AutoCannon, Artillery and k6 (summary from the issue)
- [Building an MCP Server with Nx](https://nx.dev/blog/building-mcp-server-with-nx) — The Nx team builds an MCP server (summary from the issue)

### Code and tools

- [WelsonJS](https://github.com/gnh1201/welsonjs) — Build Windows apps on Windows' built-in JS engine, aimed at low-power environments (summary from the issue)
- [Croner](https://croner.56k.guru/) — Cron triggering and evaluation library; 9.1 (summary from the issue)
- [Croner 9.0 release](https://github.com/Hexagon/croner/releases/tag/9.0.0) — The TypeScript rewrite with breaking changes (summary from the issue)
- [log-vwer](https://github.com/iamqitmeer/log-vwer) — Self-hosted dashboard for Node app logs (summary from the issue)
- [entities](https://github.com/fb55/entities) — Encode and decode HTML and XML entities; 6.0 (summary from the issue)
- [ESLint v9.29.0 released](https://eslint.org/blog/2025/06/eslint-v9.29.0-released/) — Adds `using` and `await using` support (summary from the issue)
- [LogTape 0.12](https://hackers.pub/@hongminhee/2025/logtape-0-12) — Zero-dependency cross-runtime logging release (summary from the issue)
- [fast-png](https://github.com/image-js/fast-png) — Pure JS PNG codec; 7.0 (summary from the issue)
- [node-llama-cpp 3.10 release](https://github.com/withcatai/node-llama-cpp/releases/tag/v3.10.0) — Local LLMs via llama.cpp (summary from the issue)
- [Discord.js 14.20 release](https://github.com/discordjs/discord.js/releases/tag/14.20.0) — Discord API library release (summary from the issue)
- [Ableton.js](https://github.com/leolabs/ableton-js) — Control Ableton Live from Node; 3.7 (summary from the issue)
- [Fastify 5.4 release](https://github.com/fastify/fastify/releases/tag/v5.4.0) — Web framework release (summary from the issue)
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.16 (summary from the issue)
- [Piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 5.1 (summary from the issue)
- [tiff](https://github.com/image-js/tiff) — Pure JS TIFF decoder; 7.0 (summary from the issue)

### Deep cuts

- [FIGlet.js](https://github.com/patorjk/figlet.js) — Renders text as FIGfont ASCII art (summary from the issue)
- [FIGlet live demo](https://patorjk.com/software/taag/) — Try ASCII art fonts in the browser (summary from the issue)
- [Introducing Stricli](https://bloomberg.github.io/stricli/blog/intro/) — Bloomberg's CLI framework (summary from the issue)
- [Stricli GitHub repo](https://github.com/bloomberg/stricli/) — Source for Stricli (summary from the issue)
- [Pyodide](https://github.com/pyodide/pyodide) — Python in WebAssembly for browsers and Node (summary from the issue)
- [Profiling Node.js applications with VS Code](https://pavel-romanov.com/profiling-nodejs-application-with-vs-code) — Pavel Romanov on basic profiling in VS Code (summary from the issue)

## Packages and tools

- [amaro](https://github.com/nodejs/amaro) — Node's TypeScript type-stripping library; 1.0. · area: build-tooling
- [pnpm](https://pnpm.io/) — Package manager; 10.12 adds a global virtual store. · area: build-tooling
- [crawlee](https://www.npmjs.com/package/crawlee) — Web scraping and crawling framework. · area: utilities
- [cheerio](https://www.npmjs.com/package/cheerio) — HTML parsing for scraping. · area: utilities
- [hono](https://hono.dev/) — Web Standards-based framework. · area: web-frameworks
- [autocannon](https://www.npmjs.com/package/autocannon) — HTTP benchmarking tool. · area: testing
- [artillery](https://www.npmjs.com/package/artillery) — Load testing toolkit. · area: testing
- [Nx](https://nx.dev/blog/building-mcp-server-with-nx) — Monorepo build system used to build an MCP server. · area: build-tooling
- [WelsonJS](https://github.com/gnh1201/welsonjs) — Windows app framework on the built-in JS engine. · area: runtime
- [croner](https://croner.56k.guru/) — Cron scheduling; 9.1. · area: utilities
- [log-vwer](https://github.com/iamqitmeer/log-vwer) — Log dashboard. · area: observability
- [entities](https://github.com/fb55/entities) — HTML/XML entities; 6.0. · area: utilities
- [eslint](https://eslint.org/) — Linter; 9.29 supports using declarations. · area: build-tooling
- [logtape](https://hackers.pub/@hongminhee/2025/logtape-0-12) — Cross-runtime logging; 0.12. · area: observability
- [fast-png](https://github.com/image-js/fast-png) — PNG codec; 7.0. · area: utilities
- [node-llama-cpp](https://github.com/withcatai/node-llama-cpp) — Local LLMs; 3.10. · area: ai-llm
- [discord.js](https://github.com/discordjs/discord.js) — Discord API; 14.20. · area: utilities
- [ableton-js](https://github.com/leolabs/ableton-js) — Ableton control; 3.7. · area: utilities
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.4. · area: web-frameworks
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.16. · area: databases-orms
- [piscina](https://github.com/piscinajs/piscina) — Worker pool; 5.1. · area: runtime
- [tiff](https://github.com/image-js/tiff) — TIFF decoder; 7.0. · area: utilities
- [figlet](https://github.com/patorjk/figlet.js) — ASCII art text. · area: cli-terminal
- [@stricli/core](https://github.com/bloomberg/stricli/) — Bloomberg's CLI framework. · area: cli-terminal
- [pyodide](https://github.com/pyodide/pyodide) — Python in WebAssembly. · area: runtime

## Worth learning next

- Try pnpm's global virtual store on a multi-project machine and measure install time.
- What Node's type stripping (via Amaro) can and can't do versus `tsc`.
- Load test design: open vs closed models in autocannon, Artillery and k6.

## Source

- Issue on the web: https://nodeweekly.com/issues/582
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1977ed81131f83e2)
