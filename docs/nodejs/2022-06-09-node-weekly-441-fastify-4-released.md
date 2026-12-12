---
title: "Node Weekly #441: A big week for Fastify"
source: "Node Weekly"
date: 2022-06-09
topic: nodejs
tags: [node-weekly, fastify, web-frameworks, graphql, serverless]
link: "https://nodeweekly.com/issues/441"
gmail_thread: "181493f298a3aef7"
---

## Summary

Fastify 4.0 shipped as the framework's first major in two years, with pieces arguing why to pick it over Express. Elsewhere: Prisma in Jamstack backends, a GraphQL server with Mercurius, WebContainers running in Firefox, and a long tools list including qnm, Nano ID 4.0 (ESM only) and MongoDB driver 4.7.0 with queryable encryption.

## Key takeaways

- Fastify 4.0 is the first major in two years, focused on stability and modernisation; supporters cite speed, frequent updates and an LTS policy over Express.
- aws-lambda-fastify 3.0 is now published as @fastify/aws-lambda.
- Nano ID 4.0 and is-online 10.0 are ESM only; Nano ID 3.x stays supported for CommonJS users.
- MongoDB Node driver 4.7.0 adds zstd compression, queryable encryption and clustered collections.
- StackBlitz WebContainers (Node in the browser) now run in Firefox on desktop and Android.
- Microsoft shipped a new major of the Durable Functions SDK for Node.

## Links

