---
title: "Node Weekly #416: One dev's journey from Node to Rust"
source: "Node Weekly"
date: 2021-12-02
topic: nodejs
tags: [node-weekly, rust, headless-cms, sql-query-builders, github-actions]
link: "https://nodeweekly.com/issues/416"
gmail_thread: "17d7c8717d954451"
---

## Summary

A playful analysis of the best starting word in WORDLE leads this issue, followed by Strapi v4's major release and a 24-day series on learning Rust from a Node developer's point of view. Node 17.2.0 brings V8 9.6, GitHub Actions gains Node 16 support, and tools include Kysely, gradient-string, node-qrcode and Polly 6.0.

## Key takeaways

- Strapi v4 is a major release of the Node headless CMS with a new UI, Plugin API and Query Engine.
- GitHub Actions runners now support `node16` for JavaScript actions.
- Node 17.2.0 updates V8 to 9.6 with only minor changes.
- "24 Days From Node.js to Rust" maps Rust concepts onto Node habits, a good on-ramp for JS developers.
- Kysely is a type-safe SQL query builder for TypeScript that keeps results correctly typed.
- Volta and nvm both manage Node versions; Volta pins tools per project automatically.

## Links

### Top stories

- [The Best Starting Word in WORDLE?](https://bert.org/2021/11/24/the-best-starting-word-in-wordle/) — Bertrand Fan uses code to work out a WORDLE starting strategy. (summary from the issue)
- [Announcing Strapi v4](https://strapi.io/blog/announcing-strapi-v4) — Major release of the Node headless CMS with a new UI, Plugin API and Query Engine. (summary from the issue)
- [Strapi quick start](https://docs.strapi.io/developer-docs/latest/getting-started/quick-start.html#_1-install-strapi-and-create-a-new-project) — The getting-started tutorial for Strapi. (summary from the issue)

### In brief

- [GitHub Actions runner v2.285.0](https://github.com/actions/runner/releases/tag/v2.285.0) — The runner now supports node16 for actions. (summary from the issue)
- [AoC Runner](https://github.com/caderek/aocrunner) — A Node utility to create and run Advent of Code solutions faster. (summary from the issue)
- [Node v17.2.0 (Current) Released](https://nodejs.org/en/blog/release/v17.2.0/) — Updates V8 to 9.6 with minor changes. (summary from the issue)
- [PickBetterPack](https://pickbetterpack.com/) — Paste a package.json to see alternative packages for each dependency. (summary from the issue)
- [24 Days From Node.js to Rust: Day 1](https://vino.dev/blog/node-to-rust-day-1-rustup/) — Jarrod Overson's notes on learning Rust from a Node developer's perspective. (summary from the issue)

### Articles

- [Building a 'Now Playing' Display with Node-RED](https://taoofmac.com/space/blog/2021/12/01/1920) — A Raspberry Pi LCD display for a media centre, with Node-RED as the glue. (summary from the issue)
- [Using Node to Build a Slack Bot for HubSpot](https://fusebit.io/blog/slack-bot-hubspot-integration/) — Building a HubSpot Slack bot in Node with Fusebit's integration platform. (summary from the issue)
- [Volta vs. nvm for JavaScript Tooling](https://sirre.al/2021/02/12/volta-vs-nvm-for-managing-javascript-tooling/) — Jon Surrell compares Volta and nvm for managing JS tooling. (summary from the issue)

### Code and tools

- [gradient-string](https://github.com/bokub/gradient-string) — Colour gradients in terminal output. (summary from the issue)
- [Kysely: A Type-Safe SQL Query Builder for TypeScript](https://www.jakso.me/blog/kysely-a-type-safe-sql-query-builder-for-typescript) — A query builder that makes invalid SQL hard to write and keeps results typed. (summary from the issue)
- [node-qrcode 1.5.0](https://github.com/soldair/node-qrcode) — Generates QR codes from Node. (summary from the issue)
- [DOCX 7.2](https://docx.js.org/) — Declarative API for generating .docx files. (summary from the issue)
- [DOCX GitHub repo](https://github.com/dolanmiu/docx) — Source for DOCX. (summary from the issue)
- [Polly 6.0](https://github.com/Netflix/pollyjs) — Record, replay and stub HTTP interactions; 6.0 has breaking changes. (summary from the issue)
- [Polly 6.0 changelog](https://github.com/Netflix/pollyjs/blob/master/CHANGELOG.md#600-2021-11-30) — The changelog entry listing the 6.0 breaking changes. (summary from the issue)
- [Dann.js 2.4](https://dannjs.org/) — Easy-to-use neural network library for experimentation. (summary from the issue)
- [Dann.js GitHub repo](https://github.com/matiasvlevi/Dann) — Source for Dann.js. (summary from the issue)
- [better-sqlite3 7.4.5](https://github.com/JoshuaWise/better-sqlite3) — Simple, fast SQLite3 library for Node. (summary from the issue)

## Packages and tools

- [@strapi/strapi](https://www.npmjs.com/package/@strapi/strapi) — Headless CMS; v4. · area: web-frameworks
- [GitHub Actions runner](https://github.com/actions/runner/releases/tag/v2.285.0) — CI runner now supporting node16. · area: devops-infra
- [aocrunner](https://github.com/caderek/aocrunner) — Advent of Code runner. · area: cli-terminal
- [Node.js](https://nodejs.org/) — Runtime; 17.2.0 with V8 9.6. · area: runtime
- [PickBetterPack](https://pickbetterpack.com/) — Finds alternative packages for dependencies. · area: utilities
- [node-red](https://www.npmjs.com/package/node-red) — Low-code flow tool. · area: utilities
- [Volta](https://sirre.al/2021/02/12/volta-vs-nvm-for-managing-javascript-tooling/) — JavaScript tool manager compared with nvm. · area: devops-infra
- [gradient-string](https://github.com/bokub/gradient-string) — Terminal colour gradients. · area: cli-terminal
- [kysely](https://www.npmjs.com/package/kysely) — Type-safe SQL query builder. · area: databases-orms
- [qrcode](https://github.com/soldair/node-qrcode) — QR code generator; 1.5.0. · area: utilities
- [docx](https://github.com/dolanmiu/docx) — Word document generation; 7.2. · area: utilities
- [@pollyjs/core](https://github.com/Netflix/pollyjs) — HTTP record and replay; 6.0. · area: testing
- [dannjs](https://github.com/matiasvlevi/Dann) — Neural network library; 2.4. · area: ai-llm
- [better-sqlite3](https://github.com/JoshuaWise/better-sqlite3) — SQLite3 library; 7.4.5. · area: databases-orms

## Worth learning next

- Type-safe SQL with Kysely compared with an ORM.
- Rust ownership and error handling explained for Node developers.

## Source

- Issue on the web: https://nodeweekly.com/issues/416
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17d7c8717d954451)
