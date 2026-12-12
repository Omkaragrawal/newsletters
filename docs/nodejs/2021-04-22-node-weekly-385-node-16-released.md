---
title: "Node Weekly #385: Node 16 released"
source: "Node Weekly"
date: 2021-04-22
topic: nodejs
tags: [node-weekly, nodejs-releases, v8, prisma, puppeteer]
link: "https://nodeweekly.com/issues/385"
gmail_thread: "178fa744e56b504a"
---

## Summary

Node.js 16 becomes the Current release, replacing 15.x and due for LTS in October 2021, with Apple Silicon binaries, V8 9.0, stable timers promises and npm 7.10. Prisma declares its ORM ready for production, Cloudflare Workers announces support for Node packages through polyfill bundlers, and Addy Osmani shares web performance recipes for Puppeteer; tools include Volta 1.0.4, dbgr and RocksDB bindings.

## Key takeaways

- Node 16 ships Apple Silicon (M1) binaries, V8 9.0 with RegExp match indices and faster `super` property access, stable `timers/promises`, `Atomics.waitAsync` and npm 7.10.
- Node 16 becomes LTS in October 2021; Node 15 is replaced as the Current line.
- Prisma calls its ORM production-ready after two years of development.
- Cloudflare Workers can use Node packages that work with webpack or other polyfill bundlers.
- Puppeteer can emulate slow networks and CPUs and capture performance metrics for web perf testing.
- Volta 1.0.4 fetches native Apple Silicon Node builds for Node 16 and later.

## Links

