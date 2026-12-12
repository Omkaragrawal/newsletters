---
title: "Node Weekly #521: To npm, or not to (include) npm?"
source: "Node Weekly"
date: 2024-02-20
topic: nodejs
tags: [node-weekly, corepack, npm, security-releases, vector-search, shell-scripting]
link: "https://nodeweekly.com/issues/521"
gmail_thread: "18dc7120cfcd3a17"
---

## Summary

The Node community is debating enabling Corepack by default, which raises the possibility of no longer bundling npm with Node. The Valentine's Day security releases (21.6.2, 20.11.1, 18.19.1) fixed high-severity HTTP DoS and privilege escalation bugs, and the issue also covers Dax for cross-platform shell scripting, a 2024 TypeScript server setup, Amazon's LLRT runtime, vector search with SQLite, and Directus 10.9.

## Key takeaways

- Enabling Corepack by default could lead to npm being unbundled from the Node binary; the debate is ongoing.
- Upgrade to 21.6.2, 20.11.1 or 18.19.1 for fixes to high-severity HTTP-based DoS and privilege escalation issues.
- Dax is like zx but ships a cross-platform shell with built-in commands, so scripts behave the same on Windows, macOS and Linux.
- Amazon's LLRT is a QuickJS-based runtime aimed at fast cold starts for serverless and edge.
- sqlite-vss plus OpenAI embeddings gives a quick natural-language vector search from Node.
- Directus is BSL licensed, which limits free use by revenue before reverting to GPL later.
- A Node.js documentary from Honeypot is coming, with a trailer out.

## Links

