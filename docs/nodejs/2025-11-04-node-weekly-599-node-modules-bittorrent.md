---
title: "Node Weekly #599: Importing Node modules from BitTorrent?"
source: "Node Weekly"
date: 2025-11-04
topic: nodejs
tags: [node-weekly, nodejs-releases, migrations, lts, module-hooks]
link: "https://nodeweekly.com/issues/599"
gmail_thread: "19a5012e12ac5ae5"
---

## Summary

The Node core team published an official v22 to v24 migration guide, backed by userland codemods, as Node 24 becomes the active LTS with v24.11.0. An experiment uses Node's module customization hooks to import modules over BitTorrent, and Vercel adds native Bun support and zero-config Fastify. The issue also covers npm's upcoming classic token revocation, hosting Node apps on Hugging Face Spaces, a team's move from Python to Node, and routing with `URLPattern` in Node 24.

## Key takeaways

- Node 24 is now active LTS (v24.11.0); the official v22-to-v24 migration guide lists the code changes needed.
- Official codemods automate parts of upgrades, such as rewriting `import ... assert` to `import ... with`.
- Module customization hooks can intercept and redirect imports, shown with a BitTorrent loader.
- npm will soon revoke all classic tokens and stop creating new ones; move CI to granular tokens or trusted publishing.
- Node 24 ships `URLPattern`, enough for a framework-free router.
- Vercel now runs Bun natively and Fastify apps with zero config; Electron 39 moves to Node 22.20 and V8 14.2.

## Links

