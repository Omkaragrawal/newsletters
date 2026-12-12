---
title: "Node Weekly #389: N-API becomes Node-API"
source: "Node Weekly"
date: 2021-05-20
topic: nodejs
tags: [node-weekly, native-addons, nodejs-releases, async-hooks, performance-profiling]
link: "https://nodeweekly.com/issues/389"
gmail_thread: "1798aaafa1568eb8"
---

## Summary

N-API, Node's stable native addon API, is renamed Node-API, Adonis v5 leaves preview with a new site and docs, and Node 16.2.0 is a small fix release. The issue also covers async resources and async hooks, async iterators with Luciano Mammino, asynchronous APIs with DynamoDB Streams, a NodeSource maintainer guide, AWS Lambda dropping Node 10, and tools such as Clinic.js 9, Prettier 2.3 and create-node-cli.

## Key takeaways

- N-API is now called Node-API; the API itself is unchanged.
- AWS Lambda ends Node 10 support in August, so move functions to Node 14 or later.
- Adonis v5 is stable with easier social auth and asset handling; v4 is now legacy.
- async_hooks track an async resource through init, before, after and destroy, which underpins context propagation.
- DynamoDB Streams plus Lambda let an API respond fast and finish work asynchronously.
- Clinic.js 9 profiles Node apps and suggests fixes; Prettier 2.3 adds Handlebars formatting.

## Links

