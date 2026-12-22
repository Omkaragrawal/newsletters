---
title: "Node Weekly #652: What happened to Node in 2026"
source: "Node Weekly"
date: 2026-12-17
topic: nodejs
tags: [node-weekly, nodejs-releases, npm-security, year-in-review, coding-agents]
link: "https://nodeweekly.com/issues/652"
gmail_thread: "1a284689818e8420"
---

## Summary

The last Node Weekly of 2026 is a month-by-month review of the Node year plus the ten most-clicked links. The main threads were supply-chain attacks and npm's response (staged publishing, install scripts off in npm 12, publish-time malware scanning), AI in and around Node core, rival runtimes (Bun's Rust rewrite, Deno and VoidZero joining Cloudflare), Node 26 and the switch to one major release a year. The newsletter returns on January 7, 2027 with a roundup of the year's libraries and tools.

## Key takeaways

- npm 12 (July) no longer runs dependencies' install scripts unless approved, the registry scans packages for malware at publish time, and staged publishing adds a review step before a release goes live; pnpm 11 waits 24 hours before installing a newly published version by default. Audit any build that relies on `postinstall`.
- Node now ships one major a year (Node 27 in 2027, 28 in 2028). Node 26 "Lithium" is the active LTS since October; Node 20 reached end of life in April.
- Node 26 enabled the Temporal API by default; 26.1 added experimental `node:ffi`, which 26.9 enabled by default along with a built-in benchmark runner; `node:sqlite` became stable in November; `require(esm)` became stable in 25.4 in January.
- V8 pointer compression can roughly halve Node's memory use, and a proposed "batched" HTTP mode could double serving throughput; James Snell also proposed green threads.
- Shai-Hulud returned in August through a compromised keyv release that spread to hundreds of packages, so lockfiles, minimum release age and install-script controls are now baseline hygiene.
- Node adopted an official AI use policy in August after a petition against AI-generated code in core.

## Links

### 2026 month by month

