---
title: "Node Weekly #634: Domenic Denicola's modern dev setup"
source: "Node Weekly"
date: 2026-07-23
topic: nodejs
tags: [node-weekly, prototype-pollution, supply-chain-security, sqlite, ai-agents, security-releases]
link: "https://nodeweekly.com/issues/634"
gmail_thread: "19f9039841f0d7c9"
---

## Summary

Matteo Collina explains why Node core rejects prototype pollution reports, and Domenic Denicola shares his agentic coding setup built on disposable VMs, Tailscale and worktrees. Node announces July 27 security releases, Bun teases 1.4's big compatibility jump, and Microsoft shows how the AsyncAPI attackers moved payloads to import time once install scripts were blocked. better-sqlite3 13 moves to N-API, and Execa 10, eslint-package-json and BotKit lead the tools.

## Key takeaways

- Node core treats prototype pollution as out of scope: every report assumes an attacker can already write to `Object.prototype`, so the fix belongs in application code.
- Security releases for Node 26.x, 24.x and 22.x were scheduled for July 27 to fix a HIGH severity issue.
- With install scripts blocked, the AsyncAPI compromise delivered its payload at import time, so script blocking alone is not enough.
- LLMs keep inventing npm package names; Socket found 53 slopsquatting targets across five popular models.
- better-sqlite3 13.0 moves to N-API so prebuilt binaries work across Node and Electron versions, and adds `db.explain()`.
- pnpm 11.11-11.14 adds native workspace release management and a `doctor` command; ESLint ships official codemods for v8-to-v9 and v9-to-v10 migrations.

## Links

### Featured

