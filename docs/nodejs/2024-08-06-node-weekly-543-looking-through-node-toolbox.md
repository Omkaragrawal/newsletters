---
title: "Node Weekly #543: Looking through the Node toolbox"
source: "Node Weekly"
date: 2024-08-06
topic: nodejs
tags: [node-weekly, best-practices, rust, testing, deno, benchmarks]
link: "https://nodeweekly.com/issues/543"
gmail_thread: "19128b5d721218c3"
---

## Summary

The lead item is Node.js Toolbox, a community directory for finding and comparing packages by category, alongside the 2024 edition of Yoni Goldberg's Node.js Best Practices list. Brief items cover the updated free Exploring JavaScript book, a Node/Bun/Deno benchmark showing little difference, and Ryan Dahl on what Deno got wrong about HTTP imports. Tools include Neon for writing Node modules in Rust, MongoDB In-Memory Server for tests, JS-PyTorch, Neutralinojs and Tedious, plus releases such as Eleventy 3 beta and nvm 0.40.

## Key takeaways

- Node.js Toolbox groups packages by category (HTTP frameworks, browser testing, query builders) with download counts to help pick dependencies.
- The Node.js Best Practices list (2024 edition) spans eight sections including error handling, code style, Docker and security.
- A Node vs Bun vs Deno benchmark found little real-world difference between the runtimes.
- Ryan Dahl admits HTTP imports were a mistake for Deno and explains its next steps.
- mongodb-memory-server spins up a real, in-memory MongoDB for isolated integration tests; pg-mem does a similar job for Postgres.
- Neon lets you write performance-critical code in Rust and call it from Node as a native module.

## Links

