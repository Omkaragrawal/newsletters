---
title: "Node Weekly #529: node --run send_newsletter"
source: "Node Weekly"
date: 2024-04-23
topic: nodejs
tags: [node-weekly, streams, task-runner, pnpm, oauth, edge-computing]
link: "https://nodeweekly.com/issues/529"
gmail_thread: "18f0b3ffd488d5ac"
---

## Summary

Matteo Collina gives a 75-minute masterclass on Node streams, and Yagiz Nizipli explains the startup gains of a built-in `node --run` task runner over `npm run`. Vercel moved its v0 service from edge rendering back to Node, Electron 30 shipped, and an ESET SSL change broke HTTPS requests from Node on many machines. Tools include pnpm 9.0, Hexo 7.2, node-pg-migrate 7.0 and more.

## Key takeaways

- `node --run test` can start package.json scripts faster than `npm run test`.
- Vercel moved v0 from edge rendering back to Node.js after edge hosting underperformed expectations.
- Electron 30.0 upgrades to Chromium 124, V8 12.4 and Node 20.11.1.
- ESET's SSL protection produced invalid certificate chains that broke Node HTTPS requests on protected machines.
- pnpm 9.0 drops Node 16 and 17, honours the `packageManager` field in package.json, changes some defaults and moves to lockfile v9.
- Publishing a package that works for both ESM and CommonJS still needs care; Liran Tal gives quick tips.
- node-pg-migrate 7.0 is a big cleanup under a new maintainer.

## Links

