---
title: "Node Weekly #501: You can run GitHub Gists with npx"
source: "Node Weekly"
date: 2023-09-12
topic: nodejs
tags: [node-weekly, bun, runtimes, orm, node-16-eol, job-queues]
link: "https://nodeweekly.com/issues/501"
gmail_thread: "18a898480ac56a83"
---

## Summary

Bun 1.0 arrived claiming to be a drop-in replacement for Node, and the issue pairs it with two Node, Deno and Bun comparisons, alongside MikroORM 5.8 and a trick for running a GitHub Gist with npx. Node 16 reached end of life while Node 20.6.1 fixed a circular CommonJS-from-ESM loading bug, and the issue also covers Bull versus Agenda, Playwright on Lambda, eBPF observation of Node processes and a discussion about removing primordials from Node core.

## Key takeaways

- Bun 1.0 is built on JavaScriptCore and positions itself as a drop-in Node replacement, though early results were mixed.
- `npx` can run a GitHub Gist directly because gists are git repositories.
- Node v20.6.1 fixes a bug where ESM loading circular CommonJS dependencies broke many popular projects.
- Node 16 is now end of life, largely because of its OpenSSL version.
- For job scheduling, Bull and Agenda are the classic options, but BullMQ is the newer choice worth considering.
- The Node performance team is volunteer-run and holds open Zoom meetings; a TSC discussion proposes removing primordials from core.

## Links

