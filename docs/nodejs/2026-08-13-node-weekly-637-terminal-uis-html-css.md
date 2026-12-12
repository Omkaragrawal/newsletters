---
title: "Node Weekly #637: Building terminal UIs with HTML and CSS"
source: "Node Weekly"
date: 2026-08-13
topic: nodejs
tags: [node-weekly, terminal-ui, fastify, nodejs-releases, deprecations, ai-agents]
link: "https://nodeweekly.com/issues/637"
gmail_thread: "19ffc4e189b4252b"
---

## Summary

TermDOM brings a DOM, CSS cascade and layout engine to the terminal so TUIs can be built with HTML and CSS, and Fastify 6.0 enters alpha as a cleanup release that needs Node 24. Short items cover Matteo Collina's triage of AI-generated security reports, a proposed runtime deprecation of `node:domain` in Node 27, and out-of-memory reports after upgrading to Node 24.19.0. Articles cover the outbox pattern and Hono's internals, and DeepSeek ships a Node-powered agent harness.

## Key takeaways

- Fastify 6.0 alpha requires Node 24 and is mostly cleanup, so it's ready for early testing.
- Several teams saw out-of-memory crashes after moving from Node 24.18.1 to 24.19.0, and rolling back fixed them; the cause was unconfirmed at the time.
- `node:domain`, doc-deprecated since 2015, may become runtime-deprecated in Node 27; speak up if you still use it.
- Vercel offers one-click upgrades from deprecated Node versions, and new Node 20 builds fail after October 1.
- The outbox pattern keeps a database write and a message-queue publish consistent without dual writes.
- A common key-filtering TypeScript pattern can collapse a middleware return type to `{}` by leaking `undefined` for optional properties.

## Links

### Featured

