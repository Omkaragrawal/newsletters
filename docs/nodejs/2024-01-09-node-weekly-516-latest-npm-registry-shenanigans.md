---
title: "Node Weekly #516: The latest npm registry shenanigans"
source: "Node Weekly"
date: 2024-01-09
topic: nodejs
tags: [node-weekly, npm, supply-chain-security, benchmarking, orm, linting]
link: "https://nodeweekly.com/issues/516"
gmail_thread: "18ceece8ff4ba34a"
---

## Summary

The first issue of 2024 leads with the "everything" npm package, which depended on every public package and caused trouble for the registry, plus a survey of benchmarking options in Node and work on speeding up Node's module loader. MikroORM 6 goes stable, and the tools section covers Dependency Cruiser 16, Oxlint, Secretlint, c8 9 and a long list of library releases.

## Key takeaways

- An "everything" package that depended on all public npm packages produced millions of transitive dependencies and showed how a single publish can strain the registry.
- Benchmarking is getting fresh attention as Node competes with Deno and Bun; there are several libraries to choose from, each with trade-offs.
- MikroORM 6 is stable, with strict partial loading and cursor-based pagination.
- Oxlint claims to be 50-100x faster than ESLint with zero config, but it is not yet a full ESLint replacement.
- Node now has a built-in `--watch` flag, which may be enough instead of nodemon for simple restart-on-change workflows.
- c8 9 builds coverage reports from Node's built-in V8 coverage and works with Istanbul reporters.
- Chai's linked release is v5.0.0, which is ESM only.

## Links

