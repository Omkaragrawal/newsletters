---
title: "Node Weekly #513: 100,000 stars within reach for Node"
source: "Node Weekly"
date: 2023-12-05
topic: nodejs
tags: [node-weekly, nodejs-releases, electron, biome, playwright, pnpm]
link: "https://nodeweekly.com/issues/513"
gmail_thread: "18c3a724d04fd9bf"
---

## Summary

Node v21.3.0 adds `--disable-warning` and a faster `fs.writeFileSync` (with v21.4.0 fixing a regression it caused), while the LTS lines get boosts: 20.10.0 brings WebSocket and ESM detection and 18.19.0 ships npm 10. Electron recaps its 2023, Node's GitHub repo nears 100,000 stars, Biome wins the $10k Prettier challenge, and the issue lists tools including Vercel's Node File Trace, Got 14, AVA 6 and Undici 6.

## Key takeaways

- Node v21.3.0 adds `--disable-warning` and speeds up `fs.writeFileSync` in some cases; v21.4.0 fixes a regression from that change.
- Node v20.10.0 LTS adds WebSocket and experimental ESM auto-detection; v18.19.0 LTS ships npm 10 and updates module customization hooks.
- Electron 28 includes Chromium 120, Node 18.18.2, V8 12.0 and ES module support.
- Biome's Rust formatter passed over 95% of Prettier's tests and won a $10k bounty.
- Vercel stops new Node 16 deployments from February 6, 2024.
- Got 14 requires Node 20; stay on Got 13 if you are on Node 18.

## Links

