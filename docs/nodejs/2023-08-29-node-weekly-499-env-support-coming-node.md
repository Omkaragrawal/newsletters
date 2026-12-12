---
title: "Node Weekly #499: .env support coming to Node"
source: "Node Weekly"
date: 2023-08-29
topic: nodejs
tags: [node-weekly, dotenv, docker, security-releases, reference-architecture, openai]
link: "https://nodeweekly.com/issues/499"
gmail_thread: "18a43033e4656885"
---

## Summary

Back from its summer break, the issue leads with a guide to building small, fast Node Docker images and Red Hat and IBM's opinionated Node.js reference architecture. It reports that Node 20.6 will bring basic built-in `.env` support, recaps the August 9 security releases and Electron 26, and covers npx tools, Deno's "config hell" argument, async linting rules, the OpenAI Node SDK v4 rewrite and many releases.

## Key takeaways

- Node 20.6 is set to add basic built-in `.env` file loading, with more features planned later.
- Efficient Node Docker images need several manual steps today (layering, pruning dev dependencies, caching), which the author argues should be defaults.
- The August 9, 2023 security releases are Node 20.5.1, 18.17.1 and 16.20.2.
- Electron 26.0 ships with Node 18.16.1, V8 11.2 and Chromium 116.
- openai-node 4.x is a full rewrite with streaming, better TypeScript types and ESM support.
- Always verify webhook signatures before trusting an incoming payload.

## Links

