---
title: "Node Weekly #622: pnpm 11.0, AVA 8.0, and a Node 26 delay"
source: "Node Weekly"
date: 2026-04-30
topic: nodejs
tags: [node-weekly, pnpm, testing, nodejs-releases, supply-chain-security, javascript-language]
link: "https://nodeweekly.com/issues/622"
gmail_thread: "19ddeb87dba8e915"
---

## Summary

pnpm 11.0 is the headline release, with a SQLite-backed package index, built-in publishing, isolated global installs, supply-chain protection on by default and a `pack-app` command for single executables. Node 26.0 slipped to May 5 because of a macOS build problem with Temporal under Rosetta 2, and the issue opens with a guide to recent and upcoming JavaScript features. AVA 8.0 goes fully ESM, and the wider ecosystem news covers GitHub reliability, Ghostty leaving GitHub, Ubuntu 26.04 and Cloudflare letting agents open accounts.

## Key takeaways

- pnpm 11.0 turns on supply-chain protection by default, stores its package index in SQLite, adds native publishing and isolated global installs.
- `pnpm pack-app` packages an app with a CommonJS entry into a standalone executable using Node's Single Executable Applications support.
- Node 26.0 (Temporal on by default) was delayed from April 28 to May 5 by a macOS build issue; RC 2 was available for testing.
- `Math.sumPrecise` and `Map.getOrInsert` (in Node 26) are among the language features arriving next.
- AVA 8.0 is ESM-only and adds `test.skipIf()` and `test.runIf()`.
- Hono's Node.js adapter 2.0 brings large performance gains for Hono apps on Node.
- portless gives local dev servers stable named URLs like `https://myapp.localhost` instead of port numbers.

## Links

### Top stories

