---
title: "Node Weekly #435: Now Node 16 gets the Fetch API too"
source: "Node Weekly"
date: 2022-04-28
topic: nodejs
tags: [node-weekly, fetch-api, node-18, v8, serverless]
link: "https://nodeweekly.com/issues/435"
gmail_thread: "180715e38976616f"
---

## Summary

Node 16.15.0 LTS brought experimental fetch() to Node 16 users, and Colin Ihrig explained Node 18's prefix-only core modules such as node:test. V8 detailed faster initialisation of class fields and private methods in Node 18+, Netlify launched Deno-powered Edge Functions, and the tools section includes Knex 2.0, Skia Canvas, Azurite and node-usb.

## Key takeaways

- Node 16.15.0 LTS adds experimental fetch() support to the 16.x line.
- Some new core modules, such as node:test, are only available with the node: prefix; require('test') won't resolve to them.
- V8 made class field and private method initialisation faster, which Node 18+ picks up.
- Netlify Edge Functions (beta) run JavaScript and TypeScript on Deno at the edge, not Node.
- Knex.js 2.0 is out; Azurite emulates Azure Storage locally for testing.
- A Hacker News thread discusses why npm seems more exposed to supply-chain attacks than PHP's ecosystem.

## Links

- [Node 18's 'Prefix-Only' Core Modules](https://fusebit.io/blog/node-18-prefix-only-modules/) — Colin Ihrig explains the node: prefix and modules like node:test that require it. (summary from the issue)
- [Node v16.15.0 (LTS) Released](https://nodejs.org/en/blog/release/v16.15.0/) — LTS release giving Node 16 users experimental fetch(). (summary from the issue)
- [V8's Faster Initialization of Instances with New Class Features](https://v8.dev/blog/faster-class-features) — Joyee Cheung's deep dive on speeding up class fields and private methods, available in Node 18+. (summary from the issue)
- [Beth Griggs and Michael Dawson on the Node 18 Release Process](https://www.youtube.com/watch?v=RSGNzEOk6bA) — Five-minute video on how Node releases are made and Node 18's highlights. (summary from the issue)

### Quick bytes

- [Ask HN: why is npm more open to supply chain attacks than PHP?](https://news.ycombinator.com/item?id=31152148) — Hacker News discussion of npm's exposure to supply-chain attacks. (summary from the issue)
- [Feross Aboukhadijeh's explanation on HN](https://news.ycombinator.com/item?id=30964442) — One explanation offered in an earlier thread. (summary from the issue)
- [JSNation](https://jsnation.com/) — JavaScript conference in Amsterdam on June 16 and online on June 20. (summary from the issue)

### Articles

- [Netlify Edge Functions: Serverless Compute Powered by Deno](https://www.netlify.com/blog/announcing-serverless-compute-with-edge-functions) — Beta edge runtime on Netlify that runs JS and TS on Deno. (summary from the issue)
- [Debugging Node Serverless Functions on AWS Lambda](https://dustingoodman.dev/blog/20220420-debugging-serverless-funtions/) — Things to watch for when debugging Node functions on Lambda. (summary from the issue)

### Code & Tools

- [Table](https://github.com/gajus/table) — Renders arrays as configurable, padded and aligned string tables for CLI output. (summary from the issue)
- [Knex.js 2.0](https://github.com/knex/knex) — SQL query builder for Postgres, MySQL, SQL Server, SQLite3 and more. (summary from the issue)
- [Skia Canvas](https://github.com/samizdatco/skia-canvas) — Canvas implementation for Node on Google's Skia engine with Chrome-like output. (summary from the issue)
- [Azurite](https://github.com/azure/azurite) — Lightweight local clone of Azure Storage and its API for testing. (summary from the issue)
- [An Improved USB Library for Node](https://github.com/node-usb/node-usb) — Low-level USB access from Node code. (summary from the issue)
- [USB livestream](https://www.youtube.com/watch?v=is9wVOKeIjQ) — Linked livestream on working with USB from Node. (summary from the issue)
- [Aperture-Node](https://github.com/wulkano/aperture-node) — Records the macOS screen from Node. (summary from the issue)
- [workerpool](https://github.com/josdejong/workerpool) — Offloads tasks to a pool of workers. (summary from the issue)
- [pino-http](https://github.com/pinojs/pino-http) — High-speed HTTP request logger built on Pino. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.15.0 LTS adds experimental fetch(). · area: runtime
- [V8](https://v8.dev/) — JavaScript engine; faster class field initialisation. · area: runtime
- [Netlify Edge Functions](https://www.netlify.com/blog/announcing-serverless-compute-with-edge-functions) — Deno-based edge compute on Netlify. · area: devops-infra
- [table](https://github.com/gajus/table) — String table formatter for CLIs. · area: cli-terminal
- [knex](https://github.com/knex/knex) — SQL query builder; 2.0 released. · area: databases-orms
- [skia-canvas](https://github.com/samizdatco/skia-canvas) — Skia-based canvas for Node. · area: utilities
- [azurite](https://github.com/azure/azurite) — Local Azure Storage emulator. · area: testing
- [usb](https://github.com/node-usb/node-usb) — Low-level USB library. · area: utilities
- [aperture](https://github.com/wulkano/aperture-node) — macOS screen recording from Node. · area: utilities
- [workerpool](https://github.com/josdejong/workerpool) — Worker pool for offloading tasks. · area: utilities
- [pino-http](https://github.com/pinojs/pino-http) — HTTP logger on Pino. · area: observability

## Worth learning next

- Moving from node-fetch to the built-in fetch() across Node 16 and 18.
- Offloading CPU-heavy work to worker threads with a pool.

## Source

- Issue on the web: https://nodeweekly.com/issues/435
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/180715e38976616f)
