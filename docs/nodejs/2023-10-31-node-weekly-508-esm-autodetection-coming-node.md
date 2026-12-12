---
title: "Node Weekly #508: ES module autodetection coming to Node"
source: "Node Weekly"
date: 2023-10-31
topic: nodejs
tags: [node-weekly, es-modules, nodejs-releases, lts, npm-security, express]
link: "https://nodeweekly.com/issues/508"
gmail_thread: "18b86ab8b48920ac"
---

## Summary

Node v21.1 adds an experimental flag that runs files as ES modules when their syntax shows they are ESM, and Node 20.9.0 makes Node 20 the Active LTS line until October 2024. The issue also covers Sindre Sorhus on replacing Buffer with Uint8Array, GitHub scanning public npm packages for leaked secrets, Bloomberg's investment in Node, whether Express is still the default framework, and releases including Mongoose 8.0, node-gyp 10 and resvg-js 2.6.

## Key takeaways

- Node 21.1 adds `--experimental-detect-module` to run ESM automatically when ESM syntax is found; default-on is planned later.
- Node 20.9.0 ("Iron") makes Node 20 the Active LTS release until October 2024.
- Sindre Sorhus recommends moving from Buffer to the cross-runtime Uint8Array and offers a helper package.
- GitHub now scans all public npm packages for leaked secrets and notifies the secret's provider, not the maintainer.
- resvg-js 2.6 claims up to 115x faster rendering of large SVGs to PNG.
- Mongoose 8.0 is out with a migration guide from 7.x; pnpm 8.10 can install dependencies for multiple architectures.

## Links

