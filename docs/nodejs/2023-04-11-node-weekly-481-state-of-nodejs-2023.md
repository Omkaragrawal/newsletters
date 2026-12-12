---
title: "Node Weekly #481: The state of Node.js in 2023"
source: "Node Weekly"
date: 2023-04-11
topic: nodejs
tags: [node-weekly, nodejs-releases, testing, npm-security, cron]
link: "https://nodeweekly.com/issues/481"
gmail_thread: "187714ac17973836"
---

## Summary

Gleb Bahmutov tries Node's built-in test runner, which is on track to be stable in Node 20, and a This Dot livestream with four Node figures discusses the state of Node in 2023. Node 19.9.0 adds `URL.canParse` and a `TracingChannel`, Node 14 reaches end of life this month, npm's PGP signatures are being deprecated, and Electron 24 ships. Tools include a faster npkill using worker threads, the Croner and cron-schedule cron libraries, a Chrome extension CLI and the tsPEG parser generator.

## Key takeaways

- The `node:test` runner is heading for stability in Node 20 and is now a credible option for basic test suites without extra dependencies.
- Node 19.9.0 adds `URL.canParse()` for validating URLs without try/catch, and `TracingChannel` in `node:diagnostics_channel`.
- Node 14 reaches end of life at the end of April 2023, so move to 18 or 20.
- npm registry PGP signatures are deprecated from 25 April 2023, so tooling that verifies them needs updating.
- Electron 24 ships Node 18.14, V8 11.2 and Chromium 112.
- npkill 0.11.1 uses worker threads to find and delete node_modules folders faster.

## Links

- [Trying Node's Built-In Test Runner](https://glebbahmutov.com/blog/trying-node-test-runner/) — Gleb Bahmutov tries `node:test`, heading for stability in Node 20, and compares it with other test tools. (summary from the issue)
- [Node v19.9.0 (Current) Released](https://nodejs.org/en/blog/release/v19.9.0) — Adds `URL.canParse` and a `TracingChannel` in `node:diagnostics_channel`, plus dependency updates and fixes. (summary from the issue)
- [The State of Node.js 2023](https://www.youtube.com/watch?v=Yl5mVte-wdw) — A 63-minute This Dot Media livestream covering Node 20, working groups, security and certifications. (summary from the issue)

### In brief

- [Node.js release schedule](https://nodejs.dev/en/about/releases/) — The release schedule page, linked because Node 14 reaches end of life later in April. (summary from the issue)
- [The Node.js repo visualized over time](https://www.youtube.com/watch?v=1eERxzjXeGo) — A Gource video showing how the Node.js repository grew. (summary from the issue)
- [Introducing Socket AI: ChatGPT-powered threat analysis](https://socket.dev/blog/introducing-socket-ai-chatgpt-powered-threat-analysis) — Socket experiments with ChatGPT to analyse npm packages for threats. (summary from the issue)
- [Deprecation notice for npm PGP signatures](https://github.blog/changelog/2023-03-31-deprecation-notice-for-npm-pgp-signatures/) — PGP-based npm registry signatures will be deprecated on 25 April 2023. (summary from the issue)
- [Electron 24.0.0 Released](https://www.electronjs.org/blog/electron-24-0) — Electron 24 includes Node 18.14, V8 11.2 and Chromium 112. (summary from the issue)
- [Mastering Yarn's Lifecycle with Hooks](https://scinos.dev/posts/2023-04-08-mastering-yarns-lifecycle-with-hooks/) — Sergio Cinos explains Yarn lifecycle hooks as groundwork for writing your own Yarn plugins. (summary from the issue)

### Code and tools

- [NPKILL 0.11.1: Delete node_modules Even Faster](https://github.com/voidcosmos/npkill/releases/tag/v0.11.1) — The node_modules finder and remover now uses worker threads for speed. (summary from the issue)
- [Croner: Cron for JavaScript and TypeScript](https://github.com/hexagon/croner) — Runs functions on cron schedules in Node, Deno, Bun and browsers. (summary from the issue)
- [Croner live demo](https://jsfiddle.net/hexag0n/hoa8kwsb/) — A JSFiddle demo of Croner. (summary from the issue)
- [Chrome Extension CLI](https://github.com/dutiyesh/chrome-extension-cli) — A Node CLI that scaffolds Chrome extension projects; v1.4 adds zip packaging. (summary from the issue)
- [cron-schedule 4.0](https://github.com/P4sca1/cron-schedule) — Parses and queries cron expressions in browsers, Node or Deno. (summary from the issue)
- [tsPEG: A PEG Parser Generator for TypeScript](https://github.com/EoinDavey/tsPEG/tree/master) — Generates PEG parsers that output TypeScript. (summary from the issue)
- [pnpm 8.2 release](https://github.com/pnpm/pnpm/releases/tag/v8.2.0) — Release of the fast, efficient package manager. (summary from the issue)
- [Middy 4.3 release](https://github.com/middyjs/middy/releases/tag/4.3.0) — Release of the AWS Lambda middleware engine. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 19.9.0 adds URL.canParse and TracingChannel, Node 14 reaches EOL. · area: runtime
- [Electron](https://www.electronjs.org/) — Desktop app framework; 24.0 on Node 18.14, V8 11.2 and Chromium 112. · area: frontend-ui
- [Yarn](https://www.npmjs.com/package/yarn) — Package manager whose lifecycle hooks power plugins. · area: build-tooling
- [npkill](https://github.com/voidcosmos/npkill) — Finds and deletes node_modules folders; 0.11.1 uses worker threads. · area: cli-terminal
- [Croner](https://github.com/hexagon/croner) — Cron scheduler for Node, Deno, Bun and browsers. · area: utilities
- [chrome-extension-cli](https://github.com/dutiyesh/chrome-extension-cli) — Scaffolds Chrome extensions; 1.4 adds zip packaging. · area: cli-terminal
- [cron-schedule](https://github.com/P4sca1/cron-schedule) — Cron expression parser and scheduler; 4.0 released. · area: utilities
- [tsPEG](https://github.com/EoinDavey/tsPEG/tree/master) — PEG parser generator for TypeScript. · area: build-tooling
- [Tedious](https://github.com/tediousjs/tedious) — TDS driver for SQL Server; 16.0 released. · area: databases-orms
- [TestCafe](https://github.com/DevExpress/testcafe) — End-to-end web testing; 2.5 released. · area: testing
- [rimraf](https://github.com/isaacs/rimraf) — `rm -rf` for Node; 5.0 released. · area: utilities
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Fast SQLite3 library; 8.3 released. · area: databases-orms
- [Foal](https://github.com/FoalTS/foal) — Full-featured web app framework; 3.2 released. · area: web-frameworks
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.2 released. · area: build-tooling
- [Middy](https://github.com/middyjs/middy) — AWS Lambda middleware engine; 4.3 released. · area: devops-infra
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 5.2 released. · area: databases-orms

## Worth learning next

- Migrating a Jest suite to `node:test` and what is still missing (snapshot testing, watch mode maturity).
- diagnostics_channel and TracingChannel as hooks for custom tracing in Node services.

## Source

- Issue on the web: https://nodeweekly.com/issues/481
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/187714ac17973836)