- [Node.js 16 Available Now](https://nodejs.medium.com/node-js-16-available-now-7f5099a97e70) — Bethany Griggs announces Node 16 as the new Current line, replacing 15.x and heading to LTS in October 2021 (summary from the issue)
- [V8 release v9.0](https://v8.dev/blog/v8-release-90) — V8 9.0, now in Node 16, with performance gains and faster `super` property access (summary from the issue)
- [RegExp match indices](https://v8.dev/features/regexp-match-indices) — Explains the `d` flag that returns start and end indices of matches (summary from the issue)
- [Atomics.wait, Atomics.notify, Atomics.waitAsync](https://v8.dev/features/atomics) — V8's explainer on atomics, including the new non-blocking `Atomics.waitAsync` (summary from the issue)
- [Prisma ORM Toolkit Now 'Ready For Production'](https://www.prisma.io/blog/prisma-the-complete-orm-inw24qjeawmb) — Nikolas Burk presents Prisma as production-ready after two years and outlines where it is going (summary from the issue)

### Quick bits

- [hapi pal v3 birthday edition](https://dev.to/hapipal/hapi-pal-v3-birthday-edition-n86) — A short note marking the third birthday celebrated by the hapi pal project (summary from the issue)
- [Releasing The GraphQL Guide](https://blog.graphql.guide/releasing-the-graphql-guide-d9be04747148) — John Resig and Loren Sands-Ramshaw release their GraphQL guide (summary from the issue)
- [Cloudflare announces support for Node.js packages](https://blog.cloudflare.com/node-js-support-cloudflare-workers/) — Cloudflare Workers will support Node packages that rely on webpack or other polyfill bundlers (summary from the issue)

### Tutorials and stories

- [Web Performance Recipes with Puppeteer](https://addyosmani.com/blog/puppeteer-recipes/) — Addy Osmani's examples for measuring performance metrics and simulating slow networks and CPUs (summary from the issue)
- [Three Services Where You Can Deploy a Node App for Free](https://blog.logrocket.com/free-services-deploy-node-js-app/) — Compares free hosting on Qovery, Vercel and Heroku and their free-tier limits (summary from the issue)
- [How to Convert HTML to an Image with Puppeteer from Node](https://cheatcode.co/tutorials/how-to-convert-html-to-an-image-using-puppeteer-in-node-js) — Generating images from HTML, for example social cards, using Puppeteer (summary from the issue)
- [Mongoose Internals: Schemas, Schema Options, and Models](https://thecodebarbarian.com/mongoose-internals-schemas-options-models.html) — Valeri Karpov explains how Mongoose works inside, aimed at would-be contributors (summary from the issue)
- [Work with GitHub Actions in Your Terminal with GitHub CLI](https://github.blog/2021-04-15-work-with-github-actions-in-your-terminal-with-github-cli/) — GitHub CLI 1.9.0 adds commands for working with Actions from the terminal (summary from the issue)
- [A Complete Guide To Incremental Static Regeneration (ISR) with Next.js](https://www.smashingmagazine.com/2021/04/incremental-static-regeneration-nextjs/) — Lee Robinson's comprehensive guide to ISR in Next.js (summary from the issue)

### Code and tools

- [Volta 1.0.4: The JavaScript Tool Installer and Launcher](https://volta.sh/) — Volta now fetches native Apple Silicon Node builds for Node 16+ (summary from the issue)
- [terminal-link 3.0: Create Clickable Links in the Terminal](https://github.com/sindresorhus/terminal-link) — Clickable links in terminals that support them (summary from the issue)
- [dbgr: A New Lightweight 'Debugger' for Node](https://github.com/privatenumber/dbgr) — A simple, lightweight debugging helper for Node (summary from the issue)
- [Pure C++ Node.js Bindings for RocksDB 5.0](https://github.com/Level/rocksdb) — Native bindings for the RocksDB key-value store (summary from the issue)
- [PDF to Printer 2.0: Print PDF Files from Node and Electron](https://github.com/artiebits/pdf-to-printer) — Prints PDF files from Node and Electron apps (summary from the issue)
- [supports-color 9.0: Detect Whether a Terminal Supports Color](https://github.com/chalk/supports-color) — Detects color support in the current terminal (summary from the issue)
- [node-express-boilerplate](https://github.com/hagopj13/node-express-boilerplate) — A starter for production-ready REST APIs with Express and Mongoose (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.0 with Apple Silicon binaries, V8 9.0, stable timers promises and npm 7.10. · area: runtime
- [V8](https://v8.dev/blog/v8-release-90) — Engine; 9.0 with match indices and faster super access. · area: runtime
- [prisma](https://www.npmjs.com/package/prisma) — ORM toolkit, now production-ready. · area: databases-orms
- [Cloudflare Workers](https://blog.cloudflare.com/node-js-support-cloudflare-workers/) — Edge runtime adding support for Node packages via polyfills. · area: devops-infra
- [puppeteer](https://www.npmjs.com/package/puppeteer) — Headless Chrome automation for perf recipes and HTML-to-image. · area: testing
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; internals series. · area: databases-orms
- [GitHub CLI](https://github.blog/2021-04-15-work-with-github-actions-in-your-terminal-with-github-cli/) — 1.9.0 adds GitHub Actions commands. · area: cli-terminal
- [next](https://www.npmjs.com/package/next) — React framework with incremental static regeneration. · area: web-frameworks
- [Volta](https://volta.sh/) — JavaScript tool installer; 1.0.4 fetches Apple Silicon Node builds. · area: build-tooling
- [terminal-link](https://github.com/sindresorhus/terminal-link) — Clickable terminal links; 3.0. · area: cli-terminal
- [dbgr](https://github.com/privatenumber/dbgr) — Lightweight debugger for Node. · area: utilities
- [rocksdb](https://github.com/Level/rocksdb) — C++ bindings for RocksDB; 5.0. · area: databases-orms
- [pdf-to-printer](https://github.com/artiebits/pdf-to-printer) — Print PDFs from Node and Electron; 2.0. · area: utilities
- [supports-color](https://github.com/chalk/supports-color) — Terminal color support detection; 9.0. · area: cli-terminal
- [node-express-boilerplate](https://github.com/hagopj13/node-express-boilerplate) — Express and Mongoose REST API boilerplate. · area: web-frameworks

## Worth learning next

- Plan the upgrade path from Node 14 to Node 16 LTS and test with `timers/promises`.
- Prisma migrations and the trade-offs against TypeORM or Knex for a Postgres service.
- Edge runtimes like Cloudflare Workers and which Node APIs they can and cannot provide.

## Source

- Issue on the web: https://nodeweekly.com/issues/385
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/178fa744e56b504a)
