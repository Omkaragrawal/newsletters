---
title: "Node Weekly #494: Simple tests for dark scenarios"
source: "Node Weekly"
date: 2023-07-11
topic: nodejs
tags: [node-weekly, testing, mock-timers, vector-databases, npm-security, worker-threads]
link: "https://nodeweekly.com/issues/494"
gmail_thread: "18945f9d858842c8"
---

## Summary

Node 20.4.0 adds a MockTimers API to the built-in test runner, and a Practica.js post lists the "dark scenarios" that test suites usually miss, such as timeouts, unwanted data mutation and zombie processes. The issue also covers vector databases from Node, TypeScript's official ESM guide, worker threads, an npm-defaults security warning, Deno 1.35's wider npm compatibility, and many driver and tool releases.

## Key takeaways

- Node v20.4.0 adds MockTimers to node:test, letting tests fake setTimeout, setInterval and node:timers so time-based code runs deterministically.
- Worth testing beyond the happy path: slow or timed-out downstream services, code that mutates data it should not touch, and processes that never exit.
- TypeScript's handbook has a maintained page on running TypeScript with ES modules in Node.
- Insecure npm defaults (such as install scripts) can be abused, for example to read macOS keyboard shortcuts.
- Deno 1.35 confirms Astro, Axios, Discord.js, Parcel, Redis and the AWS SDK now work through its npm compatibility layer.
- Releases: MongoDB Node driver 5.7, ArangoDB JS driver 8.4, Fastify 4.19.2, pnpm 8.6.7, fnm 1.35.0, Tinypool 0.7.

## Links

