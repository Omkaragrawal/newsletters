---
title: "Node Weekly #484: Running Node.js on the iPad?"
source: "Node Weekly"
date: 2023-05-02
topic: nodejs
tags: [node-weekly, webcontainers, rust, testing, fastify]
link: "https://nodeweekly.com/issues/484"
gmail_thread: "187dd2b2ac11eaf2"
---

## Summary

StackBlitz's WebContainers now run on Safari, iOS and iPadOS, so Node can run inside every major browser engine, and NodeBB 3.0 ships a new theme and push notification improvements. The Rust thread continues with a guide to exposing a Rust library to Node via NAPI-RS, plus a comparison of nvm, Volta and asdf, Vercel's new storage products and Fly.io on JavaScript hosting. Tools include a modernised Inquirer.js, Marked 5.0, Axios 1.4, ssh2 1.12 and patch-package 7.0.

## Key takeaways

- WebContainers now work in Safari and on iOS and iPadOS, so Node-based dev environments can run in any major browser.
- NodeBB 3.0 brings a new default theme, better push notifications and a large cleanup of technical debt.
- nvm, Volta and asdf are the main options for managing Node versions, and the comparison weighs them side by side.
- Vercel added Postgres, a Redis-compatible KV store and blob storage, all backed by third-party providers.
- Mongoose 7.1 adds BigInt support and `createCollections()`.
- patch-package 7.0 lets you keep small fixes to npm dependencies as patch files applied on install.

## Links

