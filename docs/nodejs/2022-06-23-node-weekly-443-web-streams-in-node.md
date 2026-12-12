---
title: "Node Weekly #443: Node.js in the stream."
source: "Node Weekly"
date: 2022-06-23
topic: nodejs
tags: [node-weekly, web-streams, npm, cli-tools, serverless]
link: "https://nodeweekly.com/issues/443"
gmail_thread: "181918a33b1ac1b0"
---

## Summary

Axel Rauschmayer published a deep guide to WHATWG Web Streams in Node and how they differ from classic Node streams, plus alternatives to installing npm packages globally. Puppeteer 15 moved to Chromium 103 with Node 18 support, Deno raised a $21M Series A, and a stack of brief releases and tools included js-fire, Tinypool, Moon, grammY and Middy 3.1.

## Key takeaways

- Node supports WHATWG Web Streams alongside classic Node streams; they have different APIs, and helpers exist to convert between them.
- Avoid global npm installs where possible; npx and project-local devDependencies keep tool versions per project.
- Node 18.3+ has a built-in command-line argument parser (util.parseArgs).
- Puppeteer 15.0 uses Chromium 103 and supports Node 18; Node 18.4.0 is a small release.
- Deno raised $21M to build its Deno Deploy service.
- Middy 3.1 adds middleware to Lambda handlers; Opossum provides a circuit breaker for async calls.

## Links

