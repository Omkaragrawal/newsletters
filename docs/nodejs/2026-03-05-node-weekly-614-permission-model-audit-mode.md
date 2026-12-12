---
title: "Node Weekly #614: Node 25.8 adds permission model audit mode"
source: "Node Weekly"
date: 2026-03-05
topic: nodejs
tags: [node-weekly, nodejs-releases, permission-model, streams, release-schedule, fastify]
link: "https://nodeweekly.com/issues/614"
gmail_thread: "19cbf14acf0dd4be"
---

## Summary

The Node team previewed a plan for one major release a year, dropping the odd/even split so every release becomes LTS after a period of alpha and current status. Node 25.8 adds `--permission-audit`, which runs the permission model in warn-only mode so apps can be audited before enforcement. James Snell argues for a better streams API than Web Streams, the Drizzle team joins PlanetScale, and tools include VMPrint, Dinero.js 2.0, Bun 1.3.10, Unbarrelify and Fastify 5.8 with handler-level timeouts.

## Key takeaways

- `node --permission-audit` (Node 25.8) logs permission-model violations without blocking them, a safe first step before enforcing `--permission`.
- The proposed schedule: one major per year, no odd/even split, every release becoming LTS; it was a preview until April.
- James Snell's proposed streams design targets the usability and performance problems of Web Streams, with a Node PR open for discussion.
- Fastify 5.8 adds per-handler timeouts and works with Pino v9 and v10.
- Dinero.js 2.0 is a full, tree-shakeable rewrite of the immutable money library, useful for handling currency without float errors.
- OpenJS launched a programme to help enterprises move off end-of-life Node versions.
- Unbarrelify, from the Knip authors, removes barrel files from JS/TS projects.

## Links

### Top stories

