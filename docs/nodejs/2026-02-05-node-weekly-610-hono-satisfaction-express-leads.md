---
title: "Node Weekly #610: Hono tops developer satisfaction, but Express still leads"
source: "Node Weekly"
date: 2026-02-05
topic: nodejs
tags: [node-weekly, web-frameworks, state-of-js, nodejs-releases, explicit-resource-management, security]
link: "https://nodeweekly.com/issues/610"
gmail_thread: "19c2e46050d36058"
---

## Summary

The State of JavaScript 2025 backend results show Express still the most used framework, NestJS growing fast and Hono leading on satisfaction. Node 25.6.0 lets `async_hooks` skip Promise tracking to cut overhead, adds per-run env injection to the test runner and speeds up TextEncoder, and vm2 users must upgrade for a critical sandbox escape. Articles cover moving from Chalk to `util.styleText`, explicit resource management, JSBin's three-day outage, and building Node on ARM64 Windows, with tools such as Croner 10, OTPAuth, log-update 7.1 and simple-ffmpegjs.

## Key takeaways

- State of JS 2025: Express leads usage, NestJS is rising quickly, Hono has the highest satisfaction.
- Node 25.6.0 lets `async_hooks` opt out of Promise tracking, reducing production overhead for tools that use it; it also adds per-run env injection in `node:test` and SIMD TextEncoder.
- vm2 had a critical sandbox escape; upgrade to 3.10.4 immediately, or better, avoid running untrusted code in-process.
- Node's built-in `util.styleText` covers most of Chalk's use, and a codemod automates the migration.
- `using` calls `Symbol.dispose`/`Symbol.asyncDispose` on scope exit, replacing many `try`/`finally` cleanup blocks.
- JSBin's outage came from a traffic spike on a single-CPU server, made worse by running Node 7: keep runtimes current even on hobby infrastructure.

## Links

### Top stories