- [No, We Can't Harden Node.js Against Prototype Pollution](https://adventures.nodeland.dev/archive/no-we-cant-harden-nodejs-against-prototype/) — Matteo Collina explains why the Node team rejects prototype pollution reports against core. (summary from the issue)
- [Domenic Denicola's Agentic Coding Setup](https://domenic.me/agentic-coding-setup/) — The developer's workflow with disposable VMs, Tailscale and worktrees. (summary from the issue)
- [You're Missing the Point of Promises](https://domenic.me/youre-missing-the-point-of-promises/) — Domenic's classic article on promises, linked for context. (summary from the issue)
- [jsdom](https://github.com/jsdom/jsdom) — The pure-JS DOM implementation Domenic is known for. (summary from the issue)

### In brief

- [July 2026 security releases](https://nodejs.org/en/blog/vulnerability/july-2026-security-releases) — Advance notice of releases for Node 26.x, 24.x and 22.x fixing a HIGH severity issue. (summary from the issue)
- [OpenJS Foundation contributor ranking](https://insights.linuxfoundation.org/collection/details/ojsf/contributors?timeRange=past365days&start=2025-07-23&end=2026-07-23) — LFX Insights ranks top contributors across OpenJS projects over the past year, with Matteo Collina first. (summary from the issue)
- [OpenJS projects](https://openjsf.org/projects) — The projects hosted by the OpenJS Foundation. (summary from the issue)
- [Bun 1.4 teaser](https://x.com/bunjavascript/status/2079863261630267773) — The Bun team promises its biggest Node compatibility jump since 1.0. (summary from the issue)
- [pnpm 11.11 to 11.14](https://pnpm.io/blog/releases/11.11-11.14) — Adds native workspace release management, a `doctor` command and more. (summary from the issue)
- [ESLint codemod migrations](https://eslint.org/blog/2026/07/eslint-codemod-migrations/) — Official codemods automate v8-to-v9 and v9-to-v10 migrations. (summary from the issue)
- [better-sqlite3 13.0.0 release](https://github.com/WiseLibs/better-sqlite3/releases/tag/v13.0.0) — Moves to N-API so prebuilds work across Node and Electron versions, and adds `db.explain()` and `preparedStatement.toString()`. (summary from the issue)

### Articles

- [Unpacking the AsyncAPI npm Supply Chain Compromise](https://www.microsoft.com/en-us/security/blog/2026/07/15/unpacking-asyncapi-npm-supply-chain-compromise-import-time-payload-delivery/) — Microsoft Security shows attackers delivering payloads at import time instead of via install scripts. (summary from the issue)
- [53 Slopsquatting Targets Across 5 Popular LLMs](https://socket.dev/blog/slopsquatting-targets-across-frontier-llms) — Sarah Gooding reports on npm package names LLMs keep inventing. (summary from the issue)
- [Running Background Jobs in Node.js with BullMQ](https://flaviocopes.com/nodejs-background-jobs-bullmq/) — Flavio Copes's guide to background jobs with BullMQ. (summary from the issue)

### Code and tools

- [Execa 10.0](https://github.com/sindresorhus/execa) — The process execution library trims its API, adds stream conversion and a `killDescendants` option. (summary from the issue)
- [Execa v10.0.0 release](https://github.com/sindresorhus/execa/releases/tag/v10.0.0) — Release notes for v10. (summary from the issue)
- [eslint-package-json](https://github.com/sindresorhus/eslint-package-json) — ESLint rules that catch, and often auto-fix, `package.json` mistakes. (summary from the issue)
- [BotKit](https://botkit.fedify.dev/) — Fedify's framework for self-hosted ActivityPub bots that Mastodon users can follow. (summary from the issue)
- [Nub 0.5 release](https://github.com/nubjs/nub/releases/tag/v0.5.0) — Adds `nub init` for scaffolding projects. (summary from the issue)
- [Introducing Nub](https://nubjs.com/blog/introducing-nub) — The original Nub announcement. (summary from the issue)
- [odiff 4.5](https://github.com/dmtrKovalenko/odiff) — SIMD image comparison written in Zig, with Node bindings. (summary from the issue)
- [node-html-to-image 6.2](https://github.com/frinyvonnick/node-html-to-image) — Generates images from HTML. (summary from the issue)
- [find-my-way 9.7](https://github.com/delvedor/find-my-way) — The radix-tree HTTP router used by Fastify. (summary from the issue)
- [Gitify 7.0](https://github.com/gitify-app/gitify) — An Electron menu bar app for Git notifications. (summary from the issue)
- [Verdaccio 6.8.0 release](https://github.com/verdaccio/verdaccio/releases/tag/v6.8.0) — The self-hostable private npm proxy registry. (summary from the issue)
- [Piscina 5.3](https://github.com/piscinajs/piscina) — A worker thread pool for Node. (summary from the issue)
- [Prisma 7.9.0 release](https://github.com/prisma/prisma/releases/tag/7.9.0) — A new Prisma ORM release. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; July security releases for 26.x, 24.x and 22.x. · area: runtime
- [jsdom](https://github.com/jsdom/jsdom) — Pure-JS DOM implementation. · area: testing
- [Bun](https://bun.com/) — Runtime; 1.4 promises a big Node compatibility jump. · area: runtime
- [pnpm](https://pnpm.io/) — Package manager; 11.11-11.14 add workspace releases and a doctor command. · area: build-tooling
- [eslint](https://www.npmjs.com/package/eslint) — Linter with official migration codemods. · area: build-tooling
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite library; 13.0 moves to N-API and adds db.explain(). · area: databases-orms
- [bullmq](https://www.npmjs.com/package/bullmq) — Redis-backed job queue for background jobs. · area: messaging-queues
- [execa](https://github.com/sindresorhus/execa) — Process execution; 10.0 adds stream conversion and killDescendants. · area: cli-terminal
- [eslint-package-json](https://github.com/sindresorhus/eslint-package-json) — ESLint rules for package.json files. · area: build-tooling
- [BotKit](https://botkit.fedify.dev/) — Framework for standalone ActivityPub bots. · area: utilities
- [Nub](https://nubjs.com/) — Node-augmenting toolkit; 0.5 adds nub init. · area: runtime
- [odiff](https://github.com/dmtrKovalenko/odiff) — Fast image diffing with Node bindings; 4.5 released. · area: testing
- [node-html-to-image](https://github.com/frinyvonnick/node-html-to-image) — HTML to image generation; 6.2 released. · area: utilities
- [find-my-way](https://github.com/delvedor/find-my-way) — Radix-tree HTTP router; 9.7 released. · area: http-networking
- [Gitify](https://github.com/gitify-app/gitify) — Menu bar app for Git notifications; 7.0 released. · area: utilities
- [verdaccio](https://github.com/verdaccio/verdaccio) — Private npm proxy registry; 6.8 released. · area: devops-infra
- [piscina](https://github.com/piscinajs/piscina) — Worker thread pool; 5.3 released. · area: runtime
- [prisma](https://github.com/prisma/prisma) — ORM; 7.9 released. · area: databases-orms

## Worth learning next

- Defensive patterns against prototype pollution in application code (null-prototype objects, schema validation, `Object.hasOwn`).
- Import-time malware and why runtime permissions matter after npm 12's script blocking.

## Source

- Issue on the web: https://nodeweekly.com/issues/634
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f9039841f0d7c9)
