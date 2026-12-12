---
title: "Node Weekly #526: Node gets a redesign (and a documentary)"
source: "Node Weekly"
date: 2024-03-26
topic: nodejs
tags: [node-weekly, nodejs-website, npm, corepack, postgres, performance]
link: "https://nodeweekly.com/issues/526"
gmail_thread: "18e7b301bb856178"
---

## Summary

The Node.js website got a full redesign, and Honeypot released its hour-long documentary on Node's early years. Node's TSC confirmed it has no plan to remove npm from the distribution, while former npm team members announced a new package management effort (vlt). Other items cover `import.meta.dirname`, a micro HTMX SSR framework on Fastify, JavaScript optimisation pitfalls, cutting test time by leaving Jest, and Slonik v38.

## Key takeaways

- npm stays bundled with Node; whether to enable Corepack by default is still being discussed.
- Darcy Clarke, Ruy Adorno and Isaac Schlueter (npm's creator) teamed up to build new package management tooling under vlt.
- ES modules can use `import.meta.dirname` and `import.meta.filename` since Node 20.11.0 instead of `__dirname` and `__filename`.
- One team cut test run time by more than 90% by migrating away from Jest.
- PGMQ is a message queue built on Postgres, and pgmq-js is a Node client for it.
- Slonik v38 is a strictly typed Postgres client with logging and safeguards against unsafe queries.

## Links

- [Diving into the Node.js Website Redesign](https://nodejs.org/en/blog/announcements/diving-into-the-nodejs-website-redesign) — Brian Muenzenmeyer on rebuilding the official Node site. (summary from the issue)
- [Node.js: The Documentary (An Origin Story)](https://www.youtube.com/watch?v=LB8KwiiUGy0) — Honeypot's hour-long documentary on Node's history from 2009 to 2015. (summary from the issue)
- [Ruby on Rails documentary](https://www.youtube.com/watch?v=HDKUEXBF3B4) — Honeypot's earlier documentary on Rails. (summary from the issue)
- [Node.js TSC Confirms: No Intention to Remove npm from Distribution](https://socket.dev/blog/node-js-tsc-confirms-no-intention-to-remove-npm-from-distribution) — The TSC agrees npm stays in Node while the Corepack question continues. (summary from the issue)
- [Corepack docs](https://nodejs.org/api/corepack.html) — Node's Corepack documentation. (summary from the issue)

### In brief

- [The vlt team](https://blog.vlt.sh/blog/the-team) — Former npm client team members and npm's creator announce new JavaScript package tooling. (summary from the issue)
- [Optimizing Math.hypot in V8](https://blog.seokho.dev/development/2024/03/18/V8-optimize-MathHypot.html) — Seokho Song walks through speeding up a single V8 method. (summary from the issue)
- [Three cool (to me) Node.js features](https://www.raymondcamden.com/2024/03/20/three-cool-to-me-nodejs-features) — Raymond Camden shares three Node features he likes. (summary from the issue)

### Articles

- [__dirname is Back in Node with ES Modules](https://www.sonarsource.com/blog/dirname-node-js-es-modules/) — How to use `import.meta.dirname` and `import.meta.filename` in ESM. (summary from the issue)
- [Node v20.11.0](https://nodejs.org/en/blog/release/v20.11.0) — The LTS release that added those properties. (summary from the issue)
- [Building a Micro HTMX SSR Framework](https://blog.platformatic.dev/building-a-micro-htmx-ssr-framework) — Matteo Collina builds an SSR stack on Fastify, Vite and HTMX. (summary from the issue)
- [Optimizing JavaScript for Fun and for Profit](https://romgrk.com/posts/optimizing-javascript) — Rom Grk shows common JavaScript performance pitfalls with examples. (summary from the issue)
- [Migrating Away from Jest and Achieving a 90%+ Reduction in Running Time](https://patrickrbc.com/2024/03/16/jest-slow-tests) — A team's move off Jest and the big drop in test time. (summary from the issue)

### Code and tools

- [Slonik v38](https://github.com/gajus/slonik) — Battle-tested Postgres client with strict types, detailed logging and unsafe-query guards. (summary from the issue)
- [Node SQL Parser 5.0](https://github.com/taozhi8833998/node-sql-parser) — Converts SQL to ASTs and back so queries can be changed in code. (summary from the issue)
- [Phin 4.0](https://github.com/ethanent/phin) — Small, dependency-free HTTP client. (summary from the issue)
- [pgmq-js](https://github.com/Muhammad-Magdi/pgmq-js) — Node client for the PGMQ Postgres message queue. (summary from the issue)
- [Introducing PGMQ](https://tembo.io/blog/introducing-pgmq) — Introduction to the message queue built on Postgres. (summary from the issue)

### Releases

- [Neutralinojs 5.1](https://neutralino.js.org/docs/release-notes/framework/#v510) — Desktop app framework with a better clipboard API and window transparency. (summary from the issue)
- [npm-publish 3.1](https://github.com/JS-DevTools/npm-publish) — GitHub Action for publishing to npm. (summary from the issue)
- [node-simctl 7.4](https://github.com/appium/node-simctl) — Node wrapper for Apple's simctl to control the iOS Simulator. (summary from the issue)
- [HyperExpress 6.15](https://github.com/kartikk221/hyper-express) — Fast HTTP and WebSocket server. (summary from the issue)
- [node-telnet-client 2.2](https://github.com/mkozjak/node-telnet-client) — Simple telnet client. (summary from the issue)
- [node-gyp 10.1](https://github.com/nodejs/node-gyp) — Build tool for native addons. (summary from the issue)
- [dnt 0.41](https://github.com/denoland/dnt/releases/tag/0.41.0) — Converts Deno code to npm packages. (summary from the issue)
- [pdfkit 0.15](https://pdfkit.org/) — PDF generation library. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager; stays bundled with Node per the TSC. · area: build-tooling
- [Corepack](https://nodejs.org/api/corepack.html) — Package manager shim, default enablement still debated. · area: build-tooling
- [vlt](https://blog.vlt.sh/blog/the-team) — New package management tooling from former npm maintainers. · area: build-tooling
- [fastify](https://www.npmjs.com/package/fastify) — Web framework used with Vite and HTMX for SSR. · area: web-frameworks
- [htmx](https://www.npmjs.com/package/htmx.org) — HTML-driven interactivity library used in the SSR framework post. · area: frontend-ui
- [jest](https://www.npmjs.com/package/jest) — Test runner a team migrated away from for speed. · area: testing
- [slonik](https://github.com/gajus/slonik) — Type-safe Postgres client; v38 released. · area: databases-orms
- [node-sql-parser](https://github.com/taozhi8833998/node-sql-parser) — SQL to AST parser; 5.0 released. · area: databases-orms
- [phin](https://github.com/ethanent/phin) — Dependency-free HTTP client; 4.0 released. · area: http-networking
- [pgmq-js](https://github.com/Muhammad-Magdi/pgmq-js) — Client for the PGMQ Postgres message queue. · area: messaging-queues
- [Neutralinojs](https://neutralino.js.org/docs/release-notes/framework/#v510) — Lightweight desktop app framework; 5.1 released. · area: frontend-ui
- [npm-publish](https://github.com/JS-DevTools/npm-publish) — GitHub Action to publish npm packages; 3.1 released. · area: devops-infra
- [node-simctl](https://github.com/appium/node-simctl) — iOS Simulator control; 7.4 released. · area: testing
- [hyper-express](https://github.com/kartikk221/hyper-express) — Fast HTTP and WebSocket server; 6.15 released. · area: web-frameworks
- [telnet-client](https://github.com/mkozjak/node-telnet-client) — Telnet client; 2.2 released. · area: http-networking
- [node-gyp](https://github.com/nodejs/node-gyp) — Native addon build tool; 10.1 released. · area: build-tooling
- [dnt](https://github.com/denoland/dnt/releases/tag/0.41.0) — Deno-to-npm build tool; 0.41 released. · area: build-tooling
- [pdfkit](https://pdfkit.org/) — PDF generation; 0.15 released. · area: utilities

## Worth learning next

- Using Postgres as a job or message queue (PGMQ, SKIP LOCKED patterns) before adding a broker.
- Finding why a Jest suite is slow and when switching runners pays off.
- Common V8 performance pitfalls: hidden classes, megamorphic calls and allocation pressure.

## Source

- Issue on the web: https://nodeweekly.com/issues/526
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18e7b301bb856178)