- [Node v21.3.0 (Current)](https://nodejs.org/en/blog/release/v21.3.0) — Adds --disable-warning and a faster fs.writeFileSync for some cases (summary from the issue)
- [A Recap of the Electron Ecosystem in 2023](https://www.electronjs.org/blog/ecosystem-2023-eoy-recap) — Electron's year in review, ending with Electron 28 and ES module support (summary from the issue)

### In brief

- [Node's GitHub repo](https://github.com/nodejs/node) — The Node repository was at 99,803 stars, close to 100k (summary from the issue)
- [Node v20.10.0 (LTS)](https://nodejs.org/en/blog/release/v20.10.0) — Adds WebSocket and an experimental flag to detect ESM code (summary from the issue)
- [Node v18.19.0 (LTS)](https://nodejs.org/en/blog/release/v18.19.0) — Brings npm 10 and changes to customization hooks and loaders (summary from the issue)
- [Deno Cron](https://deno.com/blog/cron) — Deno's cron-style function scheduling that runs locally and on Deno Deploy (summary from the issue)
- [Introducing Mongoose 8](https://thecodebarbarian.com/introducing-mongoose-8.html) — Valeri Karpov's detailed look at what Mongoose 8 changes (summary from the issue)
- [DevTools.fm episode 77](https://www.devtools.fm/episode/77) — Yagiz Nizipli talks about Node performance and the Ada URL parser (summary from the issue)
- [DevTools.fm episode video](https://www.youtube.com/watch?v=waEKI4V70CU) — Video version of the same podcast episode (summary from the issue)
- [Vercel Node.js 16 deprecation](https://vercel.com/changelog/node-js-16-deprecation) — Vercel blocks new Node 16 deployments from February 6, 2024 (summary from the issue)

### Articles

- [Advanced Patterns for Taking Page Element Screenshots with Playwright](https://lirantal.com/blog/advanced-usage-patterns-for-taking-page-element-screenshots-with-playwright/) — Liran Tal masks content, edits images or changes the DOM before taking Playwright screenshots (summary from the issue)
- [Biome Wins the Prettier Challenge](https://biomejs.dev/blog/biome-wins-prettier-challenge) — Biome's Rust formatter passes over 95% of Prettier's tests and takes the $10k bounty (summary from the issue)
- [I Replaced npm, yarn and nvm with pnpm](https://pawelgrzybek.com/i-replaced-npm-yarn-and-nvm-with-pnpm/) — Paweł Grzybek uses pnpm for both package and Node version management (summary from the issue)

### Code and tools

- [Pelias Placeholder](https://github.com/pelias/placeholder) — Stand-alone coarse geocoder mapping place names to coordinates and back (summary from the issue)
- [npmprune](https://github.com/xthezealot/npmprune) — Script that deletes files it deems unnecessary from node_modules, to be used with care (summary from the issue)
- [tldts](https://github.com/remusao/tldts#readme) — Fast extraction of hostnames, domains and public suffixes from URLs, with TypeScript types (summary from the issue)
- [Node File Trace](https://github.com/vercel/nft) — Vercel's tool that works out which files a Node app needs at runtime (summary from the issue)
- [Got](https://github.com/sindresorhus/got) — HTTP request library; v14 requires Node 20 (summary from the issue)
- [AVA v6.0.0](https://github.com/avajs/ava/releases/tag/v6.0.0) — Major release of the AVA test runner (summary from the issue)
- [AdminJS](https://adminjs.co/) — Admin interface for web apps; 7.5 released (summary from the issue)
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite from Node; 9.2.2 released (summary from the issue)
- [Nock](https://github.com/nock/nock) — HTTP mocking and expectations; 13.4 released (summary from the issue)
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node and Python interop; 1.1 released (summary from the issue)
- [Undici v6.0.0](https://github.com/nodejs/undici/releases/tag/v6.0.0) — Major release of Node's HTTP client (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v21.3.0) — Runtime; 21.3/21.4 add --disable-warning, 20.10.0 and 18.19.0 LTS updates. · area: runtime
- [electron](https://www.electronjs.org/blog/ecosystem-2023-eoy-recap) — Desktop framework; Electron 28 adds ESM support. · area: frontend-ui
- [Deno](https://deno.com/blog/cron) — Runtime adding Deno Cron. · area: runtime
- [mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM; version 8 explained. · area: databases-orms
- [playwright](https://www.npmjs.com/package/playwright) — Browser testing with advanced screenshot patterns. · area: testing
- [@biomejs/biome](https://biomejs.dev/blog/biome-wins-prettier-challenge) — Rust formatter and linter that passed 95% of Prettier's tests. · area: build-tooling
- [prettier](https://www.npmjs.com/package/prettier) — Formatter whose test suite Biome matched. · area: build-tooling
- [pnpm](https://www.npmjs.com/package/pnpm) — Package manager that can also manage Node versions. · area: build-tooling
- [pelias-placeholder](https://github.com/pelias/placeholder) — Coarse geocoder. · area: utilities
- [npmprune](https://github.com/xthezealot/npmprune) — Prunes files from node_modules. · area: build-tooling
- [tldts](https://github.com/remusao/tldts) — Domain and public suffix parsing. · area: utilities
- [@vercel/nft](https://github.com/vercel/nft) — Node file tracing. · area: build-tooling
- [got](https://github.com/sindresorhus/got) — HTTP client; 14 requires Node 20. · area: http-networking
- [ava](https://github.com/avajs/ava) — Test runner; 6.0 released. · area: testing
- [adminjs](https://adminjs.co/) — Admin panel; 7.5 released. · area: web-frameworks
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — SQLite bindings; 9.2.2 released. · area: databases-orms
- [nock](https://github.com/nock/nock) — HTTP mocking; 13.4 released. · area: testing
- [JSPyBridge](https://github.com/extremeheat/JSPyBridge) — Node and Python bridge; 1.1 released. · area: utilities
- [undici](https://github.com/nodejs/undici) — HTTP client; 6.0 released. · area: http-networking

## Worth learning next

- Use `--disable-warning` to silence a specific known warning in CI logs.
- Trial Biome on a repo that currently uses Prettier and compare formatting speed.
- Use @vercel/nft to trim a serverless deployment bundle.

## Source

- Issue on the web: https://nodeweekly.com/issues/513
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18c3a724d04fd9bf)