- [Fastify 4.0 Released](https://medium.com/@fastifyjs/fastify-v4-ga-59f2103b5f0e) — The Fastify team announces v4, its first major in two years, focused on stability and modernisation. (summary from the issue)
- [Comparing Fastify vs Express](https://facsiaginsa.com/nodejs/comparing-fastify-vs-express) — Makes the case for Fastify over Express on speed and maintenance. (summary from the issue)
- [Why should I prefer Fastify to Express.js?](https://dev.to/eomm/why-should-i-prefer-fastify-to-expressjs-44c4) — Argues for Fastify citing speed, update frequency and LTS policy. (summary from the issue)

### Quick bits

- [Office Add-ins overview](https://docs.microsoft.com/en-us/office/dev/add-ins/overview/office-add-ins) — Microsoft docs showing Office add-ins can be written in JavaScript. (summary from the issue)
- [Wordle in Microsoft Word](https://www.youtube.com/watch?v=N2btcfPtxQ0) — Video building Wordle as a Word add-in. (summary from the issue)
- [New major release of Durable Functions for Node.js](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/new-major-release-of-durable-functions-for-nodejs/ba-p/3451227) — Azure's SDK for stateful serverless workflows reaches a new major. (summary from the issue)
- [RedwoodJS](https://redwoodjs.com/) — Full-stack framework introduced in a short video. (summary from the issue)
- [RedwoodJS intro video](https://www.youtube.com/watch?v=o5Mwa_TJ3HM) — Short introduction to RedwoodJS. (summary from the issue)

### Articles

- [The Case for Prisma in the 'Jamstack'](https://www.smashingmagazine.com/2022/06/case-prisma-jamstack/) — Argues for Prisma in Jamstack backends with examples on Next.js, RedwoodJS and Cloudflare Workers. (summary from the issue)
- [Creating a GraphQL Server in Node.js](https://www.honeybadger.io/blog/graphql-server-in-nodejs/) — Building a GraphQL API with Mercurius, with downloadable code. (summary from the issue)
- [WebContainers Now Supported in Firefox on Desktop and Android](https://blog.stackblitz.com/posts/webcontainers-are-now-supported-on-firefox/) — StackBlitz's in-browser Node environment now works in Firefox after work with Mozilla. (summary from the issue)
- [How to Create Your First Node.js-Based GitHub Action](https://fusebit.io/blog/first-nodejs-github-action/) — Beginner's guide to writing a GitHub Action in Node. (summary from the issue)

### Code & Tools

- [qnm](https://github.com/ranyitz/qnm) — CLI for exploring and searching packages inside node_modules. (summary from the issue)
- [node-microtime](https://github.com/wadey/node-microtime) — Current time in microseconds via gettimeofday. (summary from the issue)
- [aws-lambda-fastify 3.0](https://github.com/fastify/aws-lambda-fastify) — Run Fastify apps on Lambda; now published as @fastify/aws-lambda. (summary from the issue)
- [Nano ID 4.0](https://github.com/ai/nanoid) — Small URL-friendly unique ID generator, now ESM only. (summary from the issue)
- [is-online 10.0](https://github.com/sindresorhus/is-online) — Checks internet connectivity in Node and browsers; now pure ESM. (summary from the issue)
- [MongoDB Node.js Driver v4.7.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v4.7.0) — Adds zstd compression, queryable encryption and clustered collections. (summary from the issue)
- [Soap 0.44.0](https://github.com/vpulim/node-soap) — SOAP client and server for Node. (summary from the issue)
- [Pify 6.0](https://github.com/sindresorhus/pify) — Promisifies callback-style functions. (summary from the issue)
- [v8-profiler-next](https://github.com/hyj1991/v8-profiler-next) — Node bindings for the V8 profiler. (summary from the issue)
- [npm-keyword](https://github.com/sindresorhus/npm-keyword) — Lists npm packages for given keywords. (summary from the issue)
- [node-oracledb 5.4](http://oracle.github.io/node-oracledb/) — Oracle's module for connecting Node to Oracle Database. (summary from the issue)
- [pidtree](https://github.com/simonepri/pidtree) — Lists child processes of a PID across platforms. (summary from the issue)

## Packages and tools

- [fastify](https://www.npmjs.com/package/fastify) — Web framework; 4.0 released. · area: web-frameworks
- [durable-functions](https://www.npmjs.com/package/durable-functions) — Azure Durable Functions SDK for Node; new major. · area: devops-infra
- [RedwoodJS](https://redwoodjs.com/) — Full-stack JavaScript framework. · area: web-frameworks
- [prisma](https://www.npmjs.com/package/prisma) — ORM pitched for Jamstack backends. · area: databases-orms
- [mercurius](https://www.npmjs.com/package/mercurius) — GraphQL adapter for Fastify. · area: web-frameworks
- [WebContainers](https://blog.stackblitz.com/posts/webcontainers-are-now-supported-on-firefox/) — In-browser Node runtime from StackBlitz, now in Firefox. · area: runtime
- [qnm](https://github.com/ranyitz/qnm) — node_modules explorer CLI. · area: cli-terminal
- [microtime](https://github.com/wadey/node-microtime) — Microsecond timestamps. · area: utilities
- [@fastify/aws-lambda](https://github.com/fastify/aws-lambda-fastify) — Fastify on AWS Lambda; 3.0 released. · area: devops-infra
- [nanoid](https://github.com/ai/nanoid) — Unique ID generator; 4.0 is ESM only. · area: utilities
- [is-online](https://github.com/sindresorhus/is-online) — Connectivity check; 10.0 is pure ESM. · area: http-networking
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official driver; 4.7.0 adds queryable encryption and zstd. · area: databases-orms
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 0.44.0. · area: http-networking
- [pify](https://github.com/sindresorhus/pify) — Promisify helper; 6.0. · area: utilities
- [v8-profiler-next](https://github.com/hyj1991/v8-profiler-next) — V8 profiler bindings. · area: observability
- [npm-keyword](https://github.com/sindresorhus/npm-keyword) — npm keyword search. · area: utilities
- [oracledb](http://oracle.github.io/node-oracledb/) — Oracle Database driver; 5.4. · area: databases-orms
- [pidtree](https://github.com/simonepri/pidtree) — Child process listing. · area: utilities

## Worth learning next

- Fastify's plugin encapsulation and schema-based validation and serialisation.
- Handling ESM-only dependencies from a CommonJS codebase (dynamic import or staying on older majors).

## Source

- Issue on the web: https://nodeweekly.com/issues/441
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181493f298a3aef7)
