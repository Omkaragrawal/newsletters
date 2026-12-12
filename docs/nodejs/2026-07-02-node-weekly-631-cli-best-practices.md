---
title: "Node Weekly #631: 37 CLI best practices for Node devs"
source: "Node Weekly"
date: 2026-07-02
topic: nodejs
tags: [node-weekly, cli, open-source-contribution, npm, typescript, electron]
link: "https://nodeweekly.com/issues/631"
gmail_thread: "19f23c6981d19c38"
---

## Summary

Liran Tal refreshes his 37 best practices for building Node CLI apps, and the Node project publishes a guide for landing a first core contribution. npm locks high-impact accounts after sensitive changes and makes its linked install strategy stable, Nub becomes a single binary with a web-standard `Worker`, and a post explains why Drizzle ORM couldn't publish for a month. Tools include Node-GTK 4, Vercel AI SDK 7 and Electron 43, plus Deno 2.9 and Fastify 5.9.

## Key takeaways

- npm puts maintainers of the most popular packages into a 72-hour read-only mode after an email change or 2FA recovery-code use.
- npm 11.18.0 makes the "linked" install strategy stable: packages are linked from a store and code can only reach dependencies it declares.
- Drizzle's month-long publish block came from npm's packument size limit; the vlt post shows how to check your own package's risk.
- The VS Code team cut type-checking time by about 7x by adopting the Go-based TypeScript 7 compiler.
- Electron 43 speeds startup with a Node boot snapshot and is the last release with 32-bit binaries.
- Fastify 5.9 adds `request.mediaType`; Deno 2.9 adds a desktop app generator and better lockfile support for other package managers.

## Links

### Featured

