---
title: "Node Weekly #511: AWS Lambda gets a Node 20 LTS runtime"
source: "Node Weekly"
date: 2023-11-21
topic: nodejs
tags: [node-weekly, aws-lambda, typescript, es-modules, serverless, v8]
link: "https://nodeweekly.com/issues/511"
gmail_thread: "18bf29a055188a5e"
---

## Summary

AWS Lambda now offers a Node.js 20 runtime, and the lead item is a three-file setup that gets Node, TypeScript, ts-node and ESM working together. TypeScript 5.3 adds import attributes and better narrowing, Middy v5 goes ESM-only, Vercel adds Node 20 in beta, and Node is getting a `--disable-warning` flag; the issue also covers URL parser performance, V8 string internals and tools such as PDFKit, github-script 7, Release It 17 and H3.

## Key takeaways

- AWS Lambda supports Node.js 20; AWS's guide covers config and behaviour changes when moving from Node 18.
- A known-good package.json and tsconfig.json combination makes Node, TypeScript, ts-node and ESM work together.
- TypeScript 5.3 supports the import attributes proposal, improves narrowing and adds type inlay hints.
- Middy v5 drops CommonJS and is ESM-only.
- Node is gaining `--disable-warning` to silence specific warnings instead of all of them with `--no-warnings`.
- github-script 7.0 runs on Node 20 as GitHub Actions moves its runtime.

## Links

