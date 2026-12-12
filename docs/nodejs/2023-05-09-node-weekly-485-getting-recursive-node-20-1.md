---
title: "Node Weekly #485: Getting recursive with Node 20.1"
source: "Node Weekly"
date: 2023-05-09
topic: nodejs
tags: [node-weekly, nodejs-releases, event-loop, rust, ci-cd]
link: "https://nodeweekly.com/issues/485"
gmail_thread: "18800b653989a696"
---

## Summary

Node 20.1.0 is a fixes release that also gives `fs.readdir` and `fs.opendir` a `recursive` option, which could replace packages like recursive-readdir. A practical guide shows how to avoid blocking the event loop, Next.js 13.4 and Deno KV launch, and GitHub Actions starts forcing actions onto Node 16 from 18 May. Videos cover building Rust addons with Neon and a Twitter-like backend with Express and Prisma, and tools include Handbrake-JS, a serverless Express boilerplate, ultramatter and AutoCannon 7.11.

## Key takeaways

- Node 20.1.0 adds `recursive: true` to `fs.readdir` and `fs.opendir`, so you can walk directory trees without a dependency.
- Keep the event loop free by breaking up long synchronous work and pushing CPU-heavy tasks to worker threads.
- From 18 May 2023 all GitHub Actions run on Node 16 instead of Node 12; check workflows using old actions.
- Dependabot cuts alert noise for npm devDependencies.
- Deno KV is a key-value store available as a cloud service or a local SQLite-backed API.
- Neon and NAPI-RS are the two main routes to Rust-powered Node addons.
- AutoCannon 7.11 is a fast HTTP/1.1 benchmarking tool with pipelining, inspired by wrk.

## Links

- [Node v20.1.0 (Current) Released](https://nodejs.org/en/blog/release/v20.1.0) — Bug fixes, dependency updates and tweaks following the Node 20 launch. (summary from the issue)
- [PR: recursive option for readdir and opendir](https://github.com/nodejs/node/pull/41439) — The pull request adding recursive directory listing to `fs`. (summary from the issue)
- [A Practical Guide to Not Blocking the Event Loop](https://www.bbss.dev/posts/eventloop/) — How to mix synchronous and asynchronous work and use workers without stalling JavaScript's event loop. (summary from the issue)

### In brief

- [Next.js 13.4](https://nextjs.org/blog/next-13-4) — Next.js 13.4 focuses on the app router, filesystem API routes and experimental server actions. (summary from the issue)
- [Deno KV](https://deno.com/blog/kv) — Deno introduces a key-value store usable as a cloud service or a local SQLite-backed API. (summary from the issue)
- [Dependabot relieves alert fatigue from npm devDependencies](https://github.blog/2023-05-02-dependabot-relieves-alert-fatigue-from-npm-devdependencies/) — Changes that reduce noisy Dependabot alerts for npm dev dependencies. (summary from the issue)
- [Mark Erikson on publishing a library in 2023](https://twitter.com/acemarke/status/1652021889307496448) — A thread on the many things to think about when publishing a JavaScript library today. (summary from the issue)
- [GitHub Actions Enforcing Switch from Node 12 to 16](https://github.blog/changelog/2023-05-04-github-actions-all-actions-will-run-on-node16-instead-of-node12/) — From 18 May, all actions run on Node 16 instead of Node 12. (summary from the issue)

### Videos

- [Creating Node Libraries with Rust using Neon: Live](https://www.youtube.com/watch?v=jkC4vik8__k) — Luciano Mammino builds Rust-powered Node addons with Neon live. (summary from the issue)
- [NAPI-RS vs Neon](https://napi.rs/docs/more/neon) — NAPI-RS's comparison page with Neon. (summary from the issue)
- [Building a Twitter-Like Backend: A Step-by-Step Guide](https://www.youtube.com/watch?v=mABcyifdsww) — Vadim Savin's five-hour video building a REST API with Express, Prisma and passwordless email auth. (summary from the issue)

### Code and tools

- [Handbrake-JS 7.0](https://github.com/75lb/handbrake-js) — A Node interface for controlling video encoding and transcoding with Handbrake. (summary from the issue)
- [A Boilerplate and Starter App for Node Serverless Apps](https://github.com/ixartz/Serverless-Boilerplate-Express-TypeScript) — A starter using the Serverless Framework, Express, TypeScript and Prisma. (summary from the issue)
- [ultramatter](https://github.com/natemoo-re/ultramatter) — A dependency-free, under-1KB YAML frontmatter parser. (summary from the issue)
- [Notion-to-MD](https://github.com/souvikinator/notion-to-md) — Converts Notion pages, including many special block types, to Markdown. (summary from the issue)
- [AutoCannon 7.11](https://github.com/mcollina/autocannon) — Matteo Collina's fast HTTP/1.1 benchmarking tool with pipelining support. (summary from the issue)
- [MongoDB Node.js Driver 5.4 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v5.4.0) — New release of the official driver. (summary from the issue)
- [Electron 24.2 release](https://github.com/electron/electron/releases/tag/v24.2.0) — Update to the desktop app framework. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20.1.0 adds recursive readdir and opendir. · area: runtime
- [recursive-readdir](https://www.npmjs.com/package/recursive-readdir) — Recursive directory listing package that Node's new option could replace. · area: utilities
- [Next.js](https://www.npmjs.com/package/next) — React framework; 13.4 stabilises the app router and adds server actions alpha. · area: web-frameworks
- [Deno](https://deno.com/runtime) — Runtime that now offers Deno KV. · area: runtime
- [Neon](https://neon-bindings.com/) — Rust bindings for writing Node addons. · area: build-tooling
- [NAPI-RS](https://napi.rs/) — Framework for pre-compiled Rust Node addons. · area: build-tooling
- [Prisma](https://www.npmjs.com/package/prisma) — ORM used in the Twitter-like backend video. · area: databases-orms
- [handbrake-js](https://github.com/75lb/handbrake-js) — Node wrapper around HandBrake for video transcoding; 7.0 released. · area: utilities
- [HandBrake](https://handbrake.fr/) — The open source video transcoder handbrake-js drives. · area: utilities
- [Serverless Framework](https://www.serverless.com/) — Framework for deploying serverless functions, used by the boilerplate. · area: devops-infra
- [ultramatter](https://github.com/natemoo-re/ultramatter) — Tiny YAML frontmatter parser. · area: utilities
- [notion-to-md](https://github.com/souvikinator/notion-to-md) — Notion pages to Markdown converter. · area: utilities
- [autocannon](https://github.com/mcollina/autocannon) — HTTP/1.1 benchmarking tool; 7.11 released. · area: testing
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action for npm publishing; 2.1 released. · area: devops-infra
- [oclif](https://github.com/oclif/oclif) — Open CLI Framework; 3.9 released. · area: cli-terminal
- [meow](https://github.com/sindresorhus/meow) — Simple CLI app helper; 12.0.1 released. · area: cli-terminal
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.4 released. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.4 released. · area: build-tooling
- [Electron](https://github.com/electron/electron) — Desktop app framework; 24.2 released. · area: frontend-ui
- [node-mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver; 3.3 released. · area: databases-orms

## Worth learning next

- Measuring event loop lag (`perf_hooks.monitorEventLoopDelay`) and moving hot paths to worker threads.
- Load testing Node HTTP services with autocannon and reading latency percentiles.

## Source

- Issue on the web: https://nodeweekly.com/issues/485
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18800b653989a696)
