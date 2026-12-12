---
title: "Node Weekly #490: Let's get debugging"
source: "Node Weekly"
date: 2023-06-13
topic: nodejs
tags: [node-weekly, debugging, nodejs-releases, server-sent-events, github-actions]
link: "https://nodeweekly.com/issues/490"
gmail_thread: "188b5188b9edfef5"
---

## Summary

The lead story is an introduction to debugging Node apps, from IDE extensions and logging to the V8 inspector, alongside Node 20.3.0 with a libuv upgrade and `AbortSignal.any()`. Articles cover designing a scalable backend, the injection risk of building query strings with template literals, streaming search results with Server-Sent Events in Express, pinning GitHub Actions by commit hash and presigned URLs with the AWS SDK v3. Tools include tz-lookup 8.0, Traf for monorepos, WhatWG Node ponyfills and pgsql-ast-parser.

## Key takeaways

- Node 20.3.0 upgrades libuv for better Linux performance and adds `AbortSignal.any()` to combine several abort signals into one.
- Building URL query strings with backtick template literals invites injection bugs; use `URLSearchParams` instead.
- Server-Sent Events suit one-way streaming (like progressive search results) better than WebSockets and work with plain Express.
- Pin third-party GitHub Actions to a full commit SHA, not a tag, so the action can't change under you; OSSF Scorecard recommends this.
- tz-lookup 8.0 estimates a time zone from latitude and longitude, trading accuracy for being about 10x smaller and 20x faster than node-geo-tz.
- Traf runs CI builds and tests only for monorepo packages truly affected by a change.

## Links

- [An Introduction to Debugging Tools and Approaches for Node](https://blog.openreplay.com/an-introduction-to-debugging-in-nodejs/) — Craig Buckler surveys debugging options, from IDE extensions and console logging to the V8 inspector in Chrome. (summary from the issue)
- [Node v20.3.0 (Current)](https://nodejs.org/en/blog/release/v20.3.0) — Release post for a minor version with a libuv upgrade that improves Linux performance and other changes. (summary from the issue)
- [PR: add AbortSignal.any()](https://github.com/nodejs/node/pull/47821) — The pull request that adds the static method combining multiple abort signals in Node 20.3. (summary from the issue)

### Articles

- [Designing a Scalable Backend in Node.js](https://blog.appsignal.com/2023/06/07/designing-a-scalable-backend-in-nodejs.html) — Nate Anderson works through three scaling problems in a budgeting app that calls third-party APIs. (summary from the issue)
- [Backtick Strings are Likely the Wrong Tool for Your Job](https://spin.atomicobject.com/2023/06/05/javascript-backtick-strings-wrong/) — Mattie Behrens argues that template literals for query strings open the door to injection and recommends a standard safer API. (summary from the issue)
- [Reducing Search Latency with Server-Sent Events via Express](https://www.hyperdx.io/blog/speeding-up-search-latency-with-server-sent-events-on-express) — Michael Shi of HyperDX streams slow search results to clients with SSE. (summary from the issue)
- [Why You Should Pin Your GitHub Actions by Commit Hash](https://blog.rafaelgss.dev/why-you-should-pin-actions-by-commit-hash) — Rafael Gonzaga explains why a full SHA is the only immutable way to reference an action. (summary from the issue)
- [How to Generate Presigned URLs with AWS Node.js SDK V3](https://www.raymondcamden.com/2023/06/09/quick-example-using-aws-nodejs-sdk-v3-for-signed-urls) — Raymond Camden's short example of creating signed S3 URLs with the v3 SDK. (summary from the issue)

### Code and tools

- [tz-lookup 8.0 release](https://github.com/photostructure/tz-lookup/releases/tag/8.0.0) — Matthew McEachen's fast, small time zone estimator from coordinates. (summary from the issue)
- [Traf](https://github.com/lemonade-hq/traf) — Lemonade's tool for finding the truly affected packages in a monorepo so CI only builds and tests those. (summary from the issue)
- [WhatWG Node](https://github.com/ardatan/whatwg-node) — Arda Tanrikulu's ponyfill packages for Fetch and DOM Events standards that don't patch globals. (summary from the issue)
- [pgsql-ast-parser](https://github.com/oguimbal/pgsql-ast-parser) — Olivier Guimbal's TypeScript Postgres SQL parser producing a typed AST, used by pg-mem. (summary from the issue)
- [untildify](https://github.com/sindresorhus/untildify) — Sindre Sorhus's helper that turns a `~` path into an absolute path. (summary from the issue)
- [destr 2.0 release](https://github.com/unjs/destr/releases/tag/v2.0.0) — Release notes for the faster JSON parsing helper, now type safe by default. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 20.3.0 upgrades libuv and adds `AbortSignal.any()` · area: runtime
- [tz-lookup](https://github.com/photostructure/tz-lookup) — Time zone lookup from latitude and longitude; 8.0 released · area: utilities
- [traf](https://github.com/lemonade-hq/traf) — Detects affected packages in monorepos for targeted CI · area: build-tooling
- [whatwg-node](https://github.com/ardatan/whatwg-node) — Fetch and Events ponyfills for Node · area: http-networking
- [pgsql-ast-parser](https://github.com/oguimbal/pgsql-ast-parser) — Postgres SQL parser with typed AST; 11.1 released · area: databases-orms
- [pg-mem](https://www.npmjs.com/package/pg-mem) — In-memory Postgres emulation for tests, built on pgsql-ast-parser · area: testing
- [untildify](https://github.com/sindresorhus/untildify) — Expands `~` in paths · area: utilities
- [destr](https://github.com/unjs/destr) — Faster, safer JSON parsing; 2.0 is type safe by default · area: utilities
- [Crawlee](https://github.com/apify/crawlee) — Web scraping and browser automation library; 3.4 released · area: utilities
- [Mineflayer](https://github.com/PrismarineJS/mineflayer) — Create Minecraft bots from JavaScript; 4.9 released · area: utilities
- [Racer](https://github.com/derbyjs/racer) — Realtime model synchronization engine; 1.1 released · area: databases-orms
- [@aws-sdk/s3-request-presigner](https://www.npmjs.com/package/@aws-sdk/s3-request-presigner) — AWS SDK v3 helper for creating presigned S3 URLs · area: devops-infra

## Worth learning next

- Practise with `node --inspect` and Chrome DevTools on a real bug instead of console logging.
- Audit your workflows and pin third-party GitHub Actions by SHA.
- Try SSE for a long-running endpoint where WebSockets are overkill.

## Source

- Issue on the web: https://nodeweekly.com/issues/490
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/188b5188b9edfef5)