- [NodeBB v3.0: The Node-Based Forum System](https://community.nodebb.org/topic/17115/nodebb-v3-0-0-it-s-here) — The major release of the Node forum software, with a new default theme, better push notifications and tech-debt cleanup. (summary from the issue)
- [Now Node.js Can Run on Every Major Browser Engine](https://blog.stackblitz.com/posts/webcontainers-are-now-supported-on-safari/) — StackBlitz explains getting WebContainers working on Safari, iOS and iPadOS and the challenges involved. (summary from the issue)
- [Exposing a Rust Library to Node with NAPI-RS](https://johns.codes/blog/exposing-a-rust-library-to-node-with-napirs) — The author makes the case for Rust over C or C++ for Node addons and shows how with NAPI-RS. (summary from the issue)

### In brief

- [Node.js version managers: nvm, Volta and asdf](https://stateful.com/blog/nodejs-version-managers-nvm-volta-asdf) — A comparison of three popular tools for managing Node versions. (summary from the issue)
- [Vercel Storage](https://vercel.com/blog/vercel-storage) — Vercel adds Postgres, a Redis-compatible key-value store and file storage, provided by third parties behind the scenes. (summary from the issue)
- [Fly.io loves JavaScript](https://fly.io/blog/flydotio-heart-js/) — Fly.io describes its growing support for hosting all kinds of JavaScript apps. (summary from the issue)

### Articles

- [What's New in Mongoose 7.1: BigInt Support and createCollections()](https://thecodebarbarian.com/whats-new-in-mongoose-7-1-bigint-support-createcollections.html) — Valeri Karpov summarises the BigInt support and `createCollections()` added in Mongoose 7.1. (summary from the issue)
- [Getting Started with Fastify for Node.js](https://blog.appsignal.com/2023/04/26/getting-started-with-fastify-for-nodejs.html) — Damilola Olatunji's introduction to building with Fastify. (summary from the issue)
- [Writing Unit Tests in Node.js Using Jest](https://semaphoreci.com/blog/unit-tests-nodejs-jest) — A beginner introduction to unit testing Node code with Jest. (summary from the issue)

### Code and tools

- [Inquirer.js: Common Terminal UI Input Interfaces](https://github.com/SBoudrias/Inquirer.js/discussions/1214) — Announcement of the rewritten Inquirer prompts, now faster and with TypeScript support. (summary from the issue)
- [Marked.js 5.0: A Fast Markdown Parser and Compiler](https://marked.js.org/) — The Markdown parser's 5.0 moves some options into external plugins. (summary from the issue)
- [Marked 5.0.0 release](https://github.com/markedjs/marked/releases/tag/v5.0.0) — Release notes for Marked 5. (summary from the issue)
- [Marked live demo](https://marked.js.org/demo/) — Try Marked in the browser. (summary from the issue)
- [Axios 1.4](https://github.com/axios/axios) — Release of the long-standing promise-based HTTP client for browser and Node. (summary from the issue)
- [Alfaaz: The Fastest Multilingual Word Counter](https://github.com/thecodrr/alfaaz) — A fast word counter that handles CJK text and Arabic and Urdu scripts. (summary from the issue)
- [Multi-Line INI Parser](https://github.com/HeyPuter/multiline-ini) — An INI parser that supports multiline string values. (summary from the issue)
- [ssh2 v1.12](https://github.com/mscdex/ssh2) — A pure JavaScript SSH2 client and server for Node, with many README examples. (summary from the issue)
- [patch-package 7.0](https://github.com/ds300/patch-package) — Make and keep ad hoc fixes to npm dependencies. (summary from the issue)
- [Middy streamify-response docs](https://middy.js.org/docs/intro/streamify-response/) — Middy 4.4's improved support for streamed Lambda responses. (summary from the issue)

## Packages and tools

- [NodeBB](https://github.com/NodeBB/NodeBB) — Node forum software; 3.0 released. · area: web-frameworks
- [@napi-rs/cli](https://www.npmjs.com/package/@napi-rs/cli) — Tooling for exposing Rust libraries to Node. · area: build-tooling
- [Mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; 7.1 adds BigInt and createCollections(). · area: databases-orms
- [Fastify](https://github.com/fastify/fastify) — Fast, low-overhead web framework; 4.17 released. · area: web-frameworks
- [jest](https://www.npmjs.com/package/jest) — Test framework used in the unit testing tutorial. · area: testing
- [Inquirer.js](https://github.com/SBoudrias/Inquirer.js) — Interactive terminal prompts, rewritten with TypeScript support. · area: cli-terminal
- [Marked](https://github.com/markedjs/marked) — Fast Markdown parser and compiler; 5.0 moves options to plugins. · area: utilities
- [Axios](https://github.com/axios/axios) — Promise-based HTTP client; 1.4 released. · area: http-networking
- [Alfaaz](https://github.com/thecodrr/alfaaz) — Fast multilingual word counter. · area: utilities
- [multiline-ini](https://github.com/HeyPuter/multiline-ini) — INI parser with multiline string support. · area: utilities
- [ssh2](https://github.com/mscdex/ssh2) — Pure JS SSH2 client and server; 1.12 released. · area: http-networking
- [patch-package](https://github.com/ds300/patch-package) — Persist fixes to npm dependencies; 7.0 released. · area: build-tooling
- [Middy](https://github.com/middyjs/middy) — Lambda middleware engine; 4.4 improves streamed responses. · area: devops-infra
- [Mercurius](https://github.com/mercurius-js/mercurius) — GraphQL server and gateway for Fastify; 13.0 released. · area: web-frameworks
- [Sharp](https://github.com/lovell/sharp) — High-performance image processing; 0.32.1 released. · area: utilities
- [swagger-markdown](https://github.com/syroegkin/swagger-markdown) — Converts Swagger YAML to Markdown; 2.3 released. · area: utilities
- [easy-soap-request](https://github.com/circa10a/easy-soap-request) — Small helper for making SOAP requests; 5.3 released. · area: http-networking

## Worth learning next

- Building Rust addons with NAPI-RS and shipping prebuilt binaries per platform.
- Pinning Node versions across a team and CI (Volta, `.nvmrc`, `engines`).

## Source

- Issue on the web: https://nodeweekly.com/issues/484
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187dd2b2ac11eaf2)
