---
title: "Node Weekly #475: Single executable apps come to Node core"
source: "Node Weekly"
date: 2023-02-23
topic: nodejs
tags: [node-weekly, nodejs-releases, security-releases, mongodb, typescript]
link: "https://nodeweekly.com/issues/475"
gmail_thread: "1867f243c1ddaef4"
---

## Summary

Node 19.7.0 brings experimental single executable applications, npm 9.5 and the Ada URL parser (up to 87% faster URL parsing), while Node 18.14.2 LTS and a round of security releases for 14, 16, 18 and 19 also ship. Colin Ihrig gives a talk on the state of Node core, Matt Pocock speedruns building and publishing an npm library, and Sandpack 2.0 runs Node in the browser. Tools include Papr 11 for type-safe MongoDB queries, NodeGUI on Qt 6, DOMPurify 3.0 and Bridge Mongo.

## Key takeaways

- Node 19.7.0 can bundle an app into the Node binary as an experimental single executable application; expect binaries over 80 MB.
- The Ada URL parser lands in Node 19.7.0 and makes URL parsing up to 87% faster.
- Security releases shipped for Node 14.21.3, 16.19.1, 18.14.1 and 19.6.1; upgrade all supported lines.
- npm's password reset flow was simplified by GitHub.
- Papr 11 wraps the MongoDB driver with TypeScript types driven by JSON schema validation; Bridge Mongo adds full typing on top of Mongoose.
- NodeGUI 0.58.0 is the first stable release on Qt 6, giving native desktop UIs without a webview.
- DOMPurify 3.0 continues as a fast HTML and SVG sanitizer against XSS.

## Links