- [The Complexity of Building an Efficient Node Docker Image](https://www.specfy.io/blog/1-efficient-dockerfile-nodejs-in-7-steps) — Samuel Bodin cuts image size and build time in seven steps and argues these optimisations should come built in (summary from the issue)
- [Node.js Reference Architecture](https://github.com/nodeshift/nodejs-reference-architecture) — Red Hat and IBM's opinionated guide to the tools and practices their teams use with Node (summary from the issue)
- [Introduction to the Node.js reference architecture, part 1](https://developers.redhat.com/blog/2021/03/08/introduction-to-the-node-js-reference-architecture-part-1-overview) — First post of the 2021 Red Hat series that explains each part of the architecture (summary from the issue)

### Asides

- [Node 20.6 built-in .env support announcement](https://twitter.com/kom_256/status/1692225622091706389) — Post noting that Node 20.6 adds basic .env support (summary from the issue)
- [PR: .env support](https://github.com/nodejs/node/pull/48890) — The pull request with the details of the initial .env implementation (summary from the issue)
- [Node Toolbox: Image Processing](https://nodejstoolbox.com/categories/image-processing) — New category where Sharp leads on score and downloads (summary from the issue)
- [sharp](https://sharp.pixelplumbing.com/) — The image processing package that tops the Node Toolbox category (summary from the issue)
- [Node Toolbox: QR Code Generation](https://nodejstoolbox.com/categories/qr-code-generation) — New Node Toolbox category for QR code packages (summary from the issue)
- [Node Toolbox: Benchmarking](https://nodejstoolbox.com/categories/benchmarking) — New Node Toolbox category for benchmarking tools (summary from the issue)
- [August 2023 security releases](https://nodejs.org/en/blog/vulnerability/august-2023-security-releases) — The August 9 security release write-up (summary from the issue)
- [Node v20.5.1](https://nodejs.org/en/blog/release/v20.5.1) — Security release for the 20.x line (summary from the issue)
- [Node v18.17.1](https://nodejs.org/en/blog/release/v18.17.1) — Security release for the 18.x line (summary from the issue)
- [Node v16.20.2](https://nodejs.org/en/blog/release/v16.20.2) — Security release for the 16.x line (summary from the issue)
- [Electron 26.0](https://www.electronjs.org/blog/electron-26-0) — Electron release bundling Node 18.16.1, V8 11.2 and Chromium 116 (summary from the issue)
- [Sophisticated, highly targeted attacks continue to plague npm](https://blog.phylum.io/sophisticated-highly-targeted-attacks-continue-to-plague-npm/) — Phylum examines ongoing targeted npm attacks and their techniques (summary from the issue)

### Articles

- [How to Create an npx Tool](https://nayte.dev/posts/creating-an-npx-tool/) — Nathan Taras shows how to build a CLI people can run directly with npx (summary from the issue)
- [Node.js's Config Hell Problem](https://deno.com/blog/node-config-hell) — Deno's Andy Jiang asks why a Next.js project needs more than 30 config files and pitches Deno as the fix (summary from the issue)
- [14 Linting Rules To Help You Write Asynchronous JS Code](https://maximorlov.com/linting-rules-for-asynchronous-code-in-javascript/) — Maxim Orlov walks through ESLint rules for async code as a way to learn good practice (summary from the issue)
- [Using the TypeScript Compiler to Fix Erroneous Node.js Snippets](https://arxiv.org/abs/2308.12079) — Academic paper on repairing broken Node.js code snippets with the TypeScript compiler (summary from the issue)
- [Pitfalls to Avoid in Playwright](https://blog.appsignal.com/2023/08/16/pitfalls-to-avoid-in-playwright-for-nodejs.html) — Antonello Zanini lists common Playwright mistakes in Node projects (summary from the issue)
- [The Importance of Verifying Webhook Signatures](https://snyk.io/blog/verifying-webhook-signatures/) — Snyk explains why and how to check webhook signatures (summary from the issue)

### Code and tools

- [Chalk.ist](https://chalk.ist/) — Turns source code into styled images, with a caution about accessibility (summary from the issue)
- [openai-node v4.0.0](https://github.com/openai/openai-node/releases/tag/v4.0.0) — Full rewrite of OpenAI's official Node SDK with streaming, better TypeScript and ESM support (summary from the issue)
- [Chartbrew](https://github.com/chartbrew/chartbrew) — Open-source Node app for live reporting dashboards across several data sources; 2.8 released (summary from the issue)
- [Metascraper](https://metascraper.js.org/) — Extracts metadata such as author, title and image from URLs (summary from the issue)
- [Neboa](https://aerotoad.github.io/neboa/) — Type-safe NoSQL-style API backed by SQLite (summary from the issue)

### Quick releases

- [Archiver](https://github.com/archiverjs/node-archiver) — Streaming zip and tar archive generation; 6.0 released (summary from the issue)
- [fdir](https://github.com/thecodrr/fdir) — Fast directory crawler and globbing; 6.1 released (summary from the issue)
- [js-bson 6.0.0 release](https://github.com/mongodb/js-bson/releases/tag/v6.0.0) — MongoDB's BSON parser for Node and browsers (summary from the issue)
- [find-cache-dir](https://github.com/sindresorhus/find-cache-dir) — Finds the conventional cache directory; 5.0 released (summary from the issue)
- [x-crawl](https://github.com/coder-hxl/x-crawl) — Flexible multi-purpose crawler; 8.0 released (summary from the issue)
- [Prisma 5.2.0 release](https://github.com/prisma/prisma/releases/tag/5.2.0) — Release notes for the Node and TypeScript ORM (summary from the issue)
- [Axios](https://github.com/axios/axios) — Promise-based HTTP client for browsers and Node; 1.5 released (summary from the issue)
- [Middy](https://github.com/middyjs/middy) — Middleware engine for Node AWS Lambda; 4.6 released (summary from the issue)
- [pnpm](https://github.com/pnpm/pnpm) — Efficient package manager; 8.7 released (summary from the issue)
- [Slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 34.1 released (summary from the issue)
- [Fastify](https://github.com/fastify/fastify) — Low-overhead web framework; 4.22 released (summary from the issue)
- [Derby](https://github.com/derbyjs/derby) — Full-stack MVC framework; 2.3 released (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.5.1) — Runtime; 20.5.1, 18.17.1 and 16.20.2 security releases, .env support coming in 20.6. · area: runtime
- [sharp](https://sharp.pixelplumbing.com/) — High-performance image processing. · area: utilities
- [Electron](https://www.electronjs.org/blog/electron-26-0) — Desktop app framework; 26.0 bundles Node 18.16.1 and Chromium 116. · area: frontend-ui
- [eslint](https://www.npmjs.com/package/eslint) — Linter whose async rules are explained. · area: build-tooling
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing tool with common pitfalls listed. · area: testing
- [Chalk.ist](https://chalk.ist/) — Creates images of source code. · area: utilities
- [openai](https://github.com/openai/openai-node) — Official OpenAI SDK; v4 rewrite adds streaming and ESM. · area: ai-llm
- [chartbrew](https://github.com/chartbrew/chartbrew) — Reporting dashboard app; 2.8 released. · area: observability
- [metascraper](https://metascraper.js.org/) — URL metadata extraction. · area: utilities
- [neboa](https://github.com/aerotoad/neboa) — NoSQL-style API on SQLite. · area: databases-orms
- [archiver](https://github.com/archiverjs/node-archiver) — Zip and tar streaming; 6.0 released. · area: utilities
- [fdir](https://github.com/thecodrr/fdir) — Directory crawler and glob; 6.1 released. · area: utilities
- [bson](https://github.com/mongodb/js-bson) — BSON parser; 6.0 released. · area: databases-orms
- [find-cache-dir](https://github.com/sindresorhus/find-cache-dir) — Locates the cache directory; 5.0 released. · area: utilities
- [x-crawl](https://github.com/coder-hxl/x-crawl) — Crawler library; 8.0 released. · area: utilities
- [prisma](https://github.com/prisma/prisma) — ORM; 5.2 released. · area: databases-orms
- [axios](https://github.com/axios/axios) — HTTP client; 1.5 released. · area: http-networking
- [@middy/core](https://github.com/middyjs/middy) — Lambda middleware engine; 4.6 released. · area: devops-infra
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.7 released. · area: build-tooling
- [slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; 34.1 released. · area: databases-orms
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.22 released. · area: web-frameworks
- [derby](https://github.com/derbyjs/derby) — MVC framework; 2.3 released. · area: web-frameworks

## Worth learning next

- Apply the multi-stage Docker build steps to one Node service and measure image size.
- Read the Node.js reference architecture sections on logging and dependencies.
- Add webhook signature verification to any endpoint that receives third-party webhooks.

## Source

- Issue on the web: https://nodeweekly.com/issues/499
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18a43033e4656885)