- [Adonis v5 Now Out of Preview plus a New Site and Docs](https://docs.adonisjs.com/releases/out-of-preview) — Adonis v5 leaves preview with easier social authentication and better asset management, making v4 legacy (summary from the issue)
- [Node v16.2.0 (Current) Released](https://nodejs.org/en/blog/release/v16.2.0/) — A small release of fixes and tweaks, including setting `process.env.TZ` on Windows (summary from the issue)
- [PR: process.env.TZ on Windows](https://github.com/nodejs/node/pull/38642) — The change that lets setting `process.env.TZ` take effect on Windows (summary from the issue)

### Node.js

- [On Renaming N-API to Node-API](https://nodejs.medium.com/renaming-n-api-to-node-api-27aa8ca30ed8) — Explains renaming N-API to Node-API to avoid possible offense over its pronunciation (summary from the issue)
- [Boilerplate seller AMA on Indie Hackers](https://www.indiehackers.com/post/i-increased-my-prices-800-and-made-100k-in-revenue-ama-9ddfb4ee05) — A seller of Node.js boilerplate apps explains how the business works after raising prices (summary from the issue)
- [AWS Lambda Node 10 vs 14](https://dashbird.io/blog/aws-lambda-nodejs-10-vs-14/) — With Lambda dropping Node 10 in August, Dashbird lays out the benefits of moving to Node 14+ (summary from the issue)

### Learning

- [Understanding Async Resources with Async Hooks](https://blog.insiderattack.net/understanding-async-resources-with-async-hooks-3416de574f30) — Deepal Jayasekara explains the lifecycle of an async resource using `async_hooks` (summary from the issue)
- [Learn About Async Iterators with Luciano Mammino](https://www.youtube.com/watch?v=l2CA9FtW1Pw) — A video on async iterators with the co-author of Node.js Design Patterns (summary from the issue)
- [Asynchronous APIs with DynamoDB Streams](https://solegaonkar.medium.com/asynchronous-api-with-dynamodb-streams-4117776f2fa4) — Uses API Gateway, DynamoDB Streams and Lambda to return API responses faster (summary from the issue)
- [Building Serverless Workflows in Pipedream](https://www.youtube.com/watch?v=iizTlpEi4Z8) — Raymond Camden chains steps into Pipedream workflows triggered by HTTP, schedules and more (summary from the issue)

### Bleeding Code

- [The Advanced Setup of Node-RED in Easy Steps](https://www.youtube.com/watch?v=Xm35Xk5mnwg) — A video on customizing Node-RED for advanced use cases (summary from the issue)
- [Node-RED advanced setup follow-up](https://www.youtube.com/watch?v=ZXzdzJ9ZYKQ) — The follow-up video in the Node-RED series (summary from the issue)
- [The Node.js Application Maintainer Guide](https://nodesource.com/blog/the-Node.js-application-maintainer-guide) — NodeSource's best practices for maintaining a Node app: dependencies, versioning and architecture (summary from the issue)

### Code and tools

- [create-node-cli 1.6.0: CLI to Create New Node CLI Apps](https://github.com/ahmadawais/create-node-cli) — Generates boilerplate for new Node CLIs, in the spirit of Create React App (summary from the issue)
- [Clinic.js: An Open Source Node.js Performance Profiling Suite](https://clinicjs.org/) — Probes Node apps, collects metrics and gives recommendations (summary from the issue)
- [Clinic.js v9.0.0 release](https://github.com/clinicjs/node-clinic/releases/tag/v9.0.0) — Release notes for Clinic.js 9 (summary from the issue)
- [Prettier 2.3: The Opinionated Code Formatter](https://prettier.io/blog/2021/05/09/2.3.0.html) — Prettier 2.3 adds official support for formatting Handlebars templates (summary from the issue)
- [node-dns: A DNS Server and Client Implementation](https://github.com/song940/node-dns) — A pure JavaScript DNS server and client with no dependencies (summary from the issue)
- [tinyws: Tiny WebSocket Middleware for Node](https://github.com/talentlessguy/tinyws) — A small WebSocket middleware for Node servers (summary from the issue)
- [geoyaml: Write or Parse GeoJSON as YAML](https://github.com/louh/geoyaml) — Writes and parses GeoJSON in YAML form (summary from the issue)

### Other updated packages

- [WebdriverIO 7.6.0](https://github.com/webdriverio/webdriverio) — Release of the browser and mobile automation framework (summary from the issue)
- [zx 1.8.0](https://github.com/google/zx) — Release of the tool for writing scripts with Node (summary from the issue)
- [lowdb 2.0.0](https://github.com/typicode/lowdb/releases/tag/v2.0.0) — A tiny local JSON database for small projects (summary from the issue)
- [amqp.node 0.8.0](https://github.com/squaremo/amqp.node) — Release of the AMQP 0-9-1 client for Node (summary from the issue)
- [Jering.Javascript.NodeJS 6.0](https://github.com/JeringTech/Javascript.NodeJS) — A library for invoking Node-based JavaScript from C# (summary from the issue)
- [better-sqlite3 7.4.0](https://github.com/JoshuaWise/better-sqlite3) — Release of the fast, simple SQLite 3 library (summary from the issue)

## Packages and tools

- [@adonisjs/core](https://docs.adonisjs.com/releases/out-of-preview) — Full-featured Node web framework; v5 out of preview. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 16.2.0 fix release, N-API renamed Node-API. · area: runtime
- [Gravity](https://usegravity.app/) — Commercial Node.js SaaS boilerplate discussed in the Indie Hackers post. · area: web-frameworks
- [create-node-cli](https://github.com/ahmadawais/create-node-cli) — Scaffold new Node CLIs; 1.6.0. · area: cli-terminal
- [Clinic.js](https://clinicjs.org/) — Node performance profiling suite; 9.0.0. · area: observability
- [prettier](https://prettier.io/blog/2021/05/09/2.3.0.html) — Code formatter; 2.3 adds Handlebars. · area: build-tooling
- [node-dns](https://github.com/song940/node-dns) — Pure JS DNS server and client. · area: http-networking
- [tinyws](https://github.com/talentlessguy/tinyws) — Tiny WebSocket middleware. · area: http-networking
- [geoyaml](https://github.com/louh/geoyaml) — GeoJSON as YAML. · area: utilities
- [webdriverio](https://github.com/webdriverio/webdriverio) — Automation test framework; 7.6.0. · area: testing
- [zx](https://github.com/google/zx) — Shell scripting in Node; 1.8.0. · area: cli-terminal
- [lowdb](https://github.com/typicode/lowdb/releases/tag/v2.0.0) — Tiny local JSON database; 2.0.0. · area: databases-orms
- [amqplib](https://github.com/squaremo/amqp.node) — AMQP 0-9-1 client (amqp.node); 0.8.0. · area: messaging-queues
- [Jering.Javascript.NodeJS](https://github.com/JeringTech/Javascript.NodeJS) — Invoke Node JavaScript from C#; 6.0. · area: runtime
- [better-sqlite3](https://github.com/JoshuaWise/better-sqlite3) — Fast SQLite 3 library; 7.4.0. · area: databases-orms

## Worth learning next

- AsyncLocalStorage on top of async_hooks for request-scoped context such as trace IDs.
- Profile a slow Node endpoint with Clinic.js Doctor and Flame.
- Asynchronous request processing with DynamoDB Streams or SQS behind API Gateway.

## Source

- Issue on the web: https://nodeweekly.com/issues/389
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1798aaafa1568eb8)
