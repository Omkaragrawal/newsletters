---
title: "Node Weekly #436: Node's new CLI test runner"
source: "Node Weekly"
date: 2022-05-05
topic: nodejs
tags: [node-weekly, testing, es-modules, nodejs-releases, monorepos]
link: "https://nodeweekly.com/issues/436"
gmail_thread: "180950082ee9a1b8"
---

## Summary

Node 18.1.0 added an initial command-line test runner started with node --test, plus more WebAssembly Web API work. The issue also carries a case for Fastify over Express, Prisma's $40M raise, and a debate among core contributors about how much pain ES modules have caused the npm ecosystem.

## Key takeaways

- node --test (Node 18.1.0) finds and runs test files with the built-in node:test module, no extra dependency needed.
- With Node 12 end of life, every supported Node line now has native ES modules, but core contributors warn the CJS/ESM split still makes much of npm awkward to use.
- Prisma raised $40M with plans to go beyond its Node ORM.
- Lerna's maintenance pause pushed teams to compare other monorepo tools for Node backends.
- pnpm offers a faster, disk-efficient alternative to npm, and ws 8.6 continues as Node's main WebSocket library.
- JSPyBridge lets Node call Python and Python call Node, with objects usable across the bridge.

## Links

- [Node v18.1.0 (Current) Released](https://nodejs.org/en/blog/release/v18.1.0/) — Release adding an initial CLI test runner via node --test and more WebAssembly Web API work. (summary from the issue)
- [The Thing About Fastify](https://hire.jonasgalvez.com.br/2022/may/02/the-thing-about-fastify/) — Jonas Galvez makes the case for Fastify as an alternative to Express. (summary from the issue)
- [Prisma Raises $40M for 'Open Source Platform for Database Languages'](https://techcrunch.com/2022/05/03/prisma-raises-40m-for-its/) — TechCrunch on Prisma's funding and its plans beyond the ORM. (summary from the issue)

### Quick bytes

- [Axel Rauschmayer on Node 12's end of life](https://twitter.com/rauschma/status/1520492289138774018) — Notes that Node 12's EOL retires the last major version without native ES modules. (summary from the issue)
- [James Snell on ES modules (1)](https://twitter.com/jasnell/status/1519896154149773312) — Calls ES modules a giant monkey wrench in the ecosystem. (summary from the issue)
- [James Snell on ES modules (2)](https://twitter.com/jasnell/status/1519896156817354755) — Warns that big parts of npm will be unpleasant to use because of the ESM transition. (summary from the issue)
- [Node v14.19.2 (LTS)](https://nodejs.org/en/blog/release/v14.19.2/) — A new Node 14 LTS release. (summary from the issue)

### Articles

- [Creating and Deploying a Tiny Proxy Server on Vercel in 10 Minutes](https://mmazzarolo.com/blog/2022-02-05-creating-and-deploying-a-proxy-server-in-5-minutes/) — Builds and deploys a small Node proxy on Vercel. (summary from the issue)
- [Lerna Has Gone. Which Monorepo Is Right for a Node.js Backend Now?](https://medium.com/autodesk-tlv/lerna-has-gone-which-monorepo-is-right-for-a-node-js-backend-fc075cad51b0) — Overview of current monorepo tools for Node backends. (summary from the issue)
- [Building a JavaScript Bundler from Scratch](https://cpojer.net/posts/building-a-javascript-bundler) — Christoph Nakazawa walks through writing a bundler, with a livestream version. (summary from the issue)
- [How to Build a Complete Next.js App with Vercel and CockroachDB](https://www.cockroachlabs.com/blog/tutorial-nextjs-vercel-cockroachdb/) — Tutorial building a Next.js app on Vercel backed by CockroachDB. (summary from the issue)
- [How to Install Node.js 18 on Ubuntu 20.04 LTS](https://joshtronic.com/2022/04/24/how-to-install-nodejs-18-on-ubuntu-2004-lts/) — Short guide to installing Node 18 on Ubuntu 20.04. (summary from the issue)

### Code & Tools

- [NodeBB 2.0 Released](https://nodebb.org/blog/nodebb-version-2-0/) — Node forum platform with multiple data stores, real-time notifications and a REST API. (summary from the issue)
- [pdfreader 2.0](https://github.com/adrienjoly/npm-pdfreader) — Extracts text and tables from PDFs with column detection and rule-based parsing. (summary from the issue)
- [resvg-js 2.0](https://github.com/yisibl/resvg-js) — Rust resvg-based SVG renderer that converts SVG to PNG in Node and the browser via WebAssembly. (summary from the issue)
- [JSPyBridge 1.0](https://github.com/extremeheat/JSPyBridge) — Bridge to run Python from Node or Node from Python, with cross-bridge object access. (summary from the issue)
- [Fonoster](https://github.com/fonoster/fonoster) — Open-source platform for programmable voice apps, pitched as a Twilio alternative. (summary from the issue)
- [pnpm](https://github.com/pnpm/pnpm) — Fast, disk-space-efficient package manager. (summary from the issue)
- [ws 8.6](https://github.com/websockets/ws) — Fast, well-tested WebSocket client and server for Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.1.0 adds node --test and 14.19.2 LTS ships. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Web framework pitched as an Express alternative. · area: web-frameworks
- [prisma](https://www.npmjs.com/package/prisma) — ORM whose company raised $40M. · area: databases-orms
- [lerna](https://www.npmjs.com/package/lerna) — Monorepo tool whose maintenance pause prompted the comparison. · area: build-tooling
- [nodebb](https://nodebb.org/blog/nodebb-version-2-0/) — Forum software; 2.0 released. · area: web-frameworks
- [pdfreader](https://github.com/adrienjoly/npm-pdfreader) — PDF text and table parser; 2.0 released. · area: utilities
- [@resvg/resvg-js](https://github.com/yisibl/resvg-js) — SVG renderer; 2.0 released. · area: utilities
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node to Python bridge; 1.0 released. · area: utilities
- [fonoster](https://github.com/fonoster/fonoster) — Programmable voice platform. · area: http-networking
- [pnpm](https://github.com/pnpm/pnpm) — Package manager. · area: build-tooling
- [ws](https://github.com/websockets/ws) — WebSocket client and server; 8.6 released. · area: http-networking

## Worth learning next

- Writing tests with node:test and running them with node --test.
- Shipping dual ESM/CommonJS packages with the exports field.
- pnpm workspaces as a monorepo setup for Node backends.

## Source

- Issue on the web: https://nodeweekly.com/issues/436
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180950082ee9a1b8)
