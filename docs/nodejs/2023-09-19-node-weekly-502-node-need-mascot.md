---
title: "Node Weekly #502: Does Node need a mascot of its own?"
source: "Node Weekly"
date: 2023-09-19
topic: nodejs
tags: [node-weekly, nodejs-releases, bun, security, sqlite, testing]
link: "https://nodeweekly.com/issues/502"
gmail_thread: "18aae3a11c028fd0"
---

## Summary

Matteo Collina opened a discussion on whether Node.js should get an official mascot, and Node shipped v20.7.0 (npm 10.1, multiple `--env-file` flags) and v18.18.0 LTS (the `--import` preload flag). The issue also gathers Bun 1.0 reactions and a Lambda benchmark, a look at command injection in npm packages, a discussion on embedding SQLite in Node, and tools like Chrono, depcheck and workerpool.

## Key takeaways

- Node v20.7.0 bundles npm 10.1, adds `process.getSourceMapsEnabled` and allows several `--env-file` flags.
- Node v18.18.0 LTS adds `--import` to preload ES modules, the ESM equivalent of `--require`.
- Matteo Collina finds Bun exciting but not yet a drop-in Node replacement; Bun 1.0.2 can run Fastify.
- Command injection in npm packages remains a real risk; avoid passing untrusted input to shell commands.
- A Node issue asks whether to embed SQLite in Node core, with no consensus yet.
- `npx depcheck` finds unused and missing dependencies; `npx stale-dep` tells you if node_modules is out of date.

## Links