- [When 'Everything' Becomes Too Much: Fresh npm Package Chaos](https://socket.dev/blog/when-everything-becomes-too-much) — Socket's account of a package that depended on every public npm package, the millions of transitive dependencies it created and the problems that followed. (summary from the issue)
- [npm install everything](https://uncenter.dev/posts/npm-install-everything/) — A behind-the-scenes story from one of the people involved in creating the "everything" package. (summary from the issue)
- [The State of Benchmarking in Node.js](https://www.webpro.nl/articles/the-state-of-benchmarking-in-nodejs) — Lars Kappert surveys the benchmarking tools available to Node developers now that runtime performance is a hot topic again. (summary from the issue)
- [Improving Node.js loader performance](https://sentry.engineering/blog/improving-nodejs-loader-performance) — Yagiz Nizipli describes work to make Node's module loader faster. (summary from the issue)
- [MikroORM 6: The Polished, Flexible ORM](https://mikro-orm.io/blog/mikro-orm-6-released) — Release announcement for MikroORM 6, covering strict partial loading, cursor-based pagination and developer-experience improvements. (summary from the issue)

### In brief

- [2023 JavaScript Rising Stars](https://risingstars.js.org/2023/en) — Yearly ranking of the JavaScript projects that gained the most GitHub stars, including a back-end and full-stack category. (summary from the issue)
- [V8 holiday season 2023](https://v8.dev/blog/holiday-season-2023) — The V8 team reviews how the engine got faster and safer during 2023 and what is planned next. (summary from the issue)
- [Deno 1.39](https://deno.com/blog/v1.39) — Deno release that brings WebGPU support back. (summary from the issue)
- [Bun v1.0.21](https://bun.sh/blog/bun-v1.0.21) — Bun release adding `console.table` support. (summary from the issue)
- [Supabase Edge Functions support npm modules and Node built-ins](https://supabase.com/blog/edge-functions-node-npm) — Supabase's edge functions can now use npm packages and Node's built-in APIs. (summary from the issue)
- [List of JS engines, runtimes and interpreters](https://gist.github.com/guest271314/bd292fc33e1b30dede0643a283fadc6a) — A long gist cataloguing JavaScript engines, runtimes and interpreters. (summary from the issue)
- [The Complete Playwright Cheatsheet](https://proxiesapi.com/articles/the-complete-playwright-cheatsheet) — Quick reference for the basic Playwright operations used to automate Chromium, Firefox or WebKit from Node. (summary from the issue)

### Code and tools

- [Dependency Cruiser 16.0](https://github.com/sverweij/dependency-cruiser) — Tool for validating and visualising a project's module dependencies, with sample graphs of real projects. (summary from the issue)
- [Node Boilerplate 2.0](https://github.com/santoshshinde2012/node-boilerplate) — Opinionated starter for Express microservices in TypeScript with tests set up. (summary from the issue)
- [Nodemon 3](https://nodemon.io/) — Restarts a Node process when files change; the issue notes Node's own `--watch` may be enough now. (summary from the issue)
- [Announcing Oxlint](https://oxc-project.github.io/blog/2023-12-12-announcing-oxlint.html) — Introduces a zero-config Rust linter claimed to be 50-100x faster than ESLint, though not a drop-in replacement. (summary from the issue)
- [Secretlint](https://github.com/secretlint/secretlint) — Linter that catches credentials before they are committed, usable locally or in CI. (summary from the issue)
- [jsvu 2.2](https://github.com/GoogleChromeLabs/jsvu) — Installs JavaScript engines on macOS, Linux and Windows without building them from source. (summary from the issue)
- [c8 v9.0](https://github.com/bcoe/c8) — Produces coverage reports from Node's built-in coverage in Istanbul-compatible formats. (summary from the issue)

### Releases

- [Dynamoose 4.0](https://github.com/dynamoose/dynamoose) — Mongoose-style modelling for DynamoDB. (summary from the issue)
- [node-mysql2 3.7](https://github.com/sidorares/node-mysql2) — Fast MySQL driver, which now has online documentation. (summary from the issue)
- [node-mysql2 docs](https://sidorares.github.io/node-mysql2/docs) — The new documentation site for node-mysql2. (summary from the issue)
- [DOCX 8.5](https://docx.js.org/#/) — Library for generating Word .docx files from JavaScript or TypeScript. (summary from the issue)
- [TestCafe 3.5](https://github.com/DevExpress/testcafe/releases/tag/v3.5.0) — Release of the end-to-end web testing framework. (summary from the issue)
- [Awilix 10.0](https://github.com/jeffijoe/awilix) — Dependency injection (IoC) container for Node. (summary from the issue)
- [getmac 6.6](https://github.com/bevry/getmac) — Gets the current machine's MAC address. (summary from the issue)
- [Chai release](https://github.com/chaijs/chai/releases/tag/v5.0.0) — BDD/TDD assertion library, now ESM only; the issue labels it 4.4 but links the v5.0.0 release. (summary from the issue)
- [htmlparser2 9.1](https://github.com/fb55/htmlparser2) — Fast, forgiving HTML and XML parser. (summary from the issue)
- [rpc-websockets 7.9](https://github.com/elpheria/rpc-websockets) — JSON-RPC 2.0 over WebSockets. (summary from the issue)
- [node-geo-tz 8.0](https://github.com/evansiroky/node-geo-tz) — Looks up the time zone for a geographic coordinate. (summary from the issue)
- [Umzug 3.5](https://github.com/sequelize/umzug) — Framework-agnostic database migration runner. (summary from the issue)

## Packages and tools

- [MikroORM](https://mikro-orm.io/blog/mikro-orm-6-released) — TypeScript ORM; v6 is stable with strict partial loading and cursor pagination. · area: databases-orms
- [Deno](https://deno.com/blog/v1.39) — JavaScript runtime; 1.39 re-enables WebGPU. · area: runtime
- [Bun](https://bun.sh/blog/bun-v1.0.21) — JavaScript runtime; v1.0.21 adds console.table. · area: runtime
- [V8](https://v8.dev/blog/holiday-season-2023) — JavaScript engine behind Node; reviewed its 2023 speed and security gains. · area: runtime
- [Supabase Edge Functions](https://supabase.com/blog/edge-functions-node-npm) — Edge functions platform; now supports npm modules and Node built-ins. · area: devops-infra
- [Playwright](https://www.npmjs.com/package/playwright) — Browser automation library for Chromium, Firefox and WebKit. · area: testing
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser) — Validates and visualises module dependencies; 16.0 released. · area: build-tooling
- [node-boilerplate](https://github.com/santoshshinde2012/node-boilerplate) — Express and TypeScript microservice starter; 2.0 released. · area: web-frameworks
- [nodemon](https://nodemon.io/) — Restarts a Node app on file changes; v3. · area: cli-terminal
- [Oxlint](https://oxc-project.github.io/blog/2023-12-12-announcing-oxlint.html) — Zero-config Rust linter, claimed 50-100x faster than ESLint; newly announced. · area: build-tooling
- [secretlint](https://github.com/secretlint/secretlint) — Linter that stops credentials being committed. · area: security
- [jsvu](https://github.com/GoogleChromeLabs/jsvu) — JavaScript engine version updater; 2.2 released. · area: cli-terminal
- [c8](https://github.com/bcoe/c8) — Coverage reports from Node's built-in coverage; v9.0 released. · area: testing
- [dynamoose](https://github.com/dynamoose/dynamoose) — Mongoose-inspired DynamoDB modelling; 4.0 released. · area: databases-orms
- [mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver; 3.7 released with new online docs. · area: databases-orms
- [docx](https://docx.js.org/#/) — Generates Word .docx files; 8.5 released. · area: utilities
- [TestCafe](https://github.com/DevExpress/testcafe/releases/tag/v3.5.0) — End-to-end web testing framework; 3.5 released. · area: testing
- [awilix](https://github.com/jeffijoe/awilix) — IoC container for Node; 10.0 released. · area: utilities
- [getmac](https://github.com/bevry/getmac) — Gets the machine's MAC address; 6.6 released. · area: utilities
- [chai](https://github.com/chaijs/chai/releases/tag/v5.0.0) — Assertion library; the linked v5.0.0 release is ESM only. · area: testing
- [htmlparser2](https://github.com/fb55/htmlparser2) — HTML/XML parser; 9.1 released. · area: utilities
- [rpc-websockets](https://github.com/elpheria/rpc-websockets) — JSON-RPC 2.0 over WebSockets; 7.9 released. · area: http-networking
- [geo-tz](https://github.com/evansiroky/node-geo-tz) — Time zone lookup from coordinates; 8.0 released. · area: utilities
- [umzug](https://github.com/sequelize/umzug) — Framework-agnostic migration tool; 3.5 released. · area: databases-orms

## Worth learning next

- Benchmarking Node code properly: warm-up, variance and which benchmark library to pick.
- How npm handles packages with huge dependency trees, and how tools like Socket flag risky publishes.
- Using Node's built-in `--watch` and built-in coverage in place of extra dev dependencies.

## Source

- Issue on the web: https://nodeweekly.com/issues/516
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/18ceece8ff4ba34a)
