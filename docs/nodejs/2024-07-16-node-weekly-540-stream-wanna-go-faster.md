---
title: "Node Weekly #540: Stream if you wanna go faster"
source: "Node Weekly"
date: 2024-07-16
topic: nodejs
tags: [node-weekly, streams, sqlite, supply-chain-security, playwright, kafka]
link: "https://nodeweekly.com/issues/540"
gmail_thread: "190bc91277914b97"
---

## Summary

Matteo Collina's guide to reading and writing Node streams covers when streaming is worth it, back-pressure and error handling, while work on a built-in `node:sqlite` module moves forward and is proposed for Node 22.5. Other stories argue for optimism about npm supply chain security, note the npm registry dropping READMEs from packument metadata, and cover Deno 1.45, Playwright performance, and a full-stack Kafka app in Node. Tools include Builder.io's Micro Agent, why-is-node-running, the Poku cross-runtime test runner and tsoa for OpenAPI-first TypeScript APIs.

## Key takeaways

- Streams pay off for large or unbounded data; handling back-pressure and errors correctly is the main thing to get right.
- `node:sqlite` was proposed for Node v22.5, with a CodeSandbox example to try it on a nightly build.
- 2FA, package provenance and community tooling give real reasons for optimism about npm supply chain security, though Socket reported an unverified npm account takeover exploit offered for sale.
- The npm registry now strips READMEs from version metadata so packuments are smaller and faster to fetch.
- Deno 1.45 improves Node compatibility and adds workspace/monorepo support.
- ESLint 9.7.0 supports ECMAScript 2025 duplicate named capture groups in regexes.

## Links

