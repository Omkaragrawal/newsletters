---
title: "Node Weekly #477: Taking flight with Feathers 5"
source: "Node Weekly"
date: 2023-03-09
topic: nodejs
tags: [node-weekly, frameworks, typescript, logging, cli]
link: "https://nodeweekly.com/issues/477"
gmail_thread: "186c72b9080b2362"
---

## Summary

Feathers 5, the long-running framework for database-backed CRUD and real-time apps, is now written in TypeScript, and a survey ranks the twelve most popular Node frameworks of 2023. Node 18.15.0 LTS backports initial code coverage for `node:test`, and articles cover Deno's case against build steps, crawling with Cypress, Pino logging and deploying Express to ECS with IaSQL. Tools include Ink 4.0 for React-based CLIs, NodeSource's nsuv C++ wrapper around libuv, Crawlee 3.3, Civet and two ways to delete node_modules.

## Key takeaways

- Feathers 5 is rewritten in TypeScript but still usable from plain JavaScript, for API and real-time apps.
- Node 18.15.0 LTS brings the first code coverage support to the built-in `node:test` runner.
- Custom error classes in Node are built by extending `Error`, which keeps stack traces and `instanceof` checks working.
- Pino is a low-overhead JSON logger; Better Stack's guide covers setup, levels, transports and redaction.
- Ink 4.0 is pure ESM and needs React 18 and Node 14.16 or later.
- nsuv offers a safer C++ interface to libuv, the library behind Node's event loop and I/O.

## Links

- [Feathers 5: The API and Real-Time App Framework](https://blog.feathersjs.com/introducing-feathers-5-the-api-and-real-time-application-framework-101ae2deaaeb) — David Luecke announces Feathers 5, now TypeScript-based, for database-backed CRUD and real-time apps. (summary from the issue)
- [The 12 Most Popular Node.js Frameworks in 2023](https://stackdiary.com/node-js-frameworks/) — Alex Ivanovs ranks frameworks from Express and Fastify to Strapi and Keystone using surveys, GitHub stars and judgement. (summary from the issue)

### In brief

- [Node v18.15.0 (LTS)](https://nodejs.org/en/blog/release/v18.15.0/) — LTS release that backports initial code coverage support for `node:test`. (summary from the issue)
- [PR: test runner code coverage](https://github.com/nodejs/node/pull/46017) — The Node pull request adding coverage to the test runner. (summary from the issue)
- [Creating custom Node.js error classes](https://happyzombies.github.io/blogs/custom-node-js-errors) — A walkthrough of building your own error classes by extending `Error`. (summary from the issue)

### Articles

- [Deno Says: You Don't Need a Build Step](https://deno.com/blog/you-dont-need-a-build-step) — Andy Jiang argues that modern tooling can make a separate build step unnecessary. (summary from the issue)
- [Crawling Weather Forecasts with Cypress](https://glebbahmutov.com/blog/crawl-weather/) — Gleb Bahmutov uses Cypress to crawl a weather site, showing the testing tool used for practical scraping. (summary from the issue)
- [A Complete Guide to Pino Logging in Node](https://betterstack.com/community/guides/logging/how-to-install-setup-and-use-pino-to-log-node-js-applications/) — Better Stack's thorough guide to installing and using the low-overhead Pino JSON logger. (summary from the issue)
- [Deploying to ECS, Simplified with IaSQL](https://iasql.com/blog/ecs-simplified/) — Mohammad Teimori Pabandi deploys an Express app to Amazon ECS by managing infrastructure with SQL through IaSQL. (summary from the issue)

### Code and tools

- [Ink 4.0: React, but for Building Interactive CLI Apps](https://github.com/vadimdemedes/ink) — Build command-line apps from React components; v4 is pure ESM and needs React 18 and Node 14.16+. (summary from the issue)
- [Ink 4.0.0 release](https://github.com/vadimdemedes/ink/releases/tag/v4.0.0) — Release notes for Ink 4. (summary from the issue)
- [Introducing nsuv: A C++ Wrapper Around libuv](https://nodesource.com/blog/intro-nsuv) — Trevor Norris introduces NodeSource's safer C++ layer over libuv. (summary from the issue)
- [Crawlee 3.3](https://crawlee.dev/) — Apify's actively developed library for crawling, scraping and browser automation. (summary from the issue)
- [Crawlee introduction guide](https://crawlee.dev/docs/introduction) — Getting-started guide for Crawlee. (summary from the issue)
- [Civet: It's Like CoffeeScript for TypeScript](https://civet.dev/) — A CoffeeScript-style language that compiles to TypeScript. (summary from the issue)
- [Civet pattern matching example](https://civet.dev/#pattern-matching) — An example of Civet's pattern matching syntax. (summary from the issue)
- [rimraf 4.4](https://github.com/isaacs/rimraf) — Release of Isaac Z. Schlueter's `rm -rf` for Node. (summary from the issue)

### Seen on Twitter

- [Hadi Hariri on Feathers](https://twitter.com/hhariri/status/1632986274456846336) — A joking post from JetBrains' Hadi Hariri suggesting Twitter could try Feathers. (summary from the issue)

## Packages and tools

- [Feathers](https://www.npmjs.com/package/@feathersjs/feathers) — API and real-time application framework; 5.0 is TypeScript-based. · area: web-frameworks
- [Node.js](https://nodejs.org/) — Runtime; 18.15.0 LTS backports test runner coverage. · area: runtime
- [Cypress](https://www.npmjs.com/package/cypress) — Browser testing tool, here used for crawling. · area: testing
- [Pino](https://www.npmjs.com/package/pino) — Low-overhead JSON logger. · area: observability
- [IaSQL](https://iasql.com/) — Manage cloud infrastructure with SQL, used to deploy to ECS. · area: devops-infra
- [Ink](https://github.com/vadimdemedes/ink) — React renderer for CLI apps; 4.0 is pure ESM. · area: cli-terminal
- [nsuv](https://nodesource.com/blog/intro-nsuv) — NodeSource's C++ wrapper around libuv. · area: runtime
- [Crawlee](https://crawlee.dev/) — Web crawling, scraping and browser automation library; 3.3 released. · area: utilities
- [Civet](https://civet.dev/) — CoffeeScript-like language that compiles to TypeScript. · area: build-tooling
- [rimraf](https://github.com/isaacs/rimraf) — `rm -rf` for Node; 4.4 released. · area: utilities
- [npkill](https://github.com/voidcosmos/npkill) — Lists and removes node_modules folders; 0.11 released. · area: cli-terminal
- [gaxios](https://github.com/googleapis/gaxios) — Axios-like interface on node-fetch; 5.1 released. · area: http-networking
- [Marble.js](https://github.com/marblejs/marble) — Functional reactive Node framework; 4.1 released. · area: web-frameworks
- [Got](https://github.com/sindresorhus/got) — Friendly HTTP request library; 12.6 released. · area: http-networking
- [better-sqlite3](https://github.com/WiseLibs/better-sqlite3) — Fast, simple SQLite3 library; 8.2 released. · area: databases-orms
- [node-mysql2](https://github.com/sidorares/node-mysql2) — MySQL driver; 3.2 released. · area: databases-orms

## Worth learning next

- Code coverage with the built-in `node:test` runner versus c8 or Istanbul.
- Structured logging with Pino in production: levels, redaction and shipping logs.

## Source

- Issue on the web: https://nodeweekly.com/issues/477
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/186c72b9080b2362)
