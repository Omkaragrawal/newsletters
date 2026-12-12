---
title: "Node Weekly #390: Imagine Node running in the browser.."
source: "Node Weekly"
date: 2021-05-27
topic: nodejs
tags: [node-weekly, webassembly, http-performance, supply-chain-security, typescript]
link: "https://nodeweekly.com/issues/390"
gmail_thread: "179ae0b650d5e25e"
---

## Summary

StackBlitz introduces WebContainers, a WebAssembly-based environment that runs Node.js natively inside Chromium browsers, and Vendure reaches 1.0 as a TypeScript-first e-commerce framework. Quick bits debate whether Node's core HTTP server is getting slower, note that Express 4.17.1 is two years old while Fastify and Koa gain ground, and report that Snyk is taking over the Node ecosystem vulnerability disclosure program; tools include ts-node 10, milliparsec and node-notifier 10.

## Key takeaways

- WebContainers boot Node.js in the browser via WebAssembly, working only in Chromium-based browsers at launch.
- Benchmarks suggested Node's HTTP server slows a little each release; Matteo Collina's answer was that the changes bought security and robustness.
- Express had not shipped a release in two years (4.17.1) while Express 5 work dragged on, and many developers were picking Fastify or Koa.
- Node.js wound down its ecosystem vulnerability reporting program and Snyk took over the backlog; reporting bugs in Node itself is unchanged.
- Snyk also found supply chain vulnerabilities in popular VS Code extensions.
- ts-node 10 runs TypeScript directly in Node and provides a TypeScript REPL.

## Links

- [How To Create Your First Flow in Node-RED](https://www.youtube.com/watch?v=cVWVr_T7kQ0) — An hour-long introduction to Node-RED, the browser-based flow programming tool built on Node (summary from the issue)
- [Introducing WebContainers: Running Node.js Natively in the Browser](https://blog.stackblitz.com/posts/introducing-webcontainers/) — StackBlitz's WebAssembly-based environment that boots fast and runs Node in Chromium browsers (summary from the issue)
- [Vendure v1.0: An Open Source, Node.js E-commerce Framework](https://www.vendure.io/blog/2021/05/announcing-vendure-v1.0/) — The TypeScript-first commerce framework reaches 1.0 after three years, with extensive docs (summary from the issue)

### Quick bits

- [Report that Node's HTTP server is getting slower](https://twitter.com/lukeed05/status/1396307201606651913) — A developer's benchmarks showing the core HTTP server slowing with each release (summary from the issue)
- [Matteo Collina's reply on HTTP performance](https://twitter.com/matteocollina/status/1396406558121209861) — The response that the changes improved security and robustness (summary from the issue)
- [The 2021 Developer Survey Is Now Open](https://stackoverflow.blog/2021/05/25/the-2021-developer-survey-is-now-open/) — Stack Overflow opens its annual developer survey (summary from the issue)
- [Express 4.17.1 release](https://github.com/expressjs/express/releases/tag/4.17.1) — The last Express release, two years old at the time (summary from the issue)
- [Express 5.0 History](https://github.com/expressjs/express/blob/5.0/History.md) — Changelog for the long-running Express 5 work (summary from the issue)
- [Vulnerable VS Code Extensions in the Marketplace](https://snyk.io/blog/vulnerable-vc-code-extensions-marketplace/) — Snyk reports supply chain security flaws in VS Code extensions (summary from the issue)
- [Snyk to Take On Responsibility for Node Ecosystem Vulnerability Disclosure Program](https://snyk.io/blog/snyk-takes-on-node-js-ecosystem-vulnerability-disclosure-program/) — Snyk takes over ecosystem vulnerability disclosure and its backlog from the Node project (summary from the issue)
- [Node.js Ecosystem Vulnerability Reporting Program Winding Down](https://nodejs.medium.com/node-js-ecosystem-vulnerability-reporting-program-winding-down-591d9a8cd2c7) — The Node project's announcement ending its ecosystem reporting program (summary from the issue)
- [Node.js SECURITY.md](https://github.com/nodejs/node/blob/master/SECURITY.md) — How to report vulnerabilities in Node itself, which stays the same (summary from the issue)

### Tutorials and stories

- [How to Add Login to a Node App with Cloudflare Argo Tunnels](https://mydigitalmark.com/add-login-to-nodejs-with-cloudflare-argo-tunnels/) — Phil Wonski adds a login layer to a Node app using Cloudflare Argo Tunnels (summary from the issue)

### Code and tools

- [ts-node 10.0: TypeScript Execution and REPL for Node](https://typestrong.org/ts-node/) — Runs TypeScript directly in Node and offers a TypeScript REPL (summary from the issue)
- [milliparsec: A Small, Dependency Free Body Parsing Library](https://github.com/talentlessguy/milliparsec) — A tiny body parser with no dependencies, also ported to Deno (summary from the issue)
- [node-notifier 10.0: Cross Platform Native Notifications from Node](https://github.com/mikaelbr/node-notifier) — Sends native desktop notifications on macOS, Linux and Windows (summary from the issue)

### Other updated packages

- [Verdaccio 5.1](https://github.com/verdaccio/verdaccio) — A lightweight private npm proxy registry (summary from the issue)
- [fdir 5.1](https://github.com/thecodrr/fdir) — A high-performance directory crawler and globbing library (summary from the issue)
- [Async Redis 2.0](https://github.com/moaxaca/async-redis) — An async-first wrapper over node_redis (summary from the issue)
- [Zapatos 3.6.0](https://jawj.github.io/zapatos/) — A zero-abstraction Postgres library for TypeScript (summary from the issue)

## Packages and tools

- [Node-RED](https://www.npmjs.com/package/node-red) — Browser-based flow programming on Node. · area: utilities
- [WebContainers](https://blog.stackblitz.com/posts/introducing-webcontainers/) — StackBlitz's in-browser Node runtime built on WebAssembly. · area: runtime
- [Vendure](https://www.vendure.io/blog/2021/05/announcing-vendure-v1.0/) — TypeScript e-commerce framework; v1.0. · area: web-frameworks
- [express](https://github.com/expressjs/express/releases/tag/4.17.1) — Web framework; 4.17.1 still the latest, Express 5 in progress. · area: web-frameworks
- [fastify](https://www.fastify.io/) — Web framework gaining adoption as an Express alternative. · area: web-frameworks
- [koa](https://koajs.com/) — Web framework gaining adoption as an Express alternative. · area: web-frameworks
- [ts-node](https://github.com/TypeStrong/ts-node) — TypeScript execution and REPL; 10.0. · area: build-tooling
- [milliparsec](https://github.com/talentlessguy/milliparsec) — Tiny dependency-free body parser. · area: http-networking
- [node-notifier](https://github.com/mikaelbr/node-notifier) — Native desktop notifications; 10.0. · area: utilities
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private npm proxy registry; 5.1. · area: build-tooling
- [fdir](https://github.com/thecodrr/fdir) — Fast directory crawler; 5.1. · area: utilities
- [async-redis](https://github.com/moaxaca/async-redis) — Async wrapper for node_redis; 2.0. · area: databases-orms
- [zapatos](https://jawj.github.io/zapatos/) — Zero-abstraction Postgres for TypeScript; 3.6.0. · area: databases-orms

## Worth learning next

- Benchmark your own HTTP stack across Node versions with autocannon before upgrading.
- Running a private registry with Verdaccio to cache and gate npm packages.
- Type-safe SQL for Postgres in TypeScript with Zapatos versus an ORM.

## Source

- Issue on the web: https://nodeweekly.com/issues/390
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/179ae0b650d5e25e)