- [A Node.js Streams Masterclass](https://www.youtube.com/watch?v=edB964-YYpE) — Matteo Collina's 75-minute live-coded session on Node streams. (summary from the issue)
- [Platformatic events](https://platformatic.dev/events/) — The event series the masterclass belongs to. (summary from the issue)
- [The Perf Gains of Adding a Task Runner to Node.js](https://polar.sh/anonrig/posts/node-js-task-runner) — Yagiz Nizipli on why `node --run` starts scripts faster than npm. (summary from the issue)
- [Node PR #46534](https://github.com/nodejs/node/pull/46534) — The 2023 pull request the task runner builds on. (summary from the issue)
- [Learn OAuth 2.0 by Building Your Own OAuth Client](https://annotate.dev/p/hello-world/learn-oauth-2-0-by-building-your-own-oauth-client-U2HaZNtvQojn4F) — Code-first tutorial that builds an OAuth 2.0 client step by step. (summary from the issue)
- [Annotate](https://annotate.dev/) — The annotated-code tutorial platform used for that tutorial. (summary from the issue)

### In brief

- [Lee Robinson on moving v0 back to Node](https://twitter.com/leeerob/status/1780705942734331983) — Vercel's v0 moved from edge rendering back to Node.js. (summary from the issue)
- [v0](https://v0.dev/) — Vercel's v0 service. (summary from the issue)
- [Electron 30.0](https://www.electronjs.org/blog/electron-30-0) — Upgrades to Chromium 124, V8 12.4 and Node 20.11.1. (summary from the issue)
- [ESET SSL protection breaks Node.js apps](https://forum.eset.com/topic/40702-eset-ssl-protection-produces-an-invalid-certificate-chain-for-nodejs-apps/) — Forum thread on ESET producing invalid certificate chains for Node HTTPS. (summary from the issue)

### Articles

- [Building an npm Package Compatible with ESM and CJS in 2024](https://snyk.io/blog/building-npm-package-compatible-with-esm-and-cjs-2024/) — Liran Tal's tips for dual-format packages. (summary from the issue)
- [Things I Learned from Organizing a Hybrid Unconference](https://joyeecheung.github.io/blog/2024/04/21/things-i-learned-from-organizing-a-hybrid-unconference/) — Joyee Cheung's lessons from running the Node collaboration summit. (summary from the issue)
- [How to Deploy Directus to Render.com](https://blog.jamiin.com/how-to-deploy-directus-to-rendercom) — Guide to deploying the Node-powered Directus API layer. (summary from the issue)
- [Directus](https://github.com/directus/directus) — API and dashboard layer over SQL databases. (summary from the issue)
- [The Event Loop, Web APIs and (Micro)task Queue Visualized](https://www.youtube.com/watch?v=eiC58R16hb8) — Lydia Hallie's visual explanation of the event loop and task queues. (summary from the issue)
- [Containerize Node.js Applications at the Edge on RHEL and Fedora](https://developers.redhat.com/articles/2024/04/16/containerize-nodejs-applications-edge-rhel-and-fedora) — Michael Dawson on containerising Node apps for edge devices. (summary from the issue)
- [A Short Guide to GitHub's Keyboard Shortcuts](https://github.blog/2024-04-19-a-short-guide-to-mastering-keyboard-shortcuts-on-github/) — Handy GitHub keyboard shortcuts. (summary from the issue)

### Code and tools

- [pnpm 9.0](https://github.com/pnpm/pnpm/releases/tag/v9.0.0) — pnpm drops Node 16/17, honours `packageManager`, changes defaults and adopts lockfile v9. (summary from the issue)
- [pnpm](https://pnpm.io/) — pnpm's homepage. (summary from the issue)
- [pnpm workspaces](https://pnpm.io/workspaces) — pnpm's monorepo workspace docs. (summary from the issue)
- [Hexo](https://hexo.io/) — Node static-site blog framework rendering GitHub-Flavored Markdown. (summary from the issue)
- [Jekyll](https://jekyllrb.com/) — The Ruby static site generator Hexo resembles. (summary from the issue)
- [Hexo 7.2.0 released](https://hexo.io/news/2024/04/17/hexo-7-2-0-released/) — A minor release without major features. (summary from the issue)

### Releases

- [node-pg-migrate 7.0](https://github.com/salsita/node-pg-migrate/releases/tag/v7.0.0) — Postgres migration tool, heavily cleaned up by a new maintainer. (summary from the issue)
- [PGlite 0.1.5](https://github.com/electric-sql/pglite) — Postgres in WASM for browsers, Node, Bun and Deno. (summary from the issue)
- [fastest-validator 1.18](https://github.com/icebob/fastest-validator) — Validator library that claims to be the fastest. (summary from the issue)
- [Mercurius 14.1](https://github.com/mercurius-js/mercurius) — GraphQL servers and gateways on Fastify. (summary from the issue)
- [FoalTS 4.3](https://foalts.org/) — Full-featured Node HTTP API framework. (summary from the issue)
- [zx 8.0.2](https://github.com/google/zx) — Google's shell scripting tool. (summary from the issue)
- [thread-stream 2.6](https://github.com/pinojs/thread-stream) — Streams data to a worker thread. (summary from the issue)
- [Slonik 41.0](https://github.com/gajus/slonik/releases/tag/v41.0.0) — Type-safe Postgres client release. (summary from the issue)
- [Soap 1.0.1](https://github.com/vpulim/node-soap) — SOAP client and server. (summary from the issue)
- [Node-SSH 13.2](https://github.com/steelbrain/node-ssh) — Wrapper around ssh2. (summary from the issue)
- [ssh2](https://github.com/mscdex/ssh2) — The SSH2 client and server library node-ssh wraps. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; gaining a built-in node --run task runner. · area: runtime
- [Vercel v0](https://v0.dev/) — Vercel service moved from edge rendering back to Node. · area: devops-infra
- [Electron](https://www.electronjs.org/blog/electron-30-0) — Desktop app framework; 30.0 with Chromium 124, V8 12.4, Node 20.11.1. · area: frontend-ui
- [Directus](https://github.com/directus/directus) — API layer over SQL databases. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.0.0) — Package manager; 9.0 drops Node 16/17 and adopts lockfile v9. · area: build-tooling
- [hexo](https://hexo.io/) — Static blog framework; 7.2 released. · area: frontend-ui
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate/releases/tag/v7.0.0) — Postgres migrations; 7.0 cleanup release. · area: databases-orms
- [PGlite](https://github.com/electric-sql/pglite) — Postgres in WASM; 0.1.5 released. · area: databases-orms
- [fastest-validator](https://github.com/icebob/fastest-validator) — Fast validation library; 1.18 released. · area: data-validation
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL for Fastify; 14.1 released. · area: web-frameworks
- [FoalTS](https://foalts.org/) — HTTP API framework; 4.3 released. · area: web-frameworks
- [zx](https://github.com/google/zx) — Shell scripting with Node; 8.0.2 released. · area: cli-terminal
- [thread-stream](https://github.com/pinojs/thread-stream) — Stream to a worker thread; 2.6 released. · area: observability
- [slonik](https://github.com/gajus/slonik/releases/tag/v41.0.0) — Postgres client; 41.0 released. · area: databases-orms
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 1.0.1 released. · area: http-networking
- [node-ssh](https://github.com/steelbrain/node-ssh) — SSH wrapper; 13.2 released. · area: devops-infra
- [ssh2](https://github.com/mscdex/ssh2) — SSH2 client and server library. · area: devops-infra

## Worth learning next

- Node streams in depth: backpressure, `pipeline()` and async iteration.
- Building an OAuth 2.0 authorization code flow with PKCE from scratch.
- Edge versus regional Node hosting: when latency gains are worth the runtime limits.

## Source

- Issue on the web: https://nodeweekly.com/issues/529
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18f0b3ffd488d5ac)