- [The State of Node.js Core with Colin Ihrig](https://www.youtube.com/watch?v=OIrGEgMwPvc) — A 30-minute talk from a Node TSC member on where the project is heading and features in the pipeline. (summary from the issue)
- [Node v19.7.0 (Current) Released](https://nodejs.org/en/blog/release/v19.7.0/) — Release that brings npm 9.5.0 and the Ada URL parser for much faster URL handling. (summary from the issue)
- [npm v9.5.0 release](https://github.com/npm/cli/releases/tag/v9.5.0) — The npm version bundled with Node 19.7.0. (summary from the issue)
- [Ada v1.0.0 release](https://github.com/ada-url/ada/releases/tag/v1.0.0) — The URL parser now used by Node. (summary from the issue)
- [Ada speed figures](https://github.com/ada-url/ada/issues/142#issuecomment-1407732727) — Benchmark discussion behind the up-to-87% faster claim. (summary from the issue)
- [Node v18.14.2 (LTS)](https://nodejs.org/en/blog/release/v18.14.2/) — LTS release with npm 9.5 and V8 and Undici updates. (summary from the issue)
- [Node v19.7.0's Single Executable Applications Support](https://nodejs.org/api/single-executable-applications.html) — Docs for the experimental feature that bundles an app with the Node binary into one executable. (summary from the issue)

### In brief

- [February 2023 security releases](https://nodejs.org/en/blog/vulnerability/february-2023-security-releases/) — Details of the security fixes in Node 14.21.3, 16.19.1, 18.14.1 and 19.6.1. (summary from the issue)
- [Node v19.6.1](https://nodejs.org/en/blog/release/v19.6.1/) — The security release for the 19.x line. (summary from the issue)
- [Improved password reset flow for npm](https://github.blog/changelog/2023-02-21-improved-password-reset-flow-for-npm/) — GitHub's changelog entry on a simpler npm password reset. (summary from the issue)
- [Announcing Sandpack 2.0](https://codesandbox.io/blog/announcing-sandpack-2) — CodeSandbox's Sandpack 2.0 adds a fast Node runtime in the browser for live demos and interactive docs. (summary from the issue)
- [Node.js security progress report](https://openjsf.org/node-js/2023/02/21/node-js-security-progress-report-openssf-grant-renewed-for-2023-new-ecosystem-focus/) — The OpenJS Foundation's January report on Node security work, with the OpenSSF grant renewed for 2023. (summary from the issue)

### Videos and articles

- [The NPM Library Creation Speedrun](https://www.youtube.com/watch?v=aKTSC4D1GL8) — Matt Pocock builds, tests in CI and publishes a complete npm package in about 90 minutes. (summary from the issue)
- [Building a Simple CLI Tool with Modern Node.js](https://evertpot.com/node-changelog-cli-tool/) — Evert Pot builds a CLI tool from scratch without boilerplate or frameworks. (summary from the issue)
- [Task Queuing the Easy Way with Node and BullMQ](https://www.makeuseof.com/task-queuing-nodejs-bullmq/) — Timilehin Omolana introduces message queues with BullMQ to keep Node apps responsive. (summary from the issue)

### Code and tools

- [Papr 11.0: Making the World (Type) Safe for MongoDB Queries](https://medium.com/plexlabs/making-the-world-type-safe-for-mongodb-queries-papr-v11-46266bb87594) — Plex explains Papr, a TypeScript wrapper around the MongoDB driver typed from JSON schema validation. (summary from the issue)
- [NodeGUI: Build Native Cross-Platform Desktop Apps with Node.js](https://github.com/nodegui/nodegui) — A desktop framework built on Qt instead of a webview. (summary from the issue)
- [NodeGUI v0.58.0 release](https://github.com/nodegui/nodegui/releases/tag/v0.58.0) — The first stable NodeGUI release on Qt 6. (summary from the issue)
- [DOMPurify 3.0](https://github.com/cure53/DOMPurify) — Cure53's long-running, fast and tolerant XSS sanitizer for HTML and SVG. (summary from the issue)
- [DOMPurify live demo](https://cure53.de/purify) — Try the sanitizer in the browser. (summary from the issue)
- [Bridge Mongo: A Fully-Typed Mongoose ODM](https://mongo.bridge.codes/) — A layer over Mongoose that adds full type safety and autocompletion. (summary from the issue)

### Letting Node play your games

- [A Node Script That Plays 'Hay Day'](https://github.com/samneisewander/haydayautomation) — Sam Neisewander automates the repetitive parts of a mobile farming game with OCR, screenshots and AutoHotKey. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 19.7.0 adds experimental single executable apps and the Ada parser, plus security releases on all lines. · area: runtime
- [npm](https://github.com/npm/cli) — Package manager; 9.5.0 bundled with Node 19.7 and 18.14.2. · area: build-tooling
- [Ada](https://github.com/ada-url/ada) — Fast URL parser now inside Node. · area: runtime
- [Sandpack](https://www.npmjs.com/package/@codesandbox/sandpack-react) — CodeSandbox's in-browser bundler and runtime toolkit; 2.0 adds a Node runtime. · area: frontend-ui
- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-backed task queue used in the tutorial. · area: messaging-queues
- [Papr](https://github.com/plexinc/papr) — Type-safe MongoDB wrapper driven by JSON schema; 11.0 released. · area: databases-orms
- [NodeGUI](https://github.com/nodegui/nodegui) — Native Qt-based desktop apps from Node; 0.58.0 is the first stable Qt 6 release. · area: frontend-ui
- [DOMPurify](https://github.com/cure53/DOMPurify) — HTML and SVG XSS sanitizer; 3.0 released. · area: security
- [Bridge Mongo](https://github.com/bridge-codes/bridge-mongo) — Fully typed ODM on top of Mongoose. · area: databases-orms
- [oclif](https://github.com/oclif/oclif) — Framework for Node CLI apps; 3.7 released. · area: cli-terminal
- [ldapjs](https://github.com/ldapjs/node-ldapjs) — LDAP client and server API; 3.0 released. · area: security
- [ics](https://github.com/adamgibbons/ics) — iCalendar file generator; 3.1 released. · area: utilities
- [Unfurl](https://github.com/jacktuck/unfurl) — Metadata scraper with oEmbed and Open Graph support; 6.2 released. · area: http-networking
- [Article Extractor](https://github.com/extractus/article-extractor) — Extracts article content from a URL; 7.2.9 released. · area: utilities
- [node-chatgpt-api](https://github.com/waylaidwanderer/node-chatgpt-api) — Client for ChatGPT and Bing's GPT chat; 1.20 released. · area: ai-llm
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Promise-based Postgres interface; 11.3 released. · area: databases-orms

## Worth learning next

- Shipping a Node CLI or service as a single executable application, and how it compares with pkg or containers.
- Type-safe data access for MongoDB in TypeScript (Papr, schema-driven types).

## Source

- Issue on the web: https://nodeweekly.com/issues/475
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1867f243c1ddaef4)