- [Node Community Debates Enabling Corepack by Default](https://socket.dev/blog/node-community-debates-enabling-corepack-unbundling-npm) — Socket covers the discussion about turning Corepack on by default and possibly unbundling npm. (summary from the issue)
- [Corepack docs](https://nodejs.org/api/corepack.html) — Node's documentation for Corepack, the package manager shim. (summary from the issue)
- [Dax: Cross-Platform Shell Tools for Node](https://david.deno.dev/posts/dax-node-js/) — David Sherret introduces Dax, a zx-like tool with its own cross-platform shell, now working on Node. (summary from the issue)
- [The Bun Shell](https://bun.sh/blog/the-bun-shell) — Bun's built-in shell, linked as a comparison. (summary from the issue)
- [How to Set Up a Basic Node Server App with TypeScript in 2024](https://www.learnwithjason.dev/blog/modern-node-server-typescript-2024) — Jason Lengstorf sets up a TypeScript Node project with live reload and `.env` loading. (summary from the issue)
- [February 2024 Node.js security releases](https://nodejs.org/en/blog/vulnerability/february-2024-security-releases) — Details of the vulnerabilities fixed, including HTTP DoS and privilege escalation. (summary from the issue)
- [Node v21.6.2](https://nodejs.org/en/blog/release/v21.6.2) — Current-line security release. (summary from the issue)
- [Node v20.11.1](https://nodejs.org/en/blog/release/v20.11.1) — LTS security release. (summary from the issue)
- [Node v18.19.1](https://nodejs.org/en/blog/release/v18.19.1) — Older LTS security release. (summary from the issue)

### In brief

- [Node.js documentary trailer](https://www.youtube.com/watch?v=SfWPqr04srM) — Trailer for Honeypot's upcoming documentary about Node.js. (summary from the issue)
- [Ruby on Rails documentary](https://www.youtube.com/watch?v=HDKUEXBF3B4) — Honeypot's earlier documentary on Rails, mentioned for context. (summary from the issue)
- [LLRT](https://github.com/awslabs/llrt) — Amazon's low-latency runtime built on QuickJS for serverless and edge workloads. (summary from the issue)
- [QuickJS](https://bellard.org/quickjs/) — The small embeddable JavaScript engine LLRT is built on. (summary from the issue)
- [Bringing npm registry services to GitHub Codespaces](https://github.blog/2024-02-13-bringing-npm-registry-services-to-github-codespaces/) — The npm team explains how Codespaces cut friction in its development loop. (summary from the issue)
- [Express.js future discussion](https://github.com/expressjs/discussions/issues/160) — GitHub discussion about the direction of Express. (summary from the issue)
- [Express.js meeting recording](https://www.youtube.com/watch?v=beWATMWGu5Q) — Recorded meeting about Express's future. (summary from the issue)

### Articles

- [Your own vector search in 5 minutes with SQLite, OpenAI embeddings and Node.js](https://markus.oberlehner.net/blog/your-own-vector-search-in-5-minutes-with-sqlite-openai-embeddings-and-nodejs/) — Markus Oberlehner builds a natural-language search with sqlite-vss and OpenAI embeddings. (summary from the issue)
- [Introducing sqlite-vss](https://observablehq.com/@asg017/introducing-sqlite-vss) — Introduction to the SQLite vector search extension. (summary from the issue)
- [The Best Way to Get NVM Working in CI/CD Systems](https://gagor.pl/2023/04/the-best-way-to-get-nvm-working-in-ci/cd-systems/) — Tomasz Gągor on using nvm reliably in CI pipelines. (summary from the issue)

### Code and tools

- [DashPress](https://github.com/dashpresshq/dashpress) — No-code admin app generator on Node and Next.js, started with `npx dashpress`, AGPL 3.0. (summary from the issue)
- [DashPress demo](https://demo.dashpress.io/) — Live demo of DashPress. (summary from the issue)
- [yamlify-object 2.0](https://github.com/eugeny-dementev/yamlify-object) — Turns objects and arrays into YAML strings for readable debugging output. (summary from the issue)
- [yamlify-object-colors](https://github.com/eugeny-dementev/yamlify-object-colors) — Adds colour to yamlify-object output in the console. (summary from the issue)
- [js-yaml](https://nodeca.github.io/js-yaml/) — Popular YAML parser and dumper, not released in three years per the issue. (summary from the issue)
- [node-libcurl 4.0](https://github.com/JCMais/node-libcurl) — Node bindings for libcurl. (summary from the issue)
- [libcurl](https://curl.haxx.se/libcurl/) — The multi-protocol URL transfer library behind curl. (summary from the issue)
- [Directus](https://github.com/directus/directus) — Wraps SQL databases with a dashboard and REST and GraphQL APIs. (summary from the issue)
- [Directus 10.9 release notes](https://directus.io/blog/10-9-release-notes) — What changed in Directus 10.9. (summary from the issue)
- [Directus license](https://github.com/directus/directus?tab=License-1-ov-file#readme) — Directus's BSL licence, which limits free use by revenue. (summary from the issue)

### Releases

- [Umzug 3.7](https://github.com/sequelize/umzug) — Migration tool. (summary from the issue)
- [Tedious 17.0](https://github.com/tediousjs/tedious) — TDS driver for Microsoft SQL Server. (summary from the issue)
- [Chai 5.1](https://github.com/chaijs/chai/releases/tag/v5.1.0) — BDD/TDD assertion library release. (summary from the issue)
- [Mocha 10.3](https://github.com/mochajs/mocha) — Test framework for Node and browsers. (summary from the issue)
- [Mineflayer 4.19](https://github.com/PrismarineJS/mineflayer) — Write Minecraft bots in JavaScript. (summary from the issue)
- [node-ble 1.10.0](https://github.com/chrvadala/node-ble) — Bluetooth Low Energy library. (summary from the issue)
- [Pino 8.19](https://github.com/pinojs/pino) — Fast JSON logger. (summary from the issue)

## Packages and tools

- [Corepack](https://nodejs.org/api/corepack.html) — Node's package manager shim, possibly enabled by default. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Package manager whose bundling with Node is being debated. · area: build-tooling
- [dax](https://david.deno.dev/posts/dax-node-js/) — Cross-platform shell scripting with built-in commands, now on Node. · area: cli-terminal
- [zx](https://github.com/google/zx) — Google's shell scripting tool for Node. · area: cli-terminal
- [Node.js](https://nodejs.org/en/blog/vulnerability/february-2024-security-releases) — Runtime; 21.6.2, 20.11.1 and 18.19.1 security releases. · area: runtime
- [LLRT](https://github.com/awslabs/llrt) — AWS low-latency runtime for serverless on QuickJS. · area: runtime
- [QuickJS](https://bellard.org/quickjs/) — Small embeddable JavaScript engine. · area: runtime
- [sqlite-vss](https://observablehq.com/@asg017/introducing-sqlite-vss) — SQLite extension for vector similarity search. · area: databases-orms
- [dashpress](https://github.com/dashpresshq/dashpress) — No-code admin app generator. · area: frontend-ui
- [yamlify-object](https://github.com/eugeny-dementev/yamlify-object) — Objects to YAML strings; 2.0 released. · area: utilities
- [yamlify-object-colors](https://github.com/eugeny-dementev/yamlify-object-colors) — Colour themes for yamlify-object. · area: cli-terminal
- [js-yaml](https://nodeca.github.io/js-yaml/) — YAML parser and serializer. · area: utilities
- [node-libcurl](https://github.com/JCMais/node-libcurl) — libcurl bindings; 4.0 released. · area: http-networking
- [directus](https://github.com/directus/directus) — REST and GraphQL over SQL databases; 10.9 released. · area: databases-orms
- [umzug](https://github.com/sequelize/umzug) — Migration tool; 3.7 released. · area: databases-orms
- [tedious](https://github.com/tediousjs/tedious) — SQL Server driver; 17.0 released. · area: databases-orms
- [chai](https://github.com/chaijs/chai/releases/tag/v5.1.0) — Assertion library; 5.1 released. · area: testing
- [mocha](https://github.com/mochajs/mocha) — Test framework; 10.3 released. · area: testing
- [mineflayer](https://github.com/PrismarineJS/mineflayer) — Minecraft bot library; 4.19 released. · area: utilities
- [node-ble](https://github.com/chrvadala/node-ble) — Bluetooth Low Energy; 1.10.0 released. · area: utilities
- [pino](https://github.com/pinojs/pino) — JSON logger; 8.19 released. · area: observability

## Worth learning next

- Corepack and the `packageManager` field for pinning pnpm or Yarn per project.
- Building a small retrieval system with embeddings stored in SQLite.
- Reading Node security advisories and planning patch rollouts across LTS lines.

## Source

- Issue on the web: https://nodeweekly.com/issues/521
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18dc7120cfcd3a17)