- [Evolving the Node.js Release Schedule: A Work in Progress](https://nodejs-org-git-fork-ulisesgascon-release-announcement-openjs.vercel.app/en/blog/announcements/evolving-the-nodejs-release-schedule) — Preview of the plan for one major a year, ending the odd/even split and making every release LTS after alpha and current phases. (summary from the issue)
- [Node.js 25.8.0 (Current) Released](https://nodejs.org/en/blog/release/v25.8.0) — Maintenance release that adds the `--permission-audit` flag. (summary from the issue)
- [PR: --permission-audit](https://github.com/nodejs/node/pull/61869) — The change that runs the permission model in warning-only mode. (summary from the issue)

### In brief

- [OpenJS Node.js LTS upgrade program](https://openjsf.org/blog/nodejs-lts-upgrade-program) — A programme to help enterprises migrate off legacy and end-of-life Node. (summary from the issue)
- [Inquirer.js internationalization](https://github.com/SBoudrias/Inquirer.js?tab=readme-ov-file#internationalization-i18n) — A new i18n package for writing CLI prompts in other languages. (summary from the issue)
- [Drizzle joins PlanetScale](https://planetscale.com/blog/drizzle-joins-planetscale) — The Drizzle ORM team joins the cloud database company. (summary from the issue)

### Articles

- [We Deserve a Better Streams API for JavaScript](https://blog.cloudflare.com/a-better-web-streams-api/) — James Snell proposes an alternative to Web Streams that avoids its usability and performance problems. (summary from the issue)
- [PR: new streams API discussion](https://github.com/nodejs/node/pull/62066) — The Node PR opened to discuss the proposal. (summary from the issue)
- [Upgrading OpenClaw on NVIDIA's Jetson Nano with Node 22](https://brtkwr.com/posts/2026-03-02-upgrading-openclaw-to-latest-node22-on-jetson-nano/) — Getting Node 22 onto a Jetson Nano took a 27-hour compile and a patch. (summary from the issue)
- [Proxying Fetch Requests in Server-Side JavaScript](https://humanwhocodes.com/blog/2026/03/proxying-fetch-requests-server-side-javascript/) — Nicholas Zakas on routing server-side `fetch` through proxies. (summary from the issue)
- [Why I Chose Electron Over Native (And I'd Do It Again)](https://syntax.fm/show/983/why-i-chose-electron-over-native-and-i-d-do-it-again) — A Syntax podcast episode defending Electron for desktop apps. (summary from the issue)

### Code and tools

- [VMPrint](https://github.com/cosmiciron/vmprint) — Pure JavaScript typesetting engine that produces identical PDF layout from identical input. (summary from the issue)
- [VMPrint sample PDF](https://github.com/cosmiciron/vmprint/blob/main/documents/readme-assets/readme.pdf) — Example output from the engine. (summary from the issue)
- [Dinero.js 2.0](https://www.dinerojs.com/) — Immutable library for creating, calculating and formatting money values. (summary from the issue)
- [Dinero.js v2.0.0 release](https://github.com/dinerojs/dinero.js/releases/tag/v2.0.0) — The full rewrite with a tree-shakeable functional API. (summary from the issue)
- [Bun v1.3.10](https://bun.com/blog/bun-v1.3.10) — Rewritten REPL, `--compile --target=browser` for self-contained HTML, and full TC39 decorators. (summary from the issue)
- [Unbarrelify](https://github.com/webpro-nl/unbarrelify/) — ESM-only tool that removes barrel files from JS/TS codebases. (summary from the issue)
- [Knip](https://knip.dev/) — The unused-code finder from the same authors. (summary from the issue)
- [Fastify 5.8](https://github.com/fastify/fastify/releases/tag/v5.8.0) — Adds handler-level timeouts and Pino v9/v10 compatibility. (summary from the issue)
- [Fastify PR: handler timeouts](https://github.com/fastify/fastify/pull/6521) — The pull request adding per-handler timeouts. (summary from the issue)
- [GramIO 0.7](https://gramio.dev/) — Telegram bot framework supporting Bot API 9.5. (summary from the issue)
- [mp3tag.js 3.16](https://mp3tag.js.org/) — Reads, writes and removes ID3 tags in MP3, MP4/M4A, AIFF and AAC files. (summary from the issue)
- [sax-js 1.5](https://github.com/isaacs/sax-js) — SAX-style streaming XML and HTML parser. (summary from the issue)
- [jose 6.2](https://github.com/panva/jose) — JSON Object Signing and Encryption library (JWT, JWS, JWE, JWK). (summary from the issue)
- [NodeBB 4.9](https://github.com/NodeBB/NodeBB/releases/tag/v4.9.0) — Node-based forum software release. (summary from the issue)
- [AVA 7.0](https://github.com/avajs/ava) — Major release of the AVA test runner. (summary from the issue)

### Elsewhere in the ecosystem

- [Seven years to TypeScript](https://www.patreon.com/posts/seven-years-to-typescript-152144830) — Patreon's account of its long JavaScript-to-TypeScript migration and tooling choices. (summary from the issue)
- [npmx.dev](https://npmx.dev/) — A fast new browser for the npm registry, now in alpha. (summary from the issue)
- [npmx alpha release](https://npmx.dev/blog/alpha-release) — Announcement of the alpha. (summary from the issue)
- [Packaging a Gleam App Into a Single Executable](https://www.dhzdhd.dev/blog/gleam-executable) — Using the executable builders in Deno, Bun and Node for a non-JavaScript language. (summary from the issue)
- [Kindle bus arrival display](https://www.mariannefeng.com/portfolio/kindle/) — Marianne Feng repurposes an old Kindle to show bus times, with Node in the pipeline. (summary from the issue)
- [Uptime Kuma](https://github.com/louislam/uptime-kuma) — Self-hosted uptime monitoring built on Node, deployable with Docker. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v25.8.0) — Runtime; 25.8 adds `--permission-audit`. · area: runtime
- [@inquirer/prompts](https://github.com/SBoudrias/Inquirer.js?tab=readme-ov-file#internationalization-i18n) — Inquirer.js CLI prompts; adds an i18n package. · area: cli-terminal
- [drizzle-orm](https://www.npmjs.com/package/drizzle-orm) — TypeScript ORM whose team joined PlanetScale. · area: databases-orms
- [vmprint](https://github.com/cosmiciron/vmprint) — Deterministic PDF typesetting in pure JS. · area: utilities
- [dinero.js](https://github.com/dinerojs/dinero.js/releases/tag/v2.0.0) — Money library; 2.0 is a functional rewrite. · area: utilities
- [Bun](https://bun.com/blog/bun-v1.3.10) — Runtime; 1.3.10 rewrites the REPL and adds browser-target compile. · area: runtime
- [unbarrelify](https://github.com/webpro-nl/unbarrelify/) — Barrel file remover. · area: build-tooling
- [knip](https://knip.dev/) — Unused files, exports and dependencies finder. · area: build-tooling
- [fastify](https://github.com/fastify/fastify/releases/tag/v5.8.0) — Web framework; 5.8 adds handler timeouts. · area: web-frameworks
- [pino](https://www.npmjs.com/package/pino) — Fast JSON logger; v9 and v10 work with Fastify 5.8. · area: observability
- [GramIO](https://gramio.dev/) — Telegram bot framework; 0.7 released. · area: utilities
- [mp3tag.js](https://mp3tag.js.org/) — Audio metadata editor; 3.16 released. · area: utilities
- [sax](https://github.com/isaacs/sax-js) — Streaming XML parser; 1.5 released. · area: utilities
- [jose](https://github.com/panva/jose) — JWT/JOSE library; 6.2 released. · area: security
- [NodeBB](https://github.com/NodeBB/NodeBB/releases/tag/v4.9.0) — Forum software; 4.9 released. · area: web-frameworks
- [ava](https://github.com/avajs/ava) — Test runner; 7.0 released. · area: testing
- [npmx](https://npmx.dev/) — npm registry browser, in alpha. · area: build-tooling
- [Uptime Kuma](https://github.com/louislam/uptime-kuma) — Self-hosted uptime monitor. · area: observability

## Worth learning next

- Roll out the Node permission model to a service in audit mode and review what it would block.
- Per-route timeouts in Fastify for webhook and payment endpoints.
- Decimal-safe money handling in JavaScript (Dinero.js, integer minor units).

## Source

- Issue on the web: https://nodeweekly.com/issues/614
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19cbf14acf0dd4be)