- [So You Want to Land Your First Node.js Core Contribution?](https://github.com/nodejs/node/blob/main/doc/contributing/first-contributions.md) — Joyee Cheung's official guide on finding issues and making a first contribution more likely to be accepted. (summary from the issue)
- [37 Node CLI App Best Practices](https://github.com/lirantal/nodejs-cli-apps-best-practices) — Liran Tal's refreshed guidelines for user-friendly CLI tools. (summary from the issue)
- [CLI frameworks appendix](https://github.com/lirantal/nodejs-cli-apps-best-practices#111-cli-frameworks-table) — A table of popular Node CLI frameworks. (summary from the issue)
- [CLI best practices SKILL.md](https://github.com/lirantal/nodejs-cli-apps-best-practices/blob/main/skills/nodejs-cli-best-practices/SKILL.md) — The guidelines packaged as a skill file for AI agents. (summary from the issue)

### In brief

- [Nub](https://nubjs.com/) — The Node-augmenting toolkit is now a single self-contained binary and adds a web-standard `Worker`. (summary from the issue)
- [Nub v0.2.0 release](https://github.com/nubjs/nub/releases/tag/v0.2.0) — Release notes for the single-binary version. (summary from the issue)
- [npm adds preventive protection for high-impact accounts](https://github.blog/changelog/2026-06-25-npm-adds-preventive-account-protection-for-high-impact-accounts/) — Popular maintainers' accounts go read-only for 72 hours after an email change or recovery-code use. (summary from the issue)
- [npm 11.18.0 release](https://github.com/npm/cli/releases/tag/v11.18.0) — Makes the "linked" install strategy stable. (summary from the issue)
- [npm install-strategy config](https://docs.npmjs.com/cli/v11/using-npm/config#install-strategy) — Docs for choosing the install strategy. (summary from the issue)

### Articles

- [Why Drizzle ORM Couldn't Publish New Releases on npm for a Month](https://www.vlt.io/blog/packument-size-limits) — Evert Pot explains the packument size limit Drizzle hit and how to check and reduce your own risk. (summary from the issue)
- [Drizzle ORM](https://orm.drizzle.team/) — The ORM affected by the limit. (summary from the issue)
- [Iterating Faster on VS Code with TypeScript 7](https://code.visualstudio.com/blogs/2026/06/26/iterating-faster-with-ts-7) — The VS Code team on adopting the Go-based compiler and cutting type checks about 7x. (summary from the issue)
- [Roll Your Own File-Based Router in Under 50 Lines of Code](https://wasp.sh/blog/2026/07/01/roll-your-own-file-based-router) — Carlos Precioso builds a tiny file-based router for Wasp apps. (summary from the issue)
- [Finding Memory Leaks with Heap Snapshot Analysis in N|Solid](https://nodesource.com/blog/debug-nodejs-memory-leak-ai-heap-snapshot-analysis) — Estefany Aguilar uses the N|Solid VS Code extension to capture a heap snapshot and trace a leak. (summary from the issue)

### Code and tools

- [Node-GTK 4.0](https://github.com/romgrk/node-gtk) — GTK bindings for building Linux, macOS and Windows desktop apps, now with Node 26 support and a scaffolding command. (summary from the issue)
- [GTK](https://www.gtk.org/) — The desktop toolkit Node-GTK binds to. (summary from the issue)
- [Vercel AI SDK 7](https://vercel.com/blog/ai-sdk-7) — The provider-agnostic AI library focuses on agents and adds WebSocket voice sessions and video generation. (summary from the issue)
- [Electron 43](https://www.electronjs.org/blog/electron-43-0) — John Kleinschmidt on faster startup via a Node boot snapshot, V8 15, rounded corners on Linux and the end of 32-bit builds. (summary from the issue)
- [Deno 2.9](https://deno.com/blog/v2.9) — Adds a desktop app generator, better lockfile support for npm, pnpm, Yarn and Bun, and a much improved test runner. (summary from the issue)
- [Highlights from Git 2.55](https://github.blog/open-source/git/highlights-from-git-2-55/) — Introduces `git history fixup` and a faster `git status` on Linux. (summary from the issue)
- [pg-promise 12.7 release](https://github.com/vitaly-t/pg-promise/releases/tag/12.7.0) — Adds official Node 26 support. (summary from the issue)
- [Middy 7.7](https://middy.js.org/) — Middleware engine for AWS Lambda Node functions. (summary from the issue)
- [Middy 7.7.0 release notes](https://github.com/middyjs/middy/releases/tag/7.7.0) — What changed in 7.7. (summary from the issue)
- [Fastify 5.9.0 release](https://github.com/fastify/fastify/releases/tag/v5.9.0) — Many bug fixes plus `request.mediaType`. (summary from the issue)
- [Fastify PR #6653](https://github.com/fastify/fastify/pull/6653) — The PR that adds `request.mediaType`. (summary from the issue)
- [Knex 3.3.0 release](https://github.com/knex/knex/releases/tag/3.3.0) — A release of the multi-dialect SQL query builder. (summary from the issue)
- [JS YAML 5.2](https://github.com/nodeca/js-yaml) — A fast YAML 1.2 parser and writer. (summary from the issue)
- [JS YAML demo](https://nodeca.github.io/js-yaml/) — Online demo of the parser. (summary from the issue)

## Packages and tools

- [Nub](https://nubjs.com/) — Toolkit augmenting Node; now a single binary with a web-standard Worker. · area: runtime
- [npm](https://github.com/npm/cli) — Package manager; 11.18.0 makes the linked install strategy stable. · area: build-tooling
- [drizzle-orm](https://orm.drizzle.team/) — TypeScript ORM blocked by npm's packument size limit. · area: databases-orms
- [typescript](https://www.npmjs.com/package/typescript) — TypeScript 7's Go compiler used by VS Code for 7x faster checks. · area: build-tooling
- [Wasp](https://wasp.sh/) — Full-stack framework used for a file-based router tutorial. · area: web-frameworks
- [N|Solid](https://nodesource.com/) — NodeSource's Node runtime and diagnostics tooling with a VS Code extension. · area: observability
- [node-gtk](https://github.com/romgrk/node-gtk) — GTK bindings for desktop apps; 4.0 adds Node 26 support. · area: frontend-ui
- [ai](https://www.npmjs.com/package/ai) — Vercel AI SDK; 7 focuses on agents, voice sessions and video generation. · area: ai-llm
- [electron](https://www.electronjs.org/) — Desktop app framework; 43 adds a Node boot snapshot and V8 15. · area: frontend-ui
- [Deno](https://deno.com/) — Runtime; 2.9 adds desktop app generation and a better test runner. · area: runtime
- [Git](https://github.blog/open-source/git/highlights-from-git-2-55/) — Version control; 2.55 adds git history fixup. · area: devops-infra
- [pg-promise](https://github.com/vitaly-t/pg-promise) — Postgres client; 12.7 supports Node 26. · area: databases-orms
- [middy](https://middy.js.org/) — AWS Lambda middleware engine; 7.7 released. · area: devops-infra
- [fastify](https://github.com/fastify/fastify) — Web framework; 5.9 adds request.mediaType. · area: web-frameworks
- [knex](https://github.com/knex/knex) — SQL query builder; 3.3 released. · area: databases-orms
- [js-yaml](https://github.com/nodeca/js-yaml) — YAML parser and writer; 5.2 released. · area: utilities

## Worth learning next

- Apply the CLI best-practices checklist (exit codes, config, signals) to an internal tool.
- npm's linked install strategy and how it catches undeclared (phantom) dependencies.

## Source

- Issue on the web: https://nodeweekly.com/issues/631
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19f23c6981d19c38)
