---
title: "Node Weekly #623: Node 26.0 ships Temporal; Node 26.1 brings FFI"
source: "Node Weekly"
date: 2026-05-07
topic: nodejs
tags: [node-weekly, nodejs-releases, temporal-api, ffi, bundlers, data-validation]
link: "https://nodeweekly.com/issues/623"
gmail_thread: "19e0390e88c661a9"
---

## Summary

Node.js 26.0 is out as the new Current line with Temporal enabled by default, V8 14.6 and Undici 8, and Node 26.1 followed the same day with an experimental `node:ffi` module. The issue also reports on the London Node.js Collaboration Summit, Node 20 reaching end-of-life, and Rolldown 1.0 arriving as a stable bundler. Releases include PM2 7.0, Valibot 1.4, tsdown 0.22 and a batch of smaller package updates.

## Key takeaways

- Node 26.0 enables the Temporal date/time API by default, ships V8 14.6 (Map upsert methods, `Iterator.concat()`) and Undici 8; it becomes LTS in October.
- Node 26.1 adds experimental FFI via `node:ffi` behind `--experimental-ffi`, tied into the permission model.
- Building Node 26+ from source now needs a Rust toolchain, because Temporal comes from the temporal_rs library.
- Node 20 is end-of-life; every remaining LTS line can run TypeScript files without flags through type stripping, so plan upgrades off 20 now.
- Electron 42 stops downloading its binary in a postinstall script (a supply-chain response) and fetches it on first run instead.
- Rolldown 1.0 offers esbuild-class speed with Rollup plugin compatibility; tsdown 0.22 builds on it for library bundling.
- PM2 7.0 drops many dependencies and extends Bun support in cluster mode.

## Links

### Top stories