- [Node v20.4.0 Introduces Mock Timers](https://nodejs.org/en/blog/release/v20.4.0) — Release notes for Node 20.4.0, whose headline is a MockTimers API for faking timers in tests (summary from the issue)
- [Testing the Dark Scenarios of Your Node App](https://practica.dev/blog/testing-the-dark-scenarios-of-your-nodejs-application/) — Yoni Goldberg and Raz Luvaton list easily missed tests such as service timeouts, unexpected data mutation and zombie processes (summary from the issue)
- [Getting Started with Vector Databases in Node](https://thecodebarbarian.com/getting-started-with-vector-databases-in-node-js.html) — Valeri Karpov builds a simple topic classifier with Node and the Chroma vector database (summary from the issue)
- [TypeScript and ECMAScript Modules in Node.js](https://www.typescriptlang.org/docs/handbook/esm-node.html) — The official TypeScript handbook page on using ESM in Node projects, kept up to date (summary from the issue)
- [Multithreading with Worker Threads in Node](https://blog.appsignal.com/2023/07/05/multithreading-with-worker-threads-in-nodejs.html) — Camilo Reyes gives a basic introduction to running work on multiple threads (summary from the issue)
- [Using Insecure npm Defaults to Steal macOS Keyboard Shortcuts](https://snyk.io/blog/using-insecure-npm-package-manager-defaults/) — Shows how npm's permissive defaults can be abused to grab macOS keyboard shortcut data (summary from the issue)

### Asides

- [State of npm 2023: The Overview](https://blog.sandworm.dev/state-of-npm-2023-the-overview) — Sandworm looks at npm registry history, package counts and sizes, and the most common keywords (summary from the issue)
- [Deno 1.35](https://deno.com/blog/v1.35) — Deno release with more Node and npm compatibility, confirming that several popular packages now work (summary from the issue)

### Code and tools

- [threads-api](https://github.com/junhoyeo/threads-api) — Unofficial Node client for Meta's Threads, which may not survive long but follows earlier unofficial Instagram libraries (summary from the issue)
- [Spotify unveils a TypeScript SDK for its Web API](https://developer.spotify.com/blog/2023-07-03-typescript-sdk) — Spotify now officially supports a TypeScript SDK for its Web API, with example usage (summary from the issue)
- [Hakk](https://github.com/arthuredelstein/hakk) — A REPL that runs inside your app's context and hot-reloads code as you edit (summary from the issue)
- [Tinypool](https://github.com/tinylibs/tinypool) — Smaller fork of Piscina for worker pools; 0.7 released (summary from the issue)
- [Article Extractor 7.3.0 release](https://github.com/extractus/article-extractor/releases/tag/v7.3.0) — Fetches a page and pulls out its main article, now with AbortSignal support (summary from the issue)
- [ExpressoTS](https://github.com/expressots/expressots) — Lightweight server-side application framework; 1.5 released (summary from the issue)
- [Zip It and Ship It](https://github.com/netlify/zip-it-and-ship-it) — Packages Node Lambda functions for deployment; 9.13 released (summary from the issue)
- [pnpm 8.6.7 release](https://github.com/pnpm/pnpm/releases/tag/v8.6.7) — Patch release of the alternative package manager (summary from the issue)
- [fnm](https://github.com/Schniz/fnm) — Fast Node.js version manager; 1.35.0 released (summary from the issue)
- [MongoDB Node.js driver 5.7.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v5.7.0) — New release of the official MongoDB driver (summary from the issue)
- [ArangoDB JS driver 8.4.0 release](https://github.com/arangodb/arangojs/releases/tag/v8.4.0) — New release of the official ArangoDB driver (summary from the issue)
- [Fastify 4.19.2 release](https://github.com/fastify/fastify/releases/tag/v4.19.2) — Patch release of the Fastify web framework (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.4.0) — Runtime; 20.4.0 adds MockTimers to the test runner. · area: runtime
- [Chroma](https://www.npmjs.com/package/chromadb) — Vector database used for a topic classifier from Node. · area: databases-orms
- [typescript](https://www.npmjs.com/package/typescript) — Typed JavaScript with an official guide to ESM in Node. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager whose insecure defaults can be abused. · area: security
- [Deno](https://deno.com/blog/v1.35) — Alternative runtime; 1.35 widens npm and Node compatibility. · area: runtime
- [threads-api](https://github.com/junhoyeo/threads-api) — Unofficial client for Meta's Threads. · area: http-networking
- [Spotify Web API TypeScript SDK](https://developer.spotify.com/blog/2023-07-03-typescript-sdk) — Official TypeScript SDK for Spotify's Web API. · area: http-networking
- [hakk](https://github.com/arthuredelstein/hakk) — Auto-updating in-context Node REPL. · area: cli-terminal
- [tinypool](https://github.com/tinylibs/tinypool) — Minimal worker-thread pool; 0.7 released. · area: utilities
- [piscina](https://www.npmjs.com/package/piscina) — Worker-thread pool that Tinypool forks. · area: utilities
- [article-extractor](https://github.com/extractus/article-extractor) — Extracts main article content from a URL; 7.3 adds AbortSignal. · area: utilities
- [expressots](https://github.com/expressots/expressots) — Lightweight server framework; 1.5 released. · area: web-frameworks
- [zip-it-and-ship-it](https://github.com/netlify/zip-it-and-ship-it) — Bundles Node functions for Lambda deploys; 9.13 released. · area: devops-infra
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.6.7 released. · area: build-tooling
- [fnm](https://github.com/Schniz/fnm) — Fast Node version manager; 1.35.0 released. · area: devops-infra
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.7 released. · area: databases-orms
- [arangojs](https://github.com/arangodb/arangojs) — Official ArangoDB driver; 8.4 released. · area: databases-orms
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.19.2 patch release. · area: web-frameworks

## Worth learning next

- Rewrite one timer-heavy test using node:test MockTimers.
- Add timeout, mutation and process-exit tests to an existing service's suite.
- Learn the basics of embeddings and vector search for classification tasks.

## Source

- Issue on the web: https://nodeweekly.com/issues/494
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18945f9d858842c8)
