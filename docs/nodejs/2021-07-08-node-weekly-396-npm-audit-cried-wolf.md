---
title: "Node Weekly #396: The npm audit that cried wolf?"
source: "Node Weekly"
date: 2021-07-08
topic: nodejs
tags: [node-weekly, npm-audit, nestjs, typescript-esm, circuit-breakers]
link: "https://nodeweekly.com/issues/396"
gmail_thread: "17a86fa23df15489"
---

## Summary

The lead story is Dan Abramov's argument that npm audit, run after every install, floods front-end developers with alarms that are mostly irrelevant. The issue also covers using native ES modules from TypeScript on Node, a long Nest.js tutorial series alongside the Nest 8.0 release, and a set of Node patch releases most people can skip.

## Key takeaways

- Dan Abramov argues that npm audit's warnings are often false alarms for build-time tooling, and that noise trains developers to ignore real issues.
- Node 16.4.2, 14.17.3 and 12.22.3 only fix a Windows-installer bug affecting non-English locales, so most users don't need them.
- Node's vm module runs code in a separate V8 context but is not a sandbox for untrusted code.
- Nest 8.0 is a new major release of the NestJS framework; Marcin Wanago's 39-part series is a thorough way in.
- Opossum gives async functions a circuit breaker that trips on timeouts or error thresholds.
- zx 2.0 from Google lets you write shell scripts in JavaScript; pg-anonymizer dumps Postgres with sensitive fields replaced by fake data.

## Links

### Articles and news

- [npm audit: Broken by Design](https://overreacted.io/npm-audit-broken-by-design/) — Dan Abramov argues that running npm audit after every install was a rushed decision that mostly produces irrelevant alarms for front-end tooling. (summary from the issue)
- [TypeScript and Native ESM on Node.js](https://2ality.com/2021/06/typescript-esm-nodejs.html) — Axel Rauschmayer explains how to consume and emit native ES modules on Node when writing TypeScript. (summary from the issue)
- [Building an API with Nest.js: A 39 Part Series](https://wanago.io/2021/07/05/api-nestjs-stripe-events-webhooks/) — The latest part of Marcin Wanago's long Nest.js series, aimed at newcomers and returning users. (summary from the issue)
- [Node v16.4.2, v14.17.3 and v12.22.3 Released](https://nodejs.org/en/blog/release/v16.4.2/) — Patch releases that fix a Windows-installer bug affecting non-English locales; most users can skip them. (summary from the issue)
- [Exploring the Possibilities of Node's Virtual Machine Module](https://javascript.plainenglish.io/exploring-the-possibilities-of-nodes-virtual-machine-module-5727c269f8ec) — Louis Petrik looks at running code in a separate V8 context with the vm module, and warns that it is not a security boundary. (summary from the issue)
- [Implementing Microservices in Node](https://frontegg.com/blog/implementing-microservices-in-nodejs) — An introduction to building microservices in Node, with Nest.js examples. (summary from the issue)

### Code and tools

- [zx 2.0](https://github.com/google/zx) — Google's tool for writing shell scripts in JavaScript instead of bash, Python or Ruby, now at version 2.0. (summary from the issue)
- [fast-npm-search](https://fast-npm-search.xyz/) — A very fast npm package search, built mainly as a demo of a search-as-a-service platform. (summary from the issue)
- [Opossum 6.2.0](https://github.com/nodeshift/opossum) — Red Hat's circuit breaker for async functions that trips on timeouts or after an error threshold. (summary from the issue)
- [Nest 8.0 release](https://github.com/nestjs/nest/releases/tag/v8.0.0) — Release notes for the new major version of the Nest server framework. (summary from the issue)
- [wait-on 6.0](https://github.com/jeffbski/wait-on) — CLI and library that waits for files, ports or sockets to become available, or to go away. (summary from the issue)
- [pg-anonymizer 0.4.0](https://github.com/rap2hpoutre/pg-anonymizer) — Exports a Postgres database with sensitive values replaced by fake data of the same type. (summary from the issue)
- [tiff 5.0](https://github.com/image-js/tiff) — A TIFF image decoder written entirely in JavaScript, in a new major version. (summary from the issue)
- [Mercurius 8.0](https://github.com/mercurius-js/mercurius) — GraphQL server and gateway library for Fastify. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager whose audit command is criticised for noisy warnings. · area: security
- [Node.js](https://nodejs.org/) — Runtime; 16.4.2, 14.17.3 and 12.22.3 fix a Windows-installer locale bug. · area: runtime
- [TypeScript](https://www.npmjs.com/package/typescript) — Typed superset of JavaScript, here used to produce native ESM. · area: build-tooling
- [zx](https://github.com/google/zx) — Shell scripting in JavaScript; 2.0 released. · area: cli-terminal
- [fast-npm-search](https://fast-npm-search.xyz/) — Fast npm package search site. · area: utilities
- [opossum](https://github.com/nodeshift/opossum) — Circuit breaker for async functions; 6.2.0. · area: http-networking
- [@nestjs/core](https://github.com/nestjs/nest) — Nest server framework; 8.0 major release. · area: web-frameworks
- [wait-on](https://github.com/jeffbski/wait-on) — Waits for ports, files and sockets; 6.0. · area: cli-terminal
- [pg-anonymizer](https://github.com/rap2hpoutre/pg-anonymizer) — Anonymised Postgres dumps; 0.4.0. · area: databases-orms
- [tiff](https://github.com/image-js/tiff) — Pure-JS TIFF decoder; 5.0. · area: utilities
- [mercurius](https://github.com/mercurius-js/mercurius) — GraphQL server and gateway for Fastify; 8.0. · area: web-frameworks

## Worth learning next

- How to triage npm audit output: runtime versus build-time dependencies.
- Circuit breakers and timeouts for calls to downstream services.
- Publishing dual or ESM-only packages from TypeScript.

## Source

- Issue on the web: https://nodeweekly.com/issues/396
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17a86fa23df15489)
