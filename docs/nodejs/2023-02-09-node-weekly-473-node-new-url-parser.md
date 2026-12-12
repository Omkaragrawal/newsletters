---
title: "Node Weekly #473: Node gets a new URL parser"
source: "Node Weekly"
date: 2023-02-09
topic: nodejs
tags: [node-weekly, nodejs-releases, url-parsing, serverless, postgres]
link: "https://nodeweekly.com/issues/473"
gmail_thread: "1863747f9d69c2f4"
---

## Summary

Node 19.6.0 lands with npm 9.4 and chainable loader hooks, alongside Node 18.14.0 LTS, and the Node project is adopting Ada, a new and faster C++ URL parser. Articles cover Puppeteer mistakes, a live comparison of Lambda cold starts, Playwright in GitHub Actions and Postgres text column types, with security releases announced for all lines. Tools include depngn for checking dependency support for a Node version, Electron 23 and a faster resvg-js, plus releases like Pino 8.10, better-sqlite3 8.1 and pnpm 7.27.

## Key takeaways

- Node 19.6.0 updates npm to 9.4 and lets experimental ESM loader hooks be chained; Node 18.14.0 LTS ships npm 9.3.
- Ada 1.0 is a WHATWG-compliant C++ URL parser that passes Node's tests and is set to replace Node's URL parsing for speed.
- Security releases were announced for all maintained Node release lines (they landed the following week).
- A live benchmark of Lambda cold starts shows the Node runtime starting slower than several others.
- depngn checks whether every dependency in package.json supports a target Node version, handy before upgrades.
- Electron 23 moves to Node 18.12.1, Chromium 110 and V8 11.0 and drops Windows 7, 8 and 8.1.
- Maxim Orlov's comparison of Postgres `char`, `varchar` and `text` helps pick a column type for strings.

## Links

- [Node v19.6.0 (Current) Released](https://nodejs.org/en/blog/release/v19.6.0/) — Current release that updates npm to 9.4 and allows experimental loader hooks to be chained. (summary from the issue)
- [Node v18.14.0 (LTS)](https://nodejs.org/en/blog/release/v18.14.0/) — The matching LTS release, which upgrades npm to 9.3. (summary from the issue)

### Node.js project

- [Ada 1.0: Node's Forthcoming New URL Parser](https://github.com/ada-url/ada/releases/tag/v1.0.0) — Release of Ada, a faster C++ URL parser that passes the WHATWG and Node test suites and is being adopted by Node. (summary from the issue)
- [Ada project site](https://ada-url.github.io/ada/) — Documentation for the Ada URL parser. (summary from the issue)

### Articles

- [Puppeteer in Node: Common Mistakes to Avoid](https://blog.appsignal.com/2023/02/08/puppeteer-in-nodejs-common-mistakes-to-avoid.html) — Greg Gorlen lists the pitfalls that commonly trip up people automating browsers with Puppeteer. (summary from the issue)

### In brief

- [February 2023 security releases](https://nodejs.org/en/blog/vulnerability/february-2023-security-releases/) — The Node core team pre-announces security releases for every maintained release line. (summary from the issue)
- [Lambda Cold Starts](https://maxday.github.io/lambda-perf/) — A live page comparing cold start times of AWS Lambda runtimes, where Node does relatively poorly. (summary from the issue)

### Articles and videos

- [TypeScript Speedrun: A Crash Course for Beginners](https://www.youtube.com/watch?v=YmxwicpROps) — Matt Pocock's 23-minute video covering TypeScript basics fast. (summary from the issue)
- [On Using Playwright in GitHub Actions](https://radekmie.dev/blog/on-playwright-in-github-actions/) — Radosław Miernik shares how he runs Playwright tests in GitHub Actions. (summary from the issue)
- [Should You Use char, varchar, or text in Postgres?](https://maximorlov.com/char-varchar-text-postgresql/) — Maxim Orlov compares the three Postgres string column types and when to pick each. (summary from the issue)

### Code and tools

- [depngn: Find Out if Dependencies Support a Given Node Version](https://github.com/upgradejs/depngn) — A CLI from OmbuLabs that checks your dependencies against a chosen Node version. (summary from the issue)
- [Electron 23.0 Released](https://www.electronjs.org/blog/electron-23-0) — Electron 23 moves to Node 18.12.1, Chromium 110 and V8 11.0 and drops older Windows versions. (summary from the issue)
- [resvg-js 2.4](https://github.com/yisibl/resvg-js) — A Rust-based SVG-to-PNG renderer for Node and browsers; this release reports big speedups. (summary from the issue)
- [resvg-js 2.4.0 release notes](https://github.com/yisibl/resvg-js/releases/tag/v2.4.0) — Details of the 2.4 performance work. (summary from the issue)
- [RxDB 14.0 release notes](https://github.com/pubkey/rxdb/blob/master/docs-src/releases/14.0.0.md) — What changed in the offline-first reactive database's 14.0 release. (summary from the issue)
- [pnpm 7.27 release](https://github.com/pnpm/pnpm/releases/tag/v7.27.0) — Release of the efficient package manager. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 19.6.0 adds chainable loader hooks and npm 9.4, 18.14.0 LTS gets npm 9.3. · area: runtime
- [Ada](https://github.com/ada-url/ada) — Fast WHATWG-compliant C++ URL parser being adopted by Node; 1.0 released. · area: runtime
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation; article covers common mistakes. · area: testing
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing and automation, here run in GitHub Actions. · area: testing
- [depngn](https://github.com/upgradejs/depngn) — CLI that checks dependency compatibility with a Node version. · area: cli-terminal
- [Electron](https://www.electronjs.org/) — Desktop app framework; 23.0 moves to Node 18.12.1, Chromium 110 and V8 11.0. · area: frontend-ui
- [resvg-js](https://github.com/yisibl/resvg-js) — Rust-powered SVG renderer and toolkit; 2.4 is much faster. · area: utilities
- [resvg](https://github.com/RazrFalcon/resvg/) — The Rust SVG rendering library underneath resvg-js. · area: utilities
- [ics](https://github.com/adamgibbons/ics) — iCalendar file generator; 3.0 released. · area: utilities
- [lowdb](https://github.com/typicode/lowdb) — Simple local JSON database; 5.1 released. · area: databases-orms
- [RxDB](https://github.com/pubkey/rxdb) — Offline-first reactive database for JavaScript; 14.0 released. · area: databases-orms
- [AVA](https://github.com/avajs/ava) — Node test runner; 5.2 released. · area: testing
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Synchronous SQLite3 library for Node; 8.1 released. · area: databases-orms
- [Pino](https://github.com/pinojs/pino) — Fast JSON logger; 8.10 released. · area: observability
- [exiftool-vendored.js](https://github.com/photostructure/exiftool-vendored.js) — Cross-platform ExifTool access from Node; 21.0 released. · area: utilities
- [ExifTool](https://exiftool.org/) — The metadata tool wrapped by exiftool-vendored.js. · area: utilities
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres-based job queue; 8.4 released. · area: messaging-queues
- [pnpm](https://github.com/pnpm/pnpm) — Efficient package manager; 7.27 released. · area: build-tooling

## Worth learning next

- How URL parsing speed affects HTTP servers and why Node moved to Ada.
- Lambda cold start mitigation for Node functions (bundle size, provisioned concurrency).

## Source

- Issue on the web: https://nodeweekly.com/issues/473
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1863747f9d69c2f4)
