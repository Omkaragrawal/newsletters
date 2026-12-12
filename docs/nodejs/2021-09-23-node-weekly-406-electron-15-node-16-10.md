---
title: "Node Weekly #406: Electron 15.0 and Node v16.10.0"
source: "Node Weekly"
date: 2021-09-23
topic: nodejs
tags: [node-weekly, npm-security, electron, garbage-collection, logging]
link: "https://nodeweekly.com/issues/406"
gmail_thread: "17c133571b0890d3"
---

## Summary

A security researcher explains five remote code execution bugs found in npm that earned $15,000 in bounties, and Electron 15 arrives with a new eight-week release cycle. The issue also revisits Node's garbage collection, notes Node 16.10.0's new per-connection request limit, and lists tools including the Ackee analytics server, HyperExpress and node-pg-migrate.

## Key takeaways

- Five npm RCE bugs earned a researcher $15,000 combined, a reminder that package tooling is attack surface.
- Electron now releases every eight weeks; v15 brings Chromium 94, V8 9.4, Node 16.5.0 and WebCodecs.
- Node 16.10.0 updates npm and Acorn and adds a way to cap requests per connection in the http module.
- Understanding V8's generational garbage collector helps diagnose memory growth in long-running Node processes.
- Pino is a low-overhead logger that plugs into common web frameworks.
- HyperExpress builds an Express-like server on uWebSockets.js; a set of ESLint rules helps migrate CommonJS projects to ESM.

## Links

### Top stories

- [The Story of 5 RCEs Found in npm for $15,000](https://robertchen.cc/blog/2021/09/20/npm-rce) — Robert Chen describes several npm remote code execution flaws and the bounties paid. (summary from the issue)
- [Electron 15.0.0 Released](https://www.electronjs.org/blog/electron-15-0/) — Electron moves to an eight-week cycle; v15 updates to Chromium 94, V8 9.4 and Node 16.5.0 with WebCodecs. (summary from the issue)
- [Node.js Garbage Collection Explained](https://blog.risingstack.com/node-js-at-scale-node-js-garbage-collection/) — RisingStack's updated, illustrated guide to garbage collection and memory management in Node. (summary from the issue)
- [Node v16.10.0 (Current) Released](https://nodejs.org/en/blog/release/v16.10.0/) — Updates npm and Acorn and adds a limit on requests per connection in http. (summary from the issue)
- [How to Implement Logging in a Node App with Pino-Logger](https://css-tricks.com/how-to-implement-logging-in-a-node-js-application-with-pino-logger/) — Walkthrough of the low-overhead Pino logger and its framework integrations. (summary from the issue)
- [Creating a Slack Bot with Serverless Framework](https://medium.com/schibsted-engineering/slack-bot-with-serverless-framework-e96fcdbd83a0) — Building Slack bots on Serverless and wiring them to PagerDuty on-call schedules. (summary from the issue)
- [A Next.js 'New Post' Node Script](https://elijahmanor.com/blog/nextjs-new-post) — A Node script that scaffolds new posts on a Next.js blog. (summary from the issue)
- [Track Twitter Follower Growth Over Time with a Serverless Node API](https://mokkappsdev.medium.com/track-twitter-follower-growth-over-time-using-a-serverless-node-js-api-on-aws-amplify-a72502f024e4) — A serverless Node API on AWS Amplify that records follower counts over time. (summary from the issue)
- [How to Debug Cloudflare Workers with AppSignal](https://blog.appsignal.com/2021/09/15/how-to-debug-cloudflare-workers-with-appsignal.html) — A guide to debugging Cloudflare Workers with AppSignal. (summary from the issue)

### Code and tools

- [Ackee](https://github.com/electerious/Ackee) — Self-hosted, privacy-minded web analytics built on Node. (summary from the issue)
- [nbb](https://github.com/borkdude/nbb) — Ad hoc ClojureScript scripting on Node. (summary from the issue)
- [Typegoose 9.0](https://github.com/typegoose/typegoose) — Define Mongoose models as TypeScript classes. (summary from the issue)
- [ow 0.28.0](https://github.com/sindresorhus/ow) — Fluent function argument validation with readable errors. (summary from the issue)
- [i18n-tools](https://github.com/jy95/i18n-tools) — CLI that converts i18n JSON files to XLSX or CSV and back, and compares them. (summary from the issue)
- [node-pg-migrate 6.0](https://github.com/salsita/node-pg-migrate) — Node-powered migration management for Postgres. (summary from the issue)
- [HyperExpress 3.0](https://github.com/kartikk221/hyper-express) — High-performance Node server built on uWebSockets.js. (summary from the issue)
- [Glob 7.2.0](https://github.com/isaacs/node-glob) — Match files with shell-style patterns. (summary from the issue)
- [ESLint Rules for Migrating Projects from CommonJS to ESM](https://gist.github.com/Jaid/164668c0151ae09d2bc81be78a203dd5) — A set of ESLint rules to guide a CommonJS to ESM migration. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager with five RCE bugs fixed. · area: security
- [electron](https://www.npmjs.com/package/electron) — Desktop app framework; 15.0 and an eight-week cycle. · area: frontend-ui
- [Node.js](https://nodejs.org/) — Runtime; 16.10.0 adds a per-connection request limit. · area: runtime
- [pino](https://www.npmjs.com/package/pino) — Low-overhead logger. · area: observability
- [serverless](https://www.npmjs.com/package/serverless) — Serverless Framework for deploying functions. · area: devops-infra
- [ackee](https://github.com/electerious/Ackee) — Self-hosted web analytics. · area: observability
- [nbb](https://github.com/borkdude/nbb) — ClojureScript scripting on Node. · area: runtime
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — TypeScript Mongoose models; 9.0. · area: databases-orms
- [ow](https://github.com/sindresorhus/ow) — Argument validation; 0.28.0. · area: data-validation
- [i18n-tools](https://github.com/jy95/i18n-tools) — i18n file conversion CLI. · area: cli-terminal
- [node-pg-migrate](https://github.com/salsita/node-pg-migrate) — Postgres migrations; 6.0. · area: databases-orms
- [hyper-express](https://github.com/kartikk221/hyper-express) — uWebSockets.js-based server; 3.0. · area: web-frameworks
- [glob](https://github.com/isaacs/node-glob) — Shell-style file matching; 7.2.0. · area: utilities
- [eslint](https://www.npmjs.com/package/eslint) — Linter, used with rules for CJS to ESM migration. · area: build-tooling

## Worth learning next

- Reading heap snapshots and GC traces to find Node memory leaks.
- Structured logging with Pino and log transport off the main thread.

## Source

- Issue on the web: https://nodeweekly.com/issues/406
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17c133571b0890d3)
