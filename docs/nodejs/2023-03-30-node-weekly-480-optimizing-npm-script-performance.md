---
title: "Node Weekly #480: Optimizing npm script performance"
source: "Node Weekly"
date: 2023-03-30
topic: nodejs
tags: [node-weekly, npm, performance, nodejs-releases, worker-threads]
link: "https://nodeweekly.com/issues/480"
gmail_thread: "1873325ae7b0431d"
---

## Summary

Marvin Hagemeister's series on speeding up the JavaScript ecosystem turns to npm scripts, cutting their startup overhead from about 400 ms to around 22 ms. The issue also covers an analysis claiming half of new npm packages are SEO spam, Node 16.20.0 LTS, Cloudflare Workers adding Node APIs like AsyncLocalStorage, and Mongoose work on Cassandra support. Tools include np 7.7 for safer publishing, Nano JSX, Concurrent.js for loading modules into worker threads, pnpm 8.1 and Sharp 0.32.

## Key takeaways

- Running scripts through `npm run` carries hundreds of milliseconds of overhead that can be cut to about 22 ms, which adds up in CI and dev loops.
- A large share of newly published npm packages appear to be placeholder or SEO-spam packages linking to dubious sites.
- Node 16.20.0 LTS mainly updates npm and undici and backports externally shared JS builtins.
- Cloudflare Workers now support AsyncLocalStorage, EventEmitter and Buffer, with more Node APIs planned.
- Azure Functions has a v4 Node programming model in preview that changes how functions are defined.
- pnpm 8.1 adds a `dedupe-direct-deps` setting (off by default) for workspace symlinking.

## Links

