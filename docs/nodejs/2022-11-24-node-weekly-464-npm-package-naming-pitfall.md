---
title: "Node Weekly #464: An npm package naming pitfall"
source: "Node Weekly"
date: 2022-11-24
topic: nodejs
tags: [node-weekly, aws-lambda, npm, testing, sqlite]
link: "https://nodeweekly.com/issues/464"
gmail_thread: "184aa8f446f089b5"
---

## Summary

Hyperstack debuts as an early Rails-inspired framework for Node, and an AppSignal article lists architecture pitfalls seen in production apps. AWS Lambda gets a Node 18 runtime with AWS SDK v3 bundled, React Flow explains how an npm name too similar to another package caused trouble, and Nx's company raises $8.6m. Tools include better-sqlite3 8.0, tslog 4.0 and express-openapi-validator 5.0, plus an ICYMI list on monorepos, scaling REST APIs and the repository pattern.

## Key takeaways

- AWS Lambda's Node 18 runtime bundles AWS SDK for JavaScript v3 (not v2), so code relying on the bundled v2 SDK must change.
- npm may block or flag package names that look too similar to existing ones, even for the owner; npm support can resolve it.
- Avoid globals, sprawling dependencies and scattered environment variable reads in production Node architecture.
- Organise API tests into unit and integration layers; Jest, Supertest and Chai are a common combination.
- better-sqlite3 8.0 moves to SQLite 3.40.0 and drops Node 10 and 12.
- express-openapi-validator 5.0 validates Express requests and responses against an OpenAPI 3 spec automatically.

## Links

### Top stories