- [Node v22 to v24 Migration Guide](https://nodejs.org/en/blog/migrations/v22-to-v24) — The core team's guide to the changes needed to move from Node 22 to 24. (summary from the issue)
- [Node v20 to v22 migration guide](https://nodejs.org/en/blog/migrations/v20-to-v22) — The earlier guide for the 20-to-22 upgrade. (summary from the issue)
- [Node v14 to v16 migration guide](https://nodejs.org/en/blog/migrations/v14-to-v16) — Migration notes for the 14-to-16 upgrade. (summary from the issue)
- [Node v12 to v14 migration guide](https://nodejs.org/en/blog/migrations/v12-to-v14) — Migration notes for the 12-to-14 upgrade. (summary from the issue)
- [Userland migrations](https://nodejs.org/en/learn/getting-started/userland-migrations) — Official codemods that automate upgrade changes such as import attributes syntax. (summary from the issue)
- [Importing Node Modules from BitTorrent](https://evanhahn.com/node-torrent-import/) — An experiment using module customization hooks to load imports over BitTorrent. (summary from the issue)
- [Module customization hooks](https://nodejs.org/docs/latest-v21.x/api/module.html#customization-hooks) — Node's API for intercepting module resolution and loading. (summary from the issue)
- [Node.js 24 Becomes LTS: What You Need to Know](https://nodesource.com/blog/nodejs-24-becomes-lts) — What Node 24 LTS brings and how it compares with Node 22. (summary from the issue)
- [Node v24.11.0](https://nodejs.org/en/blog/release/v24.11.0) — The release that moved Node 24 to active LTS. (summary from the issue)

### In brief

- [Node.js v25.1.0 (Current)](https://nodejs.org/en/blog/release/v25.1.0) — The latest Current release. (summary from the issue)
- [npm authentication and token changes](https://github.blog/changelog/2025-09-29-strengthening-npm-security-important-changes-to-authentication-and-token-management/) — npm will revoke classic tokens and stop creating new ones. (summary from the issue)
- [Vercel adds native Bun support](https://bun.com/blog/vercel-adds-native-bun-support) — Vercel can now run apps on the Bun runtime. (summary from the issue)
- [Zero-configuration support for Fastify on Vercel](https://vercel.com/changelog/zero-configuration-support-for-fastify) — Fastify apps deploy to Vercel without configuration. (summary from the issue)
- [Running Node.js in a Hugging Face Space](https://blog.tomayac.com/2025/11/03/running-nodejs-in-a-hugging-face-space/) — Using Hugging Face Spaces to host small Node servers now that Glitch is closing. (summary from the issue)
- [Hugging Face Spaces](https://huggingface.co/spaces) — The hosting platform used in the article. (summary from the issue)
- [Changes are coming to Glitch](https://blog.glitch.com/post/changes-are-coming-to-glitch) — Glitch's announcement about winding down its hosting. (summary from the issue)

### Articles

- [Why We Migrated from Python to Node.js](https://blog.yakkomajuri.com/blog/python-to-node) — A team explains its move from Python to Node and its satisfaction with MikroORM. (summary from the issue)
- [Why NaN !== NaN](https://pzarycki.com/en/posts/js-nan/) — The IEEE 754 reasoning behind NaN never equalling itself. (summary from the issue)
- [Using URLPattern as a Framework-Free Router in Node 24](https://jsdev.space/urlpattern-router-node24/) — Routing requests with the built-in `URLPattern` instead of a framework. (summary from the issue)

### Code and tools

- [image-dimensions](https://github.com/sindresorhus/image-dimensions) — Reads pixel width and height of common image formats in any JS environment. (summary from the issue)
- [image-size](https://github.com/image-size/image-size) — A Node-only alternative that supports more image formats. (summary from the issue)
- [type-flag](https://github.com/privatenumber/type-flag) — Typed command-line argument parser. (summary from the issue)
- [Electron 39.0](https://www.electronjs.org/blog/electron-39-0) — Upgrades Chromium to 142, V8 to 14.2 and Node to 22.20. (summary from the issue)
- [on-change](https://github.com/sindresorhus/on-change) — Proxy-based recursive change watching for objects and arrays, now at 6.0. (summary from the issue)
- [sitemap.js](https://github.com/ekalinin/sitemap.js) — XML sitemap library and CLI, now ESM-first at 9.0. (summary from the issue)
- [Dependency Cruiser](https://github.com/sverweij/dependency-cruiser) — Dependency visualisation tool, now at 17.2. (summary from the issue)
- [pnpm 10.20](https://pnpm.io/blog/releases/10.20) — Adds `pnpm help --all`. (summary from the issue)
- [express-useragent](https://github.com/biggora/express-useragent) — Fast user-agent parser and Express middleware, now at 2.0. (summary from the issue)
- [jsdom](https://github.com/jsdom/jsdom) — Pure JS DOM and HTML implementation, now at 27.1. (summary from the issue)
- [Immer](https://immerjs.github.io/immer/) — Library for working with immutable state, now at 10.2. (summary from the issue)
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express, now at 8.2. (summary from the issue)
- [npq](https://github.com/lirantal/npq) — Audits npm packages before install, now at 3.14. (summary from the issue)
- [rimraf](https://github.com/isaacs/rimraf) — Node version of `rm -rf`, now at 6.1. (summary from the issue)
- [Ink](https://github.com/vadimdemedes/ink) — Build CLI apps with React, now at 6.4. (summary from the issue)
- [ESLint v9.39.1 released](https://eslint.org/blog/2025/11/eslint-v9.39.1-released/) — The latest ESLint patch release. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 24.11.0 moves 24 to active LTS, 25.1.0 Current released. · area: runtime
- [Node userland migrations](https://nodejs.org/en/learn/getting-started/userland-migrations) — Official codemods for Node version upgrades. · area: build-tooling
- [npm](https://www.npmjs.com/package/npm) — Registry is revoking classic tokens. · area: security
- [Bun](https://bun.sh/) — JavaScript runtime, now natively supported on Vercel. · area: runtime
- [fastify](https://www.npmjs.com/package/fastify) — Web framework, now zero-config on Vercel. · area: web-frameworks
- [MikroORM](https://mikro-orm.io/) — TypeScript ORM praised in a Python-to-Node migration story. · area: databases-orms
- [image-dimensions](https://github.com/sindresorhus/image-dimensions) — Gets image width and height in any JS runtime. · area: utilities
- [image-size](https://github.com/image-size/image-size) — Node-only image dimension reader with more formats. · area: utilities
- [type-flag](https://github.com/privatenumber/type-flag) — Typed CLI argument parsing. · area: cli-terminal
- [Electron](https://www.electronjs.org/blog/electron-39-0) — Desktop framework; 39.0 moves to Chromium 142 and Node 22.20. · area: frontend-ui
- [on-change](https://github.com/sindresorhus/on-change) — Watches objects and arrays for changes via Proxy; 6.0 released. · area: utilities
- [sitemap](https://github.com/ekalinin/sitemap.js) — Sitemap generator library and CLI; 9.0 is ESM-first. · area: utilities
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) — Dependency validation and graphs; 17.2 released. · area: build-tooling
- [pnpm](https://pnpm.io/blog/releases/10.20) — Package manager; 10.20 adds help --all. · area: build-tooling
- [express-useragent](https://github.com/biggora/express-useragent) — User-agent parsing middleware; 2.0 released. · area: web-frameworks
- [jsdom](https://github.com/jsdom/jsdom) — DOM for Node tests; 27.1 released. · area: testing
- [immer](https://immerjs.github.io/immer/) — Immutable state helper; 10.2 released. · area: utilities
- [express-rate-limit](https://github.com/express-rate-limit/express-rate-limit) — Rate limiting for Express; 8.2 released. · area: security
- [npq](https://github.com/lirantal/npq) — Pre-install package auditing; 3.14 released. · area: security
- [rimraf](https://github.com/isaacs/rimraf) — Recursive delete for Node; 6.1 released. · area: cli-terminal
- [ink](https://github.com/vadimdemedes/ink) — React for CLIs; 6.4 released. · area: cli-terminal
- [ESLint](https://eslint.org/) — Linter; 9.39.1 released. · area: build-tooling

## Worth learning next

- Planning a Node 22 to 24 upgrade for production services using the official guide and codemods.
- Module customization hooks for loaders, mocking and instrumentation.
- Migrating npm automation off classic tokens before they are revoked.

## Source

- Issue on the web: https://nodeweekly.com/issues/599
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19a5012e12ac5ae5)