- [A Guide to Reading and Writing Node.js Streams](https://blog.platformatic.dev/a-guide-to-reading-and-writing-nodejs-streams) — Matteo Collina explains when Node streams are worth using and how to deal with back-pressure and errors. (summary from the issue)
- [Node.js stream API docs](https://nodejs.org/api/stream.html) — The reference docs for Node's streaming features. (summary from the issue)
- [Work Progresses on `node:sqlite`](https://github.com/nodejs/node/pull/53752#issuecomment-2227295638) — Update on adding SQLite and a client library to Node, proposed for v22.5. (summary from the issue)
- [node:sqlite CodeSandbox example](https://codesandbox.io/p/devbox/node-sqlite-with-node-js-nightly-vygw6p?file=%2Findex.js) — A runnable example of the new module on a Node nightly. (summary from the issue)
- [NPM Supply Chain Security: Why We Can Be Optimistic About the Future](https://blog.scottlogic.com/2024/07/09/supply-chain-security-in-npm-we-can-be-optimistic-about-the-future.html) — Robat William on how 2FA, provenance and community work are improving npm security. (summary from the issue)
- [Unverified npm account takeover vulnerability for sale](https://socket.dev/blog/unverified-npm-account-takeover-vulnerability-for-sale-on-dark-web-forum) — Socket reports a claimed, unverified npm account takeover exploit being sold on a dark web forum. (summary from the issue)

### In brief

- [Deno 1.45](https://deno.com/blog/v1.45) — Further Node compatibility work plus workspace and monorepo support. (summary from the issue)
- [MongoDB versus Postgres?](https://www.reddit.com/r/node/comments/1e1r5tu/people_who_work_on_large_scale_applications_what/) — A Node subreddit thread where people on large-scale apps discuss their database choices. (summary from the issue)
- [Leaner npm packument metadata](https://github.blog/changelog/2024-07-09-leaner-npm-packument-metadata-contents/) — The npm registry has started removing READMEs from per-version metadata to shrink packuments. (summary from the issue)
- [Tabular-JSON](https://tabular-json.org/) — A proposed JSON superset with CSV-like tables and optional quotes. (summary from the issue)

### Articles

- [A Developer's Review of a Snapdragon X Laptop](https://www.wezm.net/v2/posts/2024/yoga-7x-snapdragon-developer-review/) — Wesley Moore reviews the Lenovo Yoga Slim 7x and hits early problems running Node on Windows on ARM. (summary from the issue)
- [Why `page.goto()` is Slowing Down Your Playwright Tests](https://www.checklyhq.com/blog/why-page-goto-is-slowing-down-your-playwright-test/) — Stefan Judis on how page navigation waits slow Playwright tests. (summary from the issue)
- [Playwright vs. Puppeteer: Which is Better?](https://blog.apify.com/playwright-vs-puppeteer/) — Apify compares the two browser automation libraries. (summary from the issue)
- [Building a Full-Stack App with Kafka and Node](https://www.confluent.io/blog/building-full-stack-app-with-kafka-and-nodejs/) — Confluent's Lucia Cerchie builds a full-stack app with Kafka and Node. (summary from the issue)

### Code and tools

- [Micro Agent](https://github.com/BuilderIO/micro-agent) — A Node-based AI agent that writes a test first and iterates on code until the test passes. (summary from the issue)
- [Micro Agent announcement](https://www.builder.io/blog/micro-agent) — Builder.io's blog post introducing the agent. (summary from the issue)
- [why-is-node-running](https://github.com/mafintosh/why-is-node-running) — Shows what handles are keeping a Node process alive. (summary from the issue)
- [Poku 2.0](https://poku.io/) — A test runner that behaves the same on Node, Bun and Deno and auto-detects ESM, CommonJS and TypeScript. (summary from the issue)
- [Poku philosophy](https://poku.io/docs/philosophy#javascript-essence-for-tests-) — The project's design philosophy page. (summary from the issue)
- [tsoa](https://github.com/lukeautry/tsoa) — Builds OpenAPI-compliant REST APIs using TypeScript controllers and models as the source of truth. (summary from the issue)

### Releases

- [ESLint v9.7.0](https://eslint.org/blog/2024/07/eslint-v9.7.0-released/) — Adds support for ECMAScript 2025 duplicate capturing groups in regexes. (summary from the issue)
- [Typegoose 12.6](https://github.com/typegoose/typegoose) — Define Mongoose 8.5 models as TypeScript classes. (summary from the issue)
- [Path-to-RegExp 7.1](https://github.com/pillarjs/path-to-regexp) — Turns path strings like `/user/:name` into regular expressions. (summary from the issue)
- [xero-node 9.0](https://github.com/XeroAPI/xero-node) — Node SDK for Xero accounting. (summary from the issue)
- [ClickHouse JS 1.4](https://github.com/ClickHouse/clickhouse-js) — Official JavaScript client for ClickHouse. (summary from the issue)
- [tsdav 2.1](https://github.com/natelindev/tsdav) — WebDAV, CalDAV and CardDAV client. (summary from the issue)
- [NestJS Throttler 6.0](https://github.com/nestjs/throttler) — Rate limiting module for NestJS. (summary from the issue)
- [Polyglot.js 2.6](https://github.com/airbnb/polyglot.js) — Airbnb's i18n helper library. (summary from the issue)
- [Soap 1.1](https://github.com/vpulim/node-soap) — SOAP client and server for Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/api/stream.html) — Runtime; streams guide and node:sqlite proposed for 22.5. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package registry and CLI; registry drops READMEs from packuments. · area: build-tooling
- [Deno](https://deno.com/blog/v1.45) — JavaScript runtime; 1.45 adds workspaces and better Node compatibility. · area: runtime
- [Tabular-JSON](https://tabular-json.org/) — Proposed JSON superset with tables. · area: utilities
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation and testing. · area: testing
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Chrome automation library compared with Playwright. · area: testing
- [Kafka](https://www.confluent.io/blog/building-full-stack-app-with-kafka-and-nodejs/) — Event streaming platform used from Node in a full-stack app. · area: messaging-queues
- [micro-agent](https://github.com/BuilderIO/micro-agent) — Test-driven AI coding agent. · area: ai-llm
- [why-is-node-running](https://github.com/mafintosh/why-is-node-running) — Finds what keeps a Node process alive. · area: observability
- [poku](https://poku.io/) — Cross-runtime test runner; 2.0 released. · area: testing
- [tsoa](https://github.com/lukeautry/tsoa) — OpenAPI-first REST APIs from TypeScript. · area: web-frameworks
- [ESLint](https://eslint.org/blog/2024/07/eslint-v9.7.0-released/) — Linter; 9.7.0 supports duplicate named capture groups. · area: build-tooling
- [typegoose](https://github.com/typegoose/typegoose) — Mongoose models as TypeScript classes; 12.6 released. · area: databases-orms
- [path-to-regexp](https://github.com/pillarjs/path-to-regexp) — Route path to regex; 7.1 released. · area: http-networking
- [xero-node](https://github.com/XeroAPI/xero-node) — Xero SDK; 9.0 released. · area: utilities
- [@clickhouse/client](https://github.com/ClickHouse/clickhouse-js) — Official ClickHouse client; 1.4 released. · area: databases-orms
- [tsdav](https://github.com/natelindev/tsdav) — WebDAV/CalDAV/CardDAV client; 2.1 released. · area: http-networking
- [@nestjs/throttler](https://github.com/nestjs/throttler) — NestJS rate limiting; 6.0 released. · area: security
- [node-polyglot](https://github.com/airbnb/polyglot.js) — i18n helper; 2.6 released. · area: utilities
- [soap](https://github.com/vpulim/node-soap) — SOAP client and server; 1.1 released. · area: http-networking

## Worth learning next

- Back-pressure handling with `stream.pipeline()` and async iterators.
- Consuming Kafka topics from Node with proper consumer group handling.
- Supply chain controls for internal packages: provenance, 2FA and lockfile auditing.

## Source

- Issue on the web: https://nodeweekly.com/issues/540
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/190bc91277914b97)