- [Using Web Streams in Node.js](https://2ality.com/2022/06/web-streams-nodejs.html) — Deep guide to WHATWG Web Streams in Node and how they differ from Node streams. (summary from the issue)
- [Alternatives to Installing npm Packages Globally](https://2ality.com/2022/06/global-npm-install-alternatives.html) — Ways to avoid the pitfalls of global npm installs. (summary from the issue)
- [Puppeteer 15.0](https://pptr.dev/) — Headless Chrome control from Node; v15 uses Chromium 103 and supports Node 18. (summary from the issue)
- [Microvium: A Tiny JavaScript Engine for Microcontrollers](https://coder-mike.com/blog/2022/06/11/microvium-is-very-small/) — JavaScript engine of about 8.5 KB that uses 34 bytes of RAM when idle. (summary from the issue)

### Quick bytes

- [Every npm package in alphabetical order](https://socket.dev/npm) — Paginated, alphabetical listing of every npm package. (summary from the issue)
- [Node 18.4.0](https://nodejs.org/en/blog/release/v18.4.0/) — A relatively minor Node 18 release. (summary from the issue)
- [Deno raises $21M Series A](https://deno.com/blog/series-a) — Funding to build out the Deno Deploy cloud functions service. (summary from the issue)
- [TIL: Node.js 18.3 comes with a command-line arguments parser](https://pawelgrzybek.com/til-node-js-18-3-comes-with-command-line-arguments-parser/) — Practical look at the built-in argument parser. (summary from the issue)

### Brief releases

- [npm 8.13](https://github.com/npm/cli/releases/tag/v8.13.0) — New npm CLI release. (summary from the issue)
- [Pino 8.1](https://github.com/pinojs/pino) — Release of the fast JSON logger. (summary from the issue)
- [Fastify 4.1](https://github.com/fastify/fastify) — Release of the low-overhead web framework. (summary from the issue)
- [stripe-node 9.9](https://github.com/stripe/stripe-node) — Release of the Stripe API library for Node. (summary from the issue)
- [Faker 7.3](https://github.com/faker-js/faker) — Release of the fake data generator. (summary from the issue)
- [jsdom 20.0](https://github.com/jsdom/jsdom) — Release of the WHATWG DOM and HTML implementation for Node. (summary from the issue)
- [zx 7.0.2](https://github.com/google/zx) — Release of the JavaScript shell scripting tool. (summary from the issue)
- [Sequelize 6.21](https://github.com/sequelize/sequelize) — Release of the promise-based multi-dialect SQL ORM. (summary from the issue)
- [Opossum 6.4](https://github.com/nodeshift/opossum) — Release of the circuit breaker for async functions. (summary from the issue)
- [pg-boss 7.4](https://github.com/timgit/pg-boss) — Release of the Postgres job queue. (summary from the issue)

### Code & Tools

- [js-fire 1.0](https://github.com/hobochild/js-fire) — JavaScript port of Python Fire that generates CLIs from objects. (summary from the issue)
- [Tinypool](https://github.com/tinylibs/tinypool) — Smaller fork of Piscina for worker thread pools. (summary from the issue)
- [Moon](https://moonrepo.dev/) — Rust-built build system for large JavaScript projects. (summary from the issue)
- [node-website-scraper](https://github.com/website-scraper/node-website-scraper) — Downloads a site to a local directory, like wget --mirror. (summary from the issue)
- [public-ip 6.0](https://github.com/sindresorhus/public-ip) — Gets your public IP in Node and browsers; v6 lets you pick IPv4 or IPv6. (summary from the issue)
- [grammY](https://grammy.dev/) — Up-to-date Telegram bot framework. (summary from the issue)
- [Middy 3.1](https://middy.js.org/) — Middleware engine for Node functions on AWS Lambda. (summary from the issue)
- [PSD 0.2](https://webtoon.github.io/psd/) — Zero-dependency Photoshop PSD parser for browser and Node. (summary from the issue)

## Packages and tools

- [Node.js](https://nodejs.org/) — Runtime; 18.4.0 and Web Streams support. · area: runtime
- [puppeteer](https://pptr.dev/) — Headless Chrome automation; 15.0 released. · area: testing
- [Microvium](https://coder-mike.com/blog/2022/06/11/microvium-is-very-small/) — Tiny JavaScript engine for microcontrollers. · area: runtime
- [Deno](https://deno.com/blog/series-a) — JavaScript runtime company behind Deno Deploy. · area: runtime
- [npm](https://github.com/npm/cli/releases/tag/v8.13.0) — CLI; 8.13 released. · area: build-tooling
- [pino](https://github.com/pinojs/pino) — JSON logger; 8.1. · area: observability
- [fastify](https://github.com/fastify/fastify) — Web framework; 4.1. · area: web-frameworks
- [stripe](https://github.com/stripe/stripe-node) — Stripe API library; 9.9. · area: http-networking
- [@faker-js/faker](https://github.com/faker-js/faker) — Fake data; 7.3. · area: testing
- [jsdom](https://github.com/jsdom/jsdom) — DOM implementation; 20.0. · area: testing
- [zx](https://github.com/google/zx) — Shell scripting; 7.0.2. · area: cli-terminal
- [sequelize](https://github.com/sequelize/sequelize) — SQL ORM; 6.21. · area: databases-orms
- [opossum](https://github.com/nodeshift/opossum) — Circuit breaker; 6.4. · area: utilities
- [pg-boss](https://github.com/timgit/pg-boss) — Postgres job queue; 7.4. · area: messaging-queues
- [js-fire](https://github.com/hobochild/js-fire) — CLIs from objects; 1.0. · area: cli-terminal
- [tinypool](https://github.com/tinylibs/tinypool) — Small worker pool. · area: utilities
- [piscina](https://www.npmjs.com/package/piscina) — Worker thread pool that Tinypool forks. · area: utilities
- [Moon](https://moonrepo.dev/) — Rust build system for JS monorepos. · area: build-tooling
- [website-scraper](https://github.com/website-scraper/node-website-scraper) — Site mirroring library. · area: utilities
- [public-ip](https://github.com/sindresorhus/public-ip) — Public IP lookup; 6.0. · area: http-networking
- [grammy](https://grammy.dev/) — Telegram bot framework. · area: utilities
- [middy](https://middy.js.org/) — Lambda middleware engine; 3.1. · area: devops-infra
- [@webtoon/psd](https://webtoon.github.io/psd/) — PSD parser; 0.2. · area: utilities

## Worth learning next

- Converting between Node streams and Web Streams (Readable.toWeb, Readable.fromWeb).
- Circuit breakers with Opossum for calls to flaky downstream services.

## Source

- Issue on the web: https://nodeweekly.com/issues/443
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/181918a33b1ac1b0)
