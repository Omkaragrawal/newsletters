---
title: "Node Weekly #387: RIP Node.js 10"
source: "Node Weekly"
date: 2021-05-06
topic: nodejs
tags: [node-weekly, esm, nodejs-releases, end-of-life, dependency-management]
link: "https://nodeweekly.com/issues/387"
gmail_thread: "17942d89fdab4d6b"
---

## Summary

Node.js 10 reaches end of life, Sindre Sorhus moves a large set of packages exclusively to ES modules, and Christoph Nakazawa starts a series arguing that dependency managers don't really manage your dependencies. Node 16.1 is a small fix release, V8 9.1 is announced and VS Code moves to Electron 12; tutorials cover synchronizing async functions, cloning objects with graph theory and SQLite types, and tools include terminal-image 2, Dotenv 9 and the MapSCII console map.

## Key takeaways

- Node 10 is end of life; run Node 12 or later, ideally 14+, to keep getting security fixes.
- Sindre Sorhus's packages are going ESM-only, so CommonJS consumers must use dynamic `import()` or pin older majors.
- npm, Yarn and pnpm install what you list but don't keep dependencies healthy; owning that is the team's job.
- Node 16.1 lets `filehandle.read()` from fsPromises work without parameters.
- VS Code 1.56 runs on Electron 12, which uses Node 14.16.
- SQLite's loose typing behaves differently from Postgres or MySQL, so check how values round-trip through your Node driver.

## Links

