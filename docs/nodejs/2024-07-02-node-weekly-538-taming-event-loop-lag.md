---
title: "Node Weekly #538: Taming event loop lag"
source: "Node Weekly"
date: 2024-07-02
topic: nodejs
tags: [node-weekly, event-loop, performance, security-releases, profiling]
link: "https://nodeweekly.com/issues/538"
gmail_thread: "190741f3b49c3408"
---

## Summary

Trigger.dev explains how nested loops caused event loop lag in their Node service and how they fixed it, and Node announced security releases for the 22.x, 20.x and 18.x lines covering five vulnerabilities. The rest of the issue covers profiling Node apps, validating input in Express, deploying Lambda functions with the Serverless Framework and publishing dual CommonJS/ESM TypeScript packages, plus tool releases such as SquirrellyJS 9 and fast-json-stringify 6.

## Key takeaways

- Event loop lag often comes from hidden synchronous work such as nested loops over large collections; measure it and break up or offload the work.
- Node planned security releases on July 2, 2024 for 22.x, 20.x and 18.x, fixing five vulnerabilities.
- Profiling with a sample project shows several ways (built-in profiler, inspector, flame graphs) to find hot paths in a Node app.
- express-validator is a simple way to add request validation to an Express backend.
- Publishing a TypeScript package for both CommonJS and ESM needs separate builds and an `exports` map.
- fast-json-stringify 6.0 claims about 2x the speed of `JSON.stringify()` for small payloads, with the advantage shrinking as payloads grow.

## Links

- [How We Tamed Node.js Event Loop Lag: A Deepdive](https://trigger.dev/blog/event-loop-lag) — Trigger.dev traces event loop lag in their app to nested loops and walks through how they fixed it. (summary from the issue)
- [Node's July 2, 2024 Security Releases](https://nodejs.org/en/blog/vulnerability/july-2024-security-releases) — Advance notice of new 22.x, 20.x and 18.x releases fixing five security vulnerabilities. (summary from the issue)
- [Profiling Node.js Applications](https://betterstack.com/community/guides/scaling-nodejs/profiling-nodejs-applications/) — A tutorial with a sample project showing several ways to profile a Node app to find performance problems. (summary from the issue)
- [How to Perform Data Validation in Node](https://blog.appsignal.com/2024/06/19/how-to-perform-data-validation-in-nodejs.html) — Adding validation to an Express backend with express-validator. (summary from the issue)
- [Deploying AWS Lambda Functions with Serverless Framework and Node.js](https://implementing.substack.com/p/deploy-aws-lambda-functions-with-serverless-node) — Marco Moauro's guide to deploying Lambda functions with the Serverless Framework. (summary from the issue)
- [Creating an npm package with CommonJS and ESM Support in TypeScript](https://blog.mastykarz.nl/create-npm-package-commonjs-esm-typescript/) — Waldek Mastykarz shows how to build a TypeScript npm package usable from both CommonJS and ESM. (summary from the issue)
- [Beyond Monospace: The Search for the Perfect Coding Font](https://evilmartians.com/chronicles/beyond-monospace-the-search-for-the-perfect-coding-font) — Evil Martians on their search for the best coding font. (summary from the issue)

### Code and tools

- [SquirrellyJS 9](https://squirrelly.js.org/) — A fast, configurable template engine that aims to mix Nunjucks' power with EJS's simplicity. (summary from the issue)
- [SquirrellyJS playground](https://squirrelly.js.org/playground) — Online playground for trying Squirrelly templates. (summary from the issue)
- [SquirrellyJS GitHub repo](https://github.com/squirrellyjs/squirrelly) — Source code for the template engine. (summary from the issue)
- [fast-json-stringify 6.0](https://github.com/fastify/fast-json-stringify) — Fastify's schema-based serializer, claimed to be about twice as fast as `JSON.stringify()` on small payloads. (summary from the issue)
- [Dats 5.1](https://github.com/immobiliare/dats) — Immobiliare Labs' zero-dependency client for the StatsD metrics aggregation service. (summary from the issue)
- [Hexo 7.3](https://github.com/hexojs/hexo) — New release of the popular blog framework and static site generator. (summary from the issue)
- [xero-node 8.0](https://github.com/XeroAPI/xero-node) — Node SDK for the Xero accounting system. (summary from the issue)
- [yoctocolors 2.1](https://github.com/sindresorhus/yoctocolors) — A tiny library for coloring terminal text. (summary from the issue)
- [MongoDB Node.js Driver 6.8](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.8.0) — Latest release of the official MongoDB driver. (summary from the issue)
- [js-bson 6.8](https://github.com/mongodb/js-bson/releases/tag/v6.8.0) — MongoDB's BSON parser for Node and browsers. (summary from the issue)
- [ESLint 9.6.0](https://eslint.org/blog/2024/06/eslint-v9.6.0-released/) — Release announcement for ESLint 9.6.0. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/vulnerability/july-2024-security-releases) — Runtime; security releases for 22.x, 20.x and 18.x fix five vulnerabilities. · area: runtime
- [express-validator](https://www.npmjs.com/package/express-validator) — Request validation middleware for Express. · area: data-validation
- [Serverless Framework](https://www.serverless.com/framework) — Deploys functions to AWS Lambda. · area: devops-infra
- [squirrelly](https://github.com/squirrellyjs/squirrelly) — Template engine; v9 released. · area: web-frameworks
- [fast-json-stringify](https://github.com/fastify/fast-json-stringify) — Schema-based JSON serializer; 6.0 claims 2x JSON.stringify speed on small payloads. · area: utilities
- [dats](https://github.com/immobiliare/dats) — Zero-dependency StatsD client; 5.1 released. · area: observability
- [hexo](https://github.com/hexojs/hexo) — Blog framework and static site generator; 7.3 released. · area: frontend-ui
- [xero-node](https://github.com/XeroAPI/xero-node) — Xero accounting SDK; 8.0 released. · area: utilities
- [yoctocolors](https://github.com/sindresorhus/yoctocolors) — Tiny terminal coloring library; 2.1 released. · area: cli-terminal
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.8.0) — Official MongoDB driver; 6.8 released. · area: databases-orms
- [bson](https://github.com/mongodb/js-bson/releases/tag/v6.8.0) — BSON parser; 6.8 released. · area: databases-orms
- [ESLint](https://eslint.org/blog/2024/06/eslint-v9.6.0-released/) — JavaScript linter; 9.6.0 released. · area: build-tooling

## Worth learning next

- Measuring event loop delay with `perf_hooks.monitorEventLoopDelay()` and alerting on it in production services.
- CPU profiling a Node service with `--cpu-prof` and reading flame graphs.
- Publishing dual-format packages with a correct `exports` map.

## Source

- Issue on the web: https://nodeweekly.com/issues/538
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/190741f3b49c3408)