- [TermDOM](https://termdom.org/) — Brian Kim's DOM, cascade and layout engine that renders HTML and CSS to the terminal; the official TodoMVC runs after a stylesheet swap. (summary from the issue)
- [Ink](https://github.com/vadimdemedes/ink) — The React-based TUI library, mentioned for comparison. (summary from the issue)
- [TermDOM TodoMVC example](https://github.com/bikeshaving/termdom/blob/main/examples/todomvc.ts) — The TodoMVC app running in a terminal. (summary from the issue)
- [Fastify 6.0.0-alpha.0](https://github.com/fastify/fastify/releases/tag/v6.0.0-alpha.0) — Fastify v6 reaches alpha as a cleanup release that requires Node 24. (summary from the issue)
- [Fastify](https://fastify.dev/) — The framework's homepage. (summary from the issue)
- [Fastify's growth and success](https://openjsf.org/blog/fastifys-growth-and-success) — OpenJS post linked on Fastify's version support plans. (summary from the issue)
- [Fastify issue #6834](https://github.com/fastify/fastify/issues/6834) — Background discussion for the v6 plan. (summary from the issue)

### In brief

- [Triaging the AI Horde](https://adventures.nodeland.dev/archive/triaging-the-ai-horde/) — Matteo Collina on handling 20-40 security reports a week, many AI-generated. (summary from the issue)
- [Bun](https://bun.com/) — Bun 1.4 looks close, with Node compatibility as its headline feature. (summary from the issue)
- [Bun 1.4 teaser post](https://x.com/bunjavascript/status/2087436767054213517) — The Bun team's teaser. (summary from the issue)
- [Bun blog](https://bun.com/blog) — Where the release post will appear. (summary from the issue)
- [node:domain docs](https://nodejs.org/api/domain.html) — The module that may become runtime-deprecated in Node 27. (summary from the issue)
- [Node PR #65074](https://github.com/nodejs/node/pull/65074) — The PR proposing runtime deprecation of `node:domain`. (summary from the issue)
- [Node issue #65110: OOM after 24.19.0](https://github.com/nodejs/node/issues/65110) — Reports of out-of-memory crashes after upgrading from 24.18.1, fixed by rolling back. (summary from the issue)
- [One-click upgrade for deprecated Node.js versions](https://vercel.com/changelog/one-click-upgrade-for-deprecated-node-js-versions) — Vercel's upgrade button; new Node 20 builds fail after October 1. (summary from the issue)

### Articles

- [Adding a Second Middleware Broke Our TypeScript Types](https://www.inngest.com/blog/adding-a-second-middleware-broke-our-typescript-types) — Inngest's Linell Bonnette traces a return type collapsing to `{}` to a key-filtering pattern that leaks `undefined`. (summary from the issue)
- [5 Useful npx Helpers](https://meiert.com/blog/5-npx-helpers/) — Jens Oliver Meiert's five `npx` tools for spell checking, project clean-up and similar chores. (summary from the issue)
- [Fixing the Dual-Write Problem in Node.js with the Outbox Pattern](https://www.freecodecamp.org/news/how-to-fix-the-dual-write-problem-in-node-js-with-the-outbox-pattern/) — Gabor Koos keeps a database and a message queue in sync with an outbox table. (summary from the issue)
- [A Deep Dive into How Hono Is Built](https://flaviocopes.com/how-hono-is-built/) — Flavio Copes tours Hono's internal architecture. (summary from the issue)

### Code and tools

- [DeepSeek Harness](https://deepseek.com/harness/en/) — DeepSeek's Node-powered, Claude Code-style agent harness that runs as a web UI and is built as Cordis plugins. (summary from the issue)
- [Cordis](https://github.com/cordiverse/cordis) — The plugin framework the harness is built on. (summary from the issue)
- [DeepSeek Harness repo](https://github.com/deepseek-ai/deepseek-harness) — Source for the harness. (summary from the issue)
- [unbash](https://github.com/webpro-nl/unbash) — Lars Kappert's zero-dependency bash parser producing a typed AST; it is the parser Knip uses. (summary from the issue)
- [Knip](https://knip.dev) — The tool for finding unused files, dependencies and exports. (summary from the issue)
- [njsscan 1.0](https://github.com/ajinabraham/njsscan) — A zero-config, pip-installable SAST scanner for Node with about 70 semgrep-based rules. (summary from the issue)
- [Hucre 1.0](https://github.com/productdevbook/hucre) — A zero-dependency spreadsheet engine supporting images, hyperlinks, passwords and tables. (summary from the issue)
- [NodeBB 4.15.0 release](https://github.com/NodeBB/NodeBB/releases/tag/v4.15.0) — Many bug fixes and better fediverse support for the forum software. (summary from the issue)
- [NodeBB demo](https://try.nodebb.org/) — A demo forum. (summary from the issue)
- [smol-toml 1.8](https://github.com/squirrelchat/smol-toml) — A small, fast TOML 1.1 parser and serialiser. (summary from the issue)
- [BullMQ 6.1](https://github.com/taskforcesh/bullmq) — A distributed queue backed by Redis or Postgres. (summary from the issue)
- [swift-node 0.1.2](https://github.com/biw/swift-node) — Write the native part of a Node module in Swift. (summary from the issue)
- [Vitest 5.0.0-rc.1](https://github.com/vitest-dev/vitest/releases/tag/v5.0.0-rc.1) — A release candidate for Vitest 5. (summary from the issue)

## Packages and tools

- [TermDOM](https://termdom.org/) — DOM and CSS layout engine rendering to the terminal. · area: cli-terminal
- [ink](https://github.com/vadimdemedes/ink) — React renderer for terminal UIs. · area: cli-terminal
- [fastify](https://github.com/fastify/fastify) — Web framework; 6.0 alpha requires Node 24. · area: web-frameworks
- [Bun](https://bun.com/) — Runtime; 1.4 nearing release. · area: runtime
- [Node.js](https://nodejs.org/) — Runtime; node:domain may be runtime-deprecated in 27, OOM reports in 24.19.0. · area: runtime
- [Vercel](https://vercel.com/changelog/one-click-upgrade-for-deprecated-node-js-versions) — Hosting platform with one-click Node upgrades. · area: devops-infra
- [hono](https://www.npmjs.com/package/hono) — Small web-standards framework whose internals are explained. · area: web-frameworks
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) — Node-powered agent harness with a web UI. · area: ai-llm
- [cordis](https://github.com/cordiverse/cordis) — Plugin framework used by DeepSeek Harness. · area: utilities
- [unbash](https://github.com/webpro-nl/unbash) — Zero-dependency bash parser with a typed AST. · area: utilities
- [knip](https://knip.dev) — Finds unused files, dependencies and exports. · area: build-tooling
- [njsscan](https://github.com/ajinabraham/njsscan) — Semgrep-based SAST scanner for Node; 1.0 released. · area: security
- [hucre](https://github.com/productdevbook/hucre) — Zero-dependency spreadsheet engine; 1.0 released. · area: utilities
- [NodeBB](https://github.com/NodeBB/NodeBB) — Node forum software; 4.15.0 improves fediverse support. · area: web-frameworks
- [smol-toml](https://github.com/squirrelchat/smol-toml) — TOML 1.1 parser; 1.8 released. · area: utilities
- [bullmq](https://github.com/taskforcesh/bullmq) — Redis or Postgres backed queue; 6.1 released. · area: messaging-queues
- [swift-node](https://github.com/biw/swift-node) — Native Node modules in Swift. · area: build-tooling
- [vitest](https://github.com/vitest-dev/vitest) — Test runner; 5.0 RC released. · area: testing

## Worth learning next

- The transactional outbox pattern for services that write to a database and publish events.
- Watch heap usage after LTS minor upgrades and keep a quick rollback path.

## Source

- Issue on the web: https://nodeweekly.com/issues/637
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19ffc4e189b4252b)