- [MikroORM 5.8 Released](https://mikro-orm.io/blog/mikro-orm-5-8-released) — Release post for the Data Mapper, Unit of Work and Identity Map based ORM supporting SQL and NoSQL (summary from the issue)
- [Bun 1.0](https://bun.sh/blog/bun-v1.0) — Launch of the JavaScriptCore-based runtime that aims to replace Node directly (summary from the issue)
- [Node vs Deno vs Bun](https://snyk.io/blog/javascript-runtime-compare-node-deno-bun/) — James Konik compares the three JavaScript runtimes (summary from the issue)
- [Deno vs Bun vs Node feature table](https://hexagon.56k.guru/posts/deno-vs-bun-vs-node/) — A simple table comparing features across the three runtimes (summary from the issue)
- [How to run a GitHub Gist with npx](https://gist.github.com/kfox/1280c2f0ee8324067dba15300e0f2fd3) — Kelly Fox's example of executing a remote gist with npx (summary from the issue)
- [Node v20.6.1 (Current)](https://nodejs.org/en/blog/release/v20.6.1) — Patch release fixing circular CommonJS dependencies loaded from ESM (summary from the issue)
- [Getting Daily Notifications My Parent is Okay](https://remysharp.com/2023/09/11/getting-daily-notifications-my-parent-is-okay) — Remy Sharp watches whether a kettle is used each day and sends Telegram updates from Node (summary from the issue)
- [JPEG and EXIF Data Manipulation in JavaScript](https://getaround.tech/exif-data-manipulation-javascript/) — Reading and replacing EXIF tags in JPEGs without a third-party library (summary from the issue)
- [Job Schedulers for Node: Bull or Agenda?](https://blog.appsignal.com/2023/09/06/job-schedulers-for-node-bull-or-agenda.html) — Compares Bull and Agenda and suggests looking at BullMQ too (summary from the issue)
- [Running a Playwright Script on AWS Lambda](https://steele.blue/playwright-on-lambda/) — Matt Steele's tips for getting Playwright running inside Lambda (summary from the issue)
- [Observing Node.js Processes with eBPF](https://opeonikute.dev/posts/observing-node-with-ebpf) — Opeyemi Onikute uses eBPF to inspect running Node processes (summary from the issue)

### Asides

- [Node.js Release schedule](https://github.com/nodejs/Release) — Release repo showing Node 16 is end of life (summary from the issue)
- [Node.js performance team](https://github.com/nodejs/performance) — Repo for the volunteer performance team, which invites people to its meetings (summary from the issue)
- [Yagiz Nizipli on the performance team meetings](https://twitter.com/yagiznizipli/status/1701226992790536210) — Post inviting people to join the team's Zoom calls (summary from the issue)
- [TSC issue: removing primordials](https://github.com/nodejs/TSC/issues/1438) — Discussion on dropping primordials, the frozen built-in copies used inside core modules (summary from the issue)
- [Primordials contributing guide](https://github.com/nodejs/node/blob/HEAD/doc/contributing/primordials.md) — Node docs explaining what primordials are and how core uses them (summary from the issue)

### Code and tools

- [Semgrep](https://github.com/returntocorp/semgrep) — Lightweight local static analysis CLI with prebuilt rules for many languages including JavaScript; 1.39 released (summary from the issue)
- [csv42](https://github.com/josdejong/csv42/) — Small, fast CSV parser that handles nested JSON (summary from the issue)
- [Disco Node](https://github.com/ankane/disco-node) — Recommendation library using collaborative filtering (summary from the issue)
- [quick-lru](https://github.com/sindresorhus/quick-lru) — Simple size-capped LRU cache; 7.0 released (summary from the issue)
- [npm-to-yarn](https://github.com/nebrelbug/npm-to-yarn) — Converts npm commands to yarn and back (summary from the issue)
- [Foal](https://foalts.org/) — TypeScript Node.js framework; 4.0 released (summary from the issue)
- [node-mssql](https://github.com/tediousjs/node-mssql) — Microsoft SQL Server client; 10.0 released (summary from the issue)
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — Build SQS consumers without boilerplate; 7.3 released (summary from the issue)
- [easy-soap-request](https://github.com/circa10a/easy-soap-request) — Simplifies SOAP calls; 5.4 released (summary from the issue)
- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modelling; 7.5.1 released (summary from the issue)
- [ncc](https://github.com/vercel/ncc) — Compiles a Node module and its dependencies into one file; 0.38 released (summary from the issue)
- [openai-node 4.6.0 release](https://github.com/openai/openai-node/releases/tag/v4.6.0) — New release of the OpenAI Node library (summary from the issue)
- [Fastify 4.23.0 release](https://github.com/fastify/fastify/releases/tag/v4.23.0) — New minor release of Fastify (summary from the issue)
- [Electron 26.2.0 release](https://github.com/electron/electron/releases/tag/v26.2.0) — New Electron point release (summary from the issue)
- [Zettlr 3.0 released](https://zettlr.com/post/zettlr-300-released) — GPL-licensed Markdown editor reaches 3.0 (summary from the issue)

## Packages and tools

- [@mikro-orm/core](https://mikro-orm.io/blog/mikro-orm-5-8-released) — Data Mapper ORM for SQL and NoSQL; 5.8 released. · area: databases-orms
- [Bun](https://bun.sh/blog/bun-v1.0) — JavaScriptCore runtime; 1.0 released. · area: runtime
- [Deno](https://hexagon.56k.guru/posts/deno-vs-bun-vs-node/) — Runtime compared with Node and Bun. · area: runtime
- [Node.js](https://nodejs.org/en/blog/release/v20.6.1) — Runtime; 20.6.1 fixes circular CJS loading from ESM, Node 16 is EOL. · area: runtime
- [bull](https://www.npmjs.com/package/bull) — Redis job queue compared with Agenda. · area: messaging-queues
- [agenda](https://www.npmjs.com/package/agenda) — MongoDB-backed job scheduler. · area: messaging-queues
- [bullmq](https://www.npmjs.com/package/bullmq) — Newer successor to Bull. · area: messaging-queues
- [playwright](https://www.npmjs.com/package/playwright) — Browser automation run on AWS Lambda. · area: testing
- [semgrep](https://github.com/returntocorp/semgrep) — Static analysis CLI; 1.39 released. · area: security
- [csv42](https://github.com/josdejong/csv42/) — CSV parser with nested JSON support. · area: utilities
- [disco-rec](https://github.com/ankane/disco-node) — Collaborative filtering recommendations. · area: ai-llm
- [quick-lru](https://github.com/sindresorhus/quick-lru) — LRU cache; 7.0 released. · area: utilities
- [npm-to-yarn](https://github.com/nebrelbug/npm-to-yarn) — npm and yarn command converter. · area: cli-terminal
- [@foal/core](https://foalts.org/) — TypeScript framework; 4.0 released. · area: web-frameworks
- [mssql](https://github.com/tediousjs/node-mssql) — SQL Server client; 10.0 released. · area: databases-orms
- [sqs-consumer](https://github.com/bbc/sqs-consumer) — SQS consumer helper; 7.3 released. · area: messaging-queues
- [easy-soap-request](https://github.com/circa10a/easy-soap-request) — SOAP request helper; 5.4 released. · area: http-networking
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 7.5.1 released. · area: databases-orms
- [@vercel/ncc](https://github.com/vercel/ncc) — Single-file Node module compiler; 0.38 released. · area: build-tooling
- [openai](https://github.com/openai/openai-node) — OpenAI SDK; 4.6 released. · area: ai-llm
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.23 released. · area: web-frameworks
- [electron](https://github.com/electron/electron) — Desktop app framework; 26.2 released. · area: frontend-ui
- [Zettlr](https://github.com/Zettlr/Zettlr) — Markdown editor; 3.0 released. · area: utilities

## Worth learning next

- Run your test suite under Bun to see where Node compatibility breaks.
- Learn eBPF basics for observing production Node processes without code changes.
- Compare BullMQ and Agenda for a scheduled-jobs use case.

## Source

- Issue on the web: https://nodeweekly.com/issues/501
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18a898480ac56a83)