- [Node.js 26.0 (Current) Released](https://nodejs.org/en/blog/release/v26.0.0) — Release notes for Node 26 with Temporal on by default, V8 14.6 and Undici 8, due to become LTS in October. (summary from the issue)
- [Node.js 26.1 (Current)](https://nodejs.org/en/blog/release/v26.1.0) — The follow-up release shipped the same day, introducing experimental FFI support. (summary from the issue)
- [A Report from the London Node.js Collaboration Summit](https://nodejs.org/en/blog/events/collab-summit-2026-london) — Summary of the in-person summit: the new release schedule from Node 27, the `node:stream/iter` API, OpenTelemetry support, AI contributions and libuv v2. (summary from the issue)

### In brief

- [Node.js end-of-life page](https://nodejs.org/en/about/eol) — Node 20 (Iron) has reached end-of-life, leaving only LTS lines that support TypeScript type stripping without flags. (summary from the issue)
- [Electron 42](https://github.com/electron/electron/releases/tag/v42.0.0) — Release that removes the postinstall binary download in favour of fetching it on first run, to reduce supply-chain risk. (summary from the issue)
- [Building Node.js with Temporal support](https://github.com/nodejs/node/blob/main/BUILDING.md#building-nodejs-with-temporal-support) — Build docs section explaining that source builds of Node 26+ need Rust. (summary from the issue)
- [temporal_rs](https://github.com/boa-dev/temporal) — The Rust implementation of Temporal that Node 26 builds on. (summary from the issue)

### Feature

- [PR: node:ffi](https://github.com/nodejs/node/pull/62072) — The pull request adding the experimental `node:ffi` module, enabled with `--experimental-ffi` and integrated with the permission model. (summary from the issue)
- [Rolldown 1.0](https://voidzero.dev/posts/announcing-rolldown-1-0) — VoidZero announces a stable Rolldown, a fast bundler compatible with Rollup plugins that focuses on small, well tree-shaken output. (summary from the issue)
- [tsdown 0.22](https://github.com/rolldown/tsdown/releases/tag/v0.22.0) — Release of the library bundler built on Rolldown 1.0. (summary from the issue)
- [Why Migrate to Valibot?](https://valibot.dev/blog/why-migrate-to-valibot/) — Fabian Hiller makes the case for Valibot as a small, modular alternative to Zod. (summary from the issue)
- [Valibot v1.4.0](https://github.com/open-circle/valibot/releases/tag/v1.4.0) — The latest Valibot release. (summary from the issue)

### Code and tools

- [html-to-text 10.0](https://github.com/html-to-text/node-html-to-text/blob/master/packages/html-to-text/README.md) — Converts complex HTML to plain text while keeping some formatting such as tables; v10 modernizes the project. (summary from the issue)
- [PM2 7.0](https://github.com/Unitech/pm2/releases/tag/v7.0.0) — Production process manager release that removes many dependencies and extends Bun support in cluster mode and monitoring. (summary from the issue)
- [Find My Way 9.6](https://github.com/delvedor/find-my-way) — Framework-agnostic radix-tree HTTP router, the one Fastify uses. (summary from the issue)
- [opentype.js](https://opentype.js.org/) — Reads and writes WOFF, OTF and TTF fonts with ligatures, kerning and emoji, and can create text paths or new fonts. (summary from the issue)
- [sqs-consumer 15.0](https://github.com/bbc/sqs-consumer) — The BBC's library for building Amazon SQS consumers without boilerplate. (summary from the issue)
- [pnpm v11.0.8](https://github.com/pnpm/pnpm/releases/tag/v11.0.8) — Latest of several patch releases since pnpm 11. (summary from the issue)
- [pnpm 11.0 release post](https://pnpm.io/blog/releases/11.0) — The major pnpm 11 announcement the patches follow. (summary from the issue)
- [article-extractor 8.1](https://github.com/extractus/article-extractor) — Extracts an article's main content and metadata from a URL. (summary from the issue)
- [probe-image-size 7.3](https://github.com/nodeca/probe-image-size) — Reads image dimensions without downloading the whole file. (summary from the issue)
- [fast-json-stringify 6.4](https://github.com/fastify/fast-json-stringify) — Schema-based serializer claimed to be about twice as fast as `JSON.stringify()`. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v26.0.0) — Runtime; 26.0 enables Temporal, ships V8 14.6 and Undici 8, and 26.1 adds experimental `node:ffi`. · area: runtime
- [temporal_rs](https://github.com/boa-dev/temporal) — Rust Temporal implementation used by Node 26. · area: runtime
- [electron](https://github.com/electron/electron/releases/tag/v42.0.0) — Desktop app framework; 42 drops the postinstall binary download. · area: frontend-ui
- [rolldown](https://voidzero.dev/posts/announcing-rolldown-1-0) — Rust bundler with Rollup plugin compatibility; 1.0 is stable. · area: build-tooling
- [tsdown](https://github.com/rolldown/tsdown/releases/tag/v0.22.0) — Library bundler on Rolldown; 0.22 released. · area: build-tooling
- [valibot](https://github.com/open-circle/valibot/releases/tag/v1.4.0) — Modular schema validation library; 1.4.0 released. · area: data-validation
- [zod](https://www.npmjs.com/package/zod) — Schema validation library Valibot is compared against. · area: data-validation
- [html-to-text](https://github.com/html-to-text/node-html-to-text) — HTML to plain text converter; 10.0 modernizes the codebase. · area: utilities
- [pm2](https://github.com/Unitech/pm2/releases/tag/v7.0.0) — Process manager; 7.0 cuts dependencies and improves Bun cluster support. · area: devops-infra
- [find-my-way](https://github.com/delvedor/find-my-way) — Radix-tree HTTP router; 9.6 released. · area: http-networking
- [opentype.js](https://github.com/opentypejs/opentype.js) — Font parser and writer for OTF, TTF and WOFF. · area: utilities
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — Amazon SQS consumer framework; 15.0 released. · area: messaging-queues
- [pnpm](https://github.com/pnpm/pnpm/releases/tag/v11.0.8) — Package manager; 11.0.8 patch release. · area: build-tooling
- [article-extractor](https://github.com/extractus/article-extractor) — Article content and metadata extractor; 8.1 released. · area: utilities
- [probe-image-size](https://github.com/nodeca/probe-image-size) — Gets image sizes without full downloads; 7.3 released. · area: utilities
- [fast-json-stringify](https://github.com/fastify/fast-json-stringify) — Schema-based JSON serializer; 6.4 released. · area: utilities

## Worth learning next

- The Temporal API, to replace Date and date libraries in backend code once services move to Node 26.
- How `node:ffi` and the permission model interact, compared with writing a native addon.
- Rolldown and tsdown for building and publishing internal TypeScript libraries.

## Source

- Issue on the web: https://nodeweekly.com/issues/623
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19e0390e88c661a9)