- [The State of JavaScript 2025: Backend Frameworks](https://2025.stateofjs.com/en-US/libraries/back-end-frameworks/) — Survey results: Express leads, NestJS grows, Hono tops satisfaction. (summary from the issue)
- [Node.js 25.6.0 (Current) Released](https://nodejs.org/en/blog/release/v25.6.0) — `async_hooks` Promise-tracking opt-out, per-run test env injection, SIMD TextEncoder and Unicode 17 URL parsing. (summary from the issue)

### In brief

- [Node docs redesign preview](https://nodejs-api-docs-tooling.vercel.app/) — Sneak preview of the new design for Node's API docs. (summary from the issue)
- [doc-kit issues](https://github.com/nodejs/doc-kit/issues) — Where to report problems with the new docs. (summary from the issue)
- [The 214-character npm package name](https://bsky.app/profile/philippeserhal.com/post/3mdyrfhxwbk2b) — A 2012 package name grandfathered in far past today's 64-character limit. (summary from the issue)
- [Calling back to vm2 and escaping the sandbox](https://semgrep.dev/blog/2026/calling-back-to-vm2-and-escaping-sandbox/) — Semgrep's write-up of the critical vm2 vulnerability. (summary from the issue)
- [vm2 v3.10.4](https://github.com/patriksimek/vm2/releases/tag/v3.10.4) — The fixed vm2 release. (summary from the issue)
- [Zero-configuration support for Koa](https://vercel.com/changelog/zero-configuration-support-for-koa) — Vercel can now deploy Koa apps with no config. (summary from the issue)

### Articles

- [How to Migrate from Chalk to Node's styleText](https://nodejs.org/en/blog/migrations/chalk-to-styletext) — Replacing Chalk with the built-in `styleText`, with a codemod to automate it. (summary from the issue)
- [Explicit Resource Management in JavaScript](https://allthingssmitty.com/2026/02/02/explicit-resource-management-in-javascript/) — Matt Smith explains `using` and deterministic cleanup via `Symbol.dispose`. (summary from the issue)
- [Why JSBin Went Down for 3 Days](https://remysharp.com/2026/02/02/js-bin-down-in-2026) — Remy Sharp's post-mortem: a traffic spike on a single-CPU server, amplified by an ancient Node 7 runtime. (summary from the issue)
- [How to Tinker with Node.js Core on ARM64 Windows](https://joyeecheung.github.io/blog/2026/01/31/tinkering-with-nodejs-core-on-arm64-windows/) — Joyee Cheung's notes on toolchain gotchas when building Node on ARM64 Windows. (summary from the issue)
- [Environment variable access in Cypress v15.10.0+](https://www.cypress.io/blog/environment-variable-access-in-cypress-v15-10-0-migrating-to-cy-env-and-cypress-expose) — Migrating to `cy.env` and `Cypress.expose` after Cypress changed env var access. (summary from the issue)
- [Measuring SVG Rendering Time](https://www.phpied.com/measuring-svg-rendering-time/) — Stoyan Stefanov measures how long SVGs take to render using Node. (summary from the issue)

### Code and tools

- [Croner 10.0](https://croner.56k.guru/) — Runs functions on cron schedules and lists upcoming run times. (summary from the issue)
- [Croner 10.0.0 release](https://github.com/Hexagon/croner/releases/tag/10.0.0) — Full OCPS 1.4 compliance and more scheduling options. (summary from the issue)
- [OTPAuth](https://github.com/hectorm/otpauth) — TOTP and HOTP one-time password library for Node, Deno, Bun and browsers. (summary from the issue)
- [log-update 7.1](https://github.com/sindresorhus/log-update) — Overwrites previous terminal output for progress and animation; adds synchronized output. (summary from the issue)
- [ora](https://github.com/sindresorhus/ora) — Terminal spinner that also got an update. (summary from the issue)
- [Nanoclaw](https://github.com/gavrielc/nanoclaw) — A simpler personal Claude assistant that sandboxes itself with macOS native containers. (summary from the issue)
- [OpenClaw](https://openclaw.ai/) — The larger assistant project Nanoclaw is an alternative to. (summary from the issue)
- [simple-ffmpegjs](https://github.com/Fats403/simple-ffmpegjs) — Helper for video composition, transitions, text overlays and audio mixing without raw FFmpeg commands. (summary from the issue)
- [node-av](https://github.com/seydx/node-av) — Lower-level Node bindings to FFmpeg's C APIs. (summary from the issue)
- [node-hid v3.3.0](https://github.com/node-hid/node-hid) — Access USB HID devices other than keyboards and mice. (summary from the issue)
- [MongoDB Node.js Driver v7.1.0](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.1.0) — Release of the official MongoDB driver. (summary from the issue)
- [pg-boss 12.9.0](https://github.com/timgit/pg-boss) — Postgres-backed background jobs. (summary from the issue)
- [jsdom 28.0](https://github.com/jsdom/jsdom/releases/tag/28.0.0) — Pure JavaScript implementation of web standards. (summary from the issue)
- [WebDAV v5.9.0](https://github.com/perry-mitchell/webdav-client) — WebDAV client library. (summary from the issue)

### Elsewhere in the ecosystem

- [Deno Deploy is GA](https://deno.com/blog/deno-deploy-is-ga) — Deno Deploy is generally available and can run Node projects too. (summary from the issue)
- [Introducing Deno Sandbox](https://deno.com/blog/introducing-deno-sandbox) — Programmatic microVMs for running code securely. (summary from the issue)
- [Node 18 on an iPhone claim](https://news.ycombinator.com/item?id=46761266) — An unverified Hacker News claim of compiling Node 18 to run Claude Code natively on an iPhone. (summary from the issue)
- [Amazon EC2 C8id, M8id and R8id instances](https://aws.amazon.com/blogs/aws/amazon-ec2-c8id-m8id-and-r8id-instances-with-up-to-22-8-tb-local-nvme-storage-are-generally-available/) — New instances with up to 22.8TB of local NVMe storage. (summary from the issue)
- [A Percise Parser](https://thedailywtf.com/articles/a-percise-parser) — The Daily WTF on how not to parse numbers in JavaScript. (summary from the issue)
- [Recent 0-days in Node.js and React were found by an AI](https://winfunc.com/blog/recent-0-days-in-nodejs-and-react-were-found-by-an-ai) — How AI was used to find recent Node and React vulnerabilities. (summary from the issue)

## Packages and tools

- [express](https://www.npmjs.com/package/express) — Most-used Node backend framework in State of JS 2025. · area: web-frameworks
- [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) — NestJS, growing quickly in the survey. · area: web-frameworks
- [hono](https://www.npmjs.com/package/hono) — Web framework with top developer satisfaction. · area: web-frameworks
- [Node.js](https://nodejs.org/en/blog/release/v25.6.0) — Runtime; 25.6.0 cuts `async_hooks` overhead and speeds TextEncoder. · area: runtime
- [vm2](https://github.com/patriksimek/vm2) — In-process sandbox; 3.10.4 fixes a critical escape. · area: security
- [koa](https://www.npmjs.com/package/koa) — Web framework now deployable on Vercel with zero config. · area: web-frameworks
- [chalk](https://www.npmjs.com/package/chalk) — Terminal styling library replaceable with `util.styleText`. · area: cli-terminal
- [Cypress](https://www.cypress.io/blog/environment-variable-access-in-cypress-v15-10-0-migrating-to-cy-env-and-cypress-expose) — E2E testing tool; 15.10 changes env var access. · area: testing
- [croner](https://github.com/Hexagon/croner/releases/tag/10.0.0) — Cron scheduler; 10.0 adds OCPS 1.4 compliance. · area: utilities
- [otpauth](https://github.com/hectorm/otpauth) — HOTP/TOTP library. · area: security
- [log-update](https://github.com/sindresorhus/log-update) — Terminal output overwriting; 7.1 adds synchronized output. · area: cli-terminal
- [ora](https://github.com/sindresorhus/ora) — Terminal spinner; updated. · area: cli-terminal
- [Nanoclaw](https://github.com/gavrielc/nanoclaw) — Containerised personal Claude assistant. · area: ai-llm
- [simple-ffmpegjs](https://github.com/Fats403/simple-ffmpegjs) — High-level FFmpeg helper. · area: utilities
- [node-av](https://github.com/seydx/node-av) — FFmpeg C API bindings. · area: utilities
- [node-hid](https://github.com/node-hid/node-hid) — USB HID access; 3.3.0 released. · area: utilities
- [mongodb](https://github.com/mongodb/node-mongodb-native/releases/tag/v7.1.0) — Official MongoDB driver; 7.1.0 released. · area: databases-orms
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres job queue; 12.9.0 released. · area: messaging-queues
- [jsdom](https://github.com/jsdom/jsdom/releases/tag/28.0.0) — DOM implementation; 28.0 released. · area: testing
- [webdav](https://github.com/perry-mitchell/webdav-client) — WebDAV client; 5.9.0 released. · area: http-networking
- [Deno Deploy](https://deno.com/blog/deno-deploy-is-ga) — Hosting platform, now GA, running Deno and Node projects. · area: devops-infra
- [Deno Sandbox](https://deno.com/blog/introducing-deno-sandbox) — Programmatic microVMs for secure code execution. · area: security

## Worth learning next

- Compare Hono, Fastify and NestJS for new backend services against an existing Express codebase.
- Safer ways to run untrusted code than in-process sandboxes (isolates, microVMs, containers).
- `async_hooks` and AsyncLocalStorage overhead in production tracing.

## Source

- Issue on the web: https://nodeweekly.com/issues/610
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19c2e46050d36058)