- [Node v25.4.0](https://nodejs.org/en/blog/release/v25.4.0) — Release that marked `require(esm)` stable. (not read: from issue text)
- [require(esm) in Node.js: from experiment to stability](https://joyeecheung.github.io/blog/2025/12/30/require-esm-in-node-js-from-experiment-to-stability/) — Joyee Cheung's history of how the feature came together. (not read: from issue text)
- [npm to implement staged publishing](https://socket.dev/blog/npm-to-implement-staged-publishing) — Socket on npm's plan to add a review step before packages go live. (not read: from issue text)
- [State of JS 2025: back-end frameworks](https://2025.stateofjs.com/en-US/libraries/back-end-frameworks/) — Express still led Node backend frameworks. (not read: from issue text)
- [State of JS 2026: back-end frameworks](https://2026.stateofjs.com/en-US/libraries/back-end-frameworks/) — This week's results, with Express still on top. (not read: from issue text)
- [We cut Node.js memory in half](https://blog.platformatic.dev/we-cut-nodejs-memory-in-half) — Matteo Collina on V8 pointer compression for Node. (not read: from issue text)
- [AdonisJS v7](https://adonisjs.com/blog/v7) — Major release of the full-stack TypeScript framework. (not read: from issue text)
- [No slop in Node.js core](https://github.com/indutny/no-slop-in-nodejs-core) — Fedor Indutny's petition to keep AI-generated code out of core, prompted by a 19K-line `node:vfs` PR. (not read: from issue text)
- [My personal skills for AI-assisted Node.js](https://adventures.nodeland.dev/archive/my-personal-skills-for-ai-assisted-nodejs/) — Matteo Collina's agent skills encoding how he writes Node code (also a top-10 link). (not read: from issue text)
- [Evolving the Node.js release schedule](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule) — The move to one major release per year. (not read: from issue text)
- [Discontinuing security bug bounties](https://nodejs.org/en/blog/announcements/discontinuing-security-bug-bounties) — Node paused its bounty after losing funding. (not read: from issue text)
- [pnpm 11](https://pnpm.io/blog/releases/11.0) — Adds a 24-hour minimum release age for installs by default. (not read: from issue text)
- [Node v26.0.0](https://nodejs.org/en/blog/release/v26.0.0) — Shipped two weeks late with Temporal on by default. (not read: from issue text)
- [Node v26.1.0](https://nodejs.org/en/blog/release/v26.1.0) — Added experimental `node:ffi`. (not read: from issue text)
- [A new look for Express](https://expressjs.com/en/blog/2026-05-18-a-new-look-for-express/) — Express's refreshed site and identity. (not read: from issue text)
- [npm staged publishing docs](https://docs.npmjs.com/staged-publishing) — Staged publishing went live in May. (not read: from issue text)
- [Upcoming breaking changes for npm v12](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/) — Announcement that install scripts would stop running by default. (not read: from issue text)
- [VoidZero joins Cloudflare](https://blog.cloudflare.com/voidzero-joins-cloudflare/) — The company behind Vite joined Cloudflare. (not read: from issue text)
- [Introducing Nub](https://nubjs.com/blog/introducing-nub) — Colin McDonnell's way to extend Node with new features. (not read: from issue text)
- [npm install-time security and GAT bypass2fa deprecation](https://github.blog/changelog/2026-07-08-npm-install-time-security-and-gat-bypass2fa-deprecation/) — npm 12 shipped with install scripts off (also a top-10 link). (not read: from issue text)
- [npm publish-time malware scanning](https://github.blog/changelog/2026-07-28-npm-publish-time-malware-scanning-and-dual-use-metadata/) — Registry scanning at publish time, whose delays still frustrate maintainers. (not read: from issue text)
- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) — The Go-based TypeScript compiler release. (not read: from issue text)
- [Bun in Rust](https://bun.com/blog/bun-in-rust) — Jarred Sumner on rewriting Bun in Rust. (not read: from issue text)
- [Shai-Hulud is back (August)](https://research.jfrog.com/post/shai-hulud-is-back-august/) — JFrog on the worm's return via a compromised keyv release. (not read: from issue text)
- [Node.js Interactive 2026](https://nodejs.org/en/blog/events/nodejs-interactive-2026) — The conference returned for the first time since 2019. (not read: from issue text)
- [Node.js AI guidelines](https://github.com/nodejs/node/blob/main/doc/contributing/ai-guidelines.md) — Node's official AI use policy for contributions. (not read: from issue text)
- [Bun Node test suite](https://bun.com/node-test-suite) — Bun 1.4 passing over 80% of Node's tests. (not read: from issue text)
- [npm global download trend](https://jonchurch.com/npm-global-trend/) — npm passed one trillion monthly downloads in September. (not read: from issue text)
- [Node v26.9.0](https://nodejs.org/en/blog/release/v26.9.0) — Enabled `node:ffi` by default and added a benchmark runner. (not read: from issue text)
- [A node:bench module](https://www.jasnell.me/posts/a-node-bench-module) — James Snell on Node's built-in benchmark runner. (not read: from issue text)
- [Node v26.13.0](https://nodejs.org/en/blog/release/v26.13.0) — Node 26 "Lithium" becomes the active LTS. (not read: from issue text)
- [Node v27.0.0-alpha.0.0.0](https://nodejs.org/en/blog/release/v27.0.0-alpha.0.0.0) — First Node 27 alpha under the annual schedule. (not read: from issue text)
- [Deno joins Cloudflare](https://deno.com/blog/cloudflare) — Deno's runtime gets a year of updates before a possible community handover. (not read: from issue text)
- [node:sqlite marked stable (PR #67654)](https://github.com/nodejs/node/pull/67654) — The built-in SQLite module reached stability. (not read: from issue text)
- [Green threads proposal (PR #67288)](https://github.com/nodejs/node/pull/67288) — James Snell's proposal for green threads in Node. (not read: from issue text)
- [Rebuilding the global town square from scratch](https://blog.x.com/en/engineering/rebuilding-the-global-town-square-from-scratch) — X rebuilding its web app on Fastify and Node 26. (not read: from issue text)
- [Batched HTTP mode (PR #68139)](https://github.com/nodejs/node/pull/68139) — Matteo Collina's proposal that could double Node HTTP throughput. (not read: from issue text)

### Top 10 links of 2026

- [replacements.fyi](https://replacements.fyi/) — e18e site that suggests lighter packages or built-in Node APIs to replace an npm dependency. (not read: from issue text)
- [Node.js built-ins that replaced npm packages](https://flaviocopes.com/node-builtins/) — Flavio Copes on 12 built-ins standing in for axios, dotenv, chalk and others, with gotchas. (not read: from issue text)
- [Domenic Denicola's agentic coding setup](https://domenic.me/agentic-coding-setup/) — jsdom's maintainer on working with agents using disposable VMs and Git worktrees. (not read: from issue text)
- [Follow a single HTTP request through its ~200ms life](https://200ms.thenodebook.com/#act-0-prologue) — Scroll-driven visualisation of a POST from browser to Node's event loop and the database. (not read: from issue text)
- [TermDOM](https://termdom.org/) — Build terminal UIs with HTML and CSS via a pure-JS DOM and layout engine. (not read: from issue text)
- [NodeBook](https://www.thenodebook.com/) — Ishtmeet Singh's in-depth guide to Node internals: event loop, V8, streams, module resolution. (not read: from issue text)
- [Node.js CLI apps best practices](https://github.com/lirantal/nodejs-cli-apps-best-practices) — Liran Tal's updated guidelines (now 41) for user-friendly CLI tools. (not read: from issue text)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — v12 disables dependency install scripts by default; registry adds staged publishing and publish-time malware scans. · area: security
- [pnpm](https://www.npmjs.com/package/pnpm) — v11 adds a 24-hour minimum release age before installing new versions. · area: build-tooling
- [express](https://www.npmjs.com/package/express) — Still the most-used Node backend framework in State of JS 2025 and 2026. · area: web-frameworks
- [fastify](https://www.npmjs.com/package/fastify) — Framework X is using to rebuild its web app on Node 26. · area: web-frameworks
- [@adonisjs/core](https://www.npmjs.com/package/@adonisjs/core) — AdonisJS v7 full-stack framework released in February. · area: web-frameworks
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 7.0, the Go-powered compiler, released in July. · area: build-tooling
- [keyv](https://www.npmjs.com/package/keyv) — Key-value storage package whose compromised release spread Shai-Hulud in August. · area: databases-orms
- [Bun](https://bun.com/) — Rewritten in Rust; 1.4 passes over 80% of Node's test suite. · area: runtime
- [Deno](https://deno.com/) — Runtime whose company joined Cloudflare in October. · area: runtime
- [Nub](https://nubjs.com/) — Tool to extend Node with new features. · area: runtime
- [replacements.fyi](https://replacements.fyi/) — Finds lighter or built-in replacements for npm packages. · area: utilities
- [TermDOM](https://termdom.org/) — Terminal UIs built with HTML and CSS. · area: cli-terminal

## Worth learning next

- Check your services for install-script dependencies and test them under npm 12's defaults; add a minimum release age to CI installs.
- Plan the Node 22/24 to 26 LTS upgrade: Temporal, stable `node:sqlite`, `require(esm)` and the new annual release cadence.
- Read NodeBook's event loop and streams chapters and the 200 ms request walkthrough to sharpen Node internals.

## Source

- Issue on the web: https://nodeweekly.com/issues/652
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a284689818e8420)