- [Node v21.1.0 (Current)](https://nodejs.org/en/blog/release/v21.1.0) — Release adding --experimental-detect-module for automatic ESM detection (summary from the issue)
- [PR #50096: detect ESM syntax](https://github.com/nodejs/node/pull/50096) — The pull request with a detailed write-up of how module detection works (summary from the issue)
- [Node v20.9.0 (LTS)](https://nodejs.org/en/blog/release/v20.9.0) — First release of Node 20 as Active LTS, a status it keeps until October 2024 (summary from the issue)
- [Goodbye, Node.js Buffer](https://sindresorhus.com/blog/goodbye-nodejs-buffer) — Sindre Sorhus argues for using Uint8Array instead of Buffer and provides a helper package (summary from the issue)

### In brief

- [Secret scanning now scans public npm packages](https://github.blog/changelog/2023-10-26-secret-scanning-scans-public-npm-packages/) — GitHub scans public npm packages for leaked secrets and alerts the affected provider (summary from the issue)
- [One week left in the mascot contest](https://twitter.com/nodejs/status/1718961444597948552) — The Node.js mascot contest closes in a week (summary from the issue)
- [Eleventy passes seven million downloads](https://www.11ty.dev/blog/seven-million/) — The Node-based static site generator marks seven million lifetime downloads (summary from the issue)
- [Bloomberg invests in Node.js, shouldn't you?](https://www.nearform.com/blog/bloomberg-invests-in-node-js-shouldnt-you/) — Daniel Ehrenberg on how Bloomberg supports the Node ecosystem and why other companies should (summary from the issue)
- [npm modules in Netlify Edge Functions](https://www.netlify.com/blog/support-for-npm-modules-in-edge-functions/) — Netlify now supports npm modules in its edge functions (summary from the issue)
- [What's new in Node.js 21](https://blog.appsignal.com/2023/10/25/whats-new-in-nodejs-21.html) — AppSignal's recap of the Node 21 release (summary from the issue)
- [Is Express still the de facto choice?](https://news.ycombinator.com/item?id=38059004) — Hacker News thread on whether Express remains the default Node web framework (summary from the issue)

### Articles

- [The Basics of Using SQL Server from Node](https://www.sitepoint.com/mssql-with-node-js/) — Dianne Pena introduces connecting to and querying SQL Server from Node (summary from the issue)
- [An Introduction to Testing and Code Quality in Node](https://www.honeybadger.io/blog/node-testing/) — Samson Omojola covers testing approaches and code quality tooling (summary from the issue)

### Code and tools

- [resvg-js](https://github.com/yisibl/resvg-js) — Rust-based SVG to PNG renderer for Node and browsers; 2.6 claims up to 115x faster rendering of large files (summary from the issue)
- [Express Slow Down](https://github.com/express-rate-limit/express-slow-down) — Middleware that slows repeated requests to sensitive endpoints such as password resets; 2.0 released (summary from the issue)
- [ImapFlow](https://imapflow.com/) — Modern, easy-to-use IMAP client library (summary from the issue)
- [Express TypeScript Skeleton](https://github.com/borjapazr/express-typescript-skeleton) — Template for a REST API with Express, TypeScript, ESLint and Prettier (summary from the issue)
- [crypto-hash](https://github.com/sindresorhus/crypto-hash) — One hashing API using native crypto in Node and the Web Crypto API in browsers; 3.0 released (summary from the issue)

### Releases

- [Mongoose](https://github.com/Automattic/mongoose) — MongoDB object modelling; 8.0 released (summary from the issue)
- [Migrating to Mongoose 8](https://mongoosejs.com/docs/migrating_to_8.html) — Guide to the breaking changes from 7.x to 8.0 (summary from the issue)
- [pnpm v8.10.0 release](https://github.com/pnpm/pnpm/releases/tag/v8.10.0) — pnpm can now install dependencies for multiple architectures (summary from the issue)
- [node-gyp v10.0.0 release](https://github.com/nodejs/node-gyp/releases/tag/v10.0.0) — Major release of the native addon build tool (summary from the issue)
- [Axios](https://github.com/axios/axios) — Promise-based HTTP client; 1.6 released (summary from the issue)
- [NodeBB](https://github.com/NodeBB/NodeBB) — Node-based forum system; 3.5 released (summary from the issue)
- [MikroORM](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM; 5.9 released (summary from the issue)
- [eslint-formatter-pretty](https://github.com/sindresorhus/eslint-formatter-pretty) — Prettier ESLint output formatter; 6.0 released (summary from the issue)
- [Opal v1.8.0 release](https://github.com/opal/opal/releases/tag/v1.8.0) — Ruby-to-JavaScript transpiler release (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/en/blog/release/v21.1.0) — Runtime; 21.1 adds ESM detection, 20.9.0 becomes Active LTS. · area: runtime
- [uint8array-extras](https://www.npmjs.com/package/uint8array-extras) — Sindre's helpers for working with Uint8Array instead of Buffer. · area: utilities
- [@11ty/eleventy](https://www.npmjs.com/package/@11ty/eleventy) — Static site generator, past seven million downloads. · area: frontend-ui
- [express](https://www.npmjs.com/package/express) — Web framework debated as the default choice. · area: web-frameworks
- [mssql](https://www.npmjs.com/package/mssql) — SQL Server client used from Node. · area: databases-orms
- [@resvg/resvg-js](https://github.com/yisibl/resvg-js) — SVG renderer; 2.6 much faster on large files. · area: utilities
- [express-slow-down](https://github.com/express-rate-limit/express-slow-down) — Slows repeated requests; 2.0 released. · area: security
- [imapflow](https://imapflow.com/) — IMAP client library. · area: http-networking
- [express-typescript-skeleton](https://github.com/borjapazr/express-typescript-skeleton) — Express and TypeScript API template. · area: web-frameworks
- [crypto-hash](https://github.com/sindresorhus/crypto-hash) — Cross-environment hashing; 3.0 released. · area: security
- [mongoose](https://github.com/Automattic/mongoose) — MongoDB ODM; 8.0 released. · area: databases-orms
- [pnpm](https://github.com/pnpm/pnpm) — Package manager; 8.10 supports multi-arch installs. · area: build-tooling
- [node-gyp](https://github.com/nodejs/node-gyp) — Native addon build tool; 10.0 released. · area: build-tooling
- [axios](https://github.com/axios/axios) — HTTP client; 1.6 released. · area: http-networking
- [NodeBB](https://github.com/NodeBB/NodeBB) — Forum software; 3.5 released. · area: web-frameworks
- [@mikro-orm/core](https://github.com/mikro-orm/mikro-orm) — TypeScript ORM; 5.9 released. · area: databases-orms
- [eslint-formatter-pretty](https://github.com/sindresorhus/eslint-formatter-pretty) — ESLint formatter; 6.0 released. · area: build-tooling
- [opal](https://github.com/opal/opal) — Ruby-to-JavaScript compiler; 1.8 released. · area: build-tooling

## Worth learning next

- Test `--experimental-detect-module` on scripts that lack a package.json type field.
- Plan upgrades of production services to Node 20 LTS.
- Replace Buffer-specific code with Uint8Array in a library meant to run on several runtimes.

## Source

- Issue on the web: https://nodeweekly.com/issues/508
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18b86ab8b48920ac)
