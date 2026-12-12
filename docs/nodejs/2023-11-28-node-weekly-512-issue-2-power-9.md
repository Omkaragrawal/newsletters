---
title: "Node Weekly #512: Issue 2 to the power of 9"
source: "Node Weekly"
date: 2023-11-28
topic: nodejs
tags: [node-weekly, nodejs-releases, websockets, bun, aws, authentication]
link: "https://nodeweekly.com/issues/512"
gmail_thread: "18c172b7e53f9db4"
---

## Summary

Matteo Collina's Node.js download statistics site shows Node 18 has just overtaken Node 16, and Node 20.10.0 LTS backports several experimental features including ESM detection and a WebSocket client. The issue also covers a minimal WebSocket benchmark of Node versus Bun, Passport 0.7, Hono's faster Node adapter, Lambda scaling 12 times faster, and tools such as aws-lite, Knip 3.2 and sql-template-tag.

## Key takeaways

- Public download data shows Node 18 just passed Node 16 in use, and many people still run old versions.
- Node v20.10.0 LTS adds experimental flags for flipping the module default, automatic ESM detection, a WebSocket client, and a `flush` option for some fs functions.
- Hono is now much faster on Node thanks to a new Node server adapter.
- AWS Lambda functions can scale 12 times faster under high request volume.
- aws-lite is a lighter, faster community alternative to the official AWS SDK for JavaScript.
- Knip finds unused files, dependencies and exports in TypeScript projects; Typegoose 12 supports Mongoose 8.

## Links

- [Node.js Download Statistics](https://nodedownloads.nodeland.dev/) — Matteo Collina's visualisation of public Node download data, showing Node 18 now ahead of Node 16 (summary from the issue)
- [You are not updating Node.js](https://adventures.nodeland.dev/archive/you-are-not-updating-nodejs/) — Matteo's newsletter post digging into what the download data says about upgrades (summary from the issue)
- [Node v20.10.0 (LTS)](https://nodejs.org/en/blog/release/v20.10.0) — LTS update backporting experimental ESM detection, a module-default flag, a WebSocket client and an fs flush option (summary from the issue)
- [A Simple WebSocket Benchmark: Node vs Bun](https://lemire.me/blog/2023/11/25/a-simple-websocket-benchmark-in-javascript-node-js-versus-bun/) — Daniel Lemire compares Node and Bun on a minimal WebSocket exchange (summary from the issue)
- [Passport](http://www.passportjs.org/) — Authentication middleware for Express apps with 500+ strategy packages; 0.7 released (summary from the issue)

### In brief

- [Linux Foundation Node.js training discount](https://training.linuxfoundation.org/cyber-monday-js-2023/) — Discounted official Node.js training and certification for Cyber Monday (summary from the issue)
- [Hono](https://hono.dev/) — Fast, lightweight web framework that runs much faster on Node with its new adapter (summary from the issue)
- [Hono Node.js adapter](https://github.com/honojs/node-server) — The node-server adapter behind Hono's speedup on Node (summary from the issue)
- [Lambda functions now scale 12 times faster](https://aws.amazon.com/blogs/aws/aws-lambda-functions-now-scale-12-times-faster-when-handling-high-volume-requests/) — AWS announces much faster scaling for high-volume Lambda workloads (summary from the issue)

### Code and tools

- [aws-lite](https://aws-lite.org/) — Simpler, faster, community-driven AWS client for Node from Begin (summary from the issue)
- [Knip](https://github.com/webpro/knip) — Finds unused files, dependencies and exports in TypeScript projects; 3.2 released (summary from the issue)
- [Knip v3 write-up](https://knip.dev/blog/knip-v3/) — Post on what changed in Knip 3 on its new homepage (summary from the issue)
- [Neutralinojs 4.15.0 release notes](https://neutralino.js.org/docs/release-notes/framework/#v4150) — Lighter Electron alternative that uses the system browser engine instead of bundling Chromium (summary from the issue)
- [SQL Template Tag](https://github.com/blakeembrey/sql-template-tag) — Tagged template strings for safe SQL statements, now with Oracle support (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — BBC's tool for SQS apps where you only write an async message handler; 8.0 released (summary from the issue)
- [jsdom](https://github.com/jsdom/jsdom) — JavaScript implementation of web standards for Node; 23.0 released (summary from the issue)
- [istextorbinary](https://github.com/bevry/istextorbinary) — Detects whether a filename or buffer is text or binary; 9.2 released (summary from the issue)
- [Typegoose v12.0.0](https://github.com/typegoose/typegoose/releases/tag/v12.0.0) — Define Mongoose 8 models with TypeScript classes (summary from the issue)
- [Secretlint](https://github.com/secretlint/secretlint) — Lint tool that stops you committing credentials; 7.2 released (summary from the issue)
- [node-hid](https://github.com/node-hid/node-hid) — Access USB and Bluetooth HID devices from Node; 2.2 released (summary from the issue)
- [pnpm](https://github.com/pnpm/pnpm) — Fast, disk-efficient package manager; 8.11 released (summary from the issue)
- [np](https://github.com/sindresorhus/np) — A better npm publish; 9.0 released (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.10.0) — Runtime; 20.10.0 LTS adds experimental ESM detection and WebSocket. · area: runtime
- [Bun](https://lemire.me/blog/2023/11/25/a-simple-websocket-benchmark-in-javascript-node-js-versus-bun/) — Runtime benchmarked against Node on WebSockets. · area: runtime
- [passport](https://github.com/jaredhanson/passport) — Authentication middleware; 0.7 released. · area: security
- [hono](https://hono.dev/) — Lightweight web framework, faster on Node. · area: web-frameworks
- [@hono/node-server](https://github.com/honojs/node-server) — Node adapter for Hono. · area: web-frameworks
- [AWS Lambda](https://aws.amazon.com/blogs/aws/aws-lambda-functions-now-scale-12-times-faster-when-handling-high-volume-requests/) — Serverless functions now scaling 12x faster. · area: devops-infra
- [aws-lite](https://aws-lite.org/) — Lightweight AWS client. · area: devops-infra
- [knip](https://github.com/webpro/knip) — Unused code and dependency finder; 3.2 released. · area: build-tooling
- [Neutralinojs](https://neutralino.js.org/docs/release-notes/framework/#v4150) — Lightweight desktop framework; 4.15.0 released. · area: frontend-ui
- [sql-template-tag](https://github.com/blakeembrey/sql-template-tag) — SQL tagged templates, now with Oracle support. · area: databases-orms
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer helper; 8.0 released. · area: messaging-queues
- [jsdom](https://github.com/jsdom/jsdom) — DOM implementation for Node; 23.0 released. · area: testing
- [istextorbinary](https://github.com/bevry/istextorbinary) — Text or binary detection; 9.2 released. · area: utilities
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — TypeScript Mongoose models; 12.0 supports Mongoose 8. · area: databases-orms
- [secretlint](https://github.com/secretlint/secretlint) — Credential leak linter; 7.2 released. · area: security
- [node-hid](https://github.com/node-hid/node-hid) — HID device access; 2.2 released. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.11 released. · area: build-tooling
- [np](https://github.com/sindresorhus/np) — Better npm publish; 9.0 released. · area: build-tooling

## Worth learning next

- Check which Node versions your fleet runs against the public download trends.
- Run Knip on a TypeScript repo and remove dead exports.
- Try Node's experimental WebSocket client in place of the ws package for a simple client.

## Source

- Issue on the web: https://nodeweekly.com/issues/512
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18c172b7e53f9db4)