- [Are Half of New npm Packages Just Junk?](https://blog.sandworm.dev/one-in-two-new-npm-packages-is-seo-spam-right-now) — Sandworm's analysis claiming many new npm packages are placeholders whose READMEs point to dubious sites. (summary from the issue)
- [Node v16.20.0 (LTS) Released](https://nodejs.org/en/blog/release/v16.20.0) — A minor LTS release updating npm and undici and backporting externally shared JS builtins. (summary from the issue)
- [Speeding Up the JavaScript Ecosystem: npm Scripts](https://marvinh.dev/blog/speeding-up-javascript-ecosystem-part-4/) — Marvin Hagemeister profiles npm script startup and cuts its overhead from roughly 400 ms to 22 ms. (summary from the issue)
- [Node.js Compatibility for Cloudflare Workers](https://blog.cloudflare.com/workers-node-js-asynclocalstorage/) — Cloudflare adds Node APIs such as AsyncLocalStorage, EventEmitter and Buffer to Workers, with more planned. (summary from the issue)
- [A Business Case for SvelteKit](https://elliscs.hashnode.dev/a-business-case-for-sveltekit) — Chris Ellis describes moving a product from Meteor to SvelteKit and the performance and UX results. (summary from the issue)
- [Understanding module.exports and exports in Node](https://www.sitepoint.com/understanding-module-exports-exports-node-js/) — James Hibbard explains how `module.exports` and `exports` differ in CommonJS. (summary from the issue)

### In brief

- [npm is joining GitHub](https://github.blog/2020-03-16-npm-is-joining-github/) — The 2020 announcement, linked as a reminder that npm has been part of GitHub for three years. (summary from the issue)
- [We're working on Cassandra support for Mongoose](https://thecodebarbarian.com/were-working-on-cassandra-support-for-mongoose.html) — Mongoose's lead maintainer describes Cassandra support via the stargate-mongoose package. (summary from the issue)
- [The Technically Database Database](https://technically.dev/database-database) — A plain-language overview of popular database options. (summary from the issue)
- [Azure Functions: version 4 of the Node.js programming model is in preview](https://techcommunity.microsoft.com/t5/apps-on-azure-blog/azure-functions-version-4-of-the-node-js-programming-model-is-in/ba-p/3773541) — Microsoft previews a new way to structure and define Node functions on Azure. (summary from the issue)
- [The Landscape of npm Packages for CLI Apps](https://blog.kilpatrick.cloud/posts/node-cli-app-packages/) — Joey Kilpatrick surveys npm packages for CLI output, argument parsing and user input. (summary from the issue)

### Code and tools

- [np 7.7.0: A Better npm publish](https://github.com/sindresorhus/np) — An interactive publishing tool that checks, tests and pushes your package and tags. (summary from the issue)
- [Nano JSX](https://nanojsx.io/) — A lightweight JSX library without a virtual DOM, built for server-side rendering with on-demand hydration. (summary from the issue)
- [Concurrent.js: Load Modules into Background Threads](https://github.com/bitair-org/concurrent.js) — Loads modules into worker threads in Node or Web Workers in browsers dynamically. (summary from the issue)
- [pnpm 8.1 release](https://github.com/pnpm/pnpm/releases/tag/v8.1.0) — Adds the `dedupe-direct-deps` setting for workspace dependencies. (summary from the issue)
- [Sharp 0.32.0](https://github.com/lovell/sharp) — libvips-based image processing for resizing, rotating, cropping and gamma correction. (summary from the issue)
- [Sharp resize API docs](https://sharp.pixelplumbing.com/api-resize) — Documentation for Sharp's resize operations. (summary from the issue)
- [JZZ 1.6.1](https://jazz-soft.net/doc/JZZ/) — Docs for a MIDI library for Node and browsers. (summary from the issue)

## Packages and tools

- [npm](https://www.npmjs.com/package/npm) — Package manager whose script runner overhead is profiled and reduced. · area: build-tooling
- [Node.js](https://nodejs.org/) — Runtime; 16.20.0 LTS updates npm and undici. · area: runtime
- [undici](https://www.npmjs.com/package/undici) — HTTP client inside Node, updated in 16.20.0. · area: http-networking
- [SvelteKit](https://www.npmjs.com/package/@sveltejs/kit) — Svelte app framework adopted in place of Meteor. · area: web-frameworks
- [stargate-mongoose](https://www.npmjs.com/package/stargate-mongoose) — Lets Mongoose work with Cassandra through Stargate. · area: databases-orms
- [Mongoose](https://www.npmjs.com/package/mongoose) — MongoDB ODM gaining Cassandra support. · area: databases-orms
- [np](https://github.com/sindresorhus/np) — Interactive, safer `npm publish`; 7.7.0 released. · area: build-tooling
- [Nano JSX](https://nanojsx.io/) — SSR-first JSX library with no virtual DOM. · area: frontend-ui
- [Concurrent.js](https://github.com/bitair-org/concurrent.js) — Runs modules in worker threads or Web Workers. · area: utilities
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.1 adds dedupe-direct-deps. · area: build-tooling
- [Sharp](https://github.com/lovell/sharp) — High-performance image processing via libvips; 0.32.0 released. · area: utilities
- [Unfurl](https://github.com/jacktuck/unfurl) — oEmbed, Twitter and Open Graph metadata scraper; 6.3 released. · area: http-networking
- [JZZ](https://jazz-soft.net/doc/JZZ/) — MIDI library for Node and browsers; 1.6.1 released. · area: utilities
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 2.8.10 released. · area: web-frameworks
- [moon](https://github.com/moonrepo/moon) — Rust-powered task runner and repo management tool; 1.0 released. · area: build-tooling
- [Strapi](https://github.com/strapi/strapi) — Headless CMS; 4.9 released. · area: web-frameworks
- [Prisma](https://github.com/prisma/prisma) — ORM for Node and TypeScript; 4.12 released. · area: databases-orms

## Worth learning next

- Profiling Node startup time (`--cpu-prof`) for CLIs and scripts.
- AsyncLocalStorage for request-scoped context (logging, tracing) in Node and on Workers.

## Source

- Issue on the web: https://nodeweekly.com/issues/480
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1873325ae7b0431d)