- [Hyperstack](https://hyperstackjs.io/) — A new, early-stage attempt at a full Rails-like web framework for Node. (summary from the issue)
- [AdonisJS](https://adonisjs.com/) — An established full-featured option in the same space. (summary from the issue)
- [Sails](https://sailsjs.com/) — Another established MVC framework for Node. (summary from the issue)
- [Node.js Architecture Pitfalls to Avoid](https://blog.appsignal.com/2022/11/23/nodejs-architecture-pitfalls-to-avoid.html) — Opinionated lessons from production apps on globals, dependencies and environment variables. (summary from the issue)
- [Node.js 18.x Runtime Now Available in AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-18-x-runtime-now-available-in-aws-lambda/) — Node 18 on Lambda, with AWS SDK v3 and ES module resolution via NODE_PATH. (summary from the issue)
- [Node.js 18 LTS on Vercel](https://vercel.com/changelog/node-js-18-lts-is-now-available) — Vercel also adds Node 18. (summary from the issue)
- [Why and how you should use AWS SDK for JavaScript v3 on Node.js 18](https://aws.amazon.com/blogs/developer/why-and-how-you-should-use-aws-sdk-for-javascript-v3-on-node-js-18/) — AWS's guide to moving to SDK v3. (summary from the issue)

### In brief

- [React Flow's npm package name](https://reactflow.dev/blog/reactflow-npm-package-name/) — How a name too similar to another package caused problems for its own owner until npm support resolved it. (summary from the issue)
- [Nx raises $8.6m seed funding](https://techcrunch.com/2022/11/17/with-8-6m-in-seed-funding-nx-wants-to-take-monorepos-mainstream/) — The company behind the Nx monorepo build tool raised seed money. (summary from the issue)

### Articles

- [Producing Native ES Modules on Node.js with TypeScript](https://2ality.com/2021/06/typescript-esm-nodejs.html) — Axel Rauschmayer's 2021 post on emitting native ESM with TypeScript, updated in 2022. (summary from the issue)
- [Writing and Organizing Node API Tests The Right Way](https://larswaechter.dev/blog/nodejs-api-testing/) — An architecture for unit and integration tests of REST APIs using Jest, Supertest and Chai. (summary from the issue)

### Code and tools

- [better-sqlite3 8.0](https://github.com/WiseLibs/better-sqlite3) — Updates to SQLite 3.40.0, drops Node 10 and 12, and includes fixes. (summary from the issue)
- [better-sqlite3 API docs](https://github.com/WiseLibs/better-sqlite3/blob/master/docs/api.md) — The library's API reference. (summary from the issue)
- [SQLite 3.40.0 release notes](https://www.sqlite.org/releaselog/3_40_0.html) — What changed in the bundled SQLite. (summary from the issue)
- [tslog 4.0](https://tslog.js.org/#/) — A fully typed logger for Node and browsers with stack traces and code frames. (summary from the issue)
- [aoi.js 6.0](https://aoi.js.org/) — Builds Discord bots mostly from formatted strings rather than JavaScript. (summary from the issue)
- [aoi.js GitHub repo](https://github.com/AkaruiDevelopment/aoi.js) — Source code for aoi.js. (summary from the issue)
- [express-openapi-validator 5.0](https://github.com/cdimascio/express-openapi-validator) — Middleware that validates Express requests and responses against an OpenAPI 3 spec. (summary from the issue)

### Releases

- [NodeBB 2.6](https://github.com/NodeBB/NodeBB) — Node-based forum software. (summary from the issue)
- [Axios 1.2](https://github.com/axios/axios/releases/tag/v1.2.0) — Promise-based HTTP client. (summary from the issue)
- [resvg-js 2.2](https://github.com/yisibl/resvg-js) — A fast Rust-powered SVG renderer. (summary from the issue)
- [lmdb-js 2.7](https://github.com/kriszyp/lmdb-js) — Wrapper for the LMDB key/value store. (summary from the issue)
- [Typegoose 9.13](https://github.com/typegoose/typegoose) — Defines Mongoose models with TypeScript classes. (summary from the issue)
- [on-change 4.0.2](https://github.com/sindresorhus/on-change) — Watches objects or arrays for changes. (summary from the issue)

### ICYMI

- [Getting started with MongoDB Atlas and Azure Functions using Node.js](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/getting-started-with-mongodb-atlas-and-azure-functions-using/ba-p/3662099) — Microsoft's guide to pairing Atlas with Azure Functions. (summary from the issue)
- [Smoothly turn a monolithic Node.js codebase into a monorepo](https://www.infoq.com/articles/nodejs-monorepo/) — Advice on converting a monolithic Node codebase into a monorepo with minimal risk. (summary from the issue)
- [Best practices for scaling your Node REST APIs](https://www.freecodecamp.org/news/nodejs-api-best-practices-for-scaling/) — Rishabh Rawat covers practices for scaling Node REST APIs. (summary from the issue)
- [Six steps to a Jest, Supertest, TypeScript and Husky test setup](https://javascript.plainenglish.io/complete-node-js-testing-setup-with-jest-supertest-typescript-and-husky-e9d3fa109e1d) — A six-step tutorial for a testing environment. (summary from the issue)
- [The repository pattern with TypeScript and Node](https://blog.logrocket.com/exploring-repository-pattern-typescript-node/) — Explains the repository pattern's benefits and implements it in TypeScript and Node. (summary from the issue)

## Packages and tools

- [Hyperstack](https://hyperstackjs.io/) — Rails-inspired Node web framework, early stage. · area: web-frameworks
- [AdonisJS](https://adonisjs.com/) — Full-featured Node MVC framework. · area: web-frameworks
- [Sails](https://sailsjs.com/) — Node MVC framework. · area: web-frameworks
- [AWS Lambda](https://aws.amazon.com/blogs/compute/node-js-18-x-runtime-now-available-in-aws-lambda/) — Serverless functions; adds a Node 18 runtime. · area: devops-infra
- [AWS SDK for JavaScript v3](https://aws.amazon.com/blogs/developer/why-and-how-you-should-use-aws-sdk-for-javascript-v3-on-node-js-18/) — Modular AWS SDK bundled with the Lambda Node 18 runtime. · area: devops-infra
- [Vercel](https://vercel.com/changelog/node-js-18-lts-is-now-available) — Hosting platform adding Node 18 LTS. · area: devops-infra
- [nx](https://techcrunch.com/2022/11/17/with-8-6m-in-seed-funding-nx-wants-to-take-monorepos-mainstream/) — Monorepo build tool whose company raised $8.6m. · area: build-tooling
- [jest](https://www.npmjs.com/package/jest) — Test framework used for API tests. · area: testing
- [supertest](https://www.npmjs.com/package/supertest) — HTTP assertions for API tests. · area: testing
- [chai](https://www.npmjs.com/package/chai) — Assertion library. · area: testing
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Fast synchronous SQLite3 library; 8.0 moves to SQLite 3.40.0. · area: databases-orms
- [tslog](https://tslog.js.org/#/) — Typed logger; 4.0 released. · area: observability
- [aoi.js](https://github.com/AkaruiDevelopment/aoi.js) — String-based Discord bot builder; 6.0 released. · area: utilities
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — OpenAPI 3 request and response validation for Express; 5.0 released. · area: data-validation
- [nodebb](https://github.com/NodeBB/NodeBB) — Forum software; 2.6 released. · area: web-frameworks
- [axios](https://github.com/axios/axios) — HTTP client; 1.2 released. · area: http-networking
- [@resvg/resvg-js](https://github.com/yisibl/resvg-js) — Rust SVG renderer; 2.2 released. · area: utilities
- [lmdb](https://github.com/kriszyp/lmdb-js) — LMDB store wrapper; 2.7 released. · area: databases-orms
- [@typegoose/typegoose](https://github.com/typegoose/typegoose) — Mongoose models from TypeScript classes; 9.13 released. · area: databases-orms
- [on-change](https://github.com/sindresorhus/on-change) — Object change watcher; 4.0.2 released. · area: utilities

## Worth learning next

- Migrating Lambda functions from AWS SDK v2 to modular v3 clients.
- Contract testing Express APIs against an OpenAPI spec.

## Source

- Issue on the web: https://nodeweekly.com/issues/464
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/184aa8f446f089b5)
