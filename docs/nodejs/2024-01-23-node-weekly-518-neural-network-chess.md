---
title: "Node Weekly #518: Neural network chess"
source: "Node Weekly"
date: 2024-01-23
topic: nodejs
tags: [node-weekly, api-design, cryptography, testing, npm, environment-variables]
link: "https://nodeweekly.com/issues/518"
gmail_thread: "18d364d11cf66db5"
---

## Summary

The lead story is Microsoft's TypeSpec, a TypeScript-inspired language for describing APIs that can generate OpenAPI, client and server code. Other pieces cover cryptography basics with Node's `crypto` module, a wishlist for Node's built-in test runner, Matteo Collina on environment variables, Node 21.6.1, and a research note that a sizeable share of popular npm packages are deprecated.

## Key takeaways

- TypeSpec (formerly CADL) lets you describe cloud APIs concisely and generate OpenAPI, client and service code, and docs from one source.
- Node's built-in `crypto` module covers the modern primitives most apps need; a new primer walks through using it.
- Node 20's test runner is intentionally minimal; Colin Ihrig lists features it still lacks.
- Node 21.6.1 fixes an Undici bug when using WebStreams.
- Aqua Security found 8.2% of the most-downloaded npm packages are officially deprecated, and possibly over 20% are effectively abandoned.
- Matteo Collina's guide covers `NODE_ENV`, validating environment variables, and Fastify secret management plugins.
- AWS released GLIDE for Redis in preview, a new Redis client for Node and Python.

## Links

