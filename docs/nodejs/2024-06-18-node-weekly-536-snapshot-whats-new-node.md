---
title: "Node Weekly #536: A snapshot of what's new in Node"
source: "Node Weekly"
date: 2024-06-18
topic: nodejs
tags: [node-weekly, nodejs-releases, snapshot-testing, npm, dual-publishing, regex-security]
link: "https://nodeweekly.com/issues/536"
gmail_thread: "1902bee139b61adc"
---

## Summary

Node 22.3.0 brings snapshot testing to the built-in test runner, and researchers found an npm registry flaw that let attackers make specific package versions look temporarily unavailable. The issue covers dual ESM/CJS publishing with tsup and Are the Types Wrong, ua-parser-js moving to AGPL plus a commercial licence, WebVTT captions with AssemblyAI, UUIDv7, Playwright visual checks and GC traces, plus super-regex for regex timeouts, Electron 31 and Eicrud.

## Key takeaways

- Node 22.3.0 adds snapshot testing to `node:test`: values are serialised and compared with stored snapshots.
- An npm registry cache poisoning issue could make package versions appear unavailable; GitHub rated it moderate and was fixing it.
- tsup can bundle a TypeScript library for both ESM and CJS, and Are the Types Wrong checks the published types for mistakes.
- ua-parser-js, a widely downloaded package, switched to AGPL plus commercial licensing, a reminder to watch licence changes in dependencies.
- super-regex adds timeouts to regular expressions to blunt ReDoS; RE2JS is an alternative linear-time engine.
- Electron 31 moves to Chromium 126, V8 12.6 and Node 20.14.0, and removes WebSQL.

## Links

- [Node v22.3.0 (Current) Released](https://nodejs.org/en/blog/release/v22.3.0) — Many small changes, headlined by snapshot testing. (summary from the issue)
- [Snapshot testing docs](https://nodejs.org/api/test.html#snapshot-testing) — Node test runner documentation for snapshots. (summary from the issue)
- [npm registry vulnerability to cache poisoning](https://socket.dev/blog/npm-registry-vulnerability-to-cache-poisoning-and-dos-attacks) — Socket reports a flaw that let attackers make package versions temporarily unavailable. (summary from the issue)
- [Dual Publishing ESM and CJS Modules with tsup and Are the Types Wrong](https://johnnyreilly.com/dual-publishing-esm-cjs-modules-with-tsup-and-are-the-types-wrong) — Bundling for both module formats and checking type correctness. (summary from the issue)
- [tsup](https://github.com/egoist/tsup) — The TypeScript bundler used. (summary from the issue)
- [Are the Types Wrong](https://arethetypeswrong.github.io/) — Tool that checks a package's published types across module resolutions. (summary from the issue)
- [What Happens When a Major npm Library Goes Commercial?](https://adventures.nodeland.dev/archive/what-happens-when-a-major-npm-library-goes/) — The ua-parser-js move to AGPL plus a commercial licence. (summary from the issue)
- [ua-parser-js](https://github.com/faisalman/ua-parser-js) — The user agent parser in question. (summary from the issue)

### Articles

- [How to Create WebVTT Files for Videos in Node](https://www.assemblyai.com/blog/vtt-video-nodejs/) — Generating subtitle files with AssemblyAI from Node. (summary from the issue)
- [UUIDv7 in 20 languages](https://antonz.org/uuidv7/) — Short UUIDv7 implementations across 20 languages. (summary from the issue)
- [Writing Your First Visual Regression Check in Playwright](https://www.checklyhq.com/blog/screenshot-monitoring-with-playwright/) — Creating a Playwright screenshot comparison check. (summary from the issue)
- [Capturing Garbage Collection Traces in Node Apps](https://coderoasis.com/capturing-nodejs-garbage-collection-traces/) — How to record GC traces from Node. (summary from the issue)
- [Using JSON Schema with Google Gemini](https://www.raymondcamden.com/2024/06/11/using-json-schema-with-google-gemini) — Getting structured output from Gemini with JSON Schema. (summary from the issue)

### Code and tools

- [super-regex](https://github.com/sindresorhus/super-regex) — Makes long-running regular expressions time out to guard against ReDoS. (summary from the issue)
- [ReDoS](https://en.wikipedia.org/wiki/ReDoS) — Background on regular expression denial of service. (summary from the issue)
- [RE2JS](https://github.com/le0pard/re2js) — An alternative regex engine with linear-time matching. (summary from the issue)
- [Electron 31.0.0](https://www.electronjs.org/blog/electron-31-0) — Chromium 126, V8 12.6 and Node 20.14.0, with WebSQL removed. (summary from the issue)
- [Web SQL Database](https://en.wikipedia.org/wiki/Web_SQL_Database) — The deprecated browser database Electron dropped. (summary from the issue)
- [Eicrud](https://eicrud.com/) — CRUD and authorisation framework built on NestJS and Fastify, working with MikroORM, CASL and class-validator. (summary from the issue)
- [Eicrud on GitHub](https://github.com/eicrud/eicrud) — Source repository. (summary from the issue)

### Releases

- [Ts.ED 7.72](https://github.com/tsedio/tsed) — Node and TypeScript framework on Express. (summary from the issue)
- [pnpm 9.4](https://github.com/pnpm/pnpm/releases/tag/v9.4.0) — Package manager release. (summary from the issue)
- [Fastify 4.28](https://github.com/fastify/fastify) — Fast, low-overhead web framework. (summary from the issue)
- [ESLint 9.5.0](https://eslint.org/blog/2024/06/eslint-v9.5.0-released/) — ESLint release post. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v22.3.0) — Runtime; 22.3.0 adds snapshot testing. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Registry affected by a cache poisoning issue. · area: security
- [tsup](https://github.com/egoist/tsup) — TypeScript bundler for dual ESM/CJS output. · area: build-tooling
- [Are the Types Wrong](https://arethetypeswrong.github.io/) — Checks published package types. · area: build-tooling
- [ua-parser-js](https://github.com/faisalman/ua-parser-js) — User agent parser, now AGPL plus commercial. · area: utilities
- [AssemblyAI](https://www.assemblyai.com/blog/vtt-video-nodejs/) — Speech-to-text API used to make WebVTT files. · area: ai-llm
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation for visual regression checks. · area: testing
- [super-regex](https://github.com/sindresorhus/super-regex) — Regex with timeouts. · area: security
- [re2js](https://github.com/le0pard/re2js) — Linear-time regex engine. · area: security
- [Electron](https://www.electronjs.org/blog/electron-31-0) — Desktop app framework; 31.0 released. · area: frontend-ui
- [eicrud](https://github.com/eicrud/eicrud) — CRUD and authorisation framework on NestJS. · area: web-frameworks
- [tsed](https://github.com/tsedio/tsed) — TypeScript framework on Express; 7.72 released. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v9.4.0) — Package manager; 9.4 released. · area: build-tooling
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.28 released. · area: web-frameworks
- [eslint](https://eslint.org/blog/2024/06/eslint-v9.5.0-released/) — Linter; 9.5.0 released. · area: build-tooling

## Worth learning next

- Snapshot testing with `node:test` and when snapshots help or hurt.
- Publishing dual ESM/CJS packages without types mismatches.
- Spotting ReDoS-prone patterns and choosing a safe regex engine.

## Source

- Issue on the web: https://nodeweekly.com/issues/536
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1902bee139b61adc)