- [A Node + TypeScript + ts-node + ESM experience that works](https://gist.github.com/khalidx/1c670478427cc0691bda00a80208c8cc) — Khalid Zoabi's three-file configuration for running TypeScript as ESM on Node with ts-node (summary from the issue)
- [Announcing TypeScript 5.3](https://devblogs.microsoft.com/typescript/announcing-typescript-5-3/) — TypeScript 5.3 adds import attributes, better narrowing and type inlay hints (summary from the issue)
- [Node.js 20.x runtime now available in AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-20-x-runtime-now-available-in-aws-lambda/) — Pascal Vogel on migrating Lambda functions from Node 18 to 20 (summary from the issue)
- [Middy](https://middy.js.org/) — Lambda middleware engine, now at v5 (summary from the issue)
- [Middy upgrade guide 4 to 5](https://middy.js.org/docs/upgrade/4-5/) — What changes when moving to the ESM-only Middy v5 (summary from the issue)

### In brief

- [Node v21.2.0 (Current)](https://nodejs.org/en/blog/release/v21.2.0) — Release with many small improvements (summary from the issue)
- [PR: --disable-warning option](https://github.com/nodejs/node/pull/50661) — Adds a flag to suppress specific warnings rather than all of them (summary from the issue)
- [Node.js 20 on Vercel](https://vercel.com/changelog/nodejs-20) — Node 20 LTS is available in beta for Vercel builds and Serverless Functions (summary from the issue)
- [N|Solid Copilot release](https://nodesource.com/blog/nsolid-copilot-release) — NodeSource launches an AI assistant inside its N|Solid Node runtime tooling (summary from the issue)
- [Highlights from Git 2.43](https://github.blog/2023-11-20-highlights-from-git-2-43/) — GitHub's tour of new Git 2.43 features (summary from the issue)
- [URL parser performance](https://daniel.haxx.se/blog/2023/11/21/url-parser-performance/) — curl's creator examines the speed claims made for the Ada URL parser used in Node (summary from the issue)
- [Ada URL parser](https://ada-url.github.io/ada/) — The WHATWG-compliant URL parser that Node now uses (summary from the issue)
- [Exploring V8's Strings: Implementation and Optimizations](https://iliazeus.github.io/articles/js-string-optimizations-en/) — Ilia Pozdnyakov's deep technical look at how V8 represents and optimises strings (summary from the issue)
- [How to Use npm Packages Outside of Node](https://neon.tech/blog/using-npm-packages-outside-node) — George MacKerron on using npm packages in serverless platforms, browsers and other runtimes (summary from the issue)
- [How to Optimize MongoDB Performance for Node.js](https://blog.appsignal.com/2023/11/15/how-to-optimize-mongodb-performance-for-nodejs.html) — Rishabh Rawat's tips for faster MongoDB access from Node (summary from the issue)

### Code and tools

- [PDFKit](http://pdfkit.org/) — Long-running PDF generation library for Node and browsers, with a live demo (summary from the issue)
- [github-script](https://github.com/actions/github-script) — Script the GitHub API from Actions workflows in JavaScript; 7.0 adds Node 20 support (summary from the issue)
- [Release It](https://github.com/release-it/release-it) — CLI that automates version bumps, tags, GitHub or GitLab releases and changelogs; 17.0 released (summary from the issue)
- [H3](https://github.com/unjs/h3) — Minimal, portable HTTP framework for many JS platforms with Express middleware compatibility (summary from the issue)
- [H3 v1.9.0 release](https://github.com/unjs/h3/releases/tag/v1.9.0) — Release notes for H3 1.9 (summary from the issue)
- [Linkinator](https://github.com/JustinBeckwith/linkinator) — API and CLI that crawls a site and checks its links; 6.0 released (summary from the issue)
- [dotenv-flow](https://github.com/kerimdzhanov/dotenv-flow) — Fuller environment variable loading than Node's built-in .env support; 4.0 (summary from the issue)
- [Piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.2 released (summary from the issue)
- [MongoDB Node.js driver v6.3.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.3.0) — New release of the official driver (summary from the issue)
- [SQL Formatter](https://github.com/sql-formatter-org/sql-formatter) — Pretty-prints SQL queries; 14.0 released (summary from the issue)
- [pg-mem](https://github.com/oguimbal/pg-mem) — In-memory Postgres emulation for tests; 2.7.2 released (summary from the issue)
- [MQTT.js v5.3.0](https://github.com/mqttjs/MQTT.js/releases/tag/v5.3.0) — MQTT client release for Node and browsers (summary from the issue)
- [OTPAuth](https://github.com/hectorm/otpauth) — HOTP and TOTP one-time password library; 9.2 released (summary from the issue)
- [aws-lambda-fastify](https://github.com/fastify/aws-lambda-fastify) — Run Fastify apps on AWS Lambda; 3.5 released (summary from the issue)

## Packages and tools

- [ts-node](https://www.npmjs.com/package/ts-node) — Runs TypeScript on Node, here with ESM. · area: build-tooling
- [typescript](https://devblogs.microsoft.com/typescript/announcing-typescript-5-3/) — TypeScript 5.3 adds import attributes and better narrowing. · area: build-tooling
- [AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-20-x-runtime-now-available-in-aws-lambda/) — Serverless platform now with a Node 20 runtime. · area: devops-infra
- [@middy/core](https://middy.js.org/) — Lambda middleware engine; v5 is ESM-only. · area: devops-infra
- [Node.js](https://nodejs.org/en/blog/release/v21.2.0) — Runtime; 21.2.0 released, --disable-warning coming. · area: runtime
- [Vercel](https://vercel.com/changelog/nodejs-20) — Hosting platform adding Node 20 in beta. · area: devops-infra
- [N|Solid](https://nodesource.com/blog/nsolid-copilot-release) — NodeSource runtime tooling with an AI copilot. · area: observability
- [ada](https://ada-url.github.io/ada/) — WHATWG URL parser used by Node. · area: runtime
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 6.3 released. · area: databases-orms
- [pdfkit](https://github.com/foliojs/pdfkit) — PDF generation for Node and browsers. · area: utilities
- [actions/github-script](https://github.com/actions/github-script) — GitHub API scripting in Actions; 7.0 released. · area: devops-infra
- [release-it](https://github.com/release-it/release-it) — Release automation CLI; 17.0 released. · area: devops-infra
- [h3](https://github.com/unjs/h3) — Minimal portable HTTP framework; 1.9 released. · area: web-frameworks
- [linkinator](https://github.com/JustinBeckwith/linkinator) — Broken link checker; 6.0 released. · area: testing
- [dotenv-flow](https://github.com/kerimdzhanov/dotenv-flow) — Multi-environment .env loading; 4.0. · area: utilities
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 4.2 released. · area: utilities
- [sql-formatter](https://github.com/sql-formatter-org/sql-formatter) — SQL pretty printer; 14.0 released. · area: databases-orms
- [pg-mem](https://github.com/oguimbal/pg-mem) — In-memory Postgres for tests; 2.7.2 released. · area: testing
- [mqtt](https://github.com/mqttjs/MQTT.js) — MQTT client; 5.3 released. · area: messaging-queues
- [otpauth](https://github.com/hectorm/otpauth) — One-time password library; 9.2 released. · area: security
- [@fastify/aws-lambda](https://github.com/fastify/aws-lambda-fastify) — Fastify on Lambda; 3.5 released. · area: web-frameworks

## Worth learning next

- Upgrade one Lambda function to the Node 20 runtime and check behaviour changes.
- Learn TypeScript 5.3 import attributes for JSON imports in ESM.
- Use pg-mem to speed up database-heavy unit tests.

## Source

- Issue on the web: https://nodeweekly.com/issues/511
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18bf29a055188a5e)