- [Sindre Tears Off the CommonJS Bandaid, Moves Exclusively to ES Modules](https://blog.sindresorhus.com/hello-modules-d1010b4e777b) — Sindre Sorhus announces a switch to pure ESM packages and points to a migration guide (summary from the issue)
- [Dependency Managers Don't Manage Your Dependencies](https://cpojer.net/posts/dependency-managers-dont-manage-your-dependencies) — Christoph Nakazawa explains what npm, Yarn and pnpm actually do and how to take ownership of dependencies (summary from the issue)
- [Node 16.1 (Current) Released](https://nodejs.org/en/blog/release/v16.1.0/) — A minor release of fixes, refactors and docs; fsPromises file handle `read` now works without parameters (summary from the issue)
- [Build a SaaS Platform with Stripe](https://jonmeyers.io/blog/build-a-saas-platform-with-stripe) — A tutorial series combining Auth0, Next.js, Prisma and Node into a SaaS platform with Stripe billing (summary from the issue)

### In short

- [Node.js 10 went end of life](https://twitter.com/nodejs/status/1388116425361874945) — The Node.js project's announcement that v10 reached end of life (summary from the issue)
- [Node.js 10 is being end-of-lifed today, but what does it all mean?](https://dev.to/lakatos88/node-js-10-is-being-end-of-lifed-today-but-what-does-it-all-mean-44ih) — An explainer of what end of life means for teams still on Node 10 (summary from the issue)
- [V8 v9.1](https://v8.dev/blog/v8-release-91) — V8 9.1 announcement, expected to reach Node soon (summary from the issue)
- [VS Code April 2021](https://code.visualstudio.com/updates/v1_56) — VS Code 1.56 moves to Electron 12 (Node 14.16) and tweaks JavaScript debugging (summary from the issue)

### Tutorials and stories

- [Synchronizing Async Functions in Node](https://www.youtube.com/watch?v=sPKYeQkzvVk) — A 31-minute video by Giuseppe Gurgone on coordinating async functions in Node (summary from the issue)
- [How to Build a Discord Bot with Node.js and Autocode](https://autocode.com/guides/how-to-build-a-discord-bot/) — Building a Discord bot with Node and the Autocode platform (summary from the issue)
- [Cloning JavaScript Objects with Graph Theory](https://andreasimonecosta.dev/posts/cloning-javascript-objects-with-graph-theory/) — Applies graph theory to the problem of deep-cloning JavaScript objects (summary from the issue)
- [Understanding Types with SQLite and Node.js](https://www.grouparoo.com/blog/understanding-types-sqlite-node) — How SQLite types behave when read and written from Node (summary from the issue)

### Code and tools

- [terminal-image 2.0: Display Images in the Terminal](https://github.com/sindresorhus/terminal-image) — Shows images in the terminal, with high-resolution support in iTerm2 (summary from the issue)
- [node-dev 7.0: Zero-Conf Node Process Restarting](https://github.com/fgnass/node-dev) — Hooks into `require` and restarts only when required files change (summary from the issue)
- [Dotenv 9.0: Load Environment Variables From `.env` in Node](https://github.com/motdotla/dotenv) — Version 9.0 after 18 months of incremental updates (summary from the issue)
- [sitemap.js 7.0: Sitemap Generation Library and CLI Tool](https://github.com/ekalinin/sitemap.js) — Generates XML sitemaps from code or the CLI (summary from the issue)
- [The Braintree Node.js Library 3.4](https://github.com/braintree/braintree_node) — The first major update to Braintree's Node client in a long while (summary from the issue)

### Other updated packages

- [node-wasm-run](https://github.com/wasm3/node-wasm-run) — Runs arbitrary WASM and WASI files on V8 (summary from the issue)
- [JZZ](https://github.com/jazz-soft/JZZ) — A MIDI library for Node and browsers (summary from the issue)
- [Terminal Kit](https://github.com/cronvel/terminal-kit) — A full terminal library for colors, keyboard and mouse handling and input widgets (summary from the issue)
- [Denoify](https://github.com/garronej/denoify) — Adds Deno support to a Node package without maintaining a separate port (summary from the issue)
- [is-interactive](https://github.com/sindresorhus/is-interactive) — Checks whether stdout or stderr is interactive (summary from the issue)

### OK, this is cool

- [MapSCII: A Text-Based World Map Renderer for the Console](https://github.com/rastapasta/mapscii) — A Node console map with mouse zoom and pan, also playable over telnet (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 16.1 fix release, and Node 10 reaches end of life. · area: runtime
- [V8](https://v8.dev/blog/v8-release-91) — Engine; 9.1 announced. · area: runtime
- [VS Code](https://code.visualstudio.com/updates/v1_56) — Editor; 1.56 moves to Electron 12. · area: build-tooling
- [stripe](https://www.npmjs.com/package/stripe) — Payments SDK used in the SaaS series. · area: utilities
- [prisma](https://www.npmjs.com/package/prisma) — ORM used in the SaaS series. · area: databases-orms
- [terminal-image](https://github.com/sindresorhus/terminal-image) — Images in the terminal; 2.0. · area: cli-terminal
- [node-dev](https://github.com/fgnass/node-dev) — Restart on file changes; 7.0. · area: cli-terminal
- [dotenv](https://github.com/motdotla/dotenv) — Load .env files; 9.0. · area: utilities
- [sitemap](https://github.com/ekalinin/sitemap.js) — Sitemap library and CLI; 7.0. · area: utilities
- [braintree](https://github.com/braintree/braintree_node) — Braintree payments client; 3.4. · area: utilities
- [node-wasm-run](https://github.com/wasm3/node-wasm-run) — Run WASM/WASI files on V8. · area: runtime
- [JZZ](https://github.com/jazz-soft/JZZ) — MIDI library. · area: utilities
- [terminal-kit](https://github.com/cronvel/terminal-kit) — Full-featured terminal library. · area: cli-terminal
- [denoify](https://github.com/garronej/denoify) — Make Node packages Deno-compatible. · area: build-tooling
- [is-interactive](https://github.com/sindresorhus/is-interactive) — Detect interactive stdout/stderr. · area: cli-terminal
- [mapscii](https://github.com/rastapasta/mapscii) — Console world map renderer. · area: cli-terminal

## Worth learning next

- An upgrade plan off end-of-life Node versions, with CI matrices for supported LTS lines.
- Consuming ESM-only packages from a CommonJS codebase with dynamic `import()`.
- Dependency hygiene: auditing, deduplicating and pruning a large `node_modules`.

## Source

- Issue on the web: https://nodeweekly.com/issues/387
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/17942d89fdab4d6b)