- [Does Node.js Need a Mascot?](https://github.com/nodejs/admin/issues/828) — Matteo Collina asks whether Node should adopt a mascot like Go's gopher or Deno's dinosaur (summary from the issue)
- [Node v20.7.0 (Current)](https://nodejs.org/en/blog/release/v20.7.0) — Smaller release with npm 10.1, process.getSourceMapsEnabled, multiple --env-file flags and fixes (summary from the issue)
- [Node v18.18.0 (LTS)](https://nodejs.org/en/blog/release/v18.18.0) — LTS release adding the --import flag for preloading ES modules (summary from the issue)
- [My Thoughts on Bun](https://adventures.nodeland.dev/archive/my-thoughts-on-bun/) — Matteo Collina's take on Bun 1.0: promising, but not yet a drop-in replacement for Node (summary from the issue)
- [Securing Node Apps by Analyzing Real-World Command Injection Examples](https://www.nodejs-security.com/blog/securing-your-nodejs-apps-by-analyzing-real-world-command-injection-examples) — Liran Tal walks through a real command injection bug in an npm package (summary from the issue)
- [Serverless Bun vs Node: Benchmarking on AWS Lambda](https://medium.com/@mitchellkossoris/serverless-bun-vs-node-benchmarking-on-aws-lambda-ecd4fe7c2fc2) — Mitchell Kossoris tests whether Bun is worthwhile on Lambda (summary from the issue)
- [Playwright API Testing with Zod](https://timdeschryver.dev/blog/playwright-api-testing-with-zod) — Tim Deschryver validates API responses in Playwright tests with Zod schemas (summary from the issue)
- [Why You Shouldn't Use EventEmitter for Async Operations](https://www.youtube.com/watch?v=Ra7Ji9LmG9o) — Matteo Collina's video on the problems of using EventEmitter for async work (summary from the issue)
- [How to Use Node.js to SSH into Remote Servers](https://bipinparajuli.com.np/blog/shh-node) — Bipin Parajuli connects to remote machines over SSH from Node (summary from the issue)

### Asides

- [Embedding SQLite in Node?](https://github.com/nodejs/node/issues/49663) — Node issue debating whether SQLite should ship with Node (summary from the issue)
- [Nominate Yagiz Nizipli for a GitHub Star](https://twitter.com/yagiznizipli/status/1703813607127978133) — Post encouraging nominations for the Node performance contributor (summary from the issue)
- [5 monospaced fonts with coding ligatures](https://betterwebtype.com/5-monospaced-fonts-with-coding-ligatures/) — Matej Latin compares five coding fonts with ligatures (summary from the issue)

### Code and tools

- [Chrono](https://github.com/wanasit/chrono) — Natural language date parser that turns phrases like "2 weeks from now" into dates; 2.7 released (summary from the issue)
- [depcheck](https://github.com/depcheck/depcheck) — CLI to find unused and missing dependencies in package.json (summary from the issue)
- [node-diskusage](https://github.com/jduncanator/node-diskusage) — Cross-platform available, free and total disk space; 1.2 released (summary from the issue)
- [workerpool](https://github.com/josdejong/workerpool) — Thread pool for Node and browsers; 6.5 released (summary from the issue)
- [SMOB](https://github.com/tada5hi/smob) — Dependency-free safe merging of objects and arrays with configurable behaviour (summary from the issue)
- [node-google-spreadsheet](https://github.com/theoephraim/node-google-spreadsheet) — Google Sheets API wrapper; 4.1 released (summary from the issue)
- [ics](https://github.com/adamgibbons/ics) — Generates iCalendar files; 3.5 released (summary from the issue)
- [MongoDB Node driver 6.1.0 release](https://github.com/mongodb/node-mongodb-native/releases/tag/v6.1.0) — New release of the official MongoDB driver (summary from the issue)
- [Stripe Node.js library](https://github.com/stripe/stripe-node) — Stripe's official Node library; 13.6 released (summary from the issue)
- [i18n-iso-countries](https://github.com/michaelwittig/node-i18n-iso-countries) — Country names in 75 languages and ISO 3166 code conversion (summary from the issue)
- [fusion.ssg](https://fusionssg.com/) — Minimal static site framework using JSX/TSX components without React; 1.2 released (summary from the issue)
- [stale-dep](https://github.com/sxzz/stale-dep) — CLI that checks whether node_modules is out of date (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v20.7.0) — Runtime; 20.7.0 bundles npm 10.1 and allows multiple --env-file, 18.18.0 adds --import. · area: runtime
- [npm](https://www.npmjs.com/package/npm) — Package manager; 10.1 bundled with Node 20.7. · area: build-tooling
- [Bun](https://adventures.nodeland.dev/archive/my-thoughts-on-bun/) — Alternative runtime; 1.0.2 runs Fastify. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Web framework now running on Bun. · area: web-frameworks
- [zod](https://www.npmjs.com/package/zod) — TypeScript-first schema validation used in Playwright API tests. · area: data-validation
- [playwright](https://www.npmjs.com/package/playwright) — Test tool used for API testing. · area: testing
- [chrono-node](https://github.com/wanasit/chrono) — Natural language date parsing; 2.7 released. · area: utilities
- [depcheck](https://github.com/depcheck/depcheck) — Finds unused and missing dependencies. · area: build-tooling
- [diskusage](https://github.com/jduncanator/node-diskusage) — Disk usage statistics; 1.2 released. · area: utilities
- [workerpool](https://github.com/josdejong/workerpool) — Worker pool for Node and browsers; 6.5 released. · area: utilities
- [smob](https://github.com/tada5hi/smob) — Safe object and array merging. · area: utilities
- [google-spreadsheet](https://github.com/theoephraim/node-google-spreadsheet) — Google Sheets wrapper; 4.1 released. · area: http-networking
- [ics](https://github.com/adamgibbons/ics) — iCalendar file generator; 3.5 released. · area: utilities
- [mongodb](https://github.com/mongodb/node-mongodb-native) — Official MongoDB driver; 6.1 released. · area: databases-orms
- [stripe](https://github.com/stripe/stripe-node) — Stripe API library; 13.6 released. · area: http-networking
- [i18n-iso-countries](https://github.com/michaelwittig/node-i18n-iso-countries) — Country names and ISO code conversion. · area: utilities
- [fusion.ssg](https://fusionssg.com/) — Static site framework; 1.2 released. · area: frontend-ui
- [stale-dep](https://github.com/sxzz/stale-dep) — Checks for stale node_modules. · area: build-tooling

## Worth learning next

- Use `--import` to preload instrumentation or loaders in an ESM app.
- Audit child_process calls in your code for command injection risks.
- Run depcheck on a service and prune unused dependencies.

## Source

- Issue on the web: https://nodeweekly.com/issues/502
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18aae3a11c028fd0)