- [Microsoft TypeSpec](https://typespec.io/) — Home of Microsoft's language for describing APIs, which generates OpenAPI and other formats plus client and service code and docs. (summary from the issue)
- [TypeSpec on GitHub](https://github.com/microsoft/typespec) — Source repository for TypeSpec. (summary from the issue)
- [Introducing CADL, Microsoft's concise API design language](https://www.infoworld.com/article/3683909/introducing-cadl-microsofts-concise-api-design-language.html) — Earlier coverage of the language under its previous name, CADL. (summary from the issue)

### Cryptography and testing

- [Cryptography Fundamentals with the crypto Module](https://blog.yonatan.dev/cryptography-with-node-crypto-module/) — Yonatan Mevorach introduces modern cryptography concepts and how to apply them with Node's `crypto`. (summary from the issue)
- [Node.js crypto docs](https://nodejs.org/api/crypto.html) — Reference documentation for the `crypto` module. (summary from the issue)
- [A 2024 Wishlist for Node's Test Runner](https://cjihrig.com/test_runner_wishlist_2024) — Colin J. Ihrig lists improvements he would like to see in Node's built-in test runner. (summary from the issue)
- [Node.js test runner docs](https://nodejs.org/api/test.html) — Reference documentation for `node:test`. (summary from the issue)

### In brief

- [Node 21.6.1 (Current)](https://nodejs.org/en/blog/release/v21.6.1) — Patch release fixing an Undici bug with WebStreams. (summary from the issue)
- [Neural network chess](https://pvdz.ee/weblog/450) — A walkthrough of training a neural network to play chess with TensorFlow.js. (summary from the issue)
- [Node.js security progress report, January 2024](https://openjsf.org/blog/nodejs-security-progress-report-january24) — OpenJS Foundation update on security work in Node.js. (summary from the issue)
- [The Bun Shell](https://bun.sh/blog/the-bun-shell) — Bun's new way to write cross-platform shell scripts in JavaScript. (summary from the issue)
- [Disillusioned with Deno](https://www.baldurbjarnason.com/2024/disillusioned-with-deno/) — Baldur Bjarnason's critical take on Deno. (summary from the issue)
- [Deceptive deprecation: the truth about npm deprecated packages](https://blog.aquasec.com/deceptive-deprecation-the-truth-about-npm-deprecated-packages) — Research finding that 8.2% of top npm packages are deprecated and many more look abandoned. (summary from the issue)
- [AdonisJS](https://adonisjs.com/) — Homepage of AdonisJS, whose v6 was due the day after the issue. (summary from the issue)

### Articles and videos

- [Handling Environment Variables in Node](https://blog.platformatic.dev/handling-environment-variables-in-nodejs) — Matteo Collina's guide to `NODE_ENV`, env var validation, Fastify secret plugins and Platformatic. (summary from the issue)
- [Deploy from GitHub to Google Cloud Run with Cloud Shell Editor](https://geshan.com.np/blog/2024/01/cloud-shell-editor/) — Geshan Manandhar deploys from GitHub to Cloud Run using only the browser-based editor. (summary from the issue)
- [Is It Time to Switch from Docker to Podman?](https://www.youtube.com/watch?v=7-qo6tTPdTM) — Video weighing a move from Docker to Podman. (summary from the issue)

### Code and tools

- [Shikiji](https://shikiji.netlify.app/) — Tree-shakable ESM syntax highlighter based on TextMate grammars, inspired by Shiki. (summary from the issue)
- [Wiki.js](https://js.wiki/) — Feature-rich wiki app built on Node with many integration modules, AGPL licensed. (summary from the issue)
- [Wiki.js on GitHub](https://github.com/Requarks/wiki) — Source repository for Wiki.js. (summary from the issue)
- [Knip v4](https://knip.dev/blog/knip-v4) — Release post for the unused files and dependencies finder, claiming up to 80% faster runs and Astro, MDX, Svelte and Vue support. (summary from the issue)
- [Pa11y](https://github.com/pa11y/pa11y) — Automated accessibility testing for web pages that can run in a build pipeline. (summary from the issue)

### Releases

- [GLIDE for Redis (Preview)](https://github.com/aws/glide-for-redis/) — New Redis client library from AWS for Node.js and Python. (summary from the issue)
- [strong-soap 4.0](https://github.com/loopbackio/strong-soap) — Full-featured SOAP driver. (summary from the issue)
- [Mongoose 8.1](https://github.com/Automattic/mongoose) — MongoDB object modelling library. (summary from the issue)
- [jsdom 24.0](https://github.com/jsdom/jsdom/releases/tag/24.0.0) — Pure-JS implementation of web standards for Node. (summary from the issue)
- [node-cache-manager 5.4](https://github.com/node-cache-manager/node-cache-manager) — Wraps functions with caches. (summary from the issue)
- [RDB 3.4](https://rdbjs.org/) — ORM for Node and TypeScript. (summary from the issue)
- [GlareDB Node.js bindings](https://glaredb.com/blog/node-bindings-announcement) — Announcement of Node bindings for GlareDB. (summary from the issue)
- [Undici 6.4](https://github.com/nodejs/undici) — Node's HTTP/1.1 client library. (summary from the issue)
- [signpdf 3.2](https://github.com/vbuch/node-signpdf) — Signs PDFs from Node. (summary from the issue)
- [EverShop 1.0](https://evershop.io/) — Node-based ecommerce platform. (summary from the issue)
- [AVA 6.1](https://github.com/avajs/ava/releases/tag/v6.1.0) — Release of the AVA test runner. (summary from the issue)

## Packages and tools

- [TypeSpec](https://github.com/microsoft/typespec) — API description language that generates OpenAPI, clients, servers and docs. · area: web-frameworks
- [Node.js](https://nodejs.org/en/blog/release/v21.6.1) — Runtime; 21.6.1 fixes an Undici WebStreams bug. · area: runtime
- [TensorFlow.js](https://www.npmjs.com/package/@tensorflow/tfjs) — Machine learning library used to train a chess-playing network. · area: ai-llm
- [Bun](https://bun.sh/blog/the-bun-shell) — JavaScript runtime; adds Bun Shell for cross-platform scripting. · area: runtime
- [zx](https://github.com/google/zx) — Google's tool for writing shell scripts in Node, mentioned as a Bun Shell alternative. · area: cli-terminal
- [AdonisJS](https://adonisjs.com/) — Full-stack TypeScript web framework; v6 about to launch. · area: web-frameworks
- [Platformatic](https://blog.platformatic.dev/handling-environment-variables-in-nodejs) — Node platform discussed in the environment variables guide. · area: devops-infra
- [shikiji](https://shikiji.netlify.app/) — ESM syntax highlighter built on TextMate grammars. · area: utilities
- [Wiki.js](https://github.com/Requarks/wiki) — Self-hosted wiki app on Node. · area: utilities
- [knip](https://knip.dev/blog/knip-v4) — Finds unused files, exports and dependencies; v4 is up to 80% faster. · area: build-tooling
- [pa11y](https://github.com/pa11y/pa11y) — Automated accessibility testing. · area: testing
- [GLIDE for Redis](https://github.com/aws/glide-for-redis/) — AWS Redis client for Node and Python; preview. · area: databases-orms
- [strong-soap](https://github.com/loopbackio/strong-soap) — SOAP client and server driver; 4.0 released. · area: http-networking
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.1 released. · area: databases-orms
- [jsdom](https://github.com/jsdom/jsdom/releases/tag/24.0.0) — Web standards in pure JS for Node; 24.0 released. · area: testing
- [cache-manager](https://github.com/node-cache-manager/node-cache-manager) — Function caching with pluggable stores; 5.4 released. · area: databases-orms
- [rdb](https://rdbjs.org/) — ORM for Node and TypeScript; 3.4 released. · area: databases-orms
- [GlareDB](https://glaredb.com/blog/node-bindings-announcement) — SQL database with new Node.js bindings. · area: databases-orms
- [undici](https://github.com/nodejs/undici) — HTTP/1.1 client; 6.4 released. · area: http-networking
- [node-signpdf](https://github.com/vbuch/node-signpdf) — PDF signing; 3.2 released. · area: utilities
- [EverShop](https://evershop.io/) — Node ecommerce platform; 1.0 released. · area: web-frameworks
- [ava](https://github.com/avajs/ava/releases/tag/v6.1.0) — Test runner; 6.1 released. · area: testing

## Worth learning next

- API-first design with TypeSpec or OpenAPI, generating clients and server stubs from one definition.
- Validating environment variables at startup so misconfiguration fails fast.
- Picking crypto primitives correctly in Node: hashing, HMAC, key derivation and authenticated encryption.

## Source

- Issue on the web: https://nodeweekly.com/issues/518
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18d364d11cf66db5)