- [What's Actually New in JavaScript (And What's Coming Next)](https://neciudan.dev/whats-new-in-javascript) — A guide to recent JavaScript features, most already in Node, with `Math.sumPrecise` and `Map.getOrInsert` coming soon. (summary from the issue)
- [Node 26.0 Slips to May 5: Temporal Trips Over Rosetta 2](https://github.com/nodejs/node/pull/62526) — The Node 26 release PR, held back by a macOS build problem while RC 2 remained available to test. (summary from the issue)

### In brief

- [pnpm 11.0](https://pnpm.io/blog/releases/11.0) — Release post covering the new `pack-app` command that builds a single executable from a CommonJS entry file. (summary from the issue)
- [Perry](https://www.perryts.com/) — A cross-platform compiler that turns TypeScript directly into native executables. (summary from the issue)
- [Eleventy (11ty)](https://www.11ty.dev/) — The Node static site generator that has been renamed Build Awesome. (summary from the issue)
- [Build Awesome](https://www.11ty.dev/blog/build-awesome/) — Post on Eleventy's new name. (summary from the issue)
- [Build Awesome Pro](https://www.11ty.dev/blog/build-awesome-pro/) — Kickstarter for a Pro edition with collaborative editing and simpler publishing. (summary from the issue)

### Code and tools

- [portless](https://github.com/vercel-labs/portless) — Node-based tool from Vercel Labs that maps local apps to named `.localhost` URLs instead of ports. (summary from the issue)
- [portless v0.12.0](https://github.com/vercel-labs/portless/releases/tag/v0.12.0) — Release notes adding features for Tailscale users. (summary from the issue)
- [pnpm 11.0 Released](https://pnpm.io/blog/releases/11.0) — The full release: SQLite package index, native publishing, isolated global installs and default supply-chain protection. (summary from the issue)
- [Fresh 2.3](https://deno.com/blog/fresh-2.3) — Deno's full-stack framework adds WebSocket support, ships no JavaScript to pages that don't need it, and enables View Transitions with one attribute. (summary from the issue)
- [Honker](https://github.com/russellromney/honker) — Brings Postgres-style NOTIFY/LISTEN event delivery to SQLite without a daemon. (summary from the issue)
- [honker-node](https://www.npmjs.com/package/@russellthehippo/honker-node) — The Node.js package for Honker. (summary from the issue)
- [AVA 8.0](https://github.com/avajs/ava/releases/tag/v8.0.0) — Test runner release that goes fully ESM and adds `test.skipIf()` and `test.runIf()`. (summary from the issue)
- [Hono Node.js Adapter 2.0](https://github.com/honojs/node-server/releases/tag/v2.0.0) — Major adapter release with big performance gains for Hono on Node. (summary from the issue)
- [BWIP-JS 4.10](https://github.com/metafloor/bwip-js) — Pure JavaScript barcode generator for Node and browsers supporting over 100 barcode types. (summary from the issue)
- [BWIP-JS demo](https://bwip-js.metafloor.com/demo/demo.html) — Online demo of the barcode generator. (summary from the issue)
- [basic-ftp 6.0](https://github.com/patrickjuchli/basic-ftp) — FTP client for Node. (summary from the issue)
- [icc 4.0](https://github.com/lovell/icc) — Parser for ICC colour profiles. (summary from the issue)
- [Ora 9.4](https://github.com/sindresorhus/ora) — Terminal spinner library. (summary from the issue)
- [Mongoose 9.6](https://github.com/Automattic/mongoose/releases/tag/9.6.0) — Release of the MongoDB object modelling library. (summary from the issue)
- [Vine 4.4](https://vinejs.dev/docs/introduction) — Fast form data validation library for Node. (summary from the issue)

### Elsewhere in the ecosystem

- [An update on GitHub availability](https://github.blog/news-insights/company-news/an-update-on-github-availability/) — GitHub addresses two more incidents, one of which produced incorrect merge commits. (summary from the issue)
- [Ghostty leaving GitHub](https://mitchellh.com/writing/ghostty-leaving-github) — Mitchell Hashimoto explains that the Ghostty terminal project is moving off GitHub entirely. (summary from the issue)
- [Ubuntu 26.04 LTS released](https://discourse.ubuntu.com/t/ubuntu-26-04-resolute-raccoon-lts-released/80833) — Announcement of Ubuntu 26.04 "Resolute Raccoon", supported through 2031. (summary from the issue)
- [Datatype](https://franktisellano.github.io/datatype/) — A variable OpenType font that renders bar, sparkline or pie charts from plain text. (summary from the issue)
- [Datatype on Google Fonts](https://fonts.google.com/specimen/Datatype) — The font's Google Fonts page. (summary from the issue)
- [Cloudflare skills](https://github.com/cloudflare/skills) — Agent skills that help AI coding tools build on Cloudflare. (summary from the issue)
- [Agents can open Cloudflare accounts](https://blog.cloudflare.com/agents-stripe-projects/) — Cloudflare post on letting agents create their own accounts. (summary from the issue)

## Packages and tools

- [pnpm](https://pnpm.io/blog/releases/11.0) — Package manager; 11.0 adds a SQLite index, native publishing, isolated globals, default supply-chain protection and `pack-app`. · area: build-tooling
- [Node.js](https://github.com/nodejs/node/pull/62526) — Runtime; 26.0 with Temporal on by default slipped to May 5. · area: runtime
- [Perry](https://www.perryts.com/) — TypeScript-to-native-executable compiler. · area: build-tooling
- [Eleventy / Build Awesome](https://www.11ty.dev/) — Node static site generator, renamed and funding a Pro edition. · area: frontend-ui
- [portless](https://github.com/vercel-labs/portless) — Named local URLs instead of port numbers; 0.12 adds Tailscale features. · area: cli-terminal
- [Fresh](https://deno.com/blog/fresh-2.3) — Deno full-stack framework; 2.3 adds WebSockets and View Transitions. · area: web-frameworks
- [Honker](https://github.com/russellromney/honker) — NOTIFY/LISTEN semantics for SQLite. · area: databases-orms
- [@russellthehippo/honker-node](https://www.npmjs.com/package/@russellthehippo/honker-node) — Node bindings for Honker. · area: databases-orms
- [ava](https://github.com/avajs/ava/releases/tag/v8.0.0) — Test runner; 8.0 is ESM-only with `skipIf`/`runIf`. · area: testing
- [@hono/node-server](https://github.com/honojs/node-server/releases/tag/v2.0.0) — Hono's Node adapter; 2.0 is much faster. · area: web-frameworks
- [bwip-js](https://github.com/metafloor/bwip-js) — Barcode generator; 4.10 released. · area: utilities
- [basic-ftp](https://github.com/patrickjuchli/basic-ftp) — FTP client; 6.0 released. · area: http-networking
- [icc](https://github.com/lovell/icc) — ICC colour profile parser; 4.0 released. · area: utilities
- [ora](https://github.com/sindresorhus/ora) — Terminal spinner; 9.4 released. · area: cli-terminal
- [mongoose](https://github.com/Automattic/mongoose/releases/tag/9.6.0) — MongoDB ODM; 9.6 released. · area: databases-orms
- [VineJS](https://vinejs.dev/docs/introduction) — Form data validation library; 4.4 released. · area: data-validation
- [Ghostty](https://mitchellh.com/writing/ghostty-leaving-github) — Terminal emulator project leaving GitHub. · area: cli-terminal

## Worth learning next

- pnpm 11's default supply-chain protections and how they affect CI installs.
- Node Single Executable Applications for shipping internal CLIs and services.
- Postgres LISTEN/NOTIFY patterns for lightweight event delivery between services.

## Source

- Issue on the web: https://nodeweekly.com/issues/622
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ddeb87dba8e915)