- [Node.js Toolbox](https://nodejstoolbox.com/) — A community-maintained, category-based directory for finding and comparing Node packages with download counts. (summary from the issue)
- [Node.js Toolbox: HTTP frameworks](https://nodejstoolbox.com/categories/http-frameworks) — The directory's category of HTTP frameworks. (summary from the issue)
- [Node.js Toolbox: browser testing](https://nodejstoolbox.com/categories/browser-testing) — The browser testing category. (summary from the issue)
- [Node.js Toolbox: query builders](https://nodejstoolbox.com/categories/query-builders) — The query builder category. (summary from the issue)
- [The Node.js Best Practices List: 2024 Edition](https://github.com/goldbergyoni/nodebestpractices#readme) — Yoni Goldberg's guide in eight sections covering error handling, code style, Docker and security. (summary from the issue)

### In brief

- [Exploring JavaScript](https://exploringjs.com/js/index.html) — Axel Rauschmayer's book, updated for ES2024 and free to read online. (summary from the issue)
- [Benchmarks for Node, Bun and Deno](https://www.trevorlasn.com/blog/benchmarks-for-node-bun-deno) — Trevor Lasn pits the three runtimes against each other and finds little difference overall. (summary from the issue)
- [What we got wrong about HTTP imports](https://deno.com/blog/http-imports) — Ryan Dahl on Deno's HTTP import mistake and what Deno does next. (summary from the issue)

### Articles

- [What's New for Developers in ECMAScript 2024](https://thenewstack.io/whats-new-for-javascript-developers-in-ecmascript-2024/) — The New Stack's high-level look at recent ECMAScript changes. (summary from the issue)
- [`git push --force` and How to Deal with It](https://evilmartians.com/chronicles/git-push---force-and-how-to-deal-with-it) — Evil Martians on handling forced pushes safely. (summary from the issue)

### Code and tools

- [Neon](https://neon-rs.dev/) — Rust bindings for writing fast Node native modules. (summary from the issue)
- [Neon GitHub repo](https://github.com/neon-bindings/neon) — Source for the Neon bindings. (summary from the issue)
- [MongoDB In-Memory Server](https://github.com/typegoose/mongodb-memory-server) — Starts a temporary, memory-only real MongoDB server for isolated integration tests. (summary from the issue)
- [JS-PyTorch](https://eduardoleao052.github.io/js-pytorch/site/index.html) — A PyTorch-like library for training and testing neural networks in JavaScript, now with GPU support via GPU.js. (summary from the issue)
- [Neutralinojs 5.3 release notes](https://neutralino.js.org/docs/release-notes/framework/) — A lightweight Electron alternative that uses the installed browser engine instead of bundling Chromium. (summary from the issue)
- [Neutralinojs](https://neutralino.js.org/) — The project homepage. (summary from the issue)
- [easy-template-x](https://github.com/alonrbar/easy-template-x) — Generates Word `.docx` files from templates by filling Mustache-style tags, mail-merge style. (summary from the issue)
- [Tedious 18.4](https://github.com/tediousjs/tedious) — Pure JavaScript TDS protocol implementation for connecting to SQL Server. (summary from the issue)

### Releases

- [Eleventy v3.0.0 Beta 1](https://github.com/11ty/eleventy/releases/tag/v3.0.0-beta.1) — First beta of the next Eleventy static site generator. (summary from the issue)
- [express-openapi-validator 5.3.1](https://github.com/cdimascio/express-openapi-validator) — Validates Express requests and responses against an OpenAPI 3.x spec. (summary from the issue)
- [pg-mem 2.9.1](https://github.com/oguimbal/pg-mem) — An in-memory emulated Postgres for unit tests. (summary from the issue)
- [ArangoJS 9.0](https://github.com/arangodb/arangojs/releases/tag/v9.0.0) — Driver for the ArangoDB graph database. (summary from the issue)
- [Pongo 0.9](https://github.com/event-driven-io/Pongo/releases/tag/0.9.0) — Postgres driver with a MongoDB-style API. (summary from the issue)
- [file-type 19.4](https://github.com/sindresorhus/file-type) — Detects file types from files, streams or data. (summary from the issue)
- [nvm 0.40](https://github.com/nvm-sh/nvm/releases/tag/v0.40.0) — New release of Node Version Manager. (summary from the issue)

## Packages and tools

- [Node.js Toolbox](https://nodejstoolbox.com/) — Directory for comparing Node packages by category. · area: utilities
- [neon](https://github.com/neon-bindings/neon) — Rust bindings for Node native modules. · area: runtime
- [mongodb-memory-server](https://github.com/typegoose/mongodb-memory-server) — In-memory MongoDB for tests. · area: testing
- [js-pytorch](https://eduardoleao052.github.io/js-pytorch/site/index.html) — PyTorch-like neural nets in JavaScript with GPU.js support. · area: ai-llm
- [neutralinojs](https://neutralino.js.org/) — Lightweight desktop app framework; 5.3 released. · area: frontend-ui
- [easy-template-x](https://github.com/alonrbar/easy-template-x) — Word document templating. · area: utilities
- [tedious](https://github.com/tediousjs/tedious) — SQL Server TDS driver; 18.4 released. · area: databases-orms
- [@11ty/eleventy](https://github.com/11ty/eleventy/releases/tag/v3.0.0-beta.1) — Static site generator; v3 beta 1. · area: frontend-ui
- [express-openapi-validator](https://github.com/cdimascio/express-openapi-validator) — OpenAPI validation for Express; 5.3.1 released. · area: data-validation
- [pg-mem](https://github.com/oguimbal/pg-mem) — In-memory Postgres emulation; 2.9.1 released. · area: testing
- [arangojs](https://github.com/arangodb/arangojs/releases/tag/v9.0.0) — ArangoDB driver; 9.0 released. · area: databases-orms
- [pongo](https://github.com/event-driven-io/Pongo/releases/tag/0.9.0) — Mongo-style API over Postgres; 0.9 released. · area: databases-orms
- [file-type](https://github.com/sindresorhus/file-type) — File type detection; 19.4 released. · area: utilities
- [nvm](https://github.com/nvm-sh/nvm/releases/tag/v0.40.0) — Node version manager; 0.40 released. · area: devops-infra

## Worth learning next

- Working through the Node.js Best Practices sections on error handling and Docker for production services.
- Integration testing with real databases in memory (mongodb-memory-server, pg-mem) versus Testcontainers.
- When a Rust native module via Neon or napi-rs is worth the build complexity.

## Source

- Issue on the web: https://nodeweekly.com/issues/543
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/19128b5d721218c3)
